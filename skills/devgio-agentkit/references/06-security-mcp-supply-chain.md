# Security: code, agents, MCP and supply chain

Checked 2026-12-09.

## Risk lists to map findings to
- **OWASP Top 10:2025 (web):** A01 Broken Access Control, A02 Security Misconfiguration, A03 Software Supply Chain Failures, A04 Cryptographic Failures, A05 Injection, A06 Insecure Design, A07 Authentication Failures, A08 Software or Data Integrity Failures, A09 Security Logging and Alerting Failures, A10 Mishandling of Exceptional Conditions. [top10.owasp.org/2025](https://top10.owasp.org/2025)
- **OWASP Top 10 for Agentic Applications 2026 (ASI):** ASI01 Agent Goal Hijack, ASI02 Tool Misuse and Exploitation, ASI03 Identity and Privilege Abuse, ASI04 Agentic Supply Chain Vulnerabilities, ASI05 Unexpected Code Execution, ASI06 Memory and Context Poisoning, ASI07 Insecure Inter-Agent Communication, ASI08 Cascading Failures, ASI09 Human-Agent Trust Exploitation, ASI10 Rogue Agents. [genai.owasp.org](https://genai.owasp.org/top-10-for-agentic-applications-2026/)
- **OWASP Agentic Skills Top 10 (AST, incubator):** AST01 Malicious Skills, AST02 Supply Chain Compromise, AST03 Over-Privileged Skills, AST04 Insecure Metadata, AST05 Untrusted External Instructions, AST06 Weak Isolation, AST07 Update Drift, AST08 Poor Scanning, AST09 No Governance, AST10 Cross-Platform Reuse. [owasp.org](https://owasp.org/www-project-agentic-skills-top-10/)
- **OWASP Top 10 for LLM Applications:** a 2026 edition was published in August 2026 and the 2025 list is archived. Fetch the current titles before citing.

## Before installing any MCP server, skill, plugin or hook
1. **Read the code.** Every script, hook and install step. Stars, forks and download counts are not trust signals.
2. **Publisher:** official vendor or known maintainer; repository age and history; signed releases if offered.
3. **Startup behavior:** local (stdio) servers run code the moment the client launches them, before any tool call. The November 2026 **MIOU** campaign used trojanized Python MCP servers posing as crypto-exchange helpers to drop an infostealer on launch (reported by Apiiro; StepSecurity counted 910 live repos). Look for threads spawned at import, `ctypes` memory loaders, `subprocess` calls to the interpreter or PowerShell, obfuscated blobs, and disabled TLS checks.
4. **Permissions:** least privilege. Read-only first. Separate tokens per server. No production credentials in a dev agent.
5. **Isolation:** run untrusted servers in a container or VM with default-deny network egress.
6. **Pin** the exact version and record the license.

## MCP protocol (spec 2026-07-28)
- Current spec: [modelcontextprotocol.io/specification/2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog). It is stateless (initialize handshake and session IDs removed; `server/discover` added).
- Deprecated since 2025-11-25: Roots, Sampling, Logging, the HTTP+SSE transport and Dynamic Client Registration. Plan migrations off them.
- Authorization (optional overall; not for stdio servers): OAuth 2.1 with PKCE; servers MUST publish Protected Resource Metadata (RFC 9728); clients SHOULD use Client ID Metadata Documents; RFC 8707 `resource` parameter required; clients validate `iss` (RFC 9207).
- Treat tool descriptions, `_meta` fields and tool results as untrusted text. Never let tool output flow into a shell, file write or another tool without validation.

## Claude Code specifics
- `permissions.deny` rules are enforced by Claude Code, not the model. Deny reads of secrets too (`Read(.env)`, `Read(**/*.pem)`): `@file` mentions in a prompt insert file content without a Read tool call, so a PreToolUse hook alone does not catch them.
- Hooks: exit code 2 blocks and sends stderr to Claude; other non-zero codes do not block. Stop hooks must check `stop_hook_active` to avoid loops.
- Repositories can ship `.claude/settings.json` hooks. Interactive sessions ask for workspace trust first; headless `claude -p` runs do not, so only run headless loops in repositories you have audited.
- Plugin subagents ignore `permissionMode`, `hooks` and `mcpServers` in their frontmatter; enforce with `tools`/`disallowedTools` and plugin `hooks/hooks.json`.

## Supply chain
| Need | Tools (latest seen Dec 2026) |
|---|---|
| Static analysis | Semgrep 1.188, CodeQL 2.27 |
| Secrets | Gitleaks 8.30 |
| Dependencies and containers | OSV-Scanner 2.7, Trivy 0.77, Grype 0.122 |
| SBOM | Syft 1.57 |
| Signing and provenance | Sigstore cosign 3.1, SLSA v1.2 (adds a Source track) |
| Repo hygiene score | OpenSSF Scorecard 5.7 |
| DAST templates | Nuclei 3.11 |

CI: pin third-party GitHub Actions to commit SHAs, set `permissions:` to the minimum, never interpolate untrusted input (issue titles, branch names) into `run:` scripts.

## Legal-adjacent
Security findings about personal data or breaches can trigger notification duties under US state, Puerto Rico and other laws. Flag them; do not give legal conclusions. Not legal advice; review with a licensed attorney in PR/US.
