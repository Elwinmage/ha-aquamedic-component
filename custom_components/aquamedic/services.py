"""Services of the Aqua Medic integration."""

from __future__ import annotations

import logging
import re
from datetime import datetime
from typing import Any

from homeassistant.core import (
    HomeAssistant,
    ServiceCall,
    ServiceResponse,
    SupportsResponse,
    callback,
)
from homeassistant.exceptions import HomeAssistantError, ServiceValidationError
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers import entity_registry as er
from homeassistant.util import dt as dt_util

from .client import AquaMedicAuthError, AquaMedicConnectionError
from .compat import vol
from .const import DOMAIN
from .coordinator import AquaMedicCoordinator
from .dose_regulation import DoseRegulator, get_regulator
from .doser import build_control_payload as build_doser_payload
from .schedule import ScheduleError, build_control_payload, layout_for

_LOGGER = logging.getLogger(__name__)

SERVICE_SET_SCHEDULE = "set_schedule"
SERVICE_SET_DOSER_SCHEDULE = "set_doser_schedule"
SERVICE_RECORD_MEASUREMENT = "record_measurement"
SERVICE_UPDATE_MEASUREMENT = "update_measurement"
SERVICE_DELETE_MEASUREMENT = "delete_measurement"
_MEASUREMENT_SERVICES = (
    SERVICE_RECORD_MEASUREMENT,
    SERVICE_UPDATE_MEASUREMENT,
    SERVICE_DELETE_MEASUREMENT,
)

ATTR_ENTITY_ID = "entity_id"
ATTR_DEVICE_ID = "device_id"
ATTR_SLOTS = "slots"
ATTR_DOSES = "doses"

# Suffix of the schedule sensor unique_id ("<did>_schedule", see sensor.py).
_SCHEDULE_UNIQUE_SUFFIX = "_schedule"

_SLOT_SCHEMA = vol.Schema(
    {
        vol.Required("start"): vol.Any(int, cv.string),
        vol.Required("end"): vol.Any(int, cv.string),
        vol.Optional("mode"): cv.string,
        vol.Optional("value"): vol.Coerce(int),
        vol.Optional("frequency"): vol.Coerce(int),
        vol.Optional("tide"): cv.boolean,
    },
    # The schedule attribute carries a "slot" index: accept it back untouched
    # so a program read from the sensor can be sent as is.
    extra=vol.REMOVE_EXTRA,
)

# Unique_id of a dose-schedule sensor: "<did>_doser_schedule_<channel>".
_DOSER_UNIQUE_RE = re.compile(r"^(?P<did>.+)_doser_schedule_(?P<channel>[1-5])$")

_DOSE_SCHEMA = vol.Schema(
    {
        vol.Required("time"): vol.Any(int, cv.string),
        vol.Required("amount_ml"): vol.Coerce(int),
    },
    # The schedule attribute carries a "slot" index: accept it back untouched
    # so a program read from the sensor can be sent as is.
    extra=vol.REMOVE_EXTRA,
)

SET_DOSER_SCHEDULE_SCHEMA = vol.Schema(
    {
        vol.Required(ATTR_ENTITY_ID): cv.entity_ids,
        vol.Required(ATTR_DOSES): vol.All(cv.ensure_list, [_DOSE_SCHEMA]),
    }
)

SET_SCHEDULE_SCHEMA = vol.Schema(
    vol.All(
        {
            vol.Optional(ATTR_ENTITY_ID): cv.entity_ids,
            vol.Optional(ATTR_DEVICE_ID): vol.All(cv.ensure_list, [cv.string]),
            vol.Required(ATTR_SLOTS): vol.All(cv.ensure_list, [_SLOT_SCHEMA]),
        },
        cv.has_at_least_one_key(ATTR_ENTITY_ID, ATTR_DEVICE_ID),
    )
)


def _coordinators(hass: HomeAssistant) -> dict[str, AquaMedicCoordinator]:
    return hass.data.get(DOMAIN, {})


def _find_device(
    hass: HomeAssistant, did: str, entry_ids: set[str] | None = None
) -> tuple[AquaMedicCoordinator, str]:
    """Return the loaded coordinator holding the Gizwits device *did*."""
    for entry_id, coordinator in _coordinators(hass).items():
        if entry_ids is not None and entry_id not in entry_ids:
            continue
        if coordinator.data and did in coordinator.data:
            return coordinator, did
    raise ServiceValidationError(
        f"Aqua Medic device {did} is not loaded (integration unloaded or device gone)"
    )


def _did_of(device: dr.DeviceEntry) -> str | None:
    """Return the Gizwits device id carried by a device registry entry."""
    for ident in device.identifiers:
        if ident[0] == DOMAIN:
            return ident[1]
    return None


def _resolve_targets(
    hass: HomeAssistant, call: ServiceCall
) -> list[tuple[AquaMedicCoordinator, str]]:
    """Map the entity/device ids of a call to (coordinator, did) pairs."""
    targets: dict[str, tuple[AquaMedicCoordinator, str]] = {}

    ent_reg = er.async_get(hass)
    for entity_id in call.data.get(ATTR_ENTITY_ID, []):
        entry = ent_reg.async_get(entity_id)
        if (
            entry is None
            or entry.platform != DOMAIN
            or not entry.unique_id.endswith(_SCHEDULE_UNIQUE_SUFFIX)
        ):
            raise ServiceValidationError(
                f"{entity_id} is not an Aqua Medic schedule sensor"
            )
        did = entry.unique_id[: -len(_SCHEDULE_UNIQUE_SUFFIX)]
        entry_ids = {entry.config_entry_id} if entry.config_entry_id else None
        targets[did] = _find_device(hass, did, entry_ids)

    dev_reg = dr.async_get(hass)
    for device_id in call.data.get(ATTR_DEVICE_ID, []):
        device = dev_reg.async_get(device_id)
        # isinstance, not a None check: the registry may also hand back
        # entries that carry no identifiers of their own.
        did = _did_of(device) if isinstance(device, dr.DeviceEntry) else None
        if not isinstance(device, dr.DeviceEntry) or did is None:
            raise ServiceValidationError(f"{device_id} is not an Aqua Medic device")
        targets[did] = _find_device(hass, did, set(device.config_entries))

    return list(targets.values())


async def _async_set_schedule(hass: HomeAssistant, call: ServiceCall) -> None:
    """Replace the whole time-slot program of one or several pumps."""
    slots: list[dict[str, Any]] = call.data[ATTR_SLOTS]

    # Validate every target before sending anything: a call mixing a valid
    # and an invalid pump must not leave them half programmed.
    jobs: list[tuple[AquaMedicCoordinator, str, dict[str, str]]] = []
    for coordinator, did in _resolve_targets(hass, call):
        dev = coordinator.data[did]
        layout = layout_for(dev.product_key)
        if layout is None:
            raise ServiceValidationError(f"{dev.name} has no time-slot scheduler")
        try:
            payload = build_control_payload(slots, layout, dev.attrs)
        except ScheduleError as exc:
            raise ServiceValidationError(f"{dev.name}: {exc}") from exc
        jobs.append((coordinator, did, payload))

    for coordinator, did, payload in jobs:
        if not payload:
            _LOGGER.debug("Schedule of %s already up to date", did)
            continue
        try:
            await coordinator.async_control(did, payload)
        except (AquaMedicAuthError, AquaMedicConnectionError) as exc:
            raise HomeAssistantError(
                f"Could not write the schedule of {did}: {exc}"
            ) from exc
        _LOGGER.debug("Schedule written to %s (%d slot(s) changed)", did, len(payload))


async def _async_set_doser_schedule(hass: HomeAssistant, call: ServiceCall) -> None:
    """Replace the whole dose table of one or several Reefdoser channels."""
    doses: list[dict[str, Any]] = call.data[ATTR_DOSES]

    # Validate every target before sending anything, as set_schedule does.
    jobs: list[tuple[AquaMedicCoordinator, str, dict[str, str]]] = []
    ent_reg = er.async_get(hass)
    for entity_id in call.data[ATTR_ENTITY_ID]:
        entry = ent_reg.async_get(entity_id)
        match = (
            _DOSER_UNIQUE_RE.match(entry.unique_id)
            if entry is not None and entry.platform == DOMAIN
            else None
        )
        if entry is None or match is None:
            raise ServiceValidationError(
                f"{entity_id} is not an Aqua Medic dose schedule sensor"
            )
        did, channel = match["did"], int(match["channel"])
        entry_ids = {entry.config_entry_id} if entry.config_entry_id else None
        coordinator, did = _find_device(hass, did, entry_ids)
        dev = coordinator.data[did]
        try:
            payload = build_doser_payload(channel, doses, dev.attrs)
        except ScheduleError as exc:
            raise ServiceValidationError(f"{dev.name}: {exc}") from exc
        jobs.append((coordinator, did, payload))

    for coordinator, did, payload in jobs:
        if not payload:
            _LOGGER.debug("Dose schedule of %s already up to date", did)
            continue
        try:
            await coordinator.async_control(did, payload)
        except (AquaMedicAuthError, AquaMedicConnectionError) as exc:
            raise HomeAssistantError(
                f"Could not write the dose schedule of {did}: {exc}"
            ) from exc
        _LOGGER.debug("Dose schedule written to %s (%s)", did, ", ".join(payload))


# Unique_id of a regulation entity: "<did>_regulation_<what>_<channel>".
_REGULATION_UNIQUE_RE = re.compile(
    r"^(?P<did>.+)_regulation_[a-z_]+_(?P<channel>[1-5])$"
)

_ENTITY = vol.All(cv.ensure_list, vol.Length(min=1, max=1), [cv.entity_id])

RECORD_MEASUREMENT_SCHEMA = vol.Schema(
    {
        vol.Required(ATTR_ENTITY_ID): _ENTITY,
        vol.Optional("value"): vol.Coerce(float),
        vol.Optional("test"): cv.string,
        vol.Optional("amount"): vol.Coerce(float),
        vol.Optional("parameter"): cv.string,
        vol.Optional("measured_at"): cv.string,
    }
)
UPDATE_MEASUREMENT_SCHEMA = vol.Schema(
    {
        vol.Required(ATTR_ENTITY_ID): _ENTITY,
        vol.Required("measured_at"): cv.string,
        vol.Optional("value"): vol.Coerce(float),
        vol.Optional("new_measured_at"): cv.string,
        vol.Optional("parameter"): cv.string,
    }
)
DELETE_MEASUREMENT_SCHEMA = vol.Schema(
    {
        vol.Required(ATTR_ENTITY_ID): _ENTITY,
        vol.Required("measured_at"): cv.string,
        vol.Optional("parameter"): cv.string,
    }
)


def _parse_at(value: Any) -> datetime:
    """A date of the datetime selector (local, no offset) or an ISO one.

    @raise ValueError: not a date
    """
    parsed = dt_util.parse_datetime(str(value))
    if parsed is None:
        raise ValueError(f"invalid date {value!r}")
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=dt_util.get_default_time_zone())
    return dt_util.as_local(parsed)


def _regulated_channel(
    hass: HomeAssistant, entity_id: str
) -> tuple[DoseRegulator, str, int]:
    """Regulator, pump and channel of a regulation entity.

    @raise ValueError: not a regulation entity of a dosing pump
    """
    entry = er.async_get(hass).async_get(entity_id)
    match = (
        _REGULATION_UNIQUE_RE.match(entry.unique_id)
        if entry is not None and entry.platform == DOMAIN
        else None
    )
    if entry is None or match is None:
        raise ValueError(f"{entity_id} is not a regulation entity of a Reefdoser")
    coordinator = _coordinators(hass).get(entry.config_entry_id or "")
    regulator = get_regulator(coordinator)
    if regulator is None:
        raise ValueError("Regulation unavailable")
    return regulator, match["did"], int(match["channel"])


async def _async_measurement(hass: HomeAssistant, call: ServiceCall) -> ServiceResponse:
    """Record, correct or remove a test result of a channel."""
    try:
        regulator, did, channel = _regulated_channel(hass, call.data[ATTR_ENTITY_ID][0])
        parameter = call.data.get("parameter")
        if call.service == SERVICE_RECORD_MEASUREMENT:
            at = call.data.get("measured_at")
            result = await regulator.async_record(
                did,
                channel,
                call.data.get("value"),
                parameter,
                None if at is None else _parse_at(at),
                call.data.get("test"),
                call.data.get("amount"),
            )
            return {"ok": True, **result}
        at = _parse_at(call.data["measured_at"])
        if call.service == SERVICE_UPDATE_MEASUREMENT:
            new_at = call.data.get("new_measured_at")
            return await regulator.async_update_measurement(
                did,
                channel,
                at,
                call.data.get("value"),
                None if new_at is None else _parse_at(new_at),
                parameter,
            )
        return await regulator.async_delete_measurement(did, channel, at, parameter)
    except (KeyError, TypeError, ValueError) as err:
        return {"ok": False, "error": str(err)}


@callback
def async_register_services(hass: HomeAssistant) -> None:
    """Register the integration services (idempotent)."""
    if hass.services.has_service(DOMAIN, SERVICE_SET_SCHEDULE):
        return

    async def _handle_set_schedule(call: ServiceCall) -> None:
        await _async_set_schedule(hass, call)

    async def _handle_set_doser_schedule(call: ServiceCall) -> None:
        await _async_set_doser_schedule(hass, call)

    hass.services.async_register(
        DOMAIN,
        SERVICE_SET_SCHEDULE,
        _handle_set_schedule,
        schema=SET_SCHEDULE_SCHEMA,
    )
    hass.services.async_register(
        DOMAIN,
        SERVICE_SET_DOSER_SCHEDULE,
        _handle_set_doser_schedule,
        schema=SET_DOSER_SCHEDULE_SCHEMA,
    )

    async def _handle_measurement(call: ServiceCall) -> ServiceResponse:
        return await _async_measurement(hass, call)

    for service, schema in (
        (SERVICE_RECORD_MEASUREMENT, RECORD_MEASUREMENT_SCHEMA),
        (SERVICE_UPDATE_MEASUREMENT, UPDATE_MEASUREMENT_SCHEMA),
        (SERVICE_DELETE_MEASUREMENT, DELETE_MEASUREMENT_SCHEMA),
    ):
        hass.services.async_register(
            DOMAIN,
            service,
            _handle_measurement,
            schema=schema,
            supports_response=SupportsResponse.OPTIONAL,
        )


@callback
def async_unregister_services(hass: HomeAssistant) -> None:
    """Remove the integration services once no config entry is left."""
    for service in (
        SERVICE_SET_SCHEDULE,
        SERVICE_SET_DOSER_SCHEDULE,
        *_MEASUREMENT_SERVICES,
    ):
        if hass.services.has_service(DOMAIN, service):
            hass.services.async_remove(DOMAIN, service)
