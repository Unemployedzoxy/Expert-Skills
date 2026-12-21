# verification: comprehensive execution playbook

## Decision and implementation

Define requirement IDs with observable expected outcomes and mandatory/optional checks. Describe precondition, postcondition and invariants; map failure transitions and state ownership. Use types/schema/constraints and tests before formal tools; only proof artifacts justify formal proof. Final candidate identity must be reproducible; bind each result to commit or sorted file digest, tool version, command and evidence. A passed certificate requires every mandatory check and review gate; stale, missing or unrun evidence blocks acceptance. Mark independent review unavailable when it cannot be performed. Rerun affected checks after edits. See MCA and certificate templates.

## Execution notes

Compute candidate identity via exact Git commit for clean source, or hash a deterministic sorted list of path and content hashes for dirty candidate. Bind each check to that identity. Record tool versions, start/end time, command, result and artifact path. Recompute after changes and rerun affected evidence.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | Test passes because no legal states generated |
| Action | Prove domain nonempty and exercise intentionally wrong candidate |
| Acceptance evidence | Negative control fails and valid case passes; unchecked obligations remain open |
| Negative control | Use an empty generator or deliberately invalid candidate; assert that reachable-state and oracle checks detect vacuity or violation. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
