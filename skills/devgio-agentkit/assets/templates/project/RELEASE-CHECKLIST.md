# Release checklist

Version: [X.Y.Z]   Date: [YYYY-MM-DD]   Release owner: [name]

Tick a box only with evidence. Write the link or command next to it. Write "n/a" and a reason if a step does not apply.

## Scope and sign-off
- [ ] Every acceptance criterion in the plan has evidence: [link]
- [ ] Owner approved this release: [date, how]

## Quality
- [ ] Tests run fresh and pass: [command, exit code]
- [ ] Build, lint and link check pass: [command, exit code]
- [ ] Accessibility check done for user-facing changes: [tool, result]

## Security and privacy
- [ ] Secret scan of the full history is clean: [tool, result]
- [ ] Dependencies reviewed and versions pinned: [lockfile]
- [ ] Open security findings accepted or fixed: [IDs]
- [ ] No personal data, client names or internal paths in public files

## Rights and provenance
- [ ] License audit done; every bundled file is ours or compatible with attribution kept
- [ ] CREDITS and third-party notices match the real inventory
- [ ] IP provenance ledger up to date: [link]
- [ ] Trademark and name conflict screen done: [sources searched]
- [ ] Legal items reviewed: not legal advice; review with a licensed attorney in PR/US

## Documents
- [ ] CHANGELOG updated (Keep a Changelog, semantic version)
- [ ] README install steps run on a clean machine, or marked untested
- [ ] Release notes written from the changelog

## Ship and recover
- [ ] Tag created: [vX.Y.Z]
- [ ] Rollback steps written and tried: [link]
- [ ] Backup taken before deploy: [where]
- [ ] Status file and work log updated
- [ ] Next review date set: [date]
