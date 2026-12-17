---
name: web-game
description: Build browser 2D or 3D games with Canvas, WebGL, WebGPU or game frameworks.
---

# web-game

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. For substantial UI/game/visual work, read the visual quality workflow and original reference catalog; choose relevant examples, inspect exact sources and synthesize an original design. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Inspect target browsers, device input and rendering capability.
2. Build deterministic rules with a fixed time step or turn-based model separate from drawing.
3. Normalize touch, mouse and keyboard input; handle resize and devicePixelRatio with bounds.
4. Load assets with failure states; pause on visibility changes and save at safe checkpoints.
5. Test at narrow/wide sizes, throttled CPU, touch and representative browser; profile frame cost.

## Guardrails

Avoid huge canvases and unbounded animation loops. Provide fallback if target graphics APIs are unsupported.

## Example

A tile game uses a pure board reducer, Canvas renderer and keyboard/touch input.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)
- [original UI, game and application reference catalog](references/reference-catalog.md)
- [visual quality workflow](references/visual-quality.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
