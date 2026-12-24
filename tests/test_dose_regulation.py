"""Assisted dosing of the Reefdoser EVO channels (dose_regulation.py)."""

from __future__ import annotations

from datetime import datetime, timedelta
from typing import Any
from unittest.mock import AsyncMock

import pytest
from homeassistant.core import HomeAssistant
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers import entity_registry as er
from homeassistant.util import dt as dt_util
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.aquamedic import dose_regulation as R
from custom_components.aquamedic.catalog_tables import MANUAL, WATER_TESTS
from custom_components.aquamedic.const import DOMAIN
from custom_components.aquamedic.doser import (
    ScheduleError,
    decode_table,
    encode_table,
    scale_doses,
)
from custom_components.aquamedic.doser_stock import DoserStore
from custom_components.aquamedic.regulation_core import proposal_token
from tests.test_reefdoser import DOSER_ATTRS, DOSER_DID, _doser

KIT = "red-sea-foundation-pro-kh"
T0 = datetime(2026, 10, 1, 10, 0, tzinfo=dt_util.UTC)
# 08:00 10 mL and 20:00 10 mL: 20 mL a day
DOSES = [{"time": 480, "amount_ml": 10}, {"time": 1200, "amount_ml": 10}]
ATTRS = {**DOSER_ATTRS, "CH1SWTime": encode_table(DOSES), "IntervalT1": 0}


class Clock:
    def __init__(self) -> None:
        self.at = T0

    def __call__(self) -> datetime:
        return self.at

    def advance(self, **kwargs: float) -> None:
        self.at += timedelta(**kwargs)


async def _regulator(
    hass: HomeAssistant, coordinator: Any, attrs: dict[str, Any] | None = None
) -> tuple[R.DoseRegulator, Clock]:
    coordinator.data = {DOSER_DID: _doser(ATTRS if attrs is None else attrs)}
    coordinator.async_control = AsyncMock()
    store = R.RegulationStore(hass, "e1")
    await store.async_load()
    regulator = R.DoseRegulator(hass, coordinator, store)
    coordinator.regulation = regulator
    clock = Clock()
    regulator.now = clock  # type: ignore[method-assign]
    return regulator, clock


async def _assisted(regulator: R.DoseRegulator, channel: int = 1) -> None:
    await regulator.async_set(DOSER_DID, channel, "tank_volume", 100)
    await regulator.async_set(DOSER_DID, channel, "potency", 0.1)
    await regulator.async_set(DOSER_DID, channel, "mode", "assisted")


# =============================================================================
# Pure parts
# =============================================================================


def test_scale_doses() -> None:
    # Shares kept, rounding to the largest remainders
    assert scale_doses(DOSES, 25) == [
        {"time": 480, "amount_ml": 13},
        {"time": 1200, "amount_ml": 12},
    ]
    uneven = [{"time": 600, "amount_ml": 3}, {"time": 60, "amount_ml": 1}]
    assert scale_doses(uneven, 9) == [
        {"time": 60, "amount_ml": 3},
        {"time": 600, "amount_ml": 6},
    ]
    # Below one mL a dose: the first doses of the day
    assert scale_doses(uneven, 1) == [{"time": 60, "amount_ml": 1}]
    with pytest.raises(ScheduleError):
        scale_doses([], 10)
    with pytest.raises(ScheduleError):
        scale_doses(DOSES, 0)


def test_settings() -> None:
    settings = R.HeadSettings.default()
    assert settings.parameter == "kh" and settings.mode == "off"
    settings.set("parameter", "ca")
    assert settings.target > 100
    settings.set("parameter", "kh")
    # A test of the parameter, remembered when coming back to it
    settings.set("test_kit", KIT)
    settings.set("reagent_ml", 0.5)
    assert settings.kit_measurement() is not None
    settings.set("parameter", "ca")
    assert settings.test_kit == MANUAL and settings.reagent_ml == 0
    assert settings.kit_measurement() is None
    settings.set("parameter", "kh")
    assert settings.test_kit == KIT
    # A remembered test the catalog no longer has: typed in
    settings.last_tests["ca"] = "gone"
    settings.set("parameter", "ca")
    assert settings.test_kit == MANUAL
    settings.set("last_tests", {"kh": "redsea_kh"})
    assert settings.last_tests == {"kh": KIT}
    for key, value in (
        ("mode", "brine"),
        ("parameter", "salinity"),
        ("parameter", "zinc"),
        ("last_tests", []),
        ("last_tests", {"kh": 1}),
        ("test_kit", KIT),
        ("nope", 1),
        ("target", "x"),
        ("target", -1),
        ("target", float("nan")),
    ):
        with pytest.raises(ValueError):
            settings.set(key, value)
    # Stored settings: bad ones dropped, the rest kept
    again = R.HeadSettings.from_dict(
        {"target": "x", "potency": 0.2, "mode": "assisted"}
    )
    assert again.potency == 0.2 and again.mode == "assisted"
    assert R.HeadSettings.from_dict(settings.as_dict()) == settings
    assert R.assisted_parameters() and "salinity" not in R.assisted_parameters()


async def test_store_round_trip(hass: HomeAssistant) -> None:
    store = R.RegulationStore(hass, "rt")
    await store.async_load()
    state = store.head("d", 2)
    state.settings.mode = "assisted"
    state.daily = {"2026-01-01": 3.0, (T0.date()).isoformat(): 4.0}
    state.history = [{"action": "x"}] * (R.CHANGES_KEPT + 5)
    state.proposal = R.Proposal(20, 20, 20, 0, None, 8, 8, T0, confirmed=True)
    store.series("d", "kh").append(R.Measurement(T0, "kh", 8.0))
    store.series("d", "kh").append(R.Measurement(T0 - timedelta(days=400), "kh", 7.0))
    store.prune_series(T0)
    state.prune(T0)
    assert len(store.series("d", "kh")) == 1 and len(state.history) == R.CHANGES_KEPT
    assert list(state.daily) == [T0.date().isoformat()]
    calls: list[int] = []
    remove = store.async_add_listener(lambda: calls.append(1))
    store.notify()
    remove()
    store.notify()
    assert calls == [1]
    await store.async_save()
    again = R.RegulationStore(hass, "rt")
    await again.async_load()
    loaded = again.head("d", 2)
    assert loaded.settings.mode == "assisted" and loaded.proposal is not None
    assert loaded.proposal.confirmed
    assert again.series("d", "kh")[0].value == 8.0
    store.async_delay_save()


# =============================================================================
# Regulator
# =============================================================================


async def test_assisted_flow(hass: HomeAssistant, coordinator: Any) -> None:
    regulator, clock = await _regulator(hass, coordinator)
    assert regulator.heads()[0] == (DOSER_DID, 1)
    assert regulator.current_dose(DOSER_DID, 1) == 20
    state = regulator.head_state(DOSER_DID, 1)
    await regulator.async_set(DOSER_DID, 1, "mode", "assisted")
    assert state.status == "not_configured"
    assert state.details["missing"] == ["tank_volume", "potency"]
    await _assisted(regulator)
    assert state.status == "waiting_data"

    # In range, the dose holding it: the current dose confirmed
    await regulator.async_set(DOSER_DID, 1, "target", 8.0)
    result = await regulator.async_record(DOSER_DID, 1, 8.0)
    assert result == {"recorded": True, "suspect": False}
    assert state.status == "dose_confirmed"
    assert state.proposal is not None and state.proposal.dose == 20
    assert await regulator.async_apply(DOSER_DID, 1) == 20
    coordinator.async_control.assert_not_called()
    assert state.history[-1]["action"] == "confirmed"
    assert state.status == "in_range"
    assert await regulator.async_apply(DOSER_DID, 1) is None

    # A week dosing 20 mL a day, KH down to 7.3: 2.1 dKH/day consumed
    for day in range(7):
        regulator.log_dosed(DOSER_DID, 1, T0 + timedelta(days=day), 20)
    clock.advance(days=7)
    await regulator.async_record(DOSER_DID, 1, 7.3)
    assert state.status == "proposal" and state.proposal is not None
    assert state.proposal.dose == 21  # whole mL
    assert state.details["last_proposal"]["consumption"] == pytest.approx(2.1)
    assert await regulator.async_apply(DOSER_DID, 1) == 21
    payload = coordinator.async_control.call_args.args[1]
    assert [d["amount_ml"] for d in decode_table(payload["CH1SWTime"])] == [11, 10]
    coordinator.async_request_refresh.assert_awaited()
    assert state.history[-1]["action"] == "applied"

    # Dismissed
    clock.advance(days=1)
    await regulator.async_record(DOSER_DID, 1, 7.0)
    await regulator.async_dismiss(DOSER_DID, 1)
    assert state.proposal is None and state.history[-1]["action"] == "dismissed"
    await regulator.async_dismiss(DOSER_DID, 1)
    assert regulator.measured_value(DOSER_DID, 1) == (7.0, "manual")

    # Mode off: nothing proposed
    await regulator.async_set(DOSER_DID, 1, "mode", "off")
    assert state.status == "off"
    regulator._propose(DOSER_DID, 1)
    assert state.proposal is None


async def test_suspect_then_confirmed(hass: HomeAssistant, coordinator: Any) -> None:
    regulator, clock = await _regulator(hass, coordinator)
    await _assisted(regulator)
    state = regulator.head_state(DOSER_DID, 1)
    await regulator.async_record(DOSER_DID, 1, 8.0)
    clock.advance(days=7)
    await regulator.async_record(DOSER_DID, 1, 7.3)
    clock.advance(days=7)
    result = await regulator.async_record(DOSER_DID, 1, 9.5)
    assert result["suspect"] and state.status == "retest_suggested"
    assert state.proposal is None
    clock.advance(hours=1)
    result = await regulator.async_record(DOSER_DID, 1, 9.4)
    assert not result["suspect"] and state.status != "retest_suggested"


async def test_record_variants(hass: HomeAssistant, coordinator: Any) -> None:
    regulator, _clock = await _regulator(hass, coordinator)
    await _assisted(regulator)

    def last() -> Any:
        return regulator.store.series(DOSER_DID, "kh")[-1]

    # The amount of reagent read on a catalog test
    await regulator.async_record(DOSER_DID, 1, amount=0.5, test=KIT)
    assert last().source == KIT
    # The one prepared on the channel: typed in, then read on the kit
    await regulator.async_set(DOSER_DID, 1, "measurement", 7.8)
    await regulator.async_record(DOSER_DID, 1, at=T0 + timedelta(hours=1))
    assert last().value == 7.8 and last().source == MANUAL
    await regulator.async_set(DOSER_DID, 1, "test_kit", KIT)
    await regulator.async_set(DOSER_DID, 1, "reagent_ml", 0.4)
    await regulator.async_record(DOSER_DID, 1, at=T0 + timedelta(hours=2))
    assert last().source == KIT
    for kwargs in (
        {"value": 8.0, "amount": 1.0},
        {"amount": 0.5, "test": "nope"},
        {"amount": 0.5, "test": KIT, "parameter": "ca"},
        {"value": 8.0, "parameter": "zinc"},
    ):
        with pytest.raises(ValueError):
            await regulator.async_record(DOSER_DID, 1, **kwargs)
    await regulator.async_set(DOSER_DID, 1, "test_kit", MANUAL)
    with pytest.raises(ValueError):
        await regulator.async_record(DOSER_DID, 1, amount=0.5)


async def test_history_changes(hass: HomeAssistant, coordinator: Any) -> None:
    regulator, _clock = await _regulator(hass, coordinator)
    await _assisted(regulator)
    await regulator.async_record(DOSER_DID, 1, 8.0)
    later = T0 + timedelta(hours=1)
    result = await regulator.async_update_measurement(
        DOSER_DID, 1, T0, value=8.2, new_at=later
    )
    assert result == {"ok": True, "measurements": 1}
    assert regulator.store.series(DOSER_DID, "kh")[0].value == 8.2
    await regulator.async_update_measurement(DOSER_DID, 1, later)
    await regulator.async_delete_measurement(DOSER_DID, 1, later, "kh")
    assert regulator.store.series(DOSER_DID, "kh") == []
    with pytest.raises(ValueError):
        await regulator.async_delete_measurement(DOSER_DID, 1, later)


async def test_apply_dose_cases(hass: HomeAssistant, coordinator: Any) -> None:
    # Every other day: the table holds twice the daily dose
    regulator, _clock = await _regulator(hass, coordinator, {**ATTRS, "IntervalT1": 1})
    assert regulator.current_dose(DOSER_DID, 1) == 10
    await regulator.async_apply_dose(DOSER_DID, 1, 15)
    payload = coordinator.async_control.call_args.args[1]
    assert sum(d["amount_ml"] for d in decode_table(payload["CH1SWTime"])) == 30
    # Same table again: nothing sent
    coordinator.async_control.reset_mock()
    await regulator.async_apply_dose(DOSER_DID, 1, 10)
    coordinator.async_control.assert_not_called()
    # No program on the channel
    with pytest.raises(ValueError):
        await regulator.async_apply_dose(DOSER_DID, 2, 10)


async def test_log_dosed(hass: HomeAssistant, coordinator: Any) -> None:
    regulator, _clock = await _regulator(hass, coordinator)
    regulator.log_dosed(DOSER_DID, 1, T0, 0)
    regulator.log_dosed("unknown", 1, T0, 5)
    assert regulator.head_state(DOSER_DID, 1).daily == {}
    regulator.log_dosed(DOSER_DID, 1, T0, 2.5)
    regulator.log_dosed(DOSER_DID, 1, T0, 2.5)
    assert regulator.head_state(DOSER_DID, 1).daily == {T0.date().isoformat(): 5.0}


async def test_no_pump_data(hass: HomeAssistant, coordinator: Any) -> None:
    regulator, _clock = await _regulator(hass, coordinator)
    coordinator.data = {DOSER_DID: _doser({})}
    assert regulator.current_dose(DOSER_DID, 1) == 0
    coordinator.data = None
    assert regulator.heads() == []
    assert R.get_regulator(object()) is None


# =============================================================================
# reeftank
# =============================================================================


async def _tank(hass: HomeAssistant) -> tuple[str, str, str]:
    """A reeftank aquarium holding the pump: (device id, KH sensor, volume sensor)."""
    entry = MockConfigEntry(domain=DOMAIN)
    entry.add_to_hass(hass)
    device = dr.async_get(hass).async_get_or_create(
        config_entry_id=entry.entry_id, identifiers={(DOMAIN, DOSER_DID)}
    )
    ent_reg = er.async_get(hass)
    kh = ent_reg.async_get_or_create(
        "sensor", "reeftank", "aq1_kh", suggested_object_id="tank_kh"
    )
    volume = ent_reg.async_get_or_create(
        "sensor", "reeftank", "aq1_water_volume", suggested_object_id="tank_volume"
    )
    # Neither reeftank nor linked
    ent_reg.async_get_or_create("sensor", "other", "x_kh", suggested_object_id="o")
    ent_reg.async_get_or_create(
        "sensor", "reeftank", "aq2_kh", suggested_object_id="other_tank_kh"
    )
    hass.states.async_set(
        "sensor.other_tank_kh", "9", {"reef_parameter": "kh", "device_ids": ["x"]}
    )
    return device.id, kh.entity_id, volume.entity_id


def _kh(
    hass: HomeAssistant, entity_id: str, device: str, *tests: tuple[datetime, float]
) -> None:
    hass.states.async_set(
        entity_id,
        str(tests[-1][1]) if tests else "unknown",
        {
            "reef_parameter": "kh",
            "aquarium": "aq1",
            "device_ids": [device],
            "measurements": [
                {"at": at.isoformat(), "value": value, "parameter": "kh"}
                for at, value in tests
            ],
        },
    )


async def test_reeftank_volume_and_tests(hass: HomeAssistant, coordinator: Any) -> None:
    device, kh, volume = await _tank(hass)
    regulator, _clock = await _regulator(hass, coordinator)
    # Volume: none yet, then the aquarium's
    assert regulator.volume(DOSER_DID, 1) == (None, None)
    for value in ("unknown", "0"):
        hass.states.async_set(volume, value, {"device_ids": [device]})
        assert regulator.volume(DOSER_DID, 1) == (None, None)
    hass.states.async_set(volume, "300", {"device_ids": ["x"]})
    assert regulator.volume(DOSER_DID, 1) == (None, None)
    hass.states.async_set(volume, "300", {"device_ids": [device]})
    assert regulator.volume(DOSER_DID, 1) == (300.0, "reeftank")

    # Listed before the start: synced at start
    await regulator.async_set(DOSER_DID, 1, "potency", 0.1)
    await regulator.async_set(DOSER_DID, 1, "mode", "assisted")
    _kh(hass, kh, device, (T0, 8.0))
    await regulator.async_start()
    series = regulator.store.series(DOSER_DID, "kh")
    assert [(m.value, m.source) for m in series] == [(8.0, "reeftank")]
    assert regulator.measured_value(DOSER_DID, 1) == (8.0, "reeftank")

    # A new test, then corrected, then gone
    later = T0 + timedelta(days=1)
    _kh(hass, kh, device, (T0, 8.0), (later, 7.8))
    await hass.async_block_till_done()
    assert series[-1].value == 7.8
    _kh(hass, kh, device, (T0, 8.0), (later, 7.9))
    await hass.async_block_till_done()
    assert series[-1].value == 7.9
    _kh(hass, kh, device, (T0, 8.0))
    await hass.async_block_till_done()
    assert [m.value for m in series] == [8.0]
    # Another aquarium, another chemistry, a state removed: nothing
    hass.states.async_set(
        "sensor.other_tank_kh", "7", {"reef_parameter": "kh", "device_ids": ["x"]}
    )
    hass.states.async_set(
        "sensor.tank_ca", "430", {"reef_parameter": "ca", "device_ids": [device]}
    )
    hass.states.async_set("sensor.junk", "1", {"reef_parameter": 3})
    hass.states.async_remove("sensor.junk")
    await hass.async_block_till_done()
    assert [m.value for m in series] == [8.0]

    # Changed from the pump: forwarded to reeftank when it has the actions
    calls: list[tuple[str, dict[str, Any]]] = []

    async def _service(call: Any) -> None:
        calls.append((call.service, dict(call.data)))

    await regulator.async_update_measurement(DOSER_DID, 1, T0, value=8.1)
    assert calls == []
    hass.services.async_register("reeftank", "water_test_update", _service)
    hass.services.async_register("reeftank", "water_test_delete", _service)
    await regulator.async_update_measurement(DOSER_DID, 1, T0, value=8.2)
    assert calls[-1] == (
        "water_test_update",
        {"aquarium": "aq1", "parameter": "kh", "at": T0, "value": 8.2},
    )
    await regulator.async_delete_measurement(DOSER_DID, 1, T0)
    assert calls[-1][0] == "water_test_delete"
    # Typed on the pump: not forwarded; the aquarium sensor gone: not either
    await regulator.async_record(DOSER_DID, 1, 8.0, at=T0)
    await regulator.async_delete_measurement(DOSER_DID, 1, T0)
    assert len(calls) == 2
    regulator.store.series(DOSER_DID, "kh").append(
        R.Measurement(T0, "kh", 8.0, "reeftank")
    )
    hass.states.async_remove(kh)
    await regulator.async_delete_measurement(DOSER_DID, 1, T0)
    assert len(calls) == 2
    # Mode off: the sync leaves the chemistry alone
    await regulator.async_set(DOSER_DID, 1, "mode", "off")
    _kh(hass, kh, device, (T0, 8.0))
    await hass.async_block_till_done()
    state = hass.states.get(kh)
    assert state is not None and not regulator._sync(DOSER_DID, "kh", state)
    regulator.async_stop()


# =============================================================================
# Dose advice for reeftank (a test recorded there asks the dose)
# =============================================================================

KH_BUFFER = ("67fb654a-e8ba-468f-b5fd-56aa04fe1f47", "Aqua Forest - KH Buffer")


async def _regulated_tank(
    hass: HomeAssistant, coordinator: Any
) -> tuple[R.DoseRegulator, str, str]:
    """Channel 1 regulating KH (20 mL a day) in a reeftank aquarium whose KH
    sensor lists a first test on target: (regulator, device id, KH sensor)."""
    device, kh, _volume = await _tank(hass)
    regulator, _clock = await _regulator(hass, coordinator)
    await _assisted(regulator)
    _kh(hass, kh, device, (T0, 8.0))
    await regulator.async_start()
    return regulator, device, kh


async def test_advise_and_apply(hass: HomeAssistant, coordinator: Any) -> None:
    """Reeftank asks as soon as it recorded a test: the channel answers with
    its dose and the one it proposes; accepted, the table is rescaled, once."""
    regulator, device, kh = await _regulated_tank(hass, coordinator)
    state = regulator.head_state(DOSER_DID, 1)
    store = DoserStore(hass, "e1")
    store.set_supplement(DOSER_DID, 1, KH_BUFFER[0], 1000)
    coordinator.doser_store = store

    _kh(hass, kh, device, (T0, 8.0), (T0 + timedelta(days=1), 7.6))
    # Asked in the same breath, before anything else runs
    (advice,) = await regulator.async_advise("aq1", "kh")
    assert state.proposal is not None
    assert advice == {
        "id": f"{DOSER_DID}:1:{proposal_token(state.proposal)}",
        "status": "proposal",
        "device": "Reefdoser",
        "head": 1,
        "name": KH_BUFFER[1],
        "unit": "mL/d",
        "current": 20.0,
        "proposed": state.proposal.dose,
        "limited": state.proposal.limited,
    }
    assert advice["proposed"] > 20
    # Taken in once, whoever came first of the listener and the question
    await hass.async_block_till_done()
    assert [m.value for m in regulator.store.series(DOSER_DID, "kh")] == [8.0, 7.6]
    assert await regulator.async_advise("aq1", "kh") == [advice]
    # Another aquarium, a chemistry no channel regulates
    assert await regulator.async_advise("aq2", "kh") == []
    assert await regulator.async_advise("aq1", "ca") == []

    # Ids nobody answers for
    for unknown in ("other-did:1:1.000-2.000", f"{DOSER_DID}:9:1.000-2.000", "x"):
        assert await regulator.async_apply_advice(unknown) == {
            "applied": False,
            "status": "unknown",
        }
    coordinator.async_control.assert_not_called()

    result = await regulator.async_apply_advice(advice["id"])
    assert result == {"applied": True, "status": "applied", "dose": advice["proposed"]}
    payload = coordinator.async_control.call_args.args[1]
    assert (
        sum(d["amount_ml"] for d in decode_table(payload["CH1SWTime"]))
        == advice["proposed"]
    )
    assert state.proposal is None and state.history[-1]["action"] == "applied"
    # Applied: no longer pending, here or for reeftank
    assert await regulator.async_apply_advice(advice["id"]) == {
        "applied": False,
        "status": "stale",
    }
    assert coordinator.async_control.call_count == 1
    assert await regulator.async_advise("aq1", "kh") == []
    regulator.async_stop()


async def test_advice_outdated_confirmed_and_suspect(
    hass: HomeAssistant, coordinator: Any
) -> None:
    """A dose shown before a newer test is never the one applied; a result
    on target confirms the dose; one off the history proposes nothing."""
    regulator, device, kh = await _regulated_tank(hass, coordinator)
    state = regulator.head_state(DOSER_DID, 1)

    # On target: confirmed, nothing sent (no stock store: no supplement name)
    (confirmed,) = await regulator.async_advise("aq1", "kh")
    assert confirmed["status"] == "confirmed" and confirmed["name"] is None
    assert confirmed["current"] == confirmed["proposed"] == 20.0
    assert await regulator.async_apply_advice(confirmed["id"]) == {
        "applied": False,
        "status": "confirmed",
        "dose": 20.0,
    }
    coordinator.async_control.assert_not_called()
    assert state.history[-1]["action"] == "confirmed"

    # Declined (nothing called): the proposal stays; a newer test replaces it
    day1, day2, day3 = (T0 + timedelta(days=n) for n in (1, 2, 3))
    _kh(hass, kh, device, (T0, 8.0), (day1, 7.6))
    (first,) = await regulator.async_advise("aq1", "kh")
    assert state.status == "proposal"
    _kh(hass, kh, device, (T0, 8.0), (day1, 7.6), (day2, 7.7))
    (second,) = await regulator.async_advise("aq1", "kh")
    assert second["status"] == "proposal" and second["id"] != first["id"]
    assert await regulator.async_apply_advice(first["id"]) == {
        "applied": False,
        "status": "stale",
    }
    coordinator.async_control.assert_not_called()
    assert state.proposal is not None

    # Far from what the history predicts: test again, nothing to apply
    _kh(hass, kh, device, (T0, 8.0), (day1, 7.6), (day2, 7.7), (day3, 12.0))
    (suspect,) = await regulator.async_advise("aq1", "kh")
    assert state.status == "retest_suggested"
    assert suspect["status"] == "suspect" and suspect["proposed"] is None
    assert suspect["current"] == 20.0 and suspect["id"] == f"{DOSER_DID}:1:-"
    assert await regulator.async_apply_advice(suspect["id"]) == {
        "applied": False,
        "status": "stale",
    }
    regulator.async_stop()


async def test_dose_changed_by_hand_outdates_the_proposal(
    hass: HomeAssistant, coordinator: Any
) -> None:
    """The table changed in the app after the proposal: what the user was
    shown is not applied, and a new proposal starts from the new dose."""
    regulator, device, kh = await _regulated_tank(hass, coordinator)
    _kh(hass, kh, device, (T0, 8.0), (T0 + timedelta(days=1), 7.6))
    (shown,) = await regulator.async_advise("aq1", "kh")
    assert shown["current"] == 20.0

    # 15 + 15 mL a day now
    more = [{"time": 480, "amount_ml": 15}, {"time": 1200, "amount_ml": 15}]
    coordinator.data = {DOSER_DID: _doser({**ATTRS, "CH1SWTime": encode_table(more)})}
    assert regulator.current_dose(DOSER_DID, 1) == 30
    assert await regulator.async_apply_advice(shown["id"]) == {
        "applied": False,
        "status": "stale",
    }
    coordinator.async_control.assert_not_called()
    state = regulator.head_state(DOSER_DID, 1)
    assert state.proposal is not None and state.proposal.current == 30
    (fresh,) = await regulator.async_advise("aq1", "kh")
    assert fresh["current"] == 30.0 and fresh["id"] != shown["id"]

    # Asked again after another change: the advice follows the pump by itself
    less = [{"time": 480, "amount_ml": 12}, {"time": 1200, "amount_ml": 12}]
    coordinator.data = {DOSER_DID: _doser({**ATTRS, "CH1SWTime": encode_table(less)})}
    (again,) = await regulator.async_advise("aq1", "kh")
    assert again["current"] == 24.0
    assert (await regulator.async_apply_advice(again["id"]))["applied"] is True
    coordinator.async_control.assert_awaited_once()
    regulator.async_stop()


async def test_advise_takes_the_test_in_by_itself(
    hass: HomeAssistant, coordinator: Any
) -> None:
    """Nothing listens to the sensor (regulator not started): the question
    alone brings the test in, and saves it."""
    device, kh, _volume = await _tank(hass)
    regulator, _clock = await _regulator(hass, coordinator)
    await _assisted(regulator)
    notified: list[bool] = []
    regulator.store.async_add_listener(lambda: notified.append(True))
    _kh(hass, kh, device, (T0, 8.0))
    assert regulator.store.series(DOSER_DID, "kh") == []
    (advice,) = await regulator.async_advise("aq1", "kh")
    assert advice["status"] == "confirmed"
    assert [m.source for m in regulator.store.series(DOSER_DID, "kh")] == ["reeftank"]
    assert notified
    # A pump that left the account while its id was on a screen
    assert regulator._pump_name("gone") == "gone"


async def test_trace_elements_of_reeftank_are_read_in_ppm(
    hass: HomeAssistant, coordinator: Any
) -> None:
    """Reeftank counts iodine in ppb, the regulation in ppm: 50 ppb there
    is 0.05 here, and a correction goes back in ppb."""
    device, _kh_sensor, _volume = await _tank(hass)
    regulator, _clock = await _regulator(hass, coordinator)
    await regulator.async_set(DOSER_DID, 1, "tank_volume", 100)
    await regulator.async_set(DOSER_DID, 1, "mode", "assisted")
    await regulator.async_set(DOSER_DID, 1, "parameter", "i")
    # 1 mL raises 0.004 mg/L in the 100 L of the tank
    await regulator.async_set(DOSER_DID, 1, "potency", 0.004)
    assert regulator.head_state(DOSER_DID, 1).settings.target == 0.06  # ppm
    iodine = er.async_get(hass).async_get_or_create(
        "sensor", "reeftank", "aq1_i", suggested_object_id="tank_i"
    )

    def listed(*tests: tuple[datetime, float]) -> None:
        hass.states.async_set(
            iodine.entity_id,
            str(tests[-1][1]),
            {
                "reef_parameter": "i",
                "aquarium": "aq1",
                "unit_of_measurement": "ppb",
                "device_ids": [device],
                "measurements": [
                    {"at": at.isoformat(), "value": value, "parameter": "i"}
                    for at, value in tests
                ],
            },
        )

    week = T0 + timedelta(days=7)
    listed((T0, 60))
    await regulator.async_start()
    series = regulator.store.series(DOSER_DID, "i")
    assert [m.value for m in series] == [0.06]
    assert regulator.measured_value(DOSER_DID, 1) == (0.06, "reeftank")

    listed((T0, 60), (week, 50))
    (advice,) = await regulator.async_advise("aq1", "i")
    assert [m.value for m in series] == [0.06, 0.05]
    assert not series[-1].suspect and advice["status"] in ("proposal", "confirmed")

    calls: list[dict[str, Any]] = []

    async def _service(call: Any) -> None:
        calls.append(dict(call.data))

    hass.services.async_register("reeftank", "water_test_update", _service)
    await regulator.async_update_measurement(DOSER_DID, 1, week, value=0.055)
    assert calls == [{"aquarium": "aq1", "parameter": "i", "at": week, "value": 55.0}]
    regulator.async_stop()


async def test_dose_advisor_is_offered_to_reeftank(
    hass: HomeAssistant, coordinator: Any
) -> None:
    """The advisor registered for reeftank finds the pump of the aquarium
    among the entries, and leads an accepted advice back to its channel."""
    regulator, device, kh = await _regulated_tank(hass, coordinator)
    _kh(hass, kh, device, (T0, 8.0), (T0 + timedelta(days=1), 7.6))
    hass.data[DOMAIN] = {"e1": coordinator, "no-doser": object()}

    # No registry yet: nothing to withdraw
    R.async_unregister_advisor(hass)
    R.async_register_advisor(hass)
    advisor = hass.data[R.DOSE_ADVISORS][DOMAIN]
    (advice,) = await advisor["advise"]("aq1", "kh")
    assert advice["id"].startswith(f"e1:{DOSER_DID}:1:")
    assert advice["status"] == "proposal"
    assert await advisor["advise"]("aq2", "kh") == []

    assert await advisor["apply"]("nobody:x:1:1.000-2.000") == {
        "applied": False,
        "status": "unknown",
    }
    result = await advisor["apply"](advice["id"])
    assert result == {"applied": True, "status": "applied", "dose": advice["proposed"]}
    coordinator.async_control.assert_awaited_once()

    # Kept while a pump is set up, withdrawn with the last one; the advisors
    # of the other integrations stay
    hass.data[R.DOSE_ADVISORS]["redsea"] = {}
    R.async_unregister_advisor(hass)
    assert DOMAIN in hass.data[R.DOSE_ADVISORS]
    del hass.data[DOMAIN]["e1"]
    R.async_unregister_advisor(hass)
    assert hass.data[R.DOSE_ADVISORS] == {"redsea": {}}
    regulator.async_stop()


# =============================================================================
# Entities and services
# =============================================================================


async def _entities(hass: HomeAssistant, coordinator: Any) -> dict[str, Any]:
    """Regulation entities of channel 1 by translation key, added to hass."""
    from custom_components.aquamedic.button import async_setup_entry as button_setup
    from custom_components.aquamedic.number import async_setup_entry as number_setup
    from custom_components.aquamedic.select import async_setup_entry as select_setup
    from custom_components.aquamedic.sensor import async_setup_entry as sensor_setup
    from tests.test_reefdoser import _setup

    found: dict[str, Any] = {}
    for setup in (select_setup, number_setup, button_setup, sensor_setup):
        for entity in await _setup(setup, hass, coordinator):
            key = getattr(entity, "translation_key", None) or ""
            if key.startswith("regulation_") and entity._channel == 1:
                entity.hass = hass
                entity.entity_id = f"sensor.{key}_1"
                found[key] = entity
    return found


async def test_entities(hass: HomeAssistant, coordinator: Any) -> None:
    regulator, _clock = await _regulator(hass, coordinator)
    entities = await _entities(hass, coordinator)
    assert len(entities) == 20
    for entity in entities.values():
        entity.async_write_ha_state = lambda: None
        await entity.async_added_to_hass()
    mode = entities["regulation_mode"]
    assert mode.options == ["off", "assisted"] and mode.current_option == "off"
    await mode.async_select_option("assisted")
    parameter = entities["regulation_parameter"]
    assert "kh" in parameter.options
    # A parameter the catalog no longer offers stays shown
    regulator.head_state(DOSER_DID, 1).settings.parameter = "zinc"
    assert parameter.options[-1] == "zinc"
    regulator.head_state(DOSER_DID, 1).settings.parameter = "kh"
    await parameter.async_select_option("kh")

    kit = entities["regulation_test_kit"]
    reagent = entities["regulation_reagent"]
    assert kit.current_option == MANUAL and not reagent.available
    assert reagent.native_unit_of_measurement == "mL"
    assert reagent.native_max_value == R.SETTING_BOUNDS["reagent_ml"][1]
    assert kit.extra_state_attributes == {
        "reef_role": "regulation_test_kit",
        "channel": 1,
    }
    label = next(o for o in kit.options if "Red Sea" in o)
    await kit.async_select_option(label)
    assert kit.current_option == label and reagent.available
    assert kit.extra_state_attributes["test_id"] == KIT
    assert reagent.native_max_value == WATER_TESTS[KIT].amounts()[1]
    # What is left in the 1 mL syringe gives the reagent used
    left = entities["regulation_reagent_left"]
    assert left.available and left.native_value == 1.0
    assert (left.native_min_value, left.native_max_value) == (0.0, 1.0)
    await left.async_set_native_value(0.35)
    assert left.native_value == 0.35 and reagent.native_value == 0.65
    unverified = next(
        t for t, w in WATER_TESTS.items() if w.parameter == "kh" and not w.verified
    )
    assert WATER_TESTS[unverified].label + " ⚠" in kit.options
    regulator.head_state(DOSER_DID, 1).settings.test_kit = "gone"
    assert kit.options[-1] == "gone"
    regulator.head_state(DOSER_DID, 1).settings.test_kit = KIT
    drops = next((t for t, w in WATER_TESTS.items() if w.amount_unit == "drops"), None)
    if drops is not None:
        regulator.head_state(DOSER_DID, 1).settings.parameter = WATER_TESTS[
            drops
        ].parameter
        regulator.head_state(DOSER_DID, 1).settings.test_kit = drops
        assert reagent.native_unit_of_measurement == "drops"
        regulator.head_state(DOSER_DID, 1).settings.parameter = "kh"
        regulator.head_state(DOSER_DID, 1).settings.test_kit = KIT

    target = entities["regulation_target"]
    assert target.native_unit_of_measurement == "dKH" and target.native_step == 0.01
    await target.async_set_native_value(8.4)
    assert target.native_value == 8.4
    potency = entities["regulation_potency"]
    assert potency.native_step == 0.001
    assert potency.native_unit_of_measurement == "dKH/mL/100L"
    await potency.async_set_native_value(0.1)
    volume = entities["regulation_tank_volume"]
    await volume.async_set_native_value(100)
    assert volume.extra_state_attributes["volume_used"] == 100
    with pytest.raises(Exception, match="within"):
        await target.async_set_native_value(-5)

    await entities["regulation_measurement"].async_set_native_value(7.6)
    await kit.async_select_option(MANUAL)
    await entities["regulation_record"].async_press()
    status = entities["regulation_status"]
    assert status.native_value == "proposal"
    assert status.extra_state_attributes["unit"] == "dKH"
    proposed = entities["regulation_proposed_dose"]
    assert proposed.native_value is not None
    assert proposed.extra_state_attributes["current_dose"] == 20
    assert proposed.native_unit_of_measurement == "mL"
    assert entities["regulation_consumption"].native_value is None
    assert entities["regulation_consumption"].native_unit_of_measurement == "dKH/d"
    last = entities["regulation_last_measurement"]
    assert last.native_value == 7.6
    assert last.extra_state_attributes["measurements"][0]["value"] == 7.6
    assert (
        entities["regulation_tank_volume_used"].extra_state_attributes["source"]
        == "user"
    )
    await entities["regulation_dismiss"].async_press()
    assert proposed.native_value is None
    await entities["regulation_apply"].async_press()
    # A table that cannot be rescaled: the error reaches the UI
    regulator.head_state(DOSER_DID, 1).proposal = R.Proposal(
        30, 0, 0, 0, None, 7, 8, T0
    )
    coordinator.data = {DOSER_DID: _doser({**ATTRS, "CH1SWTime": "00" * 96})}
    with pytest.raises(Exception, match="program"):
        await entities["regulation_apply"].async_press()
    status._handle_coordinator_update()
    for entity in entities.values():
        await entity.async_will_remove_from_hass()
    # Without a regulator: no entity
    from custom_components.aquamedic.dose_regulation_entities import regulation_entities

    coordinator.regulation = None
    assert regulation_entities(coordinator, "sensor") == []
    coordinator.regulation = regulator
    assert regulation_entities(coordinator, "switch") == []


async def test_services(hass: HomeAssistant, coordinator: Any) -> None:
    from custom_components.aquamedic.services import (
        async_register_services,
        async_unregister_services,
    )

    regulator, _clock = await _regulator(hass, coordinator)
    await _assisted(regulator)
    entry = MockConfigEntry(domain=DOMAIN, entry_id="svc")
    entry.add_to_hass(hass)
    hass.data.setdefault(DOMAIN, {})["svc"] = coordinator
    ent_reg = er.async_get(hass)
    entity = ent_reg.async_get_or_create(
        "sensor",
        DOMAIN,
        f"{DOSER_DID}_regulation_last_measurement_1",
        config_entry=entry,
    )
    other = ent_reg.async_get_or_create(
        "sensor", DOMAIN, f"{DOSER_DID}_doser_schedule_1"
    )
    async_register_services(hass)

    async def call(service: str, **data: Any) -> dict[str, Any]:
        return await hass.services.async_call(  # type: ignore[return-value]
            DOMAIN,
            service,
            {"entity_id": entity.entity_id, **data},
            blocking=True,
            return_response=True,
        )

    assert (
        await call("record_measurement", value=8.0, measured_at="2026-10-01 12:00:00")
    )["ok"]
    at = regulator.store.series(DOSER_DID, "kh")[0].at.isoformat()
    result = await call(
        "update_measurement",
        measured_at=at,
        value=8.1,
        new_measured_at="2026-10-01 13:00:00",
    )
    assert result["ok"]
    at = regulator.store.series(DOSER_DID, "kh")[0].at.isoformat()
    assert (await call("delete_measurement", measured_at=at))["ok"]
    bad = await call("delete_measurement", measured_at="nope")
    assert bad["ok"] is False
    assert (await call("update_measurement", measured_at=at))["ok"] is False
    response = await hass.services.async_call(
        DOMAIN,
        "record_measurement",
        {"entity_id": other.entity_id, "value": 1},
        blocking=True,
        return_response=True,
    )
    assert response is not None and response["ok"] is False
    coordinator.regulation = None
    assert (await call("record_measurement", value=8.0))["ok"] is False
    async_unregister_services(hass)
    assert not hass.services.has_service(DOMAIN, "record_measurement")


async def test_small_paths(hass: HomeAssistant, coordinator: Any) -> None:
    from custom_components.aquamedic import catalog_sections as S

    regulator, _clock = await _regulator(hass, coordinator)
    assert R.DoseRegulator.now(regulator).tzinfo is not None
    assert regulator.measured_value(DOSER_DID, 1) == (None, None)
    entities = await _entities(hass, coordinator)
    consumption = entities["regulation_consumption"]
    assert consumption.extra_state_attributes == {
        "reef_role": "regulation_consumption",
        "channel": 1,
    }
    assert entities["regulation_tank_volume_used"].native_value is None
    # The catalogs of the dosing pumps, set up and unloaded
    entry = MockConfigEntry(domain=DOMAIN)
    entry.add_to_hass(hass)
    with (
        pytest.MonkeyPatch.context() as patcher,
    ):
        setup = AsyncMock()
        unload = AsyncMock()
        patcher.setattr(S, "async_setup_catalog", setup)
        patcher.setattr(S, "async_unload_catalog", unload)
        await S.async_setup_catalogs(hass, entry)
        assert setup.await_count == len(S.CATALOGS)
        await S.async_unload_catalogs(hass, entry)
        assert unload.await_count == len(S.CATALOGS)
