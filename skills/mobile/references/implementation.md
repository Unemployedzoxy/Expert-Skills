# mobile: comprehensive execution playbook

## Decision and implementation

Create a platform/device matrix and lifecycle state graph. Decide where data lives: UI transient, saved-state small values, database durable, remote authoritative; test conflict and interrupted sync. Model permission denial and revocation, network loss, backgrounding, rotation, process kill, app restart and system navigation separately. Design safe area, keyboard, scalable type and touch target behavior. Use platform-native APIs and real state flow; avoid fake UI toggles, disabled actions without feedback, and blocking main thread. Establish one working navigation/persistence vertical slice before multiplying screens. Compare open-source references for actual implementation code and choose only compatible pieces. Test cold start, process recreation, incomplete save, offline open, slow network and accessibility. For a game activate mobile-game and a specific engine skill.

## Execution notes

Use a platform matrix: minimum OS, current OS, phone/tablet, small viewport, slow or offline connection, permission denied. Keep durable preferences/contents separate from ephemeral scroll position. Where possible test process recreation separately from orientation.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.
