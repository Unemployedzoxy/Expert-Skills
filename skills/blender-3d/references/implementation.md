# blender-3d: comprehensive execution playbook

## Decision and implementation

Create a brief with purpose, target engine, scale, art direction, camera, asset list, poly/texture performance budgets. Block scene using primitives and check silhouette at actual viewing distance; then model topology appropriate to deformation and baking. Set naming and pivot conventions, consistent texel density, physically coherent materials and UV islands. Define lighting key/fill/environment, color management, filmic exposure, output resolution and framing. For characters/animation where appropriate test deformation and clips. Export GLB/FBX or target format with exact axis/unit/material/animation settings; reimport and compare scale/normals/textures. Preserve blend source and outputs, track asset licenses and inspect rendered previews, not only generated Python scripts.

## Execution notes

Set origin/pivot and unit scale for target engine. Bake normals only with a tested tangent convention; keep editable source and exported artifact separate. Compare material and mesh after import. Document licenses for HDRIs, textures and models.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | Export mesh with mirrored transform and texture |
| Action | Write unit/axis/slot contract and reimport in target |
| Acceptance evidence | Orientation/bounds match declared tolerance; material and texture slots correct |
| Negative control | Use an exported fixture with intentionally wrong scale, axis or missing material slot; the target reimport comparison must report the mismatch. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
