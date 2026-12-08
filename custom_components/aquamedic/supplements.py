"""Supplements of the Reefdoser EVO heads, from reeftech-catalog.

The pump knows nothing of what it doses: the supplement of a channel is a
choice kept by the integration (see doser_stock.py). The list comes from the
supplements section of reeftech-catalog, the one the redsea integration reads
for the ReefDose. catalog_runtime.py keeps it up to date (downloaded releases
merged with the built-in snapshot `catalog_builtin/` and the user folders)
and serves it, visuals included, on the websocket (`aquamedic/catalog`), so
the card can draw the bottles without the redsea integration.

A supplement is described to the card in the same shape as the redsea
`supplement` attribute, so the ReefDose head of the card draws it unchanged.
"""

from __future__ import annotations

from typing import Any, Final

from homeassistant.core import HomeAssistant

from .catalog_pack import Layer, build_view
from .catalog_runtime import BUILTIN_DIR, CatalogSpec, get_updater
from .const import DOMAIN

CATALOG: Final = CatalogSpec(DOMAIN, "supplements", "Aqua Medic supplements catalog")

# Option of the supplement select when no supplement is set
NO_SUPPLEMENT: Final[str] = "none"
# uid the card reads as "no supplement" (the redsea one for an empty head)
NO_SUPPLEMENT_UID: Final[str] = "null"

# Kinds a single head cannot dose: a bundle spreads over several ReefDose
# heads in a ratio only the ReefDose firmware applies.
_LEFT_OUT_KINDS: Final[frozenset[str]] = frozenset({"bundle"})

# Built-in snapshot, read once when the integration is imported (Home
# Assistant imports custom integrations in its executor): used until the
# catalog is loaded.
_BUILTIN_VIEW: Final[dict[str, Any]] = build_view(
    [Layer("builtin", BUILTIN_DIR, f"/{DOMAIN}_catalog/builtin", "builtin")],
    "supplements",
)


def _catalog_items(hass: HomeAssistant | None) -> dict[str, dict[str, Any]]:
    """Catalog entries by catalog id (loaded catalog, else built-in snapshot)."""
    updater = get_updater(hass, DOMAIN) if hass is not None else None
    items = updater.view.get("items") if updater is not None else None
    return items or _BUILTIN_VIEW.get("items", {})


def _entry(catalog_id: str, data: dict[str, Any]) -> dict[str, Any]:
    """A catalog entry in the shape of the redsea `supplement` attribute."""
    return {
        "uid": data.get("uid", catalog_id),
        "name": data.get("name"),
        "display_name": data.get("display_name"),
        "short_name": data.get("short_name"),
        "brand_name": data.get("brand"),
        "made_by_redsea": bool(data.get("made_by_redsea", False)),
        "fullname": data.get("fullname") or catalog_id,
        "sizes": list(data.get("sizes") or []),
        "is_name_editable": False,
    }


def supplements(hass: HomeAssistant | None) -> list[dict[str, Any]]:
    """Every supplement a head can dose, sorted by full name."""
    items = _catalog_items(hass)
    entries = [
        _entry(catalog_id, data)
        for catalog_id, data in items.items()
        if data.get("kind") not in _LEFT_OUT_KINDS
    ]
    return sorted(entries, key=lambda e: e["fullname"])


def supplement_by_uid(
    hass: HomeAssistant | None, uid: str | None
) -> dict[str, Any] | None:
    """The supplement of a uid, or None."""
    if not uid:
        return None
    return next((s for s in supplements(hass) if s["uid"] == uid), None)


def supplement_by_fullname(
    hass: HomeAssistant | None, fullname: str
) -> dict[str, Any] | None:
    """The supplement of a full name (the option of the select), or None."""
    return next((s for s in supplements(hass) if s["fullname"] == fullname), None)


def empty_supplement() -> dict[str, Any]:
    """What the card is given for a head without supplement."""
    return {
        "uid": NO_SUPPLEMENT_UID,
        "name": None,
        "display_name": None,
        "short_name": None,
        "brand_name": None,
        "made_by_redsea": False,
        "fullname": None,
        "sizes": [],
        "is_name_editable": False,
    }


def unknown_supplement(uid: str) -> dict[str, Any]:
    """A supplement set on a head that the catalog no longer lists.

    Kept as is rather than dropped: a catalog release removing an entry must
    not empty the heads using it. The card draws the generic bottle.
    """
    return {**empty_supplement(), "uid": uid, "name": uid, "fullname": uid}
