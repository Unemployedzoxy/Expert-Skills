---
name: godot
description: Build Godot GDScript or C# games with scenes, nodes, signals, resources and exports.
---

# godot

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. For substantial UI/game/visual work, read the visual quality workflow and original reference catalog; choose relevant examples, inspect exact sources and synthesize an original design. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Read project.godot, exact engine major/minor, renderer and export targets.
2. Define scenes by responsibility; keep gameplay rules separate from UI and visual nodes.
3. Use signals for bounded event relationships, input map actions and delta-aware movement.
4. Store level definitions as resources or validated data; manage scene changes and save state.
5. Run available headless tests and export checks; playtest actual input, scene transitions and performance.

## Guardrails

Do not mix Godot 3 and 4 APIs. Avoid global singletons for all mutable game state. Verify exported behavior.

## Example

An original puzzle scene contains board controller, tile visuals and a level resource; test restart and solvability.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)
- [original UI, game and application reference catalog](references/reference-catalog.md)
- [visual quality workflow](references/visual-quality.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
