---
name: devops
description: Build reproducible CI, packaging, release, deployment and rollback workflows. Use when this work is requested.
---

# devops

## Procedure

1. Inspect current scripts, runner OS, dependencies, deployment scope and secrets handling.
2. Pin tool versions and lockfiles; prefer least-privilege job permissions and trusted sources.
3. Design build/test/package stages with artifact identity and cache keys tied to inputs.
4. Test workflow locally or on authorized CI; create rollback and recovery steps.
5. Report exact run results and artifact checks; obtain approval before deployment or secret changes.

## Guardrails

Never echo credentials or execute untrusted workflow inputs as shell code. Do not claim deployment from configuration alone.

## Example

A CI pipeline runs tests on a clean checkout, packages a named artifact and records its digest.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
