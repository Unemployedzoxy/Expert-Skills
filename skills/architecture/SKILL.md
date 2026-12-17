---
name: architecture
description: Design software boundaries, interfaces, data ownership, migration and system architecture. Use when this work is requested.
---

# architecture

## Procedure

1. Map existing components, dependencies and read/write data flow.
2. Identify constraints, ownership and failure boundaries; write measurable acceptance criteria.
3. Compare the simplest viable design with one alternative; decide using real latency, scale and team constraints.
4. Specify interfaces, state transitions, compatibility and rollout/rollback before editing.
5. Implement a narrow vertical slice and prove integration across each touched boundary.

## Guardrails

Avoid speculative microservices. Separate control and data planes only when justified. Migration must preserve old readers or have an explicit cutover.

## Example

A shared settings service: one owner, typed schema, consumers, migration test and corrupt-value fallback.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
