---
name: ship-check
description: Run the full DevGio verification gate on the current branch before merge or release and report PASS or FAIL with evidence.
disable-model-invocation: true
license: MIT
---

# /ship-check

1. Confirm you are not on `main`; if you are, stop and say so.
2. Use the `devgio-agentkit:qa-release-verifier` agent: run typecheck, lint, tests, build, dead-code and duplication checks, and secret and dependency scans that exist in this project. Map every acceptance criterion in `prd.json` (or the plan) to evidence.
3. If auth, data handling, dependencies, MCP config or licenses changed, also run `devgio-agentkit:security-ip-legal-auditor`.
4. If UI changed, also run `devgio-agentkit:frontend-a11y-verifier`.
5. Report the verdict block from the verifier. Do not merge or push; that is the user's call.

## Current knowledge (checked Dec 2026)
- Core Web Vitals thresholds at the 75th percentile: LCP 2.5 s, INP 200 ms, CLS 0.1. Source: web.dev, Core Web Vitals (checked in the Dec 2026 performance-engineer pass).
- Map each acceptance criterion in `prd.json` to one command's exit code or one observed result. Source: step 2 of this skill.
