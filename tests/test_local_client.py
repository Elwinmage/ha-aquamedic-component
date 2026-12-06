"""Tests for local_client.py and datapoints.py: what stands for the cloud."""

from __future__ import annotations

import importlib.util
import json
import pathlib
import sys
from typing import Any

import pytest

from custom_components.aquamedic.client import AquaMedicConnectionError
from custom_components.aquamedic.const import (
    DC_RUNNER_SERIES_PRODUCT_KEY,
    REEFDOSER_EVO3_PRODUCT_KEY,
    REEFDOSER_EVO5_PRODUCT_KEY,
    SMARTDRIFT_PRODUCT_KEY,
)
from custom_components.aquamedic.datapoints import load_documents
from custom_components.aquamedic.local import LocalSchema
from custom_components.aquamedic.local_client import LocalOnlyClient

ROOT = pathlib.Path(__file__).parent.parent
CAPTURES = sorted((ROOT / "scripts" / "devices_datapoints").glob("*.json"))
RUNNER = {
    "host": "10.0.0.5",
    "did": "runner-did",
    "product_key": DC_RUNNER_SERIES_PRODUCT_KEY,
    "name": "DC Runner 032A44",
    "mac": "aa:bb:cc:03:2a:44",
}


def _generator() -> Any:
    """scripts/gen_local_datapoints.py, which builds the shipped layouts."""
    path = ROOT / "scripts" / "gen_local_datapoints.py"
    spec = importlib.util.spec_from_file_location("gen_local_datapoints", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


gen = _generator()


@pytest.fixture(scope="module")
def documents() -> dict[str, dict[str, Any]]:
    return load_documents()


# ── Layouts shipped with the integration ──────────────────────────────────────


def test_every_known_product_has_its_layout(documents):
    assert set(documents) == {
        SMARTDRIFT_PRODUCT_KEY,
        DC_RUNNER_SERIES_PRODUCT_KEY,
        REEFDOSER_EVO3_PRODUCT_KEY,
        REEFDOSER_EVO5_PRODUCT_KEY,
    }
    assert documents[DC_RUNNER_SERIES_PRODUCT_KEY]["name"] == "DC_Runner"
    assert documents[SMARTDRIFT_PRODUCT_KEY]["product_key"] == SMARTDRIFT_PRODUCT_KEY


@pytest.mark.parametrize("capture", CAPTURES, ids=lambda path: path.name[:24])
def test_a_shipped_layout_reads_like_the_document_of_the_pump(documents, capture):
    full = json.loads(capture.read_text(encoding="utf-8"))["datapoints"]
    cloud = LocalSchema(full)
    shipped = LocalSchema(documents[full["product_key"]])
    assert (shipped.length, shipped.write_length, shipped.flag_bytes) == (
        cloud.length,
        cloud.write_length,
        cloud.flag_bytes,
    )
    assert shipped.writable == cloud.writable
    status = bytes(i % 256 for i in range(cloud.length))
    assert shipped.decode(status) == cloud.decode(status)
    changes = {name: 1 for name in ("SwitchON", "switch") if name in cloud.by_name}
    assert shipped.encode_write(status, changes) == cloud.encode_write(status, changes)


def test_the_shipped_file_is_the_one_the_generator_writes():
    """Run scripts/gen_local_datapoints.py after changing a capture."""
    products = gen.build()
    assert json.loads(pathlib.Path(gen.TARGET).read_text(encoding="utf-8")) == products
    assert pathlib.Path(gen.TARGET).read_text(encoding="utf-8") == gen.render(products)
    assert gen.main(["--check"]) == 0


def test_the_generator_tells_when_the_file_is_out_of_date(tmp_path, monkeypatch):
    target = tmp_path / "local_datapoints.json"
    monkeypatch.setattr(gen, "TARGET", str(target))
    assert gen.main(["--check"]) == 1  # no file yet
    assert gen.main([]) == 0
    assert gen.main(["--check"]) == 0
    assert load_documents(target).keys() == load_documents().keys()
    target.write_text("{}", encoding="utf-8")
    assert gen.main(["--check"]) == 1


def test_the_generator_refuses_captures_it_cannot_trust(tmp_path):
    source = json.loads(CAPTURES[0].read_text(encoding="utf-8"))
    # Two captures of one product that do not agree.
    (tmp_path / "a.json").write_text(json.dumps(source), encoding="utf-8")
    other = json.loads(json.dumps(source))
    other["datapoints"]["entities"][0]["attrs"][0]["name"] = "Renamed"
    (tmp_path / "b.json").write_text(json.dumps(other), encoding="utf-8")
    with pytest.raises(ValueError, match="differs from another capture"):
        gen.build(str(tmp_path / "*.json"))
    # Datapoint ids that are not their rank.
    (tmp_path / "b.json").unlink()
    source["datapoints"]["entities"][0]["attrs"][1]["id"] = 7
    (tmp_path / "a.json").write_text(json.dumps(source), encoding="utf-8")
    with pytest.raises(ValueError, match="ids are not"):
        gen.build(str(tmp_path / "*.json"))


# ── The client that has no cloud behind it ────────────────────────────────────


async def test_the_pumps_are_the_ones_of_the_entry(documents):
    client = LocalOnlyClient([RUNNER], documents)
    devices = await client.get_devices()
    assert devices == [
        {
            "did": "runner-did",
            "product_key": DC_RUNNER_SERIES_PRODUCT_KEY,
            "dev_alias": "DC Runner 032A44",
            "product_name": "DC_Runner",
            "is_online": False,
            "local_host": "10.0.0.5",
        }
    ]
    # A caller changing its copy does not change the next answer.
    devices[0]["is_online"] = True
    assert (await client.get_devices())[0]["is_online"] is False


async def test_a_pump_without_a_name_or_a_known_product_is_listed_all_the_same(
    documents,
):
    client = LocalOnlyClient(
        [{"host": "10.0.0.9", "did": "x", "product_key": "f" * 32}], documents
    )
    (device,) = await client.get_devices()
    assert device["dev_alias"] is None
    assert device["product_name"] is None


async def test_nothing_is_known_of_a_pump_but_what_it_reports(documents):
    assert (
        await LocalOnlyClient([RUNNER], documents).get_device_data("runner-did") == {}
    )


async def test_layouts_come_from_the_integration(documents):
    client = LocalOnlyClient([RUNNER], documents)
    document = await client.get_datapoints(DC_RUNNER_SERIES_PRODUCT_KEY)
    assert LocalSchema(document).length == 302
    with pytest.raises(AquaMedicConnectionError, match="no datapoint layout"):
        await client.get_datapoints("f" * 32)


async def test_a_command_has_nowhere_else_to_go(documents):
    client = LocalOnlyClient([RUNNER], documents)
    with pytest.raises(AquaMedicConnectionError, match="Flow, Mode cannot be sent"):
        await client.control_device("runner-did", {"Mode": 1, "Flow": 2})
