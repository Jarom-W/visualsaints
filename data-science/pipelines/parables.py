"""Build the Luke 15 classroom plate from the manually verified reading outline."""

import argparse
import json
import math
import random
from pathlib import Path
from string import Template
from xml.sax.saxutils import escape

import cairocffi as cairo
import cairosvg
from cairosvg.parser import Tree
from cairosvg.surface import PDFSurface
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[2]
ID = "parables-of-the-lost"
ART = ROOT / "data-science/visualizations/parables-art.svg"


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def validate_schema(value, schema_name: str) -> None:
    schema = read_json(ROOT / "data/schemas" / schema_name)
    Draft202012Validator(schema, format_checker=FormatChecker()).validate(value)


def validate_outline(outline: dict, registry: list[dict]) -> None:
    validate_schema(registry, "source-registry.schema.json")
    validate_schema(outline, "reading-outline.schema.json")
    sources = {source["id"]: source for source in registry}
    if len(sources) != len(registry):
        raise ValueError("Source IDs must be unique")
    source = sources.get(outline["sourceId"])
    if not source or source["verification"] != "verified-reference":
        raise ValueError("The reading outline must cite a verified registry entry")
    if outline["id"] != ID or len(outline["sections"]) != 3:
        raise ValueError(
            "This illustrated template requires the three sections of the Luke 15 plate"
        )
    previous_end = 0
    for index, section in enumerate(outline["sections"], start=1):
        start, end = section["startVerse"], section["endVerse"]
        if section["sequence"] != index or not previous_end < start <= end:
            raise ValueError("Check the chapter order and verse boundaries")
        previous_end = end


def engraving() -> dict[str, str]:
    """Deterministic engraved texture for the original illustrative vignettes."""
    rng = random.Random(15)
    sky = []
    for y in range(-116, 39, 4):
        gap = rng.randrange(-100, 55)
        sky.append(f"M-122 {y}Q-65 {y - 2} {gap} {y}m9 0Q68 {y + 1} 123 {y}")
    field = []
    far_field = []
    for row in range(32):
        y = 14 + row * 4
        field.append(f"M-128 {y}Q-80 {y + 20} -56 {y + 11}T22 {y + 20}T134 {y + 11}")
    for y in range(-10, 48, 4):
        far_field.append(f"M-130 {y + 40}Q-83 {y + 8} -62 {y + 9}T11 {y - 8}T129 {y - 28}")
    curls = []
    for row in range(10):
        for col in range(14):
            x = -75 + col * 11 + 5 * (row % 2) + rng.randrange(-2, 3)
            y = -53 + row * 9 + rng.randrange(-2, 3)
            curls.append(f"M{x} {y}q-3 4 0 6q3 2 5 -1m1 -2q2 -4 5 -2")
    grass = []
    for side in (-1, 1):
        for _ in range(70):
            x = side * rng.randrange(56, 122)
            y = rng.randrange(39, 110)
            h = rng.randrange(3, 12)
            grass.append(f"M{x} {y}q-1 -4 -4 -{h}m4 {h}q2 -6 5 -{h + 2}")
    milling = []
    for degree in range(2, 180, 3):
        angle = math.radians(degree)
        x = 93 * math.cos(angle)
        y = 84 * math.sin(angle)
        milling.append(f"M{x:.1f} {y:.1f}l1 8")
    return {
        name: '<path d="' + " ".join(paths) + '"/>'
        for name, paths in (
            ("sky", sky),
            ("field", field),
            ("far_field", far_field),
            ("curls", curls),
            ("grass", grass),
            ("milling", milling),
        )
    }


def make_plate(outline: dict) -> str:
    labels, descriptions = [], []
    for center, numeral, section in zip(
        (217, 544, 871), ("I", "II", "III"), outline["sections"], strict=True
    ):
        reference = f"{outline['reference']}:{section['startVerse']}–{section['endVerse']}"
        title = escape(section["subject"])
        labels.append(
            f'<g text-anchor="middle"><text x="{center}" y="495" font-family="Georgia, DejaVu Serif, serif" '
            f'font-size="29" fill="#203d35">{title}</text><text x="{center}" y="519" '
            f'font-family="DejaVu Sans, sans-serif" letter-spacing="1.1" font-size="12" '
            f'fill="#615b47">{numeral}  ·  {escape(reference.upper())}</text></g>'
        )
        descriptions.append(f"{reference}. {section['observation']}")
    return Template(ART.read_text(encoding="utf-8")).substitute(
        **engraving(), labels="\n".join(labels), description=escape(" ".join(descriptions))
    )


def export(public: Path) -> None:
    outline = read_json(ROOT / f"data/processed/{ID}.json")
    validate_outline(outline, read_json(ROOT / "data/sources/registry.json"))
    graphic = make_plate(outline)
    graphics, data, downloads = (public / name for name in ("graphics", "data", "downloads"))
    for directory in (graphics, data, downloads):
        directory.mkdir(parents=True, exist_ok=True)
    # The public JSON is our own reading outline; the external source text stays at its publisher.
    (data / f"{ID}.json").write_text(
        json.dumps(outline, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (graphics / f"{ID}.svg").write_text(graphic, encoding="utf-8")
    svg = graphic.encode()
    for filename, width in ((ID, 3200), (f"{ID}-classroom", 1920)):
        cairosvg.svg2png(
            bytestring=svg, write_to=str(downloads / f"{filename}.png"), output_width=width
        )
    # Letter landscape with half-inch margins and the natural aspect ratio preserved.
    sheet = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="11in" height="8.5in" viewBox="0 0 1056 816">'
        '<rect width="1056" height="816" fill="white"/>'
        '<g transform="translate(48 138) scale(.6)">' + graphic + "</g></svg>"
    )
    page = PDFSurface(Tree(bytestring=sheet.encode()), str(downloads / f"{ID}.pdf"), dpi=96)
    # Cairo otherwise records wall-clock time in every export.
    page.cairo.set_metadata(cairo.PDF_METADATA_CREATE_DATE, outline["verifiedOn"] + "T00:00:00Z")
    page.cairo.set_metadata(cairo.PDF_METADATA_TITLE, "The parables of the lost")
    page.cairo.set_metadata(cairo.PDF_METADATA_AUTHOR, "Visual Saints")
    page.finish()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--public", type=Path, default=ROOT / "website/public")
    export(parser.parse_args().public)
