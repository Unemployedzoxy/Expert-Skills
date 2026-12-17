---
name: qa
description: Create risk-based test plans, reproduce defects and verify changes across unit, integration and UI tests. Use when this work is requested.
---

# qa

## Procedure

1. Translate acceptance criteria into observable test cases and prioritize data loss, security and core functionality.
2. Record environment and baseline; reproduce known issues before editing where practical.
3. Cover normal, boundary, invalid, interruption and regression paths with deterministic fixtures.
4. Run tests and record exact command, exit code and relevant log; distinguish skipped, blocked and not run.
5. Report severity, reproducibility, expected/actual behavior and release blockers.

## Guardrails

A screenshot alone does not prove persistence or interaction. Never turn missing evidence into pass.

## Example

A save bug test creates content, restarts, reads it back and checks no unrelated data was lost.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
