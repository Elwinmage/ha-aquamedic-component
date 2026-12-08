"""The local network side of scripts/gizwits_simulator.py.

The simulator has its own implementation of the Gizwits LAN protocol, written
apart from local.py on purpose: these tests check that both agree, so the
simulator stays a pump the integration can talk to. No socket is opened: the
protocol is driven packet by packet.
"""

from __future__ import annotations

import importlib.util
import logging
import pathlib
import struct
import sys
from typing import Any

import pytest

from custom_components.aquamedic import local
from custom_components.aquamedic.const import (
    DC_RUNNER_PRODUCT_KEY,
    DC_RUNNER_SERIES_PRODUCT_KEY,
    REEFDOSER_EVO3_PRODUCT_KEY,
    REEFDOSER_EVO5_PRODUCT_KEY,
    SMARTDRIFT_PRODUCT_KEY,
)
from custom_components.aquamedic.local import LocalSchema, build_packet, split_packet


def _load_simulator() -> Any:
    path = pathlib.Path(__file__).parent.parent / "scripts" / "gizwits_simulator.py"
    spec = importlib.util.spec_from_file_location("gizwits_simulator", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    # The script sets up logging for its own use: leave the test run as it was.
    root = logging.getLogger()
    level, handlers = root.level, root.handlers[:]
    sys.modules[spec.name] = module
    try:
        spec.loader.exec_module(module)
    finally:
        root.setLevel(level)
        root.handlers[:] = handlers
    return module


sim = _load_simulator()

# Models with a byte layout, hence a local network side.
LAN_TYPES = [
    "smartdrift",
    "dc_runner_return",
    "dc_skimmer",
    "reefdoser",
    "reefdoser3",
    "reefdoser1",
]


def _schema(device: Any) -> LocalSchema:
    """What the integration builds from the document the simulator serves."""
    return LocalSchema(sim.DATAPOINTS[device.product_key]())


def _plain(value: Any) -> Any:
    return value.lower() if isinstance(value, str) else int(value)


class FakeClient:
    """A TCP client of a simulated pump: keeps what the pump sends."""

    def __init__(self) -> None:
        self.received = b""

    def sendall(self, data: bytes) -> None:
        self.received += data

    def packets(self) -> list[tuple[int, bytes]]:
        """Packets received since the last call."""
        out = []
        while (found := split_packet(self.received)) is not None:
            cmd, payload, used = found
            self.received = self.received[used:]
            out.append((cmd, payload))
        return out


def _logged_in(device_type: str) -> tuple[Any, Any, FakeClient]:
    device = sim.VirtualDevice(device_type, 0)
    pump = sim.LanPump(device, "127.0.0.1")
    client = FakeClient()
    assert pump.answer(client, "peer", sim.LAN_PASSCODE, b"", False) is False
    ((_cmd, passcode),) = client.packets()
    assert pump.answer(client, "peer", sim.LAN_LOGIN, passcode, False) is True
    client.packets()
    return device, pump, client


# ── Products ──────────────────────────────────────────────────────────────────


def test_product_keys_are_the_ones_of_the_integration():
    assert sim.PRODUCT_KEYS["smartdrift"] == SMARTDRIFT_PRODUCT_KEY
    assert sim.PRODUCT_KEYS["dc_runner"] == DC_RUNNER_PRODUCT_KEY
    assert sim.PRODUCT_KEYS["dc_skimmer"] == DC_RUNNER_SERIES_PRODUCT_KEY
    assert sim.PRODUCT_KEYS["dc_runner_return"] == DC_RUNNER_SERIES_PRODUCT_KEY
    assert sim.PRODUCT_KEYS["reefdoser"] == REEFDOSER_EVO5_PRODUCT_KEY
    assert sim.PRODUCT_KEYS["reefdoser3"] == REEFDOSER_EVO3_PRODUCT_KEY
    # Every type has its defaults and its document.
    for device_type, product_key in sim.PRODUCT_KEYS.items():
        assert device_type in sim.DEFAULT_ATTRS
        assert device_type in sim.PRODUCT_NAMES
        assert product_key in sim.DATAPOINTS


def test_the_derivation_of_a_smaller_doser_gives_the_real_evo3_document():
    """What the assumed EVO 1 document rests on."""
    derived = sim._reduce_reefdoser_schema(
        sim._capture(REEFDOSER_EVO5_PRODUCT_KEY), 3, "key", "name"
    )
    real = sim._capture(REEFDOSER_EVO3_PRODUCT_KEY)
    fields = ("name", "id", "type", "data_type", "position", "enum", "uint_spec")
    assert [{f: a.get(f) for f in fields} for a in derived["entities"][0]["attrs"]] == [
        {f: a.get(f) for f in fields} for a in real["entities"][0]["attrs"]
    ]
    # The capture it comes from is left untouched.
    evo5 = sim._capture(REEFDOSER_EVO5_PRODUCT_KEY)["entities"][0]["attrs"]
    assert len(evo5) == 29
    assert evo5[12]["position"]["len"] == 3


def test_the_assumed_evo1_has_one_channel():
    document = sim.DATAPOINTS[sim.REEFDOSER_EVO1_SIM_PRODUCT_KEY]()
    names = [a["name"] for a in document["entities"][0]["attrs"]]
    assert "CH1SWTime" in names
    assert "CH2SWTime" not in names
    assert "channe2" not in names
    device = sim.VirtualDevice("reefdoser1", 0)
    assert set(device.attrs) == set(names)


def test_the_legacy_runner_has_no_local_side():
    assert sim.lan_layout_for(DC_RUNNER_PRODUCT_KEY) is None
    assert sim.lan_layout_for("unknown") is None
    state = sim.SimulatorState(
        {
            "username": "u",
            "password": "p",
            "devices": [
                {"type": "dc_runner", "lan_ips": ["127.0.0.9"]},
                {"type": "smartdrift", "count": 2, "lan_ips": ["127.0.0.10"]},
            ],
        }
    )
    assert [d.lan_ip for d in state.devices.values()] == [None, "127.0.0.10", None]


def test_a_missing_capture_is_reported():
    with pytest.raises(FileNotFoundError, match="no datapoint file"):
        sim._capture("0" * 32)


# ── Status layout ─────────────────────────────────────────────────────────────


@pytest.mark.parametrize("device_type", LAN_TYPES)
def test_the_integration_reads_the_status_of_every_model(device_type):
    device = sim.VirtualDevice(device_type, 0)
    schema = _schema(device)
    assert device.layout.length == schema.length
    assert device.layout.write_length == schema.write_length
    assert device.layout.flag_bytes == schema.flag_bytes
    # Give every datapoint a value of its own, as far as its size allows.
    for index, attr in enumerate(schema.attrs, start=1):
        pos = attr["position"]
        if attr["data_type"] == "binary":
            device.attrs[attr["name"]] = bytes(
                (index + i) % 256 for i in range(pos["len"])
            ).hex()
        else:
            bits = pos["len"] if pos["unit"] == "bit" else 8 * pos["len"]
            device.attrs[attr["name"]] = index % (1 << bits)
    values = schema.decode(device.lan_status())
    assert {k: _plain(v) for k, v in values.items()} == {
        k: _plain(v) for k, v in device.attrs.items()
    }


def test_an_unreadable_value_is_reported_as_zero():
    device = sim.VirtualDevice("reefdoser3", 0)
    device.attrs.update({"IntervalT1": "soon", "CH1SWTime": 12, "CH2SWTime": "zz"})
    values = _schema(device).decode(device.lan_status())
    assert values["IntervalT1"] == 0
    assert values["CH1SWTime"] == "00" * 96
    assert values["CH2SWTime"] == "00" * 96


@pytest.mark.parametrize(
    ("device_type", "changes"),
    [
        ("smartdrift", {"Flow": 40, "Frequency": 55, "Mode": 3, "TimerON": 1}),
        ("smartdrift", {"AutoTime47": "0102030405060708", "SwitchON": 0}),
        ("dc_skimmer", {"Motor_Speed": 45}),
        ("dc_runner_return", {"SwitchON": 0, "AutoMode": 2, "AutoTime00": "aa" * 6}),
        ("reefdoser3", {"channe3": 1, "CALSet": 2, "IntervalT2": 30}),
        ("reefdoser3", {"CH2SWTime": "0b000001" + "00" * 92}),
        ("reefdoser", {"Timer5ON": 1, "CALSet": 4, "CH5SWTime": "14000005" * 24}),
        ("reefdoser1", {"switch": 0, "CH1SWTime": "08000005" + "00" * 92}),
    ],
)
def test_the_simulator_understands_a_write_of_the_integration(device_type, changes):
    device = sim.VirtualDevice(device_type, 0)
    schema = _schema(device)
    flags, data = schema.encode_write(device.lan_status(), changes)
    # After the status read: a dosing pump sets its clock on it
    before = dict(device.attrs)
    assert device.layout.decode_write(flags, data) == changes
    device.update_attrs(device.layout.decode_write(flags, data))
    # Only what was written has changed.
    assert device.attrs == {**before, **changes}


def test_a_write_of_the_wrong_size_is_refused():
    layout = sim.VirtualDevice("reefdoser3", 0).layout
    with pytest.raises(ValueError, match="expected 3 and 302"):
        layout.decode_write(bytes(2), bytes(302))
    with pytest.raises(ValueError, match="expected 3 and 302"):
        layout.decode_write(bytes(3), bytes(301))


# ── Packets ───────────────────────────────────────────────────────────────────


@pytest.mark.parametrize("size", [0, 1, 124, 125, 300, 20000])
def test_packets_are_the_ones_of_the_integration(size):
    payload = bytes(i % 251 for i in range(size))
    packet = sim.lan_packet(0x0093, payload)
    assert packet == build_packet(0x0093, payload)
    assert sim.lan_split(packet + b"next") == (0x0093, payload, len(packet))
    assert sim.lan_split(packet[:-1]) is None if size else True
    assert sim.lan_split(packet[:4]) is None


def test_a_flag_byte_can_be_set():
    packet = sim.lan_packet(0x0094, b"\x00\x00\x00\x01", flag=1)
    assert packet.hex(" ") == "00 00 00 03 07 01 00 94 00 00 00 01"
    # The integration does not mind it.
    assert split_packet(packet) == (0x0094, b"\x00\x00\x00\x01", len(packet))


@pytest.mark.parametrize(
    "data",
    [
        b"GET / HTTP/1.1",  # not this protocol
        sim.LAN_HEADER + b"\xff\xff\xff\xff\x01",  # runaway length
        sim.LAN_HEADER + b"\x02\x00\x00",  # too short to hold a command
    ],
)
def test_what_is_not_a_packet_is_refused(data):
    with pytest.raises(ValueError):
        sim.lan_split(data)


# ── Discovery and sessions ────────────────────────────────────────────────────


def test_the_discovery_reply_is_the_one_the_integration_parses():
    device = sim.VirtualDevice("reefdoser3", 0)
    reply = sim.LanPump(device, "127.0.0.1").discovery_reply()
    cmd, payload, _used = split_packet(reply)
    assert cmd == local.CMD_DISCOVER_REPLY
    did, mac, firmware, product_key = local._lv_fields(payload)
    assert did.decode() == device.did
    assert len(mac) == 6
    assert firmware.decode() == device.lan_firmware
    assert product_key.decode() == REEFDOSER_EVO3_PRODUCT_KEY


def test_the_identity_of_a_device_is_stable():
    first, again = (
        sim.VirtualDevice("smartdrift", 1),
        sim.VirtualDevice("smartdrift", 1),
    )
    other = sim.VirtualDevice("smartdrift", 0)
    assert (first.did, first.lan_mac, first.lan_passcode) == (
        again.did,
        again.lan_mac,
        again.lan_passcode,
    )
    assert first.lan_mac != other.lan_mac
    assert first.lan_passcode != other.lan_passcode
    assert first.lan_firmware == "04020B25"


def test_a_plain_login():
    device = sim.VirtualDevice("smartdrift", 0)
    pump = sim.LanPump(device, "127.0.0.1")
    client = FakeClient()
    assert pump.answer(client, "peer", sim.LAN_PASSCODE, b"", False) is False
    assert client.packets() == [
        (local.CMD_PASSCODE_RESP, struct.pack(">H", 10) + device.lan_passcode)
    ]
    login = struct.pack(">H", 10) + device.lan_passcode
    assert pump.answer(client, "peer", sim.LAN_LOGIN, login, False) is True
    assert client.packets() == [(local.CMD_LOGIN_RESP, b"\x00")]


def test_the_runner_module_is_chatty_after_a_login():
    """As seen on the real pump: the reply twice, then a notice."""
    _device, _pump, client = _logged_in("smartdrift")
    assert client.received == b""
    device = sim.VirtualDevice("dc_skimmer", 0)
    pump = sim.LanPump(device, "127.0.0.1")
    client = FakeClient()
    login = struct.pack(">H", 10) + device.lan_passcode
    assert pump.answer(client, "peer", sim.LAN_LOGIN, login, False) is True
    assert client.packets() == [
        (local.CMD_LOGIN_RESP, b"\x00"),
        (local.CMD_LOGIN_RESP, b"\x00"),
        (sim.LAN_NOTICE, b"\x01"),
    ]


def test_a_wrong_passcode_gives_access_to_nothing():
    device = sim.VirtualDevice("dc_skimmer", 0)
    pump = sim.LanPump(device, "127.0.0.1")
    client = FakeClient()
    wrong = struct.pack(">H", 4) + b"nope"
    assert pump.answer(client, "peer", sim.LAN_LOGIN, wrong, False) is False
    assert client.packets() == [(local.CMD_LOGIN_RESP, b"\x01")]
    read = bytes([sim.LAN_ACTION_READ])
    assert pump.answer(client, "peer", sim.LAN_STATUS, read, False) is False
    assert pump.answer(client, "peer", sim.LAN_MODULE_INFO, b"", False) is False
    assert client.packets() == []
    # A heartbeat is answered whoever asks.
    pump.answer(client, "peer", sim.LAN_PING, b"", False)
    assert client.packets() == [(sim.LAN_PONG, b"")]


def test_both_reads_are_answered():
    device, pump, client = _logged_in("reefdoser3")
    status = device.lan_status()
    assert len(status) == 305
    pump.answer(client, "peer", sim.LAN_STATUS, b"\x02", True)
    assert client.packets() == [(0x0091, b"\x03" + status)]
    pump.answer(client, "peer", sim.LAN_STATUS_SN, b"\x00\x00\x00\x2a\x02", True)
    assert client.packets() == [(0x0094, b"\x00\x00\x00\x2a\x03" + status)]
    # The integration finds the status in both.
    for cmd, payload in (
        (0x0091, b"\x03" + status),
        (0x0094, bytes(4) + b"\x03" + status),
    ):
        assert local.status_from_packet(cmd, payload, 305) == status


def test_the_module_information_ends_with_the_product_key():
    device, pump, client = _logged_in("dc_runner_return")
    pump.answer(client, "peer", sim.LAN_MODULE_INFO, b"", True)
    ((cmd, payload),) = client.packets()
    assert cmd == sim.LAN_MODULE_INFO_REPLY
    assert payload.startswith(b"0ESP32C304D30Q33")
    assert payload.rstrip(b"\x00 ").split(b" ")[-1] == device.product_key.encode()


def test_a_numbered_write_is_acknowledged_then_reported_to_everyone():
    device, pump, client = _logged_in("dc_skimmer")
    other = FakeClient()
    login = struct.pack(">H", 10) + device.lan_passcode
    pump.answer(other, "other", sim.LAN_LOGIN, login, False)
    other.packets()
    assert device.attrs["SwitchON"] == 1
    # Speed 40 %, as sent to the real pump: the rest of the data is zeroed.
    body = b"\x01" + bytes(7) + b"\x20" + bytes([0, 40]) + bytes(299)
    pump.answer(client, "peer", sim.LAN_STATUS_SN, b"\x00\x00\x00\x01" + body, True)
    assert device.attrs["Motor_Speed"] == 40
    # The power bit, zero in the data but not flagged, is left alone.
    assert device.attrs["SwitchON"] == 1
    report = (0x0091, b"\x04" + device.lan_status())
    raw = client.received
    assert client.packets() == [(0x0094, b"\x00\x00\x00\x01"), report]
    # The acknowledgement carries the flag byte of the real module.
    assert raw[:6].hex(" ") == "00 00 00 03 07 01"
    assert other.packets() == [report]


def test_a_write_without_a_number_is_only_reported():
    device, pump, client = _logged_in("smartdrift")
    schema = _schema(device)
    flags, data = schema.encode_write(device.lan_status(), {"Flow": 33})
    pump.answer(client, "peer", sim.LAN_STATUS, b"\x01" + flags + data, True)
    assert device.attrs["Flow"] == 33
    assert client.packets() == [(0x0091, b"\x04" + device.lan_status())]


def test_a_change_made_through_the_cloud_is_reported():
    device, _pump, client = _logged_in("reefdoser3")
    device.update_attrs({"Timer2ON": 1})
    ((cmd, payload),) = client.packets()
    assert (cmd, payload[0]) == (0x0091, sim.LAN_ACTION_REPORT)
    assert _schema(device).decode(payload[1:])["Timer2ON"] is True


def test_a_client_that_left_gets_no_report():
    device, pump, client = _logged_in("smartdrift")
    pump.forget(client)
    device.update_attrs({"Flow": 20})
    assert client.received == b""

    class Gone:
        def sendall(self, _data: bytes) -> None:
            raise BrokenPipeError

    gone = Gone()
    login = struct.pack(">H", 10) + device.lan_passcode
    pump.answer(gone, "gone", sim.LAN_LOGIN, login, False)
    assert gone not in pump._clients


@pytest.mark.parametrize(
    "payload",
    [
        b"",  # no action
        b"\x07",  # unknown action
        b"\x01\x00\x00\x00",  # a write far too short
    ],
)
def test_a_malformed_exchange_changes_nothing(payload):
    device, pump, client = _logged_in("reefdoser3")
    before = dict(device.attrs)
    pump.answer(client, "peer", sim.LAN_STATUS, payload, True)
    pump.answer(client, "peer", sim.LAN_STATUS_SN, b"\x00\x00\x00\x05" + payload, True)
    pump.answer(client, "peer", sim.LAN_STATUS_SN, b"\x00", True)  # no number
    pump.answer(client, "peer", 0x7777, b"", True)
    assert device.attrs == before
    assert client.packets() == []


def test_a_pump_that_was_never_started_stops_quietly():
    sim.LanPump(sim.VirtualDevice("smartdrift", 0), "127.0.0.1").stop()


def test_a_pump_can_ignore_the_discovery():
    """To make the integration tell what it is from its module information."""
    state = sim.SimulatorState(
        {
            "username": "u",
            "password": "p",
            "devices": [
                {"type": "dc_skimmer", "lan_ips": ["127.0.0.9"], "lan_udp": False},
                {"type": "reefdoser3", "lan_ips": ["127.0.0.10"]},
            ],
        }
    )
    silent, answering = state.devices.values()
    assert (silent.lan_udp, answering.lan_udp) == (False, True)
    assert sim.LanPump(silent, "127.0.0.9").udp_port is None
    assert sim.LanPump(answering, "127.0.0.10").udp_port == sim.LAN_UDP_PORT


@pytest.mark.parametrize("device_type", LAN_TYPES)
def test_the_integration_finds_the_product_in_the_module_information(device_type):
    device = sim.VirtualDevice(device_type, 0)
    found = local._PRODUCT_KEY.search(device.lan_module_info())
    assert found is not None
    assert found.group(1).decode() == device.product_key
