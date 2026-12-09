# DevGio AgentKit 1.0.0 design

**Intent.** Turn the unpublished v0.5 draft (42 template skills, 93 thin agents, proprietary license) into an open-source Claude Code plugin that a small studio can install in one command and trust.

**Goals.** One install path; plan-first, worktree-only workflow; specialist agents for each field the owner works in; mandatory logo blueprint plus licensing and PR plus US quotes; honest R&D tooling; facts checked with dates.

**Non-goals.** Replacing Superpowers; claiming quantum advantage; bundling third-party skill text; sending outreach automatically.

**Anti-goals.** A large catalog of shallow skills that waste context; hooks that break on Windows; unsourced prices or legal claims.

## Approaches considered
1. **Keep 42 skills and 93 agents, clean them up.** Most context cost and duplication stay. Rejected.
2. **Fork Superpowers and add domains.** License-compatible but creates a maintenance fork and blurs credit. Rejected.
3. **One router skill + references, ~25 distinct agents, companion to Superpowers.** Lowest context cost, clear credit, easy to validate. **Chosen.**

## Decisions
- Plugin layout per the Claude Code plugin docs; repository `Geovany87/devgio-agentkit`; marketplace name `devgio`.
- Hooks in Node exec form; Stop gate opt-in.
- Agents generated from one Python source and checked in CI.
- MIT license; CC BY-SA sources linked, never copied.
- Version 1.0.0 is the only published version; v0.4 and v0.5 stay in local history only.

## Left to the builder
Reference wording, test cases, CI details and icon artwork.
