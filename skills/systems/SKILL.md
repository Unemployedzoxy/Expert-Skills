---
name: systems
description: Engineer OS, IPC, runtimes, drivers, processes, file systems and low-resource systems. Use when this work is requested.
---

# systems

## Procedure

1. Inspect OS/kernel/runtime, privileges, hardware, toolchain and platform compatibility.
2. Map resource owners, lifecycle, IPC, failure and shutdown boundaries.
3. Prefer documented interfaces, explicit timeout/error handling and small reversible changes.
4. Test process failure, cleanup, races and low-memory behavior using safe isolated fixtures.
5. Measure startup, memory and latency on target hardware or label simulation limitations.

## Guardrails

Do not modify boot, driver or privileged configuration without approval and recovery path.

## Example

An IPC service handles disconnection, duplicate requests and restart without orphaned resources.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
