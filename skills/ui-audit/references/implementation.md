# Evidence-based UI audit

## Freeze review context
Record actual app revision, environment, target sizes/platforms, fixture, data state and visible design goals. Inspect baseline first, then candidate at matching conditions. Capture screenshots only if supported and authorized, including state transitions. Inspect actual DOM/styles or native semantics when accessible; do not guess exact font sizes or pixel values from an image. Compare original goals, not personal visual taste.

## Review lenses
Information hierarchy: action prioritization, readable text, useful content, visual rhythm and consistency. Usability: understandable status/labels, familiar navigation, prevention and recovery of mistakes, control of irreversible actions. Visual system: token drift, component variants, shape, effects, real content, visual accessibility. Motion: purpose, timing, interruptibility, reduced-motion alternative and actual speed. Accessibility: keyboard/focus/labels, reading order, contrast, scaling, alternative gestures. Technical: state ownership, persistence, network failure, responsive reflow, native lifecycle and performance. For AI features surface uncertainty, data permissions, review and cancel/undo where possible; do not invent calls or results.

## Test and repair
Prioritize functional blockers and high-impact accessibility failures over cosmetics. For each finding state evidence, reproduce, repair minimally, retest and compare the new candidate. Use actual independent review only when supported and authorized. AURA challenges: slow response, quick repeats, denied permission, narrow width, long localization, high text size, keyboard-only and reduced motion. JEA: score separate clarity, originality, craft and interaction quality criteria; no weighted result overrides a hard gate.

## Example
A task form looks good at desktop but the keyboard hides submit on a phone and invalid input clears the form. Evidence is actual device behavior, not a guessed metric. Restore validation and preserve entered data; test keyboard scroll, narrow layout, errors and retry. Revisit visual spacing only after core flow works.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | Desktop layout passes but keyboard/mobile reflow fails |
| Action | Reproduce same journey in both viewport and input modes |
| Acceptance evidence | Corrected screenshots plus interaction evidence; unresolved gaps preserved |
| Negative control | Hide a required submit action in a disposable narrow-viewport fixture or break keyboard focus; the journey check must reproduce the issue. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
