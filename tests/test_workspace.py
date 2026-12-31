"""Smoke tests for workspace initialisation and brand-lock integrity."""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import audit_workspace as audit  # noqa: E402
import build_sheets  # noqa: E402
from palette_probe import to_hex  # noqa: E402

SHEET_NAMES = ("palette.png", "character-01.png", "character-02.png")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_reference_folder_readable() -> None:
    assert not audit.check_references(), "reference images must all be readable"


def test_brand_assets_intact() -> None:
    assert (ROOT / ".an3s" / "brand-lock.md").is_file()
    assert (ROOT / "assets" / "brand" / "Logos" / "an3s-wordmark.svg").is_file()
    assert not audit.check_brand_assets()


def test_hex_allowlist_compliance() -> None:
    allowlist = audit.load_allowlist()
    reference_allowlist, palette_errors = audit.load_reference_palette()
    assert allowlist, "brand allowlist must be available"
    assert reference_allowlist, "frozen reference-pixel allowlist must be available"
    assert not palette_errors
    assert not audit.check_colours(allowlist, reference_allowlist)


def test_spec_parity_and_sheets() -> None:
    assert not audit.check_spec_parity()
    for name in SHEET_NAMES:
        assert (ROOT / "assets" / "sheets" / name).is_file()


def test_sheets_rebuild_deterministically(tmp_path: Path) -> None:
    assert build_sheets.main(["--out", str(tmp_path)]) == 0
    for name in SHEET_NAMES:
        assert sha256(ROOT / "assets" / "sheets" / name) == sha256(tmp_path / name)


def test_single_character_regeneration_leaves_other_sheets_untouched(tmp_path: Path) -> None:
    sheets = ROOT / "assets" / "sheets"
    for name in SHEET_NAMES:
        (tmp_path / name).write_bytes((sheets / name).read_bytes())
    before = {name: sha256(tmp_path / name) for name in SHEET_NAMES}

    assert build_sheets.main(["--out", str(tmp_path), "--only", "character-01"]) == 0

    assert sha256(tmp_path / "character-01.png") == before["character-01.png"]
    assert sha256(tmp_path / "character-02.png") == before["character-02.png"]
    assert sha256(tmp_path / "palette.png") == before["palette.png"]


def test_palette_probe_hex_format() -> None:
    opaque = to_hex((3, 4, 29, 255))
    assert opaque in audit.load_allowlist()
    transparent = to_hex((3, 4, 29, 0))
    assert transparent.startswith(opaque)
    assert transparent.endswith("00")
