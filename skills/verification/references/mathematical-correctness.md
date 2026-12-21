# MCA — Mathematical Correctness Architecture

## Purpose

MCA turns task intent into explicit, testable constraints before code is written. It aims to prevent invalid operations, detect violated assumptions and make acceptance depend on evidence rather than confidence.

It does not promise zero defects. A proof is only as strong as its specification, assumptions, model and trusted checker.

## Task contracts

Substantial tasks define observable behavior, functional/non-functional requirements, preconditions, postconditions, invariants, legal state transitions, interfaces, ownership, assumptions, risk and acceptance evidence. Use the task-contract template and schema supplied by workflow and verification.

## Strict v2 workflow

Use the legacy task and certificate schemas extended with v2 fields (old records remain readable). New substantial contracts use `mca_version: "2.0"` and `assurance_tier: "standard"` or `"critical"`; compact is reserved for bounded work. High risk requires at least standard; critical requires critical. Each requirement specifies kind (objective or semantic); invariants are objective. Each acceptance check specifies `obligation_ids` (requirement/invariant IDs), `method` (deterministic, empirical, formal, semantic), `oracle`, `expected`, `negative_control_required` boolean and `control_justification` when a control is not applicable. High/critical required deterministic/empirical checks need negative controls except the integrated AURA review record, which must point to actual campaign evidence. Semantic obligations use the mandatory jea-review check; never pretend a model rating is a mathematical proof. Every requirement/invariant is linked to at least one matching mandatory check; objective obligations cannot be satisfied by JEA or the AURA process gate alone. both special assurance checks can have empty obligation lists where they are process gates. Mark required tests not-run if evidence cannot be obtained.

Freeze the contract using `python scripts/mca_audit.py freeze contract.json` and retain its SHA-256 digest independently before executing. The digest uses sorted-key compact UTF-8 JSON of the entire contract excluding only candidate_revision and result fields inside acceptance_checks. It binds required flags, IDs, conditions, version, expected results and oracle choices. Changed scope/oracles/requirements must create a new version and independently re-freeze. The candidate identity is calculated separately after implementation, with all relevant inputs included.

For every certificate check, record its ID and matching outcome; passed checks require candidate_digest, contract_digest, tool/tool_version, command/procedure, observed result, and `artifact_hashes` [{path, sha256}] matching the evidence path list. Use normalized relative POSIX paths under an explicitly chosen evidence root; SHA-256 is lowercase hex of file bytes. Negative controls require result "rejected" and a separate artifact_hashes list. For example, a fixture deliberately violates an invariant and the same oracle detects it; do not classify that injected failure as a product fault. Every record must be bound to that exact candidate and frozen contract. Stale evidence is not a pass. Proof performed requires an actual named model, tool/version, assumptions and hashed proof artifact present in every passed formal check (for distinct proofs use separate contracts); if the formal tool did not run, do not claim proof.

For standard/critical work, record `aura_record` with candidate_digest, contract_digest, result, unresolved_count and artifact matching the aura-review check's hashed evidence (use check ID `aura-review`); JEA review and decision artifacts must be in the jea-review evidence set and use the existing eligible-for-review route. These records must be genuinely inspected. The strict audit compares every declared check to the certificate (including optional outcomes), rejects missing/extra check IDs, stale contract/candidate bindings, mismatches or unsafe artifact paths. Run `python scripts/mca_audit.py verify contract.json certificate.json --contract-digest <independently-frozen> --candidate <independent-candidate> --root <evidence-dir>`.

A successful audit validates the bookkeeping and file integrity only; it does not authenticate observations, execute tests, prove correctness or grant authority. Validate both JSON schemas and inspect the raw evidence. Route missing/failed mandatory checks to blocked/revise, even when AURA/JEA give favorable judgments. Report limitations and untested behavior; avoid invented numerical confidence. Preserve legacy `check_evidence.py` for v1, but do not use it to bypass a v2 requirement.

## Domain obligation examples

- Web/3D: actual executable script and mesh, orbit/reduced-motion/fallback behavior, defined target viewport and device performance budget; observable browser checks and failure fixtures, visual taste to JEA.
- Game: valid transition graph, save/load roundtrip, legal move inventory and persistent progression; invalid move must not change state.
- Backend/data: authorization boundaries, idempotency, atomic data integrity, schema and recovery; isolated fixtures and independent oracle, not response status alone.
- Native/systems: supported versions, lifecycle/resource ceilings, invalid inputs, state transitions and fault recovery; specify device and limits.
- Media: exact dimensions/duration tolerance, stream timing and rights, decoded artifact and playback checks; narrative/visual judgments to JEA.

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
