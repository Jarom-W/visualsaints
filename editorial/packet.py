"""Reproducible classroom plates and publishable content from a reviewed reading outline."""

import hashlib
import json
import textwrap
from datetime import date, timedelta
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

import cairosvg
from jsonschema import validate

ROOT = Path(__file__).resolve().parents[1]
CHURCH = "The Church of Jesus Christ of Latter-day Saints"
METHOD = (
    "The panels follow a close reading of the linked verses. Their headings and illustrations "
    "are original editorial interpretations. Panel sizes do not measure importance."
)


def obj(**fields):
    return {
        "type": "object",
        "properties": fields,
        "required": list(fields),
        "additionalProperties": False,
    }


def string(limit):
    return {"type": "string", "minLength": 1, "maxLength": limit}


def array(item, minimum, maximum):
    return {"type": "array", "items": item, "minItems": minimum, "maxItems": maximum}


MOTIFS = {
    "balance": "M0 -49V45 M-54 45H54 M-68 -24L68 -34 M-56 -25l-24 48h48z M54 -32l-22 46h44z",
    "sea": "M-82 0q20 -20 40 0t40 0t40 0t40 0 M-82 20q20 -20 40 0t40 0t40 0t40 0 M-82 40q20 -20 40 0t40 0t40 0t40 0 M-12 -45l12 16 12 -16",
    "mountains": "M-90 40l58 -79 34 43 23 -31 66 67z M-53 -9l21 -30 18 23 M11 -8l14 -19 15 22",
    "vine": "M-68 50Q0 30 60 -46 M-18 23Q-60 26 -60 -9Q-26 -8 -18 23z M7 3Q4 -29 29 -40Q34 -12 7 3z M27 -11Q52 -4 70 -22Q48 -34 27 -11z",
    "song": "M-62 -28v56a12 10 0 1 1-4 -8 M-62 -28l39 -9v55a12 10 0 1 1-4 -8 M7 -18q20 17 0 36 M25 -32q38 31 0 64 M44 -47q56 46 0 94",
    "path": "M-90 44Q-52 18 -6 27T35 -5Q12 -17 46 -43 M-63 48Q-34 34 -9 36T46 -5Q27 -18 57 -41",
    "lamp": "M-50 8h90q-8 37 -46 37q-30 0 -44 -37z M39 10l21 -12q4 23 -27 29 M-30 7q-11 -17 8 -39q18 28 3 39",
    "book": "M-65 -35Q-34 -44 0 -25Q34 -44 65 -35v74Q32 29 0 45Q-33 28 -65 39z M0 -25v70",
}
PANEL = obj(label=string(22), verse=string(34), observation=string(95))
GRAPHIC = obj(
    title=string(49),
    reference=string(55),
    url=string(400),
    motif={"type": "string", "enum": list(MOTIFS)},
    takeaway=string(135),
    panels=array(PANEL, 2, 3),
    question=string(125),
    teaching=string(180),
)
SCHEMA = obj(
    start=string(10),
    end=string(10),
    year={"type": "integer"},
    standardWork=string(70),
    readings=array(string(75), 1, 18),
    officialUrl=string(400),
    graphics=array(GRAPHIC, 5, 5),
)


def put(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def official(url, section):
    parts = urlsplit(url)
    return (
        parts.scheme == "https"
        and parts.netloc == "www.churchofjesuschrist.org"
        and parts.path.startswith("/study/" + section + "/")
    )


def check(spec, monday):
    validate(spec, SCHEMA)
    if (
        date.fromisoformat(spec["start"]) != monday
        or monday.weekday() != 0
        or date.fromisoformat(spec["end"]) != monday + timedelta(days=6)
        or not official(spec["officialUrl"], "manual")
    ):
        raise ValueError("Invalid curriculum week or official URL")
    if len({g["title"].casefold() for g in spec["graphics"]}) != 5:
        raise ValueError("Each graphic needs its own teaching question")
    for graphic in spec["graphics"]:
        if not official(graphic["url"], "scriptures"):
            raise ValueError("Missing official scripture source")
    known = ROOT / "website/src/content/curriculum" / (spec["start"] + ".json")
    if known.exists():
        saved = json.loads(known.read_text())
        if any(
            saved[key] != spec[key]
            for key in ("year", "standardWork", "readings", "officialUrl", "end")
        ):
            raise ValueError("Packet disagrees with the verified curriculum record")


def lines(text, width):
    return textwrap.wrap(
        text, width=width, break_long_words=True, break_on_hyphens=False
    )


def typeset(
    text, x, y, size, width, family="sans-serif", color="#203d35", weight="normal"
):
    return "".join(
        f'<text x="{x}" y="{y + i * (size + 7)}" font-family="{family}" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(line)}</text>'
        for i, line in enumerate(lines(text, width))
    )


def draw(g):
    ink, gold = "#203d35", "#a28b52"
    motif = MOTIFS[g["motif"]]
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1280 720">',
        f"<title>{escape(g['title'])}</title><desc>{escape(g['takeaway'])}</desc>",
        '<rect width="1280" height="720" fill="#f7f4eb"/>',
        '<rect x="17" y="17" width="1246" height="686" fill="none" stroke="#c5bd9e"/>',
        typeset("VISUAL SAINTS", 52, 58, 16, 30, weight="bold"),
        typeset("COME, FOLLOW ME", 1000, 58, 16, 30),
        f'<path d="M52 78h1176" stroke="{gold}"/>',
        typeset(g["reference"], 55, 128, 22, 60, color="#675d41"),
        typeset(g["title"], 52, 202, 49, 52, "serif"),
        typeset(g["takeaway"], 55, 265, 23, 78),
        '<circle cx="1115" cy="195" r="83" fill="#e3e6d5" stroke="#a99d77"/>',
        f'<path d="{motif}" transform="translate(1115 195) scale(.82)" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>',
    ]
    n = len(g["panels"])
    for i, panel in enumerate(g["panels"]):
        width = 1176 / n
        x = 52 + i * width
        parts.extend(
            [
                f'<rect x="{x}" y="334" width="{width - 8}" height="194" fill="#eaece0"/>',
                typeset(panel["verse"], x + 18, 367, 17, 34, color="#605a44"),
                typeset(panel["label"], x + 18, 408, 27, 24, "serif"),
                typeset(panel["observation"], x + 18, 449, 19, int((width - 40) / 11)),
            ]
        )
    parts.extend(
        [
            typeset("DISCUSS TOGETHER", 55, 577, 15, 30, weight="bold"),
            typeset(g["question"], 55, 616, 24, 88, "serif"),
            '<path d="M52 666h1176" stroke="#bcbba7"/>',
            typeset("Scripture reading guide  /  " + g["reference"], 55, 689, 14, 98),
            typeset("visualsaints.org", 1100, 689, 14, 25),
            "</svg>",
        ]
    )
    return "".join(parts)


def render(spec, folder):
    folder.mkdir(parents=True, exist_ok=False)
    put(folder / "outline.json", spec)
    for i, g in enumerate(spec["graphics"], 1):
        svg = draw(g).encode()
        (folder / f"study-{i}.svg").write_bytes(svg)
        cairosvg.svg2png(bytestring=svg, write_to=str(folder / f"study-{i}.png"))
    return fingerprint(folder)


def fingerprint(folder):
    h = hashlib.sha256()
    for path in [
        folder / "outline.json",
        *sorted(folder.glob("study-*.svg")),
        *sorted(folder.glob("study-*.png")),
    ]:
        h.update(
            path.name.encode() + b"\0" + hashlib.sha256(path.read_bytes()).digest()
        )
    return h.hexdigest()


def source(sources, name, url, id_):
    if not any(s["id"] == id_ for s in sources):
        sources.append(
            {
                "id": id_,
                "name": name,
                "url": url,
                "publisher": CHURCH,
                "description": "Official reference for this weekly scripture study.",
                "acquiredOn": None,
                "coverage": name,
                "license": "Unverified",
                "redistribution": "unknown",
                "attribution": "Link the original publication and publisher.",
                "verification": "verified-reference",
                "limitations": "The original publication remains at its publisher. The graphic is an editorial reading guide.",
            }
        )
    return id_


def export_approved(folder, repo, published_on):
    """Copy the exact reviewed bytes; responses can never supply file paths or executable MDX."""
    spec = json.loads((folder / "outline.json").read_text())
    monday = spec["start"]
    registry = repo / "data/sources/registry.json"
    sources = json.loads(registry.read_text())
    curriculum = repo / f"website/src/content/curriculum/{monday}.json"
    if not curriculum.exists():
        manual = source(
            sources,
            "Come, Follow Me · " + monday,
            spec["officialUrl"],
            "cfm-week-" + monday,
        )
        put(
            curriculum,
            {
                **{
                    k: spec[k]
                    for k in (
                        "year",
                        "standardWork",
                        "start",
                        "end",
                        "readings",
                        "officialUrl",
                    )
                },
                "verifiedOn": published_on,
                "source": manual,
            },
        )
    else:
        stored = json.loads(curriculum.read_text())
        if any(
            stored[k] != spec[k]
            for k in ("year", "standardWork", "end", "readings", "officialUrl")
        ):
            raise ValueError("Curriculum changed since the review")
    for i, g in enumerate(spec["graphics"], 1):
        slug = f"cfm-{monday}-{i}"
        sid = source(sources, g["reference"], g["url"], "reading-" + slug)
        graphic = f"/graphics/{slug}.svg"
        slide = f"/downloads/{slug}.png"
        alt = " ".join(p["verse"] + " — " + p["observation"] for p in g["panels"])
        metadata = {
            "title": g["title"],
            "subtitle": g["takeaway"],
            "date": published_on,
            "categories": ["come-follow-me", "scriptures"],
            "tags": [g["reference"]],
            "type": "Illustrated reading guide",
            "graphic": {"src": graphic, "alt": alt},
            "socialGraphic": slide,
            "scripture": [{"label": g["reference"], "url": g["url"]}],
            "weeks": [monday],
            "sources": [sid],
            "methodology": METHOD,
            "questions": [g["question"]],
            "teaching": [g["teaching"]],
            "downloads": [
                {"label": "Classroom slide · 16:9 PNG", "path": slide},
                {"label": "Scalable SVG", "path": graphic},
            ],
        }
        # JSON is a YAML flow mapping. All author text stays inside escaped frontmatter fields.
        article = (
            "---\n" + json.dumps(metadata, ensure_ascii=False) + "\n---\n"
        ).encode()
        outputs = {
            repo / f"website/src/content/publications/{slug}.md": article,
            repo / ("website/public" + graphic): (
                folder / f"study-{i}.svg"
            ).read_bytes(),
            repo / ("website/public" + slide): (folder / f"study-{i}.png").read_bytes(),
        }
        for path, data in outputs.items():
            if path.exists() and path.read_bytes() != data:
                raise ValueError("Publication path already exists: " + path.name)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
    put(registry, sources)
    put(repo / f"data/processed/cfm-{monday}.json", spec)
