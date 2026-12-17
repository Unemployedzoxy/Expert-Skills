---
name: flutter
description: Build Flutter and Dart apps with responsive widgets, state and platform integration.
---

# flutter

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. For substantial UI/game/visual work, read the visual quality workflow and original reference catalog; choose relevant examples, inspect exact sources and synthesize an original design. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Inspect Flutter/Dart versions, pubspec and existing state management.
2. Split view state from business rules; keep widgets small and avoid expensive work in build.
3. Handle async cancellation, mounted state, failures and offline behavior.
4. Use adaptive constraints, semantics and platform conventions; test platform-channel errors.
5. Run flutter analyze, relevant tests and platform builds if tooling is available.

## Guardrails

Do not add an alternative state framework without reason. Avoid unbounded scroll layout and unsupported plugins.

## Example

An offline list uses repository and widget tests for loading, empty, stale and updated data.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)
- [original UI, game and application reference catalog](references/reference-catalog.md)
- [visual quality workflow](references/visual-quality.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
