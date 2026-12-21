# security: comprehensive execution playbook

## Decision and implementation

Stay within authorized defensive local/synthetic testing; no harmful or covert testing. Map entry points, identities, data and trust boundaries. Review least privilege, object-level authorization, input validation, secrets handling, safe logging and dependency versions. Check privacy-minimized storage and retention, mobile permission and exported component scope, web session/configuration as applicable. Test synthetic identities across allowed/denied actions under isolated local environment. Inspect failure states and dependency advisories. Report concrete evidence, remediation, residual risks and retest; do not imply complete security coverage.

## Execution notes

Use synthetic identities and least-privilege roles. Verify authorization server-side across object ownership, including lists and updates. Check secrets in logs and test fixtures, dependency versions and secure failure. Never transfer real user secrets into test cases.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | User A can access synthetic User B record |
| Action | Build deny and allow fixtures around trusted service operation |
| Acceptance evidence | Unauthorized request denied and no sensitive data disclosed; authorized path still works |
| Negative control | In a synthetic local fixture disable the ownership check for a test identity; the deny assertion must detect the unauthorized response, with no external target. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
