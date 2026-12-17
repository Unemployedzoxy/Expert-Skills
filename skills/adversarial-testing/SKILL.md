---
name: adversarial-testing
description: Challenge software correctness with property tests, fuzzing, mutation and state-machine tests in isolated fixtures.
---

# adversarial-testing

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. Read the full specialist role for consequential decisions and handoffs. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Choose observable invariant and risk; create isolated non-production fixture and reproducible seed.
2. Generate valid and malformed edge cases; compare reference implementation or metamorphic relationship where appropriate.
3. Record smallest reproducible failing input and distinction between test weakness and product defect.
4. Fix confirmed regression and rerun minimal and broader tests; isolate mutation changes.
5. Summarize campaign scope, seeds, budget, outcomes and untested cases.

## Guardrails

Never mutate a live project or run uncontrolled load against services. Surviving mutants indicate possible test gaps, not confirmed bugs.

## Example

Generate sequences of puzzle move/undo/restart and assert valid state, no lost pieces and replay determinism.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)
- [full specialist role](references/specialist.md)
- [adversarial-testing](references/adversarial-testing.md)
- [quality-gates](references/quality-gates.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
