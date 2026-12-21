# adversarial-testing: comprehensive execution playbook

## Decision and implementation

Choose property appropriate to domain (roundtrip, conservation, invariant, monotonicity, valid state transition). Use a seeded bounded generator and safe disposable copy for mutation/fault campaigns. Build simple oracle or metamorphic relation where justified, validate harness with negative control, record minimal shrunk reproduction. Distinguish equivalent/invalid/surviving mutants and product vs test defects. Test order-dependent sequences, repeated operations, invalid inputs and dependency failure. Never target live systems; set explicit CPU/time/memory budgets. Fix confirmed issues and add regression. Report denominator, seed, actual executed coverage and limitations.

## Adaptive challenge execution

Use the [AURA campaign playbook](adversarial-testing.md) and its local budget planner for mandatory-first risk triage. Validate the oracle with a known good and wrong case before counting survival; retain original and minimized replay, distinguish flaky leads and harness errors, and preserve unresolved required probes when time or tools run out. For repairs, reproduce pre-fix failure and test post-fix regression plus fresh campaign inputs. Record actual coverage and candidate provenance.

## Execution notes

Choose properties from contracts: invariants, idempotence, conservation, monotonicity, round-trip or commutativity where valid. Record PRNG seed and shrunk counterexample. Run mutation tests only in an isolated copy with explicit budget.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | Random failure reproduces only every few runs |
| Action | Capture seed, trace, environment and minimize fixture; estimate recurrence |
| Acceptance evidence | Same failing property reproduced or uncertainty recorded; replay plus fresh campaign after correction |
| Negative control | Feed an isolated known counterexample through the property oracle; failure and replay must be observed before assessing campaign coverage. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
