<#
.SYNOPSIS
  DevGio fresh-context task loop (Ralph pattern) for Windows PowerShell 5.1+ or pwsh.

.DESCRIPTION
  Runs `claude -p` once per iteration. Each run reads AGENTS.md or CLAUDE.md, prd.json and the
  tail of progress.txt, completes ONE task with passes=false in its own git worktree, verifies it,
  marks it passed and appends a learning line. The loop stops when all tasks pass, on the first
  failure, or at -MaxIterations.

  SAFETY: headless runs skip Claude Code's workspace-trust prompt, so repository hooks run at once.
  Only use this in a repository you have audited. A clean git tree is required.

.EXAMPLE
  powershell -NoProfile -File .\ralph-loop.ps1 -MaxIterations 5
  powershell -NoProfile -File .\ralph-loop.ps1 -PermissionMode acceptEdits   # your explicit choice
#>
param(
  [ValidateRange(1, 50)][int]$MaxIterations = 5,
  [ValidateSet("default", "acceptEdits", "plan")][string]$PermissionMode = "default"
)
$ErrorActionPreference = "Stop"

if (-not (Test-Path "prd.json")) { throw "prd.json not found in $(Get-Location)." }
if (-not ((Test-Path "AGENTS.md") -or (Test-Path "CLAUDE.md"))) { throw "Need AGENTS.md or CLAUDE.md in the repo root." }
if (-not (Get-Command claude -ErrorAction SilentlyContinue)) { throw "Claude Code CLI 'claude' is not on PATH." }
$dirty = git status --porcelain
if ($LASTEXITCODE -ne 0) { throw "Not a git repository." }
if ($dirty) { throw "Working tree is not clean. Commit or stash first." }
if (-not (Test-Path "progress.txt")) { New-Item -ItemType File -Path "progress.txt" | Out-Null }

$prompt = @'
Use the devgio-agentkit skill. Read AGENTS.md (or CLAUDE.md), prd.json and the last 30 lines of progress.txt.
Pick the single highest-priority task with "passes": false whose depends_on tasks all pass.
Create a git worktree for it (.worktrees/<id>, branch feat/<id>), implement it test-first, and run every
check named in its acceptance criteria. Only if all checks pass: commit in the worktree, merge to the main
branch, remove the worktree, set "passes": true for that task in prd.json, append one line of learnings to
progress.txt, and commit those two files. If anything fails, leave passes=false, append the failure to
progress.txt, and exit with an error. Do exactly one task, then stop.
'@

for ($i = 1; $i -le $MaxIterations; $i++) {
  $prd = Get-Content "prd.json" -Raw | ConvertFrom-Json
  $remaining = @($prd.tasks | Where-Object { -not $_.passes }).Count
  if ($remaining -eq 0) { Write-Host "All tasks pass. Loop complete." -ForegroundColor Green; exit 0 }
  Write-Host "=== Iteration $i of $MaxIterations ($remaining task(s) left) ===" -ForegroundColor Cyan
  claude -p $prompt --permission-mode $PermissionMode
  if ($LASTEXITCODE -ne 0) { Write-Warning "Iteration $i exited with code $LASTEXITCODE. Stopping."; exit $LASTEXITCODE }
}
Write-Host "Reached MaxIterations ($MaxIterations). Review progress.txt." -ForegroundColor Yellow
