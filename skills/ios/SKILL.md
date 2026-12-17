---
name: ios
description: Build Swift and SwiftUI iOS apps, lifecycle, persistence and platform UI. Use when this work is requested.
---

# ios

## Procedure

1. Inspect Xcode project, deployment target and Swift version.
2. Use observable state and explicit navigation; isolate data and async work from views.
3. Handle cancellation, permission states, scene transitions and persistence.
4. Implement accessibility labels, Dynamic Type, safe areas and system appearance.
5. Build with Xcode when available; test simulator/device and report unavailable signing capabilities.

## Guardrails

Do not assume simulator proves camera, notifications or background behavior on hardware.

## Example

A book reader restores last page and adapts to Dynamic Type, portrait and landscape.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
