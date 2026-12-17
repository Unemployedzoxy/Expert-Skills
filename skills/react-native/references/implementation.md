# react-native: comprehensive execution playbook

## Decision and implementation

Inspect Expo managed/prebuild/bare workflow, architecture and dependency compatibility. Separate JS/TS domain logic from views; choose navigation and state manager from existing project. Validate native module support on intended Android/iOS targets, rebuild if native code changes, and use permissions through verified platform APIs. Design keyboard handling, accessibility, safe areas, virtualization and touch feedback. Handle race between screen unmount and async completion. Run package-manager scripts, build real native app when toolchain permits, and test on representative devices; Expo Go results do not prove custom native capabilities.

## Execution notes

Use the installed CLI and lockfile rather than guessing commands. For lists test recycling and key stability; for native modules verify platform-specific implementation and error contracts. Keep navigation params serializable where required.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.
