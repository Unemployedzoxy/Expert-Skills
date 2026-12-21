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

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | Hide a tab for 60 seconds and restore |
| Action | Pause or bound simulation elapsed time; record simulation snapshots |
| Acceptance evidence | No runaway updates, double animation loop or lost save |
| Negative control | In a synthetic test clock inject a long hidden-tab time jump or duplicate loop; the state snapshot and loop-count oracle must detect it. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
