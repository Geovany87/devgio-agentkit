# Workflow: plan first, isolate in worktrees, verify before done

This is the DevGio operating loop. It works on its own and fits together with the [Superpowers](https://github.com/obra/superpowers) plugin (MIT, by Jesse Vincent) when that is installed. Where a step names a Superpowers skill, use it if available; otherwise follow the step as written.

## 1. Triage
| Path | When | What you skip |
|---|---|---|
| Fast | One obvious edit, low risk, verifiable at once | Plan, worktree |
| Standard | One specialty, a few files | Multi-agent coordination |
| Blueprint | Two or more specialties, client delivery, security, money, legal or physical systems | Nothing |

## 2. Understand intent (Superpowers: `brainstorming`)
Echo the request, find what is unsettled, ask only questions whose answers change what gets built. Write a short design: goals, non-goals, constraints, approach chosen and why.

## 3. Plan (Superpowers: `writing-plans`)
Break work into small tasks, each one reviewable diff. Record them in `prd.json`:
```json
{
  "project": "client-site",
  "tasks": [
    {"id": "T1", "title": "Contact form with validation", "owner": "mern-systems-architect",
     "acceptance": ["invalid email shows inline error", "submission stored and emailed", "tests pass"],
     "depends_on": [], "passes": false}
  ]
}
```
Lock shared decisions (schema, validation library, routing and auth, CSS approach, API style, folder layout) before parallel work.

## 4. Isolate (Superpowers: `using-git-worktrees`)
**Rule: never build on `main`.** One task, one branch, one worktree.
```bash
git check-ignore -q .worktrees || echo ".worktrees/" >> .gitignore
git worktree add .worktrees/T1 -b feat/T1
```
Agents that build code in this plugin declare `isolation: worktree`, so Claude Code gives them their own worktree automatically. Do not let two agents edit the same file at once.

## 5. Build test-first (Superpowers: `test-driven-development`)
Write the failing test, watch it fail, make it pass, refactor. For bugs, reproduce first (Superpowers: `systematic-debugging`).

## 6. Review (Superpowers: `requesting-code-review`)
`code-quality-reviewer` for correctness and simplicity; `security-ip-legal-auditor` when auth, data, dependencies, MCP or licenses changed.

## 7. Verify (Superpowers: `verification-before-completion`)
`qa-release-verifier` runs every check fresh. No "done" without exit-0 output for each check and evidence for each acceptance criterion. Then set `passes: true` in `prd.json` and append one line of learnings to `progress.txt`.

## 8. Finish (Superpowers: `finishing-a-development-branch`)
Merge or open a pull request, remove the worktree (`git worktree remove .worktrees/T1`), delete the branch when merged.

## Optional: fresh-context loop (Ralph pattern)
The "Ralph" technique (Geoffrey Huntley) runs the agent in a loop with a fresh context each time, using files as memory. The `prd.json` plus `progress.txt` variant comes from snarktank/ralph; Anthropic's official plugin for it is `ralph-loop` in claude-plugins-official.

`scripts/ralph-loop.ps1` (Windows) and `scripts/ralph-loop.sh` (macOS/Linux) in this skill run one task per iteration with `claude -p`. Safety:
- Only in a repository you have audited: headless runs skip the workspace trust prompt, so repository hooks run immediately.
- Clean git tree required; hard iteration cap; stops on the first non-zero exit.
- Default permission mode is `default` (asks or denies). Passing `acceptEdits` is your explicit choice. Never use `bypassPermissions` on a machine with secrets.

## Token budget habits
- Load references only when the task needs them; pass file paths to agents, not file contents.
- One task per session or loop iteration; start fresh contexts for unrelated work.
- Batch research up front; save findings to a dated note and reuse it.
