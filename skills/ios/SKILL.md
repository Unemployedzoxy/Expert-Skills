---
name: ios
description: Build Swift and SwiftUI iOS apps, lifecycle, persistence and platform UI.
---

# ios

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. For substantial UI/game/visual work, read the visual quality workflow and original reference catalog; choose relevant examples, inspect exact sources and synthesize an original design. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Inspect Xcode project, deployment target and Swift version.
2. Use observable state and explicit navigation; isolate data and async work from views.
3. Handle cancellation, permission states, scene transitions and persistence.
4. Implement accessibility labels, Dynamic Type, safe areas and system appearance.
5. Build with Xcode when available; test simulator/device and report unavailable signing capabilities.

## Guardrails

Do not assume simulator proves camera, notifications or background behavior on hardware.

## Example

A book reader restores last page and adapts to Dynamic Type, portrait and landscape.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)
- [original UI, game and application reference catalog](references/reference-catalog.md)
- [visual quality workflow](references/visual-quality.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
