# Security policy

## Reporting a vulnerability
Please report security problems privately through GitHub's **Report a vulnerability** button on the repository's Security tab. Do not open a public issue for a vulnerability. You should get a reply within seven days.

## Scope
The hook scripts (`scripts/hooks/`), the loop scripts (`skills/devgio-agentkit/scripts/`), the validator and any instruction in the agents or skills that could lead an AI agent to take unsafe actions.

## What the hooks do and do not do
The Stop gate never runs commands from a repository the user has not approved (approval is pinned to the config file's SHA-256). The PreToolUse guard is a seatbelt, not a sandbox. It blocks a few high-risk patterns and fails open on malformed input. Keep Claude Code `permissions.deny` rules for secrets (for example `Read(.env)`), because `@file` mentions bypass tool hooks.
