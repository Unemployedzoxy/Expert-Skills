---
name: godot
description: Build Godot GDScript or C# games with scenes, nodes, signals, resources and exports. Use when this work is requested.
---

# godot

## Procedure

1. Read project.godot, exact engine major/minor, renderer and export targets.
2. Define scenes by responsibility; keep gameplay rules separate from UI and visual nodes.
3. Use signals for bounded event relationships, input map actions and delta-aware movement.
4. Store level definitions as resources or validated data; manage scene changes and save state.
5. Run available headless tests and export checks; playtest actual input, scene transitions and performance.

## Guardrails

Do not mix Godot 3 and 4 APIs. Avoid global singletons for all mutable game state. Verify exported behavior.

## Example

An original puzzle scene contains board controller, tile visuals and a level resource; test restart and solvability.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
