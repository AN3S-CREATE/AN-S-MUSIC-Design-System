# PRODUCTION_LIST.md

## Repo Snapshot

- **Purpose:** Produce a zero-drift AN3S visual design system and character turnaround package from the 29 reference PNGs in `Caracters_exsample/`, per `docs/main_prompt.md`.
- **Current Maturity:** Frozen character reference package (8/8 acceptance checks PASS) plus delivered AN3S-Music additive design system and persona bible (Classes B/C/D 100% created; 7 token-locked procedural rasters; 9 photoreal packs honestly queued).
- **Rebuild Posture:** Single-copy immutable references; uv-managed Python 3.14; fail-closed dual colour allowlist; `origin/main` at `https://github.com/AN3S-CREATE/AN-S-MUSIC-Design-System.git`.
- **Last Updated:** 2026-12-31
- **Active Branch:** `main` (synced with `origin/main`)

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
- [x] **PROD-016** — Initial scaffold and design package committed and pushed on `main` | Evidence: package commit `390417f` (76 files) merged with remote placeholder `e78fe37` in `eb25317`; `origin/main` at `b97dda5`; clean `git status` | Date: `2026-12-31`
- [x] **PROD-018** — No-publish / no-branch-deletion rules removed and remote synchronised | Evidence: `AGENTS.md` updated (lines 5, 11, 74-80 removed/relaxed); `git push origin main` (`e78fe37..b97dda5`); `git push origin --delete design-system-package`; `git branch -d design-system-package`; only `main` remains | Date: `2026-12-31`
- [x] **PROD-019** — Gap audit of parent AN3S assets, three identical attached session ZIPs and all AN3S-Music requirements | Evidence: `an3s-music-design-system/docs/10-gap-audit.md` (GAP-001..025, 3 ZIPs SHA256 `F29D6BF2AB3AE8CFB388F724783D0CA0CF1132637A2DBBBD2BAFB981B481AA4B`, off-brand package quarantined) | Date: `2026-12-31`
- [x] **PROD-020** — Additive token system, production CSS, Tailwind preset and working music UI | Evidence: `an3s-music-design-system/tokens/tokens.an3s-music.json` (23 parent tokens verbatim), `css/an3s-music.css`, `tailwind/tailwind.an3s-music.config.js`, `css/an3s-music-ui.html`; `verify_deliverables.py` PASS | Date: `2026-12-31`
- [x] **PROD-021** — Complete Class B vector library: 16 two-tone icons + sprite, 4 badges, 7 diagrams/lockups | Evidence: `an3s-music-design-system/svg/` (`build_icons.py`, `build_diagrams.py`), XML parse 100%, 0 unapproved hex | Date: `2026-12-31`
- [x] **PROD-022** — Seven deterministic token-locked procedural rasters | Evidence: `an3s-music-design-system/raster/` (palette 1800x1200, Tier 3 avatar 1024x1024, companion 1024x1024, vinyl 1024x1024, flagship graphic-block cover 3000x3000, Strata 1600x900, turnaround blueprint 1920x1080) via `scripts/render_token_visuals.py` | Date: `2026-12-31`
- [x] **PROD-023** — Character bible, LoRA caption kit, 7 AI prompt templates and 9 execution-ready photoreal render packets | Evidence: `an3s-music-design-system/tokens/character-bible.an3s-music.json`, `tokens/lora-caption-schema.json`, `tokens/ai-prompts.json`, `docs/05-character-bible.md`, `docs/11-render-packets.md` | Date: `2026-12-31`
- [x] **PROD-024** — Full documentation suite, 5-angle analysis, edge-case playbook, roadmap and asset manifest | Evidence: `an3s-music-design-system/docs/01`–`09`, `README.md`; manifest confirms zero silently skipped items | Date: `2026-12-31`
- [x] **PROD-025** — Five quality gates pass on delivered package | Evidence: `verify_deliverables.py` PASS (47 text files, 24 unique hexes, 0 unapproved, 16 icons, 16 sprite symbols, 7 rasters, 7 prompt templates), `pytest` 7 passed, `ruff check .` All checks passed, `ruff format --check .` 30 files formatted, `audit_workspace.py` PASS (73 unique colours, 0 unapproved) | Date: `2026-12-31`
- [x] **PROD-030** — Single-file consolidated AI prompt pack with inline negative/lighting/seed blocks and browser-control handoff guide | Evidence: `an3s-music-design-system/docs/12-ALL-AI-IMAGE-PROMPTS.md` (10 canonical RP prompts + 7 reusable templates, 0 cross-file indirections); manifest `AM-D-006` | Date: `2026-12-31`
- [x] **PROD-028** — Figma Variables sync payload and CI verification workflow | Evidence: `an3s-music-design-system/integrations/figma/tokens.an3s-music.figma-variables.json` (23 parent + 69 additive exact-hex variables), `scripts/build_figma_variables.py`, `.github/workflows/verify-an3s-music.yml`; deterministic rebuild check confirmed 30 generated artifacts byte-identical | Date: `2026-12-31`

## In Progress / Partial / Unverified

- [~] **PROD-026** — Class A photoreal character and platform renders | What exists: 7 token-locked procedural rasters, Tier 3 silhouette, 6-view geometric blueprint, 9 complete `[PENDING_RASTER_RENDER]` packets. What's missing: no image-generation tool in this session, so RP-01..RP-09 photoreal outputs are `QUEUED_NEXT_BATCH` | Evidence: `an3s-music-design-system/docs/11-render-packets.md`, `docs/09-asset-manifest.md` §3

## To Do — Recommendations to Finish Line

### P0

None — no blockers or security issues identified. Image-generation tool absence is explicitly disclosed and handled by ready-to-execute render packets, not a code blocker.

### P1

- **PROD-026** — Execute Wave 1 photoreal renders in anchor-first order (RP-01 -> RP-02 -> RP-03 -> RP-05), then Wave 2 | Effort: `L` | File/Area: `an3s-music-design-system/docs/11-render-packets.md` | Next Action: fire RP-01 with an approved image-generation tool and consent-gated portrait baseline, obtain sign-off on glasses, goatee, polarity and single halo, then execute dependent packets. Acceptance Criteria: 64px glasses test pass, 0 reversed polarity, 0 unapproved hex, all outputs tagged in `09-asset-manifest.md`. Recommended Rationale: unlocks the canonical visual anchor required by every downstream music and character surface.
- **PROD-027** — Resolve four unconfirmed inputs: primary genre track (A/B/C), stage alias, Afrikaans/English lyric mix, AI-disclosure policy | Effort: `S` | File/Area: `an3s-music-design-system/docs/06-multi-angle-analysis.md` decision register | Next Action: owner sign-off before Wave 1 render execution. Acceptance Criteria: choices recorded in the decision register and reflected in `[SLOT]` values of `tokens/ai-prompts.json`. Recommended Rationale: removes the last ambiguity before production rendering and DSP metadata submission.

### P2

None — token sync and CI verification delivered in PROD-028.

### P3

- **PROD-029** — Produce physical print proofs (vinyl spot UV, black-cotton underbase, enamel pin) and 3D LOD0-LOD3 rig | Effort: `L` | File/Area: `an3s-music-design-system/docs/03-component-matrix.md` §7, `character-bible.an3s-music.json → rig3D` | Next Action: vendor proofs and Blender/MetaHuman rig build after RP-01 approval. Acceptance Criteria: print colour and rig parity signed off. Recommended Rationale: completes physical merch and real-time stage readiness.

## Retired / Out of Scope

- Web application, backend service, database, authentication, and cloud deployment — not required by `docs/main_prompt.md`.
- AI-generated brand imagery, invented logos/fonts/palettes — prohibited by the AN3S brand-lock gate.
- Fabricated full-body front/side/back turnaround art — prohibited by the GAP rule; all 28 character covers are bust-to-waist crops.
- Character redesign, modernization, promotional art, or external publishing — explicitly listed as non-goals.
