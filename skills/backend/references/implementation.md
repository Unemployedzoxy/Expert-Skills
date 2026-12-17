# backend: comprehensive execution playbook

## Decision and implementation

Model each API action as input -> authorization -> validated domain operation -> transaction -> response; choose error codes based on actual semantics. Define list pagination ordering and cursor stability, bounded query sizes, unique keys, retries with timeout and backoff, and idempotency for side effects. Use DB constraints for consistency, not only pre-checks. For external dependencies specify failure budget and fallback; avoid retrying non-idempotent requests blindly. If using queues, define retry/dead-letter policy and consumer deduplication. Tests: positive flow, invalid schema, unauthenticated, wrong owner, duplicate request, dependency timeout, transaction rollback and concurrency. Include API contract examples and migration/recovery notes.

## Execution notes

Use schema validation on boundaries, application/domain rules internally, and database constraints as backstop. Test duplicate requests under concurrency, not just sequential repeats. Define failure semantics for external calls and reconcile side effects using an outbox if justified.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.
