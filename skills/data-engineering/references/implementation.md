# data-engineering: comprehensive execution playbook

## Decision and implementation

Define raw schema, expected volume, identifiers, provenance, privacy constraints and freshness. Inspect actual samples and distribution, design typed transforms with explicit null/duplicate/encoding handling and rejection logs. Version schemas and track lineage with input/output identities. Ensure reruns idempotent, writes atomic where possible, partial failure recovery and count reconciliation. Test malformed input, schema drift, late arrivals, duplicate IDs and missing dependencies. Keep private data out of fixtures and evaluation sets separated. Report data quality metrics and recovery steps.

## Execution notes

Track raw input checksums and schema version, count rows at each stage and preserve reject reasons. Run twice and compare outputs/duplicate counts. Exercise missing files, partial writes and backwards compatibility.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | Duplicate events plus restart between sink and checkpoint |
| Action | Replay same event ID, late records and simulated commit interruption |
| Acceptance evidence | Reconciled keyed results with no unexplained duplicate or loss |
| Negative control | Duplicate a sink record or omit a checkpointed event in a disposable replay fixture; keyed reconciliation must reject the result. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
