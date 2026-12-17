---
name: verification
description: Specify verifiable task contracts, invariants, preconditions, postconditions and evidence. Use when this work is requested.
---

# verification

## Procedure

1. Capture inputs, assumptions, legal transitions, observable outputs and exclusions before change.
2. Turn each claim into a required check with expected result; identify whether deterministic, empirical or formal.
3. Run tools against an exact candidate snapshot and record version, output, exit status and candidate identity.
4. Map each requirement to evidence; unresolved or stale evidence is not acceptance.
5. Publish scoped verification result with limitations; recompute after any relevant change.

## Guardrails

Never describe testing as formal proof. Do not claim independent verification if the same executor performed it.

## Example

A board move preserves tile inventory and changes state only on valid moves; test invariants and rejected moves.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
