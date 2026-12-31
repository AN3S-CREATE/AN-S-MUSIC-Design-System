# Local Development

## Environment

- OS: Windows 11 (AMD64), PowerShell 5.1
- Runtime: Python 3.14.9 in `.venv/` (managed by `uv 0.14.0`)
- Dependencies: `pillow==13.0.0`, `pytest==9.2.0`, `ruff==0.17.8` (locked in `uv.lock`)

## One-time setup

```powershell
uv sync --frozen
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\python.exe scripts\audit_workspace.py
```

If `uv` reports failed hardlinks (different drives for cache and project), use:

```powershell
uv sync --frozen --link-mode=copy
```

## Daily commands

| Task | Command |
| --- | --- |
| Activate shell | `.\.venv\Scripts\Activate.ps1` |
| Sample exact HEX | `.\.venv\Scripts\python.exe scripts\palette_probe.py "<png>" --top 12` |
| Sample one pixel | `.\.venv\Scripts\python.exe scripts\palette_probe.py "<png>" --point X,Y` |
| Sample a region | `.\.venv\Scripts\python.exe scripts\palette_probe.py "<png>" --box X1,Y1,X2,Y2 --top 20` |
| Run smoke tests | `.\.venv\Scripts\python.exe -m pytest` |
| Lint | `.\.venv\Scripts\ruff.exe check .` |
| Format check | `.\.venv\Scripts\ruff.exe format --check .` |
| Auto-format | `.\.venv\Scripts\ruff.exe format .` |
| Brand + reference audit | `.\.venv\Scripts\python.exe scripts\audit_workspace.py` |

## Git worktree support

`scripts/worktree-start.ps1` prepares a fresh worktree:

1. Reads `OPENCODE_WORKTREE_BASE` and `OPENCODE_WORKTREE_PATH` when provided by OpenCode; otherwise uses the current directory.
2. Creates a directory junction for `Caracters_exsample/` from the base repo if absent (no 67 MB duplication, source untouched).
3. Copies `assets/brand/` from the base repo if absent.
4. Runs `uv sync --frozen` inside the worktree for an isolated `.venv/`.
5. Runs `scripts/audit_workspace.py` to verify before work begins.

```powershell
powershell -ExecutionPolicy Bypass -File scripts/worktree-start.ps1
```

The script never deletes or overwrites existing worktree files, never commits or pushes, and does not modify OpenCode settings.

## Brand verification against the live design system

Set `AN3S_DESIGN_SYSTEM_PATH` to a local clone of `an3s-design-system` to make the audit compare every file in `assets/brand/` byte-for-byte against `project/assets/`:

```powershell
$env:AN3S_DESIGN_SYSTEM_PATH = 'C:\Users\creat\AppData\Local\Temp\opencode\an3s-design-system'
.\.venv\Scripts\python.exe scripts\audit_workspace.py
```
