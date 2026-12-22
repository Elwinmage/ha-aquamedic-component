"""Entities of the assisted dosing of the Reefdoser EVO channels.

Per channel, on the pump's device, under the translation keys of the
ReefDose heads of ha-reefbeat-component (the card draws an EVO head with the
ReefDose dialogs, and finds them by these keys and the ``channel``
attribute):

- select  regulation_mode            off / assisted
- select  regulation_parameter       parameter regulated
- select  regulation_test_kit        water test (catalog) the result is read with
- number  regulation_reagent         reagent used by the test (mL or drops)
- number  regulation_reagent_left    the same, read as what is left in the syringe
- number  regulation_target ... regulation_correction_days (settings)
- number  regulation_measurement     test result to record
- button  regulation_record          record the test result
- button  regulation_apply           send the proposed dose to the pump
- button  regulation_dismiss         forget the proposed dose
- sensor  regulation_status          state of the regulation (enum)
- sensor  regulation_proposed_dose   proposed daily dose (mL)
- sensor  regulation_consumption     consumption (unit/day)
- sensor  regulation_last_measurement  last test result, with the history
- sensor  regulation_tank_volume_used  water volume used and its source

They read and write the RegulationStore, not the pump (but for "apply").
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from homeassistant.components.button import ButtonEntity
from homeassistant.components.number import NumberEntity, NumberMode
from homeassistant.components.select import SelectEntity
from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorStateClass,
)
from homeassistant.const import PERCENTAGE, EntityCategory, UnitOfTime, UnitOfVolume
from homeassistant.core import callback
from homeassistant.exceptions import HomeAssistantError

from .catalog_tables import MANUAL, PARAMETERS, WATER_TESTS, test_options
from .coordinator import AquaMedicCoordinator
from .dose_regulation import (
    MODES,
    SETTING_BOUNDS,
    STATUSES,
    DoseRegulator,
    HeadState,
    assisted_parameters,
    get_regulator,
)
from .entity import AquaMedicDoserEntity

# Results and dose changes listed in the attributes (card chart)
HISTORY_SHOWN = 60
# Syringe of the titration kits (mL)
SYRINGE_ML = 1.0


class RegulationEntity(AquaMedicDoserEntity):
    """An entity of the regulation of one channel."""

    _attr_entity_category = EntityCategory.CONFIG

    def __init__(
        self, coordinator: AquaMedicCoordinator, did: str, channel: int, key: str
    ) -> None:
        self._attr_translation_key = key
        self._key = key
        super().__init__(coordinator, did, channel)
        self._unsub_regulation: Callable[[], None] | None = None

    @property
    def regulator(self) -> DoseRegulator:
        regulator = get_regulator(self.coordinator)
        assert regulator is not None  # entities exist only with a regulator
        return regulator

    @property
    def state_data(self) -> HeadState:
        return self.regulator.head_state(self._did, self._channel)

    async def async_added_to_hass(self) -> None:
        await super().async_added_to_hass()
        self._unsub_regulation = self.regulator.store.async_add_listener(
            self._on_store_change
        )

    async def async_will_remove_from_hass(self) -> None:
        if self._unsub_regulation is not None:
            self._unsub_regulation()
            self._unsub_regulation = None
        await super().async_will_remove_from_hass()

    @callback
    def _handle_coordinator_update(self) -> None:
        # The table may have changed: the current dose with it
        self.async_write_ha_state()

    async def _async_set(self, key: str, value: Any) -> None:
        try:
            await self.regulator.async_set(self._did, self._channel, key, value)
        except ValueError as err:
            raise HomeAssistantError(str(err)) from err


# =============================================================================
# Settings
# =============================================================================


class RegulationSelect(RegulationEntity, SelectEntity):  # type: ignore[misc]
    """Mode or parameter of the regulation."""

    def __init__(
        self,
        coordinator: AquaMedicCoordinator,
        did: str,
        channel: int,
        key: str,
        setting: str,
        options: Callable[[], list[str]],
    ) -> None:
        super().__init__(coordinator, did, channel, key)
        self._setting = setting
        self._options = options

    @property
    def options(self) -> list[str]:  # type: ignore[reportIncompatibleVariableOverride]
        """A value set before the catalog changed stays shown."""
        offered = self._options()
        current = str(self.current_option)
        return offered if current in offered else [*offered, current]

    @property
    def current_option(self) -> str | None:  # type: ignore[reportIncompatibleVariableOverride]
        return str(getattr(self.state_data.settings, self._setting))

    async def async_select_option(self, option: str) -> None:
        await self._async_set(self._setting, option)


class RegulationModeSelect(RegulationSelect):
    """Regulation mode, the entry point of the feature (not a config)."""

    _attr_entity_category = None
    _attr_icon = "mdi:auto-mode"


class TitrationKitSelect(RegulationEntity, SelectEntity):  # type: ignore[misc]
    """Water test (catalog) the result is read with (``manual``: typed in).

    The options are the names of the products; a test whose table was not
    checked is marked with a warning sign (``verified: false``).
    """

    _attr_entity_category = None
    _attr_icon = "mdi:eyedropper"

    def _label(self, test_id: str) -> str:
        test = WATER_TESTS[test_id]
        return test.label if test.verified else f"{test.label} ⚠"

    def _labels(self) -> dict[str, str]:
        return {
            self._label(test_id): test_id
            for test_id in test_options(self.state_data.settings.parameter)
            if test_id != MANUAL
        }

    @property
    def options(self) -> list[str]:  # type: ignore[reportIncompatibleVariableOverride]
        options = [MANUAL, *self._labels()]
        current = str(self.current_option)
        return options if current in options else [*options, current]

    @property
    def current_option(self) -> str | None:  # type: ignore[reportIncompatibleVariableOverride]
        current = self.state_data.settings.test_kit
        return self._label(current) if current in WATER_TESTS else current

    def _extra_attributes(self) -> dict[str, Any]:
        test = WATER_TESTS.get(self.state_data.settings.test_kit)
        if test is None:
            return {}
        low, high = test.amounts()
        return {
            "test_id": test.id,
            "brand": test.brand,
            "name": test.name,
            "verified": test.verified,
            "amount_unit": test.amount_unit,
            "amount_min": low,
            "amount_max": high,
            "image": test.image,
            "thumb": test.thumb,
        }

    async def async_select_option(self, option: str) -> None:
        await self._async_set("test_kit", self._labels().get(option, option))


class RegulationNumber(RegulationEntity, NumberEntity):  # type: ignore[misc]
    """A numeric setting of the regulation."""

    _attr_mode = NumberMode.BOX

    def __init__(
        self,
        coordinator: AquaMedicCoordinator,
        did: str,
        channel: int,
        key: str,
        setting: str,
        step: float,
        unit: str | None = None,
        icon: str = "mdi:tune-vertical",
    ) -> None:
        super().__init__(coordinator, did, channel, key)
        self._setting = setting
        self._attr_native_min_value, self._attr_native_max_value = SETTING_BOUNDS[
            setting
        ]
        self._attr_native_step = step
        self._attr_native_unit_of_measurement = unit
        self._attr_icon = icon

    @property
    def native_value(self) -> float:  # type: ignore[reportIncompatibleVariableOverride]
        return float(getattr(self.state_data.settings, self._setting))

    async def async_set_native_value(self, value: float) -> None:
        await self._async_set(self._setting, value)


class ParameterNumber(RegulationNumber):
    """Setting expressed in the unit of the regulated parameter."""

    def __init__(self, *args: Any, per: str = "", **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self._per = per

    @property
    def native_unit_of_measurement(self) -> str | None:  # type: ignore[reportIncompatibleVariableOverride]
        return PARAMETERS[self.state_data.settings.parameter].unit + self._per

    @property
    def native_step(self) -> float:  # type: ignore[reportIncompatibleVariableOverride]
        return PARAMETERS[self.state_data.settings.parameter].step


class PotencyNumber(ParameterNumber):
    """Potency of the supplement, to its own step (0.001)."""

    @property
    def native_step(self) -> float:  # type: ignore[reportIncompatibleVariableOverride]
        return float(self._attr_native_step or 0.001)


class MeasurementNumber(ParameterNumber):
    """Test result typed in before pressing "record" (not a config)."""

    _attr_entity_category = None


class ReagentNumber(RegulationNumber):
    """Reagent used by the water test (not a config): unavailable while the
    result is typed in; unit and largest amount from the test's table."""

    _attr_entity_category = None

    def _test(self) -> Any:
        return WATER_TESTS.get(self.state_data.settings.test_kit)

    @property
    def available(self) -> bool:  # type: ignore[override]
        return self.state_data.settings.test_kit != MANUAL

    @property
    def native_unit_of_measurement(self) -> str | None:  # type: ignore[reportIncompatibleVariableOverride]
        test = self._test()
        return "drops" if test is not None and test.amount_unit == "drops" else "mL"

    @property
    def native_max_value(self) -> float:  # type: ignore[reportIncompatibleVariableOverride]
        test = self._test()
        return (
            test.amounts()[1] if test is not None else SETTING_BOUNDS["reagent_ml"][1]
        )


class ReagentLeftNumber(ReagentNumber):
    """The same reading, seen from the other side: what is left in the 1 mL
    syringe once the colour has changed, as its graduations show it. Nothing of
    its own is stored: it writes the reagent used, so both numbers always agree.

    Unavailable for a test counted in drops, or using more than one syringe.
    """

    @property
    def available(self) -> bool:  # type: ignore[reportIncompatibleVariableOverride]
        test = self._test()
        return (
            super().available
            and test is not None
            and test.amount_unit == "ml"
            and test.amounts()[1] <= SYRINGE_ML
        )

    @property
    def native_min_value(self) -> float:  # type: ignore[reportIncompatibleVariableOverride]
        return max(0.0, round(SYRINGE_ML - super().native_max_value, 3))

    @property
    def native_max_value(self) -> float:  # type: ignore[reportIncompatibleVariableOverride]
        test = self._test()
        low = test.amounts()[0] if test is not None else 0.0
        return round(SYRINGE_ML - low, 3)

    @property
    def native_value(self) -> float:  # type: ignore[reportIncompatibleVariableOverride]
        # Rounded: 1 - 0.65 is 0.35, not 0.35000000000000003
        return round(SYRINGE_ML - super().native_value, 3)

    async def async_set_native_value(self, value: float) -> None:
        await super().async_set_native_value(round(SYRINGE_ML - value, 3))


class TankVolumeNumber(RegulationNumber):
    """Water volume set by the user; 0 to find it automatically."""

    def _extra_attributes(self) -> dict[str, Any]:
        volume, source = self.regulator.volume(self._did, self._channel)
        return {"volume_used": volume, "volume_source": source}


# =============================================================================
# Actions
# =============================================================================


class RegulationButton(RegulationEntity, ButtonEntity):  # type: ignore[misc]
    """Record a test result, apply or dismiss the proposed dose."""

    _attr_entity_category = None

    def __init__(
        self,
        coordinator: AquaMedicCoordinator,
        did: str,
        channel: int,
        key: str,
        icon: str,
    ) -> None:
        super().__init__(coordinator, did, channel, key)
        self._attr_icon = icon

    async def async_press(self) -> None:
        regulator = self.regulator
        try:
            if self._key == "regulation_record":
                await regulator.async_record(self._did, self._channel)
            elif self._key == "regulation_apply":
                await regulator.async_apply(self._did, self._channel)
            else:
                await regulator.async_dismiss(self._did, self._channel)
        except ValueError as err:
            raise HomeAssistantError(str(err)) from err


# =============================================================================
# Results
# =============================================================================

Reader = Callable[[DoseRegulator, str, int], Any]


class RegulationSensor(RegulationEntity, SensorEntity):  # type: ignore[misc]
    """Result of the regulation."""

    _attr_entity_category = None

    def __init__(
        self,
        coordinator: AquaMedicCoordinator,
        did: str,
        channel: int,
        key: str,
        icon: str,
        value: Reader,
        unit: Reader | None = None,
        attributes: Reader | None = None,
        state_class: SensorStateClass | None = None,
        precision: int | None = None,
    ) -> None:
        super().__init__(coordinator, did, channel, key)
        self._attr_icon = icon
        self._value = value
        self._unit = unit
        self._attributes = attributes
        self._attr_state_class = state_class
        self._attr_suggested_display_precision = precision

    @property
    def native_value(self) -> Any:  # type: ignore[reportIncompatibleVariableOverride]
        return self._value(self.regulator, self._did, self._channel)

    @property
    def native_unit_of_measurement(self) -> str | None:  # type: ignore[reportIncompatibleVariableOverride]
        return (
            self._unit(self.regulator, self._did, self._channel) if self._unit else None
        )

    def _extra_attributes(self) -> dict[str, Any]:
        if self._attributes is None:
            return {}
        return self._attributes(self.regulator, self._did, self._channel)


class StatusSensor(RegulationSensor):
    """State of the regulation (translated enum)."""

    _attr_device_class = SensorDeviceClass.ENUM
    _attr_options = list(STATUSES)

    def __init__(
        self, coordinator: AquaMedicCoordinator, did: str, channel: int
    ) -> None:
        super().__init__(
            coordinator,
            did,
            channel,
            "regulation_status",
            "mdi:state-machine",
            lambda r, d, c: r.head_state(d, c).status,
            attributes=_status_attributes,
        )


def _status_attributes(
    regulator: DoseRegulator, did: str, channel: int
) -> dict[str, Any]:
    state = regulator.head_state(did, channel)
    settings = state.settings
    return {
        "mode": settings.mode,
        "parameter": settings.parameter,
        "unit": PARAMETERS[settings.parameter].unit,
        "target": settings.target,
        **state.details,
    }


def _proposed(regulator: DoseRegulator, did: str, channel: int) -> float | None:
    proposal = regulator.head_state(did, channel).proposal
    return proposal.dose if proposal else None


def _proposal_attributes(
    regulator: DoseRegulator, did: str, channel: int
) -> dict[str, Any]:
    proposal = regulator.head_state(did, channel).proposal
    out = proposal.as_dict() if proposal else {}
    out.pop("dose", None)
    out["current_dose"] = regulator.current_dose(did, channel)
    return out


def _consumption(regulator: DoseRegulator, did: str, channel: int) -> float | None:
    last: dict[str, Any] = (
        regulator.head_state(did, channel).details.get("last_proposal") or {}
    )
    value = last.get("consumption")
    return value if isinstance(value, (int, float)) else None


def _unit(regulator: DoseRegulator, did: str, channel: int) -> str:
    return PARAMETERS[regulator.head_state(did, channel).settings.parameter].unit


def _last_measurement(regulator: DoseRegulator, did: str, channel: int) -> float | None:
    return regulator.measured_value(did, channel)[0]


def _history(regulator: DoseRegulator, did: str, channel: int) -> dict[str, Any]:
    """Results and dose changes, for the card's chart and test history."""
    state = regulator.head_state(did, channel)
    series = regulator.store.series(did, state.settings.parameter)
    last = series[-1] if series else None
    return {
        "measured_at": last.at.isoformat() if last else None,
        "source": regulator.measured_value(did, channel)[1],
        "suspect": bool(last and last.suspect),
        "measurements": [m.as_dict() for m in series[-HISTORY_SHOWN:]],
        "dose_changes": state.history[-HISTORY_SHOWN:],
        "daily_volumes": [
            {"date": day, "volume": round(state.daily[day], 1)}
            for day in sorted(state.daily)[-HISTORY_SHOWN:]
        ],
    }


def _volume_used(regulator: DoseRegulator, did: str, channel: int) -> float | None:
    return regulator.volume(did, channel)[0]


def _volume_source(regulator: DoseRegulator, did: str, channel: int) -> dict[str, Any]:
    return {"source": regulator.volume(did, channel)[1]}


# =============================================================================
# Builder
# =============================================================================


def _channel_entities(
    coordinator: AquaMedicCoordinator, did: str, channel: int, platform: str
) -> list[Any]:
    args = (coordinator, did, channel)
    if platform == "select":
        return [
            RegulationModeSelect(*args, "regulation_mode", "mode", lambda: list(MODES)),
            RegulationSelect(
                *args, "regulation_parameter", "parameter", assisted_parameters
            ),
            TitrationKitSelect(*args, "regulation_test_kit"),
        ]
    if platform == "number":
        return [
            ParameterNumber(
                *args, "regulation_target", "target", 0.01, icon="mdi:target"
            ),
            PotencyNumber(
                *args,
                "regulation_potency",
                "potency",
                0.001,
                icon="mdi:flask",
                per="/mL/100L",
            ),
            ParameterNumber(
                *args,
                "regulation_tolerance",
                "tolerance",
                0.01,
                icon="mdi:plus-minus-variant",
            ),
            TankVolumeNumber(
                *args,
                "regulation_tank_volume",
                "tank_volume",
                1,
                UnitOfVolume.LITERS,
                "mdi:fishbowl-outline",
            ),
            RegulationNumber(
                *args,
                "regulation_max_change",
                "max_change_pct",
                1,
                PERCENTAGE,
                "mdi:arrow-expand-vertical",
            ),
            RegulationNumber(
                *args,
                "regulation_correction_days",
                "correction_days",
                1,
                UnitOfTime.DAYS,
                "mdi:calendar-range",
            ),
            MeasurementNumber(
                *args,
                "regulation_measurement",
                "measurement",
                0.01,
                icon="mdi:test-tube",
            ),
            ReagentNumber(
                *args,
                "regulation_reagent",
                "reagent_ml",
                0.01,
                UnitOfVolume.MILLILITERS,
                "mdi:eyedropper-variant",
            ),
            ReagentLeftNumber(
                *args,
                "regulation_reagent_left",
                "reagent_ml",
                0.01,
                UnitOfVolume.MILLILITERS,
                "mdi:needle",
            ),
        ]
    if platform == "button":
        return [
            RegulationButton(*args, "regulation_record", "mdi:clipboard-check"),
            RegulationButton(*args, "regulation_apply", "mdi:check-bold"),
            RegulationButton(*args, "regulation_dismiss", "mdi:close-thick"),
        ]
    if platform == "sensor":
        return [
            StatusSensor(*args),
            RegulationSensor(
                *args,
                "regulation_proposed_dose",
                "mdi:cup-water",
                _proposed,
                lambda r, d, c: UnitOfVolume.MILLILITERS,
                _proposal_attributes,
                precision=0,
            ),
            RegulationSensor(
                *args,
                "regulation_consumption",
                "mdi:trending-down",
                _consumption,
                lambda r, d, c: _unit(r, d, c) + "/d",
                precision=3,
            ),
            RegulationSensor(
                *args,
                "regulation_last_measurement",
                "mdi:test-tube",
                _last_measurement,
                _unit,
                _history,
                state_class=SensorStateClass.MEASUREMENT,
            ),
            RegulationSensor(
                *args,
                "regulation_tank_volume_used",
                "mdi:fishbowl-outline",
                _volume_used,
                lambda r, d, c: UnitOfVolume.LITERS,
                _volume_source,
            ),
        ]
    return []


def regulation_entities(coordinator: AquaMedicCoordinator, platform: str) -> list[Any]:
    """Regulation entities of a platform, for every channel of the dosing pumps."""
    regulator = get_regulator(coordinator)
    if regulator is None:
        return []
    out: list[Any] = []
    for did, channel in regulator.heads():
        out.extend(_channel_entities(coordinator, did, channel, platform))
    return out
