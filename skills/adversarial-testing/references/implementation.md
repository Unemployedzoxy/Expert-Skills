# adversarial-testing: comprehensive execution playbook

## Decision and implementation

Choose property appropriate to domain (roundtrip, conservation, invariant, monotonicity, valid state transition). Use a seeded bounded generator and safe disposable copy for mutation/fault campaigns. Build simple oracle or metamorphic relation where justified, validate harness with negative control, record minimal shrunk reproduction. Distinguish equivalent/invalid/surviving mutants and product vs test defects. Test order-dependent sequences, repeated operations, invalid inputs and dependency failure. Never target live systems; set explicit CPU/time/memory budgets. Fix confirmed issues and add regression. Report denominator, seed, actual executed coverage and limitations.

## Execution notes

Choose properties from contracts: invariants, idempotence, conservation, monotonicity, round-trip or commutativity where valid. Record PRNG seed and shrunk counterexample. Run mutation tests only in an isolated copy with explicit budget.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.
