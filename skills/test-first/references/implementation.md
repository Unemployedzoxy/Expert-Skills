# Evidence-driven test-first loop

## Choose the observable behavior
Read requirements and existing tests. Capture baseline and choose the smallest meaningful scenario. For a bug, reproduce the original defect with an automated regression test where practical. For a new capability, express a user-visible boundary or invariant as an executable assertion. Avoid testing private implementation details where a stable public behavior is available.

## Before implementation
Run the focused test and inspect the result: it must fail because the expected behavior is missing or incorrect, not because a test runner, fixture, import, permission or unrelated dependency broke. Fix the harness first if the failure is invalid. If an existing correct behavior is already covered by passing tests, do not manufacture a failure; record the baseline. If a real pre-change failing check cannot be run, document that and do not claim test-first proof.

## Implementation and refinement
Implement the smallest coherent change satisfying the observed failure, with required boundary/error behavior. Run the same check again; then run nearby tests and relevant lint/build/type checks. Improve structure only while checks remain green. Never delete assertions, weaken criteria, mock the function under test, or alter fixtures merely to obtain passing output. Keep distinct tests for independently important acceptance conditions.

## Adapt by domain

| Task | Before/after evidence |
|---|---|
| API/database | integration test with isolated store, validation and retries; test rollback/duplicate behavior |
| UI/mobile | interaction or state test, real rendered view, keyboard/touch and restart checks where relevant |
| Games | deterministic input/seed fixture, completion/failure/reset and save/load; engine/device playtest for feel |
| Systems | bounded resource/error cases, deterministic fixtures, reproducible build; avoid destructive live tests |
| Graphics/3D | test scene, import/render assertions, reference render plus manual visual review; track device/performance conditions |
| Docs/config/research | executable example, schema/link check or verifiable inspection; no fake red test for a prose edit |

Use isolated fixtures and approved tools. Never run destructive, external or costly tests without appropriate authorization. If the necessary SDK, editor, device or tool is unavailable, record blocked evidence rather than substitute a screenshot or fabricated output.

## Review
Check both failure and success logs, command, environment and candidate identity. Negative controls must discriminate the defect; avoid claiming tests prove all behaviors. Apply MCA checks, AURA challenge and JEA judgment where appropriate. Re-run affected checks on the integrated candidate after changes.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | Clock-dependent regression sometimes passes |
| Action | Inject clock and choose recorded seed; fail before fix |
| Acceptance evidence | Original test fails for correct reason and passes repeatedly after fix |
| Negative control | Run the regression against the original faulty fixture and show the expected assertion failing; do not make a random failure count as a reproduction. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
