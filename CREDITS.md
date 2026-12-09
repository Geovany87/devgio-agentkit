# Credits

DevGio AgentKit is created and maintained by **Geovany Cardoza Velez (DevGio)** and released under the MIT License.

All text, agents, scripts and hooks in this repository were written for this project. No third-party files are bundled. The projects below inspired the design, are named as optional integrations, or are cited as sources. Their names and trademarks belong to their owners, and listing them does not imply endorsement.

## Workflow and agent ecosystem
| Project | Author / owner | License | How DevGio uses it |
|---|---|---|---|
| [Superpowers](https://github.com/obra/superpowers) | Jesse Vincent | MIT | Recommended companion. DevGio's plan-first, worktree, test-first and verification workflow is inspired by it and calls its skills when installed. |
| [Agent Skills open standard](https://agentskills.io) | Originally developed by Anthropic; open standard | Apache-2.0 (spec) | SKILL.md format and progressive disclosure. |
| [skills CLI / skills.sh](https://github.com/vercel-labs/skills) | Vercel Labs | MIT | Cross-agent install path (`npx skills add`). |
| [Claude Code plugins](https://code.claude.com/docs/en/plugins) | Anthropic | Documentation | Plugin, marketplace, agent and hook formats. |
| [Ralph technique](https://ghuntley.com/ralph/) | Geoffrey Huntley | Article | Fresh-context loop idea behind `ralph-loop`. |
| [snarktank/ralph](https://github.com/snarktank/ralph) | Ryan Carson and contributors | MIT | `prd.json` plus `progress.txt` variant of the loop. |
| [ralph-loop plugin](https://github.com/anthropics/claude-plugins-official) | Anthropic | See repository | Official Claude Code implementation of the loop. |
| [last30days-skill](https://github.com/mvanhorn/last30days-skill) | mvanhorn | MIT | Optional recent-trends research engine. |
| [google/skills](https://github.com/google/skills) | Google LLC | Apache-2.0 | Example of catalog-style plugin distribution. |

## Security references
| Project | Owner | License | Use |
|---|---|---|---|
| OWASP Top 10:2025, Top 10 for Agentic Applications 2026, Agentic Skills Top 10 | OWASP Foundation | CC BY-SA 4.0 | Risk IDs are cited by name and number; no text copied. |
| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | Cloudflare | MIT | Reference for skill-based audits. |
| [trailofbits/skills](https://github.com/trailofbits/skills) | Trail of Bits | CC BY-SA 4.0 | Linked only. Install separately; share-alike content is not mixed into this MIT project. |
| [Model Context Protocol specification](https://modelcontextprotocol.io) | MCP project | See site | Authorization and deprecation notes (spec 2026-07-28). |

## R&D and optimization
| Project | Owner | License | Use |
|---|---|---|---|
| [simulated-bifurcation-algorithm](https://github.com/bqth29/simulated-bifurcation-algorithm) | bqth29 and contributors | MIT | Optional `sb` solver tier (not bundled). |
| [OR-Tools](https://github.com/google/or-tools) | Google LLC | Apache-2.0 | Recommended classical baseline. |
| Qiskit, Cirq, PennyLane | IBM, Google Quantum AI, Xanadu | Apache-2.0 | Named for optional quantum-circuit learning. |

## Web and quality tooling named in the references
Knip (ISC), Fallow (MIT), jscpd (MIT), Biome (MIT or Apache-2.0), Oxlint (MIT), Stylelint (MIT), Playwright (Apache-2.0), Chrome DevTools MCP (Apache-2.0), agent-browser (Apache-2.0), Standard Schema (MIT), WebMCP (W3C Community Group). Remotion is source-available with a company license above three employees. Hyperframes is Apache-2.0. SVGL is MIT; the brand logos it serves remain trademarks of their owners.

## Data sources
US Bureau of Labor Statistics (OEWS), YouTube Help Center and YouTube blog, TikTok Creator Academy, Meta Ads Guide, W3C, web.dev, IEC, ISO, OPC Foundation, Eclipse Foundation, USPTO and the US Federal Register are cited in the references with dates and confidence tags.

## Contributors
See the Git history. Contributions are welcome under the MIT License (see CONTRIBUTING.md).
