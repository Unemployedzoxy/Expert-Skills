---
name: accessibility
description: Audit and implement accessible web, mobile and game interfaces for diverse users.
---

# accessibility

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. For substantial UI/game/visual work, read the visual quality workflow and original reference catalog; choose relevant examples, inspect exact sources and synthesize an original design. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Identify user tasks and actual input modes; inspect semantic roles and labels.
2. Check keyboard/focus, reading order, contrast, text scaling, touch size and reduced motion.
3. Provide non-color cues, clear errors and accessible alternate controls where feasible.
4. Test with platform accessibility tools and manual keyboard/assistive workflow where available.
5. Record issue, affected task, expected behavior, fix and evidence.

## Guardrails

Automated scanners cannot certify full accessibility. Do not force motion or tiny gestures for essential actions.

## Example

A puzzle offers tap/keyboard alternatives to dragging; progress and invalid moves have text cues.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)
- [original UI, game and application reference catalog](references/reference-catalog.md)
- [visual quality workflow](references/visual-quality.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
