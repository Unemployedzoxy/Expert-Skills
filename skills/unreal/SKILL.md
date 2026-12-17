---
name: unreal
description: Build Unreal Engine games with C++, Blueprints, Gameplay Framework and assets.
---

# unreal

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. For substantial UI/game/visual work, read the visual quality workflow and original reference catalog; choose relevant examples, inspect exact sources and synthesize an original design. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Read .uproject, engine version, plugins, target and input system.
2. Choose Actor/Component/GameMode/GameState/PlayerController ownership deliberately.
3. Prototype with Blueprint or C++; keep sensitive authoritative multiplayer logic on server.
4. Use asset references, replication and event-driven updates consciously; profile tick and loading cost.
5. Run available build, automation and packaged-play tests; inspect logs and representative hardware.

## Guardrails

Do not copy project content without license. Avoid expensive Blueprint Tick and synchronous asset loads in gameplay.

## Example

A cooperative collect game uses authoritative GameState and replicated objectives with UI observing state.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)
- [original UI, game and application reference catalog](references/reference-catalog.md)
- [visual quality workflow](references/visual-quality.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
