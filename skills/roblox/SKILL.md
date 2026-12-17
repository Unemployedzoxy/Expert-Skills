---
name: roblox
description: Build original Roblox experiences using Luau, Studio, server/client replication, UI and persistence. Use when this work is requested.
---

# roblox

## Procedure

1. Inspect place structure, services, Luau scripts and available Studio workflow.
2. Prototype gameplay with clear server-owned state and thin local input/presentation.
3. Validate all RemoteEvent and RemoteFunction inputs server-side, including ranges, ownership and cooldowns.
4. Design DataStore persistence with explicit error handling and bounded retries; test in isolated environments.
5. Use Studio multiplayer testing for latency, replication, respawn, mobile controls and saves.

## Guardrails

Do not trust client score or inventory. Do not publish without approval. Avoid paid random rewards and manipulative social pressure.

## Example

A cooperative garden: server validates planting and harvesting; client displays feedback; save failure never destroys inventory.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
