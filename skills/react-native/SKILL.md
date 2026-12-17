---
name: react-native
description: Build React Native or Expo apps, navigation, native modules and device UI.
---

# react-native

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. For substantial UI/game/visual work, read the visual quality workflow and original reference catalog; choose relevant examples, inspect exact sources and synthesize an original design. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Inspect React Native/Expo versions, package manager, native directories and workflow.
2. Choose supported modules for the actual architecture; do not assume Expo Go supports native code.
3. Separate screen state, data fetching and persistence; support cancellation.
4. Implement keyboard, safe areas, touch targets, accessibility and platform differences.
5. Run type/lint/test and supported native builds; exercise real device behavior where required.

## Guardrails

Do not use web-only APIs without checking support; native dependency changes may require a rebuild.

## Example

A form handles keyboard visibility, interrupted request and validation on iOS and Android.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)
- [original UI, game and application reference catalog](references/reference-catalog.md)
- [visual quality workflow](references/visual-quality.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
