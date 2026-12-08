"""Tests for __init__.py — setup/teardown and token persistence."""

from __future__ import annotations

from unittest.mock import AsyncMock, MagicMock, patch

import pytest
from homeassistant.config_entries import ConfigEntry
from homeassistant.exceptions import ConfigEntryNotReady

# Correct import — NOT `from ... __init__ import`, but `from ... import`
from custom_components.aquamedic import (
    _async_remove_stale_devices,
    _persist_client_tokens,
    async_remove_config_entry_device,
    async_setup,
    async_setup_entry,
    async_unload_entry,
)
from custom_components.aquamedic.client import (
    AquaMedicAuthError,
    AquaMedicConnectionError,
)
from custom_components.aquamedic.const import (
    CONF_ACCESS_TOKEN,
    CONF_API_MODE,
    CONF_DEVICE_LIST_API,
    CONF_LOCAL_DEVICES,
    CONF_PASSWORD,
    CONF_REFRESH_TOKEN,
    CONF_REGION,
    CONF_SCAN_INTERVAL,
    CONF_TOKEN_CREATED_AT,
    CONF_TOKEN_EXPIRED_AT,
    CONF_USERNAME,
    DC_RUNNER_SERIES_PRODUCT_KEY,
    DEFAULT_SCAN_INTERVAL,
    DOMAIN,
    REEFDOSER_EVO3_PRODUCT_KEY,
)
from custom_components.aquamedic.coordinator import AquaMedicCoordinator
from custom_components.aquamedic.datapoints import load_documents
from custom_components.aquamedic.local import LocalError
from custom_components.aquamedic.local_client import LocalOnlyClient
from tests.conftest import MOCK_DID

# ── Helpers ───────────────────────────────────────────────────────────────────


def _make_mock_entry() -> MagicMock:
    """Lightweight mock entry for _persist_client_tokens unit tests (no HA registry)."""
    entry = MagicMock(spec=ConfigEntry)
    entry.data = {
        CONF_USERNAME: "user@test.com",
        CONF_PASSWORD: "secret",
        CONF_REGION: "eu",
        CONF_SCAN_INTERVAL: DEFAULT_SCAN_INTERVAL,
    }
    entry.entry_id = "test-entry-id"
    return entry


def _make_real_entry(hass):
    """Real MockConfigEntry registered in HA for async_setup_entry tests."""
    from pytest_homeassistant_custom_component.common import MockConfigEntry

    entry = MockConfigEntry(
        domain=DOMAIN,
        data={
            CONF_USERNAME: "user@test.com",
            CONF_PASSWORD: "secret",
            CONF_REGION: "eu",
            CONF_SCAN_INTERVAL: DEFAULT_SCAN_INTERVAL,
        },
        entry_id="test-entry-id",
    )
    entry.add_to_hass(hass)
    return entry


def _make_mock_client(**kwargs) -> MagicMock:
    c = MagicMock()
    c.authenticate = AsyncMock()
    c.refresh_token = kwargs.get("refresh_token", None)
    c.access_token = kwargs.get("access_token", None)
    c.token_created_at = kwargs.get("token_created_at", None)
    c.token_expired_at = kwargs.get("token_expired_at", None)
    c.api_mode = kwargs.get("api_mode", "aep")
    c.device_list_api = kwargs.get("device_list_api", "smart_home")
    return c


def _make_mock_coordinator(data: dict | None = None) -> MagicMock:
    coord = MagicMock()
    coord.async_config_entry_first_refresh = AsyncMock()
    coord.data = data or {}
    # No dosing pump: nothing to stop nor to flush on unload
    coord.doser_tracker = None
    coord.doser_store = None
    return coord


# ── _persist_client_tokens ────────────────────────────────────────────────────


def test_persist_skipped_when_no_refresh_token():
    """Early return when refresh_token is None."""
    hass = MagicMock()
    entry = _make_mock_entry()
    client = _make_mock_client(refresh_token=None)
    _persist_client_tokens(hass, entry, client)
    hass.config_entries.async_update_entry.assert_not_called()


def test_persist_skipped_when_refresh_token_empty_string():
    """Early return when refresh_token is an empty string."""
    hass = MagicMock()
    entry = _make_mock_entry()
    client = _make_mock_client(refresh_token="")
    _persist_client_tokens(hass, entry, client)
    hass.config_entries.async_update_entry.assert_not_called()


def test_persist_saves_all_tokens():
    """Lines 41-53: all token fields written when refresh_token is valid."""
    hass = MagicMock()
    entry = _make_mock_entry()
    client = _make_mock_client(
        refresh_token="rt-abc",
        access_token="jwt-xyz",
        token_created_at=1700000000,
        token_expired_at=1700086400,
        api_mode="aep",
        device_list_api="smart_home",
    )
    _persist_client_tokens(hass, entry, client)
    hass.config_entries.async_update_entry.assert_called_once()
    _, call_kwargs = hass.config_entries.async_update_entry.call_args
    saved = call_kwargs["data"]
    assert saved[CONF_REFRESH_TOKEN] == "rt-abc"
    assert saved[CONF_ACCESS_TOKEN] == "jwt-xyz"
    assert saved[CONF_TOKEN_CREATED_AT] == 1700000000
    assert saved[CONF_TOKEN_EXPIRED_AT] == 1700086400
    assert saved[CONF_API_MODE] == "aep"
    assert saved[CONF_DEVICE_LIST_API] == "smart_home"


def test_persist_skips_none_access_token():
    """access_token key must not be written when None."""
    hass = MagicMock()
    entry = _make_mock_entry()
    client = _make_mock_client(refresh_token="rt", access_token=None)
    _persist_client_tokens(hass, entry, client)
    _, call_kwargs = hass.config_entries.async_update_entry.call_args
    saved = call_kwargs["data"]
    assert CONF_ACCESS_TOKEN not in saved


def test_persist_skips_none_timestamps():
    """token_created_at / token_expired_at must not be written when None."""
    hass = MagicMock()
    entry = _make_mock_entry()
    client = _make_mock_client(
        refresh_token="rt", token_created_at=None, token_expired_at=None
    )
    _persist_client_tokens(hass, entry, client)
    _, call_kwargs = hass.config_entries.async_update_entry.call_args
    saved = call_kwargs["data"]
    assert CONF_TOKEN_CREATED_AT not in saved
    assert CONF_TOKEN_EXPIRED_AT not in saved


# ── async_setup_entry ─────────────────────────────────────────────────────────


async def test_async_setup_entry_success(hass):
    """Lines 58-128: successful setup stores coordinator in hass.data."""
    entry = _make_mock_entry()
    mock_client = _make_mock_client(
        refresh_token="rt",
        access_token="jwt",
        token_created_at=1000,
        token_expired_at=2000,
    )
    mock_coord = _make_mock_coordinator(
        data={
            MOCK_DID: MagicMock(
                name="SmartDrift",
                product_key="pk",
                is_online=True,
            )
        }
    )

    with (
        patch("custom_components.aquamedic.AquaMedicClient", return_value=mock_client),
        patch(
            "custom_components.aquamedic.AquaMedicCoordinator", return_value=mock_coord
        ),
        patch(
            "custom_components.aquamedic.async_get_clientsession",
            return_value=MagicMock(),
        ),
        # Patch token persistence: tested separately; avoids UnknownEntry on mock entry.
        patch("custom_components.aquamedic._persist_client_tokens"),
        patch(
            "homeassistant.config_entries.ConfigEntries.async_forward_entry_setups",
            new_callable=AsyncMock,
        ),
    ):
        result = await async_setup_entry(hass, entry)

    assert result is True


async def test_async_setup_entry_success_empty_coordinator(hass):
    """Lines 58-128: setup with empty coordinator data (no device loop)."""
    entry = _make_mock_entry()
    mock_client = _make_mock_client()
    mock_coord = _make_mock_coordinator(data={})

    with (
        patch("custom_components.aquamedic.AquaMedicClient", return_value=mock_client),
        patch(
            "custom_components.aquamedic.AquaMedicCoordinator", return_value=mock_coord
        ),
        patch(
            "custom_components.aquamedic.async_get_clientsession",
            return_value=MagicMock(),
        ),
        patch(
            "homeassistant.config_entries.ConfigEntries.async_forward_entry_setups",
            new_callable=AsyncMock,
        ),
    ):
        result = await async_setup_entry(hass, entry)

    assert result is True


async def test_async_setup_entry_auth_error_raises(hass):
    """Lines 83-86: AquaMedicAuthError → ConfigEntryAuthFailed."""
    from homeassistant.exceptions import ConfigEntryAuthFailed

    entry = _make_mock_entry()
    mock_client = _make_mock_client()
    mock_client.authenticate.side_effect = AquaMedicAuthError("bad credentials")

    with (
        patch("custom_components.aquamedic.AquaMedicClient", return_value=mock_client),
        patch(
            "custom_components.aquamedic.async_get_clientsession",
            return_value=MagicMock(),
        ),
        pytest.raises(ConfigEntryAuthFailed),
    ):
        await async_setup_entry(hass, entry)


async def test_async_setup_entry_connection_error_raises(hass):
    """Lines 88-89: AquaMedicConnectionError → ConfigEntryNotReady."""
    entry = _make_mock_entry()
    mock_client = _make_mock_client()
    mock_client.authenticate.side_effect = AquaMedicConnectionError("network down")

    with (
        patch("custom_components.aquamedic.AquaMedicClient", return_value=mock_client),
        patch(
            "custom_components.aquamedic.async_get_clientsession",
            return_value=MagicMock(),
        ),
        pytest.raises(ConfigEntryNotReady),
    ):
        await async_setup_entry(hass, entry)


async def test_async_setup_entry_device_offline_status(hass):
    """Lines 103-128: device loop with offline and unknown online states."""
    entry = _make_mock_entry()
    mock_client = _make_mock_client(refresh_token="rt")
    offline_dev = MagicMock(name="Pump", product_key="pk", is_online=False)
    unknown_dev = MagicMock(name="Pump2", product_key="pk2", is_online=None)
    mock_coord = _make_mock_coordinator(data={"did1": offline_dev, "did2": unknown_dev})

    with (
        patch("custom_components.aquamedic.AquaMedicClient", return_value=mock_client),
        patch(
            "custom_components.aquamedic.AquaMedicCoordinator", return_value=mock_coord
        ),
        patch(
            "custom_components.aquamedic.async_get_clientsession",
            return_value=MagicMock(),
        ),
        patch("custom_components.aquamedic._persist_client_tokens"),
        patch(
            "homeassistant.config_entries.ConfigEntries.async_forward_entry_setups",
            new_callable=AsyncMock,
        ),
    ):
        result = await async_setup_entry(hass, entry)

    assert result is True


# ── async_unload_entry ────────────────────────────────────────────────────────


async def test_async_unload_entry_success(hass):
    """Lines 133-136: unload removes coordinator from hass.data."""
    entry = _make_mock_entry()
    mock_coord = _make_mock_coordinator()
    hass.data.setdefault(DOMAIN, {})["test-entry-id"] = mock_coord

    with patch(
        "homeassistant.config_entries.ConfigEntries.async_unload_platforms",
        new_callable=AsyncMock,
        return_value=True,
    ):
        result = await async_unload_entry(hass, entry)

    assert result is True
    assert "test-entry-id" not in hass.data.get(DOMAIN, {})


async def test_async_unload_entry_failure_keeps_coordinator(hass):
    """Lines 133-136: failed unload keeps coordinator in hass.data."""
    entry = _make_mock_entry()
    mock_coord = _make_mock_coordinator()
    hass.data.setdefault(DOMAIN, {})["test-entry-id"] = mock_coord

    with patch(
        "homeassistant.config_entries.ConfigEntries.async_unload_platforms",
        new_callable=AsyncMock,
        return_value=False,
    ):
        result = await async_unload_entry(hass, entry)

    assert result is False
    assert "test-entry-id" in hass.data.get(DOMAIN, {})


# ── async_setup / services ────────────────────────────────────────────────────


async def test_async_setup_registers_services(hass):
    assert await async_setup(hass, {}) is True
    assert hass.services.has_service(DOMAIN, "set_schedule")


async def test_unloading_the_last_entry_removes_services(hass):
    entry = _make_real_entry(hass)
    await async_setup(hass, {})
    hass.data.setdefault(DOMAIN, {})[entry.entry_id] = _make_mock_coordinator()

    with patch(
        "homeassistant.config_entries.ConfigEntries.async_unload_platforms",
        new_callable=AsyncMock,
        return_value=True,
    ):
        assert await async_unload_entry(hass, entry) is True

    assert not hass.services.has_service(DOMAIN, "set_schedule")


async def test_unloading_one_of_two_entries_keeps_services(hass):
    entry = _make_real_entry(hass)
    await async_setup(hass, {})
    hass.data.setdefault(DOMAIN, {})[entry.entry_id] = _make_mock_coordinator()
    hass.data[DOMAIN]["other-entry"] = _make_mock_coordinator()

    with patch(
        "homeassistant.config_entries.ConfigEntries.async_unload_platforms",
        new_callable=AsyncMock,
        return_value=True,
    ):
        assert await async_unload_entry(hass, entry) is True

    assert hass.services.has_service(DOMAIN, "set_schedule")


# ── Stale devices ─────────────────────────────────────────────────────────────


def _register_device(hass, entry, did: str, domain: str = DOMAIN):
    from homeassistant.helpers import device_registry as dr

    return dr.async_get(hass).async_get_or_create(
        config_entry_id=entry.entry_id,
        identifiers={(domain, did)},
        name=did,
    )


async def test_stale_devices_are_removed(hass):
    """A did the account no longer reports must not linger as a duplicate."""
    from homeassistant.helpers import device_registry as dr

    entry = _make_real_entry(hass)
    kept = _register_device(hass, entry, MOCK_DID)
    stale = _register_device(hass, entry, "old-did-from-a-previous-run")
    foreign = _register_device(hass, entry, "x", domain="other")

    assert _async_remove_stale_devices(hass, entry, {MOCK_DID}) == 1

    dev_reg = dr.async_get(hass)
    assert dev_reg.async_get(kept.id) is not None
    assert dev_reg.async_get(stale.id) is None
    # Devices carrying no identifier of ours are never touched.
    assert dev_reg.async_get(foreign.id) is not None


async def test_stale_removal_is_skipped_on_an_empty_device_list(hass):
    """An empty answer from the cloud must never wipe the registry."""
    from homeassistant.helpers import device_registry as dr

    entry = _make_real_entry(hass)
    device = _register_device(hass, entry, MOCK_DID)

    assert _async_remove_stale_devices(hass, entry, set()) == 0
    assert dr.async_get(hass).async_get(device.id) is not None


async def test_setup_entry_prunes_devices_of_a_previous_run(hass):
    """Regression: every restart with new dids used to add a copy of each pump."""
    from homeassistant.helpers import device_registry as dr

    entry = _make_real_entry(hass)
    stale = _register_device(hass, entry, "SMAR-11111111")
    mock_coord = _make_mock_coordinator(
        data={MOCK_DID: MagicMock(name="SmartDrift", product_key="pk", is_online=True)}
    )

    with (
        patch(
            "custom_components.aquamedic.AquaMedicClient",
            return_value=_make_mock_client(),
        ),
        patch(
            "custom_components.aquamedic.AquaMedicCoordinator", return_value=mock_coord
        ),
        patch(
            "custom_components.aquamedic.async_get_clientsession",
            return_value=MagicMock(),
        ),
        patch(
            "homeassistant.config_entries.ConfigEntries.async_forward_entry_setups",
            new_callable=AsyncMock,
        ),
    ):
        assert await async_setup_entry(hass, entry) is True

    assert dr.async_get(hass).async_get(stale.id) is None


async def test_remove_config_entry_device(hass):
    entry = _make_real_entry(hass)
    known = _register_device(hass, entry, MOCK_DID)
    gone = _register_device(hass, entry, "gone-did")
    coordinator = MagicMock()
    coordinator.data = {MOCK_DID: MagicMock()}
    hass.data.setdefault(DOMAIN, {})[entry.entry_id] = coordinator

    # A pump the account still reports cannot be deleted by hand...
    assert await async_remove_config_entry_device(hass, entry, known) is False
    # ...one it no longer reports can.
    assert await async_remove_config_entry_device(hass, entry, gone) is True


async def test_remove_config_entry_device_when_entry_not_loaded(hass):
    entry = _make_real_entry(hass)
    device = _register_device(hass, entry, MOCK_DID)
    assert await async_remove_config_entry_device(hass, entry, device) is True


# ── Entry set up without an account ───────────────────────────────────────────

LOCAL_DEVICES = [
    {
        "host": "10.0.0.5",
        "did": "runner-did",
        "product_key": DC_RUNNER_SERIES_PRODUCT_KEY,
        "name": "DC Runner 032A44",
        "mac": "aa:bb:cc:03:2a:44",
    },
    {
        "host": "10.0.0.6",
        "did": "evo3-did",
        "product_key": REEFDOSER_EVO3_PRODUCT_KEY,
        "name": "Reefdoser EVO 3 5E9977",
        "mac": "aa:bb:cc:5e:99:77",
    },
]


async def test_setup_of_an_entry_without_an_account(hass):
    """No login: the pumps of the entry, and the layouts of the integration."""
    entry = _make_mock_entry()
    entry.data = {CONF_LOCAL_DEVICES: LOCAL_DEVICES, CONF_SCAN_INTERVAL: 10}
    mock_coord = _make_mock_coordinator(
        data={"runner-did": MagicMock(name="DC Runner", is_online=False)}
    )
    with (
        patch("custom_components.aquamedic.AquaMedicClient") as cloud,
        patch("custom_components.aquamedic.async_get_clientsession") as session,
        patch(
            "custom_components.aquamedic.AquaMedicCoordinator", return_value=mock_coord
        ) as coordinator_class,
        patch(
            "homeassistant.config_entries.ConfigEntries.async_forward_entry_setups",
            new_callable=AsyncMock,
        ) as forward,
    ):
        assert await async_setup_entry(hass, entry) is True

    cloud.assert_not_called()
    session.assert_not_called()
    args, kwargs = coordinator_class.call_args
    client = args[1]
    assert isinstance(client, LocalOnlyClient)
    assert kwargs["local_only"] is True
    assert kwargs["scan_interval"] == 10
    assert "local_hosts" not in kwargs
    devices = await client.get_devices()
    assert [(d["did"], d["local_host"]) for d in devices] == [
        ("runner-did", "10.0.0.5"),
        ("evo3-did", "10.0.0.6"),
    ]
    # The layouts shipped with the integration were handed to it.
    document = await client.get_datapoints(REEFDOSER_EVO3_PRODUCT_KEY)
    assert document["name"].startswith("Reef_Doser3")
    assert hass.data[DOMAIN][entry.entry_id] is mock_coord
    forward.assert_awaited_once()


async def test_pumps_that_are_off_still_get_their_entities(hass):
    """An entry without an account sets up even when no pump answers."""
    from custom_components.aquamedic import PLATFORMS

    class SilentPump:
        def __init__(self, host, schema, *, writable=frozenset()):
            self.host = host
            self.writable = writable
            self.async_read = AsyncMock(side_effect=LocalError("timeout"))

    client = LocalOnlyClient(LOCAL_DEVICES, load_documents())
    with patch("custom_components.aquamedic.coordinator.LocalPump", SilentPump):
        coordinator = AquaMedicCoordinator(hass, client, local_only=True)
        coordinator.data = await coordinator._async_update_data()
    assert [d.is_online for d in coordinator.data.values()] == [False, False]

    entry = MagicMock(spec=ConfigEntry)
    entry.entry_id = "local-entry-id"
    hass.data.setdefault(DOMAIN, {})[entry.entry_id] = coordinator
    added: list = []
    for platform in PLATFORMS:
        module = __import__(
            f"custom_components.aquamedic.{platform}", fromlist=["async_setup_entry"]
        )
        await module.async_setup_entry(
            hass, entry, lambda entities, **kw: added.extend(entities)
        )
    by_device = {"runner-did": 0, "evo3-did": 0}
    for entity in added:
        by_device[entity._did] += 1
    # Each pump has its entities, known from its product alone.
    assert by_device["runner-did"] > 10
    assert by_device["evo3-did"] > 10
