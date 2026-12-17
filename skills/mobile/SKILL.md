---
name: mobile
description: Build mobile applications across platforms, lifecycle, offline data, permissions and accessibility. Use when this work is requested.
---

# mobile

## Procedure

1. Identify OS, SDK, framework and supported devices; inspect navigation and app state.
2. Define user flow, permission denial, offline behavior and process-death recovery.
3. Keep persistent data outside transient UI state; use platform lifecycle APIs and minimize permissions.
4. Implement one end-to-end flow including loading, error and empty states.
5. Build and exercise interruption, orientation, cold start and representative physical/emulated devices.

## Guardrails

Do not simulate success for unavailable permission or native API. Test battery and memory effects when relevant.

## Example

A task app saves locally, survives background termination and shows sync failure without losing edits.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
