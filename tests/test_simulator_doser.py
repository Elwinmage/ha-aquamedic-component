"""Dosing pumps of scripts/gizwits_simulator.py: demo program, clock, calibration."""

from __future__ import annotations

import json
import pathlib
import time

from custom_components.aquamedic.const import (
    REEFDOSER_EVO3_PRODUCT_KEY,
    REEFDOSER_EVO5_PRODUCT_KEY,
)
from custom_components.aquamedic.doser import channel_count, decode_table
from tests.test_simulator_lan import sim

SCRIPTS = pathlib.Path(__file__).parent.parent / "scripts"


def test_demo_program_of_every_channel():
    device = sim.VirtualDevice("reefdoser", 0)
    attrs = device.attrs
    assert device.alias == "Aqua Medic Reefdoser EVO 5 #1"
    assert channel_count(REEFDOSER_EVO5_PRODUCT_KEY, attrs) == 5
    for ch in range(1, 6):
        assert decode_table(attrs[f"CH{ch}SWTime"]), ch
    assert len(decode_table(attrs["CH2SWTime"])) == 8
    assert attrs["Timer4ON"] == 0
    assert attrs["IntervalT5"] == 1

    evo3 = sim.VirtualDevice("reefdoser3", 0)
    assert evo3.alias == "Aqua Medic Reefdoser EVO 3 #1"
    assert channel_count(REEFDOSER_EVO3_PRODUCT_KEY, evo3.attrs) == 3
    assert "CH4SWTime" not in evo3.attrs
    # Other devices keep their name
    assert sim.VirtualDevice("smartdrift", 1).alias == "Aqua Medic Smartdrift #2"


def test_clock_follows_the_time():
    clock = sim.reefdoser_clock(time.struct_time((2026, 12, 8, 13, 5, 42, 1, 342, 0)))
    assert clock == {"YMDData": "141a0c08", "HMSData": "000d052a"}
    device = sim.VirtualDevice("reefdoser3", 0)
    latest = device.to_latest()["attr"]
    assert latest["YMDData"] != "00000000"
    assert latest["HMSData"] != "00000000"
    assert device.lan_status()
    # Not a doser: no clock to keep
    assert "YMDData" not in sim.VirtualDevice("smartdrift", 0).to_latest()["attr"]


def test_calibration_is_timed(monkeypatch):
    device = sim.VirtualDevice("reefdoser", 0)
    clock = [100.0]
    monkeypatch.setattr(sim.time, "monotonic", lambda: clock[0])
    device.update_attrs({"CALSet": 2, "CALSW": 1})
    device.update_attrs({"CALSW": 1})  # still running: same start
    clock[0] += 37.4
    device.update_attrs({"CALSW": 0})
    assert device.attrs["time1"] == 37
    assert device.attrs["CALSW"] == 0
    # Bounded as the datapoint is
    device.update_attrs({"CALSW": "1"})
    device.update_attrs({"CALSW": 0})
    assert device.attrs["time1"] == sim.REEFDOSER_CALIBRATION_MIN_S
    device.update_attrs({"CALSW": True})
    clock[0] += 1000
    device.update_attrs({"CALSW": False})
    assert device.attrs["time1"] == sim.REEFDOSER_CALIBRATION_MAX_S
    # Switched off without having been on: time1 left alone
    device.update_attrs({"CALSW": 0})
    assert device.attrs["time1"] == sim.REEFDOSER_CALIBRATION_MAX_S


def test_evo_config_runs_without_root():
    config = json.loads((SCRIPTS / "gizwits_sim_config_evo.json").read_text())
    assert not sim.needs_root(config)
    state = sim.SimulatorState(config)
    names = sorted(dev.alias for dev in state.devices.values())
    assert names == [
        "Aqua Medic Reefdoser EVO 1 #1",
        "Aqua Medic Reefdoser EVO 3 #1",
        "Aqua Medic Reefdoser EVO 5 #1",
    ]
    assert [dev.lan_ip for dev in state.devices.values()] == [None, "127.0.0.13", None]
    default = json.loads((SCRIPTS / "gizwits_sim_config.json").read_text())
    assert sim.needs_root(default)
    assert sim.needs_root({"devices": [{"lan_ips": ["192.168.1.2"]}]})
