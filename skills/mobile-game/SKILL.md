---
name: mobile-game
description: Develop original Android or iOS casual games, touch controls, scalable puzzles and saved progression. Use when this work is requested.
---

# mobile-game

## Procedure

1. Choose engine using target devices, 2D/3D complexity and existing tools; build a vertical slice.
2. Separate fixed-step rules or turn-based state from rendering/input; express stages as validated data.
3. Design readable touch targets, clear feedback, pause/resume, no-network play and save schema versioning.
4. Validate level solvability with a solver or independent rule replay where applicable; seed generated levels.
5. Build/test on device, measure frame pacing, memory, load times and interrupted sessions.

## Guardrails

Do not copy a commercial puzzle's layouts or assets. Use fair, optional rewards and no paid-chance mechanics; prototype fun before adding extras.

## Example

1000 story stages: versioned level IDs, validated solutions, chapter data and atomic progress saves.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
