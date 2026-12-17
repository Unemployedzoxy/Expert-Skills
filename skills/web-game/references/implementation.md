# web-game: comprehensive execution playbook

## Decision and implementation

Choose DOM/SVG/canvas or engine based on interactions, complexity and target hardware; avoid large graphics dependency for simple puzzle. Separate simulation from renderer, map screen to game coordinates under CSS/device pixel ratio, handle pointer capture/cancel and keyboard. Use bounded fixed-step accumulator with pause/resume and deterministic replay. Manage asset load/error, visibility changes, WebAudio user activation, context loss or graphics fallback where relevant. Store versioned progression with safe recovery. Test real touch, viewport resize, high DPR, throttled CPU and slow load. Keep accessible DOM controls and text explanations for canvas-only states.

## Execution notes

Use requestAnimationFrame for drawing, cap accumulated simulation delta after backgrounding and avoid a spiral of catch-up steps. Keep input coordinates correct when CSS dimensions differ from canvas backing size.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.
