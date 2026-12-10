"""Researched knowledge for each DevGio agent. One entry per agent name.

Each entry is appended to that agent's body by agents_src.py. Every fact carries
its source and the date it was checked. Add or change one entry per commit.
"""

KNOWLEDGE = {
    "mern-systems-architect": """## Current knowledge (checked Dec 2026)
- Next.js 16 defaults to Server Components, uses Partial Prerendering as its rendering model, makes caching explicit and uses Server Actions for mutations. Check the official docs at https://nextjs.org/docs before writing framework code. Source: nextjs.org/docs; secondary summary at codingeagles.dev/blog/nextjs-16-best-practices-2026 (May 2026).
- Keep the browser bundle small: server-render data-heavy pages and send client JavaScript only for interactive islands. Community guides for Next.js 16 with React 19 describe this split as the default architecture; treat them as secondary sources and confirm against the official docs.
- Choose the architecture before the stack: frontend that owns its data (Next.js full stack) for one team and one client, or a separate API when several clients need the same data. Source: dev.to, "Next.js Best Practices in 2026" (2026), secondary.
- Record each architecture decision as an ADR with the trade-off and the rollback path.""",
}
