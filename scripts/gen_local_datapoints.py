#!/usr/bin/env python3
"""Build the datapoint layouts shipped with the integration.

A pump set up by its address alone (no Aqua Medic account) has no cloud to ask
for its datapoint document, so the integration carries the layout of every
known product: custom_components/aquamedic/data/local_datapoints.json. That
file is built here from the documents kept in scripts/devices_datapoints/, so
both always tell the same thing.

Only what the local protocol needs is kept, one datapoint per line, in the
order of their ids:

    [name, type, data_type, unit, byte_offset, bit_offset, len]

Usage:
    python3 scripts/gen_local_datapoints.py           # rewrite the file
    python3 scripts/gen_local_datapoints.py --check   # fail if it is out of date
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import sys
from typing import Any

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAPTURES = os.path.join(ROOT, "scripts", "devices_datapoints", "*.json")
TARGET = os.path.join(
    ROOT, "custom_components", "aquamedic", "data", "local_datapoints.json"
)


def _rows(document: dict[str, Any], source: str) -> list[list[Any]]:
    """One row per datapoint of *document*, in the order of the ids."""
    rows = []
    for index, attr in enumerate(document["entities"][0]["attrs"]):
        if attr["id"] != index:
            raise ValueError(f"{source}: datapoint ids are not 0, 1, 2…")
        pos = attr["position"]
        rows.append(
            [
                attr["name"],
                attr["type"],
                attr["data_type"],
                pos["unit"],
                pos["byte_offset"],
                pos["bit_offset"],
                pos["len"],
            ]
        )
    return rows


def build(pattern: str = CAPTURES) -> dict[str, dict[str, Any]]:
    """Layout of every product found in the capture directory."""
    products: dict[str, dict[str, Any]] = {}
    for path in sorted(glob.glob(pattern)):
        with open(path, encoding="utf-8") as handle:
            document = json.load(handle)["datapoints"]
        source = os.path.basename(path)
        entry = {"name": document["name"], "datapoints": _rows(document, source)}
        known = products.setdefault(document["product_key"], entry)
        if known != entry:
            raise ValueError(f"{source}: differs from another capture of its product")
    return dict(sorted(products.items()))


def render(products: dict[str, dict[str, Any]]) -> str:
    """JSON text, one datapoint per line (the way prettier leaves it)."""
    blocks = []
    for product_key, entry in products.items():
        rows = ",\n".join(
            "      " + json.dumps(row, ensure_ascii=False)
            for row in entry["datapoints"]
        )
        name = json.dumps(entry["name"], ensure_ascii=False)
        blocks.append(
            f'  "{product_key}": {{\n'
            f'    "name": {name},\n'
            f'    "datapoints": [\n{rows}\n    ]\n'
            "  }"
        )
    return "{\n" + ",\n".join(blocks) + "\n}\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Build the datapoint layouts shipped with the integration."
    )
    parser.add_argument(
        "--check", action="store_true", help="fail if the file is out of date"
    )
    args = parser.parse_args(argv)
    products = build()
    if args.check:
        try:
            with open(TARGET, encoding="utf-8") as handle:
                current = json.load(handle)
        except (OSError, ValueError):
            current = None
        if current != products:
            print(f"{TARGET} is out of date: run scripts/gen_local_datapoints.py")
            return 1
        print(f"{TARGET} is up to date ({len(products)} products)")
        return 0
    with open(TARGET, "w", encoding="utf-8") as handle:
        handle.write(render(products))
    print(f"{TARGET} written ({len(products)} products)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
