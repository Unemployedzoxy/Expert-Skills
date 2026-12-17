# graphics-rendering: comprehensive execution playbook

## Decision and implementation

Start with reference scene and objective target: correct lighting/color, visible artifact, frame or memory budget. Inspect API features, hardware limits, shader compiler and existing pipeline. Define depth, blend, color space, texture format, coordinate conventions, resource ownership and synchronization before a new pass. Implement minimal pass, validate with known geometry/materials and disable optional effects to isolate issues. Profile GPU and CPU independently; inspect captures for barriers, overdraw, fill rate and allocations. Define tiered quality settings (resolution, sample count, blur radius, shadows) and graceful fallback. Compare screenshots across tiers and measure representative low-end hardware; no unverifiable FPS promises.

## Execution notes

Check linear versus sRGB inputs and final tone mapping; use GPU captures to inspect resource transitions and draw calls. Separate feature detection from quality selection. Budget bandwidth, overdraw and allocation churn independently.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.
