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
