---
name: performance
description: Profile and optimize CPU, GPU, memory, latency, startup and resource use.
---

# performance

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Choose representative workloads and target hardware; define metric and acceptance threshold.
2. Capture baseline with repeatable commands and warm/cold conditions.
3. Profile to identify dominant bottleneck; separate CPU, I/O, GPU and allocation cost.
4. Change one cause and compare equivalent runs; consider correctness, power and quality trade-offs.
5. Report distribution, sample count, environment and regression checks.

## Guardrails

Do not claim improvement from a microbenchmark that ignores production workload. Avoid premature optimization.

## Example

Measure cold app startup and first screen latency before and after lazy loading; verify functionality.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
