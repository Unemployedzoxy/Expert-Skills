# performance: comprehensive execution playbook

## Decision and implementation

Define workload and metric before optimizing, with target hardware/OS, build mode, data and baseline. Measure startup, per-frame, latency distribution or memory as appropriate, repeat runs and distinguish cold/warm. Profile CPU, I/O, GPU, allocation or network to locate dominant cost. Make one focused change, validate correctness, repeat same workload. Avoid optimizing irrelevant microbenchmark or lowering visual quality silently. Set adaptive quality budgets and fallbacks for low-resource devices. Report baseline/new measurements, sample count, environment, tradeoffs and regressions.

## Execution notes

Sample repeat runs with consistent data and build mode; report median and high-percentile or range when appropriate. Use profiles to identify hot paths, measure after change, and retain an easy rollback if quality or correctness regresses.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.
