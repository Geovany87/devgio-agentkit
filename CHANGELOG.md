# Changelog

All notable changes to this project are documented here. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versions: [Semantic Versioning](https://semver.org/).

## [Unreleased]
### Added
- Open contribution setup: fork-and-pull-request guide, Code of Conduct, issue forms (bug, feature, outdated fact) and a pull request template.

## [1.0.0] - 2026-12-09

First public release, rebuilt as a Claude Code plugin and replacing the unpublished v0.4.0 and v0.5.0 drafts.

### Added
- Claude Code plugin and marketplace manifests (`/plugin marketplace add Geovany87/devgio-agentkit`).
- 26 agents with trigger-style descriptions, least-privilege tool lists and worktree isolation for builders, all generated from `scripts/agents_src.py`.
- `devgio-agentkit` router skill with 13 on-demand references, research-checked on 2026-12-09 with confidence tags.
- Auto-activation: a SessionStart routing brief (opt out with `DEVGIO_AUTOLOAD=0`) and "use proactively" agent descriptions.
- Slash commands `quote`, `logo` and `ship-check`.
- Cross-platform Node hooks: a PreToolUse guard for Bash and PowerShell (secret files, TLS bypass, root and home deletes) and a Stop verification gate that runs only after the user approves the project config (SHA-256 pinned), with loop protection.
- `rd_sim_router.py`: classical-first test-suite minimization and QUBO solving, with an optional Simulated Bifurcation tier compared against a baseline.
- Fresh-context task loop scripts for PowerShell and Bash.
- `AGENTS.md`, Cursor rule, Gemini CLI settings and extension manifest, and an `.agents/skills` mirror for other agents.
- Validator, 66 tests, CI on Ubuntu and Windows with SHA-pinned actions, and a weekly link check.

### Changed
- Consolidated 42 mostly template skills into one router skill plus references, and 93 thin agent profiles into 26 agents.
- License changed from proprietary to MIT.

### Removed
- Duplicate `.claude/skills` mirrors, per-skill YAML manifests and generic placeholder playbooks.
- Claims that could not be verified (for example quantum advantage for design work and unsourced hourly rates).
