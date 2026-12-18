---
name: debugging
description: Diagnose build failures, runtime bugs, broken tests and unexpected behavior systematically.
---

# debugging

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Capture exact error, versions, command and expected behavior; identify earliest failing layer.
2. Reproduce on minimal inputs and compare known-good behavior; inspect logs before changing code.
3. Form one testable hypothesis; use narrow probes to eliminate alternatives. Track observed facts separately from hypotheses. If repeated fixes fail, stop patching and re-examine the causal model, interfaces and baseline; do not stack guesses.
4. Write and run a focused regression check before the fix when practical; confirm it fails for the intended reason, not harness failure. Make the smallest root-cause fix and rerun the identical check.
5. Run original reproduction and nearby tests; report evidence and any remaining uncertainty.

## Guardrails

Do not reinstall everything, wipe caches or change unrelated settings as first step. Avoid hiding errors.

## Example

A missing setting after restart: trace write, file location, parsing and read path before changing UI.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
