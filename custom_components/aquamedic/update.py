"""Update platform for Aqua Medic: the supplements catalog of the dosing pumps."""

from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .catalog_runtime import catalog_entities
from .const import DOMAIN


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Installed and latest release of the catalog, on the entry hosting it."""
    async_add_entities(catalog_entities(hass, entry, DOMAIN, "update"))  # type: ignore[arg-type]
