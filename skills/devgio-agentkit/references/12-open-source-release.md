# Open-source release checklist

## Repository files
- `README.md`: what it is, who it is for, install in one or two commands, a short example, status and limits.
- `LICENSE`: the full license text (this project: MIT).
- `CREDITS.md`: upstream projects, their licenses, and what was borrowed or inspired.
- `CHANGELOG.md`: [Keep a Changelog](https://keepachangelog.com) format, [Semantic Versioning](https://semver.org).
- `CONTRIBUTING.md`: how to run checks, how to propose changes.
- `SECURITY.md`: how to report a vulnerability privately.

## Before making it public
1. Secret scan the whole history (Gitleaks), not just the latest commit.
2. Remove personal data: private emails, phone numbers, client names, internal paths.
3. License audit: every bundled file is yours or under a compatible license with attribution kept. Do not bundle CC BY-SA or GPL material inside an MIT tree; link to it instead.
4. Trademark: do not use other companies' logos or names in a way that suggests endorsement. Search your own project name for conflicts.
5. CI green: validation, tests, link check.
6. Tag the release (`vX.Y.Z`) and write release notes from the changelog.

## Plugin distribution (Claude Code)
- `.claude-plugin/plugin.json` (manifest) and `.claude-plugin/marketplace.json` (so the repo is its own marketplace, plugin `source: "./"`).
- Users install with:
  ```
  /plugin marketplace add <owner>/<repo>
  /plugin install <plugin>@<marketplace>
  ```
- Run `claude plugin validate .` before every release.
- Other agents (Codex, Cursor, Gemini CLI and more) can install the skill with the open Agent Skills CLI: `npx skills add <owner>/<repo>`.

## Credits wording
Name the upstream project, its author, its license and the nature of the use ("workflow inspired by", "pattern adapted from", "optional integration with"). Never claim rights in upstream material. Copyright protects expression, not ideas or methods, so workflows can be reimplemented in your own words, but copied text keeps its original license.
