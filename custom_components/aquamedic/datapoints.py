"""Datapoint layouts shipped with the integration.

With an Aqua Medic account the layout of a pump is asked to the cloud. A pump
set up by its address alone has nobody to ask, so the layout of every known
product comes with the integration, in ``data/local_datapoints.json`` (built
by ``scripts/gen_local_datapoints.py`` from the documents of real pumps).

This module has no dependency on Home Assistant.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

_DATA_FILE = Path(__file__).with_name("data") / "local_datapoints.json"


def _document(product_key: str, entry: dict[str, Any]) -> dict[str, Any]:
    """A layout of the file as a datapoint document of the cloud.

    Only the fields LocalSchema reads are there. A row of the file is
    ``[name, type, data_type, unit, byte_offset, bit_offset, len]`` and the id
    of a datapoint is its rank.
    """
    attrs = [
        {
            "name": name,
            "id": index,
            "type": kind,
            "data_type": data_type,
            "position": {
                "unit": unit,
                "byte_offset": byte_offset,
                "bit_offset": bit_offset,
                "len": length,
            },
        }
        for index, (
            name,
            kind,
            data_type,
            unit,
            byte_offset,
            bit_offset,
            length,
        ) in enumerate(entry["datapoints"])
    ]
    return {
        "name": entry["name"],
        "product_key": product_key,
        "entities": [{"attrs": attrs}],
    }


def load_documents(path: Path = _DATA_FILE) -> dict[str, dict[str, Any]]:
    """Datapoint document of every known product, by product key.

    Reads a file: call it from the executor.
    """
    raw = json.loads(path.read_text(encoding="utf-8"))
    return {
        product_key: _document(product_key, entry) for product_key, entry in raw.items()
    }
