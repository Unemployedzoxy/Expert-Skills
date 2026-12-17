---
name: rust-c-cpp
description: Implement Rust, C and C++ native code, FFI, ABI, memory and performance.
---

# rust-c-cpp

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. Read the full specialist role for consequential decisions and handoffs. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Inspect compiler versions, ABI, edition/standard, build and supported targets.
2. Define ownership and lifetime of buffers/handles; prefer safe Rust and C++ RAII.
3. Document unsafe/FFI assumptions including alignment, encoding, calling convention and allocation ownership.
4. Handle errors across language boundaries; avoid panics/exceptions crossing unsupported ABIs.
5. Run relevant tests, compiler warnings, sanitizers and representative benchmarks where available.

## Guardrails

Do not use unsafe to bypass borrow checker without invariant proof; do not mix allocators.

## Example

A Rust/C++ bridge transfers bytes through explicit pointer/length and matching free function; tests null/empty cases.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)
- [full specialist role](references/specialist.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
