"""Tests for local.py, against a fake pump on the loopback interface."""

from __future__ import annotations

import asyncio
import json
import pathlib
import struct
from typing import Any

import pytest

from custom_components.aquamedic import local
from custom_components.aquamedic.const import (
    DC_RUNNER_SERIES_PRODUCT_KEY,
    REEFDOSER_EVO3_PRODUCT_KEY,
    REEFDOSER_EVO5_PRODUCT_KEY,
    SMARTDRIFT_PRODUCT_KEY,
)
from custom_components.aquamedic.local import (
    LocalError,
    LocalPump,
    LocalSchema,
    LocalStall,
    async_discover,
    async_identify,
    build_packet,
    split_packet,
    status_from_packet,
    writable_for,
)

CAPTURE = next(
    pathlib.Path(__file__).parent.parent.glob(
        f"scripts/devices_datapoints/*_{SMARTDRIFT_PRODUCT_KEY}.json"
    )
)
DID = "didMOCK123"
TIMEOUT = 0.6


@pytest.fixture(scope="module")
def schema() -> LocalSchema:
    return LocalSchema(json.loads(CAPTURE.read_text(encoding="utf-8")))


def _lv(data: bytes) -> bytes:
    return struct.pack(">H", len(data)) + data


# No real socket is opened (the Home Assistant test plugin forbids it): the
# pump lives in memory behind the stream objects the client talks to.


class FakeReader:
    """What the pump sends: chunks read one by one, b"" meaning the pump hung up."""

    def __init__(self) -> None:
        self._chunks: asyncio.Queue[bytes] = asyncio.Queue()

    def put(self, chunk: bytes) -> None:
        self._chunks.put_nowait(chunk)

    async def read(self, _size: int) -> bytes:
        return await self._chunks.get()


class FakeWriter:
    """What the client sends: handed straight to the fake pump."""

    def __init__(self, pump: FakePump, reader: FakeReader) -> None:
        self._pump = pump
        self._reader = reader
        self._buf = b""

    def write(self, data: bytes) -> None:
        self._buf += data
        while (found := split_packet(self._buf)) is not None:
            cmd, payload, used = found
            self._buf = self._buf[used:]
            self._pump.answer(self._reader, cmd, payload)

    async def drain(self) -> None:
        return None

    def close(self) -> None:
        return None

    async def wait_closed(self) -> None:
        return None


class FakePump:
    """A pump speaking the local protocol, with switches to make it misbehave."""

    def __init__(self, schema: LocalSchema) -> None:
        self.schema = schema
        self.status = bytes(schema.length)
        self.passcode = b"PASSCODE12"
        self.login_ok = True
        self.answer_reads = True
        self.apply_writes = True
        self.garbage_first = False
        self.chatty_reads = False
        self.chatty_writes = False
        self.hang_up_after_login = False
        self.refuse_connections = False
        # Like the DC Runner and the Reefdoser as far as they were checked:
        # only the read without a sequence number is answered...
        self.plain_reads_only = False
        # ...and a write is acknowledged without the new status.
        self.ack_only_writes = False
        self.answer_plain = True
        # Module information (None: the pump does not answer the request).
        self.module: bytes | None = None
        # Number of connections that hang up after the login, then behave.
        self.stalls = 0
        self.connections = 0
        self.plain_reads = 0
        self.numbered_reads = 0
        self.writes: list[tuple[bytes, bytes]] = []

    def set(self, **values: int) -> None:
        _flags, data = self.schema.encode_write(self.status, values)
        self.status = data + self.status[len(data) :]

    async def open_connection(
        self, _host: str, _port: int
    ) -> tuple[FakeReader, FakeWriter]:
        self.connections += 1
        if self.refuse_connections:
            raise ConnectionRefusedError("refused")
        reader = FakeReader()
        return reader, FakeWriter(self, reader)

    def answer(self, reader: FakeReader, cmd: int, payload: bytes) -> None:
        """Reply to one packet."""
        if cmd == local.CMD_PASSCODE_REQ:
            if self.garbage_first:
                reader.put(b"\xff\xff\xff")  # too short to hold a header
                reader.put(b"\x01\x02\x03\x04\x05")  # no header at all
                reader.put(b"\xff\xff" + build_packet(0x0016))  # junk, then a pong
            reader.put(
                build_packet(local.CMD_PASSCODE_RESP, _lv(self.passcode))
                if self.passcode
                else build_packet(local.CMD_PASSCODE_RESP)
            )
        elif cmd == local.CMD_LOGIN_REQ:
            reader.put(
                build_packet(
                    local.CMD_LOGIN_RESP, b"\x00" if self.login_ok else b"\x01"
                )
            )
            if self.hang_up_after_login or self.stalls > 0:
                self.stalls -= 1
                reader.put(b"")
        elif cmd == local.CMD_MODULE_INFO:
            if self.module is not None:
                reader.put(build_packet(local.CMD_MODULE_INFO_REPLY, self.module))
        elif cmd == local.CMD_P0_PLAIN:
            self.plain_reads += 1
            if (
                payload[:1] == bytes([local.ACTION_READ])
                and self.answer_reads
                and self.answer_plain
            ):
                reader.put(
                    build_packet(0x0091, bytes([local.ACTION_READ_REPLY]) + self.status)
                )
        elif cmd == local.CMD_P0:
            sn, action = payload[:4], payload[4]
            if action == local.ACTION_READ:
                self.numbered_reads += 1
                if self.chatty_reads:
                    # A pong, then a bare acknowledgement: neither is a status.
                    reader.put(build_packet(0x0016) + build_packet(0x0094, sn))
                if self.answer_reads and not self.plain_reads_only:
                    reader.put(
                        build_packet(
                            0x0094, sn + bytes([local.ACTION_READ_REPLY]) + self.status
                        )
                    )
            elif action == local.ACTION_WRITE:
                size = self.schema.flag_bytes
                flags = payload[5 : 5 + size]
                data = payload[5 + size :]
                self.writes.append((flags, data))
                if self.apply_writes:
                    self.status = data + self.status[len(data) :]
                if self.chatty_writes:
                    reader.put(build_packet(0x0016))  # a pong, not a status
                if self.ack_only_writes:
                    # A bare acknowledgement, with the flag byte a real DC
                    # Runner sets in it.
                    ack = bytearray(build_packet(0x0094, sn))
                    ack[5] = 0x01
                    reader.put(bytes(ack))
                    return
                reader.put(
                    build_packet(
                        0x0094, sn + bytes([local.ACTION_REPORT]) + self.status
                    )
                )


@pytest.fixture
def pump(schema, monkeypatch):
    fake = FakePump(schema)
    monkeypatch.setattr(asyncio, "open_connection", fake.open_connection)
    return fake


@pytest.fixture(autouse=True)
def short_waits(monkeypatch):
    """Do not wait a whole second before asking a silent pump again."""
    monkeypatch.setattr(local, "STATUS_ASK_DELAY", 0.05)
    monkeypatch.setattr(local, "RETRY_PAUSE", 0.0)


def _client(
    _fake: FakePump,
    schema: LocalSchema,
    timeout: float = TIMEOUT,
    product_key: str = SMARTDRIFT_PRODUCT_KEY,
) -> LocalPump:
    return LocalPump(
        "127.0.0.1", schema, writable=writable_for(product_key), timeout=timeout
    )


# ── Framing ───────────────────────────────────────────────────────────────────


def test_packet_round_trip_with_a_long_payload():
    payload = bytes(range(256)) * 2
    cmd, got, used = split_packet(build_packet(0x0093, payload))
    assert (cmd, got) == (0x0093, payload)
    assert used == len(build_packet(0x0093, payload))


def test_split_packet_waits_for_a_complete_packet():
    packet = build_packet(0x0093, b"abcdef")
    assert split_packet(packet[:3]) is None
    assert split_packet(packet[:-1]) is None
    # The length itself is cut short.
    assert split_packet(local.HEADER + b"\x80") is None


def test_split_packet_refuses_a_foreign_header():
    assert split_packet(b"\x01\x02\x03\x04\x05\x06") is None


def test_split_packet_refuses_a_runaway_length():
    with pytest.raises(LocalError, match="bad packet length"):
        split_packet(local.HEADER + b"\xff\xff\xff\xff\xff\x01")


def test_split_packet_ignores_a_body_too_short_to_hold_a_command():
    assert split_packet(local.HEADER + b"\x02\x00\x00") is None


def test_status_from_packet():
    status = bytes(range(10))
    assert status_from_packet(0x0094, b"\x00\x00\x00\x01\x03" + status, 10) == status
    assert status_from_packet(0x0093, b"\x00\x00\x00\x01\x04" + status, 10) == status
    # Neither a read reply nor a report: an echo of a command.
    assert status_from_packet(0x0094, b"\x00\x00\x00\x01\x01" + status, 10) is None
    # Not a status command, or too short.
    assert status_from_packet(0x0007, b"\x00\x00\x00\x01\x03" + status, 10) is None
    assert status_from_packet(0x0094, b"\x03" + status[:5], 10) is None


# ── Schema ────────────────────────────────────────────────────────────────────


def test_schema_layout(schema):
    assert schema.length == 393
    assert schema.write_length == 392
    assert schema.flag_bytes == 8


def test_schema_accepts_the_cloud_wrappers():
    document = json.loads(CAPTURE.read_text(encoding="utf-8"))["datapoints"]
    assert LocalSchema(document).length == 393
    assert LocalSchema({"data": document}).length == 393


@pytest.mark.parametrize("document", [{}, {"entities": []}, {"entities": [{}]}])
def test_schema_refuses_an_unusable_document(document):
    with pytest.raises(LocalError, match="unusable"):
        LocalSchema(document)


def test_decode_follows_the_datapoint_types(schema):
    _flags, data = schema.encode_write(
        bytes(schema.length),
        {"SwitchON": 1, "TimerON": 1, "Mode": 3, "Flow": 61, "Frequency": 100},
    )
    status = bytearray(data + bytes(schema.length - len(data)))
    offset = schema.by_name["AutoTime00"]["position"]["byte_offset"]
    status[offset] = 0xAB  # first byte of the first timer slot
    values = schema.decode(bytes(status))
    assert values["SwitchON"] is True
    assert values["PulseTide"] is False
    assert values["TimerON"] is True
    assert values["Mode"] == 3
    assert values["Flow"] == 61
    assert values["Frequency"] == 100
    assert isinstance(values["AutoTime00"], str)
    assert values["AutoTime00"].startswith("ab")


def test_decode_refuses_a_short_status(schema):
    with pytest.raises(LocalError, match="too short"):
        schema.decode(bytes(10))


def test_encode_write_changes_only_what_is_asked(schema):
    _flags, data = schema.encode_write(
        bytes(schema.length), {"SwitchON": 1, "TimerON": 1, "Frequency": 77}
    )
    base = data + bytes(schema.length - len(data))
    flags, data = schema.encode_write(base, {"Flow": 55, "Mode": 3, "SwitchON": 0})
    assert int.from_bytes(flags, "big") == (1 << 8) | (1 << 5) | (1 << 0)
    assert len(flags) == 8
    assert len(data) == 392
    values = schema.decode(data + bytes(schema.length - len(data)))
    assert values["Flow"] == 55
    assert values["Mode"] == 3
    assert values["SwitchON"] is False
    # What was not asked for keeps its value.
    assert values["TimerON"] is True
    assert values["Frequency"] == 77


# ── Discovery ─────────────────────────────────────────────────────────────────


class FakeDatagramTransport:
    """A UDP socket whose peer answers every datagram with the given replies."""

    def __init__(
        self, protocol: asyncio.DatagramProtocol, replies: list[bytes], host: str
    ) -> None:
        self._protocol = protocol
        self._replies = replies
        self._host = host
        self.closed = False

    def sendto(self, _data: bytes) -> None:
        loop = asyncio.get_running_loop()
        for reply in self._replies:
            loop.call_soon(self._protocol.datagram_received, reply, (self._host, 1))

    def close(self) -> None:
        self.closed = True


def _fake_udp(monkeypatch, replies: list[bytes]) -> list[FakeDatagramTransport]:
    made: list[FakeDatagramTransport] = []

    async def create(factory, remote_addr=None, **_kwargs):
        protocol = factory()
        transport = FakeDatagramTransport(protocol, replies, remote_addr[0])
        made.append(transport)
        return transport, protocol

    monkeypatch.setattr(asyncio.get_running_loop(), "create_datagram_endpoint", create)
    return made


def _discovery_reply(product_key: bytes = SMARTDRIFT_PRODUCT_KEY.encode()) -> bytes:
    fields = (
        _lv(DID.encode())
        + _lv(bytes.fromhex("aabbccddeeff"))
        + _lv(b"04020B25")
        + _lv(product_key)
    )
    return build_packet(local.CMD_DISCOVER_REPLY, fields)


async def test_discover_identifies_the_pump(monkeypatch):
    made = _fake_udp(
        monkeypatch,
        [
            b"garbage",  # not a packet
            build_packet(0x0007),  # not the answer to a discovery
            build_packet(local.CMD_DISCOVER_REPLY, _lv(b"too") + _lv(b"few")),
            _discovery_reply(b"short-key"),  # product key of the wrong size
            _discovery_reply(),
        ],
    )
    info = await async_discover("10.0.0.5", timeout=2.0)
    assert info == {
        "ip": "10.0.0.5",
        "did": DID,
        "mac": "aa:bb:cc:dd:ee:ff",
        "firmware": "04020B25",
        "product_key": SMARTDRIFT_PRODUCT_KEY,
    }
    assert made[0].closed


async def test_discover_gives_up_when_nobody_answers(monkeypatch):
    made = _fake_udp(monkeypatch, [])
    assert await async_discover("10.0.0.5", timeout=0.3) is None
    assert made[0].closed


async def test_discover_gives_up_on_an_unusable_address(monkeypatch):
    async def refuse(*_args, **_kwargs):
        raise OSError("name resolution failed")

    monkeypatch.setattr(asyncio.get_running_loop(), "create_datagram_endpoint", refuse)
    assert await async_discover("not a host name", timeout=0.3) is None


# ── Reads ─────────────────────────────────────────────────────────────────────


async def test_read_returns_every_datapoint(pump, schema):
    pump.set(Flow=61, Frequency=95, SwitchON=1, TimerON=1, Mode=3)
    values = await _client(pump, schema).async_read()
    assert values["Flow"] == 61
    assert values["Frequency"] == 95
    assert values["SwitchON"] is True
    assert values["Mode"] == 3


async def test_read_waits_through_packets_that_are_not_a_status(pump, schema):
    pump.chatty_reads = True
    pump.set(Flow=37)
    assert (await _client(pump, schema).async_read())["Flow"] == 37
    assert pump.connections == 1


async def test_read_survives_garbage_on_the_wire(pump, schema):
    pump.garbage_first = True
    assert (await _client(pump, schema).async_read())["Flow"] == 0


async def test_read_fails_when_the_pump_is_unreachable(pump, schema):
    pump.refuse_connections = True
    with pytest.raises(LocalError, match="cannot connect"):
        await _client(pump, schema).async_read()


async def test_read_fails_when_the_connection_times_out(schema, monkeypatch):
    async def never(*_args: Any, **_kwargs: Any):
        await asyncio.sleep(5)

    monkeypatch.setattr(asyncio, "open_connection", never)
    with pytest.raises(LocalError, match="cannot connect"):
        await LocalPump("10.0.0.1", schema, timeout=0.1).async_read()


async def test_login_needs_a_passcode(pump, schema):
    pump.passcode = b""
    with pytest.raises(LocalError, match="no passcode"):
        await _client(pump, schema).async_read()


async def test_login_can_be_refused(pump, schema):
    pump.login_ok = False
    with pytest.raises(LocalError, match="login refused"):
        await _client(pump, schema).async_read()


async def test_login_gets_no_answer(pump, schema, monkeypatch):
    monkeypatch.setattr(FakePump, "answer", lambda *_args: None)
    with pytest.raises(LocalError, match="no answer"):
        await _client(pump, schema, timeout=0.3).async_read()


async def test_read_gets_no_status(pump, schema):
    pump.answer_reads = False
    with pytest.raises(LocalError, match="no status"):
        await _client(pump, schema, timeout=0.3).async_read()
    # Both requests were tried, on the first connection and on the retry.
    assert pump.plain_reads == 2
    assert pump.connections == 2


async def test_read_fails_when_the_pump_hangs_up(pump, schema):
    pump.hang_up_after_login = True
    with pytest.raises(LocalStall, match="closed the connection"):
        await _client(pump, schema).async_read()
    assert pump.connections == 2


async def test_a_pump_answering_at_once_is_not_asked_twice(pump, schema):
    await _client(pump, schema).async_read()
    assert pump.plain_reads == 0
    assert pump.connections == 1


async def test_read_falls_back_to_the_request_without_a_number(pump, schema):
    """The read the DC Runner and the Reefdoser are known to answer."""
    pump.plain_reads_only = True
    pump.set(Flow=61)
    assert (await _client(pump, schema).async_read())["Flow"] == 61
    assert (pump.numbered_reads, pump.plain_reads) == (1, 1)


async def test_the_request_a_pump_answers_goes_first_from_then_on(pump, schema):
    """A pump is not made to wait for the fallback at every read."""
    pump.plain_reads_only = True
    client = _client(pump, schema)
    await client.async_read()
    await client.async_read()
    await client.async_write({"FeedTime": 9})
    # Only the very first read tried the numbered request.
    assert pump.numbered_reads == 1
    assert pump.plain_reads == 3
    # A pump that answers the numbered request again is followed too.
    pump.plain_reads_only = False
    pump.answer_plain = False
    await client.async_read()
    assert pump.numbered_reads == 2
    await client.async_read()
    assert (pump.numbered_reads, pump.plain_reads) == (3, 4)


async def test_a_report_does_not_tell_which_request_the_pump_answers(pump, schema):
    session = local._Session(FakeReader(), None, 0.3)  # type: ignore[arg-type]
    report = bytes([local.ACTION_REPORT]) + bytes(schema.length)

    async def ignore(_packet: bytes) -> None:
        return None

    session._send = ignore  # type: ignore[method-assign]
    session._reader.put(build_packet(0x0091, report))
    assert await session.read_status(schema.length) == bytes(schema.length)
    assert session.plain_first is False


async def test_a_stalled_read_is_tried_again_on_a_new_connection(pump, schema):
    pump.stalls = 1
    pump.set(Flow=42)
    assert (await _client(pump, schema).async_read())["Flow"] == 42
    assert pump.connections == 2


async def test_an_unreachable_pump_is_not_tried_twice(pump, schema):
    pump.refuse_connections = True
    with pytest.raises(LocalError, match="cannot connect") as caught:
        await _client(pump, schema).async_read()
    assert not isinstance(caught.value, LocalStall)
    assert pump.connections == 1


async def test_a_dropped_connection_while_sending_is_reported(schema):
    class BrokenWriter:
        def write(self, _data: bytes) -> None:
            raise ConnectionResetError("reset")

    session = local._Session(None, BrokenWriter(), 0.2)  # type: ignore[arg-type]
    with pytest.raises(LocalError, match="cannot send"):
        await session._send(b"x")


async def test_a_reset_while_receiving_is_reported(schema):
    class ResettingReader:
        async def read(self, _size: int) -> bytes:
            raise ConnectionResetError("reset")

    session = local._Session(ResettingReader(), None, 0.2)  # type: ignore[arg-type]
    with pytest.raises(LocalError, match="connection lost"):
        await session._packets(0.2)


# ── Writes ────────────────────────────────────────────────────────────────────


def test_can_write_only_the_confirmed_controls(pump, schema):
    drift = _client(pump, schema)
    assert drift.can_write({"Flow": 40, "Frequency": 30})
    assert drift.can_write({"TimerON": True})
    assert not drift.can_write({})
    assert not drift.can_write({"Flow": 40, "AutoTime00": "00"})
    # No control is confirmed for a product that is not listed.
    assert not LocalPump("127.0.0.1", schema).can_write({"Flow": 40})


def test_the_confirmed_controls_depend_on_the_product():
    assert "Flow" in writable_for(SMARTDRIFT_PRODUCT_KEY)
    assert writable_for(DC_RUNNER_SERIES_PRODUCT_KEY) == {"SwitchON", "Motor_Speed"}
    doser = writable_for(REEFDOSER_EVO3_PRODUCT_KEY)
    assert {"switch", "channe1", "IntervalT2", "CH3SWTime"} <= doser
    # Calibration, the schedule switch and the channels the pump does not have.
    assert not {"CALSW", "CALSet", "Calib1", "Timer1ON", "channe4"} & doser
    # The EVO 5 has the same controls, on five channels.
    evo5 = writable_for(REEFDOSER_EVO5_PRODUCT_KEY)
    assert doser < evo5
    assert {"channe5", "IntervalT4", "CH5SWTime"} <= evo5
    assert not {"CALSW", "CALSet", "Calib1", "Timer5ON"} & evo5
    assert writable_for("unknown") == frozenset()
    assert writable_for(None) == frozenset()


async def test_write_changes_the_pump_and_returns_what_it_reports(pump, schema):
    pump.set(Flow=30, Frequency=30, FeedTime=10)
    values = await _client(pump, schema).async_write({"FeedTime": 11})
    assert values["FeedTime"] == 11
    assert values["Flow"] == 30
    assert len(pump.writes) == 1
    flags, data = pump.writes[0]
    assert int.from_bytes(flags, "big") == 1 << schema.by_name["FeedTime"]["id"]
    assert len(data) == schema.write_length


async def test_a_flow_write_carries_the_current_frequency(pump, schema):
    pump.set(Flow=30, Frequency=60)
    values = await _client(pump, schema).async_write({"Flow": 35})
    assert (values["Flow"], values["Frequency"]) == (35, 60)
    flags, _data = pump.writes[0]
    expected = (1 << schema.by_name["Flow"]["id"]) | (
        1 << schema.by_name["Frequency"]["id"]
    )
    assert int.from_bytes(flags, "big") == expected


async def test_a_write_keeps_an_explicit_frequency(pump, schema):
    pump.set(Flow=30, Frequency=60)
    values = await _client(pump, schema).async_write({"Flow": 35, "Frequency": 80})
    assert (values["Flow"], values["Frequency"]) == (35, 80)


async def test_booleans_are_written_as_numbers(pump, schema):
    pump.set(TimerON=1)
    values = await _client(pump, schema).async_write({"TimerON": False})
    assert values["TimerON"] is False


async def test_a_write_waits_through_packets_that_are_not_a_status(pump, schema):
    pump.chatty_writes = True
    values = await _client(pump, schema).async_write({"FeedTime": 13})
    assert values["FeedTime"] == 13


async def test_a_write_the_pump_does_not_apply_is_an_error(pump, schema):
    pump.apply_writes = False
    with pytest.raises(LocalError, match="did not report"):
        await _client(pump, schema, timeout=0.4).async_write({"FeedTime": 12})


async def test_an_unsupported_write_is_refused_before_connecting(pump, schema):
    pump.refuse_connections = True  # never reached
    with pytest.raises(LocalError, match="not writable locally"):
        await _client(pump, schema).async_write({"AutoTime00": "00"})
    assert pump.connections == 0


async def test_a_write_only_acknowledged_is_checked_by_asking_the_status(pump, schema):
    pump.ack_only_writes = True
    pump.set(FeedTime=10)
    values = await _client(pump, schema).async_write({"FeedTime": 14})
    assert values["FeedTime"] == 14


async def test_a_write_is_checked_with_the_request_the_pump_answers(pump, schema):
    pump.ack_only_writes = True
    pump.plain_reads_only = True
    values = await _client(pump, schema).async_write({"FeedTime": 15})
    assert values["FeedTime"] == 15
    # One plain read before the write, at least one after it.
    assert pump.plain_reads >= 2


@pytest.mark.parametrize(
    ("name", "value", "message"),
    [
        ("Nope", 1, "cannot be written"),  # not a datapoint of the pump
        ("Fault_UART", 1, "cannot be written"),  # read only
        ("Flow", "fast", "unusable value"),
        ("Flow", None, "unusable value"),
        ("Flow", 256, "out of range"),
        ("Flow", -1, "out of range"),
        ("Mode", 4, "out of range"),  # a 2-bit field
        ("AutoTime00", "zz", "unusable value"),
        ("AutoTime00", 12, "unusable value"),
        ("AutoTime00", "00" * 9, "too long"),  # the slot is 8 bytes long
    ],
)
def test_a_value_the_pump_cannot_hold_is_refused(schema, name, value, message):
    with pytest.raises(LocalError, match=message):
        schema.wire_value(name, value)
    with pytest.raises(LocalError, match=message):
        schema.encode_write(bytes(schema.length), {name: value})


def test_wire_values_are_the_ones_decode_reports(schema):
    assert schema.wire_value("SwitchON", True) == 1
    assert schema.wire_value("Flow", 40.0) == 40
    assert schema.wire_value("Mode", "3") == 3
    # A binary datapoint is the hex string of the whole field.
    assert schema.wire_value("AutoTime00", "AB01") == "ab01" + "00" * 6


def test_a_status_matches_numbers_and_binary_values(schema):
    _flags, data = schema.encode_write(
        bytes(schema.length), {"TimerON": 1, "Flow": 40, "AutoTime00": "0102"}
    )
    status = data + bytes(schema.length - len(data))
    slot = "0102" + "00" * 6
    assert schema.matches(status, {"TimerON": 1, "Flow": 40, "AutoTime00": slot})
    assert not schema.matches(status, {"TimerON": 0})
    assert not schema.matches(status, {"AutoTime00": "00" * 8})


async def test_a_bad_value_is_refused_before_connecting(pump, schema):
    with pytest.raises(LocalError, match="out of range"):
        await _client(pump, schema).async_write({"Flow": 300})
    assert pump.connections == 0


# ── Reefdoser EVO 5 (layout of the datapoint document supplied by a user) ─────

DOSER_CAPTURE = next(
    pathlib.Path(__file__).parent.parent.glob(
        f"scripts/devices_datapoints/*_{REEFDOSER_EVO5_PRODUCT_KEY}.json"
    )
)


@pytest.fixture(scope="module")
def doser_schema() -> LocalSchema:
    return LocalSchema(json.loads(DOSER_CAPTURE.read_text(encoding="utf-8")))


def test_doser_schema_layout(doser_schema):
    assert doser_schema.length == 499
    # Everything up to the date and time datapoints is writable.
    assert doser_schema.write_length == 496
    assert doser_schema.flag_bytes == 4


def test_doser_bit_fields_share_one_word(doser_schema):
    """CALSet sits on bits 12-14 of the word made by the first two bytes."""
    flags, data = doser_schema.encode_write(
        bytes(doser_schema.length), {"switch": 1, "CALSet": 4, "Timer5ON": 1}
    )
    assert int.from_bytes(flags, "big") == (1 << 0) | (1 << 12) | (1 << 10)
    assert data[:2] == ((4 << 12) | (1 << 10) | 1).to_bytes(2, "big")
    values = doser_schema.decode(data + bytes(doser_schema.length - len(data)))
    assert values["switch"] is True
    assert values["Timer5ON"] is True
    assert values["CALSet"] == 4
    assert values["channe1"] is False


def test_doser_decodes_the_tail(doser_schema):
    status = bytearray(doser_schema.length)
    status[496] = 120  # time1, seconds
    status[497] = 1  # OpenCircuit
    values = doser_schema.decode(bytes(status))
    assert values["time1"] == 120
    assert values["OpenCircuit"] is True
    assert values["Fault_UART"] is False
    assert len(values["CH5SWTime"]) == 192


# ── DC Runner 2.3 and Reefdoser EVO 3 (checked by the Aqua-Medic-Local project) ─
#
# The frames below are the ones that project sends to the real pumps: they are
# the reference the schema-driven encoder must reproduce.


def _capture(product_key: str) -> LocalSchema:
    path = next(
        pathlib.Path(__file__).parent.parent.glob(
            f"scripts/devices_datapoints/*_{product_key}.json"
        )
    )
    return LocalSchema(json.loads(path.read_text(encoding="utf-8")))


@pytest.fixture(scope="module")
def runner_schema() -> LocalSchema:
    return _capture(DC_RUNNER_SERIES_PRODUCT_KEY)


@pytest.fixture(scope="module")
def evo3_schema() -> LocalSchema:
    return _capture(REEFDOSER_EVO3_PRODUCT_KEY)


def _fake(schema: LocalSchema, monkeypatch) -> FakePump:
    fake = FakePump(schema)
    monkeypatch.setattr(asyncio, "open_connection", fake.open_connection)
    return fake


def test_runner_schema_layout(runner_schema):
    assert runner_schema.length == 302
    assert runner_schema.write_length == 301
    assert runner_schema.flag_bytes == 8


def test_runner_frames_are_the_ones_checked_on_the_pump(runner_schema):
    blank = bytes(runner_schema.length)
    # Speed 40 %: flag of datapoint 5, value in the second byte.
    flags, data = runner_schema.encode_write(blank, {"Motor_Speed": 40})
    assert flags == bytes(7) + b"\x20"
    assert data == bytes([0, 40]) + bytes(299)
    # Power on: flag of datapoint 0, bit 0 of the first byte.
    flags, data = runner_schema.encode_write(blank, {"SwitchON": 1})
    assert flags == bytes(7) + b"\x01"
    assert data == bytes([1]) + bytes(300)
    # The whole packet, with its two-byte length (317 bytes).
    payload = struct.pack(">I", 1) + bytes([local.ACTION_WRITE]) + flags + data
    packet = build_packet(local.CMD_P0, payload)
    assert packet[:14].hex(" ") == "00 00 00 03 bd 02 00 00 93 00 00 00 01 01"
    assert len(packet) == 6 + 317


def test_runner_status_is_decoded_like_on_the_pump(runner_schema):
    # Byte 0: power and the other switches. Byte 1: the speed.
    status = bytes([0x11, 40]) + bytes(runner_schema.length - 2)
    values = runner_schema.decode(status)
    assert values["SwitchON"] is True
    assert values["Motor_Speed"] == 40
    assert values["AutoMode"] == 1


async def test_runner_speed_is_written_locally(runner_schema, monkeypatch):
    fake = _fake(runner_schema, monkeypatch)
    fake.plain_reads_only = True
    fake.ack_only_writes = True
    fake.set(SwitchON=1, Motor_Speed=60)
    client = _client(fake, runner_schema, product_key=DC_RUNNER_SERIES_PRODUCT_KEY)
    values = await client.async_write({"Motor_Speed": 45})
    assert values["Motor_Speed"] == 45
    assert values["SwitchON"] is True
    flags, data = fake.writes[0]
    assert flags == bytes(7) + b"\x20"
    # The rest of the block is the last status, so nothing else changes.
    assert data[:2] == bytes([1, 45])
    assert not client.can_write({"FeedSwitch": 1})


def test_evo3_schema_layout(evo3_schema):
    assert evo3_schema.length == 305
    # Everything up to the date and time datapoints is writable.
    assert evo3_schema.write_length == 302
    assert evo3_schema.flag_bytes == 3
    assert [a["name"] for a in evo3_schema.attrs if a["name"].endswith("SWTime")] == [
        "CH1SWTime",
        "CH2SWTime",
        "CH3SWTime",
    ]


def test_evo3_status_is_decoded_like_on_the_pump(evo3_schema):
    """Status layout read from a real EVO 3 by the Aqua-Medic-Local project."""
    table = bytes.fromhex("0d0b0002") + bytes(92)  # slot 1: 13:11, 2 ml
    status = (
        # Calibration channel 3, then power, manual run of channel 3, the
        # schedules of channels 1 and 2 (0x39 on the real pump).
        bytes([0x02, 0x39])
        + bytes([4, 3, 0])  # intervals
        + bytes([50])  # calibration amount
        + bytes(96)
        + table
        + bytes(96)
        + bytes(8)  # date and time
        + bytes([77, 0, 1])  # calibration time, open circuit, UART fault
    )
    assert len(status) == evo3_schema.length
    values = evo3_schema.decode(status)
    assert values["switch"] is True
    assert [values[f"channe{n}"] for n in (1, 2, 3)] == [False, False, True]
    assert [values[f"Timer{n}ON"] for n in (1, 2, 3)] == [True, True, False]
    assert values["CALSW"] is False
    assert values["CALSet"] == 2
    assert [values[f"IntervalT{n}"] for n in (1, 2, 3)] == [4, 3, 0]
    assert values["Calib1"] == 50
    assert values["CH2SWTime"] == table.hex()
    assert values["time1"] == 77
    assert values["OpenCircuit"] is False
    assert values["Fault_UART"] is True


def test_evo3_frames_are_the_ones_checked_on_the_pump(evo3_schema):
    blank = bytes(evo3_schema.length)
    # Manual run of channel 3: flag 8, bit 3 of the low byte of the word.
    flags, data = evo3_schema.encode_write(blank, {"channe3": 1})
    assert flags == (8).to_bytes(3, "big")
    assert data == bytes([0, 8]) + bytes(300)
    # Power.
    flags, data = evo3_schema.encode_write(blank, {"switch": 1})
    assert flags == (1).to_bytes(3, "big")
    assert data == bytes([0, 1]) + bytes(300)
    # Interval of channel 2: datapoint 10, byte 3.
    flags, data = evo3_schema.encode_write(blank, {"IntervalT2": 30})
    assert flags == (1 << 10).to_bytes(3, "big")
    assert data == bytes([0, 0, 0, 30]) + bytes(298)
    # Dose table of channel 2: datapoint 14, 96 bytes from byte 102.
    table = bytes.fromhex("0b000001 0a1e0003") + bytes(84) + bytes.fromhex("16000004")
    flags, data = evo3_schema.encode_write(blank, {"CH2SWTime": table.hex()})
    assert flags == (16384).to_bytes(3, "big")
    assert data == bytes(102) + table + bytes(104)
    # The whole packet, with its two-byte length (313 bytes).
    payload = struct.pack(">I", 7) + bytes([local.ACTION_WRITE]) + flags + data
    packet = build_packet(local.CMD_P0, payload)
    assert packet[:9].hex(" ") == "00 00 00 03 b9 02 00 00 93"
    assert len(packet) == 6 + 313


async def test_evo3_dose_table_is_written_locally(evo3_schema, monkeypatch):
    fake = _fake(evo3_schema, monkeypatch)
    fake.plain_reads_only = True
    fake.ack_only_writes = True
    fake.set(switch=1, Timer1ON=1, IntervalT1=2)
    client = _client(fake, evo3_schema, product_key=REEFDOSER_EVO3_PRODUCT_KEY)
    # 08:00 and 20:00, 5 ml each, as doser.encode_table() writes it.
    table = (bytes.fromhex("08000005 14000005") + bytes(88)).hex()
    values = await client.async_write({"CH1SWTime": table})
    assert values["CH1SWTime"] == table
    # What was not written is left as it was.
    assert values["switch"] is True
    assert values["Timer1ON"] is True
    assert values["IntervalT1"] == 2
    flags, data = fake.writes[0]
    assert flags == (1 << 13).to_bytes(3, "big")
    assert data[6:102] == bytes.fromhex(table)


async def test_evo3_manual_run_is_written_locally(evo3_schema, monkeypatch):
    fake = _fake(evo3_schema, monkeypatch)
    fake.set(switch=1, Timer2ON=1)
    client = _client(fake, evo3_schema, product_key=REEFDOSER_EVO3_PRODUCT_KEY)
    values = await client.async_write({"channe2": 1})
    assert values["channe2"] is True
    assert values["Timer2ON"] is True
    values = await client.async_write({"channe2": 0})
    assert values["channe2"] is False
    assert not client.can_write({"CALSW": 1})
    assert not client.can_write({"channe4": 1})


def test_schema_lists_what_the_pump_accepts(schema, doser_schema, evo3_schema):
    """What is sent to a pump that has no cloud to take the rest."""
    assert len(schema.writable) == 62
    assert {"Flow", "AutoPulseTide", "AutoTime47"} <= schema.writable
    assert "Fault_UART" not in schema.writable
    assert {"CALSW", "Timer5ON", "YMDData", "CH5SWTime"} <= doser_schema.writable
    assert not {"time1", "OpenCircuit"} & doser_schema.writable
    assert len(evo3_schema.writable) == 18


async def test_evo5_dose_table_is_written_locally(doser_schema, monkeypatch):
    fake = _fake(doser_schema, monkeypatch)
    fake.set(switch=1, Timer5ON=1)
    client = _client(fake, doser_schema, product_key=REEFDOSER_EVO5_PRODUCT_KEY)
    table = (bytes.fromhex("14000005") + bytes(92)).hex()
    values = await client.async_write({"CH5SWTime": table})
    assert values["CH5SWTime"] == table
    assert values["Timer5ON"] is True
    flags, data = fake.writes[0]
    # Datapoint 23, 96 bytes from byte 392.
    assert flags == (1 << 23).to_bytes(4, "big")
    assert data[392:488] == bytes.fromhex(table)
    assert not client.can_write({"CALSW": 1})


# ── What a pump is, from its address alone ────────────────────────────────────

# Answer of a real DC Runner 2.3: versions, padding, a space, the product key.
MODULE_INFO = (
    b"0ESP32C304D30Q33030000010303000000000002"
    + bytes(11)
    + b" "
    + DC_RUNNER_SERIES_PRODUCT_KEY.encode()
)


async def test_identify_asks_the_discovery_first(pump, monkeypatch):
    _fake_udp(monkeypatch, [_discovery_reply()])
    info = await async_identify("10.0.0.5", timeout=1.0)
    assert info is not None
    assert (info["did"], info["product_key"]) == (DID, SMARTDRIFT_PRODUCT_KEY)
    assert info["mac"] == "aa:bb:cc:dd:ee:ff"
    # No need to open a session.
    assert pump.connections == 0


async def test_identify_falls_back_to_the_module_information(pump, monkeypatch):
    _fake_udp(monkeypatch, [])
    pump.module = MODULE_INFO
    assert await async_identify("10.0.0.5", timeout=0.3) == {
        "ip": "10.0.0.5",
        "did": "",
        "mac": "",
        "firmware": "",
        "product_key": DC_RUNNER_SERIES_PRODUCT_KEY,
    }
    assert pump.connections == 1


@pytest.mark.parametrize(
    "module",
    [
        b"demo 87C15434FA4B4F18A83E79E8890F2843",  # upper case
        REEFDOSER_EVO3_PRODUCT_KEY.encode() + b"\x00\x00 ",  # padded
    ],
)
async def test_identify_reads_the_product_key_however_it_is_written(
    pump, monkeypatch, module
):
    _fake_udp(monkeypatch, [])
    pump.module = module
    info = await async_identify("10.0.0.5", timeout=0.3)
    assert info is not None
    assert info["product_key"] == REEFDOSER_EVO3_PRODUCT_KEY


async def test_identify_gives_up_without_a_product_key(pump, monkeypatch):
    _fake_udp(monkeypatch, [])
    pump.module = b"0ESP32C304D30Q33 not a product key"
    assert await async_identify("10.0.0.5", timeout=0.3) is None


async def test_identify_gives_up_when_the_module_stays_silent(pump, monkeypatch):
    _fake_udp(monkeypatch, [])
    assert await async_identify("10.0.0.5", timeout=0.3) is None
    assert pump.connections == 1


async def test_identify_gives_up_on_an_address_nobody_answers_at(pump, monkeypatch):
    _fake_udp(monkeypatch, [])
    pump.refuse_connections = True
    assert await async_identify("10.0.0.5", timeout=0.3) is None
