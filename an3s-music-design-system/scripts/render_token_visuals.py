"""Deterministic token-locked procedural raster generator (Pillow, offline).

Produces geometric brand and persona blueprints only. NOT photoreal character renders.
Every literal colour comes verbatim from .an3s/tokens.json. No invented hex values.
Run: .venv\\Scripts\\python.exe an3s-music-design-system\\scripts\\render_token_visuals.py
"""

from __future__ import annotations

import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "an3s-music-design-system" / "raster"

VOID = "#000000"
DEEP = "#03041d"
PANEL = "#080a24"
NEBULA = "#250533"
LINE = "#d0ccd852"
LINE_STRONG = "#b2b1b68c"
INK = "#ffffff"
INK_SOFT = "#e3e5e5"
INK_MUTED = "#b2b1b6"
PINK = "#fb49b6"
VIOLET = "#9020ca"
BLUE = "#2476f0"
CYAN = "#48e1fd"
PINK_GLOW = "#f589d7"
VIOLET_GLOW = "#d395f0"
CYAN_GLOW = "#85f5fd"
DANGER = "#f2564a"
SUCCESS = "#8af5b6"
GLOW_PINK_A = "#fb49b659"
GLOW_PINK_B = "#fb49b626"
GLOW_BLUE_A = "#2476f066"
GLOW_BLUE_B = "#2476f02e"
GLOW_CYAN_A = "#48e1fd66"
GLOW_CYAN_B = "#48e1fd26"

PARENT_TOKENS = [
    ("void", VOID),
    ("deep-space", DEEP),
    ("panel", PANEL),
    ("nebula", NEBULA),
    ("line", LINE),
    ("line-strong", LINE_STRONG),
    ("ink", INK),
    ("ink-soft", INK_SOFT),
    ("ink-muted", INK_MUTED),
    ("pink", PINK),
    ("violet", VIOLET),
    ("blue", BLUE),
    ("cyan", CYAN),
    ("pink-glow", PINK_GLOW),
    ("violet-glow", VIOLET_GLOW),
    ("cyan-glow", CYAN_GLOW),
    ("on-glow", DEEP),
    ("link", CYAN_GLOW),
    ("focus", CYAN),
    ("danger", DANGER),
    ("on-danger", DEEP),
    ("success", SUCCESS),
    ("on-success", DEEP),
]
ADDITIVE_TOKENS = [
    ("audio.sub-bass", PINK),
    ("audio.mid-harmonic", VIOLET),
    ("audio.treble", CYAN),
    ("audio.played-wave", PINK),
    ("audio.buffered-wave", CYAN),
    ("audio.playhead", INK),
    ("audio.peak-clip", DANGER),
    ("audio.mastered", SUCCESS),
    ("glow.ambient-pink", GLOW_PINK_A),
    ("glow.ambient-blue", GLOW_BLUE_A),
    ("glow.focus-cyan", GLOW_CYAN_A),
]

FONT_CANDIDATES = [
    Path("C:/Windows/Fonts/montserrat-semibold.ttf"),
    Path("C:/Windows/Fonts/segoeuib.ttf"),
    Path("C:/Windows/Fonts/arialbd.ttf"),
]
MONO_CANDIDATES = [
    Path("C:/Windows/Fonts/CascadiaCode.ttf"),
    Path("C:/Windows/Fonts/consola.ttf"),
    Path("C:/Windows/Fonts/cour.ttf"),
]


def font(size: int, mono: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for path in MONO_CANDIDATES if mono else FONT_CANDIDATES:
        if path.is_file():
            return ImageFont.truetype(str(path), size)
    return ImageFont.load_default()


def rgba(hex8: str) -> tuple[int, int, int, int]:
    return tuple(int(hex8[i : i + 2], 16) for i in (1, 3, 5, 7))  # type: ignore[return-value]


def starfield(draw: ImageDraw.ImageDraw, w: int, h: int, seed: int = 2003) -> None:
    """Stars, smoke left and right, upper-right streaks, upper-left circuit traces."""
    rng = random.Random(seed)
    glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    g = ImageDraw.Draw(glow)
    g.ellipse([-w // 4, h // 2, w // 2, h * 3 // 2], fill=rgba(NEBULA + "aa"))
    g.ellipse([-w // 6, h // 2, w // 3, h * 5 // 4], fill=rgba(GLOW_PINK_B))
    g.ellipse([w // 2, h // 6, w * 5 // 4, h * 5 // 6], fill=rgba(GLOW_BLUE_B))
    for _ in range(140):
        x, y = rng.randrange(w), rng.randrange(h)
        r = rng.choice([1, 1, 1, 2])
        c = rng.choice([INK, CYAN_GLOW, PINK_GLOW, INK_SOFT])
        g.ellipse([x - r, y - r, x + r, y + r], fill=c)
    # Shooting streaks upper right
    for k in range(4):
        x0 = int(w * (0.68 + k * 0.06))
        y0 = int(h * (0.08 + k * 0.05))
        g.line(
            [(x0, y0), (x0 - int(w * 0.07), y0 + int(h * 0.035))],
            fill=CYAN_GLOW,
            width=max(1, w // 1200),
        )
    # Cyan circuit traces upper left
    s = max(1, w // 1200)
    g.line([(w // 20, h // 10), (w // 7, h // 10), (w // 6, h // 8)], fill=CYAN, width=s)
    g.ellipse([w // 6 - 3 * s, h // 8 - 3 * s, w // 6 + 3 * s, h // 8 + 3 * s], fill=CYAN)


def paint_ground(w: int, h: int, seed: int = 2003) -> Image.Image:
    base = Image.new("RGBA", (w, h), DEEP)
    starfield(ImageDraw.Draw(base), w, h, seed)
    return base


def halo(draw: ImageDraw.ImageDraw, cx: int, cy: int, radius: int, width: int) -> None:
    """Single pink-to-blue halo ring, drawn in three allowlisted arcs; never double-stacked."""
    box = [cx - radius, cy - radius, cx + radius, cy + radius]
    draw.arc(box, 100, 220, fill=PINK, width=width)
    draw.arc(box, 220, 320, fill=VIOLET, width=width)
    draw.arc(box, 320, 460, fill=BLUE, width=width)


def draw_persona_silhouette(
    draw: ImageDraw.ImageDraw, cx: int, cy: int, scale: float, rim_only: bool = False
) -> None:
    """Tier 3 silhouette: swept hair, rectangular glasses, trimmed goatee, blazer collar."""
    s = scale
    body = DEEP if rim_only else VOID

    def p(x: float, y: float) -> tuple[int, int]:
        return (int(cx + x * s), int(cy + y * s))

    # Blazer shoulders
    draw.polygon(
        [
            p(-110, 108),
            p(-70, 78),
            p(-28, 68),
            p(0, 96),
            p(28, 68),
            p(70, 78),
            p(110, 108),
            p(110, 150),
            p(-110, 150),
        ],
        fill=body,
    )
    draw.line([p(-110, 108), p(-70, 78), p(-28, 68)], fill=PINK, width=max(2, int(2.5 * s)))
    draw.line([p(110, 108), p(70, 78), p(28, 68)], fill=CYAN, width=max(2, int(2.5 * s)))
    draw.line([p(-28, 68), p(0, 96), p(28, 68)], fill=PINK_GLOW, width=max(1, int(1.5 * s)))
    # Collar V and lapel pin
    draw.polygon([p(-28, 68), p(0, 96), p(-10, 130)], fill=PANEL, outline=PINK)
    draw.polygon([p(28, 68), p(0, 96), p(10, 130)], fill=PANEL, outline=CYAN)
    draw.rectangle([p(48, 100), p(58, 110)], outline=PINK, width=max(1, int(1.5 * s)))
    # Neck and head
    draw.rectangle([p(-16, 52), p(16, 84)], fill=body)
    draw.ellipse([p(-42, -62), p(42, 62)], fill=body)
    # Swept hair cap
    draw.pieslice([p(-44, -66), p(44, 10)], 180, 360, fill=PANEL)
    draw.arc([p(-42, -62), p(42, 62)], 180, 270, fill=PINK, width=max(2, int(2.5 * s)))
    draw.arc([p(-42, -62), p(42, 62)], 270, 360, fill=CYAN, width=max(2, int(2.5 * s)))
    draw.line(
        [p(-44, -20), p(-20, -46), p(18, -50), p(44, -26)],
        fill=PINK_GLOW,
        width=max(1, int(1.5 * s)),
    )

    # Thin dark rectangular eyeglasses: left pink, right cyan; pupils visible
    lw = max(2, int(2 * s))
    draw.rectangle([p(-36, -16), p(-4, 2)], fill=DEEP, outline=PINK, width=lw)
    draw.rectangle([p(4, -16), p(36, 2)], fill=DEEP, outline=CYAN, width=lw)
    draw.line([p(-4, -7), p(4, -7)], fill=PINK_GLOW, width=lw)
    draw.ellipse([p(-23, -10), p(-19, -6)], fill=INK_SOFT)
    draw.ellipse([p(19, -10), p(23, -6)], fill=INK_SOFT)

    # Trimmed mustache and compact goatee
    draw.polygon([p(-16, 24), p(0, 19), p(16, 24), p(0, 28)], fill=PANEL, outline=PINK)
    draw.polygon([p(-11, 34), p(11, 34), p(8, 50), p(0, 55), p(-8, 50)], fill=PANEL, outline=CYAN)


def palette_board() -> None:
    w, h = 1800, 1200
    im = paint_ground(w, h)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([40, 40, w - 40, h - 40], radius=18, outline=PINK, width=2)
    d.text((72, 70), "AN3S-MUSIC / NEON NIGHT PALETTE LOCK", font=font(30), fill=INK)
    d.text(
        (72, 112),
        "23 PARENT TOKENS VERBATIM + 11 ADDITIVE AUDIO/GLOW TOKENS",
        font=font(16, True),
        fill=INK_MUTED,
    )
    cols = 4
    cw = (w - 144) // cols
    y0, rh = 160, 74
    for idx, (name, value) in enumerate(PARENT_TOKENS + ADDITIVE_TOKENS):
        col, row = idx % cols, idx // cols
        x = 72 + col * cw
        y = y0 + row * rh
        d.rounded_rectangle([x, y, x + cw - 20, y + rh - 12], radius=6, outline=LINE, width=1)
        d.rounded_rectangle(
            [x + 10, y + 10, x + 74, y + rh - 22],
            radius=6,
            fill=value,
            outline=LINE_STRONG,
            width=1,
        )
        d.text((x + 90, y + 12), name, font=font(16, True), fill=INK)
        d.text((x + 90, y + 36), value, font=font(15, True), fill=INK_MUTED)
    d.line([(72, h - 76), (w - 72, h - 76)], fill=PINK, width=2)
    d.text(
        (72, h - 62),
        "PINK ASKS / CYAN ANSWERS / VIOLET MIDPOINT ONLY, NEVER TEXT / ONE DARK THEME",
        font=font(15, True),
        fill=CYAN_GLOW,
    )
    im.convert("RGB").save(OUT / "palette-board.png")


def tier3_silhouette() -> None:
    w = h = 1024
    im = paint_ground(w, h)
    d = ImageDraw.Draw(im)
    halo(d, 512, 390, 300, 12)
    draw_persona_silhouette(d, 512, 440, 3.0)
    d.text((48, 44), "TIER 3 / ICONIC AVATAR / 32-64px LEGIBILITY LOCK", font=font(20), fill=INK)
    d.text(
        (48, h - 60),
        "RECTANGULAR GLASSES + TRIMMED GOATEE + SWEPT HAIR + BLAZER COLLAR + 1 HALO",
        font=font(14, True),
        fill=INK_MUTED,
    )
    im.convert("RGB").save(OUT / "tier3-silhouette-1x1.png")


def companion_entity() -> None:
    w = h = 1024
    im = paint_ground(w, h)
    d = ImageDraw.Draw(im)
    halo(d, 512, 460, 270, 8)
    # Octahedral core
    d.polygon([(512, 200), (680, 460), (512, 720), (344, 460)], fill=PANEL, outline=PINK, width=4)
    d.polygon([(512, 250), (640, 460), (512, 670), (384, 460)], outline=LINE, width=2)
    # Flat-top bevelled numeral 3 core (geometric, additive, not parent wordmark)
    d.line(
        [(430, 340), (590, 340), (590, 378), (510, 448), (565, 448)],
        fill=PINK,
        width=10,
        joint="curve",
    )
    d.arc([(495, 448), (590, 542)], 270, 90, fill=CYAN, width=10)
    d.line([(430, 448), (510, 448), (430, 542), (590, 542)], fill=CYAN, width=10, joint="curve")
    for x, y, color in [
        (344, 460, PINK),
        (680, 460, CYAN),
        (512, 200, PINK_GLOW),
        (512, 720, CYAN_GLOW),
    ]:
        d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=color)
    bars = [40, 70, 30, 90, 55, 100, 45, 75, 35, 65]
    for i, bh in enumerate(bars):
        x = 370 + i * 30
        color = PINK if i < 3 else (VIOLET_GLOW if i < 6 else CYAN)
        d.rounded_rectangle([x, 790 - bh, x + 10, 790], radius=5, fill=color)
    d.text((48, 44), "3-CORE COMPANION ENTITY / INSTRUMENTAL & AI TRACKS", font=font(20), fill=INK)
    d.text(
        (48, h - 56),
        "NO CARTOON EYES / NO MASCOT / NO SECOND HALO / 1/4-BEAT PULSE BELOW 2 Hz",
        font=font(14, True),
        fill=INK_MUTED,
    )
    im.convert("RGB").save(OUT / "companion-entity-1x1.png")


def vinyl_label() -> None:
    w = h = 1024
    im = paint_ground(w, h)
    d = ImageDraw.Draw(im)
    cx, cy = 512, 512
    d.ellipse([cx - 480, cy - 480, cx + 480, cy + 480], fill=VOID, outline=PINK, width=4)
    for r, color in [(470, PINK), (452, VIOLET), (430, BLUE), (408, CYAN)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=3)
    # Graphic blocks
    d.rounded_rectangle([cx - 300, cy - 90, cx - 254, cy + 90], radius=22, fill=PINK)
    d.rounded_rectangle([cx + 200, cy - 90, cx + 310, cy + 20], radius=4, fill=BLUE)
    d.rounded_rectangle([cx + 150, cy - 12, cx + 228, cy + 18], radius=15, fill=VIOLET)
    # 100mm center label = 1/3 disc radius -> 160px
    d.ellipse([cx - 160, cy - 160, cx + 160, cy + 160], fill=DEEP, outline=PINK, width=3)
    d.ellipse([cx - 38, cy - 38, cx + 38, cy + 38], outline=LINE, width=1)
    d.rectangle([cx - 76, cy - 108, cx + 76, cy - 58], outline=LINE_STRONG, width=1)
    d.text((cx - 66, cy - 96), "AN3S", font=font(28), fill=INK)
    d.text((cx - 32, cy - 58), "MUSIC", font=font(16), fill=CYAN_GLOW)
    d.text((cx - 74, cy + 76), "SIDE A / 33 1/3 RPM", font=font(12, True), fill=INK_MUTED)
    d.text((cx - 36, cy + 98), "AN3SM-001", font=font(12, True), fill=INK_MUTED)
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=VOID, outline=LINE_STRONG, width=1)
    d.text((48, 44), "CONCENTRIC GRAPHIC-BLOCK VINYL LABEL / 12-INCH", font=font(20), fill=INK)
    d.text(
        (48, h - 56),
        "LOCKED PARENT WORDMARK SLOT / 100mm LABEL / 7.24mm SPINDLE / 12mm SAFE RADIUS",
        font=font(14, True),
        fill=INK_MUTED,
    )
    im.convert("RGB").save(OUT / "vinyl-label-concentric-1x1.png")


def flagship_cover() -> None:
    """3000x3000 graphic-block master with locked parent wordmark slot; crisp at 64x64."""
    w = h = 3000
    im = paint_ground(w, h, seed=3000)
    d = ImageDraw.Draw(im)
    # Bold rounded graphic blocks readable at 64px
    d.rounded_rectangle([220, 1180, 520, 2380], radius=150, fill=PINK)
    d.rounded_rectangle([2480, 1180, 2780, 1480], radius=24, fill=BLUE)
    d.rounded_rectangle([2160, 1330, 2600, 1510], radius=90, fill=VIOLET)
    # Concentric black halo arcs over blue block
    for r in (110, 170, 230):
        d.arc([2690 - r, 1330 - r, 2690 + r, 1330 + r], 100, 260, fill=VOID, width=18)
    # Single halo ring behind persona
    halo(d, 1500, 1620, 620, 26)
    # Tier 3 persona lock (photoreal anchor queued separately)
    draw_persona_silhouette(d, 1500, 1730, 5.2)
    # Locked parent wordmark slot: official SVG must be composited at export, never redrawn
    d.rounded_rectangle([600, 300, 2400, 630], radius=18, outline=LINE_STRONG, width=4)
    d.text((700, 380), "PARENT_ASSET_SLOT_LOCKED", font=font(44, True), fill=INK_MUTED)
    d.text(
        (700, 470),
        "COMPOSITE assets/brand/Logos/an3s-wordmark.svg HERE",
        font=font(30, True),
        fill=CYAN_GLOW,
    )
    d.text(
        (700, 530),
        "DESCRIPTOR: MUSIC / MONTSERRAT 800 / 0.22em",
        font=font(24, True),
        fill=INK_MUTED,
    )
    # Chaos Gap title band
    d.line([(600, 2440), (2400, 2440)], fill=PINK, width=8)
    d.text((1500, 2500), "SIGNAL, CHAOS, SYNTHESIS.", font=font(64), fill=INK, anchor="mt")
    d.line([(600, 2640), (2400, 2640)], fill=CYAN, width=8)
    d.text(
        (1500, 2710),
        "AN3SM-001 / 124 BPM / D MINOR",
        font=font(32, True),
        fill=INK_MUTED,
        anchor="mt",
    )
    im.convert("RGB").save(OUT / "flagship-cover-graphic-block-1x1.png")


def strata_timeline() -> None:
    w, h = 1600, 900
    im = paint_ground(w, h)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([40, 40, w - 40, h - 40], radius=18, outline=PINK, width=2)
    d.text((80, 80), "STRATA / DISCOGRAPHY TIMELINE / 2000-2026", font=font(30), fill=INK)
    x0, step, y1, y2 = 80, 54, 220, 640
    for year in range(2000, 2027):
        x = x0 + (year - 2000) * step
        if year == 2003:
            d.line([(x, y1 - 40), (x, y2 + 40)], fill=CYAN, width=4)
            d.text((x, y1 - 72), "EST. 2003", font=font(16, True), fill=CYAN_GLOW, anchor="mt")
        elif year == 2026:
            d.line([(x, y1 - 40), (x, y2 + 40)], fill=PINK, width=6)
            d.text((x, y1 - 72), "2026", font=font(16, True), fill=PINK_GLOW, anchor="mt")
        else:
            d.line([(x, y1), (x, y2)], fill=LINE, width=1)
        if year % 5 == 0 and year not in (2003, 2026):
            d.text((x, y2 + 24), str(year), font=font(14, True), fill=INK_MUTED, anchor="mt")
    for idx, year in enumerate((2023, 2024, 2025, 2026), start=1):
        x = x0 + (year - 2000) * step + 12
        color = PINK if idx % 2 else CYAN
        d.line([(x, 500), (x + 8, 480), (x + 16, 500)], fill=color, width=3)
        d.text((x, 450), f"AN3SM-{idx:03d}", font=font(13, True), fill=INK_MUTED)
    d.line([(80, 700), (w - 80, 700)], fill=PINK, width=2)
    d.text(
        (80, 730),
        "ONE HAIRLINE PER CALENDAR YEAR / CYAN EST. 2003 / PINK CURRENT YEAR / RELEASE-TICK SLOTS",
        font=font(16, True),
        fill=INK_MUTED,
    )
    im.convert("RGB").save(OUT / "strata-timeline-16x9.png")


def turnaround_blueprint() -> None:
    """16:9 orthographic 6-view geometric blueprint; photoreal Render Packet RP-02 separately."""
    w, h = 1920, 1080
    im = paint_ground(w, h)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([24, 24, w - 24, h - 24], radius=18, outline=PINK, width=2)
    d.text(
        (56, 48),
        "ORTHOGRAPHIC TURNAROUND / GEOMETRIC LOCK / 85mm EQUIVALENT",
        font=font(26),
        fill=INK,
    )
    d.text(
        (56, 86),
        "FRONT | 3/4 LEFT | LEFT PROFILE | BACK | RIGHT PROFILE | 3/4 RIGHT — RP-02 PENDING",
        font=font(15, True),
        fill=CYAN_GLOW,
    )
    views = ["FRONT", "3/4 LEFT", "LEFT PROFILE", "BACK", "RIGHT PROFILE", "3/4 RIGHT"]
    cw = (w - 112) // 6
    top, bottom = 170, 900
    guides = [
        ("HEAD TOP", 0.0),
        ("EYE LINE", 0.055),
        ("CHIN", 0.128),
        ("SHOULDERS", 0.182),
        ("CHEST", 0.265),
        ("WAIST", 0.385),
        ("HIPS", 0.47),
        ("KNEES", 0.715),
        ("ANKLES", 0.945),
        ("FEET", 1.0),
    ]
    for label, frac in guides:
        y = int(top + frac * (bottom - top))
        d.line([(120, y), (w - 60, y)], fill=LINE, width=1)
        d.text((32, y - 8), label, font=font(11, True), fill=INK_MUTED)
    for idx, name in enumerate(views):
        x0 = 56 + idx * cw
        xc = x0 + cw // 2
        d.line([(x0, 140), (x0, 950)], fill=LINE, width=1)
        # Geometric body lock at 7.8 heads over 730px -> head ~93.6px
        head_h = (bottom - top) / 7.8
        hy = top
        d.ellipse(
            [xc - head_h * 0.36, hy, xc + head_h * 0.36, hy + head_h],
            fill=PANEL,
            outline=PINK if idx < 3 else CYAN,
            width=3,
        )
        # Glasses rectangle on front/three-quarter/profile views
        if name != "BACK":
            gx = xc - head_h * 0.28 if "PROFILE" not in name else xc
            d.rectangle(
                [gx, hy + head_h * 0.44, gx + head_h * 0.24, hy + head_h * 0.62],
                outline=PINK,
                width=2,
            )
        # Goatee
        d.polygon(
            [
                (xc - head_h * 0.14, hy + head_h * 0.78),
                (xc + head_h * 0.14, hy + head_h * 0.78),
                (xc, hy + head_h * 1.04),
            ],
            outline=PINK if idx < 3 else CYAN,
            width=2,
        )
        # Torso and legs
        sy = top + head_h * 1.18
        d.polygon(
            [
                (xc - head_h * 0.85, sy),
                (xc + head_h * 0.85, sy),
                (xc + head_h * 0.62, top + 0.47 * (bottom - top)),
                (xc - head_h * 0.62, top + 0.47 * (bottom - top)),
            ],
            fill=PANEL,
            outline=PINK if idx < 3 else CYAN,
            width=2,
        )
        d.line(
            [(xc - head_h * 0.3, top + 0.47 * (bottom - top)), (xc - head_h * 0.28, bottom)],
            fill=PINK if idx < 3 else CYAN,
            width=3,
        )
        d.line(
            [(xc + head_h * 0.3, top + 0.47 * (bottom - top)), (xc + head_h * 0.28, bottom)],
            fill=PINK if idx < 3 else CYAN,
            width=3,
        )
        # Back emblem seam on BACK view only
        if name == "BACK":
            d.line([(xc, sy + 10), (xc, sy + 120)], fill=LINE_STRONG, width=1)
            d.rectangle([xc - 10, sy + 60, xc + 10, sy + 80], outline=PINK, width=2)
        d.rounded_rectangle(
            [x0 + 18, 966, x0 + cw - 18, 1008], radius=6, fill=DEEP, outline=LINE_STRONG, width=1
        )
        d.text((xc, 987), name, font=font(15, True), fill=INK, anchor="mm")
    d.text(
        (56, 1030),
        "7.8 HEADS TIER 1 / 7.2 TIER 2 / NO INVENTED BACK / 5000-5600K KEY / PINK LEFT CYAN RIGHT",
        font=font(14, True),
        fill=INK_MUTED,
    )
    im.convert("RGB").save(OUT / "turnaround-blueprint-16x9.png")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    palette_board()
    tier3_silhouette()
    companion_entity()
    vinyl_label()
    flagship_cover()
    strata_timeline()
    turnaround_blueprint()
    for path in sorted(OUT.glob("*.png")):
        with Image.open(path) as img:
            print(f"wrote {path.relative_to(ROOT)} ({img.width}x{img.height})")


if __name__ == "__main__":
    main()
