---
name: graphics-rendering
description: Implement rendering, shaders, material systems, graphics pipelines and GPU performance.
---

# graphics-rendering

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. For substantial UI/game/visual work, read the visual quality workflow and original reference catalog; choose relevant examples, inspect exact sources and synthesize an original design. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Identify graphics API, hardware floor, color space and rendering pipeline.
2. Create minimal reference scene and define measurable frame/quality budgets.
3. Implement correct transforms, resource lifetimes, synchronization and shader bindings.
4. Validate depth/blend/color behavior, resizing and fallback on unsupported features.
5. Capture frame times and inspect GPU/CPU bottlenecks with available profiling tools.

## Guardrails

Do not claim 60 FPS from theoretical reasoning. Avoid per-frame compilation, excess allocations and unbounded sampling.

## Example

A frosted material uses bounded sampling and lower-cost fallback, tested in high/low quality modes.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)
- [original UI, game and application reference catalog](references/reference-catalog.md)
- [visual quality workflow](references/visual-quality.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
