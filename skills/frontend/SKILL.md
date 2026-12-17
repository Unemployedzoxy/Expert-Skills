---
name: frontend
description: Build responsive accessible web UI, components, state, interaction and visual polish. Use when this work is requested.
---

# frontend

## Procedure

1. Inspect framework, routing, design tokens, existing components and target viewports.
2. Identify the main task and design loading, empty, error, success and disabled states.
3. Implement semantic HTML and a small reusable hierarchy; keep state local unless sharing is needed.
4. Use responsive layout, keyboard navigation, focus management, accessible labels and reduced-motion behavior.
5. Run build, interaction tests and inspect rendered narrow and wide screens.

## Guardrails

Do not replace existing design systems without need. Avoid inaccessible div buttons, excessive animation and cosmetic filler. Verify keyboard and mobile interaction.

## Example

A search page: URL-backed query, debounced request cancellation, results, empty and failure states.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
