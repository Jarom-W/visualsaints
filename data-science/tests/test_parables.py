from copy import deepcopy
from xml.etree import ElementTree

import pytest
from jsonschema import ValidationError
from PIL import Image

from pipelines.parables import ID, ROOT, export, read_json, validate_outline


@pytest.fixture
def inputs():
    return (
        read_json(ROOT / f"data/processed/{ID}.json"),
        read_json(ROOT / "data/sources/registry.json"),
    )


def test_reject_unknown_source(inputs):
    outline, registry = inputs
    outline["sourceId"] = "missing"
    with pytest.raises(ValueError, match="verified registry entry"):
        validate_outline(outline, registry)


def test_reject_candidate_source(inputs):
    outline, registry = inputs
    outline["sourceId"] = "byu-scripture-citation-index"
    with pytest.raises(ValueError, match="verified registry entry"):
        validate_outline(outline, registry)


def test_validate_revision(inputs):
    outline, registry = inputs
    for field, value in (("startVerse", 3), ("endVerse", 7), ("sequence", 1)):
        invalid = deepcopy(outline)
        invalid["sections"][1][field] = value
        with pytest.raises(ValueError, match="verse boundaries"):
            validate_outline(invalid, registry)
    outline["verifiedOn"] = "2026-02-30"
    with pytest.raises(ValidationError):
        validate_outline(outline, registry)


def test_classroom_package(tmp_path, inputs):
    outline, _ = inputs
    export(tmp_path)
    svg_path = tmp_path / "graphics" / f"{ID}.svg"
    graphic = ElementTree.parse(svg_path)
    text = " ".join(graphic.getroot().itertext())
    for section in outline["sections"]:
        assert section["subject"] in text
        assert section["observation"] in text
    for directory, ext in (("graphics", "svg"), ("data", "json")):
        relative = f"{directory}/{ID}.{ext}"
        assert (tmp_path / relative).read_bytes() == (
            ROOT / "website/public" / relative
        ).read_bytes()
    assert read_json(tmp_path / f"data/{ID}.json") == outline
    for suffix, dimensions in (("", (3200, 1800)), ("-classroom", (1920, 1080))):
        with Image.open(tmp_path / "downloads" / f"{ID}{suffix}.png") as asset:
            assert asset.size == dimensions
            asset.verify()
    assert (tmp_path / f"downloads/{ID}.pdf").read_bytes().startswith(b"%PDF-")
