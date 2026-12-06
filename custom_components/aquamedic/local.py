"""Local (LAN) access to Gizwits pumps, without going through the cloud.

The pump answers on the local network with the same datapoints the cloud
reports, under the same names. This module holds the whole exchange and has no
dependency on Home Assistant, so it can be tested against a fake pump.

Protocol, as checked on a SmartDrift 11.1 (module firmware 04020B25) and, by
the Aqua-Medic-Local project, on a DC Runner 2.3 and a Reefdoser EVO 3:

* UDP 12414: ``0x0003`` asks, ``0x0004`` answers with length-prefixed fields
  (did, mac, firmware, product key).
* TCP 12416: ``0x0006`` asks for a passcode, ``0x0008`` logs in with it, then
  ``0x0093`` carries the status exchanges, each with a sequence number. A read
  is action ``0x02`` and is answered by ``0x0094`` (action ``0x03``). A write
  is action ``0x01`` followed by one flag bit per datapoint id and the data
  block: the last status, with the changed datapoints replaced. The pump
  acknowledges it (``0x0094``) and reports the new status (action ``0x04``).
* ``0x0090`` is the same request without a sequence number, answered by
  ``0x0091``. It is the only read checked on the DC Runner and the Reefdoser,
  so it is sent as well when the numbered read gets no answer, and first from
  then on to a pump that answered it.
* ``0x0013`` asks for the module information, answered by ``0x0014``:
  versions, then the product key. It tells what a pump is when the discovery
  is not answered.
* A packet is ``00 00 00 03``, a varint length, a flag byte (``00``, sometimes
  ``01`` in an acknowledgement), the command and the payload.

Every call opens its own connection and closes it: the pump only accepts a
few clients, and the Reefdoser is known to stop answering on a connection
that is kept open.
"""

from __future__ import annotations

import asyncio
import contextlib
import logging
import re
import struct
from typing import Any

from .const import (
    DC_RUNNER_SERIES_PRODUCT_KEY,
    REEFDOSER_EVO3_PRODUCT_KEY,
    REEFDOSER_EVO5_PRODUCT_KEY,
    SMARTDRIFT_PRODUCT_KEY,
)

_LOGGER = logging.getLogger(__name__)

UDP_PORT = 12414
TCP_PORT = 12416

HEADER = b"\x00\x00\x00\x03"
CMD_DISCOVER = 0x0003
CMD_DISCOVER_REPLY = 0x0004
CMD_PASSCODE_REQ = 0x0006
CMD_PASSCODE_RESP = 0x0007
CMD_LOGIN_REQ = 0x0008
CMD_LOGIN_RESP = 0x0009
CMD_MODULE_INFO = 0x0013
CMD_MODULE_INFO_REPLY = 0x0014
CMD_P0 = 0x0093
# The same exchange without a sequence number, and its answer.
CMD_P0_PLAIN = 0x0090
CMD_P0_PLAIN_REPLY = 0x0091
# Status packets: 0x0091 / 0x0093 (pushed by the pump) and 0x0094 (read reply).
P0_COMMANDS = (0x0091, 0x0093, 0x0094)
ACTION_WRITE = 0x01
ACTION_READ = 0x02
ACTION_READ_REPLY = 0x03
ACTION_REPORT = 0x04

# Written together with the key, at its current value: the EcoDrift / SmartDrift
# firmware ignores a write that changes the flow alone.
COMPANIONS = {"Flow": "Frequency"}


def _doser_controls(channels: int) -> frozenset[str]:
    """Power, then the manual run, the interval and the dose table of each channel."""
    numbers = range(1, channels + 1)
    return frozenset(
        {"switch"}
        | {f"channe{n}" for n in numbers}
        | {f"IntervalT{n}" for n in numbers}
        | {f"CH{n}SWTime" for n in numbers}
    )


# Controls sent locally when the pump also has the cloud to fall back on, per
# product: the ones confirmed on a real pump. Anything else is sent through
# the cloud. (A pump set up without an account has no such choice: every
# datapoint it declares writable is sent locally, see LocalSchema.writable.)
LOCAL_WRITABLE: dict[str, frozenset[str]] = {
    # EcoDrift 8.3 (aquamedic-local project) and SmartDrift 11.1 (here).
    SMARTDRIFT_PRODUCT_KEY: frozenset(
        {
            "SwitchON",
            "PulseTide",
            "FeedSwitch",
            "TimerON",
            "Mode",
            "Linkage",
            "Flow",
            "Frequency",
            "FeedTime",
        }
    ),
    # DC Runner 2.3 (Aqua-Medic-Local project): power and speed.
    DC_RUNNER_SERIES_PRODUCT_KEY: frozenset({"SwitchON", "Motor_Speed"}),
    # Reefdoser EVO 3 (Aqua-Medic-Local project). Calibration was only tried
    # against a simulator there, so it stays on the cloud.
    REEFDOSER_EVO3_PRODUCT_KEY: _doser_controls(3),
    # Reefdoser EVO 5: the same controls on its five channels. Same family and
    # same datapoints as the EVO 3, but not checked on a real EVO 5: a write
    # the pump does not confirm is sent again through the cloud.
    REEFDOSER_EVO5_PRODUCT_KEY: _doser_controls(5),
}

DEFAULT_TIMEOUT = 5.0
# How long a pump may stay silent before its status is asked (again).
STATUS_ASK_DELAY = 1.0
# Pause before a read that stalled is tried again on a new connection.
RETRY_PAUSE = 0.5


def writable_for(product_key: str | None) -> frozenset[str]:
    """Datapoints of a product that may be written on the local network."""
    return LOCAL_WRITABLE.get(product_key or "", frozenset())


class LocalError(Exception):
    """The pump could not be reached, or did not do what was asked."""


class LocalStall(LocalError):
    """The pump was reached, then stopped answering: worth one more try."""


# ── Framing ───────────────────────────────────────────────────────────────────


def _varint(number: int) -> bytes:
    out = bytearray()
    while True:
        byte = number & 0x7F
        number >>= 7
        out.append(byte | 0x80 if number else byte)
        if not number:
            return bytes(out)


def build_packet(cmd: int, payload: bytes = b"") -> bytes:
    """Packet: header | varint length | flag 00 | command | payload."""
    body = b"\x00" + struct.pack(">H", cmd) + payload
    return HEADER + _varint(len(body)) + body


def split_packet(data: bytes) -> tuple[int, bytes, int] | None:
    """First complete packet of *data* as (command, payload, bytes used)."""
    if len(data) < 5 or data[:4] != HEADER:
        return None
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
        if shift > 28:
            raise LocalError("bad packet length")
    if length < 3 or len(data) < i + length:
        return None
    body = data[i : i + length]
    return struct.unpack(">H", body[1:3])[0], body[3:], i + length


def _lv_fields(payload: bytes) -> list[bytes]:
    out, i = [], 0
    while i + 2 <= len(payload):
        size = struct.unpack(">H", payload[i : i + 2])[0]
        i += 2
        out.append(payload[i : i + size])
        i += size
    return out


def status_from_packet(cmd: int, payload: bytes, length: int) -> bytes | None:
    """Status block carried by a P0 packet, whatever the exact header shape.

    The status is the last *length* bytes, preceded by the action byte
    (0x03 read reply, 0x04 report).
    """
    if cmd not in P0_COMMANDS or len(payload) < length + 1:
        return None
    if payload[-length - 1] in (ACTION_READ_REPLY, ACTION_REPORT):
        return payload[-length:]
    return None


# ── Datapoint schema ──────────────────────────────────────────────────────────


class LocalSchema:
    """Layout of the status block, from a Gizwits datapoint document."""

    def __init__(self, document: dict[str, Any]) -> None:
        datapoints = document.get("datapoints", document)
        if isinstance(datapoints.get("data"), dict):
            datapoints = datapoints["data"]
        try:
            self.attrs: list[dict[str, Any]] = datapoints["entities"][0]["attrs"]
            self.length = max(self._end(a) for a in self.attrs)
            self.by_name = {a["name"]: a for a in self.attrs}
            writable = [a for a in self.attrs if a.get("type") == "status_writable"]
            # Every datapoint the pump accepts a write for.
            self.writable = frozenset(a["name"] for a in writable)
            self.write_length = max(self._end(a) for a in writable)
            # One flag bit per datapoint id, big-endian, in the smallest whole
            # number of bytes.
            self.flag_bytes = (max(a["id"] for a in writable) + 8) // 8
        except (KeyError, IndexError, TypeError, ValueError) as exc:
            raise LocalError("unusable datapoint document") from exc
        # Bit fields sharing a byte offset form one big-endian word whose
        # bit 0 is the least significant bit (same convention as the app).
        self._words: dict[int, int] = {}
        for attr in self.attrs:
            pos = attr["position"]
            if pos["unit"] == "bit":
                size = (pos["bit_offset"] + pos["len"] + 7) // 8
                self._words[pos["byte_offset"]] = max(
                    self._words.get(pos["byte_offset"], 0), size
                )

    @staticmethod
    def _end(attr: dict[str, Any]) -> int:
        pos = attr["position"]
        if pos["unit"] == "bit":
            return pos["byte_offset"] + (pos["bit_offset"] + pos["len"] + 7) // 8
        return pos["byte_offset"] + pos["len"]

    def decode(self, status: bytes) -> dict[str, Any]:
        """Every datapoint as the cloud reports it.

        Booleans stay booleans, numbers and enum indexes are integers and
        binary datapoints are hex strings.
        """
        if len(status) < self.length:
            raise LocalError(f"status too short: {len(status)} < {self.length}")
        out: dict[str, Any] = {}
        for attr in self.attrs:
            pos = attr["position"]
            offset = pos["byte_offset"]
            kind = attr["data_type"]
            if pos["unit"] == "bit":
                word = int.from_bytes(
                    status[offset : offset + self._words[offset]], "big"
                )
                value = (word >> pos["bit_offset"]) & ((1 << pos["len"]) - 1)
                out[attr["name"]] = bool(value) if kind == "bool" else value
            elif kind == "binary":
                out[attr["name"]] = status[offset : offset + pos["len"]].hex()
            else:
                out[attr["name"]] = int.from_bytes(
                    status[offset : offset + pos["len"]], "big"
                )
        return out

    def wire_value(self, name: str, value: Any) -> int | str:
        """*value* as decode() reports the datapoint *name*, ready to be written.

        A number for a boolean, an enum index or an integer, and the lower-case
        hex string of the whole field for a binary datapoint (a shorter value
        is padded with zeros, like the cloud does).
        """
        attr = self.by_name.get(name)
        if attr is None or attr.get("type") != "status_writable":
            raise LocalError(f"{name} cannot be written on this pump")
        pos = attr["position"]
        try:
            if attr["data_type"] == "binary":
                raw = bytes.fromhex(value)
                if len(raw) > pos["len"]:
                    raise ValueError("too long")
                return raw.ljust(pos["len"], b"\x00").hex()
            number = int(value)
            bits = pos["len"] if pos["unit"] == "bit" else 8 * pos["len"]
            if not 0 <= number < 1 << bits:
                raise ValueError("out of range")
        except (TypeError, ValueError) as exc:
            raise LocalError(f"{name}: unusable value {value!r} ({exc})") from exc
        return number

    def matches(self, status: bytes, expected: dict[str, int | str]) -> bool:
        """True when *status* holds every value of *expected* (wire values)."""
        reported = self.decode(status)
        return all(
            reported[name] == value
            if isinstance(value, str)
            else int(reported[name]) == value
            for name, value in expected.items()
        )

    def encode_write(self, base: bytes, changes: dict[str, Any]) -> tuple[bytes, bytes]:
        """Flags and data of a write that changes only *changes*.

        The data block starts from the last status, so everything else keeps
        its current value.
        """
        data = bytearray(base[: self.write_length])
        flags = 0
        for name, raw in changes.items():
            value = self.wire_value(name, raw)
            attr = self.by_name[name]
            pos = attr["position"]
            offset = pos["byte_offset"]
            flags |= 1 << attr["id"]
            if isinstance(value, str):
                data[offset : offset + pos["len"]] = bytes.fromhex(value)
            elif pos["unit"] == "bit":
                size = self._words[offset]
                word = int.from_bytes(data[offset : offset + size], "big")
                mask = ((1 << pos["len"]) - 1) << pos["bit_offset"]
                word = (word & ~mask) | (value << pos["bit_offset"])
                data[offset : offset + size] = word.to_bytes(size, "big")
            else:
                data[offset : offset + pos["len"]] = value.to_bytes(pos["len"], "big")
        return flags.to_bytes(self.flag_bytes, "big"), bytes(data)


# ── Discovery ─────────────────────────────────────────────────────────────────


class _DiscoveryProtocol(asyncio.DatagramProtocol):
    def __init__(self, replies: asyncio.Queue[tuple[bytes, str]]) -> None:
        self._replies = replies

    def datagram_received(self, data: bytes, addr: Any) -> None:
        self._replies.put_nowait((data, addr[0]))


async def async_discover(
    host: str, *, timeout: float = 3.0, udp_port: int = UDP_PORT
) -> dict[str, str] | None:
    """Ask the pump at *host* who it is: did, mac, firmware, product key."""
    loop = asyncio.get_running_loop()
    replies: asyncio.Queue[tuple[bytes, str]] = asyncio.Queue()
    try:
        transport, _ = await loop.create_datagram_endpoint(
            lambda: _DiscoveryProtocol(replies), remote_addr=(host, udp_port)
        )
    except OSError as exc:
        _LOGGER.debug("Local discovery of %s failed: %s", host, exc)
        return None
    try:
        deadline = loop.time() + timeout
        next_send = 0.0
        while (remaining := deadline - loop.time()) > 0:
            if loop.time() >= next_send:
                transport.sendto(build_packet(CMD_DISCOVER))
                next_send = loop.time() + 1.0
            try:
                data, _ip = await asyncio.wait_for(replies.get(), min(remaining, 1.0))
            except TimeoutError:
                continue
            parsed = split_packet(data)
            if parsed is None or parsed[0] != CMD_DISCOVER_REPLY:
                continue
            fields = _lv_fields(parsed[1])
            if len(fields) < 4 or len(fields[3]) != 32:
                continue
            return {
                "ip": host,
                "did": fields[0].decode("ascii", "replace"),
                "mac": fields[1].hex(":"),
                "firmware": fields[2].decode("ascii", "replace"),
                "product_key": fields[3].decode("ascii", "replace"),
            }
    finally:
        transport.close()
    return None


# The module information ends with the product key (32 hex digits).
_PRODUCT_KEY = re.compile(rb"([0-9a-fA-F]{32})[\x00 ]*$")


async def async_identify(
    host: str,
    *,
    timeout: float = 3.0,
    udp_port: int = UDP_PORT,
    tcp_port: int = TCP_PORT,
) -> dict[str, str] | None:
    """Tell what the pump at *host* is, for a pump set up by its address alone.

    The discovery is asked first: it gives the did the cloud knows the pump
    by. A pump that does not answer it is asked for its module information
    over TCP, which only tells the product: ``did``, ``mac`` and ``firmware``
    are then empty.
    """
    info = await async_discover(host, timeout=timeout, udp_port=udp_port)
    if info is not None:
        return info
    try:
        session = await _Session.open(host, tcp_port, timeout)
        try:
            payload = await session.module_info()
        finally:
            await session.close()
    except LocalError as exc:
        _LOGGER.debug("No pump identified at %s: %s", host, exc)
        return None
    found = _PRODUCT_KEY.search(payload)
    if found is None:
        _LOGGER.debug("No product key in the module information of %s", host)
        return None
    return {
        "ip": host,
        "did": "",
        "mac": "",
        "firmware": "",
        "product_key": found.group(1).decode("ascii").lower(),
    }


# ── Session ───────────────────────────────────────────────────────────────────


class _Session:
    """One logged-in TCP session with a pump."""

    def __init__(
        self,
        reader: asyncio.StreamReader,
        writer: asyncio.StreamWriter,
        timeout: float,
        plain_first: bool = False,
    ) -> None:
        self._reader = reader
        self._writer = writer
        self._timeout = timeout
        self._buf = b""
        self._sn = 0
        # Which read request goes first: the one the pump last answered.
        self.plain_first = plain_first

    @classmethod
    async def open(
        cls, host: str, port: int, timeout: float, plain_first: bool = False
    ) -> _Session:
        try:
            reader, writer = await asyncio.wait_for(
                asyncio.open_connection(host, port), timeout
            )
        except (OSError, TimeoutError) as exc:
            raise LocalError(f"cannot connect to {host}: {exc}") from exc
        session = cls(reader, writer, timeout, plain_first)
        try:
            await session._login()
        except BaseException:
            await session.close()
            raise
        return session

    async def close(self) -> None:
        self._writer.close()
        with contextlib.suppress(OSError, TimeoutError):
            await asyncio.wait_for(self._writer.wait_closed(), 1.0)

    async def _packets(self, timeout: float) -> list[tuple[int, bytes]]:
        """Wait up to *timeout* s for data and return the packets complete so far."""
        try:
            chunk = await asyncio.wait_for(self._reader.read(4096), timeout)
        except TimeoutError:
            return []
        except OSError as exc:
            raise LocalStall(f"connection lost: {exc}") from exc
        if not chunk:
            raise LocalStall("the pump closed the connection")
        self._buf += chunk
        out: list[tuple[int, bytes]] = []
        while True:
            if self._buf[:4] != HEADER[: min(4, len(self._buf))]:
                idx = self._buf.find(HEADER, 1)
                self._buf = self._buf[idx:] if idx > 0 else b""
                if not self._buf:
                    break
            found = split_packet(self._buf)
            if found is None:
                break
            cmd, payload, used = found
            self._buf = self._buf[used:]
            out.append((cmd, payload))
        return out

    async def _wait_for(self, cmd: int) -> bytes:
        loop = asyncio.get_running_loop()
        deadline = loop.time() + self._timeout
        while (remaining := deadline - loop.time()) > 0:
            for got, payload in await self._packets(min(remaining, 0.5)):
                if got == cmd:
                    return payload
        raise LocalStall(f"no answer (command 0x{cmd:04x}) from the pump")

    async def _send(self, packet: bytes) -> None:
        try:
            self._writer.write(packet)
            await asyncio.wait_for(self._writer.drain(), self._timeout)
        except (OSError, TimeoutError) as exc:
            raise LocalError(f"cannot send to the pump: {exc}") from exc

    async def _login(self) -> None:
        await self._send(build_packet(CMD_PASSCODE_REQ))
        payload = await self._wait_for(CMD_PASSCODE_RESP)
        size = struct.unpack(">H", payload[:2])[0] if len(payload) >= 2 else 0
        passcode = payload[2 : 2 + size]
        if not passcode:
            raise LocalError("the pump gave no passcode (not in binding mode)")
        await self._send(
            build_packet(CMD_LOGIN_REQ, struct.pack(">H", len(passcode)) + passcode)
        )
        if (await self._wait_for(CMD_LOGIN_RESP))[:1] != b"\x00":
            raise LocalError("login refused by the pump")

    async def module_info(self) -> bytes:
        """Module information: versions, then the product key."""
        await self._send(build_packet(CMD_MODULE_INFO))
        return await self._wait_for(CMD_MODULE_INFO_REPLY)

    async def _ask_status(self, *, plain: bool) -> None:
        """Ask for the status: numbered request, or the one without a number."""
        if plain:
            await self._send(build_packet(CMD_P0_PLAIN, bytes([ACTION_READ])))
            return
        self._sn += 1
        await self._send(
            build_packet(CMD_P0, struct.pack(">I", self._sn) + bytes([ACTION_READ]))
        )

    async def read_status(self, length: int) -> bytes:
        """Ask for the status block and wait for it.

        One request goes first (the numbered one, unless the pump is known to
        answer the plain one). A pump that stays silent is then asked with the
        other: the plain read is the only one checked on some models.
        """
        await self._ask_status(plain=self.plain_first)
        loop = asyncio.get_running_loop()
        deadline = loop.time() + self._timeout
        other_at: float | None = loop.time() + STATUS_ASK_DELAY
        while (remaining := deadline - loop.time()) > 0:
            for cmd, payload in await self._packets(min(remaining, 0.5)):
                status = status_from_packet(cmd, payload, length)
                if status is not None:
                    if payload[-length - 1] == ACTION_READ_REPLY:
                        # 0x0091 answers the plain request, 0x0094 the
                        # numbered one.
                        self.plain_first = cmd == CMD_P0_PLAIN_REPLY
                    return status
            if other_at is not None and loop.time() >= other_at:
                other_at = None
                await self._ask_status(plain=not self.plain_first)
        raise LocalStall(f"no status of {length} bytes received")

    async def write(self, flags: bytes, data: bytes) -> None:
        self._sn += 1
        payload = struct.pack(">I", self._sn) + bytes([ACTION_WRITE]) + flags + data
        await self._send(build_packet(CMD_P0, payload))

    async def wait_for_values(
        self, schema: LocalSchema, expected: dict[str, int | str]
    ) -> bytes:
        """Wait until the pump reports *expected*, and return that status.

        The pump normally reports its new status by itself. One that only
        acknowledges the write is asked for its status, every second, with
        both requests.
        """
        loop = asyncio.get_running_loop()
        deadline = loop.time() + self._timeout
        ask_at = loop.time() + STATUS_ASK_DELAY
        while (remaining := deadline - loop.time()) > 0:
            for cmd, payload in await self._packets(min(remaining, 0.5)):
                block = status_from_packet(cmd, payload, schema.length)
                if block is not None and schema.matches(block, expected):
                    return block
            if loop.time() >= ask_at:
                ask_at = loop.time() + STATUS_ASK_DELAY
                await self._ask_status(plain=False)
                await self._ask_status(plain=True)
        shown = ", ".join(f"{n}={v}" for n, v in expected.items())
        raise LocalError(f"the pump did not report {shown} (write not applied?)")


# ── Pump ──────────────────────────────────────────────────────────────────────


class LocalPump:
    """Reads and writes one pump on the local network."""

    def __init__(
        self,
        host: str,
        schema: LocalSchema,
        *,
        writable: frozenset[str] = frozenset(),
        timeout: float = DEFAULT_TIMEOUT,
        tcp_port: int = TCP_PORT,
    ) -> None:
        self.host = host
        self.schema = schema
        # Datapoints sent locally (see LOCAL_WRITABLE); none: a read-only pump.
        self.writable = writable
        self._timeout = timeout
        self._port = tcp_port
        # One exchange at a time: the pump only accepts a few clients.
        self._lock = asyncio.Lock()
        # Read request this pump answered last (see _Session.read_status).
        self._plain_first = False

    async def _open(self) -> _Session:
        return await _Session.open(
            self.host, self._port, self._timeout, self._plain_first
        )

    def can_write(self, attrs: dict[str, Any]) -> bool:
        """True when every datapoint of *attrs* may be written locally."""
        return bool(attrs) and set(attrs) <= self.writable

    async def _read_once(self) -> bytes:
        session = await self._open()
        try:
            return await session.read_status(self.schema.length)
        finally:
            self._plain_first = session.plain_first
            await session.close()

    async def async_read(self) -> dict[str, Any]:
        """The current value of every datapoint.

        A pump that was reached and then stayed silent is asked once more on
        a new connection.
        """
        async with self._lock:
            try:
                status = await self._read_once()
            except LocalStall as exc:
                _LOGGER.debug("Local read of %s stalled (%s), retrying", self.host, exc)
                await asyncio.sleep(RETRY_PAUSE)
                status = await self._read_once()
        return self.schema.decode(status)

    async def async_write(self, attrs: dict[str, Any]) -> dict[str, Any]:
        """Write *attrs* and return the datapoints the pump reports afterwards."""
        if not self.can_write(attrs):
            raise LocalError(f"not writable locally: {', '.join(sorted(attrs))}")
        changes = {
            name: self.schema.wire_value(name, value) for name, value in attrs.items()
        }
        async with self._lock:
            session = await self._open()
            try:
                status = await session.read_status(self.schema.length)
                current = self.schema.decode(status)
                for name, companion in COMPANIONS.items():
                    if name in changes and companion not in changes:
                        changes[companion] = int(current[companion])
                flags, data = self.schema.encode_write(status, changes)
                await session.write(flags, data)
                status = await session.wait_for_values(self.schema, changes)
            finally:
                self._plain_first = session.plain_first
                await session.close()
        return self.schema.decode(status)
