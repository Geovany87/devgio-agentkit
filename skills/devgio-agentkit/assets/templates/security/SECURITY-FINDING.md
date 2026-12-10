# Security Finding - DRAFT

Use when: reporting one issue from a code review, scan, scoped test or AI red-team. Keep it safe to share: no secrets, no personal data, no attack code.

- Finding ID / title: <FINDING ID> / <SHORT TITLE>
- Severity / confidence: <CRITICAL, HIGH, MEDIUM, LOW> / <CONFIRMED, LIKELY, POSSIBLE>
- Asset / owner / environment: <ASSET> / <OWNER> / <ENVIRONMENT>
- Scope reference (signed AUTHORIZED-TEST-SCOPE, or "code review"): <SCOPE ID>
- Found on (UTC) / by / test account (no passwords): <TIMESTAMP> / <NAME> / <TEST ACCOUNT ID>
- Affected version or configuration: <VERSION>
- References if any (CVE, CWE, KEV listing, ASVS or ATT&CK mapping), each with its source date: <IDS, DATES>

## Impact
<WHO OR WHAT IS AFFECTED, PRECONDITIONS, LIKELY RESULT>

## Safe reproduction summary
<NON-DESTRUCTIVE, IN-SCOPE STEPS DESCRIBED IN PLAIN WORDS>

## Evidence
- Location (secure store) and SHA-256: <LOCATION>, <HASH>
- Redactions applied: <WHAT WAS REDACTED>

## Root cause
<CAUSE>

## Remediation
- Fix: <FIX>
- Interim mitigation or compensating control: <CONTROL>
- Staged rollout: staging <DATE>, canary <DATE>, production <DATE>
- Owner / due date (per patch priority) / exception expiry if any: <OWNER> / <DATE> / <DATE>

## Retest
- Method / result / date / tester: <METHOD> / <PASS OR FAIL> / <DATE> / <NAME>
- Residual risk: <RISK>
