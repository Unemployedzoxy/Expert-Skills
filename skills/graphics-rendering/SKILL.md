---
name: graphics-rendering
description: Implement rendering, shaders, material systems, graphics pipelines and GPU performance. Use when this work is requested.
---

# graphics-rendering

## Procedure

1. Identify graphics API, hardware floor, color space and rendering pipeline.
2. Create minimal reference scene and define measurable frame/quality budgets.
3. Implement correct transforms, resource lifetimes, synchronization and shader bindings.
4. Validate depth/blend/color behavior, resizing and fallback on unsupported features.
5. Capture frame times and inspect GPU/CPU bottlenecks with available profiling tools.

## Guardrails

Do not claim 60 FPS from theoretical reasoning. Avoid per-frame compilation, excess allocations and unbounded sampling.

## Example

A frosted material uses bounded sampling and lower-cost fallback, tested in high/low quality modes.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
