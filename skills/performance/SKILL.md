---
name: performance
description: Profile and optimize CPU, GPU, memory, latency, startup and resource use. Use when this work is requested.
---

# performance

## Procedure

1. Choose representative workloads and target hardware; define metric and acceptance threshold.
2. Capture baseline with repeatable commands and warm/cold conditions.
3. Profile to identify dominant bottleneck; separate CPU, I/O, GPU and allocation cost.
4. Change one cause and compare equivalent runs; consider correctness, power and quality trade-offs.
5. Report distribution, sample count, environment and regression checks.

## Guardrails

Do not claim improvement from a microbenchmark that ignores production workload. Avoid premature optimization.

## Example

Measure cold app startup and first screen latency before and after lazy loading; verify functionality.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
