"""Config flow for the Aqua Medic integration.

Steps:
  user     → menu: with an Aqua Medic account (cloud), or the local network
              alone (local)
  cloud    → username + password + region (pre-selected from HA language)
              + scan_interval
  sim_host → (only when region == "sim") simulator host URL
  local    → addresses of the pumps + scan_interval; no account. Also the
              form of the reconfigure flow of an entry set up this way.

Options flow:
  init  → scan_interval + addresses of pumps reachable on the local network
          (scan_interval alone for an entry set up without an account, whose
          addresses are changed by its reconfigure flow)
"""

from __future__ import annotations

import asyncio
import ipaddress
import logging
import pathlib
import re
from typing import Any

from homeassistant import config_entries
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.selector import (
    NumberSelector,
    NumberSelectorConfig,
    NumberSelectorMode,
    SelectOptionDict,
    SelectSelector,
    SelectSelectorConfig,
    SelectSelectorMode,
    TextSelector,
    TextSelectorConfig,
    TextSelectorType,
)

from .client import AquaMedicAuthError, AquaMedicClient, AquaMedicConnectionError
from .compat import vol
from .const import (
    CONF_ACCESS_TOKEN,
    CONF_API_MODE,
    CONF_DEVICE_LIST_API,
    CONF_LOCAL_DEVICES,
    CONF_LOCAL_HOSTS,
    CONF_PASSWORD,
    CONF_REFRESH_TOKEN,
    CONF_REGION,
    CONF_SCAN_INTERVAL,
    CONF_SIM_HOST,
    CONF_TOKEN_CREATED_AT,
    CONF_TOKEN_EXPIRED_AT,
    CONF_USERNAME,
    DEFAULT_REGION,
    DEFAULT_SCAN_INTERVAL,
    DOMAIN,
    GIZWITS_REGIONS,
    LANGUAGE_TO_REGION,
    MAX_SCAN_INTERVAL,
    MIN_SCAN_INTERVAL,
    SIM_DEFAULT_HOST,
)
from .datapoints import load_documents
from .entity import resolve_model
from .local import async_identify

_LOGGER = logging.getLogger(__name__)


# Local file that enables the simulator region in the config flow.
# Create it to enable, delete it to disable — git-ignored.
_SIM_FLAG = pathlib.Path(__file__).parent / ".simulator_enabled"


def _simulator_enabled() -> bool:
    """Return True if the local .simulator_enabled flag file exists."""
    return _SIM_FLAG.exists()


_HOSTNAME = re.compile(
    r"^(?=.{1,253}$)[A-Za-z0-9]([A-Za-z0-9-]{0,61}[A-Za-z0-9])?(\.[A-Za-z0-9]([A-Za-z0-9-]{0,61}[A-Za-z0-9])?)*$"
)


def parse_local_hosts(text: str) -> list[str] | None:
    """Addresses typed in the options form, or None if one is not valid.

    Separated by commas, semicolons, spaces or line breaks; duplicates are
    dropped and the order is kept. An empty text means no local access.
    """
    hosts: list[str] = []
    for item in re.split(r"[,;\s]+", text.strip()):
        if not item:
            continue
        try:
            ipaddress.ip_address(item)
        except ValueError:
            if not _HOSTNAME.match(item):
                return None
        if item not in hosts:
            hosts.append(item)
    return hosts


# ── Pumps set up by their address alone (no account) ──────────────────────────


def _pump_name(product_key: str, mac: str, host: str) -> str:
    """Name of a pump nobody named: its model, then the end of its MAC address.

    A pump of an account carries the alias given in the Aqua Medic app. One
    set up by its address has none, and may be renamed in Home Assistant.
    """
    tail = mac.replace(":", "")[-6:].upper() if mac else host
    return f"{resolve_model(product_key)} {tail}"


def _configured_dids(hass: HomeAssistant, skip_entry_id: str | None) -> set[str]:
    """Pumps Home Assistant already knows, whichever entry they belong to."""
    dids: set[str] = set()
    for entry in hass.config_entries.async_entries(DOMAIN):
        if entry.entry_id == skip_entry_id:
            continue
        dids.update(d["did"] for d in entry.data.get(CONF_LOCAL_DEVICES, []))
        coordinator = hass.data.get(DOMAIN, {}).get(entry.entry_id)
        dids.update(getattr(coordinator, "data", None) or {})
    return dids


async def async_local_devices(
    hass: HomeAssistant,
    hosts: list[str],
    kept: dict[str, dict[str, Any]],
    skip_entry_id: str | None = None,
) -> tuple[list[dict[str, Any]], str | None, list[str]]:
    """Identify the pump at each address.

    Returns the pumps as they are stored in the config entry or, when some
    address cannot be used, the error to show and the addresses it is about.
    *kept* holds the pumps the entry already has, by address: they are not
    asked again, so one that is switched off does not block a change.
    """
    documents = await hass.async_add_executor_job(load_documents)
    taken = _configured_dids(hass, skip_entry_id)
    # All the new addresses are asked at once: one that stays silent takes a
    # few seconds to give up on.
    new_hosts = [host for host in hosts if host not in kept]
    answers = await asyncio.gather(*(async_identify(host) for host in new_hosts))
    infos = dict(zip(new_hosts, answers, strict=True))
    devices: list[dict[str, Any]] = []
    silent: list[str] = []
    unsupported: list[str] = []
    duplicates: list[str] = []
    for host in hosts:
        device = kept.get(host)
        if device is None:
            info = infos[host]
            if info is None:
                silent.append(host)
                continue
            product_key = info["product_key"]
            if product_key not in documents:
                _LOGGER.warning(
                    "The pump at %s is a product this integration has no "
                    "datapoint layout for (product key %s): please report it",
                    host,
                    product_key,
                )
                unsupported.append(host)
                continue
            device = {
                "host": host,
                # A pump that only answered over TCP did not tell its did:
                # its address stands for it.
                "did": info["did"] or f"lan-{host}",
                "product_key": product_key,
                "name": _pump_name(product_key, info["mac"], host),
                "mac": info["mac"],
            }
        if device["did"] in taken:
            duplicates.append(host)
            continue
        taken.add(device["did"])
        devices.append(device)
    for error, about in (
        ("cannot_identify", silent),
        ("unsupported_pump", unsupported),
        ("already_configured_device", duplicates),
    ):
        if about:
            return [], error, about
    return devices, None, []


def _local_title(devices: list[dict[str, Any]]) -> str:
    return "Local network: " + ", ".join(d["name"] for d in devices)


def _local_schema(hosts: str, interval: int) -> vol.Schema:
    """Return the vol.Schema for the local step."""
    return vol.Schema(
        {
            vol.Required(
                CONF_LOCAL_HOSTS, description={"suggested_value": hosts}
            ): TextSelector(TextSelectorConfig(type=TextSelectorType.TEXT)),
            vol.Required(CONF_SCAN_INTERVAL, default=interval): _interval_selector(),
        }
    )


def _default_region(hass_language: str) -> str:
    lang = hass_language.lower()
    if lang in LANGUAGE_TO_REGION:
        return LANGUAGE_TO_REGION[lang]
    return LANGUAGE_TO_REGION.get(lang.split("-")[0], DEFAULT_REGION)


def _log_devices(devices: list[dict]) -> None:
    if not devices:
        _LOGGER.info("[Aqua Medic] No devices found on this account.")
        return
    _LOGGER.info("[Aqua Medic] %d device(s) found:", len(devices))
    for d in devices:
        name = d.get("dev_alias") or d.get("product_name") or "Unknown"
        did = d.get("did", "?")
        pk = d.get("product_key", "?")
        # Three-state online: True/False/None (unknown for newly detected devices).
        raw_online = d.get("is_online")
        if raw_online is True:
            online = "ONLINE"
        elif raw_online is False:
            online = "OFFLINE"
        else:
            online = "UNKNOWN"
        _LOGGER.info("  • %-30s | did=%-24s | pk=%-32s | %s", name, did, pk, online)


def _interval_selector() -> NumberSelector:
    return NumberSelector(
        NumberSelectorConfig(
            min=MIN_SCAN_INTERVAL,
            max=MAX_SCAN_INTERVAL,
            step=5,
            unit_of_measurement="s",
            mode=NumberSelectorMode.BOX,
        )
    )


def _user_schema(default_region: str) -> vol.Schema:
    """Return the vol.Schema for the user step."""
    # Include "sim" only when the local flag file is present
    regions = {
        k: v for k, v in GIZWITS_REGIONS.items() if k != "sim" or _simulator_enabled()
    }
    region_options = [SelectOptionDict(value=k, label=v) for k, v in regions.items()]
    return vol.Schema(
        {
            vol.Required(CONF_USERNAME): TextSelector(
                TextSelectorConfig(type=TextSelectorType.EMAIL, autocomplete="email")
            ),
            vol.Required(CONF_PASSWORD): TextSelector(
                TextSelectorConfig(
                    type=TextSelectorType.PASSWORD,
                    autocomplete="current-password",
                )
            ),
            vol.Required(CONF_REGION, default=default_region): SelectSelector(
                SelectSelectorConfig(
                    options=region_options, mode=SelectSelectorMode.LIST
                )
            ),
            vol.Required(
                CONF_SCAN_INTERVAL, default=DEFAULT_SCAN_INTERVAL
            ): _interval_selector(),
        }
    )


class AquaMedicConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle the Aqua Medic config flow.

    Step 1 (user):    menu, with an account (cloud) or without (local)
    cloud:            username, password, region, scan_interval
    sim_host:         shown only when region == "sim"; collects the
                      simulator base URL (default: http://localhost:8080).
    local:            addresses of the pumps, scan_interval
    """

    VERSION = 1

    def __init__(self) -> None:
        self._user_input: dict[str, Any] = {}
        self._reauth_entry: ConfigEntry | None = None
        # Entry being reconfigured, when it was set up without an account.
        self._local_entry: ConfigEntry | None = None

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> config_entries.ConfigFlowResult:
        """Ask how the pumps are reached: through an account, or locally."""
        return self.async_show_menu(step_id="user", menu_options=["cloud", "local"])

    async def async_step_local(
        self, user_input: dict[str, Any] | None = None
    ) -> config_entries.ConfigFlowResult:
        """Pumps reached by their address alone, without an account."""
        entry = self._local_entry
        current: dict[str, Any] = dict(entry.data) if entry else {}
        known: list[dict[str, Any]] = current.get(CONF_LOCAL_DEVICES, [])
        hosts_text = ", ".join(d["host"] for d in known)
        interval = current.get(CONF_SCAN_INTERVAL, DEFAULT_SCAN_INTERVAL)
        errors: dict[str, str] = {}
        about: list[str] = []

        if user_input is not None:
            hosts_text = user_input.get(CONF_LOCAL_HOSTS, "")
            interval = int(user_input.get(CONF_SCAN_INTERVAL, DEFAULT_SCAN_INTERVAL))
            hosts = parse_local_hosts(hosts_text)
            if hosts is None:
                errors[CONF_LOCAL_HOSTS] = "invalid_host"
            elif not hosts:
                errors[CONF_LOCAL_HOSTS] = "no_host"
            else:
                devices, error, about = await async_local_devices(
                    self.hass,
                    hosts,
                    {d["host"]: d for d in known},
                    entry.entry_id if entry else None,
                )
                if error is not None:
                    errors[CONF_LOCAL_HOSTS] = error
                else:
                    data = {CONF_LOCAL_DEVICES: devices, CONF_SCAN_INTERVAL: interval}
                    title = _local_title(devices)
                    if entry is None:
                        return self.async_create_entry(title=title, data=data)
                    # The title follows the pumps, unless the user chose one.
                    if entry.title != _local_title(known):
                        title = entry.title
                    self.hass.config_entries.async_update_entry(
                        entry, data=data, title=title
                    )
                    await self.hass.config_entries.async_reload(entry.entry_id)
                    return self.async_abort(reason="reconfigure_successful")

        return self.async_show_form(
            step_id="local",
            data_schema=_local_schema(hosts_text, interval),
            errors=errors,
            description_placeholders={"hosts": ", ".join(about)},
        )

    async def async_step_cloud(
        self, user_input: dict[str, Any] | None = None
    ) -> config_entries.ConfigFlowResult:
        """Sign in to the Aqua Medic account."""
        errors: dict[str, str] = {}

        ha_lang = self.hass.config.language or "en"
        default_region = _default_region(ha_lang)

        if user_input is not None:
            self._user_input = {
                CONF_USERNAME: user_input[CONF_USERNAME].strip(),
                CONF_PASSWORD: user_input[CONF_PASSWORD],
                CONF_REGION: user_input[CONF_REGION],
                CONF_SCAN_INTERVAL: int(
                    user_input.get(CONF_SCAN_INTERVAL, DEFAULT_SCAN_INTERVAL)
                ),
            }
            # Simulator region → ask for host before connecting
            if self._user_input[CONF_REGION] == "sim":
                return await self.async_step_sim_host()

            return await self._async_try_connect(errors)

        return self.async_show_form(
            step_id="cloud",
            data_schema=_user_schema(default_region),
            errors=errors,
        )

    async def async_step_sim_host(
        self, user_input: dict[str, Any] | None = None
    ) -> config_entries.ConfigFlowResult:
        """Step 2 — collect simulator host URL (sim region only).

        Only reachable when the local .simulator_enabled flag file
        exists alongside this module.
        """
        if not _simulator_enabled():
            return self.async_abort(reason="simulator_disabled")
        errors: dict[str, str] = {}

        if user_input is not None:
            self._user_input[CONF_SIM_HOST] = user_input[CONF_SIM_HOST].rstrip("/")
            return await self._async_try_connect(errors)

        schema = vol.Schema(
            {
                vol.Required(CONF_SIM_HOST, default=SIM_DEFAULT_HOST): TextSelector(
                    TextSelectorConfig(type=TextSelectorType.URL)
                ),
            }
        )
        return self.async_show_form(
            step_id="sim_host",
            data_schema=schema,
            errors=errors,
        )

    async def _async_try_connect(
        self, errors: dict[str, str]
    ) -> config_entries.ConfigFlowResult:
        """Attempt authentication and, on success, create the config entry."""
        inp = self._user_input
        username = inp[CONF_USERNAME]
        password = inp[CONF_PASSWORD]
        region = inp[CONF_REGION]
        interval = inp[CONF_SCAN_INTERVAL]
        sim_host = inp.get(CONF_SIM_HOST)

        session = async_get_clientsession(self.hass)
        ha_lang = self.hass.config.language or "en"
        client = AquaMedicClient(
            session,
            username,
            password,
            region,
            sim_host=sim_host,
            lang=ha_lang,
        )

        try:
            await client.authenticate()
            devices = await client.get_devices()
            _log_devices(devices)
        except AquaMedicAuthError:
            errors["base"] = "invalid_auth"
        except AquaMedicConnectionError:
            errors["base"] = "cannot_connect"
        except Exception:
            _LOGGER.exception("Unexpected error during Aqua Medic setup")
            errors["base"] = "unknown"

        if errors:
            # Return to the right step on error
            if region == "sim":
                schema = vol.Schema(
                    {
                        vol.Required(
                            CONF_SIM_HOST, default=sim_host or SIM_DEFAULT_HOST
                        ): TextSelector(TextSelectorConfig(type=TextSelectorType.URL)),
                    }
                )
                return self.async_show_form(
                    step_id="sim_host",
                    data_schema=schema,
                    errors=errors,
                )
            ha_lang = self.hass.config.language or "en"
            return self.async_show_form(
                step_id="cloud",
                data_schema=_user_schema(_default_region(ha_lang)),
                errors=errors,
            )

        unique_id = (
            f"{region}_{sim_host}_{username}"
            if region == "sim"
            else f"{region}_{username}"
        )
        await self.async_set_unique_id(unique_id)
        self._abort_if_unique_id_configured()

        entry_data: dict[str, Any] = {
            CONF_USERNAME: username,
            CONF_PASSWORD: password,
            CONF_REGION: region,
            CONF_SCAN_INTERVAL: interval,
        }
        if region == "sim" and sim_host:
            entry_data[CONF_SIM_HOST] = sim_host

        # Persist AEP tokens so the next HA startup can restore the session
        # without a full re-login (avoids unnecessary network round-trips).
        if isinstance(client.refresh_token, str) and client.refresh_token:
            entry_data[CONF_REFRESH_TOKEN] = client.refresh_token
            if isinstance(client.access_token, str) and client.access_token:
                entry_data[CONF_ACCESS_TOKEN] = client.access_token
            if client.token_created_at is not None:
                entry_data[CONF_TOKEN_CREATED_AT] = client.token_created_at
            if client.token_expired_at is not None:
                entry_data[CONF_TOKEN_EXPIRED_AT] = client.token_expired_at
        if isinstance(client.api_mode, str):
            entry_data[CONF_API_MODE] = client.api_mode
        if isinstance(client.device_list_api, str):
            entry_data[CONF_DEVICE_LIST_API] = client.device_list_api

        title = f"{username} (simulator)" if region == "sim" else username
        return self.async_create_entry(title=title, data=entry_data)

    # ── Re-authentication flow ────────────────────────────────────────────────

    async def async_step_reauth(
        self, entry_data: dict[str, Any]
    ) -> config_entries.ConfigFlowResult:
        """Triggered by HA when stored credentials are no longer valid."""
        # context["entry_id"] is optional in ConfigFlowContext — use .get()
        entry_id = self.context.get("entry_id") or ""
        self._reauth_entry = self.hass.config_entries.async_get_entry(entry_id)
        if self._reauth_entry is None:
            return self.async_abort(reason="entry_not_found")
        return await self.async_step_reauth_confirm()

    async def async_step_reauth_confirm(
        self, user_input: dict[str, Any] | None = None
    ) -> config_entries.ConfigFlowResult:
        """Show re-auth form; on success, update the config entry and reload."""
        errors: dict[str, str] = {}
        # _reauth_entry is guaranteed non-None — async_step_reauth aborts before
        # calling this method when the entry is not found.
        entry = self._reauth_entry
        assert entry is not None
        current_username = entry.data.get(CONF_USERNAME, "")

        if user_input is not None:
            username = user_input[CONF_USERNAME].strip()
            password = user_input[CONF_PASSWORD]
            region = entry.data[CONF_REGION]
            sim_host = entry.data.get(CONF_SIM_HOST)

            session = async_get_clientsession(self.hass)
            ha_lang = self.hass.config.language or "en"
            client = AquaMedicClient(
                session,
                username,
                password,
                region,
                sim_host=sim_host,
                lang=ha_lang,
            )
            try:
                await client.authenticate()
            except AquaMedicAuthError:
                errors["base"] = "invalid_auth"
            except AquaMedicConnectionError:
                errors["base"] = "cannot_connect"
            except Exception:
                _LOGGER.exception("Unexpected error during re-authentication")
                errors["base"] = "unknown"

            if not errors:
                new_data: dict[str, Any] = {
                    **entry.data,
                    CONF_USERNAME: username,
                    CONF_PASSWORD: password,
                }
                # Refresh tokens from the new login.
                if isinstance(client.refresh_token, str) and client.refresh_token:
                    new_data[CONF_REFRESH_TOKEN] = client.refresh_token
                    if isinstance(client.access_token, str) and client.access_token:
                        new_data[CONF_ACCESS_TOKEN] = client.access_token
                    if client.token_created_at is not None:
                        new_data[CONF_TOKEN_CREATED_AT] = client.token_created_at
                    if client.token_expired_at is not None:
                        new_data[CONF_TOKEN_EXPIRED_AT] = client.token_expired_at
                if isinstance(client.api_mode, str):
                    new_data[CONF_API_MODE] = client.api_mode
                if isinstance(client.device_list_api, str):
                    new_data[CONF_DEVICE_LIST_API] = client.device_list_api

                # entry is non-None here (guarded above)
                self.hass.config_entries.async_update_entry(entry, data=new_data)  # type: ignore[arg-type]
                await self.hass.config_entries.async_reload(entry.entry_id)  # type: ignore[union-attr]
                return self.async_abort(reason="reauth_successful")

        schema = vol.Schema(
            {
                vol.Required(CONF_USERNAME, default=current_username): TextSelector(
                    TextSelectorConfig(
                        type=TextSelectorType.EMAIL, autocomplete="email"
                    )
                ),
                vol.Required(CONF_PASSWORD): TextSelector(
                    TextSelectorConfig(
                        type=TextSelectorType.PASSWORD,
                        autocomplete="current-password",
                    )
                ),
            }
        )
        return self.async_show_form(
            step_id="reauth_confirm",
            data_schema=schema,
            errors=errors,
            description_placeholders={"username": current_username},
        )

    # ── Reconfigure flow (manual credential + interval update) ────────────────

    async def async_step_reconfigure(
        self, user_input: dict[str, Any] | None = None
    ) -> config_entries.ConfigFlowResult:
        """Allow the user to update credentials and scan interval in place."""
        entry_id = self.context.get("entry_id") or ""
        entry = self.hass.config_entries.async_get_entry(entry_id)
        if entry is None:
            return self.async_abort(reason="entry_not_found")
        if CONF_LOCAL_DEVICES in entry.data:
            # No account to update: what changes is the list of addresses.
            self._local_entry = entry
            return await self.async_step_local()
        errors: dict[str, str] = {}
        current = entry.data
        region = current.get(CONF_REGION, "eu")
        sim_host = current.get(CONF_SIM_HOST)

        if user_input is not None:
            username = user_input[CONF_USERNAME].strip()
            password = user_input[CONF_PASSWORD]
            interval = int(user_input.get(CONF_SCAN_INTERVAL, DEFAULT_SCAN_INTERVAL))

            session = async_get_clientsession(self.hass)
            ha_lang = self.hass.config.language or "en"
            client = AquaMedicClient(
                session,
                username,
                password,
                region,
                sim_host=sim_host,
                lang=ha_lang,
            )
            try:
                await client.authenticate()
            except AquaMedicAuthError:
                errors["base"] = "invalid_auth"
            except AquaMedicConnectionError:
                errors["base"] = "cannot_connect"
            except Exception:
                _LOGGER.exception("Unexpected error during reconfiguration")
                errors["base"] = "unknown"

            if not errors:
                new_data = {
                    **current,
                    CONF_USERNAME: username,
                    CONF_PASSWORD: password,
                    CONF_SCAN_INTERVAL: interval,
                }
                if isinstance(client.refresh_token, str) and client.refresh_token:
                    new_data[CONF_REFRESH_TOKEN] = client.refresh_token
                    if isinstance(client.access_token, str) and client.access_token:
                        new_data[CONF_ACCESS_TOKEN] = client.access_token
                    if client.token_created_at is not None:
                        new_data[CONF_TOKEN_CREATED_AT] = client.token_created_at
                    if client.token_expired_at is not None:
                        new_data[CONF_TOKEN_EXPIRED_AT] = client.token_expired_at
                if isinstance(client.api_mode, str):
                    new_data[CONF_API_MODE] = client.api_mode
                if isinstance(client.device_list_api, str):
                    new_data[CONF_DEVICE_LIST_API] = client.device_list_api

                # entry is non-None here (guarded at function start)
                self.hass.config_entries.async_update_entry(entry, data=new_data)
                await self.hass.config_entries.async_reload(entry.entry_id)
                return self.async_abort(reason="reconfigure_successful")

        schema = vol.Schema(
            {
                vol.Required(
                    CONF_USERNAME,
                    default=current.get(CONF_USERNAME, ""),
                ): TextSelector(
                    TextSelectorConfig(
                        type=TextSelectorType.EMAIL, autocomplete="email"
                    )
                ),
                vol.Required(CONF_PASSWORD): TextSelector(
                    TextSelectorConfig(
                        type=TextSelectorType.PASSWORD,
                        autocomplete="current-password",
                    )
                ),
                vol.Required(
                    CONF_SCAN_INTERVAL,
                    default=current.get(CONF_SCAN_INTERVAL, DEFAULT_SCAN_INTERVAL),
                ): _interval_selector(),
            }
        )
        return self.async_show_form(
            step_id="reconfigure",
            data_schema=schema,
            errors=errors,
            description_placeholders={"region": region},
        )

    @staticmethod
    @callback
    def async_get_options_flow(config_entry: ConfigEntry) -> config_entries.OptionsFlow:
        return AquaMedicOptionsFlow(config_entry)


class AquaMedicOptionsFlow(config_entries.OptionsFlow):
    """Handle Aqua Medic options: refresh interval and local network access."""

    def __init__(self, config_entry: ConfigEntry) -> None:
        self._config_entry = config_entry

    async def async_step_init(
        self, user_input: dict[str, Any] | None = None
    ) -> config_entries.ConfigFlowResult:
        errors: dict[str, str] = {}
        # An entry set up without an account only has its interval here: its
        # addresses are what it is made of, and are changed by reconfiguring.
        local_only = CONF_LOCAL_DEVICES in self._config_entry.data
        current_hosts = ", ".join(self._config_entry.data.get(CONF_LOCAL_HOSTS, []))
        if user_input is not None:
            hosts = (
                []
                if local_only
                else parse_local_hosts(user_input.get(CONF_LOCAL_HOSTS, ""))
            )
            if hosts is None:
                errors[CONF_LOCAL_HOSTS] = "invalid_host"
                current_hosts = user_input.get(CONF_LOCAL_HOSTS, "")
            else:
                new_data = dict(self._config_entry.data)
                new_data[CONF_SCAN_INTERVAL] = int(user_input[CONF_SCAN_INTERVAL])
                if not local_only:
                    new_data[CONF_LOCAL_HOSTS] = hosts
                self.hass.config_entries.async_update_entry(
                    self._config_entry, data=new_data
                )
                self.hass.config_entries.async_schedule_reload(
                    self._config_entry.entry_id
                )
                return self.async_create_entry(data=new_data)

        current_interval = self._config_entry.data.get(
            CONF_SCAN_INTERVAL, DEFAULT_SCAN_INTERVAL
        )

        fields: dict[Any, Any] = {
            vol.Required(
                CONF_SCAN_INTERVAL, default=current_interval
            ): _interval_selector(),
        }
        if not local_only:
            fields[vol.Optional(CONF_LOCAL_HOSTS, default=current_hosts)] = (
                TextSelector(TextSelectorConfig(type=TextSelectorType.TEXT))
            )
        return self.async_show_form(
            step_id="init", data_schema=vol.Schema(fields), errors=errors
        )
