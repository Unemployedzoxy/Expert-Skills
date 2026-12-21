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

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | Duplicate synthetic remote request with persisted reward |
| Action | Retry same event ID and simulate datastore update failure |
| Acceptance evidence | Exactly one durable reward and no unauthorized state change |
| Negative control | In a mock server-only fixture intentionally grant a synthetic event twice; the reward ledger assertion must fail. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
