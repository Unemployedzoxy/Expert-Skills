# accessibility: comprehensive execution playbook

## Decision and implementation

Map essential tasks to keyboard, touch, pointer and assistive input. Check semantic elements, accessible names, reading order, contrast and state announcements. Test focus visible, trap/restoration for dialogs, escape/cancel, text scaling/reflow, reduced motion and no color-only signals. For games add alternative controls and readable rules, forgiving input and feedback that does not require precise gestures or audio. Use automated checker plus manual checks; report exact devices/assistive technology and gaps. Treat access issues as functional defects, especially if they prevent core flow.

## Execution notes

Use real screen reader and keyboard if available. Verify focus after opening/closing overlays; test large text without clipping. For games check contrast and alternate non-motion interaction. Document untested assistive technologies.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.
