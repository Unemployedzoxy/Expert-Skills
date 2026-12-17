---
name: rust-c-cpp
description: Implement Rust, C and C++ native code, FFI, ABI, memory and performance. Use when this work is requested.
---

# rust-c-cpp

## Procedure

1. Inspect compiler versions, ABI, edition/standard, build and supported targets.
2. Define ownership and lifetime of buffers/handles; prefer safe Rust and C++ RAII.
3. Document unsafe/FFI assumptions including alignment, encoding, calling convention and allocation ownership.
4. Handle errors across language boundaries; avoid panics/exceptions crossing unsupported ABIs.
5. Run relevant tests, compiler warnings, sanitizers and representative benchmarks where available.

## Guardrails

Do not use unsafe to bypass borrow checker without invariant proof; do not mix allocators.

## Example

A Rust/C++ bridge transfers bytes through explicit pointer/length and matching free function; tests null/empty cases.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
