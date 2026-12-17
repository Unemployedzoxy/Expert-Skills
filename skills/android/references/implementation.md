# android: comprehensive execution playbook

## Decision and implementation

Choose Compose or Views based on existing architecture; inspect Gradle wrapper, AGP, Kotlin, JDK, min SDK and target SDK together. Layer UI state, domain rules when necessary, repository and platform integrations. Use lifecycle-aware flow collection, cancellation, structured coroutines, process-death restoration distinct from rotation, foreground/background scheduling according to actual SDK. For permissions handle first request, denial, unavailable feature and later revocation. Inspect manifest, exported components, intent/deep-link validation, storage and network policies. Implement adaptive layout for phone/tablet, keyboard and system insets. Test with Gradle tasks actually present; validate APK on target simulator/device, not only Kotlin compilation. Provide explicit setup/run path for fresh projects.

## Execution notes

For Compose use unidirectional events and state; consider SavedStateHandle for small restorable UI state and persistent repositories for user data. Test permission denial permanently and app relaunch. Inspect merged manifest for unexpected permissions.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.
