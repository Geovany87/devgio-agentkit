# Architecture

```
.claude-plugin/         plugin.json, marketplace.json, icon.png
agents/                 32 agents (generated from scripts/agents_src.py)
skills/
  devgio-agentkit/      router skill: SKILL.md, references/ (00-19), scripts/, evals/, assets/ (grid, templates/)
  quote/ logo/ ship-check/   user-only slash commands (no context cost)
hooks/hooks.json        PreToolUse guard + opt-in Stop gate (node exec form)
scripts/
  hooks/                pre-tool-guard.mjs, stop-verify-gate.mjs
  agents_src.py         single source of truth for agents/
  sync_mirrors.py       copies the router skill to .agents/skills/ for other agents
  validate.py           structural validator used by CI
.agents/skills/         mirror for Codex, Cursor, Gemini CLI and the skills CLI
AGENTS.md, CLAUDE.md, .cursor/rules/, .gemini/, gemini-extension.json
tests/                  unittest (Python) and node:test suites
```

## Design choices
- **One router skill, many references.** Only the SKILL.md description sits in context. References load when a task needs them (progressive disclosure), so 20 references cost about one skill's worth of context.
- **Templates are assets, not context.** Fill-in starters sit under `assets/templates/` (project, business, legal, security, open-source) and load only when a reference points to one.
- **Planning agents get no shell.** `authorized-security-tester` has no Bash or PowerShell and writes plans and reports only. Testing needs a signed scope.
- **Agents for roles, skills for knowledge.** Each agent has a narrow job, a least-privilege tool list and a model tier. Read-only reviewers use `disallowedTools`, because plugin agents ignore `permissionMode`.
- **Builders get worktrees.** `isolation: worktree` gives each builder agent its own checkout.
- **Hooks are portable.** Exec-form `node` commands avoid shell differences between PowerShell, Git Bash and POSIX shells. The guard fails open on malformed input so a hook bug never bricks a session; the Stop gate runs only after the user approves a project's config (hash-pinned) or sets `DEVGIO_STOP_GATE=1`, and blocks at most once per turn.
- **Classical first.** `rd_sim_router.py` solves exactly when the problem is small, uses annealing or a greedy cover when it is large, and only then tries the optional Simulated Bifurcation tier, always reporting the classical baseline next to it.
- **Generated files are checked.** CI fails if `agents/` or the `.agents/skills` mirror drift from their sources.
