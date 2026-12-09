# Quality gates: deterministic checks over prose rules

Checked 2026-12-09. Prose rules ("write clean code") are easy for agents to ignore; tools that exit non-zero are not. Wire these into CI and into `.devgio/stop-gate.json` (see below).

## JavaScript and TypeScript
| Check | Tool (latest seen) | License |
|---|---|---|
| Types | `tsc --noEmit` | Apache-2.0 |
| Lint and format | Biome 2.6 (MIT or Apache-2.0) or Oxlint 1.97 (MIT) or ESLint | as listed |
| Dead files, exports, dependencies | Knip 6.55 (ISC) or Fallow 3.5x (MIT, `npx fallow`) | as listed |
| Duplicate code | jscpd 5.4 (MIT) | MIT |
| CSS lint | Stylelint 18.2 (MIT) | MIT |
| Unit and component tests | Vitest | MIT |
| End-to-end and visual | Playwright | Apache-2.0 |
| Browser checks by agents | Chrome DevTools MCP 1.16 (Apache-2.0), agent-browser (Apache-2.0) | as listed |

## Python
Ruff (lint and format), mypy or pyright (types), pytest.

## Security (see reference 06)
Gitleaks for secrets, OSV-Scanner or Trivy for dependencies, Semgrep for code patterns.

## The DevGio stop gate (opt-in)
The plugin's Stop hook runs only when **the user** turns it on; a repository cannot turn it on by itself.
1. Create `.devgio/stop-gate.json`:
```json
{ "commands": ["npm run typecheck", "npm run lint", "npm test"], "timeoutSeconds": 240 }
```
2. Review it, then approve that exact file: `node "<plugin root>/scripts/hooks/stop-verify-gate.mjs" --approve .` (the hook prints the full command the first time it sees an unapproved file). The approval stores the project path and the file's SHA-256 in `~/.devgio/stop-gate-approved.json`; any edit revokes it.

Alternative: set `DEVGIO_STOP_GATE=1` in your own environment to run only the `typecheck`, `lint` and `test` scripts from `package.json`.
When Claude tries to finish and a command fails, the hook blocks once and shows the failure; it never blocks twice in a row (`stop_hook_active`). The time budget is capped at 280 seconds. Delete the file to turn it off.

## Verification rules
- A claim of "done", "fixed" or "passing" needs fresh command output from this session.
- Report the exact command and exit code. Say what was not run and why.
- Tests must fail before the fix and pass after it; tests that only restate the implementation do not count.

## AI-slop patterns to reject in review
- Div soup, wrappers with no purpose, invented APIs or options, unused helpers.
- Generic look: default purple gradients, hover-scale on every card, decorative uppercase labels.
- Comments that restate code; try/catch that swallows errors; TODOs left in shipped code.
- Placeholder icons or emoji where a real brand asset is needed (use official brand kits or SVGL and respect trademarks).

## Skills and agents (for skill-eval-doctor)
- `name` lowercase letters, digits, hyphens; matches its folder.
- `description` names what it does and when to use it, trigger words first; keep it under 1,024 characters for portability across agents (Claude Code truncates description plus `when_to_use` at 1,536).
- `SKILL.md` under 500 lines; details in `references/`, code in `scripts/`, templates in `assets/`, linked one level deep.
- Manual or side-effect workflows: `disable-model-invocation: true` (no context cost until called).
- Plugin agents: `permissionMode`, `hooks` and `mcpServers` are ignored; use `tools` and `disallowedTools`.
- Trigger evals: at least 4 should-trigger and 2 should-not-trigger prompts.
- Validate: `python scripts/validate.py` and `claude plugin validate .`.
