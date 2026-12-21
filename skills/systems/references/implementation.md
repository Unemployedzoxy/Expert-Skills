# systems: comprehensive execution playbook

## Decision and implementation

Map OS interfaces, kernel/user boundary, privileges, process lifecycle, handles, memory, IPC and persistence. Identify supported target versions/architectures and resource floor. Choose documented platform API; isolate platform-specific adapters behind explicit contracts. Handle signals/shutdown, cancellation, timeouts, partial writes and permission errors; avoid race-prone shared state. Test in disposable VM/fixtures when privileged, boot or hardware behavior is involved. Instrument startup/memory/I/O and profile low-spec target instead of extrapolating. Document install/rollback and device-specific uncertainty.

## Execution notes

Design explicit initialization and shutdown ordering. Record handles, processes and memory ownership in a table. Reproduce crash recovery without persistent privileged changes; profile system calls and resource lifetime only as authorized.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | Low-memory desktop service retains memory each cycle |
| Action | Measure RSS with fixed workload and inspect teardown |
| Acceptance evidence | Bounded resource curve, unchanged public behavior, no hidden target assumption |
| Negative control | Introduce one retained test resource across a synthetic lifecycle; the repeated teardown/resource check must flag it. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
