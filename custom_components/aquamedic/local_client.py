"""Stand-in for the cloud client when the pumps are set up by their address.

Without an Aqua Medic account there is no cloud to list the pumps, to serve
their datapoint layout or to relay a command: the pumps are the ones stored in
the config entry, their layout comes with the integration (see datapoints.py)
and everything is read from and sent to the pump itself by the coordinator.

The coordinator asks a client for four things only, the four calls below. This
module has no dependency on Home Assistant.
"""

from __future__ import annotations

from typing import Any

from .client import AquaMedicConnectionError


class LocalOnlyClient:
    """The pumps of a config entry that has no account behind it."""

    def __init__(
        self, devices: list[dict[str, Any]], documents: dict[str, dict[str, Any]]
    ) -> None:
        self._documents = documents
        self._devices = [
            {
                "did": device["did"],
                "product_key": device["product_key"],
                "dev_alias": device.get("name"),
                "product_name": documents.get(device["product_key"], {}).get("name"),
                # Offline until the pump itself has been read.
                "is_online": False,
                # Where the coordinator reaches the pump.
                "local_host": device["host"],
            }
            for device in devices
        ]

    async def get_devices(self) -> list[dict[str, Any]]:
        """The pumps of the entry, as the cloud lists the ones of an account."""
        return [dict(device) for device in self._devices]

    async def get_device_data(self, did: str) -> dict[str, Any]:
        """Nothing: the values are the ones the pump reports itself."""
        return {}

    async def get_datapoints(self, product_key: str) -> dict[str, Any]:
        """Datapoint layout of a product, from the ones the integration ships."""
        try:
            return self._documents[product_key]
        except KeyError:
            raise AquaMedicConnectionError(
                f"no datapoint layout for product {product_key}"
            ) from None

    async def control_device(self, did: str, attrs: dict[str, Any]) -> None:
        """Refuse: a command the pump did not take has nowhere else to go."""
        raise AquaMedicConnectionError(
            f"{', '.join(sorted(attrs))} cannot be sent to {did}: the pump is "
            "not reachable on the local network, or does not have this control"
        )
