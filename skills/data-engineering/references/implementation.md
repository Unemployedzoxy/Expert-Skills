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
