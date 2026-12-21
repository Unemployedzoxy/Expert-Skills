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

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | Canary fails after schema expansion |
| Action | Roll back using previous immutable digest in staging fixture |
| Acceptance evidence | Service and compatibility health recover; record rollback time and data checks |
| Negative control | Supply a failing health metric in a disposable staging fixture; the rollout decision must halt and select the previously approved recovery path. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
