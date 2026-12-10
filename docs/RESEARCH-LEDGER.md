# Research ledger (checked 2026-12-09)

Confidence tags: **V3** three or more independent sources, **V2** two, **V1** one, **EST** our estimate, **UNVERIFIED** could not confirm.

| Claim | Tag | Source |
|---|---|---|
| Superpowers is MIT, copyright Jesse Vincent | V3 | github.com/obra/superpowers LICENSE |
| Plugin agents ignore `permissionMode`, `hooks`, `mcpServers` | V2 | code.claude.com/docs/en/plugins-reference |
| Hook exit code 2 blocks; `stop_hook_active` prevents loops | V3 | code.claude.com/docs/en/hooks |
| Skill description + when_to_use truncated at 1,536 characters | V2 | code.claude.com/docs/en/skills |
| Agent Skills standard; `.agents/skills` read by several agents | V2 | agentskills.io; github.com/vercel-labs/skills |
| Gemini CLI `context.fileName` setting | V2 | geminicli.com docs, configuration |
| MCP specification 2026-07-28 | V2 | modelcontextprotocol.io/specification |
| OWASP Top 10 for Agentic Applications 2026 (ASI01–ASI10) | V2 | genai.owasp.org |
| simulated-bifurcation 2.0.0, MIT | V2 | pypi.org/project/simulated-bifurcation |
| No demonstrated quantum advantage over strong classical solvers for QUBO in practice | V2 | peer-reviewed benchmark literature, see reference 07 |
| ADA Title II web rule compliance dates moved to 2027-04-26 and 2028-04-26 | V2 | Federal Register; ada.gov |
| YouTube Partner Program thresholds change 2027-02-01 | V1 | YouTube blog; re-check before use |
| BLS OEWS: computer occupations mean hourly, San Juan vs US | V2 | bls.gov/oes |
| PR and US freelance hourly tiers in reference 03 | EST | Derived from BLS ratios and public rate surveys |
| Puerto Rico IVU 11.5% general, 4% on designated B2B services | V2 | hacienda.pr.gov |
| IEC 61131-3 Edition 4 published 2025 | V2 | webstore.iec.ch |
| SLSA v1.2 | V2 | slsa.dev |
| React Native 0.89 released 2026-12-09 (SwiftPM default for new CLI apps, `structuredClone`, shared animation backend) | V2 | reactnative.dev/blog/2026/12/09/react-native-0.89; GitHub release v0.89.0 |
| Expo SDK 58 pairs with React Native 0.88 and React 19.3.0 (RN blog says 0.89 arrives with SDK 59) | V1 | docs.expo.dev/versions/v58.0.0/ |
| React 19.3 post dated 2026-09-09 (body not read) | V1 | react.dev/blog |
| Node.js security releases 2026-12-09: 22.24.0, 24.24.0, 26.15.0; highest severity High; 17 CVEs | V2 | nodejs.org/en/blog/vulnerability/december-2026-security-releases; GitHub release v24.24.0 (only 24.x checked via API) |
| Next.js 16.5.0 released 2026-12-02 | V2 | GitHub API releases/tags/v16.5.0 (the HTML release page was read with a wrong year; API used) |
| Seven Next.js advisories published 2026-11-03, all Moderate; fixed in 16.4.5 (and 15.5.29 for three) | V2 | github.com/vercel/next.js/security/advisories; GitHub API security-advisories |
| PostgreSQL 18.7 notes dated 2026-11-12, with REINDEX advice for some index types and many CVEs | V1 | postgresql.org/docs/18/release-18-7.html |
| OpenSSF Scorecard v5.7.0 released 2026-11-19 | V2 | github.com/ossf/scorecard release v5.7.0; GitHub API (page shows no year) |
| NASA-STD-8739.8C is a draft (news 2026-11-05); 8739.8B (document date 2022-09-08) is shown as active | V2 | sma.nasa.gov news article; standards.nasa.gov/standard/nasa/nasa-std-87398 |
| MITRE ATT&CK v20.1 release date | CONFLICT | attack.mitre.org/resources/updates/ shows v20.1 exists; the only date, 2026-10-13, is the v20 start. Do not state a v20.1 date |
| NIST IR 8547 final, history dated 2026-10-27 | V1 | csrc.nist.gov/pubs/ir/8547/final |

Each reference file repeats its own sources next to the facts it uses. Detail for the 1.1.0 rows (method, per-CVE tables, what was not covered) is in [research/2026-12-09-v1.1-dated-claims.md](research/2026-12-09-v1.1-dated-claims.md). That note was gathered with a summarizing fetch tool, not raw HTML.
