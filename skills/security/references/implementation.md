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
