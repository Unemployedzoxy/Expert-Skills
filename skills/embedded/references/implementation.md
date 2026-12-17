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
