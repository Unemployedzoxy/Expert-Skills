# unity: comprehensive execution playbook

## Decision and implementation

Check installed version, renderer (Built-in/URP/HDRP), package lock, target graphics APIs and input package. Divide pure simulation, scene glue, UI, data assets and persistence. Prefer event-driven feedback, prefab variants and explicit ownership; use object pooling only if measured. Keep rules testable without animation/scene. Validate assets and ScriptableObjects, avoid modifying shared project assets at runtime, serialize versioned saves outside assets. Test scene transitions, destroyed objects, loading failure, physics time step, rebinding controls, pause/resume and mobile background. Use edit/play tests and build target. Review frame profiler, GC, draw calls and shader compatibility. If GUI is unavailable, report missing editor scene/asset verification.

## Execution notes

Keep serialized references stable when renaming/moving assets. Use assembly definitions and test assemblies selectively. Profile representative devices rather than Editor-only. Verify Android/iOS export settings, Input System action mappings and low-memory scene transitions.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | Enter and exit gameplay scene repeatedly |
| Action | Track owned event subscriptions and release resources on unload |
| Acceptance evidence | One callback per action after each reload; no growing retained-resource count |
| Negative control | Omit disposal of one synthetic event subscriber; repeated PlayMode scene reload must detect excess callbacks. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
