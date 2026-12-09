# Engineering: web, API, data and AI

Checked 2026-12-09. Versions change; fetch current docs before pinning anything.

## Defaults
- **2D first.** Standard sites and apps are clean DOM, accessible and fast. 3D, WebGL and cinematic scroll effects only when the user explicitly asks (see "Opt-in 3D").
- **TypeScript strict** on every JS/TS project. One validation library across client, server and AI boundaries. Prefer a library that implements [Standard Schema](https://standardschema.dev) (Zod, Valibot, ArkType implement it) so validators stay swappable.
- **Lock shared decisions before parallel agents start:** data schema, validation library, routing and auth flow, CSS approach, API style (REST, RPC or GraphQL), folder layout. Agents drift when these stay open.
- **Use the platform before libraries:** native `<dialog>`, popover, CSS container queries, `:has()`, anchor positioning, View Transitions, scroll-driven animations. Check [Baseline](https://web.dev/baseline) status for each feature and keep a fallback when it is not Baseline Widely available.
- **Semantic HTML:** headings in order, landmarks, real buttons and links, labels on every input. No div soup.

## Performance targets
Core Web Vitals at the 75th percentile of real users ([web.dev/vitals](https://web.dev/articles/vitals)):

| Metric | Good |
|---|---|
| LCP (Largest Contentful Paint) | 2.5 s or less |
| INP (Interaction to Next Paint) | 200 ms or less |
| CLS (Cumulative Layout Shift) | 0.1 or less |

Lab tools (Lighthouse) give estimates; field data (CrUX, RUM) is the truth. Optimize images (AVIF/WebP, explicit dimensions, `fetchpriority` on the LCP image), fonts (subset, `font-display: swap`, preload one), and JavaScript (ship less, split routes, defer third parties).

## Accessibility
- Target **WCAG 2.2 Level AA** ([W3C](https://www.w3.org/TR/WCAG22/)). WCAG 3.0 is still a working draft and does not replace 2.x.
- Automated scanners (axe, Lighthouse) catch only part of the issues. Always do a keyboard-only pass, check focus visibility, zoom to 200%, and test with a screen reader for key flows.
- Legal context (not legal advice): the EU Accessibility Act applies since 28 June 2025; the US DOJ ADA Title II web rule requires WCAG 2.1 AA, with compliance dates extended in April 2026 to 26 April 2027 (populations of 50,000 or more) and 26 April 2028 (smaller entities). Never state legal compliance from tests alone.

## Full stack (MERN and similar)
- Modular monolith first: one deployable, clear module boundaries, split only when a measured need appears.
- API: OpenAPI 3.1 contract or typed RPC; idempotency keys on payment and create endpoints; consistent error shape; pagination; rate limits.
- Auth: use a maintained provider SDK (Auth0, Clerk, Supabase Auth, Auth.js). OAuth 2.1 practices: authorization code with PKCE, short-lived access tokens, rotating refresh tokens, server-side authorization on every request. Never trust a client-side role check.
- Data: MongoDB with schema validation, or Postgres with migrations. Migrations must be reversible; backups tested by restoring.
- Secrets in the host's secret store; `.env` files never committed; `.env.example` lists names only.

## Data and AI features
- Look up model IDs, SDK versions and prices in the provider's official docs at build time. Do not hard-code from memory.
- Every LLM feature ships with an eval set (20+ realistic cases including failures), a baseline score and a cost per request.
- Validate structured output against a schema; treat model output and retrieved documents as untrusted input (see reference 06).
- RAG: chunk by structure, store source and date with each chunk, cite sources in answers, measure retrieval quality separately from answer quality.

## Agent-ready websites (opt-in)
- **WebMCP** lets a page expose tools to in-browser agents through `document.modelContext` (`registerTool`). It is a W3C Web Machine Learning Community Group draft: Chrome 149 and Edge 150 origin trials as of Dec 2026, Firefox and Safari not shipping. Feature-detect, start with read-only tools, validate every input on the server. Spec: [webmachinelearning/webmcp](https://github.com/webmachinelearning/webmcp).
- Lighthouse 13.3+ has an "Agentic Browsing" category (accessibility tree quality, WebMCP checks). A good accessibility tree is the best agent readiness work you can do.

## Opt-in 3D and cinematic effects
Use only when asked. Keep text and content in the DOM, canvas as enhancement.
- Prefer CSS scroll-driven animations and View Transitions; use GSAP, Motion or Lenis only for what CSS cannot do.
- Three.js or React Three Fiber: compressed glTF/GLB (Draco or Meshopt), KTX2 textures, lazy load, cap device pixel ratio at 2, pause rendering offscreen.
- Always a `prefers-reduced-motion` fallback and a measured LCP/INP cost.
