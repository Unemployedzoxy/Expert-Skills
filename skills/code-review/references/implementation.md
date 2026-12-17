# code-review: comprehensive execution playbook

## Decision and implementation

Read exact integrated diff and surrounding callers including configuration, tests and data migrations. Trace control/data flow through errors, cancellation, concurrency, authorization and cleanup. Check compatibility old/new, test strength and whether changes exceed scope. Prioritize defects with triggering input, file/line, expected/actual and impact; no invented findings. Review UI behavior from rendered artifacts where possible. Separate must-fix from optional improvement. If tests ran against different revision, mark stale. After fix inspect new diff, validate affected evidence and preserve open issues.

## Execution notes

Report findings ordered by impact. Anchor exact line and code path, with a concrete triggering input. If review is limited to a diff, state that. Distinguish no findings from evidence that all requirements pass.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.
