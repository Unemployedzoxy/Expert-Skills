---
name: systems
description: Engineer OS, IPC, runtimes, drivers, processes, file systems and low-resource systems.
---

# systems

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. Read the full specialist role for consequential decisions and handoffs. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Inspect OS/kernel/runtime, privileges, hardware, toolchain and platform compatibility.
2. Map resource owners, lifecycle, IPC, failure and shutdown boundaries.
3. Prefer documented interfaces, explicit timeout/error handling and small reversible changes.
4. Test process failure, cleanup, races and low-memory behavior using safe isolated fixtures.
5. Measure startup, memory and latency on target hardware or label simulation limitations.

## Guardrails

Do not modify boot, driver or privileged configuration without approval and recovery path.

## Example

An IPC service handles disconnection, duplicate requests and restart without orphaned resources.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)
- [full specialist role](references/specialist.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
