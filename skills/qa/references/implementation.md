# qa: comprehensive execution playbook

## Decision and implementation

Construct a risk matrix from requirements, not just existing tests: critical user path, persistence, boundary, failure, compatibility and accessibility. Define expected result before executing so the test can actually fail. Reproduce known bugs with minimal fixture and capture environment. Add regression that fails with defective behavior. Exercise real integrations where safe and mocks for controlled failures; mocks alone do not prove integration. Test first launch and restart, offline/slow dependency, invalid data, concurrency and UI interaction as relevant. Record exact command, exit, meaningful output and candidate identity. Distinguish product defect, test defect, environment blocker and flaky case.

## Execution notes

Use test matrix columns requirement ID, setup, input, expected, actual, result and evidence. Include negative control: a test should fail when the targeted defect is deliberately present in an isolated fixture.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | User completes an offline edit then reconnects |
| Action | Cross role, network and process-restart cases |
| Acceptance evidence | Pending write replays once, conflict handled visibly, no loss of accepted changes |
| Negative control | Simulate duplicate replay of the same queued action after reconnect; the exactly-once assertion must detect it. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
