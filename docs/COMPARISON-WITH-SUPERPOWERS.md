# DevGio AgentKit and Superpowers

[Superpowers](https://github.com/obra/superpowers) by Jesse Vincent (MIT) is the reference workflow plugin for Claude Code. DevGio AgentKit is designed to **work with it**, not replace it.

| | Superpowers | DevGio AgentKit |
|---|---|---|
| Focus | How to build software: brainstorm, plan, worktrees, TDD, review, verify | What a small studio delivers: domain agents and checklists for web, mobile, databases, brand, pricing, ads, industrial, security, AI assurance, R&D |
| Shape | About 15 process skills, few agents | 1 router skill + 20 references and templates, 32 role agents, 3 commands, 2 hooks |
| Workflow | Strict skill chain, enforced in text | Same steps; calls Superpowers skills when installed, follows them inline when not |
| Deliverables | Code, plans, specs | Also logo blueprints, licensing checks, PR and US quotes, ad briefs, PLC/OT checklists |
| Hooks | Session-start context injection | Safety guard and opt-in verification gate |
| Maturity | Large community, many releases | New (1.0.0 released; 1.1.0 proposed), small test suite, no live trigger evals yet |

## Strengths of DevGio
- Domain depth Superpowers does not try to cover, with dated sources and confidence tags.
- Mandatory business deliverables (blueprint, rights check, two-market quote).
- Cross-agent files (`AGENTS.md`, `.agents/skills`, Cursor and Gemini configs).

## Weaknesses (honest)
- Domain facts age quickly; they need a re-check cycle.
- No measured trigger precision yet; descriptions were tuned by hand.
- Breadth means each reference is a checklist, not a full course.

**Recommendation:** install both. Superpowers governs the process; DevGio supplies the specialists and deliverables.
