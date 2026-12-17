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
