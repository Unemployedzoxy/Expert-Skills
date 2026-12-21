# Session lifecycle

## Select effort
- Read-only or trivial work: relevant specialist or direct inspection; short checklist only.
- Multi-file feature: workflow plus relevant specialist, task contract, plan and tests.
- Complete app/game/system: workflow, relevant source libraries, staged implementation, MCA, AURA, JEA and integration evidence.

## Installation and update inspection
Read the installed version of the installer help; identify scope and names, review desired repo and its exact revision, and back up any locally edited skill before replacing that skill with permission. After install or update, inspect the intended entry and linked local files. Never replace the user's global agents, providers, plugin list, or unrelated skills. A skill install does not create actual runtime agents. Use explicit activation if the client does not load skills automatically.

## Recovery
If the session loses context, read the current project state, decision record, task contract, plan and last check output; compare candidate identity and re-run affected checks. If evidence or implementation is missing, return task to pending. Proceed within authorized scope.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | Only global skills exist and host has no delegate API |
| Action | Record global source and loader scope; simulate sequential role packets |
| Acceptance evidence | No project-update false negative interpreted as absence; no fabricated delegation |
| Negative control | Use a simulated project-only discovery result while a global lock is present; the scope decision must flag the mismatch instead of declaring the skill absent. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
