---
name: workflow
description: Coordinate an engineering task, select specialist skills, plan changes and verify results. Use when this work is requested.
---

# workflow

## Procedure

1. Inspect the repo, user goal, constraints and available tools; record baseline status.
2. Define one small observable acceptance contract with tests and non-goals.
3. Select at most 2–3 specialist skills for the next slice. If real delegation exists, assign disjoint files, explicit inputs and deliverables; otherwise execute sequentially.
4. Implement one slice, run the relevant checks, then review against the contract.
5. Report exact changes, results, missing evidence and next scope.

## Guardrails

A clean diff does not prove correctness; check actual behavior. Never assert delegation without observed child execution. Do not let two workers edit the same files.

## Example

A request to add an offline setting: architect defines persistence, mobile implements, QA verifies cold launch and process death.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
