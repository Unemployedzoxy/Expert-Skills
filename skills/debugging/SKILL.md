---
name: debugging
description: Diagnose build failures, runtime bugs, broken tests and unexpected behavior systematically. Use when this work is requested.
---

# debugging

## Procedure

1. Capture exact error, versions, command and expected behavior; identify earliest failing layer.
2. Reproduce on minimal inputs and compare known-good behavior; inspect logs before changing code.
3. Form one testable hypothesis; use narrow probes to eliminate alternatives.
4. Make smallest fix that addresses root cause, not symptoms; add regression test.
5. Run original reproduction and nearby tests; report evidence and any remaining uncertainty.

## Guardrails

Do not reinstall everything, wipe caches or change unrelated settings as first step. Avoid hiding errors.

## Example

A missing setting after restart: trace write, file location, parsing and read path before changing UI.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
