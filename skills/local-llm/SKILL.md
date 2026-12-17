---
name: local-llm
description: Run and evaluate local models, quantization, memory budgets, prompts and tool reliability. Use when this work is requested.
---

# local-llm

## Procedure

1. Identify CPU/GPU/VRAM/RAM, runtime version, context length and workload.
2. Choose model and quantization based on measured fit and license; start small and record baseline.
3. Use short direct prompts, one operation per turn, explicit schemas and constrained tool permissions.
4. Measure prompt processing, generation throughput, peak memory, correctness and malformed output.
5. Compare at least a few representative tasks; preserve model/runtime parameters and report failed cases.

## Guardrails

Avoid assuming all layers fit in VRAM. Do not silently download large models or overwrite existing runtime settings.

## Example

A local code helper uses a narrow file task and checks build/test output instead of trusting generated patches.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
