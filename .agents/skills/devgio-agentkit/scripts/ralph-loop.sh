#!/usr/bin/env bash
# DevGio fresh-context task loop (Ralph pattern) for macOS, Linux and Git Bash.
# One task per `claude -p` run; stops when all prd.json tasks pass, on the first failure,
# or at MAX_ITERATIONS. SAFETY: headless runs skip the workspace-trust prompt, so repo
# hooks run at once. Only use in an audited repository with a clean git tree.
#
# Usage: ./ralph-loop.sh [max_iterations=5] [permission_mode=default|acceptEdits|plan]
set -euo pipefail

MAX_ITERATIONS="${1:-5}"
PERMISSION_MODE="${2:-default}"
case "$PERMISSION_MODE" in default|acceptEdits|plan) ;; *) echo "bad permission mode" >&2; exit 2;; esac
[[ "$MAX_ITERATIONS" =~ ^[0-9]+$ ]] && (( MAX_ITERATIONS >= 1 && MAX_ITERATIONS <= 50 )) || { echo "max iterations 1-50" >&2; exit 2; }

[ -f prd.json ] || { echo "prd.json not found" >&2; exit 1; }
[ -f AGENTS.md ] || [ -f CLAUDE.md ] || { echo "Need AGENTS.md or CLAUDE.md" >&2; exit 1; }
command -v claude >/dev/null || { echo "claude CLI not on PATH" >&2; exit 1; }
command -v python3 >/dev/null || command -v python >/dev/null || { echo "python needed to read prd.json" >&2; exit 1; }
[ -z "$(git status --porcelain)" ] || { echo "Working tree is not clean" >&2; exit 1; }
touch progress.txt
PY="$(command -v python3 || command -v python)"

PROMPT='Use the devgio-agentkit skill. Read AGENTS.md (or CLAUDE.md), prd.json and the last 30 lines of progress.txt.
Pick the single highest-priority task with "passes": false whose depends_on tasks all pass.
Create a git worktree for it (.worktrees/<id>, branch feat/<id>), implement it test-first, and run every
check named in its acceptance criteria. Only if all checks pass: commit in the worktree, merge to the main
branch, remove the worktree, set "passes": true for that task in prd.json, append one line of learnings to
progress.txt, and commit those two files. If anything fails, leave passes=false, append the failure to
progress.txt, and exit with an error. Do exactly one task, then stop.'

for (( i=1; i<=MAX_ITERATIONS; i++ )); do
  remaining="$("$PY" -c 'import json;print(sum(1 for t in json.load(open("prd.json"))["tasks"] if not t.get("passes")))')"
  if [ "$remaining" -eq 0 ]; then echo "All tasks pass. Loop complete."; exit 0; fi
  echo "=== Iteration $i of $MAX_ITERATIONS ($remaining task(s) left) ==="
  claude -p "$PROMPT" --permission-mode "$PERMISSION_MODE" || { rc=$?; echo "Iteration $i exited with $rc. Stopping." >&2; exit "$rc"; }
done
echo "Reached MAX_ITERATIONS ($MAX_ITERATIONS). Review progress.txt."
