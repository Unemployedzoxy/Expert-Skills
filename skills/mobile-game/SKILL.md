---
name: mobile-game
description: Develop original Android or iOS casual games, touch controls, scalable puzzles and saved progression.
---

# mobile-game

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. For substantial UI/game/visual work, read the visual quality workflow and original reference catalog; choose relevant examples, inspect exact sources and synthesize an original design. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Choose engine using target devices, 2D/3D complexity and existing tools; build a vertical slice.
2. Separate fixed-step rules or turn-based state from rendering/input; express stages as validated data.
3. Design readable touch targets, clear feedback, pause/resume, no-network play and save schema versioning.
4. Validate level solvability with a solver or independent rule replay where applicable; seed generated levels.
5. Build/test on device, measure frame pacing, memory, load times and interrupted sessions.

## Guardrails

Do not copy a commercial puzzle's layouts or assets. Use fair, optional rewards and no paid-chance mechanics; prototype fun before adding extras.

## Example

1000 story stages: versioned level IDs, validated solutions, chapter data and atomic progress saves.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)
- [original UI, game and application reference catalog](references/reference-catalog.md)
- [visual quality workflow](references/visual-quality.md)
- [original mobile game workflow, adapted](references/mobile-game-workflow.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
