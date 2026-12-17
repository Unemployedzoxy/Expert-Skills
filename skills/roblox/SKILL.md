---
name: roblox
description: Build original Roblox experiences using Luau, Studio, server/client replication, UI and persistence.
---

# roblox

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. For substantial UI/game/visual work, read the visual quality workflow and original reference catalog; choose relevant examples, inspect exact sources and synthesize an original design. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Inspect place structure, services, Luau scripts and available Studio workflow.
2. Prototype gameplay with clear server-owned state and thin local input/presentation.
3. Validate all RemoteEvent and RemoteFunction inputs server-side, including ranges, ownership and cooldowns.
4. Design DataStore persistence with explicit error handling and bounded retries; test in isolated environments.
5. Use Studio multiplayer testing for latency, replication, respawn, mobile controls and saves.

## Guardrails

Do not trust client score or inventory. Do not publish without approval. Avoid paid random rewards and manipulative social pressure.

## Example

A cooperative garden: server validates planting and harvesting; client displays feedback; save failure never destroys inventory.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)
- [original UI, game and application reference catalog](references/reference-catalog.md)
- [visual quality workflow](references/visual-quality.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
