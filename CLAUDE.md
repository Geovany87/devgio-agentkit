@AGENTS.md

# Claude Code notes for this repository

- This repository is a Claude Code plugin and its own marketplace. Plugin files live at the root: `.claude-plugin/`, `agents/`, `skills/`, `hooks/hooks.json`, `scripts/hooks/`.
- Agent files are generated from one source of truth in `scripts/agents_src.py` (run `python scripts/agents_src.py` to regenerate `agents/`). Edit the source, not the generated files.
- Plugin agents ignore `permissionMode`, `hooks` and `mcpServers`; restrict them with `tools` and `disallowedTools`.
- Hooks run with `node` in exec form so they behave the same on Windows, macOS and Linux.
- Before committing: `python scripts/validate.py`, `python -m unittest discover -s tests`, `node --test tests/hooks.test.mjs`, `claude plugin validate .`.
