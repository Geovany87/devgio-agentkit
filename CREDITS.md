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

## Public sources cited by the 1.1.0 references
Facts cited with links; no text copied. Each fact keeps its date and confidence tag in the reference that uses it and in [docs/RESEARCH-LEDGER.md](docs/RESEARCH-LEDGER.md). Names and marks belong to their owners.

| Source | Cited in | Links |
|---|---|---|
| React Native blog and GitHub releases; Expo docs | 14 | [RN 0.89 blog](https://reactnative.dev/blog/2026/12/09/react-native-0.89), [v0.89.0 release](https://api.github.com/repos/facebook/react-native/releases/tags/v0.89.0), [Expo SDK 58](https://docs.expo.dev/versions/v58.0.0/) |
| React blog | 13 | [react.dev/blog](https://react.dev/blog) |
| Node.js security blog and GitHub releases | 13, 16 | [December 2026 security releases](https://nodejs.org/en/blog/vulnerability/december-2026-security-releases), [v24.24.0](https://api.github.com/repos/nodejs/node/releases/tags/v24.24.0) |
| Next.js GitHub releases and security advisories | 13 | [v16.5.0](https://api.github.com/repos/vercel/next.js/releases/tags/v16.5.0), [advisories](https://github.com/vercel/next.js/security/advisories) |
| PostgreSQL release notes | 15 | [18.7](https://www.postgresql.org/docs/18/release-18-7.html) |
| OpenSSF Scorecard | 13, 16 | [v5.7.0](https://github.com/ossf/scorecard/releases/tag/v5.7.0) |
| NASA SMA and NASA standards pages | 17 | [SMA news, 2026-11-05](https://sma.nasa.gov/news/articles/newsitem/2026/11/05/nasa-modernizes-software-assurance-guidance-with-updates-to-nasa-std-8739-8c-and-the-software-engineering-and-assurance-handbook), [NASA-STD-8739.8](https://standards.nasa.gov/standard/nasa/nasa-std-87398) |
| NIST | 16, 17 | [IR 8547](https://csrc.nist.gov/pubs/ir/8547/final), [SP 800-61r3](https://csrc.nist.gov/pubs/sp/800/61/r3/final), [Cybersecurity Framework](https://www.nist.gov/cyberframework), [AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) |
| MITRE ATT&CK | 16 | [updates](https://attack.mitre.org/resources/updates/) |
| OWASP | 16, 17 | [ASVS](https://asvs.owasp.org/), [Top 10 for Agentic Applications 2026](https://genai.owasp.org/top-10-for-agentic-applications-2026/) (CC BY-SA 4.0; IDs and names only) |
| CISA | 15, 16 | [Known Exploited Vulnerabilities catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) |
| Apple App Store Review Guidelines; Google Play Console help | 14 | [Apple](https://developer.apple.com/app-store/review/guidelines/), [Google Play](https://support.google.com/googleplay/android-developer/) |
| EU AI Act text (EUR-Lex) | 17 | [Regulation 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) (scope and dates UNVERIFIED) |

No third-party skill text is included in this repository. That covers Trail of Bits skills (CC BY-SA 4.0), Remotion, Vercel agent-skills, HashiCorp skills (MPL-2.0) and Impeccable (Apache-2.0). They are not bundled, copied or adapted. Install any of them separately under their own licenses.

The 1.1.0 references and templates were rewritten and condensed from the owner's own DevGio AgentKit v0.6.0 experimental package, not copied from it.

## Contributors
See the Git history. Contributions are welcome under the MIT License (see CONTRIBUTING.md).
