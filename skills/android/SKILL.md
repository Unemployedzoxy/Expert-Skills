---
name: android
description: Build native Android Kotlin/Java, Compose, Gradle, lifecycle and platform integrations.
---

# android

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. For substantial UI/game/visual work, read the visual quality workflow and original reference catalog; choose relevant examples, inspect exact sources and synthesize an original design. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Read Gradle files, AGP, Kotlin, SDK and minSdk before changing dependencies.
2. Use state holders and lifecycle-aware observation; keep durable state in Room/DataStore or existing storage.
3. Use Activity Result APIs and least-privilege runtime permissions; handle denial and cancellation.
4. Implement adaptive layouts, accessibility semantics, back navigation and system insets.
5. Run appropriate Gradle unit/build checks, then emulator/device tests for rotation, process death and target API.

## Native UX delivery

Study relevant real user flows from Mobbin iOS or authorized platform examples, then adapt the underlying task and hierarchy into an original interface. Use Compose/Material or the existing native design system; account for edge-to-edge, predictive/back behavior where supported, density and font scaling. Do not assume a React registry component is portable to native. Map primary task, navigation, loading, error, offline, denied permissions and recovery. Review actual screens for safe areas, long labels, text scaling, accessible hit areas and keyboard behavior; handle lifecycle transitions without losing user state. Test core flow on representative device/emulator, including interruption and reopen. If no device is available, record verification limits. Use ux-research, design-system and ui-audit as appropriate.

## Guardrails

Avoid blocking the main thread and retaining Activity references. Use WorkManager only for suitable deferrable work; verify API behavior against target SDK.

## Example

A settings screen uses a ViewModel and DataStore; rotate, kill and relaunch to prove persistence.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)
- [original UI, game and application reference catalog](references/reference-catalog.md)
- [visual quality workflow](references/visual-quality.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
