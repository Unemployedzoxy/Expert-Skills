# performance: comprehensive execution playbook

## Decision and implementation

Define workload and metric before optimizing, with target hardware/OS, build mode, data and baseline. Measure startup, per-frame, latency distribution or memory as appropriate, repeat runs and distinguish cold/warm. Profile CPU, I/O, GPU, allocation or network to locate dominant cost. Make one focused change, validate correctness, repeat same workload. Avoid optimizing irrelevant microbenchmark or lowering visual quality silently. Set adaptive quality budgets and fallbacks for low-resource devices. Report baseline/new measurements, sample count, environment, tradeoffs and regressions.

## Execution notes

Sample repeat runs with consistent data and build mode; report median and high-percentile or range when appropriate. Use profiles to identify hot paths, measure after change, and retain an easy rollback if quality or correctness regresses.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | p99 increases but average improves |
| Action | Repeat paired same-load measurements and trace queueing |
| Acceptance evidence | Report tail, throughput and errors together; accept only declared budgets |
| Negative control | Inject a controlled tail-only delay in local synthetic load; the declared p99 gate must flag it even if the mean remains within budget. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
