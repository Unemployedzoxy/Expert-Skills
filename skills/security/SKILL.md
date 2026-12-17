---
name: security
description: Perform authorized defensive code review, threat modeling, privacy and secure implementation. Use when this work is requested.
---

# security

## Procedure

1. Confirm scope and permitted environment; identify assets, trust boundaries and sensitive data.
2. Inspect authentication, object authorization, input handling, secrets, dependencies, storage and logging.
3. Use safe local negative tests with synthetic fixtures; do not target third-party systems.
4. Prioritize remediation by impact, evidence and exploitability within authorized scope.
5. Retest fixes; document remaining coverage gaps and operational safeguards.

## Guardrails

Do not provide offensive exploitation, credential harvesting, stealth or harmful automation; do not claim complete security.

## Example

Review a note API for cross-account access, using two synthetic users in a local test environment.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
