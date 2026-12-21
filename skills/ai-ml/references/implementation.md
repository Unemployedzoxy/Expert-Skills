# ai-ml: comprehensive execution playbook

## Decision and implementation

Determine input/output, safety and privacy boundaries, dataset source and evaluation rubric; choose non-model baseline where meaningful. Compare model cards, supported context and licenses, estimate memory and inference cost with actual runtime. For retrieval, chunk/index with versioned data, verify ranking separately from answer correctness, require source grounding and abstention when evidence absent. For structured output, validate schema and constrain tool access; retry with bounded repair rather than unbounded loops. For training, separate train/validation/test split and prevent contamination. Test representative and adversarial-but-benign inputs, latency, output failures, cost, drift and fallback. Record model revision, runtime, data lineage and observed metrics; no API credentials or sensitive data in docs.

## Execution notes

Split evaluation by scenario and report error categories. Keep test data out of prompts used to tune. For RAG test retrieval recall and groundedness separately. Audit refusal, invalid JSON, timeout and no-result behavior.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | RAG answers unsupported question with confident citation |
| Action | Use held-out answerable/unanswerable pairs and inspect retrieval and grounding separately |
| Acceptance evidence | No fabricated citation on accepted unanswerable case; report coverage and score distribution |
| Negative control | Use a deliberately unsupported citation in a synthetic answer; the grounding oracle must reject it even when retrieval returned unrelated documents. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
