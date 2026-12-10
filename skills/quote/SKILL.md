---
name: quote
description: Build a client quote with PERT estimates, Puerto Rico and US mainland rate tiers, pass-through costs and Essential / Recommended / Comprehensive options.
argument-hint: "<project description>"
disable-model-invocation: true
license: MIT
---

# /quote

Produce a draft quote for: $ARGUMENTS

1. Use the `devgio-agentkit:project-pricing-quoter` agent. It must read `${CLAUDE_PLUGIN_ROOT}/skills/devgio-agentkit/references/03-pricing-us-pr.md`.
2. If scope is unclear, list the assumptions instead of asking more than two questions.
3. Output: scope and exclusions, PERT table (O, M, P, E, SD per task), both rate tiers with the date and source of each rate, pass-through costs, three options, payment milestones 50/30/20, validity date, tax flag.
4. Mark it as a draft for the owner to review before sending. Not legal or tax advice.

## Current knowledge (checked Dec 2026)
- Puerto Rico IVU is 11.5% in total: a 10.5% commonwealth rate plus a 1% municipal rate. Source: sovos.com/blog/sut/puerto-rico-sales-tax-ivu-guide (secondary); confirm on hacienda.pr.gov before quoting.
- Show tax as a flag with the rate and its source, not as a fixed amount, until the client's tax status is confirmed. Source: step 3 of this skill.
- [UNVERIFIED] Pennsylvania treatment of web and design services was not checked in this pass. Ask the owner's accountant before quoting mainland tax.
