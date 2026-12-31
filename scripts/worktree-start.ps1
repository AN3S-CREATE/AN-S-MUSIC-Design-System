# Non-destructive startup script for OpenCode Git worktrees.
# Uses OPENCODE_WORKTREE_BASE and OPENCODE_WORKTREE_PATH when provided by the
# OpenCode execution context; otherwise falls back to the current directory.
# Run with: powershell -ExecutionPolicy Bypass -File scripts/worktree-start.ps1

$ErrorActionPreference = 'Stop'

$Base = if ($env:OPENCODE_WORKTREE_BASE) { $env:OPENCODE_WORKTREE_BASE } else { (Get-Location).Path }
$Target = if ($env:OPENCODE_WORKTREE_PATH) { $env:OPENCODE_WORKTREE_PATH } else { (Get-Location).Path }

if (-not (Test-Path $Base)) { throw "Worktree base not found: $Base" }
if (-not (Test-Path $Target)) { throw "Worktree path not found: $Target" }

Write-Output "Base:   $Base"
Write-Output "Target: $Target"

# Link the immutable reference folder read-only-style via a directory junction
# so worktrees do not duplicate 67 MB of source PNGs.
$RefSource = Join-Path $Base 'Caracters_exsample'
$RefTarget = Join-Path $Target 'Caracters_exsample'
if ((Test-Path $RefSource) -and -not (Test-Path $RefTarget)) {
    New-Item -ItemType Junction -Path $RefTarget -Target $RefSource | Out-Null
    Write-Output "Linked reference folder: $RefTarget"
}

# Copy official brand assets into a fresh worktree if absent.
$BrandSource = Join-Path $Base 'assets\brand'
$BrandTarget = Join-Path $Target 'assets\brand'
if ((Test-Path $BrandSource) -and -not (Test-Path $BrandTarget)) {
    Copy-Item -Path $BrandSource -Destination $BrandTarget -Recurse
    Write-Output "Copied official brand assets: $BrandTarget"
}

Push-Location $Target
try {
    uv sync --frozen
    if ($LASTEXITCODE -ne 0) { throw "uv sync failed in $Target" }
    .\.venv\Scripts\python.exe scripts/audit_workspace.py
    if ($LASTEXITCODE -ne 0) { throw "workspace audit failed in $Target" }
} finally {
    Pop-Location
}

Write-Output "Worktree ready. Activate with: .\.venv\Scripts\Activate.ps1"
