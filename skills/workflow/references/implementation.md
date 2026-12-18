# workflow: comprehensive execution playbook

## Decision and implementation

When the user says build the complete project, map a deliverable tree and a dependency graph, not a list of vague phases. Start with a runnable vertical slice using the real persistence/API/UI wherever possible. Expand by capability until all acceptance criteria are covered, then run the clean-start installation/build and main user journey. Maintain a live requirement-to-artifact matrix and resume from documented unfinished work instead of rewriting. Use independent reviewers only when the host actually exposes them. An impasse in one component does not prevent independent work elsewhere.
- Greenfield: inventory tools -> choose simplest supported stack -> scaffold -> smoke test -> implement core loop -> integrate -> test -> document.
- Existing project: preserve changes -> baseline -> reproduce failure -> targeted architecture review -> smallest coherent increments -> regressions.
- Large task: assign one integration owner and explicit shared interfaces; avoid repeating full project context for each specialist. Use bounded packets and checkpoint verified slices.
- Stop when the intended outcome is delivered or a concrete blocker requires the user. Do not silently reduce the promised scope to a mock or demo.

## Execution notes

For a large change use a table of slice, owner, allowed paths, contract, dependencies and evidence. Parallelize only independent slices; merge then retest integration. If a subagent fails, narrow the task or perform it sequentially. Never treat an orchestration instruction as a capability grant.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.

For material design or implementation decisions and integrated delivery, use JEA with a frozen rubric and candidate-bound evidence; record hard failures, unknowns and disagreements; revise or escalate as appropriate. Do not confuse eligibility with verification.

For multi-file work, use [staged delivery](staged-delivery.md) for requirement-linked planning and scope/quality review, [test-first](test-first.md) for the pre/post-change check cycle and [host capabilities](cli-platforms.md) for actual runtime actions. These are local to workflow; installing other skills is optional.

For film/video delivery use [video production](video-production.md), choose appropriate actual media tools and define the master timeline, source/asset provenance and rendered candidate acceptance conditions. Keep prompt packages, draft previews and actual finished media distinct.
