"""Emit 16 complete two-tone music icon SVGs and a symbol sprite sheet.

48-unit grid, 2px round stroke, zero fills, pink #fb49b6 primary / cyan #48e1fd detail.
Run: .venv\\Scripts\\python.exe an3s-music-design-system\\scripts\\build_icons.py
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "an3s-music-design-system" / "svg" / "icons"
PINK = "#fb49b6"
CYAN = "#48e1fd"

# Each tuple: (primary elements, detail elements). All fill="none" at the group level.
ICONS: dict[str, tuple[str, str]] = {
    "play-pause": (
        '<path d="M10 13 L28 24 L10 35 Z"/>',
        '<path d="M35 14 V34 M41 14 V34"/>',
    ),
    "waveform": (
        '<path d="M8 19 V29 M14 13 V35 M20 8 V40"/>',
        '<path d="M28 15 V33 M34 11 V37 M40 18 V30"/>',
    ),
    "equalizer": (
        '<path d="M10 40 V26 M20 40 V16"/>',
        '<path d="M30 40 V22 M40 40 V10"/>',
    ),
    "stem-split": (
        '<path d="M24 40 V28 M24 28 L12 18 M24 28 L36 18"/>',
        '<circle cx="12" cy="14" r="4"/><circle cx="36" cy="14" r="4"/><circle cx="24" cy="42" r="3"/>',
    ),
    "mic-vocals": (
        '<rect x="18" y="6" width="12" height="22" rx="6"/><path d="M12 22 A12 12 0 0 0 36 22 M24 34 V42 M16 42 H32"/>',
        '<path d="M20 14 H28 M20 19 H28"/>',
    ),
    "synth-keys": (
        '<rect x="6" y="12" width="36" height="24" rx="4"/><path d="M15 12 V36 M24 12 V36 M33 12 V36"/>',
        '<path d="M12 12 V22 H15 M21 12 V22 H24 M30 12 V22 H33 M39 12 V22"/>',
    ),
    "vinyl-disc": (
        '<circle cx="24" cy="24" r="18"/><circle cx="24" cy="24" r="5"/>',
        '<path d="M24 10 A14 14 0 0 1 38 24 M10 24 A14 14 0 0 0 24 38"/>',
    ),
    "cassette-tape": (
        '<rect x="6" y="12" width="36" height="24" rx="3"/><circle cx="17" cy="24" r="4"/><circle cx="31" cy="24" r="4"/>',
        '<path d="M12 36 L15 30 H33 L36 36 M10 16 H38"/>',
    ),
    "headphones": (
        '<path d="M10 26 V22 A14 14 0 0 1 38 22 V26"/><rect x="6" y="26" width="7" height="12" rx="3"/><rect x="35" y="26" width="7" height="12" rx="3"/>',
        '<path d="M38 32 V36 A6 6 0 0 1 32 42 H28"/>',
    ),
    "bpm-metronome": (
        '<path d="M24 8 L38 40 H10 Z"/>',
        '<path d="M24 12 L34 34 M20 24 H28 M14 40 H34"/>',
    ),
    "loop-repeat": (
        '<path d="M14 18 H34 A6 6 0 0 1 40 24 V26 M34 12 L40 18 L34 24"/>',
        '<path d="M34 30 H14 A6 6 0 0 1 8 24 V22 M14 36 L8 30 L14 24"/>',
    ),
    "live-speaker": (
        '<rect x="10" y="6" width="16" height="36" rx="3"/><circle cx="18" cy="32" r="5"/>',
        '<circle cx="18" cy="16" r="5"/><path d="M32 16 A10 10 0 0 1 32 32 M36 11 A16 16 0 0 1 36 37"/>',
    ),
    "lyrics-script": (
        '<path d="M8 12 H28 M8 20 H36 M8 28 H24 M8 36 H30"/>',
        '<path d="M34 10 V22 M30 22 H38"/>',
    ),
    "master-check": (
        '<circle cx="24" cy="24" r="18"/><path d="M15 24 L21 30 L33 18"/>',
        '<path d="M24 4 V8 M24 40 V44 M4 24 H8 M40 24 H44"/>',
    ),
    "halo-orbit": (
        '<circle cx="24" cy="24" r="12"/><path d="M24 6 A18 18 0 0 1 42 24"/>',
        '<path d="M24 42 A18 18 0 0 1 6 24"/><circle cx="24" cy="6" r="2"/><circle cx="42" cy="24" r="2"/>',
    ),
    "circuit-spatial": (
        '<path d="M8 12 H20 L26 18 H40 M8 36 H18 L24 30 H40"/>',
        '<circle cx="8" cy="12" r="2"/><circle cx="40" cy="18" r="2"/><circle cx="8" cy="36" r="2"/><circle cx="40" cy="30" r="2"/><path d="M24 24 H34"/>',
    ),
}


def standalone(name: str, primary: str, detail: str) -> str:
    """Return one complete copy-pasteable standalone SVG."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" width="48" height="48" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" role="img" aria-label="AN3S-Music {name} icon">
  <title>{name}</title>
  <g stroke="{PINK}">{primary}</g>
  <g stroke="{CYAN}">{detail}</g>
</svg>
'''


def sprite() -> str:
    """Return a single SVG sprite sheet containing every icon as a reusable symbol."""
    symbols = "\n".join(
        f'  <symbol id="an3sm-{name}" viewBox="0 0 48 48" fill="none" stroke-width="2" '
        f'stroke-linecap="round" stroke-linejoin="round">\n'
        f'    <g stroke="{PINK}">{primary}</g>\n'
        f'    <g stroke="{CYAN}">{detail}</g>\n'
        f"  </symbol>"
        for name, (primary, detail) in ICONS.items()
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="0" height="0" style="position:absolute" aria-hidden="true">
  <title>AN3S-Music two-tone icon sprite — 16 symbols</title>
{symbols}
</svg>
"""


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for name, (primary, detail) in ICONS.items():
        (OUT / f"{name}.svg").write_text(standalone(name, primary, detail), encoding="utf-8")
    (OUT / "an3s-music-icon-sprite.svg").write_text(sprite(), encoding="utf-8")
    print(f"wrote {len(ICONS)} standalone icon SVGs + sprite to {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
