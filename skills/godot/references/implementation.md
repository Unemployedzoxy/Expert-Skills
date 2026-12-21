# godot: comprehensive execution playbook

## Decision and implementation

Read exact Godot version and renderer, scene tree, autoloads, InputMap and export presets. Define reusable scenes and resource data; use script types and signals for clear interfaces. Prefer pure rule data over directly manipulating presentation nodes for gameplay. Separate physics fixed-step from visual interpolation and avoid allocating repeatedly. Scene transition cancels pending signals/timers; save versioned data and test restart. Use headless logic checks when possible, scene run with real inputs and exported platform testing. Validate import paths case-sensitively, font/UI scaling and mobile display. Pick version-matching demos and document dependencies. Avoid generic large singletons.

## Execution notes

Choose _process for presentation and _physics_process for physics. Use groups and signals for decoupling without unbounded event buses. For imports and exports preserve project configuration; test a clean checkout with the same engine version.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | Replace scene during deferred signal callback |
| Action | Connect by lifecycle and invalidate stale work on free |
| Acceptance evidence | No orphan nodes, stale callback or duplicate signal after repeated transitions |
| Negative control | Leave a timer or signal connected to a replaced test scene; the fixture must detect its stale callback or duplicate event. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
