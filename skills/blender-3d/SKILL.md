---
name: blender-3d
description: Create original Blender 3D models, scenes, materials, lighting, UVs and exports.
---

# blender-3d

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. For substantial UI/game/visual work, read the visual quality workflow and original reference catalog; choose relevant examples, inspect exact sources and synthesize an original design. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Establish intended use, scale, coordinate convention, polygon/texture budget and reference shapes.
2. Block out silhouette and proportions; refine topology, normals and UVs for expected deformation/shading.
3. Build materials in a consistent color workflow and light the scene for readable form.
4. Set camera, render engine, resolution and export options; apply transforms only when appropriate.
5. Inspect wireframe, closeups, texture paths, render output and reimport exported asset.

## Guardrails

Do not assume gallery asset reuse is permitted. Avoid gratuitous geometry and baked effects that break engine import.

## Example

A game prop has clean silhouette, UV atlas, PBR textures, named meshes and glTF reimport test.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)
- [original UI, game and application reference catalog](references/reference-catalog.md)
- [visual quality workflow](references/visual-quality.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
