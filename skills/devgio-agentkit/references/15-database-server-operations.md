# Databases and servers: schema, backups, patching and hardening

Checked 2026-12-09. Re-check versions before relying on them.

Confidence tags follow `11-research-evidence.md`. Dated facts come from the DevGio dated-claims note of 2026-12-09 (`docs/research/2026-12-09-v1.1-dated-claims.md` in the plugin repo).

## The approval rule (always)
Every destructive or production step needs all four before it starts:
1. Written owner approval that names the exact step.
2. A verified backup: taken in this window and proven by a test restore.
3. A rollback plan with a named rollback owner.
4. An agreed maintenance window.

Destructive or production steps include: `DROP`, `TRUNCATE`, bulk `DELETE` or `UPDATE`, destructive migrations, `REINDEX` on production, restores over live data, failover, DNS or firewall changes, OS or database patches, and deleting backups. Without approval, stop and hand back. Inspect read-only first.

## Schema and migration discipline
- Migrations live in version control and run through one tool (for example Prisma Migrate, Drizzle Kit or Flyway). Never hand-edit production schema.
- Expand and contract: add the new column or table; deploy code that writes both; backfill in batches; switch reads; drop the old part in a later release.
- Never ship destructive DDL in the same release as the code change that needs it.
- Set lock and statement timeouts for migrations. In PostgreSQL, build indexes with `CREATE INDEX CONCURRENTLY`.
- Test every migration on staging with production-sized, anonymized data. Check key queries with `EXPLAIN (ANALYZE)`.
- Put rules in the database: `NOT NULL`, foreign keys, unique and check constraints; row-level security for multi-tenant data.
- Each migration has a written down-migration or forward-fix plan.

## Backups with tested restore
- Agree RPO (how much data you can lose) and RTO (how long you can be down) with the owner, per system, in writing.
- Keep at least one copy offsite and immutable or offline. Encrypt backups and use separate credentials for them.
- Use point-in-time recovery (WAL archiving for PostgreSQL) when RPO is under a day.
- A finished backup job is not proof. Run a restore drill on a schedule into an isolated environment, check integrity, smoke-test the app, and record the RPO and RTO you actually achieved.
- Alert on backup age and failed jobs.

## PostgreSQL 18.7 notes
Released 2026-11-12 [V1, release notes only].
- Minor release: no dump and restore needed within 18.x. Coming from before 18.6? Read the 18.6 notes too.
- After updating, take a fresh full backup. Do not trust existing incremental backups; use the new full backup as the base for later incrementals.
- REINDEX after updating: B-tree indexes on `bpchar` (unbounded `char`) columns (`CHAR(n)` is not at risk) and `pg_trgm` `gist_trgm_ops` indexes. Also GIN indexes if you suspect corruption, and TOAST indexes if "missing chunk number" errors appear.
- Rebuild C-language extensions (new composite-type protection). Do not turn off the `composite_type_mismatch` check without a security review.
- Check partitioned tables for invalid `NOT NULL NO INHERIT` constraints created by `CREATE TABLE ... LIKE`.
- The release fixes about 50 CVEs; read the list on the release page.

Read-only inventory queries (run on a replica or staging first):
```sql
-- B-tree indexes on unbounded bpchar columns
SELECT DISTINCT i.indexrelid::regclass AS index_name
FROM pg_index i
JOIN pg_class c ON c.oid = i.indexrelid
JOIN pg_am am ON am.oid = c.relam AND am.amname = 'btree'
JOIN pg_attribute a ON a.attrelid = i.indrelid AND a.attnum = ANY (i.indkey)
WHERE a.atttypid = 'bpchar'::regtype AND a.atttypmod = -1;
-- Indexes using gist_trgm_ops
SELECT i.indexrelid::regclass AS index_name
FROM pg_index i JOIN pg_opclass o ON o.oid = ANY (i.indclass)
WHERE o.opcname = 'gist_trgm_ops';
```
Plan `REINDEX INDEX CONCURRENTLY` per index under the approval rule.

## Patching runbook (staging first)
1. Inventory: versions, extensions, OS, exposed ports, data class, end-of-life dates.
2. Triage with vendor advisories and the CISA Known Exploited Vulnerabilities catalog.
3. Suggested internal targets [EST, DevGio default, not a standard; the owner may change them]: actively exploited and internet-facing critical, 24 hours; other critical, 72 hours; high, 14 days; medium, 30 days; low, 90 days.
4. Staging: same versions as production, restore a recent backup, apply the patch, run migrations, tests and smoke checks.
5. Approval rule: owner approval, verified backup, window, rollback owner.
6. Production: replica or canary first, then primary. Confirm the running version (`SELECT version();`, package version) and smoke-test.
7. Watch errors, latency and logs. If unstable, roll back or fail over, keep the evidence and write a short postmortem.

## Server hardening baseline
- [ ] Supported, minimal OS image; unused services and ports off.
- [ ] Least privilege: named admin accounts, no shared root, `sudo` logged. One database role per app with only the grants it needs; apps never connect as superuser.
- [ ] SSH: keys only (`PasswordAuthentication no`), `PermitRootLogin no`, access through a VPN or bastion. MFA on cloud consoles.
- [ ] Firewall denies inbound by default. Database ports are never open to the internet, only to app hosts.
- [ ] TLS everywhere, including database connections (`sslmode=verify-full` for PostgreSQL clients); certificates renew automatically.
- [ ] Secrets in a secret manager and rotated; never in the repo or images.
- [ ] Logging: auth, `sudo`, database connections and DDL go to a central store that server admins cannot edit. Clocks synced.
- [ ] Outbound traffic limited to what the server needs.

## Monitoring
| Area | Alert on |
|---|---|
| Database | Connections near the limit, slow p95 queries, blocked locks, replication lag, disk and WAL growth, vacuum falling behind |
| Server | CPU, memory, disk, certificate expiry, failed logins, unexpected outbound traffic |
| Backups | Last successful backup too old, overdue restore drill |

## Route to agents
| Need | Agent |
|---|---|
| Schema, migrations, backups, patching, hardening | `database-server-ops-engineer` |
| Hosting, CI/CD, DNS, observability, cost | `devops-cloud-engineer` |
| App-side data access and ORM code | `mern-systems-architect` |
| Security review before production changes | `security-ip-legal-auditor` |

## Sources
- https://www.postgresql.org/docs/18/release-18-7.html (release date 2026-11-12, V1; checked 2026-12-09)
- https://www.cisa.gov/known-exploited-vulnerabilities-catalog (general reference; not re-checked this cycle)
