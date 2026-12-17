---
name: code-review
description: Review diffs for correctness, regressions, maintainability, security and compatibility. Use when this work is requested.
---

# code-review

## Procedure

1. Read requirements, current diff and surrounding callers; inspect tests and configuration.
2. Trace changed behavior for realistic inputs, error paths, concurrency and data lifecycle.
3. Prioritize concrete defects; distinguish speculative risks from reproducible findings.
4. Check whether tests actually exercise intended behavior, and run safe focused checks when available.
5. Report file/line, severity, impact, supporting evidence and minimal fix direction; state review scope.

## Guardrails

Do not manufacture defects to fill a review. Do not edit reviewed code unless asked; label unverified claims.

## Example

Review a cache change for stale results after writes, expiration and simultaneous misses.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
