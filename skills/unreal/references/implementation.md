# unreal: comprehensive execution playbook

## Decision and implementation

Inspect engine release, target, modules, plugins, networking and renderer. Choose Gameplay Framework ownership intentionally: GameMode rules on authority, GameState shared state, PlayerState player data, Controller input, Pawn/Character embodiment. Use components for reusable features and Blueprint where designer iteration benefits; C++ for stable core logic and performance-sensitive paths as justified. Use DataAssets and explicit asset references; avoid heavy loads on critical paths. Test replication under simulated latency, join-in-progress, scene travel, pause and packaged configuration. Use automation tests and Insights profile. Never treat compilation or editor play as proof of final packaged behavior.

## Execution notes

Keep replicated state on the appropriate Gameplay Framework class and avoid replicating presentation-only data. Use Unreal Insights to inspect frame bottlenecks and verify packaged behavior differs appropriately from editor.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | Two local clients interact with one persistent object |
| Action | Trace ownership, authoritative change and each client's replicated state under latency |
| Acceptance evidence | Both clients converge on server state; invalid request cannot alter it |
| Negative control | In a local test actor simulate a state transition without the declared authority; assert the ownership invariant flags the invalid transition. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
