---
name: unity
description: Build Unity C# games, scenes, prefabs, input, physics, UI and platform builds. Use when this work is requested.
---

# unity

## Procedure

1. Read ProjectVersion.txt, package manifest, render pipeline and target platform.
2. Prototype scene using components and prefab composition; separate rules from MonoBehaviour presentation when useful.
3. Use appropriate Update/FixedUpdate timing; manage physics layers, input and object lifetimes.
4. Use ScriptableObjects or versioned data for level/config content; avoid mutable shared asset state.
5. Run EditMode/PlayMode checks and profiler/device builds; verify scene transitions and save recovery.

## Guardrails

Avoid per-frame allocations and Find calls in hot paths. Do not change engine major version or renderer without migration plan.

## Example

An original grid puzzle uses a pure C# board, prefab tiles and EditMode tests for moves.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
