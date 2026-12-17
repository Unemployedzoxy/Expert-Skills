---
name: adversarial-testing
description: Challenge software correctness with property tests, fuzzing, mutation and state-machine tests in isolated fixtures. Use when this work is requested.
---

# adversarial-testing

## Procedure

1. Choose observable invariant and risk; create isolated non-production fixture and reproducible seed.
2. Generate valid and malformed edge cases; compare reference implementation or metamorphic relationship where appropriate.
3. Record smallest reproducible failing input and distinction between test weakness and product defect.
4. Fix confirmed regression and rerun minimal and broader tests; isolate mutation changes.
5. Summarize campaign scope, seeds, budget, outcomes and untested cases.

## Guardrails

Never mutate a live project or run uncontrolled load against services. Surviving mutants indicate possible test gaps, not confirmed bugs.

## Example

Generate sequences of puzzle move/undo/restart and assert valid state, no lost pieces and replay determinism.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
