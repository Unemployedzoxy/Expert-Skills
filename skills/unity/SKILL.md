---
name: unity
description: Build Unity C# games, scenes, prefabs, input, physics, UI and platform builds.
---

# unity

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. For substantial UI/game/visual work, read the visual quality workflow and original reference catalog; choose relevant examples, inspect exact sources and synthesize an original design. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Read ProjectVersion.txt, package manifest, render pipeline and target platform.
2. Prototype scene using components and prefab composition; separate rules from MonoBehaviour presentation when useful.
3. Use appropriate Update/FixedUpdate timing; manage physics layers, input and object lifetimes.
4. Use ScriptableObjects or versioned data for level/config content; avoid mutable shared asset state.
5. Run EditMode/PlayMode checks and profiler/device builds; verify scene transitions and save recovery.

## Guardrails

Avoid per-frame allocations and Find calls in hot paths. Do not change engine major version or renderer without migration plan.

## Example

An original grid puzzle uses a pure C# board, prefab tiles and EditMode tests for moves.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)
- [original UI, game and application reference catalog](references/reference-catalog.md)
- [visual quality workflow](references/visual-quality.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
