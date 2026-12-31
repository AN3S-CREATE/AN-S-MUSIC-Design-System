# AGENTS.md — AN3S Character Design System Workspace

## 1. Project purpose

Turn the 29 reference PNGs in `Caracters_exsample/` into a zero-drift character design system and turnaround package according to `docs/main_prompt.md`: palette sheet, per-character front/side/back model sheets, standalone Markdown design document, and copy-paste image-model specification. Do not identify real people, invent missing views, or publish anything externally.

## 2. Technology stack

- Python 3.14 (managed by `uv`, `>=3.12`), isolated project-local `.venv/`, deterministic `uv.lock`.
- Pillow for exact pixel HEX sampling; pytest for smoke tests; ruff for lint/format.
- Git on branch `main`, local only (no remote, no commits without explicit authorisation).
- AN3S design-system token snapshot at `.an3s/tokens.json`; allowlist at `.an3s/brand-lock.md` (source commit `7d2a913`, branch `main`).
- No web framework, backend, database, authentication, or cloud deployment in this phase.

## 3. Architecture

See `docs/ARCHITECTURE.md`. Precedence: visible pixels in `Caracters_exsample/` > written GAP > text specification. If a sheet and text spec disagree, fix the text spec.

## 4. Directory conventions

- `Caracters_exsample/` — **READ ONLY**. Never modify, rename, or delete files here.
- `assets/brand/` — official AN3S assets copied byte-for-byte; never redraw, recolor, crop, or regenerate.
- `assets/reference/` — pointer to the immutable source folder.
- `assets/sheets/` — output target for palette and turnaround sheets.
- `.an3s/` — brand lock, exact token snapshot; treat as authoritative and read-only unless the upstream design system changes.
- `scripts/` — `palette_probe.py` (exact HEX sampling), `audit_workspace.py` (audit), `worktree-start.ps1` (worktree setup).
- `tests/` — minimal smoke tests for environment and brand integrity.
- `docs/` — `main_prompt.md` (original brief, do not overwrite), `ARCHITECTURE.md`, `LOCAL_DEVELOPMENT.md`.
- `PRODUCTION_LIST.md` — canonical progress tracker; update before finishing any run.

## 5. Coding standards

- Python 4-space indentation, UTF-8, LF endings, type hints on public helpers, `python -m` style imports.
- Respect `.editorconfig`; ruff rules `E,F,I,UP,B`, line length 100.
- Keep helpers small and deterministic; no hidden network calls in scripts.
- Documentation must describe actual implementation, never invented functionality.

## 6. Dependency management

- Use `uv sync --frozen` / `uv add <pkg>` only when a dependency is genuinely required; preserve `uv.lock`.
- Never install packages globally or into system Python.
- Never overwrite `.venv/` without inspecting it first.

## 7. Environment setup

```powershell
uv sync --frozen
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\python.exe scripts\audit_workspace.py
```

On hardlink failures across drives, use `uv sync --frozen --link-mode=copy`.

## 8. Build / generation commands

There is no compiled build in this phase. Sheet generation follows `docs/main_prompt.md` after the palette and style lock are frozen; outputs go to `assets/sheets/`.

## 9. Test and quality commands

```powershell
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\ruff.exe check .
.\.venv\Scripts\ruff.exe format --check .
.\.venv\Scripts\python.exe scripts\audit_workspace.py
```

All four must pass before claiming a change is complete.

## 10. Security, brand-lock, and privacy requirements

- **Fail-closed brand lock:** read `.an3s/brand-lock.md` before any visual element, hex value, SVG, badge, or styled diagram. Only exact values from `.an3s/tokens.json` are permitted. If the allowlist cannot be read, stop visual work and report a P0 blocker.
- No invented colours, gradients, fonts, logos, AI-generated brand imagery, or decorative assets.
- No secrets, credentials, real-person identification, or biographical facts.
- Never publish, send, or overwrite anything outside the workspace.

## 11. Git safety rules

- Inspect `git status` before changes; preserve existing history, branches, remotes, and uncommitted work.
- Do not commit, push, create remotes, or reset/hard-clean without explicit authorisation.
- Never force-push or delete branches.

## 12. Modification discipline and documentation

- Inspect existing files before modifying them; prefer small, targeted edits over refactoring.
- Require tests and the workspace audit after changes.
- Update `PRODUCTION_LIST.md` with verified evidence before finishing a run, and update `README.md` / `docs/` when configuration actually changes.
