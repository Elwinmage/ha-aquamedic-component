#!/usr/bin/env python3
"""Gizwits simulator for Aqua Medic devices: cloud API and local network.

Simulates the Gizwits REST API endpoints used by the ha-aquamedic-component
integration, allowing integration testing without real hardware or cloud access.

Endpoints simulated:
    POST /app/provision          → always succeeds
    POST /app/login              → validates username/password from config
    GET  /app/bindings           → returns configured virtual devices
    GET  /app/devdata/<did>/latest → returns live device attributes
    POST /app/control/<did>      → updates device attributes
    GET  /app/datapoint          → returns datapoint schema for a product_key

A virtual device given an address of its own ("lan_ips") also answers on the
local network like a real pump (Gizwits LAN protocol: discovery on UDP 12414,
status reads and writes on TCP 12416), on the very same state as the cloud
side. This is what the "Pump addresses on the local network" option of the
integration talks to.

Usage:
    sudo python3 gizwits_simulator.py [-c config.json]

    sudo is required to bind a virtual IP on eth0. A config on loopback
    addresses only runs without it, like gizwits_sim_config_evo.json (one
    Reefdoser EVO 5, EVO 3 and EVO 1, the EVO 3 also on the local network):

        python3 gizwits_simulator.py -c gizwits_sim_config_evo.json

    Default config file: gizwits_sim_config.json (same directory as script).

Config format (gizwits_sim_config.json):
    {
        "username": "test@example.com",
        "password": "secret",
        "virtual_ip": "192.168.100.10",
        "interface": "eth0",
        "port": 8080,
        "devices": [
            {"type": "smartdrift", "count": 2,
             "lan_ips": ["192.168.100.11", "192.168.100.12"]},
            {"type": "dc_runner",  "count": 1},
            {"type": "dc_skimmer", "count": 1},
            {"type": "reefdoser",  "count": 1},
            {"type": "reefdoser3", "count": 1, "lan_ips": ["192.168.100.13"]},
            {"type": "reefdoser1", "count": 1}
        ]
    }

    "interface" is optional: if omitted, the default-route interface is
    auto-detected (falling back to eth0). It can also be overridden on the
    command line with -i/--interface.

    "lan_ips" is optional: one address per device of the entry, in order (a
    device without an address has no local side). Each address is added to the
    interface like "virtual_ip" and removed on exit, so pick addresses that are
    free on your network. Addresses in 127.0.0.0/8 need no setup.

    "lan_udp": false, next to "lan_ips", makes the devices of the entry ignore
    the discovery (UDP 12414): the integration then has to tell what they are
    from their module information (TCP 12416), as it does for a pump that
    does not answer the discovery.

The local side works on its own: to try the integration without an account,
choose "Local network only" when adding it and give the "lan_ips" addresses.
"""

from __future__ import annotations

import functools
import glob
import json
import logging
import os
import re
import socket
import socketserver
import struct
import subprocess
import sys
import threading
import time
import uuid
from collections.abc import Callable
from http.server import BaseHTTPRequestHandler, HTTPServer
from optparse import OptionParser
from typing import Any

# ── Logging ───────────────────────────────────────────────────────────────────

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-7s  %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger("gizwits-sim")

# ── Known product keys (must match const.py) ──────────────────────────────────

SMARTDRIFT_PRODUCT_KEY = "63632f4902094055ab3fd994c0d612fa"
# DC Runner series firmware — used by both return-pump and skimmer variants.
DC_RUNNER_SERIES_PRODUCT_KEY = "00276aa006684c05805c297f60058c3d"
# Speculative simpler variant (kept for backward-compat, never captured live).
DC_RUNNER_LEGACY_PRODUCT_KEY = "8879684725d14066922374e50889f893"

# Legacy names kept as aliases so old sim configs still work verbatim.
DC_RUNNER_PRODUCT_KEY = DC_RUNNER_LEGACY_PRODUCT_KEY
DC_SKIMMER_PRODUCT_KEY = DC_RUNNER_SERIES_PRODUCT_KEY

# Reefdoser EVO 5 dosing pump (captured from a real account).
REEFDOSER_EVO5_PRODUCT_KEY = "0c50e51476964bc18bf8efd9a7b5fc87"
# Reefdoser EVO 3 dosing pump (product key reported by a user of a real unit,
# issue #68; datapoints from the public Gizwits document of that key).
REEFDOSER_EVO3_PRODUCT_KEY = "87c15434fa4b4f18a83e79e8890f2843"
# Reefdoser EVO 1: ASSUMED. Its real product key is not known, so this is a
# made-up key. The integration must recognise the pump from its CH<n>SWTime
# table alone, which is exactly what this simulated model checks.
REEFDOSER_EVO1_SIM_PRODUCT_KEY = "ee01ee01ee01ee01ee01ee01ee01ee01"

PRODUCT_KEYS: dict[str, str] = {
    "smartdrift": SMARTDRIFT_PRODUCT_KEY,
    # dc_runner keeps its speculative legacy key so old configs behave as before.
    "dc_runner": DC_RUNNER_LEGACY_PRODUCT_KEY,
    # dc_runner_return is the modern return-pump variant that shares the DC Runner
    # series firmware with the skimmer — same product_key, same datapoint schema.
    "dc_runner_return": DC_RUNNER_SERIES_PRODUCT_KEY,
    "dc_skimmer": DC_RUNNER_SERIES_PRODUCT_KEY,
    "reefdoser": REEFDOSER_EVO5_PRODUCT_KEY,
    "reefdoser3": REEFDOSER_EVO3_PRODUCT_KEY,
    "reefdoser1": REEFDOSER_EVO1_SIM_PRODUCT_KEY,
}

# Name of the devices in the bindings ("Aqua Medic <label> #<n>"), when the
# type name alone does not tell the model
DEVICE_LABELS: dict[str, str] = {
    "reefdoser": "Reefdoser EVO 5",
    "reefdoser3": "Reefdoser EVO 3",
    "reefdoser1": "Reefdoser EVO 1",
}

PRODUCT_NAMES: dict[str, str] = {
    "smartdrift": "Current_Pump",
    "dc_runner": "DC_Runner",
    "dc_runner_return": "DC_Runner",
    "dc_skimmer": "DC_Runner",
    "reefdoser": "Reef_Doser5",
    "reefdoser3": "Reef_Doser3",
    "reefdoser1": "Reef_Doser1",
}

# ── Time-slot scheduler ───────────────────────────────────────────────────────
# 48 binary datapoints AutoTime00..AutoTime47, carried as hex strings by the
# Open API. Slot length is 8 bytes on a SmartDrift and 6 on the DC Runner
# series (see custom_components/aquamedic/schedule.py for the layout).
SCHEDULE_SLOTS = 48


def _blank_schedule(slot_len: int) -> dict[str, str]:
    """Return an empty program: every slot zeroed."""
    return {f"AutoTime{i:02d}": "00" * slot_len for i in range(SCHEDULE_SLOTS)}


# ── Default attribute state per device type ───────────────────────────────────


def _default_attrs_smartdrift() -> dict[str, Any]:
    """Initial attribute state for a SmartDrift / EcoDrift pump."""
    return {
        "SwitchON": 1,
        "PulseTide": 0,
        "FeedSwitch": 0,
        "TimerON": 0,
        "Mode": 1,
        "Linkage": 0,
        "Flow": 75,
        "Frequency": 50,
        "FeedTime": 10,
        "AutoMode": 0,
        "AutoFlow": 50,
        "AutoFreq": 50,
        **_blank_schedule(8),
        "Fault_Overcurrent": 0,
        "Fault_Overvoltage": 0,
        "Fault_OverTemp": 0,
        "Fault_Undervoltage": 0,
        "Fault_Lockedrotor": 0,
        "Fault_no_liveload": 0,
        "Fault_UART": 0,
    }


def _default_attrs_dc_runner() -> dict[str, Any]:
    """Initial attribute state for a DC Runner return pump."""
    return {
        "SwitchON": 1,
        "FeedSwitch": 0,
        "Flow": 60,
        "Fault_Dry": 0,
        "Fault_Locked": 0,
        "Fault_Voltage": 0,
    }


def _default_attrs_dc_skimmer() -> dict[str, Any]:
    """Initial attribute state for the DC Runner series firmware.

    Applies to both the DC Skimmer and the DC Runner return pump — they share
    the same product_key and datapoint schema (verified against two independent
    real captures: dev_alias "Abschäumer" and "AQD_032A44"). The 48 schedule
    slots (AutoTimeNN) start blank; the datapoints not listed here (the clock
    blobs YMDData and HMSData) are added zeroed from the schema.
    """
    return {
        "SwitchON": 1,
        "Mode": 1,  # 0: AP control, 1: Wireless control
        "FeedSwitch": 0,
        "TimerON": 0,
        "AutoMode": 1,  # 0: stop, 1: auto, 2: feeding
        "Motor_Speed": 60,
        "FeedTime": 10,
        "AutoGears": 50,
        "AutoFeedTime": 10,
        **_blank_schedule(6),
        "Fault_Overcurrent": 0,
        "Fault_Overvoltage": 0,
        "Fault_OverTemp": 0,
        "Fault_Undervoltage": 0,
        "Fault_Lockedrotor": 0,
        "Fault_no_liveload": 0,
        "Fault_UART": 0,
    }


# ── Datapoint documents ───────────────────────────────────────────────────────
# The documents served by /app/datapoint are the ones kept in
# devices_datapoints/: captures of real accounts, so the byte layout the local
# network side needs (ids, offsets) is the one of the real pumps.
CAPTURE_DIR = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "devices_datapoints"
)


@functools.cache
def _capture(product_key: str) -> dict:
    """Datapoint document of a product (treat it as read-only)."""
    paths = sorted(glob.glob(os.path.join(CAPTURE_DIR, f"*_{product_key}.json")))
    if not paths:
        raise FileNotFoundError(f"no datapoint file for product {product_key}")
    with open(paths[0], encoding="utf-8") as handle:
        return json.load(handle)["datapoints"]


# ── Reefdoser dosing pump ─────────────────────────────────────────────────────
# The EVO 5 and the EVO 3 have their own datapoint document. The EVO 1 is the
# same family with a single channel: its document is derived from the EVO 5 one
# by dropping channels 2 to 5 (assumed layout, not verified on hardware; the
# same derivation with 3 channels gives the real EVO 3 document).
REEFDOSER_SLOT_COUNT = 24
REEFDOSER_SLOT_LEN = 4
REEFDOSER_TABLE_LEN = REEFDOSER_SLOT_COUNT * REEFDOSER_SLOT_LEN


def _dose_table(doses: list[tuple[int, int, int]]) -> str:
    """Return a CH<n>SWTime hex value: 24 slots of hour, minute, uint16 ml."""
    raw = bytearray(REEFDOSER_TABLE_LEN)
    for slot, (hour, minute, amount_ml) in enumerate(doses[:REEFDOSER_SLOT_COUNT]):
        raw[slot * 4 : slot * 4 + 4] = bytes(
            [hour, minute, amount_ml >> 8, amount_ml & 0xFF]
        )
    return raw.hex()


# Demo program of each channel: (doses, schedule on, interval). Every channel
# shows something different on the card: several doses a day, a channel
# whose schedule is off, a channel dosing every other day.
REEFDOSER_DEMO_CHANNELS: list[tuple[list[tuple[int, int, int]], bool, int]] = [
    ([(8, 0, 5), (20, 0, 5)], True, 0),
    ([(hour, 30, 2) for hour in range(0, 24, 3)], True, 0),
    ([(10, 0, 12)], True, 0),
    ([(12, 0, 3), (18, 0, 3)], False, 0),
    ([(9, 0, 1), (21, 0, 1)], True, 1),
]


def _default_attrs_reefdoser(channels: int = 5) -> dict[str, Any]:
    """Initial attribute state for a Reefdoser (EVO 5 by default)."""
    demo = REEFDOSER_DEMO_CHANNELS[:channels]
    attrs: dict[str, Any] = {"switch": 1}
    for ch in range(1, channels + 1):
        attrs[f"channe{ch}"] = 0
    for ch, (_doses, timer_on, _interval) in enumerate(demo, start=1):
        attrs[f"Timer{ch}ON"] = 1 if timer_on else 0
    attrs.update({"CALSW": 0, "CALSet": 0})
    for ch, (_doses, _timer_on, interval) in enumerate(demo, start=1):
        attrs[f"IntervalT{ch}"] = interval
    attrs["Calib1"] = 50
    for ch, (doses, _timer_on, _interval) in enumerate(demo, start=1):
        attrs[f"CH{ch}SWTime"] = _dose_table(doses)
    attrs.update(
        {
            "YMDData": "00000000",
            "HMSData": "00000000",
            "time1": 60,
            "OpenCircuit": 0,
            "Fault_UART": 0,
        }
    )
    return attrs


def reefdoser_clock(now: time.struct_time) -> dict[str, str]:
    """YMDData / HMSData of a pump whose clock reads `now`.

    YMDData: century, year in the century, month, day; HMSData: an empty
    byte, then hour, minute, second (one byte each, hex encoded).
    """
    year = now.tm_year
    return {
        "YMDData": bytes([year // 100, year % 100, now.tm_mon, now.tm_mday]).hex(),
        "HMSData": bytes([0, now.tm_hour, now.tm_min, now.tm_sec]).hex(),
    }


# time1: seconds the pump took to dose the calibration amount (10 to 250)
REEFDOSER_CALIBRATION_MIN_S = 10
REEFDOSER_CALIBRATION_MAX_S = 250


def _default_attrs_reefdoser3() -> dict[str, Any]:
    """Initial attribute state for the 3-channel Reefdoser EVO 3."""
    return _default_attrs_reefdoser(3)


def _default_attrs_reefdoser1() -> dict[str, Any]:
    """Initial attribute state for the (assumed) 1-channel Reefdoser EVO 1."""
    return _default_attrs_reefdoser(1)


_REEFDOSER_WORD_BITS = frozenset(
    ["switch", "CALSW", "CALSet"]
    + [f"channe{n}" for n in range(1, 6)]
    + [f"Timer{n}ON" for n in range(1, 6)]
)


def _reduce_reefdoser_schema(
    schema: dict, channels: int, product_key: str, name: str
) -> dict:
    """Derive a smaller model's schema by dropping the extra channels.

    The remaining datapoints are re-numbered and moved so the status payload
    stays contiguous, as it is on the real EVO 3.
    """
    suffix = re.compile(r"^(?:channe|Timer|IntervalT|CH)(\d)(?:ON|SWTime)?$")
    # The calibration channel is an enum on just enough bits for the channels,
    # with a label for every value of those bits (2 bits and 4 labels on the
    # EVO 3, 3 bits and 5 labels on the EVO 5).
    calset_bits = max(1, (channels - 1).bit_length())
    entities = []
    for entity in schema["entities"]:
        kept = []
        for attr in entity["attrs"]:
            match = suffix.match(attr["name"])
            if match and int(match.group(1)) > channels:
                continue
            item = dict(attr)
            item["position"] = dict(attr["position"])
            if item["name"] == "CALSet":
                item["enum"] = list(item["enum"])[: 1 << calset_bits]
                item["position"]["len"] = calset_bits
            kept.append(item)
        # Re-assign ids and byte offsets in order (bit fields share a word).
        offset = 0
        bit = 0
        for new_id, attr in enumerate(kept):
            attr["id"] = new_id
            pos = attr["position"]
            if pos["unit"] == "bit" and attr["name"] in _REEFDOSER_WORD_BITS:
                pos["byte_offset"] = 0
                pos["bit_offset"] = bit
                bit += pos["len"]
                offset = 2
            else:
                pos["byte_offset"] = offset
                offset += pos["len"] if pos["unit"] == "byte" else 1
        entities.append({**entity, "attrs": kept})
    return {
        "name": name,
        "packetVersion": schema["packetVersion"],
        "protocolType": schema["protocolType"],
        "product_key": product_key,
        "entities": entities,
    }


@functools.cache
def _datapoints_reefdoser1() -> dict:
    return _reduce_reefdoser_schema(
        _capture(REEFDOSER_EVO5_PRODUCT_KEY),
        1,
        REEFDOSER_EVO1_SIM_PRODUCT_KEY,
        "Reef_Doser1",
    )


DEFAULT_ATTRS: dict[str, Any] = {
    "smartdrift": _default_attrs_smartdrift,
    "dc_runner": _default_attrs_dc_runner,
    # DC Runner return pump: same firmware as the skimmer, so reuse the rich
    # attribute defaults. Value differences (e.g. lower default motor speed
    # for a return pump) are cosmetic and can be overridden per instance.
    "dc_runner_return": _default_attrs_dc_skimmer,
    "dc_skimmer": _default_attrs_dc_skimmer,
    "reefdoser": _default_attrs_reefdoser,
    "reefdoser3": _default_attrs_reefdoser3,
    "reefdoser1": _default_attrs_reefdoser1,
}

# ── Datapoint schemas ─────────────────────────────────────────────────────────


def _datapoints_dc_runner() -> dict:
    """Datapoint schema of the speculative legacy DC Runner.

    Hand-written, since no real pump ever showed this product: it has no byte
    layout, so this model has no local network side.
    """
    return {
        "entities": [
            {
                "display_name": "Main Control",
                "attrs": [
                    {
                        "name": "SwitchON",
                        "display_name": "Power Switch",
                        "type": "bool",
                        "rw": "rw",
                    },
                    {
                        "name": "FeedSwitch",
                        "display_name": "Feeding Mode",
                        "type": "bool",
                        "rw": "rw",
                    },
                    {
                        "name": "Flow",
                        "display_name": "Flow Speed",
                        "type": "uint8",
                        "rw": "rw",
                        "min": 30,
                        "max": 100,
                        "unit": "%",
                    },
                ],
            },
            {
                "display_name": "Faults",
                "attrs": [
                    {
                        "name": "Fault_Dry",
                        "display_name": "Dry Run Fault",
                        "type": "bool",
                        "rw": "ro",
                    },
                    {
                        "name": "Fault_Locked",
                        "display_name": "Rotor Blocked",
                        "type": "bool",
                        "rw": "ro",
                    },
                    {
                        "name": "Fault_Voltage",
                        "display_name": "Voltage Error",
                        "type": "bool",
                        "rw": "ro",
                    },
                ],
            },
        ]
    }


DATAPOINTS: dict[str, Callable[[], dict]] = {
    SMARTDRIFT_PRODUCT_KEY: functools.partial(_capture, SMARTDRIFT_PRODUCT_KEY),
    DC_RUNNER_PRODUCT_KEY: _datapoints_dc_runner,
    DC_SKIMMER_PRODUCT_KEY: functools.partial(_capture, DC_RUNNER_SERIES_PRODUCT_KEY),
    REEFDOSER_EVO5_PRODUCT_KEY: functools.partial(_capture, REEFDOSER_EVO5_PRODUCT_KEY),
    REEFDOSER_EVO3_PRODUCT_KEY: functools.partial(_capture, REEFDOSER_EVO3_PRODUCT_KEY),
    REEFDOSER_EVO1_SIM_PRODUCT_KEY: _datapoints_reefdoser1,
}

# ── Local network (Gizwits LAN protocol) ──────────────────────────────────────
# What a pump answers on the local network, as checked on a SmartDrift 11.1
# and, by the Aqua-Medic-Local project, on a DC Runner 2.3 and a Reefdoser
# EVO 3. A packet is 00 00 00 03, a varint length, a flag byte, the command
# and the payload.
#
#   UDP 12414  0x0003 → 0x0004   who are you: did, mac, firmware, product key
#   TCP 12416  0x0006 → 0x0007   passcode
#              0x0008 → 0x0009   login with the passcode (00: accepted)
#              0x0015 → 0x0016   heartbeat
#              0x0013 → 0x0014   module information, ending with the product key
#              0x0090 → 0x0091   status exchange without a sequence number
#              0x0093 → 0x0094   status exchange with a sequence number
#
# A status exchange starts with an action: 0x01 write (flags, then data),
# 0x02 read, 0x03 read reply, 0x04 report (sent to every client when the
# status changes).
LAN_UDP_PORT = 12414
LAN_TCP_PORT = 12416
LAN_HEADER = b"\x00\x00\x00\x03"
LAN_DISCOVER = 0x0003
LAN_DISCOVER_REPLY = 0x0004
LAN_PASSCODE = 0x0006
LAN_PASSCODE_REPLY = 0x0007
LAN_LOGIN = 0x0008
LAN_LOGIN_REPLY = 0x0009
LAN_MODULE_INFO = 0x0013
LAN_MODULE_INFO_REPLY = 0x0014
LAN_PING = 0x0015
LAN_PONG = 0x0016
LAN_NOTICE = 0x0062
LAN_STATUS = 0x0090
LAN_STATUS_REPLY = 0x0091
LAN_STATUS_SN = 0x0093
LAN_STATUS_SN_REPLY = 0x0094
LAN_ACTION_WRITE = 0x01
LAN_ACTION_READ = 0x02
LAN_ACTION_READ_REPLY = 0x03
LAN_ACTION_REPORT = 0x04

# Wi-Fi module of each model: hardware and firmware versions. The SmartDrift
# firmware and the DC Runner pair were read on real pumps. The SmartDrift
# hardware version is assumed, and so is the module of the dosing pumps (the
# one of the DC Runner).
LAN_MODULES: dict[str, tuple[str, str]] = {
    "smartdrift": ("00ESP826", "04020B25"),
}
LAN_DEFAULT_MODULE = ("0ESP32C3", "04D30Q33")
# Models whose module, as seen on the real pumps, repeats the login reply,
# follows it with a notice and sets the flag byte of a write acknowledgement.
LAN_CHATTY_TYPES = frozenset(
    {"dc_runner_return", "dc_skimmer", "reefdoser", "reefdoser3", "reefdoser1"}
)


def lan_packet(cmd: int, payload: bytes = b"", flag: int = 0) -> bytes:
    """Packet: header | varint length | flag | command | payload."""
    body = bytes([flag]) + struct.pack(">H", cmd) + payload
    length = len(body)
    size = bytearray()
    while True:
        byte = length & 0x7F
        length >>= 7
        size.append(byte | 0x80 if length else byte)
        if not length:
            return LAN_HEADER + bytes(size) + body


def lan_split(data: bytes) -> tuple[int, bytes, int] | None:
    """First complete packet of *data* as (command, payload, bytes used).

    None while the packet is incomplete; ValueError when *data* cannot be the
    start of a packet.
    """
    if data[:4] != LAN_HEADER[: len(data)]:
        raise ValueError("not a Gizwits packet")
    length, shift, i = 0, 0, 4
    while True:
        if i >= len(data):
            return None
        byte = data[i]
        i += 1
        length |= (byte & 0x7F) << shift
        shift += 7
        if not byte & 0x80:
            break
        if shift > 21:
            raise ValueError("bad packet length")
    if length < 3:
        raise ValueError("packet too short to hold a command")
    if len(data) < i + length:
        return None
    body = data[i : i + length]
    return struct.unpack(">H", body[1:3])[0], body[3:], i + length


def _lan_lv(data: bytes) -> bytes:
    return struct.pack(">H", len(data)) + data


class LanLayout:
    """Byte layout of the status block of a product, from its datapoint document.

    Bit fields sharing a byte offset form one big-endian word whose bit 0 is
    the least significant bit. A write carries one flag bit per datapoint id,
    then the writable part of the status block.
    """

    def __init__(self, document: dict) -> None:
        self.attrs: list[dict] = document["entities"][0]["attrs"]
        writable = [a for a in self.attrs if a["type"] == "status_writable"]
        self.length = max(self._end(a) for a in self.attrs)
        self.write_length = max(self._end(a) for a in writable)
        self.flag_bytes = max(a["id"] for a in writable) // 8 + 1
        self._writable = writable
        self._words: dict[int, int] = {}
        for attr in self.attrs:
            pos = attr["position"]
            if pos["unit"] == "bit":
                self._words[pos["byte_offset"]] = max(
                    self._words.get(pos["byte_offset"], 0), self._end(attr)
                )

    @staticmethod
    def _end(attr: dict) -> int:
        pos = attr["position"]
        if pos["unit"] == "bit":
            return pos["byte_offset"] + (pos["bit_offset"] + pos["len"] + 7) // 8
        return pos["byte_offset"] + pos["len"]

    @staticmethod
    def zero(attr: dict) -> Any:
        """Value of a datapoint nobody has set yet."""
        if attr["data_type"] == "binary":
            return "00" * attr["position"]["len"]
        return 0

    def encode(self, values: dict[str, Any]) -> bytes:
        """Status block holding *values* (what is missing or unreadable is 0)."""
        block = bytearray(self.length)
        for attr in self.attrs:
            pos = attr["position"]
            offset = pos["byte_offset"]
            value = values.get(attr["name"], 0)
            if attr["data_type"] == "binary":
                try:
                    raw = bytes.fromhex(value)[: pos["len"]]
                except (TypeError, ValueError):
                    raw = b""
                block[offset : offset + pos["len"]] = raw.ljust(pos["len"], b"\x00")
                continue
            try:
                number = int(value)
            except (TypeError, ValueError):
                number = 0
            if pos["unit"] == "bit":
                end = self._words[offset]
                word = int.from_bytes(block[offset:end], "big")
                word |= (number & ((1 << pos["len"]) - 1)) << pos["bit_offset"]
                block[offset:end] = word.to_bytes(end - offset, "big")
            else:
                block[offset : offset + pos["len"]] = (
                    number & ((1 << (8 * pos["len"])) - 1)
                ).to_bytes(pos["len"], "big")
        return bytes(block)

    def decode_write(self, flags: bytes, data: bytes) -> dict[str, Any]:
        """Datapoints a write changes, as the cloud API carries them.

        Only the datapoints whose flag is set are read from *data*: numbers
        for booleans, enum indexes and integers, hex strings for binary ones.
        """
        if len(flags) != self.flag_bytes or len(data) < self.write_length:
            raise ValueError(
                f"write of {len(flags)} flag byte(s) and {len(data)} data byte(s), "
                f"expected {self.flag_bytes} and {self.write_length}"
            )
        mask = int.from_bytes(flags, "big")
        changes: dict[str, Any] = {}
        for attr in self._writable:
            if not mask & (1 << attr["id"]):
                continue
            pos = attr["position"]
            offset = pos["byte_offset"]
            if attr["data_type"] == "binary":
                changes[attr["name"]] = data[offset : offset + pos["len"]].hex()
            elif pos["unit"] == "bit":
                word = int.from_bytes(data[offset : self._words[offset]], "big")
                changes[attr["name"]] = (word >> pos["bit_offset"]) & (
                    (1 << pos["len"]) - 1
                )
            else:
                changes[attr["name"]] = int.from_bytes(
                    data[offset : offset + pos["len"]], "big"
                )
        return changes


def lan_layout_for(product_key: str) -> LanLayout | None:
    """Status layout of a product, None when its document has no byte layout."""
    factory = DATAPOINTS.get(product_key)
    if factory is None:
        return None
    try:
        return LanLayout(factory())
    except (KeyError, IndexError, TypeError, ValueError):
        return None


# ── Virtual device registry ───────────────────────────────────────────────────


class VirtualDevice:
    """Represents a single simulated Gizwits device."""

    def __init__(self, device_type: str, index: int) -> None:
        self.device_type = device_type
        # Stable across restarts: Home Assistant keys a device on its did, so
        # a random one registered a brand new set of devices (and entities
        # suffixed _2, _3...) every time the simulator was restarted.
        stable = uuid.uuid5(uuid.NAMESPACE_DNS, f"aquamedic-sim.{device_type}.{index}")
        self.did = f"{device_type[:4].upper()}-{str(stable)[:8].upper()}"
        self.product_key = PRODUCT_KEYS[device_type]
        self.product_name = PRODUCT_NAMES[device_type]
        label = DEVICE_LABELS.get(device_type, device_type.replace("_", " ").title())
        self.alias = f"Aqua Medic {label} #{index + 1}"
        # Dosing pump: its clock follows the time, its calibration is timed
        self.is_doser = device_type.startswith("reefdoser")
        self._calibration_started: float | None = None
        self.is_online = True
        self.attrs: dict[str, Any] = DEFAULT_ATTRS[device_type]()
        self.updated_at = int(time.time())
        # The cloud side and the local network side run in different threads.
        self.lock = threading.Lock()
        # Called after every change of the attributes (local network reports).
        self.listeners: list[Callable[[], None]] = []
        # Local network identity, as stable as the did.
        self.layout = lan_layout_for(self.product_key)
        self.lan_ip: str | None = None
        self.lan_udp = True
        self.lan_mac = bytes([0x02]) + stable.bytes[:5]
        self.lan_passcode = stable.hex[:10].upper().encode("ascii")
        self.lan_hardware, self.lan_firmware = LAN_MODULES.get(
            device_type, LAN_DEFAULT_MODULE
        )
        if self.layout is not None:
            # A real pump reports every datapoint of its document.
            for attr in self.layout.attrs:
                self.attrs.setdefault(attr["name"], LanLayout.zero(attr))

    def to_binding(self) -> dict:
        """Return the device representation for /app/bindings."""
        return {
            "did": self.did,
            "product_key": self.product_key,
            "product_name": self.product_name,
            "dev_alias": self.alias,
            "is_online": self.is_online,
            "mac": f"AA:BB:CC:{self.did[:2]}:{self.did[2:4]}:{self.did[4:6]}",
        }

    def _tick(self) -> None:
        """Bring the clock of a dosing pump to the current time (lock held)."""
        if self.is_doser:
            self.attrs.update(reefdoser_clock(time.localtime()))

    def _calibration(self, value: Any) -> None:
        """Time a calibration of a dosing pump (lock held).

        Switching CALSW on starts the pump on the calibration channel;
        switching it off once the amount is in the cylinder stops it, and
        time1 then reports how long it ran, as the pump does.
        """
        running = bool(int(value))
        if running and self._calibration_started is None:
            self._calibration_started = time.monotonic()
            log.info("  [%s] calibration started", self.alias)
        elif not running and self._calibration_started is not None:
            elapsed = round(time.monotonic() - self._calibration_started)
            self._calibration_started = None
            self.attrs["time1"] = min(
                max(elapsed, REEFDOSER_CALIBRATION_MIN_S), REEFDOSER_CALIBRATION_MAX_S
            )
            log.info(
                "  [%s] calibration stopped: time1 → %s s",
                self.alias,
                self.attrs["time1"],
            )

    def to_latest(self) -> dict:
        """Return the device data representation for /app/devdata/<did>/latest."""
        with self.lock:
            self._tick()
            return {
                "did": self.did,
                "attr": dict(self.attrs),
                "updated_at": self.updated_at,
            }

    def update_attrs(self, attrs: dict[str, Any]) -> None:
        """Apply a control payload to the device state."""
        with self.lock:
            for key, value in attrs.items():
                if key in self.attrs:
                    if self.is_doser and key == "CALSW":
                        self._calibration(value)
                    self.attrs[key] = value
                    log.info("  [%s] %s → %s", self.alias, key, value)
                else:
                    log.warning("  [%s] unknown attr '%s' — ignored", self.alias, key)
            self.updated_at = int(time.time())
        for notify in list(self.listeners):
            notify()

    def lan_status(self) -> bytes:
        """Status block the pump reports on the local network."""
        assert self.layout is not None
        with self.lock:
            self._tick()
            return self.layout.encode(self.attrs)

    def lan_module_info(self) -> bytes:
        """Module information: versions, padding, then the product key.

        Layout of the answer of a real DC Runner 2.3: five 8-character
        versions (module hardware and firmware, pump hardware and firmware,
        protocol), 11 zero bytes, a space and the product key.
        """
        versions = self.lan_hardware + self.lan_firmware + "030000010303000000000002"
        return versions.encode("ascii") + bytes(11) + b" " + self.product_key.encode()

    def toggle_online(self) -> None:
        self.is_online = not self.is_online
        log.info("[%s] is_online → %s", self.alias, self.is_online)


# ── Simulator state ───────────────────────────────────────────────────────────


class SimulatorState:
    """Global state shared by all request handlers."""

    def __init__(self, config: dict) -> None:
        self.username: str = config["username"]
        self.password: str = config["password"]

        # Build virtual device list
        self.devices: dict[str, VirtualDevice] = {}
        counts: dict[str, int] = {}
        for entry in config.get("devices", []):
            dtype = entry["type"].lower()
            if dtype not in PRODUCT_KEYS:
                log.warning("Unknown device type '%s' — skipped", dtype)
                continue
            lan_ips = list(entry.get("lan_ips", []))
            for i in range(entry.get("count", 1)):
                idx = counts.get(dtype, 0)
                dev = VirtualDevice(dtype, idx)
                self.devices[dev.did] = dev
                counts[dtype] = idx + 1
                log.info("  Registered: %s  (did=%s)", dev.alias, dev.did)
                if i >= len(lan_ips):
                    continue
                if dev.layout is None:
                    log.warning(
                        "  [%s] no byte layout for this model — no local side at %s",
                        dev.alias,
                        lan_ips[i],
                    )
                    continue
                dev.lan_ip = lan_ips[i]
                dev.lan_udp = bool(entry.get("lan_udp", True))

        # Active tokens: token → username
        self._tokens: dict[str, str] = {}

    # ── Auth helpers ──────────────────────────────────────────────────────────

    def login(self, username: str, password: str) -> dict | None:
        """Validate credentials; return token payload or None."""
        if username == self.username and password == self.password:
            token = str(uuid.uuid4()).replace("-", "")
            uid = str(uuid.uuid4()).replace("-", "")
            self._tokens[token] = username
            log.info("LOGIN  %s  →  token %s…", username, token[:8])
            return {"token": token, "uid": uid, "expire_at": int(time.time()) + 86400}
        log.warning("LOGIN FAILED  user=%s", username)
        return None

    def is_authenticated(self, token: str | None) -> bool:
        return token is not None and token in self._tokens

    def get_device(self, did: str) -> VirtualDevice | None:
        return self.devices.get(did)

    def all_bindings(self) -> list[dict]:
        return [d.to_binding() for d in self.devices.values()]

    def datapoints_for(self, product_key: str) -> dict | None:
        factory = DATAPOINTS.get(product_key)
        return factory() if factory else None


# ── HTTP request handler ──────────────────────────────────────────────────────


class GizwitsHandler(BaseHTTPRequestHandler):
    """Handles all Gizwits API requests."""

    # Injected by GizwitsServer
    state: SimulatorState

    # ── Logging ───────────────────────────────────────────────────────────────

    def log_message(self, format: str, *args: Any) -> None:
        """Suppress default BaseHTTPRequestHandler output."""

    def _log(self, method: str, status: int, extra: str = "") -> None:
        msg = f"{method:6}  {self.path}  →  {status}"
        if extra:
            msg += f"  ({extra})"
        log.info(msg)

    # ── Response helpers ──────────────────────────────────────────────────────

    def _send_json(self, data: Any, status: int = 200) -> None:
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_error(self, status: int, message: str) -> None:
        self._send_json({"error_code": status, "msg": message}, status)

    def _read_json(self) -> dict | None:
        length = self.headers.get("Content-Length")
        if not length:
            return {}
        try:
            return json.loads(self.rfile.read(int(length)))
        except (json.JSONDecodeError, ValueError):
            return None

    def _token(self) -> str | None:
        return self.headers.get("X-Gizwits-User-token")

    # ── Path parsing ──────────────────────────────────────────────────────────

    def _path_no_query(self) -> str:
        return self.path.split("?")[0].rstrip("/") or "/"

    # ── Route dispatcher ──────────────────────────────────────────────────────

    def do_GET(self) -> None:
        path = self._path_no_query()

        # GET /app/bindings
        if path == "/app/bindings":
            if not self.state.is_authenticated(self._token()):
                self._log("GET", 401)
                self._send_error(401, "Unauthorized")
                return
            devices = self.state.all_bindings()
            self._send_json({"devices": devices, "total": len(devices)})
            self._log("GET", 200, f"{len(devices)} device(s)")
            return

        # GET /app/devdata/<did>/latest
        if path.startswith("/app/devdata/") and path.endswith("/latest"):
            if not self.state.is_authenticated(self._token()):
                self._send_error(401, "Unauthorized")
                return
            did = path.split("/")[3]
            dev = self.state.get_device(did)
            if dev is None:
                self._log("GET", 404, f"did={did}")
                self._send_error(404, "Device not found")
                return
            self._send_json(dev.to_latest())
            self._log("GET", 200, f"did={did}  attrs={list(dev.attrs.keys())[:4]}…")
            return

        # GET /app/datapoint?product_key=<pk>
        if path == "/app/datapoint":
            if not self.state.is_authenticated(self._token()):
                self._send_error(401, "Unauthorized")
                return
            pk = (
                self.path.split("product_key=")[-1].split("&")[0]
                if "product_key=" in self.path
                else ""
            )
            schema = self.state.datapoints_for(pk)
            if schema is None:
                self._send_error(404, f"No datapoints for product_key={pk}")
                self._log("GET", 404, f"product_key={pk}")
                return
            self._send_json(schema)
            self._log("GET", 200, f"product_key={pk[:8]}…")
            return

        self._send_error(404, "Not found")
        self._log("GET", 404)

    def do_POST(self) -> None:
        path = self._path_no_query()

        # POST /app/provision  → always OK, no state needed
        if path == "/app/provision":
            self._send_json({"is_new": False})
            self._log("POST", 200, "provision ok")
            return

        # POST /app/login
        if path == "/app/login":
            body = self._read_json()
            if body is None:
                self._send_error(400, "Invalid JSON")
                return
            result = self.state.login(
                body.get("username", ""), body.get("password", "")
            )
            if result:
                self._send_json(result)
                self._log("POST", 200, "login ok")
            else:
                self._send_error(400, "username or password error")
                self._log("POST", 400, "bad credentials")
            return

        # POST /app/control/<did>
        if path.startswith("/app/control/"):
            if not self.state.is_authenticated(self._token()):
                self._send_error(401, "Unauthorized")
                return
            did = path.split("/")[3]
            dev = self.state.get_device(did)
            if dev is None:
                self._send_error(404, "Device not found")
                self._log("POST", 404, f"did={did}")
                return
            body = self._read_json()
            if body is None:
                self._send_error(400, "Invalid JSON")
                return
            attrs = body.get("attrs", {})
            if attrs:
                dev.update_attrs(attrs)
            self._send_json({"success": True})
            self._log("POST", 200, f"control did={did}")
            return

        self._send_error(404, "Not found")
        self._log("POST", 404)


# ── Server wiring ─────────────────────────────────────────────────────────────


class GizwitsServer(HTTPServer):
    """HTTP server with injected simulator state."""

    def __init__(
        self,
        server_address: tuple[str, int],
        state: SimulatorState,
    ) -> None:
        self.state = state
        # Inject state into the handler class via a closure
        handler = self._make_handler(state)
        super().__init__(server_address, handler)

    @staticmethod
    def _make_handler(state: SimulatorState) -> type[GizwitsHandler]:
        """Return a GizwitsHandler subclass with `state` bound."""

        class BoundHandler(GizwitsHandler):
            pass

        BoundHandler.state = state
        return BoundHandler


# ── Local network side of a device ────────────────────────────────────────────


class _LanTCPServer(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True

    def __init__(self, address: tuple[str, int], pump: LanPump) -> None:
        self.pump = pump
        super().__init__(address, _LanTCPHandler)


class _LanTCPHandler(socketserver.BaseRequestHandler):
    """One client of a pump: passcode, login, then status exchanges."""

    def handle(self) -> None:
        pump: LanPump = self.server.pump  # type: ignore[attr-defined]
        peer = self.client_address[0]
        logged_in = False
        buf = b""
        try:
            while chunk := self.request.recv(4096):
                buf += chunk
                while (found := lan_split(buf)) is not None:
                    cmd, payload, used = found
                    buf = buf[used:]
                    logged_in = pump.answer(self.request, peer, cmd, payload, logged_in)
        except ValueError as exc:
            log.warning(
                "LAN    [%s] %s from %s — closing", pump.device.alias, exc, peer
            )
        except OSError:
            pass
        finally:
            pump.forget(self.request)


class LanPump:
    """A virtual device on the local network: UDP discovery and TCP sessions."""

    def __init__(
        self,
        device: VirtualDevice,
        ip: str,
        *,
        udp_port: int = LAN_UDP_PORT,
        tcp_port: int = LAN_TCP_PORT,
    ) -> None:
        self.device = device
        self.ip = ip
        # None: a pump that does not answer the discovery.
        self.udp_port = udp_port if device.lan_udp else None
        self.tcp_port = tcp_port
        self.chatty = device.device_type in LAN_CHATTY_TYPES
        # Logged-in clients: they all get the status reports.
        self._clients: set[socket.socket] = set()
        self._send_lock = threading.Lock()
        self._udp: socket.socket | None = None
        self._tcp: _LanTCPServer | None = None
        # Every change of the device, whoever makes it, is reported.
        device.listeners.append(self.report)

    def start(self) -> None:
        """Open the ports of the pump and serve them in the background."""
        udp = None
        try:
            if self.udp_port is not None:
                udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
                udp.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
                udp.bind((self.ip, self.udp_port))
            tcp = _LanTCPServer((self.ip, self.tcp_port), self)
        except OSError:
            if udp is not None:
                udp.close()
            raise
        self._udp, self._tcp = udp, tcp
        if udp is not None:
            threading.Thread(target=self._serve_udp, args=(udp,), daemon=True).start()
        threading.Thread(target=tcp.serve_forever, daemon=True).start()

    def stop(self) -> None:
        if self._tcp is None:
            return
        self._tcp.shutdown()
        self._tcp.server_close()
        if self._udp is not None:
            self._udp.close()
        self._udp = self._tcp = None

    # ── Discovery ─────────────────────────────────────────────────────────────

    def discovery_reply(self) -> bytes:
        device = self.device
        return lan_packet(
            LAN_DISCOVER_REPLY,
            _lan_lv(device.did.encode("ascii"))
            + _lan_lv(device.lan_mac)
            + _lan_lv(device.lan_firmware.encode("ascii"))
            + _lan_lv(device.product_key.encode("ascii")),
        )

    def _serve_udp(self, udp: socket.socket) -> None:
        while True:
            try:
                data, peer = udp.recvfrom(2048)
                try:
                    found = lan_split(data)
                except ValueError:
                    continue
                if found is None or found[0] != LAN_DISCOVER:
                    continue
                log.info("LAN    [%s] discovered by %s", self.device.alias, peer[0])
                udp.sendto(self.discovery_reply(), peer)
            except OSError:
                return  # closed by stop()

    # ── Sessions ──────────────────────────────────────────────────────────────

    def _send(self, client: socket.socket, packet: bytes) -> None:
        with self._send_lock:
            try:
                client.sendall(packet)
            except OSError:
                self._clients.discard(client)

    def forget(self, client: socket.socket) -> None:
        self._clients.discard(client)

    def report(self) -> None:
        """Send the current status to every logged-in client."""
        packet = lan_packet(
            LAN_STATUS_REPLY, bytes([LAN_ACTION_REPORT]) + self.device.lan_status()
        )
        for client in list(self._clients):
            self._send(client, packet)

    def answer(
        self,
        client: socket.socket,
        peer: str,
        cmd: int,
        payload: bytes,
        logged_in: bool,
    ) -> bool:
        """Reply to one packet of a client; return whether it is logged in."""
        device = self.device
        if cmd == LAN_PASSCODE:
            self._send(
                client, lan_packet(LAN_PASSCODE_REPLY, _lan_lv(device.lan_passcode))
            )
        elif cmd == LAN_LOGIN:
            logged_in = payload == _lan_lv(device.lan_passcode)
            reply = lan_packet(LAN_LOGIN_REPLY, b"\x00" if logged_in else b"\x01")
            if logged_in and self.chatty:
                reply += reply + lan_packet(LAN_NOTICE, b"\x01")
            if logged_in:
                self._clients.add(client)
            self._send(client, reply)
            log.info(
                "LAN    [%s] login from %s %s",
                device.alias,
                peer,
                "ok" if logged_in else "REFUSED (wrong passcode)",
            )
        elif cmd == LAN_PING:
            self._send(client, lan_packet(LAN_PONG))
        elif not logged_in:
            log.warning(
                "LAN    [%s] command 0x%04x from %s before login — ignored",
                device.alias,
                cmd,
                peer,
            )
        elif cmd == LAN_MODULE_INFO:
            self._send(
                client, lan_packet(LAN_MODULE_INFO_REPLY, device.lan_module_info())
            )
        elif cmd == LAN_STATUS:
            self._exchange(client, peer, LAN_STATUS_REPLY, b"", payload)
        elif cmd == LAN_STATUS_SN and len(payload) >= 4:
            self._exchange(client, peer, LAN_STATUS_SN_REPLY, payload[:4], payload[4:])
        else:
            log.warning(
                "LAN    [%s] unknown command 0x%04x from %s — ignored",
                device.alias,
                cmd,
                peer,
            )
        return logged_in

    def _exchange(
        self, client: socket.socket, peer: str, reply: int, sn: bytes, body: bytes
    ) -> None:
        """One status exchange: *sn* is empty for the unnumbered commands."""
        device = self.device
        layout = device.layout
        assert layout is not None
        action = body[:1]
        if action == bytes([LAN_ACTION_READ]):
            self._send(
                client,
                lan_packet(
                    reply, sn + bytes([LAN_ACTION_READ_REPLY]) + device.lan_status()
                ),
            )
            return
        if action != bytes([LAN_ACTION_WRITE]):
            log.warning(
                "LAN    [%s] unknown action %s from %s — ignored",
                device.alias,
                action.hex() or "(none)",
                peer,
            )
            return
        flags = body[1 : 1 + layout.flag_bytes]
        try:
            changes = layout.decode_write(flags, body[1 + layout.flag_bytes :])
        except ValueError as exc:
            log.warning("LAN    [%s] %s from %s — ignored", device.alias, exc, peer)
            return
        log.info("LAN    [%s] write from %s", device.alias, peer)
        if sn:
            # The write is acknowledged first, then the new status is reported.
            self._send(client, lan_packet(reply, sn, flag=1 if self.chatty else 0))
        device.update_attrs(changes)


# ── IP management ─────────────────────────────────────────────────────────────


def detect_default_interface() -> str:
    """Best-effort detection of the primary network interface.

    Reads the default route (``ip route show default``) and returns the device
    after ``dev``. Falls back to ``eth0`` if detection fails.
    """
    try:
        result = subprocess.run(
            ["ip", "route", "show", "default"],
            capture_output=True,
            text=True,
            check=False,
        )
        parts = result.stdout.split()
        if "dev" in parts:
            return parts[parts.index("dev") + 1]
    except (OSError, ValueError, IndexError):
        pass
    return "eth0"


def ensure_virtual_ip(ip: str, interface: str) -> bool:
    """Add a virtual IP alias on *interface* if not already present.

    Returns True when the address was added, False when it was already there.
    """
    result = subprocess.run(
        ["ip", "addr", "show", "dev", interface],
        capture_output=True,
        text=True,
        check=False,
    )
    if re.search(rf"inet {re.escape(ip)}[/ ]", result.stdout):
        log.info("Virtual IP %s already present on %s", ip, interface)
        return False
    log.info("Adding virtual IP %s/24 on %s…", ip, interface)
    subprocess.run(["ip", "addr", "add", f"{ip}/24", "dev", interface], check=True)
    time.sleep(1)
    return True


def remove_virtual_ip(ip: str, interface: str) -> None:
    """Remove the virtual IP alias from *interface*."""
    subprocess.run(
        ["ip", "addr", "del", f"{ip}/24", "dev", interface],
        capture_output=True,
        check=False,
    )
    log.info("Virtual IP %s removed from %s", ip, interface)


# ── Entrypoint ────────────────────────────────────────────────────────────────


def needs_root(config: dict) -> bool:
    """Whether the config asks for an address to add to an interface.

    127.0.0.1 for the cloud side and 127.x.y.z for the local side need no
    setup, so such a config runs as a plain user.
    """
    addresses = [config.get("virtual_ip", "127.0.0.1")]
    for entry in config.get("devices", []):
        addresses.extend(entry.get("lan_ips", []))
    return any(not address.startswith("127.") for address in addresses)


def main() -> None:
    parser = OptionParser(usage="sudo %prog [-c <config_file>]", version="1.0.0")
    parser.add_option("-c", "--config", dest="config", help="Path to JSON config file")
    parser.add_option(
        "-i",
        "--interface",
        dest="interface",
        help="Network interface for the virtual IP (overrides config; "
        "default: auto-detect, falling back to eth0)",
    )
    (options, _) = parser.parse_args()

    exec_dir = os.path.dirname(os.path.abspath(sys.argv[0]))
    conf_path = options.config or os.path.join(exec_dir, "gizwits_sim_config.json")

    log.info("Loading config from %s", conf_path)
    with open(conf_path, encoding="utf-8") as f:
        config = json.load(f)

    if needs_root(config) and os.geteuid() != 0:
        print("ERROR: Must be run as root (needed to add virtual IP)")
        parser.print_usage()
        sys.exit(1)

    virtual_ip = config.get("virtual_ip", "127.0.0.1")
    port = config.get("port", 8080)

    # Interface resolution: CLI flag > config key > auto-detected default route.
    interface = (
        options.interface or config.get("interface") or detect_default_interface()
    )

    # Register virtual IP
    if virtual_ip != "127.0.0.1":
        ensure_virtual_ip(virtual_ip, interface)

    # Build simulator state
    state = SimulatorState(config)

    lan_pumps: list[LanPump] = []
    lan_added: list[str] = []
    try:
        # Local network side: one address per device that asked for one.
        for dev in state.devices.values():
            if dev.lan_ip is None:
                continue
            if not dev.lan_ip.startswith("127.") and ensure_virtual_ip(
                dev.lan_ip, interface
            ):
                lan_added.append(dev.lan_ip)
            pump = LanPump(dev, dev.lan_ip)
            pump.start()
            lan_pumps.append(pump)

        log.info("")
        log.info("═══════════════════════════════════════════════════")
        log.info("  Gizwits Simulator")
        log.info("  Listening on  http://%s:%d", virtual_ip, port)
        if virtual_ip != "127.0.0.1":
            log.info("  Interface: %s", interface)
        log.info("  Username: %s  |  Password: %s", state.username, state.password)
        log.info("  Devices: %d registered", len(state.devices))
        for dev in state.devices.values():
            log.info(
                "    • %s  (did=%s  pk=%s…)%s",
                dev.alias,
                dev.did,
                dev.product_key[:8],
                (f"  local: {dev.lan_ip}" + ("" if dev.lan_udp else " (no discovery)"))
                if dev.lan_ip
                else "",
            )
        log.info("═══════════════════════════════════════════════════")
        log.info("")
        log.info("Tip: To point the integration at this simulator, add to")
        log.info("     your HA configuration.yaml or patch const.py URLs.")
        if lan_pumps:
            log.info("     Local side: give the addresses above in the options")
            log.info('     of the integration ("Pump addresses on the local network").')
        log.info("")

        server = GizwitsServer((virtual_ip, port), state)
        try:
            log.info("Press Ctrl-C to stop")
            server.serve_forever()
        except KeyboardInterrupt:
            log.info("Shutting down…")
            server.shutdown()
    finally:
        for pump in lan_pumps:
            pump.stop()
        for ip in lan_added:
            remove_virtual_ip(ip, interface)
        if virtual_ip != "127.0.0.1":
            remove_virtual_ip(virtual_ip, interface)
        log.info("Bye!")


if __name__ == "__main__":
    main()
