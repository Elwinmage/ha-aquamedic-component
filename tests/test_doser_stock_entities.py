"""Entities of the Reefdoser channels kept by the integration."""

from __future__ import annotations

from datetime import datetime
from unittest.mock import MagicMock, patch

import pytest
from homeassistant.util import dt as dt_util

from custom_components.aquamedic import supplements as supplements_module
from custom_components.aquamedic.doser import encode_table
from custom_components.aquamedic.doser_stock import DoserStore
from custom_components.aquamedic.number import (
    REEFDOSER_NUMBER_DESCRIPTIONS,
    AquaMedicDoserContainerSizeNumber,
    AquaMedicDoserContainerVolumeNumber,
    AquaMedicDoserStockAlertNumber,
    AquaMedicNumberEntity,
)
from custom_components.aquamedic.select import AquaMedicDoserSupplementSelect
from custom_components.aquamedic.sensor import (
    AquaMedicDoserDosedTodaySensor,
    AquaMedicDoserDosesTodaySensor,
    AquaMedicDoserRemainingDaysSensor,
)
from custom_components.aquamedic.supplements import (
    NO_SUPPLEMENT,
    NO_SUPPLEMENT_UID,
    empty_supplement,
    supplement_by_fullname,
    supplement_by_uid,
    supplements,
    unknown_supplement,
)
from custom_components.aquamedic.switch import (
    REEFDOSER_SWITCH_DESCRIPTIONS,
    AquaMedicDoserMonitoringSwitch,
    AquaMedicSwitchEntity,
)
from tests.test_reefdoser import DOSER_DID, _doser

TABLE = encode_table([{"time": 480, "amount_ml": 2}, {"time": 1200, "amount_ml": 3}])
CALCIUM = "Red Sea - Bio Active (Colors D)"


@pytest.fixture
def stock_coordinator(coordinator, hass):
    coordinator.data = {
        DOSER_DID: _doser(
            {
                "switch": True,
                "Timer1ON": True,
                "CH1SWTime": TABLE,
                "IntervalT1": 0,
            }
        )
    }
    coordinator.doser_store = DoserStore(hass, "entities")
    return coordinator


def _add(entity, hass):
    entity.hass = hass
    entity.entity_id = "test.entity"
    return entity


# ── Catalog ───────────────────────────────────────────────────────────────────


def test_supplements_of_the_builtin_snapshot():
    entries = supplements(None)
    names = [s["fullname"] for s in entries]
    assert names == sorted(names)
    assert CALCIUM in names
    # A bundle needs the ReefDose firmware: left out
    assert "Red Sea - ReefCare Program" not in names
    calcium = supplement_by_fullname(None, CALCIUM)
    assert calcium is not None
    assert calcium["brand_name"] == "Red Sea"
    assert calcium["is_name_editable"] is False
    assert supplement_by_uid(None, calcium["uid"]) == calcium
    assert supplement_by_uid(None, None) is None
    assert supplement_by_uid(None, "nope") is None
    assert supplement_by_fullname(None, "nope") is None


def test_supplements_follow_the_loaded_catalog(hass):
    updater = MagicMock()
    updater.view = {
        "items": {
            "x": {"brand": "B", "name": "N", "fullname": "B - N", "kind": "ca"},
            "y": {"uid": "u", "fullname": None, "sizes": [100]},
        }
    }
    with patch.object(supplements_module, "get_updater", return_value=updater):
        entries = supplements(hass)
    assert [(e["uid"], e["fullname"]) for e in entries] == [("x", "B - N"), ("u", "y")]


def test_empty_and_unknown_supplements():
    assert empty_supplement()["uid"] == NO_SUPPLEMENT_UID
    unknown = unknown_supplement("gone")
    assert unknown["uid"] == unknown["name"] == unknown["fullname"] == "gone"


# ── Channel attribute of the pump entities ────────────────────────────────────


def test_channel_attribute(stock_coordinator):
    def _switch(key):
        desc = next(d for d in REEFDOSER_SWITCH_DESCRIPTIONS if d.key == key)
        return AquaMedicSwitchEntity(stock_coordinator, DOSER_DID, desc)

    def _number(key):
        desc = next(d for d in REEFDOSER_NUMBER_DESCRIPTIONS if d.key == key)
        return AquaMedicNumberEntity(stock_coordinator, DOSER_DID, desc)

    assert _switch("doser_run_2").extra_state_attributes == {
        "channel": 2,
        "reef_role": "doser_run",
    }
    assert _switch("doser_timer_5").extra_state_attributes == {
        "channel": 5,
        "reef_role": "doser_timer",
    }
    assert _switch("power").extra_state_attributes is None
    assert _number("doser_interval_3").extra_state_attributes == {
        "channel": 3,
        "reef_role": "doser_interval",
    }
    assert _number("calibration_amount").extra_state_attributes is None


# ── Supplement select ─────────────────────────────────────────────────────────


async def test_supplement_select(hass, stock_coordinator):
    select = _add(AquaMedicDoserSupplementSelect(stock_coordinator, DOSER_DID, 1), hass)
    assert select.unique_id == f"{DOSER_DID}_doser_supplement_1"
    assert select.translation_key == "doser_supplement"
    assert select.available is True
    assert select.current_option == NO_SUPPLEMENT
    assert select.options[0] == NO_SUPPLEMENT
    assert CALCIUM in select.options
    assert select.extra_state_attributes == {
        "supplement": empty_supplement(),
        "reef_role": "doser_supplement",
        "channel": 1,
    }

    await select.async_select_option(CALCIUM)
    store = stock_coordinator.doser_store
    stock = store.get(DOSER_DID, 1)
    calcium = supplement_by_fullname(None, CALCIUM)
    assert calcium is not None
    assert stock.supplement == calcium["uid"]
    assert stock.container_size == max(calcium["sizes"])
    assert select.current_option == CALCIUM
    assert select.extra_state_attributes["supplement"] == calcium

    await select.async_select_option("not in the catalog")
    assert store.get(DOSER_DID, 1).supplement == calcium["uid"]

    # A supplement the catalog dropped stays, as an option of its own
    store.set_supplement(DOSER_DID, 1, "gone")
    assert select.current_option == "gone"
    assert select.options[-1] == "gone"
    assert select.options.count("gone") == 1

    await select.async_select_option(NO_SUPPLEMENT)
    assert store.get(DOSER_DID, 1).supplement is None


async def test_supplement_select_follows_the_store_and_the_catalog(
    hass, stock_coordinator
):
    select = _add(AquaMedicDoserSupplementSelect(stock_coordinator, DOSER_DID, 1), hass)
    with patch.object(select, "async_write_ha_state") as write:
        await select.async_added_to_hass()
        stock_coordinator.doser_store.notify(DOSER_DID)
        assert write.call_count == 1
        from homeassistant.helpers.dispatcher import async_dispatcher_send

        from custom_components.aquamedic.catalog_runtime import (
            signal_catalog_changed,
        )
        from custom_components.aquamedic.const import DOMAIN

        async_dispatcher_send(hass, signal_catalog_changed(DOMAIN))
        await hass.async_block_till_done()
        assert write.call_count == 2
        await select.async_will_remove_from_hass()
        await select.async_will_remove_from_hass()  # twice is harmless
        stock_coordinator.doser_store.notify(DOSER_DID)
        assert write.call_count == 2


# ── Numbers and switch ────────────────────────────────────────────────────────


async def test_bottle_numbers(hass, stock_coordinator):
    store = stock_coordinator.doser_store
    size = AquaMedicDoserContainerSizeNumber(stock_coordinator, DOSER_DID, 2)
    volume = AquaMedicDoserContainerVolumeNumber(stock_coordinator, DOSER_DID, 2)
    alert = AquaMedicDoserStockAlertNumber(stock_coordinator, DOSER_DID)
    assert size.unique_id == f"{DOSER_DID}_doser_container_size_2"
    assert alert.unique_id == f"{DOSER_DID}_doser_stock_alert_days"
    assert alert.extra_state_attributes == {"reef_role": "doser_stock_alert_days"}

    await size.async_set_native_value(500.0)
    assert size.native_value == 500
    await volume.async_set_native_value(123.456)
    assert volume.native_value == 123.5
    assert store.get(DOSER_DID, 2).container_volume == 123.456
    await alert.async_set_native_value(10.0)
    assert alert.native_value == 10
    assert store.stock_alert_days(DOSER_DID) == 10


async def test_monitoring_switch(hass, stock_coordinator):
    switch = AquaMedicDoserMonitoringSwitch(stock_coordinator, DOSER_DID, 3)
    assert switch.is_on is True
    await switch.async_turn_off()
    assert switch.is_on is False
    await switch.async_turn_on()
    assert stock_coordinator.doser_store.get(DOSER_DID, 3).monitoring is True
    assert switch.extra_state_attributes == {
        "reef_role": "doser_stock_monitoring",
        "channel": 3,
    }


# ── Sensors ───────────────────────────────────────────────────────────────────


def test_remaining_days(stock_coordinator):
    store = stock_coordinator.doser_store
    sensor = AquaMedicDoserRemainingDaysSensor(stock_coordinator, DOSER_DID, 1)
    # Bottle size not set
    assert sensor.native_value is None
    assert sensor.extra_state_attributes["low"] is False
    store.set_container_size(DOSER_DID, 1, 500)
    store.set_container_volume(DOSER_DID, 1, 100)
    assert sensor.native_value == 20
    assert sensor.extra_state_attributes["low"] is False
    store.set_container_volume(DOSER_DID, 1, 30)
    assert sensor.native_value == 6
    assert sensor.extra_state_attributes["low"] is True
    store.set_monitoring(DOSER_DID, 1, False)
    assert sensor.native_value is None
    # A channel without its table doses nothing
    store.set_monitoring(DOSER_DID, 1, True)
    stock_coordinator.data = {}
    assert sensor.native_value is None


def test_dosed_today(stock_coordinator):
    dosed = AquaMedicDoserDosedTodaySensor(stock_coordinator, DOSER_DID, 1)
    doses = AquaMedicDoserDosesTodaySensor(stock_coordinator, DOSER_DID, 1)
    noon = datetime(2026, 12, 8, 12, tzinfo=dt_util.get_default_time_zone())
    with patch.object(dt_util, "now", return_value=noon):
        assert dosed.native_value == 2
        assert doses.native_value == 1
    assert dosed.extra_state_attributes == {
        "daily_dose": 5,
        "reef_role": "doser_dosed_today",
        "channel": 1,
    }
    assert doses.extra_state_attributes["daily_doses"] == 2
    # Schedule of the channel off: nothing dosed
    stock_coordinator.data[DOSER_DID].attrs["Timer1ON"] = False
    assert dosed.native_value == 0
    assert doses.native_value == 0
