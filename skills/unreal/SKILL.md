---
name: unreal
description: Build Unreal Engine games with C++, Blueprints, Gameplay Framework and assets. Use when this work is requested.
---

# unreal

## Procedure

1. Read .uproject, engine version, plugins, target and input system.
2. Choose Actor/Component/GameMode/GameState/PlayerController ownership deliberately.
3. Prototype with Blueprint or C++; keep sensitive authoritative multiplayer logic on server.
4. Use asset references, replication and event-driven updates consciously; profile tick and loading cost.
5. Run available build, automation and packaged-play tests; inspect logs and representative hardware.

## Guardrails

Do not copy project content without license. Avoid expensive Blueprint Tick and synchronous asset loads in gameplay.

## Example

A cooperative collect game uses authoritative GameState and replicated objectives with UI observing state.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
