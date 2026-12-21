# code-review: comprehensive execution playbook

## Decision and implementation

Read exact integrated diff and surrounding callers including configuration, tests and data migrations. Trace control/data flow through errors, cancellation, concurrency, authorization and cleanup. Check compatibility old/new, test strength and whether changes exceed scope. Prioritize defects with triggering input, file/line, expected/actual and impact; no invented findings. Review UI behavior from rendered artifacts where possible. Separate must-fix from optional improvement. If tests ran against different revision, mark stale. After fix inspect new diff, validate affected evidence and preserve open issues.

## Execution notes

Report findings ordered by impact. Anchor exact line and code path, with a concrete triggering input. If review is limited to a diff, state that. Distinguish no findings from evidence that all requirements pass.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | Migration looks safe on a fresh database only |
| Action | Review existing rows, mixed versions and lock/rollback evidence |
| Acceptance evidence | Findings anchored to exact reproducer; unchanged code not falsely certified |
| Negative control | Seed an incompatible migration or omitted constraint in a local test diff; the review must cite the affected caller and failing compatibility test. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
