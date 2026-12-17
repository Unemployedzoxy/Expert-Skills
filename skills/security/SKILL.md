---
name: security
description: Perform authorized defensive code review, threat modeling, privacy and secure implementation.
---

# security

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. Read the full specialist role for consequential decisions and handoffs. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Confirm scope and permitted environment; identify assets, trust boundaries and sensitive data.
2. Inspect authentication, object authorization, input handling, secrets, dependencies, storage and logging.
3. Use safe local negative tests with synthetic fixtures; do not target third-party systems.
4. Prioritize remediation by impact, evidence and exploitability within authorized scope.
5. Retest fixes; document remaining coverage gaps and operational safeguards.

## Guardrails

Do not provide offensive exploitation, credential harvesting, stealth or harmful automation; do not claim complete security.

## Example

Review a note API for cross-account access, using two synthetic users in a local test environment.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)
- [full specialist role](references/specialist.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
