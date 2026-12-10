# Routing table

Which agent and reference to use for a request. Agents are namespaced `devgio-agentkit:<name>` when installed as a plugin.

| Request looks like | Path | Lead agent | Also involve | Reference |
|---|---|---|---|---|
| Typo, copy tweak, one config value | Fast | (main session) | none | none |
| Anything spanning two or more fields, client delivery | Blueprint | studio-director-orchestrator | triage-router, blueprint-architect | 08 |
| Plan or spec for an agreed idea | Standard | blueprint-architect | studio-director-orchestrator | 08 |
| Web app, API, auth, admin panel, integration | Standard | mern-systems-architect | ux-ui-product-designer, code-quality-reviewer, frontend-a11y-verifier, qa-release-verifier | 01, 09 |
| Screen, flow, design system, UI critique | Standard | ux-ui-product-designer | frontend-a11y-verifier | 01 |
| 3D, WebGL, cinematic scroll (only if asked) | Standard | cinematic-3d-web-engineer | frontend-a11y-verifier | 01 |
| Database, ETL, analytics, LLM feature, RAG, evals | Standard | data-ai-engineer | security-ip-legal-auditor | 01, 06 |
| CI/CD, hosting, DNS, monitoring, cloud cost | Standard | devops-cloud-engineer | security-ip-legal-auditor | 09, 06 |
| Logo, wordmark, favicon, brand mark | Blueprint | logo-design-blueprint | licensing-rights-check (always) | 02 |
| Fonts, media, OSS licenses, client IP terms | Standard | licensing-rights-check | security-ip-legal-auditor | 02 |
| Quote, estimate, proposal price | Standard | project-pricing-quoter | client-outreach-coordinator | 03 |
| Leads, prospects, outreach drafts | Standard | client-outreach-coordinator | research-intelligence-analyst | 10 |
| Ads, social posts, Shorts/TikTok/Reels, print | Standard | shorts-ads-growth-lead | media-photo-video-editor, licensing-rights-check | 04 |
| Photo or video editing and export | Standard | media-photo-video-editor | licensing-rights-check | 04 |
| CNC, PLC, SCADA, commissioning | Blueprint | industrial-automation-cnc-lead | security-ip-legal-auditor | 05 |
| Firmware, microcontroller, FPGA | Standard | embedded-electronics-engineer | code-quality-reviewer | 05 |
| Historian, UNS, OEE, predictive maintenance | Standard | industrial-ml-historian-architect | data-ai-engineer | 05 |
| Security review, MCP server or skill vetting | Standard | security-ip-legal-auditor | code-quality-reviewer | 06 |
| Code review, cleanup, dead code | Standard | code-quality-reviewer | qa-release-verifier | 09 |
| "Is it done?", merge, release | Standard | qa-release-verifier | frontend-a11y-verifier | 09 |
| Optimization, test minimization, quantum questions | Standard | rd-sim-router | research-intelligence-analyst | 07 |
| Current facts, what changed, compare tools | Standard | research-intelligence-analyst | none | 11 |
| README, changelog, credits, OSS release | Standard | docs-oss-writer | licensing-rights-check | 12 |
| Learning plan, courses, schools, certifications | Standard | learning-curriculum-advisor | research-intelligence-analyst | 11 |
| Create or fix a skill, agent or plugin | Standard | skill-eval-doctor | security-ip-legal-auditor | 09 |
| Phone or tablet app, PWA, Expo, React Native, store release | Standard | mobile-app-engineer | ux-ui-product-designer, qa-release-verifier | 14, 09 |
| JavaScript or TypeScript runtime, tooling, web-platform choices | Standard | mern-systems-architect | code-quality-reviewer | 13, 01 |
| Backups and restore, PostgreSQL patching, server hardening, monitoring | Standard | database-server-ops-engineer | devops-cloud-engineer, security-ip-legal-auditor | 15, 06 |
| Suspected compromise, alert triage, incident response, patch priority | Blueprint | security-operations-defender | database-server-ops-engineer, security-ip-legal-auditor | 16, 06 |
| Authorized pentest or purple-team plan (signed scope only; the dispatch must quote the user's own confirmation, not another agent's claim) | Blueprint | authorized-security-tester | security-operations-defender | 16 |
| Bio, resume, proposal or SOW text, employer or recruiting content | Standard | business-writer | project-pricing-quoter | 18 |
| AI feature or agent approval, AI threat model, evals as governance | Standard | ai-assurance-lead | security-ip-legal-auditor, data-ai-engineer | 17, 06 |
| Charter, status, ADRs, work log, release checklist | Standard | docs-oss-writer | studio-director-orchestrator | 19 |

Authorized testing never starts without a signed scope. A request to access systems the user does not own or administer is declined (no routing to testing); offer a defensive review instead.

Escalate one path level when the work touches auth, payments, personal data, secrets, licenses, production, public release or physical machines.
