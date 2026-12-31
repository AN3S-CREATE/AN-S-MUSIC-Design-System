# AN-S-MUSIC-Design-System
AN#S-MUSIC Design System

# AN3S Character Design System Workspace

Workspace for turning the 29 character reference PNGs in `Caracters_exsample/` into a production-ready, zero-drift visual design system and character turnaround package, as specified in [docs/main_prompt.md](docs/main_prompt.md).

The design package is **frozen and delivered**: one palette sheet, two per-character front/side/back sheets, a standalone studio design document, and a copy-paste image-model specification. All colours are exact pixel samples from `Caracters_exsample/`; every view not present in the references is marked `GAP` rather than invented.

## Project purpose

- Read every readable image in `Caracters_exsample/` as the single source of truth.
- Freeze an exact HEX palette and rendering lock before drawing any turnaround sheet.
- Produce one front/side/back model sheet per distinct character plus one palette sheet in `assets/sheets/`.
- Write the studio design document and image-model specification from the sheets, with zero mismatch and an explicit assumption ledger.
- Preserve `Caracters_exsample/` untouched and never identify a real person.

## Technology stack

| Layer | Choice | Reason |
| --- | --- | --- |
| Language | Python 3.14 (managed by `uv`, `>=3.12`) | Pixel-accurate PNG inspection and reproducible scripts |
| Imaging | Pillow 13 | Exact lossless HEX sampling and image verification |
| Testing | pytest 9 | Workspace and brand-lock smoke tests |
| Lint / format | ruff 0.17 | Static analysis and formatting |
| Package manager | `uv` with `uv.lock` | Isolated project-local `.venv`, deterministic installs |
| Version control | Git (`main`), no remote | Local history only until authorised |
| Brand tokens | AN3S design system snapshot at `.an3s/tokens.json`, `.an3s/brand-lock.md` | Fail-closed colour and asset allowlist |

No web framework, backend, database, or cloud service is required for this stage.

## Prerequisites

- Windows 11 (AMD64) — also portable to macOS/Linux with PowerShell Core or equivalent commands.
- `uv` (installed at `C:\Users\creat\.local\bin\uv.exe` on this machine).
- Git 2.55+ (installed).
- Optional: local clone of `https://github.com/AN3S-CREATE/an3s-design-system.git`, pointed to by `AN3S_DESIGN_SYSTEM_PATH`, for byte-for-byte asset comparison.

## Installation and environment setup

```powershell
uv sync --python 3.14
```

`uv sync` creates `.venv/` inside the project and installs dependencies from `uv.lock` without touching global Python packages. `.venv/` is excluded from Git.

Activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Or run tools directly without activation:

```powershell
.\.venv\Scripts\python.exe scripts\audit_workspace.py
```

## Environment variables

Copy `.env.example` to `.env.local` if you need local overrides. No credentials are defined or required.

| Variable | Purpose | Default |
| --- | --- | --- |
| `AN3S_DESIGN_SYSTEM_PATH` | Local clone of the AN3S design system for asset comparison | unset (uses `.an3s/` snapshot) |
| `AN3S_REFERENCE_DIR` | Immutable reference folder | `Caracters_exsample` |
| `AN3S_OUTPUT_DIR` | Generated sheet output folder | `assets/sheets` |

## Development commands

```powershell
# Install / refresh isolated dependencies
uv sync --frozen

# Exact HEX sampling from a reference image
.\.venv\Scripts\python.exe scripts\palette_probe.py "Caracters_exsample\Let Your Guard Down.png" --top 12
.\.venv\Scripts\python.exe scripts\palette_probe.py "Caracters_exsample\Let Your Guard Down.png" --point 100,100
.\.venv\Scripts\python.exe scripts\palette_probe.py "Caracters_exsample\Let Your Guard Down.png" --box 0,0,512,512 --top 20

# Rebuild the frozen palette and character sheets from source pixels
.\.venv\Scripts\python.exe scripts\build_sheets.py

# Regenerate one character sheet without touching the other passed sheets
.\.venv\Scripts\python.exe scripts\build_sheets.py --only character-01

# Verify references, brand assets, colour allowlists, and spec parity
.\.venv\Scripts\python.exe scripts\audit_workspace.py

# Tests, linting, formatting
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\ruff.exe check .
.\.venv\Scripts\ruff.exe format --check .
.\.venv\Scripts\ruff.exe format .
```

## Project structure

```text
.an3s/                 Verified Brand Allowlist + exact tokens.json snapshot
  brand-lock.md        Commit SHA, palette, typography, official assets, rules
  tokens.json          Byte-identical snapshot of design-system project/tokens.json
assets/
  brand/               Official AN3S assets copied byte-for-byte (Logos, Icons, Imagery)
  reference/           Pointer to the immutable source folder
  sheets/              Frozen palette.png, character-01.png, character-02.png, reference_palette.json
Caracters_exsample/    29 reference PNGs — READ ONLY, never modify
docs/
  main_prompt.md       Original project brief (pre-existing, unmodified)
  CHARACTER_DESIGN_SYSTEM.md  Studio design document (palette, style lock, characters, ledger, self-audit)
  IMAGE_MODEL_SPEC.md  Copy-paste image-model specification (same HEX groups and gaps)
  ARCHITECTURE.md      Architecture and decisions
  LOCAL_DEVELOPMENT.md Environment, commands, worktree support
scripts/
  palette_probe.py     Exact pixel HEX sampler
  build_sheets.py      Deterministic palette and character sheet generator
  audit_workspace.py   Reference, brand-asset, dual allowlist, and spec-parity audit
  worktree-start.ps1   OpenCode worktree startup (isolated .venv + linked references)
tests/
  test_workspace.py    Initialisation smoke tests
AGENTS.md              AI coding agent instructions
PRODUCTION_LIST.md     Canonical progress and next-action tracker
pyproject.toml         Python project metadata, dependencies, pytest/ruff config
uv.lock                Deterministic dependency lockfile
```

## Troubleshooting

- **`uv sync` fails to hardlink:** cache and project are on different drives. Run `uv sync --link-mode=copy` on this machine.
- **Audit reports unapproved colour:** remove the off-brand value and use only `.an3s/brand-lock.md` entries; re-run `scripts/audit_workspace.py`.
- **Audit reports unreadable reference:** check the file against `docs/main_prompt.md` edge cases; reject that file and continue with readable ones. Never overwrite files in `Caracters_exsample/`.
- **Worktree missing references:** run `powershell -ExecutionPolicy Bypass -File scripts/worktree-start.ps1` from the worktree root.

## Brand-lock and safety

All visual work is governed by `.an3s/brand-lock.md` (source commit `7d2a913`, branch `main`). Do not invent colours, fonts, logos, or AI brand imagery. No secrets or credentials are in scope.

## AN3S-Music Design System & Persona Bible (additive package)

`an3s-music-design-system/` is the additive AN3S-Music sub-brand extension built on the verified parent Neon Night tokens. It contains W3C design tokens, production CSS, a Tailwind preset, 16 two-tone music icon SVGs, explicit and AI-disclosure badges, Strata/Chaos Gap/vinyl/lighting vectors, a working HTML/CSS music UI prototype, 7 token-locked procedural rasters, the machine-readable character bible, a LoRA captioning kit, 7 copy-paste AI prompt templates, and 9 execution-ready `[PENDING_RASTER_RENDER]` packets for photoreal assets.

```powershell
.\.venv\Scripts\python.exe an3s-music-design-system\scripts\verify_deliverables.py
```

Start at `an3s-music-design-system/README.md`; full inventory in `an3s-music-design-system/docs/09-asset-manifest.md`.

