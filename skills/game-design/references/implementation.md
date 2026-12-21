# game-design: comprehensive execution playbook

## Decision and implementation

Define player promise, core action, state transitions, feedback, failure/retry and session end. Study references across mechanics, accessibility, pacing and visual design; extract principles and use original art/levels/writing. Make a playable graybox with one mechanic, tutorial-by-doing and success/failure. Model level format, progression and content authoring separately from core simulation. Build difficulty curve around learning, combining and mastery; validate puzzles through solver/replay and playtest. Choose camera, input, feedback, audio/visual rules and coherent art direction. Use deterministic seeds or authored data, accessible controls and non-punitive retries. Do not add manipulative pressure or paid random rewards. Test onboarding, restart and persistence before scaling content.

## Execution notes

Make one rules table with input, precondition, state transition and feedback. Define a difficulty curve by mechanic introduction, practice, variation, mastery. Playtest with someone unfamiliar and note confusion without explaining the solution.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | 1,000 generated puzzle stages |
| Action | Seed manifest and solver fixture; inspect first, last and sampled difficulty bands |
| Acceptance evidence | Every accepted stage solvable under rule set; no accidental duplicate ID or layout outside the declared recurrence policy; playtest evidence separate |
| Negative control | Inject an impossible puzzle and a duplicate stable ID; reject both and enforce the declared duplicate-layout policy separately. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
