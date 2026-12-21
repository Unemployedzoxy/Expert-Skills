# database: comprehensive execution playbook

## Decision and implementation

Start with workload sketches (write rate, frequent queries, tenant boundaries). Define uniqueness/foreign keys and transactional ownership before indexes. Obtain query plans for important queries and inspect real cardinality. Design schema changes in additive stages: add compatible structure, backfill bounded batches, verify data, switch readers, retire old structure only after approval. Confirm null/default semantics and timezone representation. Test two connections for races, constraints, transaction abort, migration on old fixture and backup recovery. Record lock and disk costs where material; never run production migration simply to prove local code.

## Execution notes

For large backfills, consider batches and measure lock duration. Check EXPLAIN plans with realistic cardinality. Test transaction isolation with two connections. A backup is not evidence of recoverability until a restore succeeds.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | Add required field to populated table with old app running |
| Action | Expand nullable, bounded backfill, reconcile, validate, contract after compatibility window |
| Acceptance evidence | Old and new writes survive interruption; no unexplained row drift |
| Negative control | Seed a row skipped by the backfill or an incompatible old writer in a disposable database; the reconciliation/compatibility check must fail. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
