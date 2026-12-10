# Project governance: ledger, decisions, risks, release, IP and legal spotting

Files are the project's memory. A new agent has no memory of earlier chats, so it reads the ledger first. If a file is missing, say so. Do not invent past decisions.

## Route
| Need | Route to |
|---|---|
| Two or more specialties, or who owns what | `studio-director-orchestrator` |
| README, CHANGELOG, CREDITS, CONTRIBUTING, notices, release notes | `docs-oss-writer` |
| License, font, image, dataset and trademark questions | `licensing-rights-check` |
| Security, dependency and IP/legal audit before release | `security-ip-legal-auditor` |

## The project ledger
Keep these in the repo (a `project/` folder works). Never store secrets or needless personal data in them.
| File | Holds | Template |
|---|---|---|
| `PROJECT-CHARTER.md` | goal, scope, owner, authorization, where clients are | [charter](../assets/templates/project/PROJECT-CHARTER.md) |
| `prd.json` and `progress.txt` | tasks with acceptance checks, one learning line per finished task (see `08-workflow-superpowers-worktrees.md`) | none |
| `PROJECT-STATUS.md` | state now, blockers, last verified run, next step | [status](../assets/templates/project/PROJECT-STATUS.md) |
| `WORK-LOG.md` | one row per meaningful step with evidence and result | [work log](../assets/templates/project/WORK-LOG.md) |
| `DECISIONS/ADR-NNN.md` | one decision each, with options and rollback | [ADR](../assets/templates/project/ADR.md) |
| `RISK-REGISTER.md` | risk, likelihood, impact, owner, response, status | table below |
| Release docs | changelog, notes, checklist | [release checklist](../assets/templates/project/RELEASE-CHECKLIST.md) |

Handoff: update status, next action, blocker, owner and the date before you stop.

## Decisions (ADRs)
Write an ADR when a choice is hard to undo, costs money, adds a dependency or license, or touches security or privacy. Do not edit an accepted ADR. Write a new one that supersedes it.

## Risk register
| ID | Risk | Likelihood | Impact | Owner | Response | Status |
|---|---|---|---|---|---|---|
| R1 | [what could go wrong] | [low/med/high] | [low/med/high] | [name] | [avoid, reduce, accept, hand off] | [open/closed] |
A high security or safety risk goes to the owner at once. Do not wave it through.

## Status and estimates
- States: not started, in progress, blocked, in review, done. Done needs a link to evidence.
- A failed or unrun check is never logged as passed.
- Estimates are ranges (three-point), not promises.

## Release
Use the [release checklist](../assets/templates/project/RELEASE-CHECKLIST.md) with `12-open-source-release.md` and `09-quality-gates.md`. Public release, deploy and money steps need the owner's yes.
Open-source file starters: [AUTHORS](../assets/templates/open-source/AUTHORS.md), [CONTRIBUTORS](../assets/templates/open-source/CONTRIBUTORS.md), [THIRD-PARTY-NOTICES](../assets/templates/open-source/THIRD-PARTY-NOTICES.md), [AI-ASSISTANCE](../assets/templates/open-source/AI-ASSISTANCE.md), [CITATION.cff](../assets/templates/open-source/CITATION.cff). Fill them from real records only.

## IP provenance
Track who made what, when, under which agreement, and which third-party parts and licenses are inside. Use the [IP provenance ledger](../assets/templates/legal/IP-PROVENANCE-LEDGER.md). Do not guess ownership, authorship, inventorship or dates. An idea alone is not protected just because someone had it. For a possible invention, fill the [invention disclosure](../assets/templates/legal/INVENTION-DISCLOSURE.md) for counsel and do not share it publicly first.

## Legal and IP issue spotting
Not legal advice; review with a licensed attorney in PR/US. Agents list questions and evidence. They do not clear, approve or sign.
- Give Puerto Rico, Pennsylvania (including Philadelphia) and US federal or other states the same depth. Do not assume federal law settles local rules.
- Use the [jurisdiction issue spotter](../assets/templates/legal/JURISDICTION-ISSUE-SPOTTER.md). Any statute, fee or deadline you cite is marked "verify before use" with a source and date.
- Governing law default: Puerto Rico clients, Puerto Rico; mainland clients, Pennsylvania. Counsel confirms.
- Drafts of terms, privacy, data, SLA or license text are labeled `NOT APPROVED FOR SIGNATURE` until the owner and counsel approve.
- Never claim something is patentable, filed, assigned, enforceable or legally cleared without written proof.
