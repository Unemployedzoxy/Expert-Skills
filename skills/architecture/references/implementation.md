# architecture: comprehensive execution playbook

## Decision and implementation

Use context/container/component views only at the abstraction needed. Maintain a dependency table: owner, public contract, state, failure mode, test. For greenfield, compare modular monolith and split services using deployment, failure isolation and real scale rather than fashion. For existing systems, locate actual access paths, edges and implicit contracts; don't infer from directory names. Write an ADR for each costly-to-reverse choice. Choose expand-and-contract migration if old/new versions coexist. Version schemas and define default behavior for unknown fields; ensure rollback won't destroy later writes. Check invariants across module boundaries with contract tests.

## Execution notes

Document an ADR containing context, decision, alternatives, consequences and reversal conditions. Diagram dependencies as directed arrows with read/write owners. For migration, define old/new compatibility matrix and restore procedure.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | Split order domain from a deployment-heavy monolith |
| Action | Draw existing dependencies and migrate one boundary behind interface |
| Acceptance evidence | Mixed old/new operations maintain same data invariant; rollback restores old route |
| Negative control | Use an incompatible old-reader/new-writer contract in a local compatibility fixture; the boundary check must reject it. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
