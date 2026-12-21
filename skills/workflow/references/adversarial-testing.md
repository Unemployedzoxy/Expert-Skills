# AURA — Adaptive Uncertainty & Reliability Assessment

## Purpose

AURA assumes ordinary tests are incomplete and deliberately searches for counterexamples to the task contract. It combines generated tests, mutation analysis, independent investigation and regression learning.

It is not random chaos in the live application. Injected faults and code mutations run only in isolated test environments.

## Adaptive campaign design

Build an uncertainty map from the MCA contract, code changes, dependency boundaries and prior defects. Rank each uncertainty by impact, likelihood, observability and existing-check weakness. Spend the next test budget on the highest expected information gain—not the easiest test to generate.

Use this loop:

1. Select one uncertain invariant, transition or dependency failure.
2. Choose the cheapest method capable of falsifying it.
3. Run in an isolated, bounded fixture with replay data.
4. If it fails, minimize and reproduce before expanding the campaign.
5. If it survives, update uncertainty; do not call the property proved.
6. Reallocate the remaining budget based on learned behavior.

Compact work uses a few high-value boundary/sequence/fault probes. Standard work adds property, mutation and state-machine campaigns. Critical work adds independent reproduction, long-horizon/concurrency cases and qualified security or safety review where authorized.

## Deterministic uncertainty ledger and adaptive planner

Use the local `aura_plan.py` utility in the installed workflow or adversarial-testing skill. It only ranks declared probes and records unresolved work; it does not run tests, validate evidence, calculate probability, or issue acceptance. Invoke from skill root: `python scripts/aura_plan.py <campaign.json>`. Each JSON campaign has candidate_identity, contract_id, budget (integer relative cost units, not actual runtime), and probes. Each probe has id, invariant, method, required (boolean), impact, weakness, exposure (ordinal 1–5), cost (positive integer), status, and, for completed results, evidence_id. Use planned, survived, counterexample, lead, invalid-harness, or blocked for status; surviving and confirmed counterexample claims require an observed evidence ID, while leads/invalid-harness/blocked require a reason. Populate ranks from actual contract/diff/history; never invent calibrated likelihood. Set hard execution limits separately in the test harness.

Mandatory planned probes precede discretionary probes. Within either group use impact, weakness, exposure (descending), then cost (ascending), then ID. If mandatory work cannot fit or is blocked, discretionary work is deferred. Confirmed counterexample routes to revise; a plan with unfinished mandatory work cannot close AURA. The narrow output is an ordered selection, selected cost, deferred IDs, all unresolved IDs, unresolved mandatory IDs, confirmed counterexamples and advisory route. Re-run only after actual observations or a justified budget change; don't treat selections as results.

Example synthetic input (not executed evidence):

```json
{
  "candidate_identity": "demo-revision",
  "contract_id": "demo-contract",
  "budget": 2,
  "probes": [
    {"id": "save-undo", "invariant": "state-roundtrip", "method": "state-machine", "required": true, "impact": 5, "weakness": 4, "exposure": 4, "cost": 2, "status": "planned"},
    {"id": "resize", "invariant": "layout", "method": "boundary", "required": false, "impact": 2, "weakness": 2, "exposure": 3, "cost": 1, "status": "planned"}
  ]
}
```

The planner reserves both units for save/undo and defers resize; neither has been executed. Keep the ledger scoped to one candidate/contract and use real observed evidence for subsequent states.

## Domain challenge matrix

| Boundary | First discriminating checks | Escalation |
|---|---|---|
| UI / 3D / mobile | actual browser/device, narrow viewport, keyboard/touch/scroll conflicts, reduced motion, asset/context loss, resize and cleanup with visible fallback | repeated lifecycle sequences, performance traces at specified devices; verify real GPU failure separately from emulation |
| Games / local state | legal model transitions, save/load round trip, move/undo/restart, duplicate action, invalid level and interrupted save | seeded state-machine generation, shrink event sequences, compare persisted state and replay |
| Backend / data | schema and boundary inputs, transaction/idempotency/retry, dependency failure and partial writes using synthetic fixtures | schedule-controlled concurrent interleavings; differential independent model, recovery and invariant checks |
| Native / systems | lifecycle, permissions denied, suspend/resume, allocation or file errors within a disposable test | test bounded resource pressure, sanitizer/scheduler evidence and real target devices |
| Media | invalid input, stream continuity, mismatched dimensions, timestamp gaps, missing asset and recovery | sampled decode/playback and deterministic fixture transformations; visual judgment stays in JEA |

Inspect version-matched references: [fast-check model-based tests](https://fast-check.dev/docs/guides/model-based-testing/) demonstrate recording seed, path and command replay path; [Playwright emulation](https://playwright.dev/docs/emulation) supports browser context/device/offline emulation, but network emulation is not proof of WebSocket loss or physical device/GPU behavior. Use documented APIs for the installed version and keep tests on local authorized fixtures. No new dependencies are required by the planner.

## Oracle and replay protocol

Predeclare the exact invariant, oracle source, input bounds, expected result, dependency scope and stop conditions. Check a known valid case, then a deliberately violated invariant in a disposable fixture; if result is ambiguous, classify invalid-harness and correct it before scoring. Capture original input/sequence plus minimized replay; preserve PRNG seed, shrink path, clock/schedule or barriers, tool/runtime/environment versions, candidate and harness revision, and exact repro command. Do not infer reproducibility from seed alone for nondeterminism. Record number of failures / actual attempts and conditions; do not infer confidence bounds without valid sampling assumptions. Retain both known regression cases and fresh generated cases. A flaky observed lead is unresolved, not a confirmed defect or successful result.

## Coverage and stop routes

Log actual executed/attempted counts, distinct relevant states/transitions reached, invalid/skipped inputs, unique counterexamples, survivor/test-gap signals, and known untested boundaries. Required failures route revise; missing mandatory evidence, invalid oracle, flaky required probe or exhaustion route blocked/inconclusive. Optional gaps remain visible and may warrant escalation if risk changes; never inflate coverage with planned cases. A surviving scoped campaign is not correctness proof. Only the integrated MCA/AURA/JEA record can support a certificate, and it must retain exact candidate identity and unresolved counts. Scope reuse demands dependency/content, harness, inputs, config, relevant environment and tool-version matches; record provenance and revalidate the oracle when its scope changes.

## Methods

| Method | Use | Caveat |
|---|---|---|
| Property-based testing | General properties over generated inputs | Properties must be correct |
| Fuzzing | Parsers, protocols, serializers and input boundaries | Requires bounded harness and minimization |
| Mutation testing | Whether tests detect controlled defects | Equivalent mutants distort scores |
| State-machine testing | Operation order, retries, cancellation, concurrency | Model must match valid behavior |
| Differential testing | Compare independent implementations | Oracles may share defects |
| Metamorphic testing | Test known output relations | Relations must be valid |
| Fault injection | Timeouts, outages, storage/dependency failures | Must be isolated |

## Safe mutation protocol

1. Record candidate revision and working-tree state.
2. Create disposable worktree, copy, container or isolated fixture.
3. Verify mutation target is inside disposable root.
4. Generate controlled mutants and run unchanged tests.
5. Record killed, survived, equivalent and invalid mutants separately.
6. Minimize failures and save evidence.
7. Discard disposable environment only after preserving evidence.
8. Confirm original working tree was not modified.

Never mutate active source, shared development, staging or production. Mutants must never enter delivery artifacts.

## Randomness and replay

Record seed/generator, candidate and harness revisions, runtime/OS, tool versions/configuration, strategy, limits, failing input and minimized reproducer. A failure without reproduction is a lead, not a confirmed defect.

## Mutation score

~~~text
score = killed_non_equivalent_mutants /
        (generated - equivalent - invalid) * 100
~~~

Always report numerator and denominator. A surviving mutant suggests a test gap, not automatically a product bug. Do not game the metric with meaningless assertions.

## Independent surprise

Use separate passes: blind investigator (contract + diff, no implementer diagnosis), adversarial tester (generated cases and sequences), QA (independent reproduction) and reviewer (integrated diff). Separate prompts do not guarantee statistical independence or correctness; evidence remains mandatory.

## Counterexample packet

Every confirmed AURA finding records:

- contract/invariant ID and exact candidate identity;
- minimal input or event sequence;
- environment, seed, tool version and configuration;
- expected versus observed behavior;
- reproduction command or steps and repeat count;
- impact, scope and preserved raw evidence;
- regression check added after the fix.

A crash without replay data is a lead, not a closed finding. A surviving mutant is a test-gap signal, not automatically a product defect. Flaky or environment-dependent results remain inconclusive until bounded reproduction separates harness failure from candidate failure.

## Defect lifecycle

Confirmed defect -> minimized reproduction -> contract violation -> minimal fix -> regression test -> targeted rerun -> broader gate as risk requires -> quality log update.

Deduplicate findings. Track unique defects and new regression coverage, but never reward raw counts or false positives.

## Budgets and authorization

Bound time, cases, memory, CPU and retries. Stop at budget, critical failure, unsafe environment or no useful new coverage. Security, load, destructive, external-network and production-adjacent tests require explicit authorization and precise scope. Prefer synthetic data and local fixtures.
