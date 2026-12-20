# MCA — Mathematical Correctness Architecture

## Purpose

MCA turns task intent into explicit, testable constraints before code is written. It aims to prevent invalid operations, detect violated assumptions and make acceptance depend on evidence rather than confidence.

It does not promise zero defects. A proof is only as strong as its specification, assumptions, model and trusted checker.

## Task contracts

Substantial tasks define observable behavior, functional/non-functional requirements, preconditions, postconditions, invariants, legal state transitions, interfaces, ownership, assumptions, risk and acceptance evidence. Use the task-contract template and schema supplied by workflow and verification.

## Requirement model and oracle design

Give every requirement a stable ID and classify it before implementation:

- **Hard gate:** safety, security, data integrity, compatibility or explicitly mandatory behavior. One failure blocks acceptance.
- **Invariant:** property that must hold across every reachable legal state.
- **Quantitative bound:** measurable limit with units, workload, environment and tolerance.
- **Semantic criterion:** valuable but not fully reducible to a deterministic check; route it to JEA.
- **Assumption:** external fact not proved by the candidate. Name its owner and how it will be checked.

For each objective requirement, define the oracle: exact expected value, reference implementation, model, metamorphic relation, differential comparison or bounded human inspection. A test without a trustworthy oracle may only prove that code ran.

## Contract reasoning

A Hoare-style contract is written as {P} operation {Q}: P is the precondition and Q is the postcondition. This notation guides reasoning; it is not itself a proof.

Example configuration update:
- Precondition: input parses and required identifiers are unique.
- Postcondition: requested key changes and unrelated entries remain equal.
- Invariant: credentials and unrelated model definitions are preserved.
- Failure behavior: invalid input leaves original state unchanged.

## Invariants

Identify relevant, observable properties. Examples: persisted records satisfy schema; unauthorized actors cannot access protected data; retries do not duplicate non-idempotent effects; terminal states cannot transition back without an explicit rule; files outside declared scope remain unchanged.

Avoid vague invariants such as "always secure." State the condition and how it is enforced/tested.

## Vacuity, traceability and freshness

Before accepting a passing check, ask whether it could pass while the feature is absent, the input is ignored or the assertion never executes. Use a known failing fixture, mutation or deliberate contract violation to prove important checks are sensitive.

Maintain `requirement → implementation boundary → check → evidence` traceability. Bind evidence to one candidate identity and environment. Any candidate change invalidates downstream AURA and JEA artifacts unless their inputs and affected scope are demonstrably unchanged. Stale evidence is `not-run`, not pass.

## Deterministic enforcement

Prefer static types, compiler checks, JSON Schema, database constraints, transactions, state-machine guards, permission checks, static analysis and contract/property tests. Enforcement belongs near the authority that owns the data or operation. Client checks do not replace server authorization.

## Formal methods

When critical behavior can be modeled precisely, consider Hoare logic, model checking, SMT/SAT solving, refinement types, theorem provers or proof assistants. Require named tool/version, model, assumptions and proof artifact. If no formal tool ran, state "formal proof not performed." Tests/static analysis are not mathematical proofs.

## Risk-scaled MCA output

- **Compact:** stable candidate identity, 3–7 observable requirements, legal/illegal states and direct checks.
- **Standard:** versioned contract, typed requirements, traceability, assumptions, risk register and evidence plan.
- **Critical:** standard output plus justified formal/model-based analysis, independent oracle review and explicit residual-risk ownership.

MCA outputs a contract and objective gate results. It never turns an aesthetic preference into a theorem or claims exhaustive proof from testing.

## Acceptance

~~~text
eligible(change) =
  authorized(change)
  AND contract_satisfied(change)
  AND mandatory_checks_passed(change)
  AND independent_review_complete(change)
  AND evidence_matches_candidate(change)
~~~

A false, blocked or unknown mandatory predicate means not verified. A user may accept documented residual risk where appropriate, but "accepted with risk" is not "verified."

## Certificate

Record candidate digest, task contract version, tools/configuration, checks/results, evidence paths/digests, proof artifacts if any, limitations and unverified areas. Validate with the bundled verification-certificate schema. The certificate describes what was checked, not all possible behavior.
