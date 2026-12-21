# embedded: comprehensive execution playbook

## Decision and implementation

For safe low-voltage classroom prototypes, inspect board and sensor datasheet, supported interfaces, voltage limits and pin map. Define firmware state machine, sample cadence, units/calibration, validation and safe output behavior if sensor disconnects. Use nonblocking scheduling and bounded buffers; isolate hardware-specific driver from logic for deterministic tests. Test input separately with mocks or low-voltage bench setups, record serial logs and expected ranges. Handle startup, reset, disconnected sensor and long-running state. Do not work on hazardous hardware or bypass safeguards. Provide source and observed setup, not claims of untested performance.

## Execution notes

Use datasheet pin modes and voltage limits, test sensor reading separately before integration. Avoid polling loops that prevent responsiveness. Record sample rate, calibration procedure, fault detection and safe output state.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | Simulated sensor disconnected then reconnects |
| Action | Inject invalid sample and timeout in bench/host fixture |
| Acceptance evidence | Invalid status propagates; no stale valid reading; bounded recovery |
| Negative control | Mark a simulated timed-out sensor sample as valid; the quality flag test must reject it. Do not introduce unsafe electrical conditions. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
