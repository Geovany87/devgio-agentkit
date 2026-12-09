---
name: logo
description: Design a logo with the mandatory 12x12 Logo Design Blueprint and the Licensing and Rights Check.
argument-hint: "<business name and what it does>"
disable-model-invocation: true
license: MIT
---

# /logo

Design a logo for: $ARGUMENTS

1. Use the `devgio-agentkit:logo-design-blueprint` agent with `${CLAUDE_PLUGIN_ROOT}/skills/devgio-agentkit/references/02-logo-blueprint-and-licensing.md` and the grid template `${CLAUDE_PLUGIN_ROOT}/skills/devgio-agentkit/assets/devgio-12x12-grid.svg`.
2. Deliver three black-only directions, then the chosen one as outlined SVG with color and monochrome versions.
3. Fill the full Logo Design Blueprint table.
4. Then run the `devgio-agentkit:licensing-rights-check` agent on the name, fonts and any third-party assets.
5. Never present the logo without both tables. End with the not-legal-advice line.
