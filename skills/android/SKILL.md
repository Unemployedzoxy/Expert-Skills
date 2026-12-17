---
name: android
description: Build native Android Kotlin/Java, Compose, Gradle, lifecycle and platform integrations. Use when this work is requested.
---

# android

## Procedure

1. Read Gradle files, AGP, Kotlin, SDK and minSdk before changing dependencies.
2. Use state holders and lifecycle-aware observation; keep durable state in Room/DataStore or existing storage.
3. Use Activity Result APIs and least-privilege runtime permissions; handle denial and cancellation.
4. Implement adaptive layouts, accessibility semantics, back navigation and system insets.
5. Run appropriate Gradle unit/build checks, then emulator/device tests for rotation, process death and target API.

## Guardrails

Avoid blocking the main thread and retaining Activity references. Use WorkManager only for suitable deferrable work; verify API behavior against target SDK.

## Example

A settings screen uses a ViewModel and DataStore; rotate, kill and relaunch to prove persistence.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
