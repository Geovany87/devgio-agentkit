# Contributing

Thanks for helping. Contributions are accepted under the MIT License.

## Rules of the house
1. Open an issue first for anything bigger than a typo.
2. Work in a branch, ideally a git worktree (`git worktree add .worktrees/<topic> -b feat/<topic>`). Never commit to `main` directly.
3. Agents are generated: edit `scripts/agents_src.py`, then run `python scripts/agents_src.py`.
4. The skill mirror is generated: run `python scripts/sync_mirrors.py` after editing `skills/devgio-agentkit/`.
5. Facts that change (prices, versions, laws, platform rules) need a source URL, a date and a confidence tag (V3, V2, V1, UNVERIFIED, EST).
6. Do not paste text from CC BY-SA, GPL or proprietary sources. Link to them instead.

## Before you open a pull request
```bash
python scripts/validate.py
python -m unittest discover -s tests -v
node --test tests/hooks.test.mjs
claude plugin validate .
```
All must pass. Describe what you changed, why, and how you verified it.
