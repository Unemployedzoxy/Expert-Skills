---
name: game-design
description: Design original 2D/3D games, core loops, mechanics, levels and player progression.
---

# game-design

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. For substantial UI/game/visual work, read the visual quality workflow and original reference catalog; choose relevant examples, inspect exact sources and synthesize an original design. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Define audience, core verb, win/lose conditions, input and target session length.
2. Study current comparable games and official samples; extract principles, not exact levels, visuals or characters.
3. Prototype one playable loop and one readable tutorial before adding progression.
4. Keep rules deterministic when feasible; separate level data, simulation, presentation and saves.
5. Playtest onboarding, difficulty spikes, failure recovery, accessibility and restart.

## Guardrails

Do not clone proprietary assets or use manipulative progression. Avoid random paid rewards, punitive streaks and currency clutter.

## Example

A story puzzle uses independent board rules, authored level files and book chapters unlocked by completion.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)
- [original UI, game and application reference catalog](references/reference-catalog.md)
- [visual quality workflow](references/visual-quality.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
