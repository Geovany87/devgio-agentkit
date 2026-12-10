# AI system assurance

Checked 2026-12-09. Practical assurance for LLM features, RAG and agents that call tools. Pairs with [06](06-security-mcp-supply-chain.md) (agent and MCP risks) and [16](16-security-operations-defense.md) (incidents, scoped testing).

| Work | Lead agent | Also involve |
|---|---|---|
| Assurance plan, eval gates, change control, sign-off record | ai-assurance-lead | security-ip-legal-auditor |
| Building the feature, evals and logging | data-ai-engineer | ai-assurance-lead |
| Security, privacy and supply-chain review | security-ip-legal-auditor | data-ai-engineer |

Until ai-assurance-lead is installed, security-ip-legal-auditor drafts the plan and names ai-assurance-lead as the future owner.

## 1. Inventory and intended use
For each AI feature record: owner, intended use and non-goals, who uses it, autonomy level (suggests, drafts, or acts), model and pinned version, prompt version, retrieval sources, tools with their scopes, data classes, and where users live.

## 2. Threat model: tools, agents, data
Look at the system three ways: as a **tool** attackers or users can misuse, as an **actor** that can take actions through tools, and as a **prize** (data, prompts, keys, model access).
- Indirect prompt injection through web pages, files, email or tool results (ASI01).
- Tool misuse and over-broad OAuth or API scopes (ASI02, ASI03).
- Memory, context and retrieval-index poisoning; cross-tenant retrieval leaks (ASI06).
- Model-written code or commands run without review (ASI05).
- Unvetted models, packages, skills or MCP servers (ASI04; vetting steps in 06).
Controls: read-only tools first, destination allowlists, parameter validation, secrets kept outside model context, per-action approval for writes, budget, time and rate limits.

## 3. Evals and red-team as governance
- Write the eval plan and pass thresholds **before** running: task quality on a held-out set, refusal and safety cases, robustness, prompt-injection and tool-abuse cases, privacy leakage, and bias checks where outputs affect people (hiring, credit, housing, health, pricing).
- Keep eval data separate from data used to tune prompts or models. Use synthetic data; never put real personal data or secrets in prompts, fixtures or eval sets.
- Red-teaming prompts and agents is scoped testing: a signed [AUTHORIZED-TEST-SCOPE](../assets/templates/security/AUTHORIZED-TEST-SCOPE.md), a sandbox with synthetic data, human approval before any test touches a live endpoint, results in [SECURITY-FINDING](../assets/templates/security/SECURITY-FINDING.md).
- Report exact scores and failures. A model's explanation of its own reasoning is not evidence.

## 4. Change control
- Version together: model id, system prompt and policies, retrieval index, tool definitions, eval set.
- Any change, including a provider's model update, re-runs the evals before release.
- Release behind a feature flag, stage it (internal, small share, everyone), keep a tested rollback.

## 5. Human oversight and logging
- Consequential actions (sending, paying, deleting, publishing, changing permissions) need a human yes.
- Provide a kill switch per tool and per feature, plus a safe fallback when the model fails.
- Log prompts, tool calls, approvals and outputs with redaction; set retention by policy; no secrets in logs.

## 6. Incident handling for AI features
Triggers: a successful injection, a data leak, harmful output, runaway tool use, a cost spike. Disable the tool or flag, revoke tokens, preserve logs, then follow the steps in [16](16-security-operations-defense.md) and [INCIDENT-RECORD](../assets/templates/security/INCIDENT-RECORD.md). Re-run evals before turning it back on.

## 7. Data and privacy review
Confirm a lawful basis and owner approval before any personal data is used for evals or tuning. Minimize, check the provider's retention and training terms, and plan deletion. Not legal advice; review with a licensed attorney in PR/US.

## Standards (references, not certifications)
- NASA-STD-8739.8B is the active NASA software assurance standard (document date 2022-09-08). 8739.8C is a **draft** announced 2026-11-05 [V2]. Use the draft as research input only; never claim compliance with it.
- NIST AI RMF: useful structure for govern, map, measure and manage. Edition and date UNVERIFIED (not re-checked 2026-12-09).
- EU AI Act: may apply when users are in the EU. Scope and dates UNVERIFIED (not re-checked 2026-12-09). Not legal advice; review with a licensed attorney in PR/US.

## Sources
- NASA 8739.8C draft announcement, https://sma.nasa.gov/news/articles/newsitem/2026/11/05/nasa-modernizes-software-assurance-guidance-with-updates-to-nasa-std-8739-8c-and-the-software-engineering-and-assurance-handbook (2026-11-05) [V2]
- NASA-STD-8739.8 record, https://standards.nasa.gov/standard/nasa/nasa-std-87398 (Version B active, document date 2022-09-08) [V2]
- OWASP Top 10 for Agentic Applications 2026, https://genai.owasp.org/top-10-for-agentic-applications-2026/ (as cited in reference 06, checked 2026-12-09)
- NIST AI RMF, https://www.nist.gov/itl/ai-risk-management-framework (UNVERIFIED)
- EU AI Act, https://eur-lex.europa.eu/eli/reg/2024/1689/oj (UNVERIFIED)
