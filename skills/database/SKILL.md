---
name: database
description: Design schemas, queries, indexes, migrations, backups and persistence. Use when this work is requested.
---

# database

## Procedure

1. Inspect engine/version, schema, constraints, data volume and access patterns.
2. Choose keys, constraints, transactions and indexes based on actual queries; measure query plans.
3. Design migration compatible with existing rows and readers; dry-run on disposable data.
4. Test nulls, duplication, concurrent writes, constraints, backup restoration and rollback.
5. Measure representative query latency and document operational impact.

## Guardrails

Never run destructive migrations against live data without approval and verified recovery. Indexes cost writes/storage; avoid N+1 queries.

## Example

Add a non-null column by expand/backfill/validate/contract; test old and new application versions.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
