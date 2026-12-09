#!/usr/bin/env python3
"""Copy the dose regulation shared with ha-reefbeat-component.

The assisted dosing of the Reefdoser EVO uses the same computation as the
ReefDose: ``regulation_core.py`` (consumption, suspect results, proposal,
tests recorded in reeftank) and ``catalog_tables.py`` (parameters and water
tests of the catalog), with the built-in snapshots of those two catalog
sections. Their canonical copies are in ha-reefbeat-component; run from this
repository, with ha-reefbeat-component checked out next to it:

    python3 scripts/sync_regulation_core.py          # copy
    python3 scripts/sync_regulation_core.py --check  # fail if a copy differs
"""

from __future__ import annotations

import filecmp
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "custom_components" / "aquamedic"
SOURCE = ROOT.parent / "ha-reefbeat-component" / "custom_components" / "redsea"
FILES = ("regulation_core.py", "catalog_tables.py")
FOLDERS = ("catalog_builtin_parameters", "catalog_builtin_water_tests")
# Their tests, the module path made ours
TESTS = ("test_regulation_core.py", "test_catalog_tables_unit.py")
SOURCE_TESTS = SOURCE.parents[1] / "tests"
TARGET_TESTS = ROOT / "tests"


def header(name: str, folder: str = "custom_components/redsea") -> str:
    return (
        f"# Generated from ha-reefbeat-component/{folder}/{name} "
        "by scripts/sync_regulation_core.py: do not edit this copy.\n"
    )


def _test_copy(name: str) -> str:
    text = (SOURCE_TESTS / name).read_text(encoding="utf-8")
    return header(name, "tests") + text.replace(
        "custom_components.redsea", "custom_components.aquamedic"
    )


def _same_tree(a: Path, b: Path) -> bool:
    compared = filecmp.dircmp(a, b)
    if compared.left_only or compared.right_only or compared.diff_files:
        return False
    return all(_same_tree(a / d, b / d) for d in compared.common_dirs)


def main(argv: list[str]) -> int:
    check = "--check" in argv
    if not SOURCE.is_dir():
        print(f"{SOURCE} not checked out")
        return 1
    status = 0
    for name in FILES:
        wanted = header(name) + (SOURCE / name).read_text(encoding="utf-8")
        target = TARGET / name
        if target.is_file() and target.read_text(encoding="utf-8") == wanted:
            continue
        if check:
            print(f"out of date: {target}")
            status = 1
            continue
        target.write_text(wanted, encoding="utf-8")
        print(f"written {target}")
    for name in TESTS:
        wanted = _test_copy(name)
        target = TARGET_TESTS / name
        if target.is_file() and target.read_text(encoding="utf-8") == wanted:
            continue
        if check:
            print(f"out of date: {target}")
            status = 1
            continue
        target.write_text(wanted, encoding="utf-8")
        print(f"written {target}")
    for name in FOLDERS:
        target = TARGET / name
        if target.is_dir() and _same_tree(SOURCE / name, target):
            continue
        if check:
            print(f"out of date: {target}")
            status = 1
            continue
        shutil.rmtree(target, ignore_errors=True)
        shutil.copytree(SOURCE / name, target)
        print(f"written {target}")
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
