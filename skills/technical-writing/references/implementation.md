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
