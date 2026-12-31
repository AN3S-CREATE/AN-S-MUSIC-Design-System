"""Emit complete production SVG diagrams from exact parent AN3S tokens.

Deterministic, offline. Run:
    .venv\\Scripts\\python.exe an3s-music-design-system\\scripts\\build_diagrams.py
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "an3s-music-design-system" / "svg"

HEAD = '<svg xmlns="http://www.w3.org/2000/svg"'
STYLE = """  <style>
    .label { font-family: "Montserrat", "Segoe UI", sans-serif; font-size: 15px; font-weight: 600; letter-spacing: 0.22em; fill: #ffffff; }
    .eyebrow { font-family: "Montserrat", "Segoe UI", sans-serif; font-size: 12px; font-weight: 500; letter-spacing: 0.24em; fill: #b2b1b6; }
    .note { font-family: "Cascadia Code", ui-monospace, monospace; font-size: 11px; fill: #b2b1b6; }
    .tabular { font-family: "Cascadia Code", ui-monospace, monospace; font-variant-numeric: tabular-nums; }
  </style>"""


def chaos_gap() -> str:
    return f"""{HEAD} viewBox="0 0 1200 180" width="1200" height="180" role="img" aria-label="Chaos Gap three-part divider">
  <title>Chaos Gap Three-Part Divider</title>
  <desc>Pink lead field, deep-space gap of 2x numeral-3 height holding only the core offer, cyan answer field.</desc>
  <defs>
    <linearGradient id="cg-neon" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#fb49b6"/><stop offset="50%" stop-color="#9020ca"/><stop offset="100%" stop-color="#2476f0"/>
    </linearGradient>
  </defs>
  {STYLE}
  <rect width="1200" height="180" rx="18" fill="#03041d" stroke="url(#cg-neon)" stroke-width="2"/>
  <rect x="0" y="0" width="488" height="180" rx="18" fill="#250533" opacity="0.35"/>
  <line x1="488" y1="0" x2="488" y2="180" stroke="#fb49b6" stroke-width="2"/>
  <line x1="712" y1="0" x2="712" y2="180" stroke="#48e1fd" stroke-width="2"/>
  <text x="40" y="76" class="label">PINK ASKS</text>
  <text x="40" y="104" class="eyebrow">VOCALS / HUMAN IMPULSE / CROWD ENERGY</text>
  <text x="600" y="96" text-anchor="middle" class="label">PRE-SAVE</text>
  <text x="1160" y="76" text-anchor="end" class="label">CYAN ANSWERS</text>
  <text x="1160" y="104" text-anchor="end" class="eyebrow">SYNTHS / STEMS / MASTERING</text>
  <line x1="40" y1="142" x2="458" y2="142" stroke="#fb49b6" stroke-width="2"/>
  <line x1="742" y1="142" x2="1160" y2="142" stroke="#48e1fd" stroke-width="2"/>
  <text x="600" y="166" text-anchor="middle" class="note">CENTRAL GAP = 224px = 2x NUMERAL 3 HEIGHT — ONLY CORE OFFER, DATE OR SINGLE CTA</text>
</svg>
"""


def strata() -> str:
    start, step, end = 80, 54, 2026
    lines: list[str] = []
    for year in range(2000, end + 1):
        x = start + (year - 2000) * step
        if year == 2003:
            lines.append(
                f'  <line x1="{x}" y1="46" x2="{x}" y2="164" stroke="#48e1fd" stroke-width="2"/>'
            )
            lines.append(
                f'  <text x="{x}" y="30" text-anchor="middle" class="eyebrow" fill="#85f5fd">EST. 2003</text>'
            )
        elif year == end:
            lines.append(
                f'  <line x1="{x}" y1="46" x2="{x}" y2="164" stroke="#fb49b6" stroke-width="3"/>'
            )
            lines.append(
                f'  <text x="{x}" y="30" text-anchor="middle" class="eyebrow" fill="#f589d7">{year}</text>'
            )
        else:
            lines.append(
                f'  <line x1="{x}" y1="58" x2="{x}" y2="150" stroke="#d0ccd852" stroke-width="1"/>'
            )
        if year % 5 == 0 and year not in (2003, end):
            lines.append(
                f'  <text x="{x}" y="186" text-anchor="middle" class="tabular" fill="#b2b1b6">{year}</text>'
            )
    # Four labelled release-tick slots, no invented release titles
    for idx, year in enumerate((2023, 2024, 2025, 2026), start=1):
        x = start + (year - 2000) * step + 14
        color = "#fb49b6" if idx % 2 else "#48e1fd"
        lines.append(
            f'  <path d="M{x} 132 L{x + 8} 122 L{x + 16} 132" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
        )
        lines.append(f'  <text x="{x}" y="112" class="note">AN3SM-{idx:03d}</text>')
    return f"""{HEAD} viewBox="0 0 1600 220" width="1600" height="220" role="img" aria-label="AN3S Strata discography timeline 2000 to 2026">
  <title>AN3S Strata — Discography Timeline</title>
  <desc>One vertical hairline per calendar year 2000-2026. Cyan Est. 2003 tick, pink current-year marker, four numbered release-tick slots.</desc>
  <defs>
    <linearGradient id="st-neon" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#fb49b6"/><stop offset="50%" stop-color="#9020ca"/><stop offset="100%" stop-color="#2476f0"/>
    </linearGradient>
  </defs>
  {STYLE}
  <rect width="1600" height="220" rx="18" fill="#03041d" stroke="url(#st-neon)" stroke-width="2"/>
  <rect x="32" y="16" width="330" height="28" rx="10" fill="#03041d"/>
  <text x="48" y="35" class="label">STRATA / DISCOGRAPHY</text>
  <line x1="56" y1="150" x2="1544" y2="150" stroke="#d0ccd852" stroke-width="1"/>
{chr(10).join(lines)}
  <text x="56" y="208" class="note">ONE HAIRLINE PER CALENDAR YEAR 2000-2026 / CYAN EST. 2003 / PINK CURRENT YEAR / RELEASE TICKS = AN3SM-001..004 SLOTS</text>
</svg>
"""


def vinyl_label() -> str:
    # 12-inch disc radius 380px = 150mm; 100mm label diameter -> 126.7px radius;
    # spindle hole 7.24mm -> 9.17px radius; 12mm safe radius -> 30.4px.
    arcs = []
    for idx, radius in enumerate((372, 358, 342, 322)):
        color = ("#fb49b6", "#9020ca", "#2476f0", "#48e1fd")[idx]
        arcs.append(
            f'  <circle cx="400" cy="400" r="{radius}" fill="none" stroke="{color}" stroke-width="2" opacity="0.85"/>'
        )
    return f"""{HEAD} viewBox="0 0 800 800" width="800" height="800" role="img" aria-label="Graphic-block concentric vinyl center label">
  <title>Concentric Graphic-Block Vinyl Label — 12-inch</title>
  <desc>Concentric halo arcs over deep-space label, 100mm label diameter, 7.24mm spindle hole, 12mm spindle-hole safe zone, locked parent wordmark slot.</desc>
  <defs>
    <linearGradient id="vl-neon" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#fb49b6"/><stop offset="50%" stop-color="#9020ca"/><stop offset="100%" stop-color="#2476f0"/>
    </linearGradient>
    <linearGradient id="vl-glow" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#f589d7"/><stop offset="50%" stop-color="#d395f0"/><stop offset="100%" stop-color="#85f5fd"/>
    </linearGradient>
    <style>
      .eyebrow {{ font-family: "Montserrat", "Segoe UI", sans-serif; font-size: 11px; font-weight: 500; letter-spacing: 0.24em; fill: #b2b1b6; }}
      .note {{ font-family: "Cascadia Code", ui-monospace, monospace; font-size: 10px; fill: #b2b1b6; }}
    </style>
  </defs>
  <rect width="800" height="800" fill="#03041d"/>
  <!-- 12-inch vinyl disc and concentric graphic-block halo arcs -->
  <circle cx="400" cy="400" r="380" fill="#000000" stroke="url(#vl-neon)" stroke-width="2"/>
{chr(10).join(arcs)}
  <!-- Graphic blocks: pink vertical left, cyan square right, violet pill bridge over blue block -->
  <rect x="170" y="330" width="36" height="140" rx="18" fill="#fb49b6"/>
  <rect x="560" y="330" width="88" height="88" rx="4" fill="#2476f0"/>
  <rect x="520" y="378" width="60" height="24" rx="12" fill="#9020ca"/>
  <path d="M604 374 A30 30 0 0 1 604 426 M614 362 A42 42 0 0 1 614 438" fill="none" stroke="#000000" stroke-width="4"/>
  <!-- 100mm center label (radius 126.7px at this scale) -->
  <circle cx="400" cy="400" r="127" fill="#03041d" stroke="url(#vl-neon)" stroke-width="2"/>
  <circle cx="400" cy="400" r="30.4" fill="none" stroke="#d0ccd852" stroke-width="1" stroke-dasharray="4 4"/>
  <!-- Locked parent flat wordmark slot: 120px wide = flat variant threshold -->
  <rect x="340" y="316" width="120" height="39" fill="none" stroke="#b2b1b68c" stroke-width="1" stroke-dasharray="4 4"/>
  <image href="../../assets/brand/Logos/an3s-wordmark-flat.svg" x="340" y="316" width="120" height="39" preserveAspectRatio="xMidYMid meet" role="img" aria-label="AN3S locked flat parent wordmark"/>
  <text x="400" y="382" text-anchor="middle" class="eyebrow" fill="#85f5fd">MUSIC</text>
  <text x="400" y="464" text-anchor="middle" class="eyebrow">SIDE A / 33 1/3 RPM</text>
  <text x="400" y="484" text-anchor="middle" class="note">AN3SM-001</text>
  <!-- 7.24mm spindle hole -->
  <circle cx="400" cy="400" r="9.17" fill="#000000" stroke="#b2b1b68c" stroke-width="1"/>
</svg>
"""


def key_light() -> str:
    return f"""{HEAD} viewBox="0 0 1000 620" width="1000" height="620" role="img" aria-label="Key-to-rim lighting diagram overhead schematic">
  <title>Key-to-Rim Lighting Diagram — Overhead</title>
  <desc>Neutral 5000-5600K beauty key at 35 degrees left-front 45 percent, pink rim 120 degrees camera-left, cyan rim 120 degrees camera-right, fill 30-45 degrees off-axis, one halo behind subject.</desc>
  <defs>
    <linearGradient id="kl-neon" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#fb49b6"/><stop offset="50%" stop-color="#9020ca"/><stop offset="100%" stop-color="#2476f0"/>
    </linearGradient>
  </defs>
  {STYLE}
  <rect width="1000" height="620" rx="18" fill="#03041d" stroke="url(#kl-neon)" stroke-width="2"/>
  <rect x="32" y="20" width="380" height="30" rx="10" fill="#03041d"/>
  <text x="48" y="40" class="label">KEY-TO-RIM LIGHTING / OVERHEAD</text>
  <!-- Concentric reference circles -->
  <circle cx="500" cy="320" r="220" fill="none" stroke="#d0ccd852" stroke-width="1" stroke-dasharray="6 6"/>
  <circle cx="500" cy="320" r="140" fill="none" stroke="#d0ccd852" stroke-width="1" stroke-dasharray="6 6"/>
  <!-- Single halo ring behind subject -->
  <circle cx="500" cy="270" r="76" fill="none" stroke="url(#kl-neon)" stroke-width="4"/>
  <!-- Subject ellipse -->
  <ellipse cx="500" cy="320" rx="44" ry="52" fill="#080a24" stroke="#e3e5e5" stroke-width="2"/>
  <text x="500" y="326" text-anchor="middle" class="eyebrow" fill="#ffffff">SUBJECT</text>
  <!-- Camera bottom center -->
  <rect x="462" y="520" width="76" height="44" rx="6" fill="#080a24" stroke="#b2b1b68c" stroke-width="2"/>
  <text x="500" y="548" text-anchor="middle" class="eyebrow">CAMERA</text>
  <line x1="500" y1="520" x2="500" y2="372" stroke="#d0ccd852" stroke-width="1" stroke-dasharray="6 6"/>
  <!-- Beauty key 35 degrees left-front -->
  <line x1="330" y1="445" x2="466" y2="340" stroke="#e3e5e5" stroke-width="2"/>
  <circle cx="330" cy="445" r="18" fill="#03041d" stroke="#e3e5e5" stroke-width="2"/>
  <text x="120" y="452" class="eyebrow" fill="#ffffff">BEAUTY KEY 5000-5600K</text>
  <text x="120" y="474" class="note">35 DEG LEFT-FRONT / 20 DEG ABOVE / 45 PERCENT FILL</text>
  <!-- Pink rim camera-left 120 degrees -->
  <line x1="180" y1="210" x2="450" y2="300" stroke="#fb49b6" stroke-width="2"/>
  <circle cx="180" cy="210" r="18" fill="#03041d" stroke="#fb49b6" stroke-width="2"/>
  <text x="40" y="174" class="eyebrow" fill="#f589d7">PINK RIM / LEFT</text>
  <text x="40" y="194" class="note">120 DEG CAMERA-LEFT / 15 ABOVE / RATIO 1.0</text>
  <!-- Cyan rim camera-right 120 degrees -->
  <line x1="820" y1="210" x2="550" y2="300" stroke="#48e1fd" stroke-width="2"/>
  <circle cx="820" cy="210" r="18" fill="#03041d" stroke="#48e1fd" stroke-width="2"/>
  <text x="690" y="174" class="eyebrow" fill="#85f5fd">CYAN RIM / RIGHT</text>
  <text x="690" y="194" class="note">120 DEG CAMERA-RIGHT / 15 ABOVE / RATIO 1.0</text>
  <!-- Off-axis fill 30-45 degrees -->
  <line x1="740" y1="445" x2="534" y2="340" stroke="#b2b1b68c" stroke-width="1.5" stroke-dasharray="6 4"/>
  <circle cx="740" cy="445" r="14" fill="#03041d" stroke="#b2b1b68c" stroke-width="1.5"/>
  <text x="640" y="490" class="note">FILL 30-45 DEG OFF-AXIS / 5200K / 25 PERCENT</text>
  <text x="40" y="596" class="note">GLARE CONTROL: NO FRONTAL SPECULAR SOURCE / OUTER LENS RIM GLINT ONLY / IRIS AND PUPIL 100 PERCENT LEGIBLE / 1 HALO MAX</text>
</svg>
"""


def main() -> None:
    files = {
        "chaos-gap-divider.svg": chaos_gap(),
        "strata-discography-timeline.svg": strata(),
        "concentric-vinyl-label.svg": vinyl_label(),
        "key-light-diagram.svg": key_light(),
    }
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"wrote {len(files)} production SVG diagrams to {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
