# frontend: comprehensive execution playbook

## Decision and implementation

**Delivery sequence:** inventory routes and real API/state; gather 3–5 relevant references across layout, components and motion; produce a coherent visual spec; implement design tokens and primitives; implement all required flows with real handlers; render and test. Choose native HTML/CSS when enough; use accessible headless primitives for complicated interactions; inspect existing stack before adding dependencies. For a substantial redesign, use an original layout with meaningful content, clear primary action, consistent icon geometry, real illustrations where helpful, and a deliberate typography hierarchy. Avoid default gradients, duplicate headings, decorative IDs and gratuitous cards. Test one small, medium and large viewport, 200% text zoom where relevant, keyboard escape/focus restoration, state transitions and slow network. Compare screenshots with spec and fix visible issues. Use reference-catalog.md and visual-quality.md for specifics.

## Execution notes

Test stale network responses by issuing query A then B and resolving A last. Check loading skeleton layout shifts and error retry. Inspect tab order and focus restoration after modal closure. Use the design references below selectively.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.
