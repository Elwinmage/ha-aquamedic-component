"""Assisted dosing of the Reefdoser EVO channels, like the ReefDose heads.

You set a target for a parameter (KH, calcium…) and record your test results.
From the results and the volumes dosed in between, the integration estimates
what the tank consumes and proposes a daily dose for the channel; nothing
reaches the pump until you apply it. The computation is the one of the
ReefDose (regulation_core.py, shared with ha-reefbeat-component); this module
holds what differs on the EVO:

- the pump counts nothing: the volume dosed each day is the one the dose
  tables plan, as the stock follow-up takes it (doser_stock.DoserTracker
  calls ``log_dosed``);
- the daily dose of a channel is its table averaged over its interval, and a
  dose is applied by rescaling the table, at its times, in whole mL;
- a channel has no device of its own: a head is ``(did, channel)``.

Test results are kept per pump and per parameter, shared by its channels.
When the pump sits in a reeftank aquarium, the results recorded there (the
canonical home of a test) are followed: recorded here as they come,
corrected or removed with them.

No assisted mode for the brine (the salinity): it needs manual doses the EVO
cloud does not give.
"""

from __future__ import annotations

import logging
import math
from collections.abc import Callable
from dataclasses import asdict, dataclass, field, fields
from datetime import datetime, timedelta
from typing import Any, Final, cast

from homeassistant.const import EVENT_STATE_CHANGED
from homeassistant.core import (
    CALLBACK_TYPE,
    Event,
    EventStateChangedData,
    HomeAssistant,
    State,
    callback,
)
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.storage import Store
from homeassistant.util import dt as dt_util

from .catalog_tables import (
    LEGACY_TEST_IDS,
    MANUAL,
    PARAMETERS,
    WATER_TESTS,
    decimals,
    test_value,
)
from .const import DOMAIN
from .coordinator import AquaMedicCoordinator
from .doser import (
    build_control_payload,
    channel_count,
    channels_of,
    scale_doses,
)
from .doser_stock import channel_doses, channel_interval, daily_average_ml
from .regulation_core import (
    DOSE_ADVISORS,
    REEFTANK_SOURCE,
    Measurement,
    Proposal,
    apply_verdict,
    as_dict,
    as_list,
    confirmation,
    dose_advice,
    dose_moved,
    dosed_between,
    effect_per_ml,
    estimate_consumption,
    follow_reeftank,
    is_suspect,
    listed_tests,
    load_series,
    proposal_worth_it,
    propose_dose,
    reeftank_factor,
    reeftank_linked,
    split_advice_id,
    usual_interval,
)
from .supplements import supplement_by_uid

_LOGGER = logging.getLogger(__name__)

STORAGE_VERSION: Final[int] = 1
STORAGE_KEY_TPL: Final[str] = "aquamedic_dose_regulation_{entry_id}"
SAVE_DELAY: Final[int] = 5

MODES: Final[list[str]] = ["off", "assisted"]
STATUSES: Final[list[str]] = [
    "off",
    "not_configured",
    "waiting_data",
    "in_range",
    "proposal",
    "dose_confirmed",
    "retest_suggested",
]

# Days of dosed volumes and test results kept
HISTORY_DAYS: Final[int] = 180
# Dose changes (applied, confirmed, dismissed) kept per channel
CHANGES_KEPT: Final[int] = 50
# Largest daily dose proposed (mL): far above any reef need, well within
# what a table holds
MAX_DAILY_DOSE_ML: Final[float] = 1000.0
# The EVO doses whole mL
DOSE_STEP: Final[float] = 1.0

# The reeftank integration (optional): its water volume sensors
REEFTANK_DOMAIN: Final[str] = "reeftank"
REEFTANK_VOLUME_KEY: Final[str] = "water_volume"

SETTING_BOUNDS: Final[dict[str, tuple[float, float]]] = {
    "target": (0.0, 2000.0),
    "potency": (0.0, 1000.0),
    "tolerance": (0.0, 500.0),
    "tank_volume": (0.0, 20000.0),
    "max_change_pct": (5.0, 100.0),
    "correction_days": (1.0, 14.0),
    "measurement": (0.0, 2000.0),
    "reagent_ml": (0.0, 100.0),
}

# Settings changing the proposal
_PROPOSAL_SETTINGS: Final[frozenset[str]] = frozenset(
    {
        "parameter",
        "target",
        "potency",
        "tolerance",
        "tank_volume",
        "max_change_pct",
        "correction_days",
    }
)


def assisted_parameters() -> list[str]:
    """Parameters a channel can regulate (the salinity is the brine's)."""
    return [p for p in PARAMETERS if p != "salinity"]


def head_key(did: str, channel: int) -> str:
    """Key of a head in the store."""
    return f"{did}_{channel}"


# =============================================================================
# Settings
# =============================================================================


@dataclass(slots=True)
class HeadSettings:
    """Regulation settings of one channel (see the ReefDose ones).

    ``potency``: how much one mL raises the parameter in 100 L of water.
    ``tank_volume`` 0: found automatically (reeftank aquarium of the pump).
    ``measurement``: the value typed in before pressing "record";
    ``test_kit``/``reagent_ml``: a catalog water test and the reagent used,
    which then give it. ``last_tests``: the test last chosen per parameter.
    """

    mode: str = "off"
    parameter: str = "kh"
    target: float = 8.0
    potency: float = 0.0
    tolerance: float = 0.2
    tank_volume: float = 0.0
    max_change_pct: float = 20.0
    correction_days: float = 3.0
    measurement: float = 0.0
    test_kit: str = MANUAL
    reagent_ml: float = 0.0
    last_tests: dict[str, str] = field(default_factory=dict[str, str])

    @classmethod
    def default(cls) -> HeadSettings:
        """Settings of a new channel: KH, with the catalog's target."""
        settings = cls()
        if "kh" in PARAMETERS:
            settings.target = PARAMETERS["kh"].target
            settings.tolerance = PARAMETERS["kh"].tolerance
        return settings

    @classmethod
    def from_dict(cls, raw: Any) -> HeadSettings:
        """Settings read back from the store; unknown or bad values dropped."""
        settings = cls.default()
        data = as_dict(raw) or {}
        for f in fields(cls):
            if f.name not in data:
                continue
            try:
                settings.set(f.name, data[f.name], reset_parameter=False)
            except ValueError:
                _LOGGER.debug("Dropping stored setting %s=%r", f.name, data[f.name])
        return settings

    def as_dict(self) -> dict[str, Any]:
        return asdict(self)

    def set(self, key: str, value: Any, reset_parameter: bool = True) -> None:
        """Change one setting, checked.

        Another parameter brings its target and tolerance, unless
        ``reset_parameter`` is False (reading the store back).

        @raise ValueError: unknown key or invalid value
        """
        if key == "mode":
            if value not in MODES:
                raise ValueError(f"unknown mode {value!r}")
            self.mode = value
            return
        if key == "parameter":
            if value not in PARAMETERS or value == "salinity":
                raise ValueError(f"unknown parameter {value!r}")
            if reset_parameter and value != self.parameter:
                self._use_parameter(value)
            else:
                self.parameter = value
            return
        if key == "last_tests":
            if not isinstance(value, dict):
                raise ValueError("last_tests must map parameters to test ids")
            last: dict[str, str] = {}
            for parameter, test in cast(dict[Any, Any], value).items():
                if not isinstance(parameter, str) or not isinstance(test, str):
                    raise ValueError("last_tests must map parameters to test ids")
                last[parameter] = LEGACY_TEST_IDS.get(test, test)
            self.last_tests = last
            return
        if key == "test_kit":
            value = LEGACY_TEST_IDS.get(value, value)
            if value != MANUAL and (
                value not in WATER_TESTS
                or WATER_TESTS[value].parameter != self.parameter
            ):
                raise ValueError(f"water test {value!r} does not test {self.parameter}")
            if value != self.test_kit:
                self.reagent_ml = 0.0
            self.test_kit = value
            self.last_tests[self.parameter] = value
            return
        if key not in SETTING_BOUNDS:
            raise ValueError(f"unknown setting {key!r}")
        try:
            number = float(value)
        except (TypeError, ValueError) as err:
            raise ValueError(f"{key} must be a number") from err
        low, high = SETTING_BOUNDS[key]
        if not math.isfinite(number) or not low <= number <= high:
            raise ValueError(f"{key} must be within [{low}, {high}]")
        if key == "reagent_ml" and self.test_kit != MANUAL:
            # Checked against the table of the test before it is kept
            WATER_TESTS[self.test_kit].value(number)
        setattr(self, key, number)

    def _use_parameter(self, parameter: str) -> None:
        param = PARAMETERS[parameter]
        self.parameter = parameter
        self.target = param.target
        self.tolerance = param.tolerance
        remembered = self.last_tests.get(parameter, MANUAL)
        if remembered != MANUAL and (
            remembered not in WATER_TESTS
            or WATER_TESTS[remembered].parameter != parameter
        ):
            remembered = MANUAL
        if remembered != self.test_kit:
            self.test_kit = remembered
            self.reagent_ml = 0.0

    def kit_measurement(self) -> float | None:
        """Result worked out from the reagent used, None if typed in.

        @raise ValueError: unknown test, or an amount its table does not cover
        """
        value = test_value(self.test_kit, self.reagent_ml)
        if value is None:
            return None
        low, high = SETTING_BOUNDS["measurement"]
        return min(
            max(round(value, decimals(PARAMETERS[self.parameter].step)), low), high
        )


# =============================================================================
# State and store
# =============================================================================


@dataclass
class HeadState:
    """Regulation state of one channel."""

    settings: HeadSettings = field(default_factory=HeadSettings.default)
    # Volume dosed per day (ISO date -> mL), from the tables
    daily: dict[str, float] = field(default_factory=dict[str, float])
    proposal: Proposal | None = None
    # Dose changes: {"at", "from", "to", "action"}
    history: list[dict[str, Any]] = field(default_factory=list[dict[str, Any]])
    status: str = "off"
    details: dict[str, Any] = field(default_factory=dict[str, Any])

    @classmethod
    def from_dict(cls, raw: Any) -> HeadState:
        data = as_dict(raw) or {}
        daily = as_dict(data.get("daily")) or {}
        return cls(
            settings=HeadSettings.from_dict(data.get("settings")),
            daily={
                k: float(v) for k, v in daily.items() if isinstance(v, (int, float))
            },
            proposal=Proposal.from_dict(data.get("proposal")),
            history=[
                h for h in (as_dict(i) for i in as_list(data.get("history"))) if h
            ],
            details=as_dict(data.get("details")) or {},
        )

    def as_dict(self) -> dict[str, Any]:
        return {
            "settings": self.settings.as_dict(),
            "daily": dict(self.daily),
            "proposal": self.proposal.as_dict() if self.proposal else None,
            "history": list(self.history),
            "details": dict(self.details),
        }

    def prune(self, now: datetime) -> None:
        """Drop what is older than the history kept."""
        limit = (now - timedelta(days=HISTORY_DAYS)).date().isoformat()
        self.daily = {k: v for k, v in self.daily.items() if k >= limit}
        self.history = self.history[-CHANGES_KEPT:]


class RegulationStore:
    """Regulation state of the dosing pumps of a config entry, persisted."""

    def __init__(self, hass: HomeAssistant, entry_id: str) -> None:
        self._store: Store[dict[str, Any]] = Store(
            hass, STORAGE_VERSION, STORAGE_KEY_TPL.format(entry_id=entry_id)
        )
        self.heads: dict[str, HeadState] = {}
        # Test results: pump -> parameter -> series
        self.chemistry: dict[str, dict[str, list[Measurement]]] = {}
        self._listeners: list[Callable[[], None]] = []

    async def async_load(self) -> None:
        raw = await self._store.async_load() or {}
        self.heads = {
            key: HeadState.from_dict(value)
            for key, value in (as_dict(raw.get("heads")) or {}).items()
        }
        self.chemistry = {
            did: {
                parameter: load_series(series, PARAMETERS)
                for parameter, series in (as_dict(by_parameter) or {}).items()
            }
            for did, by_parameter in (as_dict(raw.get("chemistry")) or {}).items()
        }

    def _data(self) -> dict[str, Any]:
        return {
            "heads": {key: state.as_dict() for key, state in self.heads.items()},
            "chemistry": {
                did: {
                    parameter: [m.as_dict() for m in series]
                    for parameter, series in by_parameter.items()
                }
                for did, by_parameter in self.chemistry.items()
            },
        }

    async def async_save(self) -> None:
        await self._store.async_save(self._data())

    @callback
    def async_delay_save(self) -> None:
        self._store.async_delay_save(self._data, SAVE_DELAY)

    def head(self, did: str, channel: int) -> HeadState:
        """State of a channel, created on first use."""
        return self.heads.setdefault(head_key(did, channel), HeadState())

    def series(self, did: str, parameter: str) -> list[Measurement]:
        """Test results of a parameter on a pump, oldest first."""
        return self.chemistry.setdefault(did, {}).setdefault(parameter, [])

    def prune_series(self, now: datetime) -> None:
        limit = now - timedelta(days=HISTORY_DAYS)
        for by_parameter in self.chemistry.values():
            for parameter, series in list(by_parameter.items()):
                by_parameter[parameter] = [m for m in series if m.at >= limit]

    def async_add_listener(self, listener: Callable[[], None]) -> Callable[[], None]:
        self._listeners.append(listener)

        def _remove() -> None:
            self._listeners.remove(listener)

        return _remove

    @callback
    def notify(self) -> None:
        for listener in list(self._listeners):
            listener()


def _own_unit(parameter: str) -> str | None:
    """The unit the regulation counts a parameter in, None when unknown."""
    known = PARAMETERS.get(parameter)
    return known.unit if known is not None else None


@callback
def _is_chemistry_change(event_data: EventStateChangedData) -> bool:
    """A state change of a reeftank chemistry sensor (``reef_parameter``)."""
    new_state = event_data["new_state"]
    return new_state is not None and "reef_parameter" in new_state.attributes


# =============================================================================
# Regulator
# =============================================================================


class DoseRegulator:
    """Assisted dosing of the channels of the dosing pumps of a config entry."""

    def __init__(
        self,
        hass: HomeAssistant,
        coordinator: AquaMedicCoordinator,
        store: RegulationStore,
    ) -> None:
        self.hass = hass
        self.coordinator = coordinator
        self.store = store
        self._unsubs: list[CALLBACK_TYPE] = []

    # ---- lifecycle -------------------------------------------------------

    async def async_start(self) -> None:
        """Follow the reeftank chemistry sensors, and catch up with them."""
        self._unsubs.append(
            self.hass.bus.async_listen(
                EVENT_STATE_CHANGED,
                self._reeftank_changed,
                event_filter=_is_chemistry_change,
            )
        )
        for did, channel in self.heads():
            self.refresh_status(did, channel)
        await self.async_sync_reeftank()
        await self.store.async_save()

    @callback
    def async_stop(self) -> None:
        while self._unsubs:
            self._unsubs.pop()()

    def now(self) -> datetime:
        return dt_util.now()

    # ---- pump ------------------------------------------------------------

    def _attrs(self, did: str) -> dict[str, Any]:
        dev = (self.coordinator.data or {}).get(did)
        return dev.attrs if dev is not None and dev.attrs else {}

    def heads(self) -> list[tuple[str, int]]:
        """Channels of the dosing pumps of the entry, their state created."""
        out: list[tuple[str, int]] = []
        for did, dev in (self.coordinator.data or {}).items():
            for channel in channels_of(channel_count(dev.product_key, dev.attrs)):
                self.store.head(did, channel)
                out.append((did, channel))
        return out

    def head_state(self, did: str, channel: int) -> HeadState:
        return self.store.head(did, channel)

    def current_dose(self, did: str, channel: int) -> float:
        """Daily dose of a channel (mL/day): its table over its interval."""
        attrs = self._attrs(did)
        return round(
            daily_average_ml(
                channel_doses(attrs, channel), channel_interval(attrs, channel)
            ),
            2,
        )

    @callback
    def log_dosed(self, did: str, channel: int, when: datetime, volume: float) -> None:
        """Count a volume the table dosed (doser_stock.DoserTracker)."""
        key = head_key(did, channel)
        if key not in self.store.heads or volume <= 0:
            return
        state = self.store.heads[key]
        day = when.date().isoformat()
        state.daily[day] = round(state.daily.get(day, 0.0) + volume, 3)
        self.store.async_delay_save()

    def _device_ids(self, did: str) -> set[str]:
        device = dr.async_get(self.hass).async_get_device(identifiers={(DOMAIN, did)})
        return {device.id} if device is not None else set()

    def volume(self, did: str, channel: int) -> tuple[float | None, str | None]:
        """Water volume (L) and where it comes from: the user's, else the
        reeftank aquarium the pump is placed in."""
        settings = self.head_state(did, channel).settings
        if settings.tank_volume > 0:
            return settings.tank_volume, "user"
        devices = self._device_ids(did)
        for entity in er.async_get(self.hass).entities.values():
            if entity.platform != REEFTANK_DOMAIN or not str(entity.unique_id).endswith(
                f"_{REEFTANK_VOLUME_KEY}"
            ):
                continue
            state = self.hass.states.get(entity.entity_id)
            if state is None or not reeftank_linked(state.attributes, devices):
                continue
            try:
                value = float(state.state)
            except ValueError:
                continue
            if math.isfinite(value) and value > 0:
                return round(value, 1), "reeftank"
        return None, None

    def reeftank_chemistry(self, did: str, parameter: str) -> State | None:
        """The reeftank sensor of a chemistry in the pump's aquarium."""
        devices = self._device_ids(did)
        for entity in er.async_get(self.hass).entities.values():
            if entity.platform != REEFTANK_DOMAIN:
                continue
            state = self.hass.states.get(entity.entity_id)
            if state is None or state.attributes.get("reef_parameter") != parameter:
                continue
            if reeftank_linked(state.attributes, devices):
                return state
        return None

    def measured_value(self, did: str, channel: int) -> tuple[float | None, str | None]:
        """Latest result of the channel's parameter and where it comes from."""
        parameter = self.head_state(did, channel).settings.parameter
        series = self.store.series(did, parameter)
        if not series:
            return None, None
        last = series[-1]
        return last.value, (
            REEFTANK_DOMAIN if last.source == REEFTANK_SOURCE else "manual"
        )

    # ---- settings --------------------------------------------------------

    async def async_set(self, did: str, channel: int, key: str, value: Any) -> None:
        """Change a setting of a channel, then recompute its state."""
        state = self.head_state(did, channel)
        state.settings.set(key, value)
        if key == "mode":
            state.proposal = None
            if value == "assisted":
                self._sync_parameter(did, state.settings.parameter)
        if key == "parameter":
            self._sync_parameter(did, state.settings.parameter)
        if key in _PROPOSAL_SETTINGS | {"mode"} and state.settings.mode == "assisted":
            self._propose(did, channel)
        self.refresh_status(did, channel)
        await self.store.async_save()
        self.store.notify()

    # ---- tests -----------------------------------------------------------

    async def async_record(
        self,
        did: str,
        channel: int,
        value: float | None = None,
        parameter: str | None = None,
        at: datetime | None = None,
        test: str | None = None,
        amount: float | None = None,
    ) -> dict[str, Any]:
        """Record a test result for a channel and react to it.

        The result is ``value``, or worked out from the ``amount`` of reagent
        used with a catalog water test (``test``, the channel's by default);
        otherwise the one prepared on the channel. In assisted mode, a new
        dose is proposed.
        """
        settings = self.head_state(did, channel).settings
        source = "manual"
        if value is not None and amount is not None:
            raise ValueError("give either a value or an amount of reagent")
        if amount is not None:
            test = test or settings.test_kit
            if test == MANUAL or test not in WATER_TESTS:
                raise ValueError(f"unknown water test {test!r}")
            parameter = parameter or WATER_TESTS[test].parameter
            if WATER_TESTS[test].parameter != parameter:
                raise ValueError(f"water test {test!r} does not test {parameter}")
            low, high = SETTING_BOUNDS["measurement"]
            value = min(
                max(
                    round(
                        test_value(test, float(amount)) or 0.0,
                        decimals(PARAMETERS[parameter].step),
                    ),
                    low,
                ),
                high,
            )
            source = test
        elif value is None:
            kit = settings.kit_measurement()
            value = settings.measurement if kit is None else kit
            source = settings.test_kit
        parameter = parameter or settings.parameter
        if parameter not in PARAMETERS:
            raise ValueError(f"unknown parameter {parameter!r}")
        result = self._record_test(
            did, channel, float(value), parameter, at or self.now(), source
        )
        self.store.prune_series(self.now())
        self.head_state(did, channel).prune(self.now())
        await self._async_changed(did)
        return result

    def _record_test(
        self,
        did: str,
        channel: int,
        value: float,
        parameter: str,
        at: datetime,
        source: str = "manual",
    ) -> dict[str, Any]:
        """Add a result to the pump's series, checked against what the
        history of a channel regulated on it predicts, then propose."""
        series = self.store.series(did, parameter)
        measurement = Measurement(
            at=at, parameter=parameter, value=value, source=source
        )
        result: dict[str, Any] = {"recorded": True, "suspect": False}
        regulated = self._regulated_channels(did, parameter)
        previous = max(series, key=lambda m: m.at) if series else None
        check = regulated[0] if regulated else None
        if check is not None and previous is not None and previous.at < at:
            settings = self.head_state(did, check).settings
            volume, _ = self.volume(did, check)
            if volume and settings.potency > 0:
                effect = effect_per_ml(settings.potency, volume)
                dosed = self._dosed_fn(did, check)
                if (
                    previous.suspect
                    and abs(previous.value - value) <= settings.tolerance
                ):
                    # Confirmed by a second test: the jump is real
                    previous.suspect = False
                else:
                    measurement.suspect = is_suspect(
                        previous,
                        value,
                        at,
                        estimate_consumption(series, dosed, effect),
                        dosed(previous.at, at),
                        effect,
                        settings.tolerance,
                    )
        result["suspect"] = measurement.suspect
        series.append(measurement)
        series.sort(key=lambda m: m.at)
        for regulated_channel in regulated:
            self._propose(did, regulated_channel)
            self.refresh_status(did, regulated_channel)
        return result

    def _find_measurement(
        self, did: str, channel: int, at: datetime, parameter: str | None
    ) -> Measurement:
        """The result of a channel's parameter taken at ``at`` (to the second).

        @raise ValueError: no such result
        """
        parameter = parameter or self.head_state(did, channel).settings.parameter
        stamp = int(at.timestamp())
        for measurement in self.store.series(did, parameter):
            if int(measurement.at.timestamp()) == stamp:
                return measurement
        raise ValueError(f"no {parameter} result at {at.isoformat()}")

    async def async_update_measurement(
        self,
        did: str,
        channel: int,
        at: datetime,
        value: float | None = None,
        new_at: datetime | None = None,
        parameter: str | None = None,
    ) -> dict[str, Any]:
        """Correct a result (its value, its date); the proposal follows.

        @raise ValueError: no such result
        """
        measurement = self._find_measurement(did, channel, at, parameter)
        old_at = measurement.at
        if value is not None:
            measurement.value = float(value)
            measurement.suspect = False
        if new_at is not None:
            measurement.at = new_at
        self.store.series(did, measurement.parameter).sort(key=lambda m: m.at)
        changes: dict[str, Any] = {}
        if value is not None:
            changes["value"] = float(value)
        if new_at is not None:
            changes["new_at"] = new_at
        if changes:
            await self._async_forward(
                did, measurement, old_at, "water_test_update", changes
            )
        return await self._async_history_changed(did, measurement.parameter)

    async def async_delete_measurement(
        self, did: str, channel: int, at: datetime, parameter: str | None = None
    ) -> dict[str, Any]:
        """Remove a result (a test done wrong); the proposal follows.

        @raise ValueError: no such result
        """
        measurement = self._find_measurement(did, channel, at, parameter)
        self.store.series(did, measurement.parameter).remove(measurement)
        await self._async_forward(
            did, measurement, measurement.at, "water_test_delete", {}
        )
        return await self._async_history_changed(did, measurement.parameter)

    async def _async_history_changed(self, did: str, parameter: str) -> dict[str, Any]:
        for channel in self._regulated_channels(did, parameter):
            self._propose(did, channel)
            self.refresh_status(did, channel)
        await self._async_changed(did)
        return {"ok": True, "measurements": len(self.store.series(did, parameter))}

    async def _async_forward(
        self,
        did: str,
        measurement: Measurement,
        at: datetime,
        service: str,
        data: dict[str, Any],
    ) -> None:
        """A result that came from reeftank is changed there too, or the
        next sync would bring it back as it was."""
        if measurement.source != REEFTANK_SOURCE:
            return
        await self._async_call_reeftank(
            did, measurement.parameter, service, {"at": at, **data}
        )

    async def _async_call_reeftank(
        self, did: str, parameter: str, service: str, data: dict[str, Any]
    ) -> None:
        if not self.hass.services.has_service(REEFTANK_DOMAIN, service):
            return
        own = self.reeftank_chemistry(did, parameter)
        aquarium = own.attributes.get("aquarium") if own is not None else None
        if own is None or not aquarium:
            return
        if "value" in data:
            # Back in the unit reeftank counts the parameter in
            factor = reeftank_factor(own.attributes, _own_unit(parameter))
            data = {**data, "value": round(data["value"] / factor, 9)}
        await self.hass.services.async_call(
            REEFTANK_DOMAIN,
            service,
            {"aquarium": aquarium, "parameter": parameter, **data},
            blocking=True,
        )

    # ---- reeftank --------------------------------------------------------

    def _regulated_channels(self, did: str, parameter: str) -> list[int]:
        """Channels of a pump in assisted mode on a parameter."""
        return [
            channel
            for (head_did, channel) in self.heads()
            if head_did == did
            and (settings := self.head_state(did, channel).settings).mode == "assisted"
            and settings.parameter == parameter
        ]

    @callback
    def _reeftank_changed(self, event: Event[EventStateChangedData]) -> None:
        new_state = event.data["new_state"]
        assert new_state is not None  # see _is_chemistry_change
        parameter = new_state.attributes.get("reef_parameter")
        if not isinstance(parameter, str):
            return
        for did in {did for did, _ in self.heads()}:
            if not self._regulated_channels(did, parameter):
                continue
            own = self.reeftank_chemistry(did, parameter)
            if own is not None and own.entity_id == event.data["entity_id"]:
                if self._sync(did, parameter, own):
                    self.hass.async_create_task(self._async_changed(did))

    def _sync_parameter(self, did: str, parameter: str) -> bool:
        own = self.reeftank_chemistry(did, parameter)
        return own is not None and self._sync(did, parameter, own)

    async def async_sync_reeftank(self) -> bool:
        """Sync every regulated parameter from reeftank; whether any changed."""
        changed = False
        for did, channel in self.heads():
            settings = self.head_state(did, channel).settings
            if settings.mode == "assisted":
                changed = self._sync_parameter(did, settings.parameter) or changed
        return changed

    def _sync(self, did: str, parameter: str, state: State) -> bool:
        """Follow the results of reeftank (see regulation_core.follow_reeftank)."""
        changed, new = follow_reeftank(
            self.store.series(did, parameter),
            listed_tests(state.attributes, parameter, _own_unit(parameter)),
        )
        regulated = self._regulated_channels(did, parameter)
        if not regulated:
            return False
        for at, value in new:
            self._record_test(did, regulated[0], value, parameter, at, REEFTANK_SOURCE)
        if changed and not new:
            for channel in regulated:
                self._propose(did, channel)
                self.refresh_status(did, channel)
        return changed or bool(new)

    async def _async_changed(self, did: str) -> None:
        del did
        await self.store.async_save()
        self.store.notify()

    # ---- proposal --------------------------------------------------------

    def _dosed_fn(
        self, did: str, channel: int
    ) -> Callable[[datetime, datetime], float]:
        state = self.head_state(did, channel)
        fallback = self.current_dose(did, channel)
        now = self.now()

        def dosed(start: datetime, end: datetime) -> float:
            return dosed_between(start, end, state.daily, fallback, now)

        return dosed

    def _propose(self, did: str, channel: int) -> None:
        """Propose a daily dose from the last valid result."""
        state = self.head_state(did, channel)
        settings = state.settings
        volume, _ = self.volume(did, channel)
        if not volume or settings.potency <= 0 or settings.mode != "assisted":
            state.proposal = None
            return
        tested = self.store.series(did, settings.parameter)
        same = [m for m in tested if not m.suspect]
        # The last test is in doubt: wait for the retest
        if not same or tested[-1].suspect:
            state.proposal = None
            return
        effect = effect_per_ml(settings.potency, volume)
        proposal = propose_dose(
            target=settings.target,
            tolerance=settings.tolerance,
            correction_days=settings.correction_days,
            max_change_pct=settings.max_change_pct,
            max_rate=PARAMETERS[settings.parameter].max_rate,
            measured=same[-1].value,
            current_dose=self.current_dose(did, channel),
            consumption=estimate_consumption(
                same, self._dosed_fn(did, channel), effect
            ),
            effect=effect,
            at=self.now(),
            max_dose=MAX_DAILY_DOSE_ML,
            step=DOSE_STEP,
            test_days=usual_interval(same),
        )
        state.proposal = (
            proposal if proposal_worth_it(proposal) else confirmation(proposal)
        )
        state.details = {"last_proposal": proposal.as_dict()}

    async def async_apply(self, did: str, channel: int) -> float | None:
        """Send the pending proposal to the pump (rescaled table)."""
        state = self.head_state(did, channel)
        proposal = state.proposal
        if proposal is None:
            return None
        if not proposal.confirmed:
            await self.async_apply_dose(did, channel, proposal.dose)
        state.history.append(
            {
                "at": self.now().isoformat(),
                "from": proposal.current,
                "to": proposal.dose,
                "action": "confirmed" if proposal.confirmed else "applied",
            }
        )
        state.proposal = None
        state.prune(self.now())
        self.refresh_status(did, channel)
        await self._async_changed(did)
        return proposal.dose

    async def async_apply_dose(self, did: str, channel: int, dose: float) -> None:
        """Set the daily dose of a channel: its table rescaled at its times.

        With an interval, the pump doses one day out of interval + 1: the
        table holds the daily dose times that.

        @raise ValueError: no table to rescale, or a dose it cannot hold
        """
        attrs = self._attrs(did)
        total = round(dose * (channel_interval(attrs, channel) + 1))
        try:
            doses = scale_doses(channel_doses(attrs, channel), total)
            payload = build_control_payload(channel, doses, attrs)
        except ValueError as err:
            raise ValueError(str(err)) from err
        if payload:
            await self.coordinator.async_control(did, payload)
            await self.coordinator.async_request_refresh()

    async def async_dismiss(self, did: str, channel: int) -> None:
        """Forget the pending proposal."""
        state = self.head_state(did, channel)
        if state.proposal is not None:
            state.history.append(
                {
                    "at": self.now().isoformat(),
                    "from": state.proposal.current,
                    "to": state.proposal.dose,
                    "action": "dismissed",
                }
            )
        state.proposal = None
        self.refresh_status(did, channel)
        await self._async_changed(did)

    # ---- dose advice for reeftank ---------------------------------------

    def _supplement_name(self, did: str, channel: int) -> str | None:
        """What the channel doses, as the catalog names it."""
        store = getattr(self.coordinator, "doser_store", None)
        if store is None:
            return None
        known = supplement_by_uid(self.hass, store.get(did, channel).supplement)
        name = known.get("fullname") if known is not None else None
        return name if isinstance(name, str) and name else None

    def _repropose_if_moved(self, did: str, channel: int) -> bool:
        """Work the pending proposal of a channel out again when the dose of
        its table is no longer the one it started from; whether it was."""
        state = self.head_state(did, channel)
        if not dose_moved(state.proposal, self.current_dose(did, channel)):
            return False
        self._propose(did, channel)
        self.refresh_status(did, channel)
        return True

    def _pump_name(self, did: str) -> str:
        dev = (self.coordinator.data or {}).get(did)
        return str(dev.name) if dev is not None else did

    async def async_advise(
        self, aquarium_id: str, parameter: str
    ) -> list[dict[str, Any]]:
        """What the channels regulated on a chemistry make of its last test
        in a reeftank aquarium: the dose proposed, confirmed, or a test to
        do again (reeftank's dose advisors; ids are
        ``<did>:<channel>:<token>``).

        Only the pumps placed in that aquarium answer. Reeftank asks right
        after recording a test: it is taken in here if the change of the
        sensor has not brought it yet, the answer does not depend on which
        comes first.
        """
        advices: list[dict[str, Any]] = []
        changed = False
        for did in sorted({did for did, _ in self.heads()}):
            channels = self._regulated_channels(did, parameter)
            if not channels:
                continue
            own = self.reeftank_chemistry(did, parameter)
            if own is None or own.attributes.get("aquarium") != aquarium_id:
                continue
            changed = self._sync(did, parameter, own) or changed
            for channel in channels:
                # A dose changed on the pump since the proposal: it is worked
                # out again, from the dose the channel has now
                changed = self._repropose_if_moved(did, channel) or changed
                state = self.head_state(did, channel)
                advice = dose_advice(
                    f"{did}:{channel}",
                    state.status,
                    state.proposal,
                    self.current_dose(did, channel),
                    self._pump_name(did),
                    channel,
                    self._supplement_name(did, channel),
                )
                if advice is not None:
                    advices.append(advice)
        if changed:
            await self.store.async_save()
            self.store.notify()
        return advices

    async def async_apply_advice(self, advice_id: str) -> dict[str, Any]:
        """Send the dose an advice proposed to the pump, if it is still the
        pending proposal of its channel (``stale`` otherwise: nothing sent).

        @raise ValueError: the table of the channel cannot hold the dose
        """
        ident, token = split_advice_id(advice_id)
        did, _sep, number = ident.rpartition(":")
        channel = int(number) if number.isdigit() else 0
        if (did, channel) not in self.heads():
            return {"applied": False, "status": "unknown"}
        state = self.head_state(did, channel)
        proposal = state.proposal
        refused = apply_verdict(
            state.status, proposal, token, self.current_dose(did, channel)
        )
        if refused is not None or proposal is None:
            # Not the dose the user was shown: nothing is sent
            if self._repropose_if_moved(did, channel):
                await self._async_changed(did)
            return {"applied": False, "status": refused or "stale"}
        dose = await self.async_apply(did, channel)
        if proposal.confirmed:
            # Nothing to send: the current dose was the right one
            return {"applied": False, "status": "confirmed", "dose": dose}
        return {"applied": True, "status": "applied", "dose": dose}

    # ---- status ----------------------------------------------------------

    def missing(self, did: str, channel: int) -> list[str]:
        settings = self.head_state(did, channel).settings
        missing: list[str] = []
        if self.volume(did, channel)[0] is None:
            missing.append("tank_volume")
        if settings.potency <= 0:
            missing.append("potency")
        return missing

    def refresh_status(self, did: str, channel: int) -> None:
        """Compute the status and the details of a channel."""
        state = self.head_state(did, channel)
        last = {k: v for k, v in state.details.items() if k == "last_proposal"}
        if state.settings.mode != "assisted":
            state.status, state.details = "off", {}
            return
        missing = self.missing(did, channel)
        series = self.store.series(did, state.settings.parameter)
        if missing:
            state.status, state.details = "not_configured", {"missing": missing}
        elif not series:
            state.status, state.details = "waiting_data", last
        elif series[-1].suspect:
            state.status, state.details = "retest_suggested", last
        elif state.proposal is not None:
            state.status = "dose_confirmed" if state.proposal.confirmed else "proposal"
            state.details = last
        else:
            state.status, state.details = "in_range", last


def get_regulator(coordinator: Any) -> DoseRegulator | None:
    """The regulator of a coordinator, None without a dosing pump."""
    regulator = getattr(coordinator, "regulation", None)
    return regulator if isinstance(regulator, DoseRegulator) else None


# =============================================================================
# Dose advisor (reeftank asks what dose a test leads to)
# =============================================================================


def _regulators(hass: HomeAssistant) -> dict[str, DoseRegulator]:
    """The regulators of the entries holding a dosing pump, by entry id."""
    found: dict[str, DoseRegulator] = {}
    for entry_id, coordinator in (hass.data.get(DOMAIN) or {}).items():
        regulator = get_regulator(coordinator)
        if regulator is not None:
            found[str(entry_id)] = regulator
    return found


@callback
def async_register_advisor(hass: HomeAssistant) -> None:
    """Offer the dose advice of the Reefdoser channels to reeftank.

    Reeftank (optional, nothing imported from it) asks the advisors
    registered in ``hass.data[DOSE_ADVISORS]`` what to make of a test it
    records, and sends back the advice the user accepted. Ids are
    ``<entry id>:<did>:<channel>:<token>``.
    """

    async def advise(aquarium_id: str, parameter: str) -> list[dict[str, Any]]:
        advices: list[dict[str, Any]] = []
        for entry_id, regulator in _regulators(hass).items():
            for advice in await regulator.async_advise(aquarium_id, parameter):
                advices.append({**advice, "id": f"{entry_id}:{advice['id']}"})
        return advices

    async def apply(advice_id: str) -> dict[str, Any]:
        entry_id, _sep, own = advice_id.partition(":")
        regulator = _regulators(hass).get(entry_id)
        if regulator is None:
            return {"applied": False, "status": "unknown"}
        return await regulator.async_apply_advice(own)

    hass.data.setdefault(DOSE_ADVISORS, {})[DOMAIN] = {
        "advise": advise,
        "apply": apply,
    }


@callback
def async_unregister_advisor(hass: HomeAssistant) -> None:
    """Withdraw the advisor once no dosing pump is left."""
    advisors = hass.data.get(DOSE_ADVISORS)
    if isinstance(advisors, dict) and not _regulators(hass):
        cast(dict[str, Any], advisors).pop(DOMAIN, None)
