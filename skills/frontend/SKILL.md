---
name: frontend
description: Build responsive accessible web UI, components, state, interaction and visual polish.
---

# frontend

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. Read the full specialist role for consequential decisions and handoffs. For substantial UI/game/visual work, read the visual quality workflow and original reference catalog; choose relevant examples, inspect exact sources and synthesize an original design. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Inspect framework, routing, design tokens, existing components and target viewports.
2. Identify the main task and design loading, empty, error, success and disabled states.
3. Implement semantic HTML and a small reusable hierarchy; keep state local unless sharing is needed.
4. Use responsive layout, keyboard navigation, focus management, accessible labels and reduced-motion behavior.
5. Run build, interaction tests and inspect rendered narrow and wide screens.

## Guardrails

Do not replace existing design systems without need. Avoid inaccessible div buttons, excessive animation and cosmetic filler. Verify keyboard and mobile interaction.

## Example

A search page: URL-backed query, debounced request cancellation, results, empty and failure states.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)
- [full specialist role](references/specialist.md)
- [original UI, game and application reference catalog](references/reference-catalog.md)
- [visual quality workflow](references/visual-quality.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
