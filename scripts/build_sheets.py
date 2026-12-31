"""Build the frozen palette sheet and per-character model sheets.

All colour swatches come from assets/sheets/reference_palette.json (exact pixel
samples from Caracters_exsample/). Sheet chrome uses only neutral paper/ink
values; no character art is fabricated and the source folder is only read.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "Caracters_exsample"
SHEETS = ROOT / "assets" / "sheets"
PALETTE_DATA = SHEETS / "reference_palette.json"

WHITE = "#ffffff"
PAPER = "#f2f2f2"
CARD = "#e6e6e6"
RULE = "#cccccc"
GUIDE = "#888888"
INK = "#333333"
BLACK = "#000000"


def font(size: int) -> ImageFont.FreeTypeFont:
    """Return Pillow's bundled scalable default font (no external font files)."""
    return ImageFont.load_default(size=size)


def clean(value: str) -> str:
    """Keep sheet labels inside Pillow's bundled ASCII font glyph set."""
    return (
        value.replace("—", " - ")
        .replace("–", " - ")
        .replace("•", "-")
        .replace("°", " deg")
        .replace("’", "'")
        .replace("~", "about ")
    )


def text(
    draw: ImageDraw.ImageDraw,
    xy: tuple[int, int],
    value: str,
    size: int = 18,
    fill: str = INK,
) -> None:
    draw.text(xy, clean(value), font=font(size), fill=fill)


def load_source(name: str) -> Image.Image:
    """Return a copy of a read-only reference region without touching the source."""
    path = SOURCE / name
    with Image.open(path) as image:
        return image.convert("RGB").copy()


def load_palette() -> dict:
    return json.loads(PALETTE_DATA.read_text(encoding="utf-8"))


def all_swatches(data: dict) -> list[dict]:
    return [swatch for group in data["groups"] for swatch in group["swatches"]]


def build_palette_sheet(data: dict, out_dir: Path = SHEETS) -> Path:
    swatches = all_swatches(data)
    width = 2100
    row_h = 54
    header_h = 165
    group_h = 46
    height = header_h + sum(group_h + len(g["swatches"]) * row_h for g in data["groups"]) + 170
    sheet = Image.new("RGB", (width, height), WHITE)
    draw = ImageDraw.Draw(sheet)

    text(draw, (50, 34), "AN3S-MUSIC CHARACTER SYSTEM — FROZEN PALETTE SHEET", 34, BLACK)
    text(
        draw,
        (50, 84),
        "Source: Caracters_exsample/ (29 reference PNGs) | "
        "Exact lossless pixel samples; no quantisation.",
        20,
        INK,
    )
    text(
        draw,
        (50, 116),
        "Every swatch is EXACT (literal HEX present in the cited file/region). "
        "Photographic gradients mean a swatch is a representative sample, not a flat fill.",
        17,
        GUIDE,
    )
    draw.line([(50, 152), (width - 50, 152)], fill=RULE, width=2)

    y = header_h + 10
    for group in data["groups"]:
        draw.rectangle((50, y, width - 50, y + group_h - 6), fill=CARD)
        text(draw, (66, y + 8), group["group"].upper(), 21, BLACK)
        y += group_h
        for swatch in group["swatches"]:
            draw.rectangle((66, y + 4, 156, y + 42), fill=swatch["hex"], outline=GUIDE)
            text(draw, (176, y + 6), swatch["label"], 19, BLACK)
            text(draw, (660, y + 6), swatch["hex"].upper(), 19, INK)
            text(draw, (780, y + 6), swatch["exactness"], 17, GUIDE)
            text(
                draw,
                (890, y + 6),
                f"{swatch['source_file']} — {swatch['region']}",
                16,
                INK,
            )
            draw.line([(50, y + 50), (width - 50, y + 50)], fill=PAPER, width=1)
            y += row_h
        y += 12

    text(
        draw,
        (50, height - 46),
        f"Frozen swatch count: {len(swatches)} | Official AN3S brand assets and token values "
        "are governed by .an3s/brand-lock.md and are not redrawn here.",
        17,
        INK,
    )
    out = out_dir / "palette.png"
    sheet.save(out)
    return out


CHARACTERS = [
    {
        "id": "CHARACTER 01",
        "out": "character-01.png",
        "canonical": "Rainlit Window Romance.png",
        "detail": "Let Your Guard Down.png",
        "front": ("Rainlit Window Romance.png", (0, 180, 500, 880)),
        "side": ("Let Your Guard Down.png", (80, 0, 620, 430)),
        "guides": [
            ("head top", 30, True),
            ("eye line", 160, True),
            ("chin", 395, True),
            ("shoulders", 430, True),
            ("chest", 580, True),
            ("waist", None, False),
            ("hips", None, False),
            ("knees", None, False),
            ("ankles", None, False),
            ("feet", None, False),
        ],
        "callouts": [
            ("Wavy near-black hair, magenta/amber rim", "#df0984"),
            ("Diagonal healed scar on camera-facing cheek", "#e16648"),
            ("Blue eye; dark brow; full beard + moustache", "#2d1917"),
            ("Clear nasal cannula across cheek", "#a79ca1"),
            ("Black leather jacket, snaps + zip; blue/magenta specular", "#0966aa"),
            ("Warm skin under sunset/lantern light", "#c76141"),
        ],
        "proportion": (
            "Measured in Rainlit Window Romance.png (foreground perspective): "
            "crown y=210 to chin y=560 = 350 px; crown to chest y=760 = 550 px "
            "(~1.6 heads). Full-body head-count: GAP."
        ),
        "gaps": [
            "FRONT is a three-quarter bust crop only; "
            "a straight-on full-body front view does not exist.",
            "SIDE is a three-quarter view from a different frame; true 90-degree profile: GAP.",
            "BACK full-detail view: GAP. Only small back silhouettes in "
            "The Last Goodbye_ Between Us.png (walking pair and Polaroid inset) "
            "are shown as evidence.",
            "Waist, hips, knees, ankles, feet, full-body limb lengths and silhouette: "
            "GAP (not visible).",
            "Cross-view guide alignment at identical relative heights: "
            "GAP (no three-view turnaround in source).",
        ],
        "palette_groups": [
            "Skin (Character 01)",
            "Hair (Character 01)",
            "Clothing (black leather)",
            "Accessory (nasal cannula)",
        ],
    },
    {
        "id": "CHARACTER 02",
        "out": "character-02.png",
        "canonical": "Rainlit Window Romance.png",
        "detail": "Let Your Guard Down.png",
        "front": ("Rainlit Window Romance.png", (530, 100, 940, 1000)),
        "side": ("Let Your Guard Down.png", (430, 270, 950, 941)),
        "guides": [
            ("head top", 10, True),
            ("eye line", 115, True),
            ("chin", 210, True),
            ("shoulders", 290, True),
            ("chest", 400, True),
            ("waist", 700, True),
            ("hips", 760, True),
            ("knees", None, False),
            ("ankles", None, False),
            ("feet", None, False),
        ],
        "callouts": [
            ("Tight corkscrew curls, faded/tapered sides", "#481412"),
            ("Small silver hoop earring (ear side varies by frame)", "#ccc7da"),
            ("Thick brows, moustache + pointed goatee", "#000000"),
            ("Compass rose tattoo, left upper chest", "#000000"),
            ("Silver ball chain + rectangular AN3S dog tag", "#ccc7da"),
            ("Open white linen shirt + white ribbed tank", "#b4c6f3"),
            ("Dark bead bracelets; dark indigo jeans", "#12253d"),
        ],
        "proportion": (
            "Measured in Rainlit Window Romance.png: crown y=110 to chin y=300 = 190 px; "
            "crown to waist y=800 = 690 px (~3.6 heads to waist). "
            "Full-body standing head-count: GAP."
        ),
        "gaps": [
            "FRONT is a three-quarter upper-body crop; "
            "a straight-on full-body front view does not exist.",
            "SIDE is a three-quarter view from a different frame; true 90-degree profile: GAP.",
            "BACK full-detail view: GAP. Only small back silhouettes in "
            "The Last Goodbye_ Between Us.png (walking pair and Polaroid inset) "
            "are shown as evidence.",
            "Knees, ankles, feet and full-body limb lengths: GAP (not visible).",
            "Earring ear side and dog-tag wearer conflict across frames; see assumption ledger.",
            "Cross-view guide alignment at identical relative heights: "
            "GAP (no three-view turnaround in source).",
        ],
        "palette_groups": [
            "Skin (Character 02)",
            "Hair (Character 02)",
            "Clothing (white linen / black tank / denim)",
            "Accessory (silver / beads / tattoo)",
        ],
    },
]


def build_character_sheet(spec: dict, data: dict, out_dir: Path = SHEETS) -> Path:
    width, height = 2400, 1900
    sheet = Image.new("RGB", (width, height), WHITE)
    draw = ImageDraw.Draw(sheet)

    text(draw, (48, 28), f"{spec['id']} — FRONT / SIDE / BACK MODEL SHEET", 34, BLACK)
    text(
        draw,
        (48, 76),
        f"Canonical frame: {spec['canonical']}  |  Detail frame: {spec['detail']}  |  "
        "Source: Caracters_exsample/ (read-only)",
        18,
        INK,
    )
    text(
        draw,
        (48, 106),
        "Exact reference pixels only. No invented views, garments, expressions or anatomy. "
        "Guides are drawn on the measured crop; unmeasurable landmarks are marked GAP.",
        17,
        GUIDE,
    )

    # Frozen reference palette strip (swatches actually used by this character)
    swatches = all_swatches(data)
    strip_y = 140
    text(draw, (48, strip_y), "FROZEN PALETTE GROUPS USED:", 16, INK)
    x = 360
    for swatch in swatches:
        draw.rectangle((x, strip_y - 2, x + 24, strip_y + 22), fill=swatch["hex"], outline=GUIDE)
        x += 30
    draw.line([(48, 178), (width - 48, 178)], fill=RULE, width=2)

    panels = [
        (48, 755, "FRONT (PARTIAL — REFERENCE PIXEL CROP)"),
        (810, 1517, "SIDE / THREE-QUARTER (TRUE PROFILE GAP)"),
        (1572, 2352, "BACK (FULL-DETAIL GAP)"),
    ]
    panel_top = 200
    panel_bottom = 1300
    for x1, x2, title in panels:
        draw.rectangle((x1, panel_top, x2, panel_bottom), fill=PAPER, outline=RULE, width=2)
        draw.rectangle((x1, panel_top, x2, panel_top + 40), fill=CARD)
        text(draw, (x1 + 14, panel_top + 9), title, 19, BLACK)

    # FRONT panel: exact reference crop + 10 named horizontal guides
    front_file, front_box = spec["front"]
    front = load_source(front_file).crop(front_box)
    fx, fy = 78, panel_top + 56
    sheet.paste(front, (fx, fy))
    draw.rectangle((fx, fy, fx + front.width, fy + front.height), outline=GUIDE, width=1)
    for label, y_rel, measured in spec["guides"]:
        if not measured:
            continue
        y = fy + y_rel
        draw.line([(fx, y), (fx + front.width, y)], fill=INK, width=1)
        pill_w = len(label) * 8 + 14
        lx = fx + front.width - pill_w - 4
        draw.rectangle((lx, y - 18, lx + pill_w, y - 2), fill=WHITE)
        text(draw, (lx + 6, y - 17), label.upper(), 12, BLACK)
    gap_y = fy + front.height + 22
    for idx, (label, _y_rel, measured) in enumerate(spec["guides"]):
        if not measured:
            text(
                draw,
                (fx + 4, gap_y + (idx - sum(1 for g in spec["guides"] if g[2])) * 26),
                f"GUIDE {label.upper()}: GAP - below visible crop",
                15,
                INK,
            )

    # SIDE panel: exact three-quarter reference crop + explicit profile GAP
    side_file, side_box = spec["side"]
    side = load_source(side_file).crop(side_box)
    sx, sy = 836, panel_top + 56
    sheet.paste(side, (sx, sy))
    draw.rectangle((sx, sy, sx + side.width, sy + side.height), outline=GUIDE, width=1)
    text(
        draw,
        (sx, sy + side.height + 18),
        "GAP — TRUE 90° SIDE VIEW; CROSS-VIEW GUIDE ALIGNMENT NOT MEASURABLE.",
        16,
        INK,
    )
    text(
        draw,
        (sx, sy + side.height + 44),
        f"Three-quarter pixels: {side_file} {side_box}",
        15,
        GUIDE,
    )

    # BACK panel: explicit GAP + real small back silhouette evidence crops
    bx = 1596
    text(draw, (bx, panel_top + 62), "GAP — NO FULL-DETAIL BACK MODEL VIEW", 20, BLACK)
    text(
        draw,
        (bx, panel_top + 100),
        "Only small back silhouettes appear in The Last Goodbye_ Between Us.png.",
        16,
        INK,
    )
    text(
        draw,
        (bx, panel_top + 126),
        "Shown below as pixel evidence only — not a back turnaround.",
        16,
        INK,
    )
    walk = load_source("The Last Goodbye_ Between Us.png").crop((1390, 560, 1672, 910))
    polaroid = load_source("The Last Goodbye_ Between Us.png").crop((10, 430, 410, 910))
    sheet.paste(walk, (bx + 20, panel_top + 165))
    sheet.paste(polaroid, (bx + 330, panel_top + 165))
    draw.rectangle(
        (bx + 20, panel_top + 165, bx + 20 + walk.width, panel_top + 165 + walk.height),
        outline=GUIDE,
    )
    draw.rectangle(
        (bx + 330, panel_top + 165, bx + 330 + polaroid.width, panel_top + 165 + polaroid.height),
        outline=GUIDE,
    )
    text(
        draw, (bx + 20, panel_top + 660), "Walking-away silhouettes (exact source crop)", 14, GUIDE
    )
    text(draw, (bx + 330, panel_top + 660), "Polaroid inset: seated back silhouettes", 14, GUIDE)
    text(draw, (bx, panel_top + 700), "BACK GARMENT CONSTRUCTION, SEAMS, POCKETS: GAP", 17, INK)
    text(draw, (bx, panel_top + 730), "BACK HAIR DETAIL, TATTOO PLACEMENT: GAP", 17, INK)

    # Lower section: callouts, proportion note, gaps
    ly = 1340
    draw.line([(48, ly - 18), (width - 48, ly - 18)], fill=RULE, width=2)
    text(draw, (48, ly), "CALLOUTS (VISIBLE REGIONS ONLY)", 21, BLACK)
    for i, (label, hex_code) in enumerate(spec["callouts"]):
        cx = 48 + (i % 2) * 1150
        cy = ly + 40 + (i // 2) * 36
        draw.rectangle((cx, cy, cx + 26, cy + 24), fill=hex_code, outline=GUIDE)
        text(draw, (cx + 38, cy + 3), f"{label}  [{hex_code.upper()}]", 16, INK)

    ny = ly + 40 + ((len(spec["callouts"]) + 1) // 2) * 36 + 24
    text(draw, (48, ny), "MEASURABLE HEAD-COUNT / PROPORTION NOTE", 19, BLACK)
    text(draw, (48, ny + 30), spec["proportion"], 16, INK)
    gy = ny + 66
    text(draw, (48, gy), "GAPS (NO REPLACEMENT DRAWN)", 19, BLACK)
    for i, gap in enumerate(spec["gaps"]):
        text(draw, (48, gy + 30 + i * 28), f"• {gap}", 16, INK)

    out = out_dir / spec["out"]
    sheet.save(out)
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--out",
        type=Path,
        default=SHEETS,
        help="Output directory for generated PNG sheets",
    )
    parser.add_argument(
        "--only",
        choices=["all", "palette", "character-01", "character-02"],
        default="all",
        help="Regenerate only one sheet; passing sheets remain untouched",
    )
    args = parser.parse_args(argv)
    out_dir = args.out.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    data = load_palette()
    outputs: list[Path] = []
    if args.only in ("all", "palette"):
        outputs.append(build_palette_sheet(data, out_dir))
    for spec in CHARACTERS:
        if args.only in ("all", spec["out"].removesuffix(".png")):
            outputs.append(build_character_sheet(spec, data, out_dir))
    for path in outputs:
        with Image.open(path) as image:
            label = path.relative_to(ROOT) if path.is_relative_to(ROOT) else path
            print(f"{label}  {image.width}x{image.height}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
