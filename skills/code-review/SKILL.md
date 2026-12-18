---
name: code-review
description: Review diffs for correctness, regressions, maintainability, security and compatibility.
---

# code-review

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. Read the full specialist role for consequential decisions and handoffs. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Read requirements, current diff and surrounding callers; inspect tests and configuration.
2. First review requirement compliance against the contract (missing scope, extras, actual behavior); then separately review engineering quality. Trace changed behavior for realistic inputs, error paths, concurrency and data lifecycle.
3. Prioritize concrete defects; distinguish speculative risks from reproducible findings.
4. Check whether tests actually exercise intended behavior, and run safe focused checks when available.
5. For material assessments use JEA from workflow or judgment: score distinct criteria against frozen anchors, require candidate-matched evidence, abstain if unknown, compare blind if appropriate, and preserve disagreements. Do not average away blocking issues.
6. Report file/line, severity, impact, supporting evidence and minimal fix direction; state review scope.

## Guardrails

Do not manufacture defects to fill a review. Do not edit reviewed code unless asked; label unverified claims.

## Example

Review a cache change for stale results after writes, expiration and simultaneous misses.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)
- [full specialist role](references/specialist.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
