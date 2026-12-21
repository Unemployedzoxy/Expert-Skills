# debugging: comprehensive execution playbook

## Decision and implementation

Baseline the exact failing command/behavior with version and smallest fixture; preserve user state. Classify first failing layer: environment/toolchain, configuration, compile/type, runtime/state, data, network, UI or test. Trace input to output and compare known-good path. Use logs, breakpoints, bisect or narrow probes where appropriate; change one variable per hypothesis. Avoid broad dependency changes, reinstall or cache deletions without reason. Establish regression reproducing root cause, apply minimal patch, rerun exact failure and neighboring behavior. State observed root cause vs hypotheses.

## Execution notes

Use a minimal reproduction with known input, expected output and actual results; change one variable per probe. For regressions consider git bisect on a clean worktree. Preserve baseline logs and make regression test fail before fix when feasible.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | Crash occurs after long async workload |
| Action | Use trace to isolate first divergence and falsify competing hypotheses |
| Acceptance evidence | Observed root cause confirmed by targeted change, reproducer and adjacent tests |
| Negative control | Reintroduce the demonstrated faulty behavior in a disposable regression fixture; the original reproducer must catch it. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
