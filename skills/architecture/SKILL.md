---
name: architecture
description: Design software boundaries, interfaces, data ownership, migration and system architecture.
---

# architecture

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. Read the full specialist role for consequential decisions and handoffs. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Map existing components, dependencies and read/write data flow.
2. Identify constraints, ownership and failure boundaries; write measurable acceptance criteria.
3. Compare the simplest viable design with one alternative; decide using real latency, scale and team constraints.
4. Specify interfaces, state transitions, compatibility and rollout/rollback before editing.
5. Implement a narrow vertical slice and prove integration across each touched boundary.

## Guardrails

Avoid speculative microservices. Separate control and data planes only when justified. Migration must preserve old readers or have an explicit cutover.

## Example

A shared settings service: one owner, typed schema, consumers, migration test and corrupt-value fallback.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)
- [full specialist role](references/specialist.md)
- [mathematical-correctness](references/mathematical-correctness.md)
- [delegation-protocol](references/delegation-protocol.md)
- [shared-memory](references/shared-memory.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
