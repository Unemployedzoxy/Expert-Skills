# roblox: comprehensive execution playbook

## Decision and implementation

Start with Studio Explorer inventory, existing place file/Rojo mapping, game state and services. Define authoritative server state and event schema; LocalScripts own camera, UI and input, server owns inventory/progress and validation. Use small typed Luau modules with explicit interfaces and errors. Simulate join, leave, reconnect, respawn, two-client same-object interactions and latency. Define persistence key schema, development/test store isolation, update conflict semantics and bounded retries. Use a mock store to test and avoid live writes; preserve data on failures. Build original environment with reusable modular pieces and client device controls; check streaming and mobile UI. For projects outside Studio, provide documented sync/import steps and distinguish source validation from Studio tests. Use official sample templates as learning references, not a commercial clone.

## Execution notes

Keep server services, shared modules and LocalScripts clearly separated. Validate numeric finiteness, distance and rate on authorized server-side interactions, not merely type. Use Studio test servers and mock persistence rather than testing against live player saves.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.
