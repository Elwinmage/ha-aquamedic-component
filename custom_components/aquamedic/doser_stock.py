"""Supplement and stock of the Reefdoser EVO channels.

The pump only knows its dose tables (see doser.py): what it doses, the size
of the bottle and what is left in it are unknown to it, and it counts nothing.
This module keeps that bookkeeping on the Home Assistant side, so the heads
can be drawn like the ReefDose ones (bottle, level, days left):

- ``DoserStore`` persists, per channel, the supplement (a uid of the
  reeftech-catalog supplements section), the bottle size, the volume left and
  whether the stock is monitored; per pump, the stock alert threshold. One
  JSON file per config entry, ``.storage/aquamedic_doser_<entry_id>``.
- ``DoserTracker`` runs every minute and takes from each bottle what the
  pump doses according to its tables, since the last run (a restart of Home
  Assistant is caught up, within ``MAX_CATCH_UP``).

What is taken is the planned volume, the pump reporting no dose done. With a
dosing interval (``IntervalT<n>`` > 0, one dosing day out of interval + 1)
the days the pump doses are its own: the planned volume is then spread over
every day, which is right on average.

Times are local (Home Assistant time zone), like the clock the integration
sets on the pump.
"""

from __future__ import annotations

import logging
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime, time, timedelta
from typing import Any, Final

from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers.event import async_track_time_change
from homeassistant.helpers.storage import Store
from homeassistant.util import dt as dt_util

from .doser import (
    channel_count,
    channels_of,
    decode_table,
    has_table,
    interval_attr,
    table_attr,
    timer_attr,
)

_LOGGER = logging.getLogger(__name__)

STORAGE_VERSION: Final[int] = 1
STORAGE_KEY_TPL: Final[str] = "aquamedic_doser_{entry_id}"
# Seconds a change waits before being written: the tracker changes the stock
# every minute, the file does not need to follow at that pace.
SAVE_DELAY: Final[int] = 30

# Largest bottle a head can be given, in ml
MAX_CONTAINER_ML: Final[int] = 10000
DEFAULT_STOCK_ALERT_DAYS: Final[int] = 7
MAX_STOCK_ALERT_DAYS: Final[int] = 60
# Longest absence of Home Assistant whose doses are still taken from the
# bottles on its return: beyond, the stock is better set again by hand.
MAX_CATCH_UP: Final[timedelta] = timedelta(days=7)


@dataclass
class ChannelStock:
    """What the integration keeps for one channel."""

    # uid of the supplement in the catalog, None when the head is empty
    supplement: str | None = None
    # Size of a full bottle, in ml (0: not set)
    container_size: int = 0
    # Volume left in the bottle, in ml
    container_volume: float = 0.0
    # Whether the stock is followed (level and days left shown, alert raised)
    monitoring: bool = True


def _is_on(value: Any) -> bool:
    """A Gizwits boolean, which the cloud may answer as 0/1 or true/false."""
    if isinstance(value, str):
        return value.strip().lower() in ("1", "true")
    return bool(value)


def _clamp_volume(value: float) -> float:
    return min(max(float(value), 0.0), float(MAX_CONTAINER_ML))


# =============================================================================
# Store
# =============================================================================


class DoserStore:
    """Persistent supplement and stock of the dosing pumps of a config entry."""

    def __init__(self, hass: HomeAssistant, entry_id: str) -> None:
        self._hass = hass
        self._store: Store[dict[str, Any]] = Store(
            hass, STORAGE_VERSION, STORAGE_KEY_TPL.format(entry_id=entry_id)
        )
        self._channels: dict[str, ChannelStock] = {}
        self._alert_days: dict[str, int] = {}
        self._last_tick: datetime | None = None
        self._listeners: dict[str, list[Callable[[], None]]] = {}
        self._loaded = False

    # ---- loading / saving ------------------------------------------------

    async def async_load(self) -> None:
        """Load the persisted state (no-op if already loaded)."""
        if self._loaded:
            return
        raw = await self._store.async_load() or {}
        for key, payload in (raw.get("channels") or {}).items():
            self._channels[key] = ChannelStock(
                supplement=payload.get("supplement") or None,
                container_size=int(payload.get("container_size") or 0),
                container_volume=_clamp_volume(payload.get("container_volume") or 0),
                monitoring=payload.get("monitoring", True) is not False,
            )
        for did, days in (raw.get("stock_alert_days") or {}).items():
            self._alert_days[did] = int(days)
        last = raw.get("last_tick")
        self._last_tick = dt_util.parse_datetime(last) if last else None
        self._loaded = True

    def _data_to_save(self) -> dict[str, Any]:
        return {
            "channels": {
                key: {
                    "supplement": stock.supplement,
                    "container_size": stock.container_size,
                    "container_volume": round(stock.container_volume, 3),
                    "monitoring": stock.monitoring,
                }
                for key, stock in self._channels.items()
            },
            "stock_alert_days": dict(self._alert_days),
            "last_tick": self._last_tick.isoformat() if self._last_tick else None,
        }

    @callback
    def _schedule_save(self) -> None:
        self._store.async_delay_save(self._data_to_save, SAVE_DELAY)

    async def async_flush(self) -> None:
        """Write the state now (on unload: a delayed save would be lost)."""
        await self._store.async_save(self._data_to_save())

    # ---- read ------------------------------------------------------------

    def get(self, did: str, channel: int) -> ChannelStock:
        """The stock of a channel (created empty on first use)."""
        return self._channels.setdefault(_channel_id(did, channel), ChannelStock())

    def stock_alert_days(self, did: str) -> int:
        """Days of supplement left below which a head warns."""
        return self._alert_days.get(did, DEFAULT_STOCK_ALERT_DAYS)

    @property
    def last_tick(self) -> datetime | None:
        """When the doses were last taken from the bottles."""
        return self._last_tick

    # ---- write -----------------------------------------------------------

    @callback
    def set_supplement(
        self, did: str, channel: int, uid: str | None, size: int = 0
    ) -> None:
        """Set the supplement of a channel.

        A head given a supplement while its bottle size is unknown gets the
        size of the supplement (the largest it is sold in), full.
        """
        stock = self.get(did, channel)
        stock.supplement = uid
        if uid and size and not stock.container_size:
            stock.container_size = min(int(size), MAX_CONTAINER_ML)
            stock.container_volume = float(stock.container_size)
        self._changed(did)

    @callback
    def set_container_size(self, did: str, channel: int, size: int) -> None:
        """Set the size of a full bottle; the volume left cannot exceed it."""
        stock = self.get(did, channel)
        stock.container_size = min(max(int(size), 0), MAX_CONTAINER_ML)
        if stock.container_size:
            stock.container_volume = min(stock.container_volume, stock.container_size)
        self._changed(did)

    @callback
    def set_container_volume(self, did: str, channel: int, volume: float) -> None:
        """Set the volume left (a new bottle, a level read by eye)."""
        self.get(did, channel).container_volume = _clamp_volume(volume)
        self._changed(did)

    @callback
    def set_monitoring(self, did: str, channel: int, enabled: bool) -> None:
        """Follow the stock of a channel or not."""
        self.get(did, channel).monitoring = enabled
        self._changed(did)

    @callback
    def set_stock_alert_days(self, did: str, days: int) -> None:
        """Set the stock alert threshold of a pump."""
        self._alert_days[did] = min(max(int(days), 0), MAX_STOCK_ALERT_DAYS)
        self._changed(did)

    @callback
    def consume(self, did: str, channel: int, volume: float) -> None:
        """Take a dosed volume from a bottle (listeners told by the caller)."""
        stock = self.get(did, channel)
        stock.container_volume = _clamp_volume(stock.container_volume - volume)
        self._schedule_save()

    @callback
    def set_last_tick(self, when: datetime) -> None:
        """Remember when the doses were last taken from the bottles."""
        self._last_tick = when
        self._schedule_save()

    @callback
    def _changed(self, did: str) -> None:
        self._schedule_save()
        self.notify(did)

    # ---- listeners -------------------------------------------------------

    @callback
    def async_add_listener(
        self, did: str, cb: Callable[[], None]
    ) -> Callable[[], None]:
        """Be told each time something of a pump changes; returns the unsubscribe."""
        self._listeners.setdefault(did, []).append(cb)

        def _unsub() -> None:
            listeners = self._listeners.get(did, [])
            if cb in listeners:
                listeners.remove(cb)

        return _unsub

    @callback
    def notify(self, did: str) -> None:
        """Tell the listeners of a pump."""
        for cb in list(self._listeners.get(did, [])):
            try:
                cb()
            except Exception:
                _LOGGER.exception("DoserStore listener raised")


def _channel_id(did: str, channel: int) -> str:
    return f"{did}:{channel}"


def get_doser_store(coordinator: Any) -> DoserStore:
    """Return the coordinator's DoserStore, creating an ephemeral one if missing.

    Same contract as maintenance.get_store(): a platform set up without the
    store (tests, standalone use) keeps working, nothing is persisted.
    """
    store = getattr(coordinator, "doser_store", None)
    if store is None:
        _LOGGER.warning(
            "DoserStore missing on the coordinator; using an ephemeral fallback "
            "(supplements and stock will not persist across restarts)"
        )
        store = DoserStore(coordinator.hass, f"fallback_{id(coordinator)}")
        coordinator.doser_store = store
    return store


# =============================================================================
# Dose arithmetic (pure helpers)
# =============================================================================


def daily_average_ml(doses: list[dict[str, Any]], interval: int) -> float:
    """Volume dosed per day on average: one dosing day out of interval + 1."""
    total = sum(d["amount_ml"] for d in doses)
    return total / (max(int(interval), 0) + 1)


def days_left(volume: float, doses: list[dict[str, Any]], interval: int) -> int | None:
    """Whole days the volume left lasts, None when the head doses nothing."""
    per_day = daily_average_ml(doses, interval)
    if per_day <= 0:
        return None
    return int(volume // per_day)


def scheduled_ml(
    doses: list[dict[str, Any]], start: datetime, end: datetime, interval: int
) -> float:
    """Volume the tables plan in ``(start, end]``, spread as daily_average_ml()."""
    if end <= start or not doses:
        return 0.0
    total = 0.0
    day = start.date()
    while day <= end.date():
        for dose in doses:
            hour, minute = divmod(int(dose["time"]), 60)
            when = datetime.combine(day, time(hour, minute), tzinfo=end.tzinfo)
            if start < when <= end:
                total += dose["amount_ml"]
        day += timedelta(days=1)
    return total / (max(int(interval), 0) + 1)


def done_today(doses: list[dict[str, Any]], now: datetime) -> tuple[int, int]:
    """Volume and number of the doses of the table already due today."""
    minute = now.hour * 60 + now.minute
    due = [d for d in doses if d["time"] <= minute]
    return sum(d["amount_ml"] for d in due), len(due)


# =============================================================================
# Reading the pump
# =============================================================================


def channel_doses(attrs: dict[str, Any] | None, channel: int) -> list[dict[str, Any]]:
    """Programmed doses of a channel, empty when its table is unknown."""
    if not has_table(attrs, channel):
        return []
    return decode_table((attrs or {})[table_attr(channel)])


def channel_interval(attrs: dict[str, Any] | None, channel: int) -> int:
    """Dosing interval of a channel (days skipped), 0 when unknown."""
    try:
        return max(int((attrs or {}).get(interval_attr(channel)) or 0), 0)
    except (TypeError, ValueError):
        return 0


def channel_doses_now(attrs: dict[str, Any] | None, channel: int) -> bool:
    """Whether a channel follows its table: pump and channel schedule on."""
    attrs = attrs or {}
    return _is_on(attrs.get("switch")) and _is_on(attrs.get(timer_attr(channel)))


# =============================================================================
# Tracker
# =============================================================================


class DoserTracker:
    """Take every minute from the bottles what the tables dosed."""

    def __init__(
        self, hass: HomeAssistant, coordinator: Any, store: DoserStore
    ) -> None:
        self._hass = hass
        self._coordinator = coordinator
        self._store = store
        self._unsub: Callable[[], None] | None = None

    @callback
    def async_start(self) -> None:
        """Run on every minute from now on."""
        self.process(dt_util.now())
        self._unsub = async_track_time_change(self._hass, self._on_minute, second=0)

    @callback
    def async_stop(self) -> None:
        """Stop running."""
        if self._unsub is not None:
            self._unsub()
            self._unsub = None

    @callback
    def _on_minute(self, now: datetime) -> None:
        self.process(dt_util.as_local(now))

    @callback
    def process(self, now: datetime) -> None:
        """Take the doses planned since the last run, then refresh the pumps."""
        last = self._store.last_tick
        dosers: list[tuple[str, Any, int]] = []
        for did, dev in (self._coordinator.data or {}).items():
            channels = channel_count(dev.product_key, dev.attrs)
            if channels:
                dosers.append((did, dev, channels))
        if last is not None and last < now:
            start = max(last, now - MAX_CATCH_UP)
            for did, dev, channels in dosers:
                for channel in channels_of(channels):
                    if not channel_doses_now(dev.attrs, channel):
                        continue
                    volume = scheduled_ml(
                        channel_doses(dev.attrs, channel),
                        start,
                        now,
                        channel_interval(dev.attrs, channel),
                    )
                    if volume:
                        self._store.consume(did, channel, volume)
                        # What the assisted dosing counts as dosed
                        regulator = getattr(self._coordinator, "regulation", None)
                        if regulator is not None:
                            regulator.log_dosed(did, channel, now, volume)
        self._store.set_last_tick(now)
        # Every minute: the doses due today move with the clock
        for did, _dev, _channels in dosers:
            self._store.notify(did)
