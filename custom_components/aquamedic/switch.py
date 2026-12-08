"""Switch platform for Aqua Medic SmartDrift pumps."""

from __future__ import annotations

import logging
from dataclasses import dataclass
from enum import Enum, auto
from functools import cached_property
from typing import Any

from homeassistant.components.switch import SwitchEntity, SwitchEntityDescription
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import EntityCategory
from homeassistant.core import HomeAssistant
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.restore_state import RestoreEntity
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .catalog_runtime import catalog_entities
from .const import (
    DC_RUNNER_PRODUCT_KEY,
    DC_SKIMMER_PRODUCT_KEY,
    DOMAIN,
    SMARTDRIFT_PRODUCT_KEY,
)
from .coordinator import AquaMedicCoordinator
from .doser import CHANNEL_COUNT, channel_count, channels_of, run_attr, timer_attr
from .entity import (
    AquaMedicDoserEntity,
    AquaMedicEntity,
    AquaMedicMaintenanceEntity,
    build_device_info,
)
from .maintenance import MaintenanceTask, get_store, tasks_for_device

_LOGGER = logging.getLogger(__name__)


class _SwitchKind(Enum):
    GIZWITS = auto()
    LOCAL = auto()


@dataclass(frozen=True, kw_only=True)
class AquaMedicSwitchDescription(SwitchEntityDescription):
    attr: str = ""
    icon_off: str = ""
    kind: _SwitchKind = _SwitchKind.GIZWITS
    # Channel of a dosing pump the switch belongs to (0: the whole device).
    # Published as the `channel` attribute: the per-channel switches share
    # one translation key, so the card needs it to tell the heads apart.
    channel: int = 0


SWITCH_DESCRIPTIONS: tuple[AquaMedicSwitchDescription, ...] = (
    AquaMedicSwitchDescription(
        key="power",
        translation_key="power",
        attr="SwitchON",
        icon="mdi:power",
        icon_off="mdi:power-off",
    ),
    AquaMedicSwitchDescription(
        key="pulse_tide",
        translation_key="pulse_tide",
        attr="PulseTide",
        icon="mdi:wave",
        icon_off="mdi:sine-wave",
        entity_category=EntityCategory.CONFIG,
    ),
    AquaMedicSwitchDescription(
        key="feed_switch",
        translation_key="feed_switch",
        attr="FeedSwitch",
        icon="mdi:fish-off",
        icon_off="mdi:fish",
        entity_category=EntityCategory.CONFIG,
    ),
    AquaMedicSwitchDescription(
        key="timer_on",
        translation_key="timer_on",
        attr="TimerON",
        icon="mdi:timer",
        icon_off="mdi:timer-off",
        entity_category=EntityCategory.CONFIG,
    ),
    AquaMedicSwitchDescription(
        key="control_0_10v",
        translation_key="control_0_10v",
        attr="",
        kind=_SwitchKind.LOCAL,
        icon="mdi:tune-variant",
        icon_off="mdi:tune-variant",
        entity_category=EntityCategory.CONFIG,
    ),
)

# DC Runner return pump: power, feeding mode and 0-10V control
DC_RUNNER_SWITCH_DESCRIPTIONS: tuple[AquaMedicSwitchDescription, ...] = (
    AquaMedicSwitchDescription(
        key="power",
        translation_key="power",
        attr="SwitchON",
        icon="mdi:power",
        icon_off="mdi:power-off",
    ),
    AquaMedicSwitchDescription(
        key="feed_switch",
        translation_key="feed_switch",
        attr="FeedSwitch",
        icon="mdi:fish-off",
        icon_off="mdi:fish",
        entity_category=EntityCategory.CONFIG,
    ),
    AquaMedicSwitchDescription(
        key="control_0_10v",
        translation_key="control_0_10v",
        attr="",
        kind=_SwitchKind.LOCAL,
        icon="mdi:tune-variant",
        icon_off="mdi:tune-variant",
        entity_category=EntityCategory.CONFIG,
    ),
)

# DC Skimmer exposes power, feeding mode, timer/pause and 0-10V control
DC_SKIMMER_SWITCH_DESCRIPTIONS: tuple[AquaMedicSwitchDescription, ...] = (
    AquaMedicSwitchDescription(
        key="power",
        translation_key="power",
        attr="SwitchON",
        icon="mdi:power",
        icon_off="mdi:power-off",
    ),
    AquaMedicSwitchDescription(
        key="feed_switch",
        translation_key="feed_switch",
        attr="FeedSwitch",
        icon="mdi:fish-off",
        icon_off="mdi:fish",
        entity_category=EntityCategory.CONFIG,
    ),
    AquaMedicSwitchDescription(
        key="timer_on",
        translation_key="timer_on",
        attr="TimerON",
        icon="mdi:timer",
        icon_off="mdi:timer-off",
        entity_category=EntityCategory.CONFIG,
    ),
    AquaMedicSwitchDescription(
        key="control_0_10v",
        translation_key="control_0_10v",
        attr="",
        kind=_SwitchKind.LOCAL,
        icon="mdi:tune-variant",
        icon_off="mdi:tune-variant",
        entity_category=EntityCategory.CONFIG,
    ),
)


# Reefdoser EVO 5: main on/off (off stops all dosing), calibration mode, then
# per channel a manual run and the schedule on/off. The channel number is a
# translation placeholder so one translation key serves the five channels.
def reefdoser_switch_descriptions(
    channels: int,
) -> tuple[AquaMedicSwitchDescription, ...]:
    """Switches of a dosing pump with *channels* channels."""
    return (
        AquaMedicSwitchDescription(
            key="power",
            translation_key="power",
            attr="switch",
            icon="mdi:power",
            icon_off="mdi:power-off",
        ),
        AquaMedicSwitchDescription(
            key="calibration",
            translation_key="calibration",
            attr="CALSW",
            icon="mdi:ruler",
            entity_category=EntityCategory.CONFIG,
        ),
        *(
            AquaMedicSwitchDescription(
                key=f"doser_run_{channel}",
                translation_key="doser_run",
                translation_placeholders={"channel": str(channel)},
                channel=channel,
                attr=run_attr(channel),
                icon="mdi:eyedropper-variant",
                icon_off="mdi:eyedropper",
            )
            for channel in channels_of(channels)
        ),
        *(
            AquaMedicSwitchDescription(
                key=f"doser_timer_{channel}",
                translation_key="doser_timer",
                translation_placeholders={"channel": str(channel)},
                channel=channel,
                attr=timer_attr(channel),
                icon="mdi:timer",
                icon_off="mdi:timer-off",
                entity_category=EntityCategory.CONFIG,
            )
            for channel in channels_of(channels)
        ),
    )


REEFDOSER_SWITCH_DESCRIPTIONS = reefdoser_switch_descriptions(CHANNEL_COUNT)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    coordinator: AquaMedicCoordinator = hass.data[DOMAIN][entry.entry_id]
    entities: list[SwitchEntity] = []
    for did, dev in (coordinator.data or {}).items():
        if dev.product_key == SMARTDRIFT_PRODUCT_KEY:
            descs = SWITCH_DESCRIPTIONS
        elif dev.product_key == DC_RUNNER_PRODUCT_KEY:
            descs = DC_RUNNER_SWITCH_DESCRIPTIONS
        elif dev.product_key == DC_SKIMMER_PRODUCT_KEY:
            descs = DC_SKIMMER_SWITCH_DESCRIPTIONS
        elif channels := channel_count(dev.product_key, dev.attrs):
            descs = reefdoser_switch_descriptions(channels)
            entities.extend(
                AquaMedicDoserMonitoringSwitch(coordinator, did, channel)
                for channel in channels_of(channels)
            )
        else:
            continue
        for desc in descs:
            if desc.kind is _SwitchKind.LOCAL:
                entities.append(AquaMedicLocalSwitchEntity(coordinator, did, desc))
            else:
                entities.append(AquaMedicSwitchEntity(coordinator, did, desc))
        # One notification opt-out per applicable maintenance task.
        role = get_store(coordinator).get_role(did)
        for task in tasks_for_device(dev.product_key, role):
            entities.append(AquaMedicMaintenanceNotifySwitch(coordinator, did, task))
    # Automatic update of the supplements catalog, on the entry hosting it
    entities.extend(catalog_entities(hass, entry, DOMAIN, "switch"))  # type: ignore[arg-type]
    async_add_entities(entities)


# ── Gizwits switch ────────────────────────────────────────────────────────────


class AquaMedicSwitchEntity(AquaMedicEntity, SwitchEntity):  # type: ignore[misc]
    """Boolean switch backed by a Gizwits bool attribute."""

    def __init__(
        self,
        coordinator: AquaMedicCoordinator,
        did: str,
        description: AquaMedicSwitchDescription,
    ) -> None:
        super().__init__(coordinator, did, description.key)
        self.entity_description = description
        self._desc = description

    @property
    def available(self) -> bool:  # type: ignore[override]
        dev = self._device
        # is_online is bool | None: None means "unknown" → treat as available (optimistic).
        return bool(
            self.coordinator.last_update_success
            and dev is not None
            and dev.is_online is not False
        )

    @property
    def is_on(self) -> bool | None:  # type: ignore[reportIncompatibleVariableOverride]
        val = self._gizwits_value(self._desc.attr)
        return bool(val) if val is not None else None

    @property
    def icon(self) -> str | None:  # type: ignore[reportIncompatibleVariableOverride]
        if self.is_on:
            return self._desc.icon or None
        return self._desc.icon_off or self._desc.icon or None

    @property
    def extra_state_attributes(self) -> dict[str, Any] | None:  # type: ignore[reportIncompatibleVariableOverride]
        if not self._desc.channel:
            return None
        return {"channel": self._desc.channel, "reef_role": self._desc.translation_key}

    async def async_turn_on(self, **kwargs: Any) -> None:
        await self.coordinator.async_control(self._did, {self._desc.attr: 1})

    async def async_turn_off(self, **kwargs: Any) -> None:
        await self.coordinator.async_control(self._did, {self._desc.attr: 0})


# ── Local 0-10V switch ────────────────────────────────────────────────────────


class AquaMedicLocalSwitchEntity(  # type: ignore[misc, reportIncompatibleVariableOverride]
    CoordinatorEntity[AquaMedicCoordinator], RestoreEntity, SwitchEntity
):
    """Local switch stored in coordinator — not sent to Gizwits.

    Inherits directly from CoordinatorEntity + RestoreEntity + SwitchEntity
    to avoid the MRO conflicts that occur via AquaMedicEntity.

    ON  → 0-10V external control → Flow rate number entity disabled.
    OFF → normal API control     → Flow rate number entity enabled.
    """

    _attr_has_entity_name = True

    def __init__(
        self,
        coordinator: AquaMedicCoordinator,
        did: str,
        description: AquaMedicSwitchDescription,
    ) -> None:
        CoordinatorEntity.__init__(self, coordinator)  # type: ignore[arg-type]
        self._did = did
        self._desc = description
        self._attr_unique_id = f"{did}_{description.key}"
        self.entity_description = description

    @property
    def available(self) -> bool:  # type: ignore[override]
        return True

    @property
    def is_on(self) -> bool | None:  # type: ignore[reportIncompatibleVariableOverride]
        return self.coordinator.get_control_0_10v(self._did)

    @property
    def icon(self) -> str | None:  # type: ignore[reportIncompatibleVariableOverride]
        return self._desc.icon or "mdi:tune-variant"

    @cached_property
    def device_info(self) -> DeviceInfo:  # type: ignore[reportIncompatibleVariableOverride]
        """Build DeviceInfo.

        AquaMedicLocalSwitchEntity intentionally does NOT inherit from
        AquaMedicEntity (MRO conflict with SwitchEntity), so we cannot rely
        on the base class device_info. We reuse the shared builder so both
        register the device with the same model and model_id.
        """
        return build_device_info(self.coordinator, self._did)

    async def async_added_to_hass(self) -> None:
        """Restore last state on HA restart."""
        await super().async_added_to_hass()
        last = await self.async_get_last_state()
        if last and last.state not in ("unknown", "unavailable"):
            self.coordinator.set_control_0_10v(self._did, last.state == "on")

    async def async_turn_on(self, **kwargs: Any) -> None:
        self.coordinator.set_control_0_10v(self._did, True)
        self.async_write_ha_state()

    async def async_turn_off(self, **kwargs: Any) -> None:
        self.coordinator.set_control_0_10v(self._did, False)
        self.async_write_ha_state()


# ── Maintenance notification switch ───────────────────────────────────────────


class AquaMedicMaintenanceNotifySwitch(AquaMedicMaintenanceEntity, SwitchEntity):  # type: ignore[misc]
    """Switch enabling/disabling overdue alerts for one maintenance task.

    The value lives in the persistent MaintenanceStore next to `last_reset`
    and `interval_days`, and is mirrored as the `notify` attribute of the
    matching button, so the alert blueprint never has to correlate two
    entities.

    `reef_role` is "maint_<task>_notify", which tells it apart from the action
    button ("maint_<task>") and the interval number
    ("maint_<task>_interval_<unit>").
    """

    _attr_entity_category = EntityCategory.CONFIG

    def __init__(
        self,
        coordinator: AquaMedicCoordinator,
        did: str,
        task: MaintenanceTask,
    ) -> None:
        super().__init__(
            coordinator,
            did,
            task,
            f"maint_{task.key}_notify",
            f"{task.translation_key}_notify",
        )
        # State is mirrored into `_attr_is_on` / `_attr_icon` rather than
        # exposed through overridden properties: SwitchEntity declares both as
        # cached_property, so a plain property override fails pyright and
        # would cache a value that must change.
        self._attr_is_on = True
        self._attr_icon = "mdi:bell-ring"

    @property
    def available(self) -> bool:  # type: ignore[override]
        return True

    def _refresh_state(self) -> None:
        """Pull the current value from the store into the entity attributes."""
        enabled = self._store.get_notify(self._did, self._task.key)
        self._attr_is_on = enabled
        self._attr_icon = "mdi:bell-ring" if enabled else "mdi:bell-off"

    def _on_store_change(self) -> None:
        self._refresh_state()
        self.async_write_ha_state()

    async def async_added_to_hass(self) -> None:
        # Read the persisted value before Home Assistant writes the first
        # state, otherwise a muted task briefly shows up as enabled.
        self._refresh_state()
        await super().async_added_to_hass()

    async def async_turn_on(self, **kwargs: Any) -> None:
        await self._store.async_set_notify(self._did, self._task.key, True)

    async def async_turn_off(self, **kwargs: Any) -> None:
        await self._store.async_set_notify(self._did, self._task.key, False)


# ── Reefdoser stock monitoring (kept by the integration) ──────────────────────


class AquaMedicDoserMonitoringSwitch(AquaMedicDoserEntity, SwitchEntity):  # type: ignore[misc]
    """Whether the stock of a Reefdoser channel is followed.

    On, the card shows the bottle level and the days left, and warns when the
    supplement runs low; the volume is taken down either way.
    """

    _attr_icon = "mdi:bottle-tonic-skull-outline"
    _attr_entity_category = EntityCategory.CONFIG

    _attr_translation_key = "doser_stock_monitoring"

    def __init__(
        self, coordinator: AquaMedicCoordinator, did: str, channel: int
    ) -> None:
        super().__init__(coordinator, did, channel)

    @property
    def is_on(self) -> bool:  # type: ignore[reportIncompatibleVariableOverride]
        return self._stock.monitoring

    async def async_turn_on(self, **kwargs: Any) -> None:
        self._doser_store.set_monitoring(self._did, self._channel, True)

    async def async_turn_off(self, **kwargs: Any) -> None:
        self._doser_store.set_monitoring(self._did, self._channel, False)
