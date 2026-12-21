# Planning and staged delivery

## Shape the problem
Inspect the actual existing project and constraints before selecting architecture. Extract the requested behaviors, non-goals, risks, and examples. For UI/game work inspect distinct references and identify original decisions, not copied assets. Present alternatives only if trade-offs materially affect scope, cost or irreversible choices. When user grants design discretion, record reasonable reversible decisions and continue; do not interrupt repeatedly. If an essential choice cannot be inferred, ask a focused question, and do independent safe work meanwhile.

## Specify before editing
Use the existing MCA contract as the requirement source of truth. Define observable acceptance checks including failure/recovery, persistence, constraints, clean build, and user journeys as applicable. Freeze shared interfaces and JEA criteria before parallel implementation. Record assumptions. Separate target project state from hypothetical options.

## Turn requirements into executable slices
For each slice, record ID, requirement IDs, owner, dependencies, exact allowed write paths, relevant commands and expected outcomes, and a completion condition. Start with a real vertical slice and runnable integration seam. Plans must include all mandatory scope, not just scaffolding. Number steps in dependency order; if a prerequisite fails, do not mark dependent work complete.

## Execute
- Run a baseline or explain why unavailable. Use the test-first loop for behavior changes and regression fixes; use an appropriate observable check for docs, visuals, research and migrations.
- Only delegate independent slices with stable interfaces and disjoint writes. One owner edits shared contracts; another reviewer can inspect without changing files. Send finite task context, not the whole conversation.
- Each implementer returns exact changes, checks, results and remaining blockers. Inspect actual diffs and behavior. Review first for requested behavior and acceptance, then for maintainability, security, performance and edge conditions. Resolve confirmed issues and rerun tests.
- If no independent agent exists, execute the same passes sequentially. A new persona is not independent review.
- Update status and evidence as each slice completes. Scope changes require affected contract/plan/rubric revisions with a recorded reason; do not weaken gates to accommodate an implementation.

## Integration and finish
Run project-level checks on the merged candidate, not merely on individual slices. Apply AURA and JEA where required. If there is a blocker, continue unrelated authorized work; identify the exact blocker and next action. Report actual verified features, remaining issues and unrun checks. Do not create branches, merge, publish, delete worktrees or commit unless requested or permitted by the active environment and task. Preserve unrelated work. For a direct-main request, review and verify before a non-force update to main.

## Compact mode
Read one row of the plan. Confirm dependencies, read paths, write one check, implement minimum change, run check, save result, repeat. Keep current slice plus essential contracts in context; never guess missing evidence.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | DB migration and API both edit schema.ts |
| Action | Assign one owner and explicit predecessor; integrate then start dependent UI |
| Acceptance evidence | No cycle, shared file collision or missing requirement |
| Negative control | Give two unordered slices the same schema.ts write owner or introduce a dependency cycle; the plan check must identify the conflict. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
