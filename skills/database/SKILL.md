---
name: database
description: Design schemas, queries, indexes, migrations, backups and persistence.
---

# database

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Inspect engine/version, schema, constraints, data volume and access patterns.
2. Choose keys, constraints, transactions and indexes based on actual queries; measure query plans.
3. Design migration compatible with existing rows and readers; dry-run on disposable data.
4. Test nulls, duplication, concurrent writes, constraints, backup restoration and rollback.
5. Measure representative query latency and document operational impact.

## Guardrails

Never run destructive migrations against live data without approval and verified recovery. Indexes cost writes/storage; avoid N+1 queries.

## Example

Add a non-null column by expand/backfill/validate/contract; test old and new application versions.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
