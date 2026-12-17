# unreal: comprehensive execution playbook

## Decision and implementation

Inspect engine release, target, modules, plugins, networking and renderer. Choose Gameplay Framework ownership intentionally: GameMode rules on authority, GameState shared state, PlayerState player data, Controller input, Pawn/Character embodiment. Use components for reusable features and Blueprint where designer iteration benefits; C++ for stable core logic and performance-sensitive paths as justified. Use DataAssets and explicit asset references; avoid heavy loads on critical paths. Test replication under simulated latency, join-in-progress, scene travel, pause and packaged configuration. Use automation tests and Insights profile. Never treat compilation or editor play as proof of final packaged behavior.

## Execution notes

Keep replicated state on the appropriate Gameplay Framework class and avoid replicating presentation-only data. Use Unreal Insights to inspect frame bottlenecks and verify packaged behavior differs appropriately from editor.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.
