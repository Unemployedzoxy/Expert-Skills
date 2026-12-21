# local-llm: comprehensive execution playbook

## Decision and implementation

Inventory actual VRAM/RAM, CPU/GPU backend, storage and runtime. Estimate weights plus KV cache and runtime overhead; verify with actual memory, not just parameter count. Pick quantization/context for task, start with a small model and avoid downloading large artifacts without approval. Use a short system/task prompt, explicit context and output schema; break down large tasks and validate each operation using deterministic tools. Compare multiple tasks at fixed settings and measure prefill, decoding, total latency and failure rate. Test truncated outputs, unsupported tool calls, context overflow and fallback. Keep provider/config credentials unchanged and record model/runtime revisions.

## Execution notes

Measure tokens/sec separately for prefill and decode; record quantization, batch size, context, threads, GPU offload, and peak resident/VRAM use. Use a small gold task set and report pass@1, not best of many retries.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | 6 GB VRAM model OOM at long context |
| Action | Run fixed prompts across quantization and context settings; log peak memory |
| Acceptance evidence | Candidate fits reserved headroom without unacceptable task-quality regression |
| Negative control | Provide a deliberately over-budget configuration to the memory estimator; reject it without actually exhausting the machine. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
