---
name: devops
description: Build reproducible CI, packaging, release, deployment and rollback workflows.
---

# devops

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. Read the full specialist role for consequential decisions and handoffs. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Inspect current scripts, runner OS, dependencies, deployment scope and secrets handling.
2. Pin tool versions and lockfiles; prefer least-privilege job permissions and trusted sources.
3. Design build/test/package stages with artifact identity and cache keys tied to inputs.
4. Test workflow locally or on authorized CI; create rollback and recovery steps.
5. Report exact run results and artifact checks; obtain approval before deployment or secret changes.

## Guardrails

Never echo credentials or execute untrusted workflow inputs as shell code. Do not claim deployment from configuration alone.

## Example

A CI pipeline runs tests on a clean checkout, packages a named artifact and records its digest.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)
- [full specialist role](references/specialist.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
