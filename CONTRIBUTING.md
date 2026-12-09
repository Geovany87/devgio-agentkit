# Contributing

DevGio AgentKit is open source under the MIT License, and **any developer is welcome to improve it**: fix a bug, add an agent, update a fact that changed, translate a reference, or build a new skill. Contributions are accepted under the MIT License.

## How to contribute (fork and pull request)
1. **Find or open an issue.** Look for [`good first issue`](https://github.com/Geovany87/devgio-agentkit/labels/good%20first%20issue) and [`help wanted`](https://github.com/Geovany87/devgio-agentkit/labels/help%20wanted), or open one with the templates. Typos and small fixes can go straight to a pull request. Ideas and questions go to [Discussions](https://github.com/Geovany87/devgio-agentkit/discussions).
2. **Fork** the repository on GitHub and clone your fork.
3. **Branch in a worktree** (the project's own rule): `git worktree add .worktrees/<topic> -b feat/<topic>`. Never commit to `main`.
4. **Make the change** following the house rules below, and add or update tests.
5. **Run the checks** (below). All must pass.
6. **Open a pull request** against `main` and fill in the template. CI runs on Ubuntu and Windows. A maintainer reviews and merges.

Try your change in Claude Code before opening the pull request: `claude --plugin-dir .` loads the plugin from your checkout.

## House rules
1. Agents are generated: edit `scripts/agents_src.py`, then run `python scripts/agents_src.py`. Never edit `agents/*.md` by hand.
2. The skill mirror is generated: run `python scripts/sync_mirrors.py` after editing `skills/devgio-agentkit/`.
3. Facts that change (prices, versions, laws, platform rules) need a source URL, a date and a confidence tag (V3, V2, V1, UNVERIFIED, EST). Add them to `docs/RESEARCH-LEDGER.md` too.
4. Do not paste text from CC BY-SA, GPL or proprietary sources. Link to them instead.
5. Keep `SKILL.md` under 500 lines and descriptions under 1,024 characters; put detail in `references/`.
6. Hooks must stay cross-platform (Node, exec form) and must fail open on malformed input.
7. Legal, tax and compliance content stays marked as general information, not legal advice.

## Run the checks
```bash
python -m pip install pyyaml
python scripts/validate.py
python scripts/agents_src.py --check
python scripts/sync_mirrors.py --check
python -m unittest discover -s tests -v
node --test tests/hooks.test.mjs
claude plugin validate .
```

## Releases
Maintainers bump the version in `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `gemini-extension.json` and the skill metadata together (the validator checks they match), update `CHANGELOG.md`, tag `vX.Y.Z` and publish a GitHub release.

## Code of conduct
Everyone taking part follows the [Code of Conduct](CODE_OF_CONDUCT.md).
