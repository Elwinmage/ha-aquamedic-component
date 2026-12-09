"""Number platform for Aqua Medic SmartDrift pumps."""

from __future__ import annotations

import logging
from dataclasses import dataclass
from typing import Any, ClassVar

from homeassistant.components.number import (
    NumberDeviceClass,
    NumberEntity,
    NumberEntityDescription,
    NumberMode,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import EntityCategory, UnitOfTime, UnitOfVolume
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import (
    DC_RUNNER_PRODUCT_KEY,
    DC_SKIMMER_PRODUCT_KEY,
    DOMAIN,
    SMARTDRIFT_PRODUCT_KEY,
)
from .coordinator import AquaMedicCoordinator
from .dose_regulation_entities import regulation_entities
from .doser import CHANNEL_COUNT, channel_count, channels_of, interval_attr
from .doser_stock import MAX_CONTAINER_ML, MAX_STOCK_ALERT_DAYS
from .entity import AquaMedicDoserEntity, AquaMedicEntity, AquaMedicMaintenanceEntity
from .maintenance import MaintenanceTask, get_store, tasks_for_device

_LOGGER = logging.getLogger(__name__)


def _is_on(value: object) -> bool:
    """A Gizwits boolean, which the cloud may answer as 0/1 or true/false."""
    if isinstance(value, str):
        return value.strip().lower() in ("1", "true")
    return bool(value)


@dataclass(frozen=True, kw_only=True)
class AquaMedicNumberDescription(NumberEntityDescription):
    attr: str = ""
    gated_by_0_10v: bool = False
    # The EcoDrift / SmartDrift firmware rewrites the flow from the active
    # time slot within seconds while its timer is on, so a manual flow is
    # only possible with TimerON off (confirmed on a SmartDrift 11.1).
    gated_by_timer: bool = False
    # Attribute sent together with this one, with its current value. The
    # EcoDrift / SmartDrift firmware ignores a write that changes only the
    # flow; the app always sends the frequency along with it.
    companion_attr: str = ""
    # Channel of a dosing pump the number belongs to (0: the whole device),
    # published as the `channel` attribute (see switch.py).
    channel: int = 0


NUMBER_DESCRIPTIONS: tuple[AquaMedicNumberDescription, ...] = (
    AquaMedicNumberDescription(
        key="flow",
        translation_key="flow",
        attr="Flow",
        # The pump clamps anything lower to 30 % (EcoDrift 4.3 / 8.3).
        native_min_value=30,
        native_max_value=100,
        native_step=1,
        native_unit_of_measurement="%",
        icon="mdi:water-percent",
        mode=NumberMode.SLIDER,
        gated_by_0_10v=True,
        gated_by_timer=True,
        companion_attr="Frequency",
    ),
    AquaMedicNumberDescription(
        key="frequency",
        translation_key="frequency",
        attr="Frequency",
        native_min_value=0,
        native_max_value=100,
        native_step=1,
        native_unit_of_measurement="%",
        icon="mdi:sine-wave",
        mode=NumberMode.SLIDER,
    ),
    AquaMedicNumberDescription(
        key="feed_time",
        translation_key="feed_time",
        attr="FeedTime",
        native_min_value=1,
        native_max_value=60,
        native_step=1,
        native_unit_of_measurement=UnitOfTime.MINUTES,
        device_class=NumberDeviceClass.DURATION,
        icon="mdi:timer-sand",
        mode=NumberMode.BOX,
        entity_category=EntityCategory.CONFIG,
    ),
)

# DC Runner return pump: single speed control (attr Flow).
# min=30 enforced: below 30% the DC Runner motor may stall.
DC_RUNNER_NUMBER_DESCRIPTIONS: tuple[AquaMedicNumberDescription, ...] = (
    AquaMedicNumberDescription(
        key="flow",
        translation_key="flow",
        attr="Flow",
        native_min_value=30,
        native_max_value=100,
        native_step=1,
        native_unit_of_measurement="%",
        icon="mdi:water-percent",
        mode=NumberMode.SLIDER,
        gated_by_0_10v=True,
    ),
)

# DC Skimmer numeric controls (attrs confirmed from a real datapoint capture).
# Motor_Speed: motor gear, 0 stops the motor; running range is 30-100%. min=30
# is enforced because below 30% the motor may stall — use the power switch to
# stop the pump.
DC_SKIMMER_NUMBER_DESCRIPTIONS: tuple[AquaMedicNumberDescription, ...] = (
    AquaMedicNumberDescription(
        key="motor_speed",
        translation_key="motor_speed",
        attr="Motor_Speed",
        native_min_value=30,
        native_max_value=100,
        native_step=1,
        native_unit_of_measurement="%",
        icon="mdi:speedometer",
        mode=NumberMode.SLIDER,
        gated_by_0_10v=True,
    ),
    AquaMedicNumberDescription(
        key="feed_time",
        translation_key="feed_time",
        attr="FeedTime",
        native_min_value=1,
        native_max_value=60,
        native_step=1,
        native_unit_of_measurement=UnitOfTime.MINUTES,
        device_class=NumberDeviceClass.DURATION,
        icon="mdi:timer-sand",
        mode=NumberMode.BOX,
        entity_category=EntityCategory.CONFIG,
    ),
    AquaMedicNumberDescription(
        key="auto_gears",
        translation_key="auto_gears",
        attr="AutoGears",
        native_min_value=0,
        native_max_value=100,
        native_step=1,
        native_unit_of_measurement="%",
        icon="mdi:speedometer-medium",
        mode=NumberMode.SLIDER,
        entity_category=EntityCategory.CONFIG,
    ),
    AquaMedicNumberDescription(
        key="auto_feed_time",
        translation_key="auto_feed_time",
        attr="AutoFeedTime",
        native_min_value=1,
        native_max_value=60,
        native_step=1,
        native_unit_of_measurement=UnitOfTime.MINUTES,
        device_class=NumberDeviceClass.DURATION,
        icon="mdi:timer-sand-complete",
        mode=NumberMode.BOX,
        entity_category=EntityCategory.CONFIG,
    ),
)


# Reefdoser. IntervalT<n> (0-30) is the number of days skipped between two
# dosing days: 0 doses every day, 1 every other day (Aqua Medic's "interval
# day", confirmed on an EVO 3 by the Aqua-Medic-Local project). Calib1 is the
# calibration amount (10-100).
def reefdoser_number_descriptions(
    channels: int,
) -> tuple[AquaMedicNumberDescription, ...]:
    """Numbers of a dosing pump with *channels* channels."""
    return (
        *(
            AquaMedicNumberDescription(
                key=f"doser_interval_{channel}",
                translation_key="doser_interval",
                translation_placeholders={"channel": str(channel)},
                channel=channel,
                attr=interval_attr(channel),
                native_min_value=0,
                native_max_value=30,
                native_step=1,
                native_unit_of_measurement=UnitOfTime.DAYS,
                icon="mdi:timer-cog-outline",
                mode=NumberMode.BOX,
                entity_category=EntityCategory.CONFIG,
            )
            for channel in channels_of(channels)
        ),
        AquaMedicNumberDescription(
            key="calibration_amount",
            translation_key="calibration_amount",
            attr="Calib1",
            native_min_value=10,
            native_max_value=100,
            native_step=1,
            icon="mdi:ruler",
            mode=NumberMode.BOX,
            entity_category=EntityCategory.CONFIG,
        ),
    )


REEFDOSER_NUMBER_DESCRIPTIONS = reefdoser_number_descriptions(CHANNEL_COUNT)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    coordinator: AquaMedicCoordinator = hass.data[DOMAIN][entry.entry_id]
    entities: list[NumberEntity] = []
    for did, dev in (coordinator.data or {}).items():
        if dev.product_key == SMARTDRIFT_PRODUCT_KEY:
            descs = NUMBER_DESCRIPTIONS
        elif dev.product_key == DC_RUNNER_PRODUCT_KEY:
            descs = DC_RUNNER_NUMBER_DESCRIPTIONS
        elif dev.product_key == DC_SKIMMER_PRODUCT_KEY:
            descs = DC_SKIMMER_NUMBER_DESCRIPTIONS
        elif channels := channel_count(dev.product_key, dev.attrs):
            descs = reefdoser_number_descriptions(channels)
            entities.append(AquaMedicDoserStockAlertNumber(coordinator, did))
            for channel in channels_of(channels):
                entities.append(
                    AquaMedicDoserContainerSizeNumber(coordinator, did, channel)
                )
                entities.append(
                    AquaMedicDoserContainerVolumeNumber(coordinator, did, channel)
                )
        else:
            continue
        for desc in descs:
            entities.append(AquaMedicNumberEntity(coordinator, did, desc))
        # One interval slider per applicable maintenance task.
        role = get_store(coordinator).get_role(did)
        for task in tasks_for_device(dev.product_key, role):
            entities.append(AquaMedicMaintenanceIntervalNumber(coordinator, did, task))
    # Assisted dosing of the channels of the dosing pumps
    entities.extend(regulation_entities(coordinator, "number"))
    async_add_entities(entities)


class AquaMedicNumberEntity(AquaMedicEntity, NumberEntity):  # type: ignore[misc]
    """Numeric entity backed by a Gizwits uint8 attribute.

    Flow becomes unavailable when the 0-10V switch is ON, or while the pump
    timer is on (the timer overwrites a manual flow).
    """

    def __init__(
        self,
        coordinator: AquaMedicCoordinator,
        did: str,
        description: AquaMedicNumberDescription,
    ) -> None:
        super().__init__(coordinator, did, description.key)
        self.entity_description = description
        self._desc = description

    @property
    def available(self) -> bool:  # type: ignore[override]
        dev = self._device
        if not (
            self.coordinator.last_update_success and dev is not None and dev.is_online
        ):
            return False
        if self._desc.gated_by_0_10v and self.coordinator.get_control_0_10v(self._did):
            return False
        return not (self._desc.gated_by_timer and _is_on(dev.get("TimerON")))

    @property
    def native_value(self) -> float | None:  # type: ignore[reportIncompatibleVariableOverride]
        val = self._gizwits_value(self._desc.attr)
        return float(val) if val is not None else None

    @property
    def extra_state_attributes(self) -> dict[str, Any] | None:  # type: ignore[reportIncompatibleVariableOverride]
        if not self._desc.channel:
            return None
        return {"channel": self._desc.channel, "reef_role": self._desc.translation_key}

    async def async_set_native_value(self, value: float) -> None:
        payload = {self._desc.attr: int(value)}
        companion = self._desc.companion_attr
        if companion:
            current = self._gizwits_value(companion)
            if current is not None:
                payload[companion] = int(current)
        await self.coordinator.async_control(self._did, payload)


class AquaMedicMaintenanceIntervalNumber(AquaMedicMaintenanceEntity, NumberEntity):  # type: ignore[misc]
    """Slider exposing the interval of one maintenance task.

    A thin facade over the persistent MaintenanceStore: `native_value` reads
    `store.get_interval(...)` and `async_set_native_value` writes it back. The
    matching button reads the same value when computing `days_left`.

    Storage is always in days; only this entity converts to and from the
    task's display unit. The unit is carried by the translation_key (and
    therefore by `reef_role`, e.g. "maint_skimmer_cup_clean_interval_weeks"),
    which is how ha-reef-card knows what the slider value means without an
    extra attribute.
    """

    _attr_icon = "mdi:calendar-range"
    _attr_entity_category = EntityCategory.CONFIG
    _attr_mode = NumberMode.SLIDER
    _attr_native_step = 1.0
    # Intervals are inherently integer; hide the trailing ".0" in the UI.
    _attr_suggested_display_precision = 0

    # Days-per-unit conversion factors. "days" must be listed explicitly,
    # otherwise a task declared in days silently falls back to the weekly
    # factor and is stored as weeks.
    _DAYS_PER_UNIT: ClassVar[dict[str, int]] = {"days": 1, "weeks": 7, "months": 30}

    def __init__(
        self,
        coordinator: AquaMedicCoordinator,
        did: str,
        task: MaintenanceTask,
    ) -> None:
        unit = task.unit
        super().__init__(
            coordinator,
            did,
            task,
            f"maint_{task.key}_interval",
            f"{task.translation_key}_interval_{unit}",
        )
        factor = self._DAYS_PER_UNIT.get(unit, 7)
        self._unit_factor = factor
        # No native_unit_of_measurement: the unit is part of the entity name
        # via the translation_key, so the same slider works for days, weeks
        # and months without asking HA to localise a custom unit string.
        self._attr_native_min_value = float(task.min_days // factor)
        self._attr_native_max_value = float(task.max_days // factor)

    @property
    def available(self) -> bool:  # type: ignore[override]
        return True

    @property
    def native_value(self) -> float | None:  # type: ignore[reportIncompatibleVariableOverride]
        """Return the stored interval (days) converted to the display unit."""
        days = self._store.get_interval(
            self._did, self._task.key, self._task.default_days
        )
        return float(days // self._unit_factor)

    async def async_set_native_value(self, value: float) -> None:
        """Persist the slider value as days (converted from the display unit)."""
        days = round(value) * self._unit_factor
        await self._store.async_set_interval(self._did, self._task.key, days)


# ── Reefdoser stock (kept by the integration, see doser_stock.py) ────────────


class AquaMedicDoserContainerSizeNumber(AquaMedicDoserEntity, NumberEntity):  # type: ignore[misc]
    """Size of a full bottle on a Reefdoser channel, in ml."""

    _attr_device_class = NumberDeviceClass.VOLUME
    _attr_native_unit_of_measurement = UnitOfVolume.MILLILITERS
    _attr_native_min_value = 0
    _attr_native_max_value = MAX_CONTAINER_ML
    _attr_native_step = 1
    _attr_mode = NumberMode.BOX
    _attr_icon = "mdi:bottle-tonic-outline"
    _attr_entity_category = EntityCategory.CONFIG

    _attr_translation_key = "doser_container_size"

    def __init__(
        self, coordinator: AquaMedicCoordinator, did: str, channel: int
    ) -> None:
        super().__init__(coordinator, did, channel)

    @property
    def native_value(self) -> float:  # type: ignore[reportIncompatibleVariableOverride]
        return float(self._stock.container_size)

    async def async_set_native_value(self, value: float) -> None:
        self._doser_store.set_container_size(self._did, self._channel, int(value))


class AquaMedicDoserContainerVolumeNumber(AquaMedicDoserEntity, NumberEntity):  # type: ignore[misc]
    """Volume left in the bottle of a Reefdoser channel, in ml.

    Taken down every minute by the doses of the table; set it again when the
    bottle is refilled or changed.
    """

    _attr_device_class = NumberDeviceClass.VOLUME
    _attr_native_unit_of_measurement = UnitOfVolume.MILLILITERS
    _attr_native_min_value = 0
    _attr_native_max_value = MAX_CONTAINER_ML
    _attr_native_step = 1
    _attr_mode = NumberMode.BOX
    _attr_icon = "mdi:cup-water"

    _attr_translation_key = "doser_container_volume"

    def __init__(
        self, coordinator: AquaMedicCoordinator, did: str, channel: int
    ) -> None:
        super().__init__(coordinator, did, channel)

    @property
    def native_value(self) -> float:  # type: ignore[reportIncompatibleVariableOverride]
        return round(self._stock.container_volume, 1)

    async def async_set_native_value(self, value: float) -> None:
        self._doser_store.set_container_volume(self._did, self._channel, value)


class AquaMedicDoserStockAlertNumber(AquaMedicDoserEntity, NumberEntity):  # type: ignore[misc]
    """Days of supplement left below which the heads of a Reefdoser warn."""

    _attr_native_unit_of_measurement = UnitOfTime.DAYS
    _attr_native_min_value = 0
    _attr_native_max_value = MAX_STOCK_ALERT_DAYS
    _attr_native_step = 1
    _attr_mode = NumberMode.BOX
    _attr_icon = "mdi:calendar-alert"
    _attr_entity_category = EntityCategory.CONFIG

    _attr_translation_key = "doser_stock_alert_days"

    def __init__(self, coordinator: AquaMedicCoordinator, did: str) -> None:
        super().__init__(coordinator, did)

    @property
    def native_value(self) -> float:  # type: ignore[reportIncompatibleVariableOverride]
        return float(self._doser_store.stock_alert_days(self._did))

    async def async_set_native_value(self, value: float) -> None:
        self._doser_store.set_stock_alert_days(self._did, int(value))
