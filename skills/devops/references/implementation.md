# devops: comprehensive execution playbook

## Decision and implementation

Inspect clean build requirements and existing CI triggers, runners, permissions and release process. Pin versions/locks, isolate cache keys, capture exact command/artifact checksum and avoid secrets in logs. Design stages: validation, test, build, package, optional authorized deploy. Avoid injecting untrusted PR metadata into shell commands and avoid privileged workflows. For releases use immutable version/artifact references, verify rollback plan and migration compatibility; never deploy merely because a build passes. Test clean checkout, failed prerequisite, cache miss, canceled job and artifact integrity. Document commands and unverified environment limitations.

## Execution notes

Use CI permissions per job and avoid interpolating event text into shell commands. Validate lockfile freshness, clean checkout reproducibility and artifact checksums. Test rollback against an isolated environment before recommending it.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.
