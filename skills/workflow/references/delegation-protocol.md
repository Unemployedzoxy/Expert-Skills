# Delegation protocol

## When to delegate

Delegate when distinct expertise, independent review/test design or separable module work justifies context and coordination cost. Do not spawn agents for trivial edits or duplicate investigations.

## Researcher before implementation

For substantial new or redesigned work, assign a bounded read-only research packet before implementation assignments. Include the user request, target, decision questions, platform, expected source categories, required observations, trust boundaries and [research brief](RESEARCH_BRIEF.md) output. Review evidence and choose direction before distributing disjoint implementation slices. If actual delegation is unavailable, run the same pass sequentially. No production edit in the research role.

## Task packet

Include objective/outcome, task-contract ID and invariants, relevant files/decisions, named owner, allowed files, exclusions, interfaces/dependencies, artifacts, acceptance checks, tests, risk and stop conditions. Use templates/TASK_CONTRACT.md for substantial work.

## Parallelism

Parallelize independent research, isolated modules against stable contracts and independent test design. Serialize architecture decisions, shared contracts, overlapping files, migrations and integration. Assign one editor to shared files or use host-supported isolated worktrees with an integration owner.

## Verification roles

Implementer cannot self-approve. QA validates behavior. Adversarial Tester challenges the candidate in isolation. Verification Engineer checks contracts/evidence. Code Reviewer examines integrated diff. Actual independence depends on host capabilities.

## Handoff

Return result, files changed, decisions, commands/results, candidate revision, evidence, defects/risks, unresolved questions and next dependency. Keep handoffs concise and link full artifacts.

## Runtime honesty

Detect subagent/worktree capabilities. If unavailable, disclose and work sequentially. Never fabricate child sessions, parallel activity or tool results.

## MAW and native desktop checks

For multiagent work, use one lead and the same contract across roles. Plan and research, freeze interfaces, assign disjoint owners, integrate, test, challenge, review and retest. Dispatch only ready tasks. If the host cannot delegate, label the run sequential. Never claim independent approval from a single session.

When native UI verification is needed, assign one QA owner with the desktop lock. Use agent-desktop 1.4.1 only within the authorized scope. Check version, accessibility and state privacy before use. Use a private session, target one window, observe, perform one approved action and observe again. Never share refs, raw snapshots or desktop secrets. Stop on ambiguity or permission failure. Report sanitized before/after evidence bound to the candidate or mark the check blocked.

See [the coordinator guide](../scripts/maw-desktop.md).

For full website audits, follow the [MAW design research handoff](design-research.md#maw-design-research). Use a single lead for the final report.
