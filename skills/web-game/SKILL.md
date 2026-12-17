---
name: web-game
description: Build browser 2D or 3D games with Canvas, WebGL, WebGPU or game frameworks. Use when this work is requested.
---

# web-game

## Procedure

1. Inspect target browsers, device input and rendering capability.
2. Build deterministic rules with a fixed time step or turn-based model separate from drawing.
3. Normalize touch, mouse and keyboard input; handle resize and devicePixelRatio with bounds.
4. Load assets with failure states; pause on visibility changes and save at safe checkpoints.
5. Test at narrow/wide sizes, throttled CPU, touch and representative browser; profile frame cost.

## Guardrails

Avoid huge canvases and unbounded animation loops. Provide fallback if target graphics APIs are unsupported.

## Example

A tile game uses a pure board reducer, Canvas renderer and keyboard/touch input.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
