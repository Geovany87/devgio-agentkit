# Security Incident Record

Use when: a confirmed security event affects an owned or client-administered system, including an AI feature. Times in UTC. Containment stays inside owned controls; no hack-back.

## Summary
- Incident ID / severity / status: <INCIDENT ID> / <SEV 1-4> / <OPEN, CONTAINED, CLOSED>
- Incident commander: <NAME>
- Detected at (UTC) and by what: <TIMESTAMP>, <ALERT OR REPORTER>
- Affected assets and data classes: <ASSET>, <DATA CLASSES>
- Scope and confidence: <WHAT IS KNOWN, WHAT IS NOT>

## Timeline (UTC)
| Time | Event or action | By |
|---|---|---|
| <TIMESTAMP> | <ACTION> | <NAME> |

## Evidence and chain of custody
| Item | Location | SHA-256 | Collected by / time | Handed to |
|---|---|---|---|---|
| <LOG OR FILE> | <SECURE STORE> | <HASH> | <NAME, TIMESTAMP> | <NAME> |

## Containment (owned controls only)
- Hosts or segments isolated: <ASSET>
- Sessions and tokens revoked; secrets rotated: <WHICH, WHEN>
- Integrations, MCP servers, AI tools or feature flags disabled: <WHICH>
- Indicators blocked at owned firewall or WAF: <INDICATOR TYPE, COUNT>

## Eradication and recovery
- Root cause: <CAUSE>
- Rebuilt from known-good source: <ARTIFACT, VERSION>
- Backup checked clean and restore verified: <BACKUP ID, RESULT>
- Monitoring for recurrence until: <DATE>

## Notifications
- Provider / insurer / counsel / regulators / affected people: <WHO, WHEN, BY WHOM>
- Counsel decides duties and deadlines. Not legal advice; review with a licensed attorney in PR/US.

## Lessons and actions
| Gap | Action | Owner | Due | Retest result |
|---|---|---|---|---|
| <GAP> | <ACTION> | <OWNER> | <DATE> | <RESULT> |
