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

## Product turntable implementation recipe

- Select an authorized model or create original geometry from dimensions: revolve a radius/height profile around Y for a bottle, close the profile, use a separate cap, and put the label on a curved surface. Set the object's pivot at the intended rotation center. Verify from the actual side and rear before styling; for symmetric products include an original asymmetric label, seam or other recognizable detail so orientation changes are visible.
- Three.js: load/create the model, group it, set a camera and lights, and let one render owner render the scene. R3F: choose compatible React/Three versions and use its frame lifecycle instead of a second unmanaged renderer.
- Animation: check the lockfile and installed exports against current Anime.js documentation. The v5 source exposes the side-effect import `animejs/adapters/three`; use the adapter only when supported by the installed package version. Adapter rotation shorthand uses degrees; direct Three.js Euler rotation uses radians. In the conventional object tween route, animate the product group's rotation.y from 0 to 2π; render on update or in the existing frame loop. Use the installed version's actual API, not mixed v3/v4/v5 syntax. For scroll use the documented scroll observer/scrub API or map normalized native progress to the same pose; avoid multiple writers. For drag use pointer capture and release; coordinate with pause/reset.
- Load a static poster and progressive model, set a measured mobile asset/DPR budget, handle keyboard and reduced motion, stop work when hidden, and free owned GPU objects, animation handles and listeners on lifecycle exit.
- Acceptance: show front, side and rear from the same 3D model, verify that lighting/materials respond appropriately, demonstrate the requested input in a recording, check mobile resizing, asset failure and WebGL fallback. A video or flat image alone cannot establish real-time geometry.
