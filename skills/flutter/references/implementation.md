# flutter: comprehensive execution playbook

## Decision and implementation

Read pubspec and existing state/navigation strategy. Choose widgets from actual platform UX; separate repository/domain from widget state. Use constraints rather than hardcoded screen widths, account for keyboard and nested scroll, handle async errors and dispose controllers. Use platform-specific channels only for real native needs; bound message shape and test unavailable implementations. Check list keys, state reset after reorder, semantic labels, motion and text scaling. Run flutter analyze/test and build for requested platform; test release/profile mode performance.

## Execution notes

Choose widget tests for isolated states and integration tests for device workflows. Use keys for reordered stateful lists. Profile on release/profile builds instead of using debug FPS as performance evidence.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | Navigate away during async fetch; rotate or suspend app |
| Action | Cancel owner callbacks and persist meaningful state through lifecycle |
| Acceptance evidence | No stale setState, duplicated callback or lost saved state |
| Negative control | Leave a test subscription alive during disposal in a fixture; the repeated lifecycle test must detect a duplicate or stale callback. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
