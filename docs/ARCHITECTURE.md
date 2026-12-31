# Architecture

## Project type

Design-system production workspace (asset-driven, single-author / AI-assisted). Not a web app, service, or API. There is no runtime server, database, authentication, or deployment pipeline in this phase.

## Source of truth precedence

Defined by `docs/main_prompt.md` and preserved verbatim:

1. Visible pixels in the image files inside `Caracters_exsample/`.
2. A written GAP when a view or detail is missing or inconsistent.
3. The text specification, which must describe the same facts as the sheets.

If a sheet and the text spec disagree, fix the text spec — never restyle a character to make them agree.

## Components

| Component | Location | Responsibility |
| --- | --- | --- |
| Immutable references | `Caracters_exsample/` | 29 PNGs, read-only source pixels |
| Brand lock | `.an3s/brand-lock.md`, `.an3s/tokens.json` | Fail-closed palette, typography, official asset allowlist |
| Official brand assets | `assets/brand/` | Byte-for-byte copies from `an3s-design-system` commit `7d2a913` |
| Palette probe | `scripts/palette_probe.py` | Lossless exact-HEX sampling and region statistics |
| Workspace audit | `scripts/audit_workspace.py` | Reference readability, asset fidelity, hex allowlist compliance |
| Output sheets | `assets/sheets/` | Frozen `palette.png`, `character-01.png`, `character-02.png`, exact `reference_palette.json` |
| Sheet builder | `scripts/build_sheets.py` | Deterministic Pillow renderer of reference pixel crops, guides, GAP panels and labels |
| Documentation | `docs/`, `AGENTS.md`, `README.md` | Studio design document, image-model spec, agent rules |

## Key decisions

- **Python + Pillow + uv:** the brief requires exact pixel HEX values and readable PNG handling across 29 ~2.5 MB files. Pillow reads pixels losslessly; `uv` gives an isolated reproducible `.venv` and `uv.lock` without global installs.
- **No quantization in palette probe:** reporting exact pixel RGB/HEX avoids presenting estimates as exact; approximate values must be labelled explicitly in the final specification.
- **Brand assets copied byte-for-byte:** official logos/icons/imagery are never redrawn, recoloured, traced, or regenerated.
- **Reference folder not duplicated:** worktrees use a directory junction to the base `Caracters_exsample/` so source pixels stay single-copy and unmodified.
- **No unnecessary infrastructure:** no containers, microservices, frontend framework, or cloud resources; the deliverable is a design package plus lightweight verification tooling.
- **Git initialised locally on `main`, no commit or remote:** user authorisation is required before committing or pushing.

## Validation strategy

`tests/test_workspace.py` plus `scripts/audit_workspace.py` verify reference readability, official asset integrity, dual allowlist compliance (AN3S brand tokens + frozen exact pixel samples with source-file provenance), swatch parity across both Markdown specs, output sheet existence, and probe formatting. Visual output acceptance checks are defined in `docs/main_prompt.md` § Acceptance checks and are recorded in both specification documents.

## Package decisions

- **Two characters, sequential labels:** the 28 cover PNGs show the same two distinct adult male figures simultaneously; file 3 is a standalone signature graphic, not a character.
- **Exact pixel samples, no approximations:** 46 grouped swatches are lossless reads from named source regions, with the official AN3S token allowlist kept separate for brand assets.
- **GAP over invention:** all covers are bust-to-waist crops; full-body front, true 90-degree side, full-detail back and lower-body landmarks are explicitly marked GAP, with real back-silhouette crops included only as evidence.
- **Frame-conflict policy:** `Rainlit Window Romance.png` wins as canonical measurement frame; `Let Your Guard Down.png` wins the dog-tag wearer conflict. Conflicting frames are recorded in the assumption ledger, never averaged.
