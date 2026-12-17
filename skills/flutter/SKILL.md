---
name: flutter
description: Build Flutter and Dart apps with responsive widgets, state and platform integration. Use when this work is requested.
---

# flutter

## Procedure

1. Inspect Flutter/Dart versions, pubspec and existing state management.
2. Split view state from business rules; keep widgets small and avoid expensive work in build.
3. Handle async cancellation, mounted state, failures and offline behavior.
4. Use adaptive constraints, semantics and platform conventions; test platform-channel errors.
5. Run flutter analyze, relevant tests and platform builds if tooling is available.

## Guardrails

Do not add an alternative state framework without reason. Avoid unbounded scroll layout and unsupported plugins.

## Example

An offline list uses repository and widget tests for loading, empty, stale and updated data.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
