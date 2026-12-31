"""Verify AN3S-Music deliverables: brand lock, validity, completeness, no stubs.

Run: .venv\\Scripts\\python.exe an3s-music-design-system\\scripts\\verify_deliverables.py
"""

from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
PKG = ROOT / "an3s-music-design-system"
PARENT_TOKENS = ROOT / ".an3s" / "tokens.json"
HEX_RE = re.compile(r"#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")
FORBIDDEN = ("ANES", "An3s", "A.N.3.S")
STUBS = ("TODO", "<!-- repeat", "// ... other tokens", "[Insert SVG here]", "FIXME")
TEXT_EXT = {".md", ".json", ".css", ".js", ".html", ".svg"}

REQUIRED_FILES = [
    "README.md",
    "tokens/tokens.an3s-music.json",
    "tokens/character-bible.an3s-music.json",
    "tokens/lora-caption-schema.json",
    "tokens/ai-prompts.json",
    "css/an3s-music.css",
    "css/an3s-music-ui.html",
    "tailwind/tailwind.an3s-music.config.js",
    "svg/an3s-music-lockup-template.svg",
    "svg/chaos-gap-divider.svg",
    "svg/strata-discography-timeline.svg",
    "svg/concentric-vinyl-label.svg",
    "svg/key-light-diagram.svg",
    "svg/tier3-character-silhouette.svg",
    "svg/companion-entity-blueprint.svg",
    "svg/icons/an3s-music-icon-sprite.svg",
    "svg/badges/explicit-badge.svg",
    "svg/badges/human-original.svg",
    "svg/badges/hybrid-ai-assisted.svg",
    "svg/badges/ai-experimental.svg",
    "raster/palette-board.png",
    "raster/tier3-silhouette-1x1.png",
    "raster/companion-entity-1x1.png",
    "raster/vinyl-label-concentric-1x1.png",
    "raster/flagship-cover-graphic-block-1x1.png",
    "raster/strata-timeline-16x9.png",
    "raster/turnaround-blueprint-16x9.png",
    "scripts/build_tokens.py",
    "scripts/build_icons.py",
    "scripts/build_diagrams.py",
    "scripts/render_token_visuals.py",
    "scripts/build_figma_variables.py",
    "scripts/verify_deliverables.py",
    "integrations/figma/tokens.an3s-music.figma-variables.json",
    "docs/01-positioning-and-lockups.md",
    "docs/02-typography-and-copy.md",
    "docs/03-component-matrix.md",
    "docs/04-motion-and-lighting.md",
    "docs/05-character-bible.md",
    "docs/06-multi-angle-analysis.md",
    "docs/07-edge-case-playbook.md",
    "docs/08-roadmap.md",
    "docs/09-asset-manifest.md",
    "docs/10-gap-audit.md",
    "docs/11-render-packets.md",
    "docs/12-ALL-AI-IMAGE-PROMPTS.md",
]

ICON_NAMES = [
    "play-pause",
    "waveform",
    "equalizer",
    "stem-split",
    "mic-vocals",
    "synth-keys",
    "vinyl-disc",
    "cassette-tape",
    "headphones",
    "bpm-metronome",
    "loop-repeat",
    "live-speaker",
    "lyrics-script",
    "master-check",
    "halo-orbit",
    "circuit-spatial",
]


def main() -> int:
    errors: list[str] = []
    allowlist = {
        m.group(0).lower() for m in HEX_RE.finditer(PARENT_TOKENS.read_text(encoding="utf-8"))
    }
    parent_tokens = json.loads(PARENT_TOKENS.read_text(encoding="utf-8"))

    missing = [rel for rel in REQUIRED_FILES if not (PKG / rel).is_file()]
    missing.extend(
        f"svg/icons/{name}.svg"
        for name in ICON_NAMES
        if not (PKG / "svg" / "icons" / f"{name}.svg").is_file()
    )
    if missing:
        errors.append(f"missing required files: {', '.join(missing)}")

    text_files = [p for p in sorted(PKG.rglob("*")) if p.is_file() and p.suffix.lower() in TEXT_EXT]
    found_hex: dict[str, set[str]] = {}
    for path in text_files:
        text = path.read_text(encoding="utf-8")
        for match in HEX_RE.finditer(text):
            found_hex.setdefault(match.group(0).lower(), set()).add(
                path.relative_to(PKG).as_posix()
            )
        for stub in STUBS:
            if stub in text:
                errors.append(f"stub marker {stub!r} in {path.relative_to(PKG).as_posix()}")
        if path.suffix == ".json":
            try:
                json.loads(text)
            except json.JSONDecodeError as exc:
                errors.append(f"invalid JSON {path.relative_to(PKG).as_posix()}: {exc}")
        if path.suffix == ".svg":
            try:
                ET.fromstring(text)
            except ET.ParseError as exc:
                errors.append(f"invalid SVG XML {path.relative_to(PKG).as_posix()}: {exc}")
            for attr in ("href", "xlink:href"):
                for ref in re.findall(rf'{attr}="([^"]+)"', text):
                    if not ref.startswith(("http", "data:")):
                        target = (path.parent / ref).resolve()
                        if not target.is_file():
                            errors.append(
                                f"broken SVG reference {ref} in {path.relative_to(PKG).as_posix()}"
                            )
        if path.suffix == ".html":
            for src in re.findall(r'src="([^"]+)"', text):
                target = (path.parent / src).resolve()
                if not target.is_file():
                    errors.append(f"broken HTML src {src} in {path.relative_to(PKG).as_posix()}")
        if path.suffix in {".css", ".html"}:
            for word in FORBIDDEN:
                if word in text:
                    errors.append(
                        f"forbidden spelling {word} in {path.relative_to(PKG).as_posix()}"
                    )

    unapproved = sorted(set(found_hex) - allowlist)
    for hex_code in unapproved:
        errors.append(f"unapproved colour {hex_code} in {', '.join(sorted(found_hex[hex_code]))}")

    token_bundle = json.loads((PKG / "tokens/tokens.an3s-music.json").read_text(encoding="utf-8"))
    if token_bundle.get("parent") != parent_tokens:
        errors.append("parent tokens are not preserved verbatim in tokens.an3s-music.json")
    parent_colors = {
        t["value"].lower() for t in parent_tokens["color"]["tokens"] if t["value"].startswith("#")
    }
    css = (PKG / "css/an3s-music.css").read_text(encoding="utf-8")
    css_hex = {m.group(0).lower() for m in HEX_RE.finditer(css)}
    missing_css = sorted(parent_colors - css_hex)
    if missing_css:
        errors.append(f"parent colours missing from an3s-music.css: {', '.join(missing_css)}")

    pngs = sorted((PKG / "raster").glob("*.png"))
    for png in pngs:
        try:
            with Image.open(png) as img:
                img.verify()
        except Exception as exc:  # noqa: BLE001 - report unreadable generated raster explicitly
            errors.append(f"unreadable raster {png.name}: {exc}")

    sprite = (PKG / "svg/icons/an3s-music-icon-sprite.svg").read_text(encoding="utf-8")
    sprite_symbols = len(re.findall(r"<symbol ", sprite))
    if sprite_symbols != len(ICON_NAMES):
        errors.append(f"sprite has {sprite_symbols} symbols, expected {len(ICON_NAMES)}")

    prompts = json.loads((PKG / "tokens/ai-prompts.json").read_text(encoding="utf-8"))
    if len(prompts["templates"]) != 7:
        errors.append(f"expected 7 AI prompt templates, got {len(prompts['templates'])}")

    print(
        f"AN3S-Music verification: {len(text_files)} text files, {len(found_hex)} unique hexes, "
        f"{len(unapproved)} unapproved, {len(ICON_NAMES)} icons, {sprite_symbols} sprite symbols, "
        f"{len(pngs)} rasters, {len(prompts['templates'])} prompt templates"
    )
    if errors:
        print("FAIL")
        for error in errors:
            print(f"  - {error}")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
