# Changelog

All notable changes to this project are documented here. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versions: [Semantic Versioning](https://semver.org/).

## [Unreleased]
### Added
- Open contribution setup: fork-and-pull-request guide, Code of Conduct, issue forms (bug, feature, outdated fact) and a pull request template.
- Impeccable (Apache-2.0) as a required companion for web design and web development: install steps in the README and the router skill. Not bundled.
- Eight agents: network-engineer, it-support-technician, seo-specialist, localization-specialist, performance-engineer, product-manager, scada-hmi-developer and ot-security-engineer.

### Changed
- Re-checked knowledge entries (10 Dec 2026): Next.js 16 caching model (Cache Components), pgBackRest maintenance status, Claude prompt caching multipliers, IEC 62443 and FFmpeg stream copy. ImageMagick syntax is still marked unverified.
- Knowledge citations replaced with primary sources where confirmed (10 Dec 2026): ESLint v9 flat config default, Sparkplug 3.0.0 specification, Zephyr MCUmgr and OTA pages, PostgreSQL continuous archiving, Expo docs, Plain Writing Act (Public Law 111-274), NIST CSWP 29 for PR.DS-11, Nygard 2011 on superseded ADRs, and the 1959 and 1962 PERT papers.
- Zephyr MCUboot signing and ImageMagick options (-resize, -quality, -strip) marked verified; CAN-SPAM penalty and 10-business-day opt-out added with a check date.
- Still unverified or secondary: ITIL impact and urgency matrix, unified namespace (vendor article quoting its originator), and the DIA rule on relative wording.
- ITIL: the impact and urgency matrix is no longer stated as ITIL text. The ITIL 4 incident management practice guide (2020) says evaluating impact and urgency is not prioritization; the matrix is labelled as common team practice (secondary copy).
- DIA: the rule on relative wording is attributed to a 2021 Army University Press report on DIA's application of ICD 203; DIA's own text was not found.

## [1.1.0] - 2026-12-09 (proposed, unreleased)

The version number is a proposal. The owner may change it before release.

Content was rewritten and condensed from the owner's DevGio AgentKit v0.6.0 experimental package and ported into the 1.0.0 plugin layout. It was not copied over the plugin. This entry makes no claim about the size of that package.

### Added
- 6 agents: `mobile-app-engineer`, `database-server-ops-engineer`, `security-operations-defender`, `authorized-security-tester`, `business-writer` and `ai-assurance-lead`. `authorized-security-tester` plans and reports only: no shell, no exploit code, and it needs a signed scope. `business-writer` drafts only.
- 7 router references: `13-javascript-web-engineering`, `14-mobile-apps`, `15-database-server-operations`, `16-security-operations-defense`, `17-ai-assurance`, `18-professional-writing` and `19-project-governance`.
- Fill-in templates under `skills/devgio-agentkit/assets/templates/` in five folders: `project`, `business`, `legal`, `security` and `open-source`.
- Dated research note `docs/research/2026-12-09-v1.1-dated-claims.md` and new rows in `docs/RESEARCH-LEDGER.md`.
- `tests/test_v11_port.py`.
- A section in `CREDITS.md` for the public sources cited by the new references.

### Changed
- Agents: 26 to 32. References: 13 to 20 (00 to 19). Tests: 75 in total (30 Python, 45 hook), up from 66.
- Version in the manifests, README, AGENTS.md and docs set to 1.1.0.

### Notes
- Live trigger evals were not run for this version. The tests check structure and script behavior, not how well a model follows the skills.
- Dated facts (release versions, advisories, standards) were checked on 2026-12-09 and carry confidence tags (V1, V2, V3, CONFLICT). The ATT&CK v20.1 date is marked CONFLICT. Re-check volatile facts before relying on them.
- Not ported: ChatGPT distribution, skills already consolidated in 1.0.0, v0.6.0 overlay installers, and any third-party plugin or MCP install. Those stay owner decisions.
- No third-party skill text is included. See `CREDITS.md`.
- Legal and compliance content stays general information, not legal advice. Review with a licensed attorney in Puerto Rico or the relevant US state.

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
