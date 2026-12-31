"""Verify reference integrity, brand asset fidelity, and brand-lock colour compliance.

Run before finishing any workspace or visual change:
    python scripts/audit_workspace.py
"""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
REFERENCE = ROOT / "Caracters_exsample"
BRAND_ASSETS = ROOT / "assets" / "brand"
BRAND_LOCK = ROOT / ".an3s" / "brand-lock.md"
TOKENS_FILE = ROOT / ".an3s" / "tokens.json"
REFERENCE_PALETTE = ROOT / "assets" / "sheets" / "reference_palette.json"
DESIGN_DOC = ROOT / "docs" / "CHARACTER_DESIGN_SYSTEM.md"
MODEL_SPEC = ROOT / "docs" / "IMAGE_MODEL_SPEC.md"

HEX_RE = re.compile(r"#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")
TEXT_EXTENSIONS = {".md", ".py", ".ps1", ".toml", ".json", ".css", ".html", ".svg"}
SKIP_DIRS = {".git", ".venv", ".pytest_cache", ".ruff_cache", "__pycache__", "Caracters_exsample"}


def load_allowlist() -> set[str]:
    """Load exact values from the design-system tokens if available, else brand-lock."""
    design_root = os.environ.get("AN3S_DESIGN_SYSTEM_PATH")
    if design_root:
        candidate = Path(design_root) / "project" / "tokens.json"
        if candidate.is_file():
            return extract_hexes(candidate.read_text(encoding="utf-8"))
    if TOKENS_FILE.is_file():
        return extract_hexes(TOKENS_FILE.read_text(encoding="utf-8"))
    if BRAND_LOCK.is_file():
        return extract_hexes(BRAND_LOCK.read_text(encoding="utf-8"))
    return set()


def extract_hexes(text: str) -> set[str]:
    return {match.group(0).lower() for match in HEX_RE.finditer(text)}


def load_reference_palette() -> tuple[set[str], list[str]]:
    """Load exact pixel-sampled values and verify each has an existing source file."""
    if not REFERENCE_PALETTE.is_file():
        return set(), ["frozen reference palette missing: assets/sheets/reference_palette.json"]
    data = json.loads(REFERENCE_PALETTE.read_text(encoding="utf-8"))
    swatches = [sw for group in data["groups"] for sw in group["swatches"]]
    hexes = {sw["hex"].lower() for sw in swatches} | {
        value.lower() for value in data["sheet_neutral_chrome"]
    }
    errors: list[str] = []
    for swatch in swatches:
        if swatch["exactness"] != "EXACT":
            errors.append(f"non-exact swatch in frozen palette: {swatch['label']}")
        if not (REFERENCE / swatch["source_file"]).is_file():
            errors.append(f"palette swatch cites missing source: {swatch['source_file']}")
    return hexes, errors


def check_references() -> list[str]:
    errors: list[str] = []
    if not REFERENCE.is_dir():
        return ["reference folder is missing: Caracters_exsample"]
    images = sorted(path for path in REFERENCE.iterdir() if path.is_file())
    if not images:
        return ["reference folder is empty"]
    for path in images:
        try:
            with Image.open(path) as image:
                image.verify()
        except Exception as exc:  # noqa: BLE001 - report unreadable files explicitly
            errors.append(f"unreadable reference image {path.name}: {exc}")
    print(f"references: {len(images)} files checked, {len(errors)} unreadable")
    return errors


def check_brand_assets() -> list[str]:
    errors: list[str] = []
    if not BRAND_ASSETS.is_dir():
        return ["assets/brand is missing"]

    local = BRAND_ASSETS.rglob("*")
    copied = sorted(path for path in local if path.is_file())
    print(f"brand assets: {len(copied)} files present")

    design_root = os.environ.get("AN3S_DESIGN_SYSTEM_PATH")
    if design_root:
        source_root = Path(design_root) / "project" / "assets"
        if source_root.is_dir():
            expected = sorted(
                path.relative_to(source_root) for path in source_root.rglob("*") if path.is_file()
            )
            actual = sorted(path.relative_to(BRAND_ASSETS) for path in copied)
            if expected != actual:
                errors.append("assets/brand file list differs from official project/assets")
            for rel in expected:
                src, dst = source_root / rel, BRAND_ASSETS / rel
                if dst.is_file() and src.read_bytes() != dst.read_bytes():
                    errors.append(f"brand asset modified: {rel}")
    return errors


def check_colours(allowlist: set[str], reference_allowlist: set[str] | None = None) -> list[str]:
    """Check every hex in text files against brand tokens + frozen pixel samples."""
    errors: list[str] = []
    if not allowlist:
        return ["no brand allowlist found"]
    approved = allowlist | (reference_allowlist or set())
    found: dict[str, list[str]] = {}
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in TEXT_EXTENSIONS:
            continue
        rel = path.relative_to(ROOT)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        for hex_code in extract_hexes(path.read_text(encoding="utf-8", errors="ignore")):
            found.setdefault(hex_code, []).append(rel.as_posix())
    unapproved = sorted(set(found) - approved)
    for hex_code in unapproved:
        errors.append(f"unapproved colour {hex_code} in {', '.join(sorted(set(found[hex_code])))}")
    ref_count = len(reference_allowlist or set())
    print(
        f"hex audit: {len(found)} unique colours found, {len(unapproved)} unapproved "
        f"(brand allowlist {len(allowlist)}, frozen reference allowlist {ref_count})"
    )
    return errors


def check_spec_parity() -> list[str]:
    """Verify both Markdown specs reproduce every frozen swatch HEX verbatim."""
    if not REFERENCE_PALETTE.is_file():
        return ["frozen reference palette missing"]
    data = json.loads(REFERENCE_PALETTE.read_text(encoding="utf-8"))
    required = {sw["hex"].lower() for group in data["groups"] for sw in group["swatches"]}
    errors: list[str] = []
    for doc in (DESIGN_DOC, MODEL_SPEC):
        if not doc.is_file():
            errors.append(f"missing specification document: {doc.relative_to(ROOT)}")
            continue
        found = extract_hexes(doc.read_text(encoding="utf-8"))
        missing = sorted(required - found)
        if missing:
            errors.append(f"{doc.name} missing swatch HEX: {', '.join(missing)}")
    return errors


def main() -> int:
    allowlist = load_allowlist()
    reference_allowlist, palette_errors = load_reference_palette()
    print(f"allowlist: {len(allowlist)} brand values | {len(reference_allowlist)} reference values")
    errors: list[str] = []
    errors.extend(check_references())
    errors.extend(check_brand_assets())
    errors.extend(palette_errors)
    errors.extend(check_colours(allowlist, reference_allowlist))
    errors.extend(check_spec_parity())
    if errors:
        print("FAIL")
        for error in errors:
            print(f"  - {error}")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
