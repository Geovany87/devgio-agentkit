# Authorized Security Test Scope and Rules of Engagement - DRAFT

Template - not legal advice; review with a licensed attorney in PR/US before use.
Use when: before any pentest, purple-team exercise or AI red-team. Not an authorization until signed by both parties. No signature, no testing.

## 1. Parties
- Asset owner (legal entity): <CLIENT LEGAL NAME>
- Authorizing signer, title and proof of authority over every asset below: <SIGNER NAME, TITLE, PROOF>
- Testing party and named human operators: <TESTER ORG>, <OPERATOR NAMES>
- Note: DevGio agents plan and report only. Named human operators run every active tool.

## 2. Targets in scope (list exactly; never inferred)
| Asset | Type (domain, IP, app, API, repo, cloud account, AI endpoint) | Environment | Owner confirmed by |
|---|---|---|---|
| <ASSET> | <TYPE> | <staging/production> | <NAME, DATE> |

## 3. Excluded systems
- <EXCLUDED ASSET>
- Shared hosting, CDN, SaaS, payment and other third-party systems are excluded unless their owner signs a separate written permission, attached as <ATTACHMENT ID>.

## 4. Methods
- Allowed: <SPECIFIC METHODS, e.g. configuration review, authenticated checks with supplied test accounts, rate-limited scanning>
- Prohibited: denial-of-service, destructive tests, persistence, credential capture, data removal, malware, social engineering, detection evasion outside the agreed exercise, anything not listed as allowed.
- State-changing checks need separate written approval per check: <YES/NO, APPROVER>

## 5. Window and limits
- Test window and time zone: <START> to <END> <TIME ZONE>
- Source addresses: <SOURCE IPS>
- Test accounts and test data (synthetic only): <TEST ACCOUNT IDS>
- Rate and concurrency limits: <REQUESTS PER SECOND>, <MAX PARALLEL>
- Human approval before each active step by: <APPROVER NAME>

## 6. Stop conditions
Stop at once, notify the emergency contact and keep minimal evidence if any occur:
- service slowdown or instability;
- unexpected personal data, credentials or secrets;
- access to a system not listed in section 2;
- any safety or physical-process impact;
- any doubt that the authorization still covers the activity.

## 7. Emergency contacts (24/7)
| Side | Name | Role | Phone | Email |
|---|---|---|---|---|
| Owner | <NAME> | <ROLE> | <PHONE> | <EMAIL> |
| Tester | <NAME> | <ROLE> | <PHONE> | <EMAIL> |

## 8. Client data and evidence handling
- Data the testers may view: <DATA CLASSES>; data they must not copy: <DATA CLASSES>
- Evidence store, encryption and access list: <LOCATION>, <ENCRYPTION>, <PEOPLE>
- Evidence integrity: UTC timestamps and SHA-256 hashes.
- Retention and deletion date, with written confirmation: <DATE>
- Report recipients and confidentiality: <RECIPIENTS>

## 9. Reporting, fixes and retest
- Findings delivered in SECURITY-FINDING format by: <DATE>
- Fixes staged (staging, canary, production) by the owner; retest window: <DATES>

## 10. Governing law
<Puerto Rico | Pennsylvania> (PR clients: Puerto Rico; PA and other mainland clients: Pennsylvania).

## 11. Signatures
| | Asset owner | Testing party |
|---|---|---|
| Name | <NAME> | <NAME> |
| Title | <TITLE> | <TITLE> |
| Signature | ____________________ | ____________________ |
| Date | <DATE> | <DATE> |
