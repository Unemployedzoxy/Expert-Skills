# technical-writing: comprehensive execution playbook

## Decision and implementation

Read project files and current behavior first; identify goal, prerequisites, commands and expected output. Write a first-success path with exact version assumptions and commands, then individual skill/configuration options, update/removal, troubleshooting and compatibility limits. Use short examples verified from a clean project when possible. Separate tutorial, reference, how-to and explanation when complex; keep README navigable with precise paths. Check links, case sensitivity, code fences and stale claims against implementation. Avoid claiming features or benchmarks absent evidence.

## Execution notes

Use separate how-to, reference and explanation when complexity warrants. Test commands from a fresh checkout, avoid assuming global configuration, include recovery and exact failure symptoms. Keep examples valid on stated shells.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | Global installation instructions use project-only update |
| Action | Check actual help/scope and safe fixture; document expected output |
| Acceptance evidence | Command variants match scope and tested claim; untested environment labeled |
| Negative control | Demonstrate that a configured global-only fixture cannot satisfy a project-local command; the documentation check must distinguish scope and expected output. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
