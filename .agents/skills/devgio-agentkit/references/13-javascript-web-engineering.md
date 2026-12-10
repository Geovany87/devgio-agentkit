# JavaScript web engineering: React, Next.js, Vite and Node

Checked 2026-12-09. Re-check versions before relying on them.

Confidence tags follow `11-research-evidence.md`. Dated facts come from the DevGio dated-claims note of 2026-12-09 (`docs/research/2026-12-09-v1.1-dated-claims.md` in the plugin repo).

## Framework decision
Default to an accessible 2D page: semantic HTML, CSS and as little JavaScript as the job needs (see `01-engineering-web-api.md`). 3D and WebGL only on request.
1. **Mostly content** (business site, menu, portfolio): static HTML and CSS, or a framework with static output. Add interactive islands only where needed.
2. **App behind a login, no SEO need**: React with Vite (a single-page app).
3. **Server rendering, SEO, server data and API routes in one deploy**: Next.js App Router. Pick it only if the team understands caching, Server Components, Server Actions and auth boundaries (see the test list below).
4. **Separate API, background jobs or public endpoints**: Node with Fastify, Express, Hono or NestJS. Choose by schema validation, telemetry and plugin needs.
5. **Phone app**: see `14-mobile-apps.md`. **Database or server work**: see `15-database-server-operations.md`.
- Node: use an LTS line your host supports. Try Bun or Deno only after proving native addons, framework support and hosting.
- For every library you add, record: purpose, maintainer, latest stable release and date, license, open advisories, bundle or runtime cost, and how you would replace it.
- React DOM features (for example View Transitions) are not React Native APIs. Check which platform an API belongs to.

## Version pinning and lockfiles
- One package manager per repo. Commit its lockfile. CI installs from the lockfile only (`npm ci` or `pnpm install --frozen-lockfile`).
- Pin reviewed versions for production. Never write `latest` in `package.json`.
- Pin the Node line in `engines` and in `.nvmrc` or `.node-version`; CI uses the same line.
- Updates arrive as pull requests from Renovate or Dependabot, one major dependency family per PR.
- Keep a project record: runtime, framework versions, support or end-of-life dates, advisory links, upgrade notes.

## Upgrade and patch process
1. Read the official release notes and security advisories for the exact version you run.
2. Work in a git worktree on a branch (see `08-workflow-superpowers-worktrees.md`).
3. Write a failing test or a minimal reproduction first when fixing a bug.
4. Upgrade one dependency family. Then typecheck, lint, test, build, start the app and smoke-test key flows.
5. Keep the previous build ready for rollback. Run a production-like smoke test before release.
6. Send the diff to `code-quality-reviewer`, then to `qa-release-verifier`.

### Patch facts as of 2026-12-09
| Item | Fact | Tag |
|---|---|---|
| Node.js security releases | Released 2026-12-09. Patched lines 22.24.0, 24.24.0 and 26.15.0. Highest severity High; 17 CVEs, mostly TLS and HTTP/2 | V2 |
| Next.js 16.5.0 | Released 2026-12-02; newest stable release seen on 2026-12-09 | V2 |
| Next.js advisories | Seven Moderate advisories published 2026-11-03, all fixed in 16.4.5; three also affect 15.x, fixed in 15.5.29 | V2 |
| React 19.3 | Blog post dated 2026-09-09 | V1 |

The seven Next.js advisories (published 2026-11-03):
- GHSA-pc58-hwjq-p385: response injection in self-hosted apps (also 15.x)
- GHSA-rhh4-g77r-r9qj: `use cache` binary-argument cache disclosure
- GHSA-vvgp-ww4w-46vf: fallback-shell cache poisoning
- GHSA-7qx7-33qx-rqx2: SVG rejection bypass in image optimization (also 15.x)
- GHSA-mfr8-8qww-v76h: `unstable_cache` root-param disclosure
- GHSA-vc7v-qv4w-wrv8: nested `use cache` leak
- GHSA-f3mh-rxg3-f5g2: HttpOnly cookie exposure on Edge routes (also 15.x)

Actions:
- Next.js 16.x: move to at least 16.4.5. Next.js 15.x: at least 15.5.29. Check each advisory's affected range against your exact version; do not guess from the headline.
- Node: move to the patched release on the LTS line you already run. Do not jump to a new major line without checking host and native-addon support.

## Next.js cache and auth boundary tests
- [ ] Authorization is checked inside every Server Action, route handler and data function, not only in middleware, proxy or a client component.
- [ ] Cached results (`use cache`, `unstable_cache`, fetch cache, fallback shells) can never cross users or tenants. Test with two accounts on the same route and assert each sees only its own data.
- [ ] Server Action inputs are validated with a schema on the server.
- [ ] The RSC payload in the network panel holds no secret or other-user fields.
- [ ] Session cookies are HttpOnly, Secure and SameSite on both Edge and Node runtimes.
- [ ] Image optimization accepts only expected formats and remote hosts; SVG is off unless needed.
- [ ] Origin or CSRF checks, redirects, error pages and sign-out (session invalidated) are tested.
- [ ] Self-hosted: no response headers or bodies leak between concurrent requests.
Write these as Playwright end-to-end tests with two test accounts, plus unit tests for the auth helpers.

## Supply-chain checks
- Treat install scripts, generated code and downloaded binaries as code. Review them before running; use `--ignore-scripts` where the project allows.
- Before adding a package: check owner, repo activity, release cadence, license, advisories and look-alike names.
- Run OSV-Scanner or `npm audit`, Gitleaks and Semgrep (see `06-security-mcp-supply-chain.md` and `09-quality-gates.md`).
- OpenSSF Scorecard v5.7.0 (released 2026-11-19) [V2] can score a candidate repo's practices.
- Produce an SBOM for client deliveries. Never merge automatic major upgrades without review and targeted tests.

## Test-first in a worktree
- New branch in its own worktree; never build on main.
- Failing test first, smallest change to pass, then refactor.
- Done means fresh output from typecheck, lint, tests and build in this session, with the exact commands and exit codes (see `09-quality-gates.md`).

## Route to agents
| Need | Agent |
|---|---|
| Build or change web app code, APIs, upgrades | `mern-systems-architect` |
| Review a diff for bugs, duplication, dead code | `code-quality-reviewer` |
| Real-browser check: WCAG 2.2 AA, Core Web Vitals, flows | `frontend-a11y-verifier` |
| Final verification gate | `qa-release-verifier` |
| Security and dependency review | `security-ip-legal-auditor` |
| Re-check versions and advisories | `research-intelligence-analyst` |

## Sources
- https://nodejs.org/en/blog/vulnerability/december-2026-security-releases (2026-12-09, V2 with the GitHub release below; checked 2026-12-09)
- https://api.github.com/repos/nodejs/node/releases/tags/v24.24.0 (published 2026-12-09; checked 2026-12-09)
- https://api.github.com/repos/vercel/next.js/releases/tags/v16.5.0 (published 2026-12-02, V2; checked 2026-12-09)
- https://github.com/vercel/next.js/security/advisories (published 2026-11-03, V2 with the GitHub advisories API; checked 2026-12-09)
- https://react.dev/blog (React 19.3 post dated 2026-09-09, V1; checked 2026-12-09)
- https://github.com/ossf/scorecard/releases/tag/v5.7.0 (2026-11-19, V2; checked 2026-12-09)
