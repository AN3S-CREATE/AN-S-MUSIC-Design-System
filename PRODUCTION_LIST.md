# PRODUCTION_LIST.md

## Repo Snapshot

- **Purpose:** Produce a zero-drift AN3S visual design system and character turnaround package from the 29 reference PNGs in `Caracters_exsample/`, per `docs/main_prompt.md`.
- **Current Maturity:** Design package frozen and delivered (palette sheet, two character sheets, standalone design document, copy-paste image-model spec; 8/8 acceptance checks PASS).
- **Rebuild Posture:** Single-copy immutable references; uv-managed Python 3.14; fail-closed dual colour allowlist; no remote/commit yet.
- **Last Updated:** 2026-12-31
- **Active Branch:** `main` (local Git repository, no remote)

## Done (Verified)

- [x] **PROD-001** — Phase 0 context & requirements identified from `docs/main_prompt.md` and 29 PNGs | Evidence: `docs/main_prompt.md`, `Caracters_exsample/` (29 files, 66.93 MB) | Date: `2026-12-31`
- [x] **PROD-002** — Brand-lock gate passed; verified allowlist extracted from live design system | Evidence: `.an3s/brand-lock.md` @ `7d2a91392611c8310e000f131716b0ca2ac05e52` (`main`), `.an3s/tokens.json` SHA256 `a0c65006c63290c1024b3b56a56e432d161bd6a6341f59e5cd975de333e2b6ee` | Date: `2026-12-31`
- [x] **PROD-003** — Official AN3S assets copied byte-for-byte | Evidence: `assets/brand/` (21 files matching `project/assets/`), `scripts/audit_workspace.py` | Date: `2026-12-31`
- [x] **PROD-004** — Isolated Python 3.14.9 environment with Pillow 13.0.0, pytest 9.2.0, ruff 0.17.8 | Evidence: `.venv/`, `uv.lock`, `pyproject.toml` | Date: `2026-12-31`
- [x] **PROD-005** — Configuration files and local Git initialisation on `main` | Evidence: `.gitignore`, `.editorconfig`, `.env.example`, `git init -b main`, `git status` | Date: `2026-12-31`
- [x] **PROD-006** — AI coding agent instructions and documentation | Evidence: `AGENTS.md`, `README.md`, `docs/ARCHITECTURE.md`, `docs/LOCAL_DEVELOPMENT.md` | Date: `2026-12-31`
- [x] **PROD-007** — Exact HEX sampling tool, workspace audit, and smoke tests | Evidence: `scripts/palette_probe.py`, `scripts/audit_workspace.py`, `tests/test_workspace.py` | Date: `2026-12-31`
- [x] **PROD-008** — Worktree startup script prepared | Evidence: `scripts/worktree-start.ps1` (uses `OPENCODE_WORKTREE_BASE` / `OPENCODE_WORKTREE_PATH`, junction for references, isolated `uv sync`) | Date: `2026-12-31`
- [x] **PROD-009** — Ingest and enumerate every readable reference PNG; label distinct characters | Evidence: 29/29 readable, 2 distinct characters (Character 01, Character 02) listed in `docs/CHARACTER_DESIGN_SYSTEM.md` § Ingest; `scripts/audit_workspace.py` (29 checked, 0 unreadable) | Date: `2026-12-31`
- [x] **PROD-010** — Freeze exact HEX palette and produce the palette sheet | Evidence: `assets/sheets/reference_palette.json` (46 exact samples, 6 groups, 0 APPROXIMATE), `assets/sheets/palette.png` (2100x3095), all swatch HEX in both specs | Date: `2026-12-31`
- [x] **PROD-011** — Freeze rendering style lock | Evidence: five do-not-deviate rules with visible evidence in `docs/CHARACTER_DESIGN_SYSTEM.md` § Style lock and `docs/IMAGE_MODEL_SPEC.md` § Style lock | Date: `2026-12-31`
- [x] **PROD-012** — Produce per-character front/side/back turnaround sheets | Evidence: `assets/sheets/character-01.png`, `assets/sheets/character-02.png` (2400x1900 each), real reference crops + 10 named guides + explicit GAP panels + visible-region callouts | Date: `2026-12-31`
- [x] **PROD-013** — Write standalone Markdown design document and copy-paste image-model specification | Evidence: `docs/CHARACTER_DESIGN_SYSTEM.md`, `docs/IMAGE_MODEL_SPEC.md`; `scripts/audit_workspace.py` spec parity 0 missing HEX | Date: `2026-12-31`
- [x] **PROD-014** — Run the eight acceptance checks and self-audit | Evidence: 8/8 PASS recorded in both specs; `pytest` 5 passed, `ruff check` All checks passed, `ruff format --check` 13 files formatted, `audit_workspace.py` PASS (73 unique colours, 0 unapproved) | Date: `2026-12-31`
- [x] **PROD-015** — Resolve ambiguous figures, conflicting frames, or missing views | Evidence: 13 ASSUMPTION lines in `docs/CHARACTER_DESIGN_SYSTEM.md` and `docs/IMAGE_MODEL_SPEC.md`; frame conflicts resolved to `Rainlit Window Romance.png` and `Let Your Guard Down.png`; all absent views marked GAP | Date: `2026-12-31`
- [x] **PROD-017** — Automated deterministic rebuild and single-character regeneration guard | Evidence: `scripts/build_sheets.py --out / --only`, `tests/test_workspace.py` (`test_sheets_rebuild_deterministically`, `test_single_character_regeneration_leaves_other_sheets_untouched`), `pytest` 7 passed | Date: `2026-12-31`
- [x] **PROD-016** — Initial scaffold and design package committed locally on `main` | Evidence: package commit `390417f` (76 files), merged with remote placeholder `e78fe37` in local merge `eb25317`, clean `git status` | Date: `2026-12-31`

## In Progress / Partial / Unverified

None.

## To Do — Recommendations to Finish Line

### P0

None — no blockers or security issues identified.

### P1

None — all design-package acceptance criteria are verified complete.

### P2

None.

### P3

- [ ] **PROD-018** — Resolve external remote state after updated workspace rules
  - **Recommendation:** Updated `AGENTS.md` prohibits external publishing and branch deletion. A feature branch `design-system-package` was pushed to `https://github.com/AN3S-CREATE/AN-S-MUSIC-Design-System.git` before the rule update; remote `main` remains at the original placeholder `e78fe37`. Do not push `main` or delete any branch until the workspace rules and the user's intent are reconciled.
  - **Next Action:** Ask the user/workspace owner whether to keep or remove the already-pushed feature branch and whether the no-publish rule should be lifted for this repository.
  - **Effort:** S | **File/Area:** Git remote `origin`, branch `design-system-package`
  - **Acceptance Criteria:** Explicit written decision recorded; no unauthorised push or branch deletion performed.

## Retired / Out of Scope

- Web application, backend service, database, authentication, and cloud deployment — not required by `docs/main_prompt.md`.
- AI-generated brand imagery, invented logos/fonts/palettes — prohibited by the AN3S brand-lock gate.
- Fabricated full-body front/side/back turnaround art — prohibited by the GAP rule; all 28 character covers are bust-to-waist crops.
- Character redesign, modernization, promotional art, or external publishing — explicitly listed as non-goals.
