"""Supplement, bottle and stock of the Reefdoser channels (doser_stock.py)."""

from __future__ import annotations

from datetime import datetime, timedelta
from unittest.mock import AsyncMock, MagicMock, patch

import pytest
from homeassistant.util import dt as dt_util

from custom_components.aquamedic import doser_stock
from custom_components.aquamedic.dose_regulation import DoseRegulator
from custom_components.aquamedic.doser import DOSE_TABLE_LEN, encode_table
from custom_components.aquamedic.doser_stock import (
    DEFAULT_STOCK_ALERT_DAYS,
    MAX_CATCH_UP,
    MAX_CONTAINER_ML,
    MAX_STOCK_ALERT_DAYS,
    STORAGE_KEY_TPL,
    ChannelStock,
    DoserStore,
    DoserTracker,
    channel_doses,
    channel_doses_now,
    channel_interval,
    daily_average_ml,
    days_left,
    done_today,
    get_doser_store,
    scheduled_ml,
)
from tests.test_reefdoser import DOSER_DID, _doser

# 08:00 2 ml and 20:00 3 ml
DOSES = [{"time": 480, "amount_ml": 2}, {"time": 1200, "amount_ml": 3}]
TABLE = encode_table(DOSES)
BLANK = "00" * DOSE_TABLE_LEN


def _at(day: int, hour: int, minute: int = 0) -> datetime:
    return datetime(2026, 12, day, hour, minute, tzinfo=dt_util.get_default_time_zone())


# ── Arithmetic ────────────────────────────────────────────────────────────────


def test_daily_average_spreads_the_interval():
    assert daily_average_ml(DOSES, 0) == 5
    assert daily_average_ml(DOSES, 1) == 2.5
    assert daily_average_ml(DOSES, -3) == 5


def test_days_left():
    assert days_left(100, DOSES, 0) == 20
    assert days_left(12, DOSES, 1) == 4
    assert days_left(100, [], 0) is None


def test_scheduled_ml_counts_the_doses_of_the_window():
    assert scheduled_ml(DOSES, _at(1, 7), _at(1, 9), 0) == 2
    # Both ends: the start is excluded, the end included
    assert scheduled_ml(DOSES, _at(1, 8), _at(1, 20), 0) == 3
    # Over midnight, two days
    assert scheduled_ml(DOSES, _at(1, 7), _at(2, 21), 0) == 10
    assert scheduled_ml(DOSES, _at(1, 7), _at(2, 21), 1) == 5
    assert scheduled_ml(DOSES, _at(1, 9), _at(1, 9), 0) == 0
    assert scheduled_ml([], _at(1, 7), _at(1, 9), 0) == 0


def test_done_today():
    assert done_today(DOSES, _at(1, 7, 59)) == (0, 0)
    assert done_today(DOSES, _at(1, 8)) == (2, 1)
    assert done_today(DOSES, _at(1, 23)) == (5, 2)


def test_reading_the_pump():
    attrs = {"switch": 1, "Timer1ON": "true", "CH1SWTime": TABLE, "IntervalT1": 2}
    assert channel_doses(attrs, 1) == [
        {"slot": 0, "time": 480, "amount_ml": 2},
        {"slot": 1, "time": 1200, "amount_ml": 3},
    ]
    assert channel_doses(attrs, 2) == []
    assert channel_doses(None, 1) == []
    assert channel_interval(attrs, 1) == 2
    assert channel_interval(attrs, 2) == 0
    assert channel_interval({"IntervalT1": "x"}, 1) == 0
    assert channel_interval(None, 1) == 0
    assert channel_doses_now(attrs, 1) is True
    assert channel_doses_now({**attrs, "switch": "0"}, 1) is False
    assert channel_doses_now(attrs, 2) is False
    assert channel_doses_now(None, 1) is False


# ── Store ─────────────────────────────────────────────────────────────────────


async def test_store_defaults(hass):
    store = DoserStore(hass, "e1")
    await store.async_load()
    assert store.get("d", 1) == ChannelStock()
    assert store.stock_alert_days("d") == DEFAULT_STOCK_ALERT_DAYS
    assert store.last_tick is None


async def test_store_loads_what_was_saved(hass, hass_storage):
    hass_storage[STORAGE_KEY_TPL.format(entry_id="e1")] = {
        "version": 1,
        "data": {
            "channels": {
                "d:1": {
                    "supplement": "uid-1",
                    "container_size": 500,
                    "container_volume": 99999,
                    "monitoring": False,
                },
                "d:2": {"supplement": ""},
            },
            "stock_alert_days": {"d": 3},
            "last_tick": "2026-12-01T08:00:00+01:00",
        },
    }
    store = DoserStore(hass, "e1")
    await store.async_load()
    await store.async_load()  # second call: nothing more
    assert store.get("d", 1) == ChannelStock("uid-1", 500, MAX_CONTAINER_ML, False)
    assert store.get("d", 2) == ChannelStock()
    assert store.stock_alert_days("d") == 3
    assert store.last_tick == datetime.fromisoformat("2026-12-01T08:00:00+01:00")


async def test_store_writes(hass, hass_storage):
    store = DoserStore(hass, "e1")
    seen: list[str] = []
    unsub = store.async_add_listener("d", lambda: seen.append("d"))
    store.async_add_listener("other", lambda: seen.append("other"))

    store.set_supplement("d", 1, "uid-1", 1000)
    assert store.get("d", 1).container_size == 1000
    assert store.get("d", 1).container_volume == 1000
    # A known size is kept when the supplement changes
    store.set_supplement("d", 1, "uid-2", 250)
    assert store.get("d", 1) == ChannelStock("uid-2", 1000, 1000.0, True)
    store.set_supplement("d", 1, None)
    assert store.get("d", 1).supplement is None

    store.set_container_size("d", 1, 400)
    assert store.get("d", 1).container_volume == 400
    store.set_container_size("d", 1, 0)
    assert store.get("d", 1).container_volume == 400
    store.set_container_size("d", 1, 99999)
    assert store.get("d", 1).container_size == MAX_CONTAINER_ML
    store.set_container_volume("d", 1, -5)
    assert store.get("d", 1).container_volume == 0
    store.set_container_volume("d", 1, 30)
    store.consume("d", 1, 12.5)
    assert store.get("d", 1).container_volume == 17.5
    store.consume("d", 1, 100)
    assert store.get("d", 1).container_volume == 0
    store.set_monitoring("d", 1, False)
    assert store.get("d", 1).monitoring is False
    store.set_stock_alert_days("d", 999)
    assert store.stock_alert_days("d") == MAX_STOCK_ALERT_DAYS
    store.set_last_tick(_at(1, 8))
    assert store.last_tick == _at(1, 8)
    assert seen == ["d"] * 10

    unsub()
    unsub()  # twice is harmless
    store.set_monitoring("d", 1, True)
    assert seen == ["d"] * 10

    await store.async_flush()
    saved = hass_storage[STORAGE_KEY_TPL.format(entry_id="e1")]["data"]
    assert saved["channels"]["d:1"] == {
        "supplement": None,
        "container_size": MAX_CONTAINER_ML,
        "container_volume": 0,
        "monitoring": True,
    }
    assert saved["stock_alert_days"] == {"d": MAX_STOCK_ALERT_DAYS}
    assert saved["last_tick"] == _at(1, 8).isoformat()


async def test_a_failing_listener_does_not_stop_the_others(hass, caplog):
    store = DoserStore(hass, "e1")
    seen: list[int] = []

    def _boom() -> None:
        raise RuntimeError("boom")

    store.async_add_listener("d", _boom)
    store.async_add_listener("d", lambda: seen.append(1))
    store.notify("d")
    assert seen == [1]
    assert "DoserStore listener raised" in caplog.text


def test_get_doser_store(hass, caplog):
    coordinator = MagicMock(hass=hass, doser_store=None)
    store = get_doser_store(coordinator)
    assert isinstance(store, DoserStore)
    assert coordinator.doser_store is store
    assert get_doser_store(coordinator) is store
    assert "ephemeral fallback" in caplog.text


# ── Tracker ───────────────────────────────────────────────────────────────────


def _dosing_coordinator(hass, **attrs):
    coordinator = MagicMock()
    coordinator.data = {
        DOSER_DID: _doser(
            {
                "switch": True,
                "Timer1ON": True,
                "Timer2ON": False,
                "CH1SWTime": TABLE,
                "CH2SWTime": TABLE,
                "IntervalT1": 0,
                **attrs,
            }
        ),
        # Not a doser: left alone
        "pump": MagicMock(product_key="smartdrift", attrs={}),
    }
    return coordinator


async def test_tracker_takes_the_planned_doses(hass):
    store = DoserStore(hass, "e1")
    store.set_container_volume(DOSER_DID, 1, 100)
    store.set_container_volume(DOSER_DID, 2, 100)
    seen: list[int] = []
    store.async_add_listener(DOSER_DID, lambda: seen.append(1))
    tracker = DoserTracker(hass, _dosing_coordinator(hass), store)

    tracker.process(_at(1, 7))  # first run: only remembers the time
    assert store.get(DOSER_DID, 1).container_volume == 100
    tracker.process(_at(1, 8))
    assert store.get(DOSER_DID, 1).container_volume == 98
    tracker.process(_at(1, 9))  # nothing due
    assert store.get(DOSER_DID, 1).container_volume == 98
    # Schedule of channel 2 is off
    assert store.get(DOSER_DID, 2).container_volume == 100
    # Every run refreshes the pump
    assert len(seen) == 3
    # The clock went back: nothing taken, the time is reset
    tracker.process(_at(1, 6))
    assert store.get(DOSER_DID, 1).container_volume == 98
    assert store.last_tick == _at(1, 6)


async def test_tracker_catches_up_a_limited_absence(hass):
    store = DoserStore(hass, "e1")
    store.set_container_volume(DOSER_DID, 1, 1000)
    tracker = DoserTracker(hass, _dosing_coordinator(hass), store)
    store.set_last_tick(_at(1, 7) - timedelta(days=30))
    tracker.process(_at(1, 7))
    days = MAX_CATCH_UP.days
    assert store.get(DOSER_DID, 1).container_volume == 1000 - 5 * days


async def test_tracker_skips_a_pump_switched_off(hass):
    store = DoserStore(hass, "e1")
    store.set_container_volume(DOSER_DID, 1, 100)
    tracker = DoserTracker(hass, _dosing_coordinator(hass, switch=False), store)
    store.set_last_tick(_at(1, 7))
    tracker.process(_at(1, 21))
    assert store.get(DOSER_DID, 1).container_volume == 100


async def test_tracker_with_an_empty_table(hass):
    store = DoserStore(hass, "e1")
    store.set_container_volume(DOSER_DID, 1, 100)
    tracker = DoserTracker(hass, _dosing_coordinator(hass, CH1SWTime=BLANK), store)
    store.set_last_tick(_at(1, 7))
    tracker.process(_at(1, 21))
    assert store.get(DOSER_DID, 1).container_volume == 100


async def test_tracker_without_data(hass):
    store = DoserStore(hass, "e1")
    tracker = DoserTracker(hass, MagicMock(data=None), store)
    tracker.process(_at(1, 7))
    assert store.last_tick == _at(1, 7)


async def test_tracker_runs_every_minute(hass):
    store = DoserStore(hass, "e1")
    tracker = DoserTracker(hass, MagicMock(data={}), store)
    unsub = MagicMock()
    with patch.object(
        doser_stock, "async_track_time_change", return_value=unsub
    ) as track:
        tracker.async_start()
    assert store.last_tick is not None
    assert track.call_args.kwargs == {"second": 0}
    callback = track.call_args.args[1]
    callback(dt_util.utcnow() + timedelta(minutes=1))
    assert store.last_tick.tzinfo is not None
    tracker.async_stop()
    tracker.async_stop()  # twice is harmless
    unsub.assert_called_once()


# ── Set-up and unload of an entry holding a doser ─────────────────────────────


async def test_entry_with_a_doser(hass):
    from custom_components.aquamedic import _async_finish_setup, async_unload_entry
    from custom_components.aquamedic.const import DOMAIN

    entry = MagicMock(entry_id="e1", data={})
    coordinator = MagicMock()
    coordinator.async_config_entry_first_refresh = AsyncMock()
    coordinator.data = {DOSER_DID: _doser()}
    with (
        patch(
            "custom_components.aquamedic.async_setup_catalogs", new_callable=AsyncMock
        ) as setup_catalog,
        patch(
            "homeassistant.config_entries.ConfigEntries.async_forward_entry_setups",
            new_callable=AsyncMock,
        ),
        patch("custom_components.aquamedic._async_remove_stale_devices"),
    ):
        assert await _async_finish_setup(hass, entry, coordinator, "test") is True
    setup_catalog.assert_awaited_once()
    assert isinstance(coordinator.doser_store, DoserStore)
    assert isinstance(coordinator.doser_tracker, DoserTracker)
    # The assisted dosing of the channels
    assert isinstance(coordinator.regulation, DoseRegulator)

    with (
        patch(
            "custom_components.aquamedic.async_unload_catalogs", new_callable=AsyncMock
        ) as unload_catalog,
        patch(
            "homeassistant.config_entries.ConfigEntries.async_unload_platforms",
            new_callable=AsyncMock,
            return_value=True,
        ),
        patch.object(
            coordinator.doser_store, "async_flush", new_callable=AsyncMock
        ) as flush,
    ):
        assert await async_unload_entry(hass, entry) is True
    unload_catalog.assert_awaited_once()
    flush.assert_awaited_once()
    assert coordinator.doser_tracker._unsub is None
    assert coordinator.regulation._unsubs == []
    assert "e1" not in hass.data[DOMAIN]


@pytest.mark.parametrize("data", [None, {}])
def test_an_entry_without_doser(data):
    from custom_components.aquamedic import _has_doser

    assert _has_doser(MagicMock(data=data)) is False
