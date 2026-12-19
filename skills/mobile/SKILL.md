---
name: mobile
description: Build mobile applications across platforms, lifecycle, offline data, permissions and accessibility.
---

# mobile

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. Read the full specialist role for consequential decisions and handoffs. For substantial UI/game/visual work, read the visual quality workflow and original reference catalog; choose relevant examples, inspect exact sources and synthesize an original design. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Identify OS, SDK, framework and supported devices; inspect navigation and app state.
2. Define user flow, permission denial, offline behavior and process-death recovery.
3. Keep persistent data outside transient UI state; use platform lifecycle APIs and minimize permissions.
4. Implement one end-to-end flow including loading, error and empty states.
5. Build and exercise interruption, orientation, cold start and representative physical/emulated devices.

## Native UX delivery

Study relevant real user flows from Mobbin iOS or authorized platform examples, then adapt the underlying task and hierarchy into an original interface. Use platform-native layouts and lifecycle semantics, not web controls copied into an app. Do not assume a React registry component is portable to native. Map primary task, navigation, loading, error, offline, denied permissions and recovery. Review actual screens for safe areas, long labels, text scaling, accessible hit areas and keyboard behavior; handle lifecycle transitions without losing user state. Test core flow on representative device/emulator, including interruption and reopen. If no device is available, record verification limits. Use ux-research, design-system and ui-audit as appropriate.

## Guardrails

Do not simulate success for unavailable permission or native API. Test battery and memory effects when relevant.

## Example

A task app saves locally, survives background termination and shows sync failure without losing edits.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)
- [full specialist role](references/specialist.md)
- [original UI, game and application reference catalog](references/reference-catalog.md)
- [visual quality workflow](references/visual-quality.md)
- [original mobile game workflow, adapted](references/mobile-game-workflow.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
