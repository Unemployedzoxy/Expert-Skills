---
name: react-native
description: Build React Native or Expo apps, navigation, native modules and device UI. Use when this work is requested.
---

# react-native

## Procedure

1. Inspect React Native/Expo versions, package manager, native directories and workflow.
2. Choose supported modules for the actual architecture; do not assume Expo Go supports native code.
3. Separate screen state, data fetching and persistence; support cancellation.
4. Implement keyboard, safe areas, touch targets, accessibility and platform differences.
5. Run type/lint/test and supported native builds; exercise real device behavior where required.

## Guardrails

Do not use web-only APIs without checking support; native dependency changes may require a rebuild.

## Example

A form handles keyboard visibility, interrupted request and validation on iOS and Android.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
