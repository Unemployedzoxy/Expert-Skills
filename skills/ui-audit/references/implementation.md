# Evidence-based UI audit

## Freeze review context
Record actual app revision, environment, target sizes/platforms, fixture, data state and visible design goals. Inspect baseline first, then candidate at matching conditions. Capture screenshots only if supported and authorized, including state transitions. Inspect actual DOM/styles or native semantics when accessible; do not guess exact font sizes or pixel values from an image. Compare original goals, not personal visual taste.

## Review lenses
Information hierarchy: action prioritization, readable text, useful content, visual rhythm and consistency. Usability: understandable status/labels, familiar navigation, prevention and recovery of mistakes, control of irreversible actions. Visual system: token drift, component variants, shape, effects, real content, visual accessibility. Motion: purpose, timing, interruptibility, reduced-motion alternative and actual speed. Accessibility: keyboard/focus/labels, reading order, contrast, scaling, alternative gestures. Technical: state ownership, persistence, network failure, responsive reflow, native lifecycle and performance. For AI features surface uncertainty, data permissions, review and cancel/undo where possible; do not invent calls or results.

## Test and repair
Prioritize functional blockers and high-impact accessibility failures over cosmetics. For each finding state evidence, reproduce, repair minimally, retest and compare the new candidate. Use actual independent review only when supported and authorized. AURA challenges: slow response, quick repeats, denied permission, narrow width, long localization, high text size, keyboard-only and reduced motion. JEA: score separate clarity, originality, craft and interaction quality criteria; no weighted result overrides a hard gate.

## Example
A task form looks good at desktop but the keyboard hides submit on a phone and invalid input clears the form. Evidence is actual device behavior, not a guessed metric. Restore validation and preserve entered data; test keyboard scroll, narrow layout, errors and retry. Revisit visual spacing only after core flow works.
