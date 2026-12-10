# DevGio AgentKit

**A studio of specialist agents for Claude Code: plan first, build in git worktrees, verify before done.**

DevGio AgentKit is an open-source Claude Code plugin by Geovany Cardoza Velez (DevGio). It adds 32 focused agents, one router skill with 20 on-demand references, ready-to-fill templates, three slash commands and two safety hooks. It was built with Claude (Anthropic's Claude Code) and a large amount of research: every domain reference was checked against official documentation and primary sources, dated, and tagged with a confidence level (see [docs/RESEARCH-LEDGER.md](docs/RESEARCH-LEDGER.md)). It covers the work a small software and design studio does every week: web and mobile apps, databases and servers, logos and brands, client quotes for Puerto Rico and the US mainland, ads and short video, security reviews and defense, AI assurance, professional writing, industrial and embedded engineering, and R&D experiments.

[![CI](https://github.com/Geovany87/devgio-agentkit/actions/workflows/ci.yml/badge.svg)](https://github.com/Geovany87/devgio-agentkit/actions/workflows/ci.yml)
License: MIT · Version 1.1.0 (proposed, unreleased; 1.0.0 is the last release)

## Install

In Claude Code:

```
/plugin marketplace add Geovany87/devgio-agentkit
/plugin install devgio-agentkit@devgio
```

Or from a terminal:

```bash
claude plugin marketplace add Geovany87/devgio-agentkit
claude plugin install devgio-agentkit@devgio
```

Other agents (Codex, Cursor, Gemini CLI and others) can install the router skill with the open Agent Skills CLI: `npx skills add Geovany87/devgio-agentkit`. They also read this repo's `AGENTS.md`.

**Recommended companion:** [Superpowers](https://github.com/obra/superpowers) (MIT). DevGio's workflow uses its brainstorming, planning, worktree, test-first and verification skills when they are installed, and follows the same steps on its own when they are not.

**Required for web work:** [Impeccable](https://impeccable.style) (Apache-2.0). Every web page, landing page, dashboard and design-system task loads its skill first, and no web UI is called done without its critique or audit. Install it with `npx impeccable install` (add `--global` to install it for every project), then run `/impeccable init` once per project. This kit does not bundle Impeccable; install it under its own license.

## What you get

### The workflow (applies to everything except one-line fixes)
1. **Triage:** Fast, Standard or Blueprint path.
2. **Understand, then plan:** tasks with acceptance criteria in `prd.json`.
3. **Worktrees are mandatory:** never build on `main`; one task, one branch, one worktree.
4. **Test first**, then review.
5. **Verify before done:** fresh, passing command output for every check.

### Mandatory deliverables
- Every **logo** ships with a **12x12 Logo Design Blueprint** (grid, clear space, minimum sizes, color tokens with contrast, monochrome, exports) and a **Licensing and Rights Check** (trademark searches, fonts, media, open-source and client IP terms).
- Every **quote** shows **Puerto Rico and US mainland** rate tiers, PERT estimates, pass-through costs and three options.

### Agents (32)
Agents are namespaced `devgio-agentkit:<name>`. Claude picks them automatically from their descriptions, or you can ask for one by name.

| Area | Agents |
|---|---|
| Orchestration | studio-director-orchestrator, triage-router, blueprint-architect, skill-eval-doctor |
| Brand and design | logo-design-blueprint, licensing-rights-check, ux-ui-product-designer |
| Engineering | mern-systems-architect, frontend-a11y-verifier, cinematic-3d-web-engineer (opt-in only), data-ai-engineer, devops-cloud-engineer, mobile-app-engineer, database-server-ops-engineer |
| Business and marketing | project-pricing-quoter, client-outreach-coordinator (drafts only), shorts-ads-growth-lead, media-photo-video-editor, business-writer (drafts only) |
| Industrial and embedded | industrial-automation-cnc-lead, embedded-electronics-engineer, industrial-ml-historian-architect |
| Security and quality | security-ip-legal-auditor, qa-release-verifier, code-quality-reviewer, security-operations-defender, authorized-security-tester (planning and reporting only: no shell, needs a signed scope), ai-assurance-lead |
| R&D and knowledge | rd-sim-router, research-intelligence-analyst, docs-oss-writer, learning-curriculum-advisor |

Builder agents run in their own git worktree (`isolation: worktree`). Reviewers and verifiers are read-only by tool list.

### Skills and commands
- `devgio-agentkit`: the router skill. It loads only the reference a task needs. The 20 references (00 to 19) cover routing, web engineering, logo and licensing, pricing, ads and print, industrial, security and MCP, R&D simulation, workflow, quality gates, outreach compliance, research method, open-source release, JavaScript web engineering, mobile apps, database and server operations, security operations and defense, AI assurance, professional writing and project governance.
- Templates: fill-in starters under `skills/devgio-agentkit/assets/templates/` for project records (charter, status, work log, ADR, release checklist), business writing, legal and IP records, security (test scope, finding, incident) and open-source files. Drafts are labeled as not approved until the owner and, for legal items, a licensed attorney review them.
- `/devgio-agentkit:quote <project>`: a client quote.
- `/devgio-agentkit:logo <business>`: a logo with its blueprint and rights check.
- `/devgio-agentkit:ship-check`: the full verification gate on the current branch.

### Hooks
- **Auto-activation (always on):** at session start the plugin adds a short routing brief, so whenever you ask Claude to create, build, design, fix, price or ship something it loads the DevGio router and brings in the right agents without being asked. All agents are marked "use proactively" (except the opt-in 3D agent). Turn it off with `DEVGIO_AUTOLOAD=0`.
- **Guard (always on, Bash and PowerShell):** blocks edits to `.env`, keys and certificates, TLS-verification bypasses, and recursive deletes of root, home or wildcard paths.
- **Stop gate (opt-in, approved by you):** add `.devgio/stop-gate.json` with your check commands and approve it once (the hook prints the command). Claude then cannot finish while they fail. A cloned repository cannot turn the gate on by itself, and editing the file revokes approval. It blocks at most once per turn.

Hooks run with `node` (exec form, no shell), so they behave the same on Windows, macOS and Linux. Node 18 or later must be on your PATH.

### R&D simulation, honestly
`rd_sim_router.py` (Python standard library only) minimizes test suites and solves small optimization problems, then prints compact JSON. Quantum-inspired Simulated Bifurcation is an optional tier and is always compared with a classical baseline. No study shows quantum methods beating good classical solvers on these problems, and the docs say so.

## Status and limits
- Validated by `scripts/validate.py`, 75 automated tests (30 Python, 45 hook) and `claude plugin validate`. These check structure and behavior of the scripts and hooks. They do not measure how well a model follows the skills. Live trigger evals have not been run for 1.1.0 and are on the roadmap (`skills/devgio-agentkit/evals/trigger-evals.json`).
- `authorized-security-tester` only plans and reports. It has no shell and writes no exploit code. Testing needs a signed scope for systems you are allowed to test.
- Facts with dates (prices, platform rules, standards, tool versions) were checked on 2026-12-09 and carry confidence tags. Re-check volatile facts before relying on them.
- Legal, tax and compliance content is general information, not legal advice. Review it with a licensed attorney in Puerto Rico or the relevant US state.

## Develop

```bash
python -m pip install pyyaml
python scripts/validate.py
python -m unittest discover -s tests -v
node --test tests/hooks.test.mjs
python scripts/agents_src.py --check    # agents/ is generated from scripts/agents_src.py
python scripts/sync_mirrors.py --check  # .agents/skills mirror
claude plugin validate .
```

## Contribute
This project is open to every developer. Fork it, improve an agent or a reference, update a fact that changed, or add a skill, then open a pull request. Start with a [`good first issue`](https://github.com/Geovany87/devgio-agentkit/labels/good%20first%20issue), ask in [Discussions](https://github.com/Geovany87/devgio-agentkit/discussions), and read [CONTRIBUTING.md](CONTRIBUTING.md). Test your change locally with `claude --plugin-dir .`.

See [CONTRIBUTING.md](CONTRIBUTING.md), [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) and [docs/COMPARISON-WITH-SUPERPOWERS.md](docs/COMPARISON-WITH-SUPERPOWERS.md).

## Credits
Created by **Geovany Cardoza Velez (DevGio)**, researched and built with Claude Code (Anthropic). Built on open standards and inspired by open-source work. See [CREDITS.md](CREDITS.md) for every upstream project and license.
