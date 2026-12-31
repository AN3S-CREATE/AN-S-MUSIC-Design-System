"""Emit tokens.an3s-music.json from the verbatim parent snapshot plus additive music tokens.

Deterministic, offline, no hidden network calls. Run:
    .venv\\Scripts\\python.exe an3s-music-design-system\\scripts\\build_tokens.py
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PARENT = ROOT / ".an3s" / "tokens.json"
OUT = ROOT / "an3s-music-design-system" / "tokens" / "tokens.an3s-music.json"


def tok(value: object, dtype: str, description: str) -> dict[str, object]:
    """Build one W3C Design Token Community Group token."""
    return {"$type": dtype, "$value": value, "$description": description}


def additive() -> dict[str, object]:
    """Return the additive AN3S-Music token tree; no parent token is overridden."""
    return {
        "audio": {
            "sub-bass": tok("#fb49b6", "color", "20-120 Hz lead low end; pink asks."),
            "mid-harmonic": tok("#9020ca", "color", "Harmony and reverb bridge only; never text."),
            "treble": tok("#48e1fd", "color", "6 kHz plus transient detail; cyan answers."),
            "played-wave": tok("#fb49b6", "color", "Elapsed portion of the waveform scrubber."),
            "buffered-wave": tok("#48e1fd", "color", "Buffered or unplayed waveform region."),
            "playhead": tok("#ffffff", "color", "Chaos Gap playhead hairline on deep-space."),
            "peak-clip": tok(
                "#f2564a", "color", "Peak or clip warning; always paired with a word or icon."
            ),
            "mastered": tok(
                "#8af5b6", "color", "Mastered and ready state; always paired with a word or icon."
            ),
            "signal-glow-start": tok(
                "#f589d7", "color", "First stop of audio-reactive gradient-glow."
            ),
            "signal-glow-mid": tok("#d395f0", "color", "Midpoint of audio-reactive gradient-glow."),
            "signal-glow-end": tok(
                "#85f5fd", "color", "Last stop of audio-reactive gradient-glow."
            ),
            "explicit-ground": tok(
                "#03041d", "color", "Ground of the custom explicit-content badge."
            ),
            "explicit-edge": tok(
                "#fb49b6", "color", "2px neon edge of the explicit-content badge."
            ),
            "explicit-ink": tok("#ffffff", "color", "Label ink of the explicit-content badge."),
        },
        "glow": {
            "ambient-pink": tok(
                "0 0 14px #fb49b659, 0 0 40px #fb49b626",
                "shadow",
                "Ambient bloom around pink-led music elements.",
            ),
            "ambient-blue": tok(
                "0 0 14px #2476f066, 0 0 40px #2476f02e",
                "shadow",
                "Ambient bloom around blue-led music elements.",
            ),
            "focus-cyan": tok(
                "0 0 12px #48e1fd66, 0 0 32px #48e1fd26",
                "shadow",
                "Active halo, scrubber hover and treble pulse bloom.",
            ),
            "stage-wall": tok(
                "0 0 40px #2476f066, 0 0 96px #2476f02e",
                "shadow",
                "Large-format LED stage separation glow; never cast as a drop shadow.",
            ),
            "zero-glow": tok(
                "none", "shadow", "Mandatory fallback at <120px wordmark width and in print."
            ),
        },
        "space": {
            "space-9": tok(
                "96px", "dimension", "Chaos Gap vertical breathing band in 16:9 compositions."
            ),
            "space-10": tok(
                "144px", "dimension", "Outer safe framing for 3000x3000 release artwork."
            ),
        },
        "radius": {
            "radius-wave": tok("9999px", "dimension", "Rounded waveform bar caps and halo arcs."),
            "radius-chip": tok("6px", "dimension", "BPM, key and catalog metadata chips."),
        },
        "z": {
            "starfield": tok(0, "number", "Deep-space ground and pinpoint stars."),
            "nebula-smoke": tok(
                10, "number", "Purple nebula haze plus pink left smoke and blue right smoke."
            ),
            "soundwave-circuit": tok(
                20, "number", "Audio-reactive waveform and upper-left cyan circuit traces."
            ),
            "halo": tok(30, "number", "Single pink-to-blue neon halo ring."),
            "character": tok(40, "number", "Tier 1, 2 or 3 character layer."),
            "hud-panel": tok(50, "number", "Raised panels and player HUD."),
            "notched-tab": tok(60, "number", "Notched panel tab labels."),
            "cta-modal": tok(70, "number", "Chaos Gap pre-save and ticket CTA."),
            "focus": tok(80, "number", "Keyboard focus ring."),
        },
        "safeArea": {
            "release-master": tok(
                "3000x3000", "string", "1:1 flagship release artwork master; legible at 64x64."
            ),
            "dsp-thumbnail-min": tok("64x64", "string", "Minimum DSP legibility test target."),
            "canvas-vertical": tok(
                "1080x1920", "string", "9:16 Spotify Canvas and vertical stage loop."
            ),
            "canvas-center-clear": tok(
                "720x960", "string", "Center zone kept clear of player chrome overlays."
            ),
            "youtube-thumbnail": tok("1280x720", "string", "16:9 YouTube thumbnail."),
            "youtube-banner": tok("2560x1440", "string", "YouTube channel banner canvas."),
            "youtube-mobile-safe": tok(
                "1546x423", "string", "Centered mobile crop safe zone inside the banner."
            ),
            "spotify-artist-header": tok("2660x1140", "string", "Spotify artist header canvas."),
            "og-card": tok("1200x630", "string", "Link preview and Open Graph card."),
            "social-portrait": tok("1080x1350", "string", "Inherited 4:5 social portrait tile."),
            "vinyl-label-diameter": tok(
                "100mm", "dimension", "12-inch vinyl center label diameter; spindle hole 7.24mm."
            ),
            "vinyl-spindle-safe": tok(
                "12mm", "dimension", "Radius kept free of type and marks around the spindle hole."
            ),
            "album-title-inset": tok(
                "72px", "dimension", "Minimum inset of release title from artwork edges."
            ),
        },
        "noise": {
            "film-grain-min": tok(
                0.02, "number", "Minimum monochrome dither over deep-space gradients."
            ),
            "film-grain-target": tok(
                0.025, "number", "Target 2.5 percent anti-banding film grain."
            ),
            "film-grain-max": tok(
                0.03, "number", "Maximum grain before texture competes with the starfield."
            ),
            "film-grain-technique": tok(
                "SVG feTurbulence fractalNoise monochrome overlay at 0.025 opacity",
                "string",
                "Required over deep-space and nebula gradients exported to H.264, JPEG or WebP.",
            ),
        },
        "print": {
            "cmyk-deep-space": tok(
                "C100 M85 Y60 K65",
                "string",
                "Nearest uncoated CMYK approximation of deep-space; use rich black only.",
            ),
            "pantone-pink": tok(
                "Pantone 219 C",
                "string",
                "Nearest coated spot approximation of pink for vinyl labels and apparel.",
            ),
            "pantone-cyan": tok(
                "Pantone 306 C",
                "string",
                "Nearest coated spot approximation of cyan for neon outlines.",
            ),
            "spot-uv": tok(
                "Spot UV over pink and cyan neon strokes",
                "string",
                "Physical sleeve treatment that restores energy on uncoated stock.",
            ),
            "metallic-foil": tok(
                "Cool silver foil for circuit traces",
                "string",
                "Vinyl gatefold, poster and booklet treatment.",
            ),
            "reflective-ink": tok(
                "Reflective ink for outer halo arc",
                "string",
                "Stage poster and merch treatment under club lighting.",
            ),
            "black-cotton-underbase": tok(
                "White underbase before neon screen print",
                "string",
                "Required so pink and cyan do not sink into black cotton.",
            ),
        },
        "motion": {
            "beat-pulse": tok(
                "60000 / bpm / 4",
                "string",
                "1/4-beat halo pulse period derived at runtime from track BPM.",
            ),
            "bar-breath": tok(
                "4 * 60000 / bpm", "string", "1-bar nebula and smoke breathing period."
            ),
            "flash-hz-ceiling": tok(
                2, "number", "Hard ceiling below 3 Hz for WCAG 2.3.1 photosensitivity compliance."
            ),
            "ease-drop": tok(
                "cubic-bezier(.2,.7,.2,1)",
                "cubicBezier",
                "Beat-drop reveal and Chaos Gap flash decay.",
            ),
            "ease-halo": tok(
                "cubic-bezier(.65,0,.35,1)", "cubicBezier", "Halo breathing and orbit arc."
            ),
            "parallax-starfield": tok(
                0.04, "number", "Inherited starfield scroll factor; desktop fine pointer only."
            ),
        },
        "typography": {
            "tabular-numeric": tok(
                "tabular-nums",
                "string",
                "Required for BPM, duration, catalog IDs, chart positions and timestamps.",
            ),
            "track-title": tok(
                "28px / 36px / 700 / 0.01em",
                "string",
                "Montserrat heading style applied to release titles.",
            ),
            "artist-credit": tok(
                "14px / 18px / 500 / 0.03em",
                "string",
                "Uppercase service style for feat. and & credits.",
            ),
            "metadata-chip": tok(
                "13px / 16px / 500 / 0.24em",
                "string",
                "Eyebrow style for key, BPM and catalog chips.",
            ),
            "liner-note": tok(
                "16px / 26px / 400", "string", "Body style for liner notes and release blurbs."
            ),
            "lyric-sheet": tok(
                "16px / 26px / 400 Montserrat Latin Extended",
                "string",
                "Bilingual English and Afrikaans lyric sheets; verify diacritics.",
            ),
            "code-stems": tok(
                "14px / 22px / 400 Cascadia Code",
                "string",
                "Stems, AI-production breakdown and DSP metadata tables.",
            ),
        },
    }


def main() -> None:
    parent = json.loads(PARENT.read_text(encoding="utf-8"))
    bundle = {
        "$schema": "https://tr.designtokens.org/format/",
        "name": "AN3S-Music",
        "version": "1.0.0",
        "extends": {"parent": "an3s-design-system@7d2a913", "mode": "additive"},
        "parent": parent,
        "music": additive(),
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(bundle, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    count = len(parent["color"]["tokens"])
    print(f"wrote {OUT.relative_to(ROOT)} ({count} parent color tokens preserved)")


if __name__ == "__main__":
    main()
