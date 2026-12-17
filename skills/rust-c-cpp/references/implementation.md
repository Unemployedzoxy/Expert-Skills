# rust-c-cpp: comprehensive execution playbook

## Decision and implementation

Read exact target, compiler, standard, ABI and build scripts. Prefer safe Rust and RAII C++; map ownership of heap, buffers, handles, threads and callbacks. FFI contract defines calling convention, layout, bounds, allocator ownership, null/error semantics and panic/exception behavior. Use explicit lifetimes or ownership transfer and document unsafe invariants. Test boundary lengths, malformed inputs, concurrent calls, cleanup and ABI compatibility using supported toolchains. Run compiler warnings, unit/integration tests, sanitizer/fuzz checks as authorized. Profile realistic data sizes and track binary dependencies, target build and cross-platform behavior.

## Execution notes

For FFI define exact struct layout, alignment, size and language ownership; test invalid input and error code mapping. Use Rust unit/integration tests and applicable C/C++ sanitizers on supported compilers. Track binary ABI changes.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.
