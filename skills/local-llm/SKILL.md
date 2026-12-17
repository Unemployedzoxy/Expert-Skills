---
name: local-llm
description: Run and evaluate local models, quantization, memory budgets, prompts and tool reliability.
---

# local-llm

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Identify CPU/GPU/VRAM/RAM, runtime version, context length and workload.
2. Choose model and quantization based on measured fit and license; start small and record baseline.
3. Use short direct prompts, one operation per turn, explicit schemas and constrained tool permissions.
4. Measure prompt processing, generation throughput, peak memory, correctness and malformed output.
5. Compare at least a few representative tasks; preserve model/runtime parameters and report failed cases.

## Guardrails

Avoid assuming all layers fit in VRAM. Do not silently download large models or overwrite existing runtime settings.

## Example

A local code helper uses a narrow file task and checks build/test output instead of trusting generated patches.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
