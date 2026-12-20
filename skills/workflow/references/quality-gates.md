# Quality gates

Evaluate gates against the exact candidate revision. Scale test depth to risk, but never silently waive required evidence.

## Shared assurance lifecycle

Use one candidate identity and contract across all stages:

`scoped → contracted (MCA) → implemented → challenged (AURA) → judged (JEA when required) → certified`

Any confirmed counterexample routes to `revise`. Missing prerequisites or evidence route to `blocked` or `inconclusive`. A candidate change invalidates affected downstream artifacts. Never average stages together: MCA objective gates, AURA counterexamples and JEA semantic judgments remain separately visible.

For substantial work, validate an integrated record against [assurance-record.schema.json](assurance-record.schema.json). The schema checks record structure and basic certification conditions; it does not authenticate evidence or prove that observations are true.

## Gate 0 — scope and safety

Outcome, scope, existing Git/user changes, allowed files, exclusions and approval boundaries are clear. Costly, external, destructive, security and load tests are authorized.

## Gate 1 — specification (MCA)

Task contract exists for substantial work. Requirements are observable and consistent. Preconditions, postconditions, invariants, interfaces, ownership, legal transitions, assumptions and acceptance evidence are recorded.

## Gate 2 — implementation and deterministic checks

Change is the smallest coherent implementation. Relevant formatting, lint, type, schema, static-analysis, build and focused unit checks actually run. Dependencies and compatibility are checked. Unrelated user changes remain untouched.

## Gate 3 — AURA challenge

For meaningful changes, select suitable property, fuzz, mutation, state-machine, differential/metamorphic or fault-injection tests. Record seed, revision, tools, versions, budget and reproduction. Mutations/faults run only in disposable environments. Report equivalent/invalid/surviving mutants separately.

Omit a check only with a reason; do not describe omission as pass. High-risk changes require stronger campaigns.

## Gate 4 — independent verification

QA tests integrated behavior. Blind investigation challenges assumptions. Code review inspects actual diff and surrounding code. Verification Engineer checks invariants, provenance and certificate completeness. Findings are deduplicated and reproducible where possible.

## Gate 4b — JEA semantic judgment

Evaluate the frozen atomic rubric against directly observed artifacts, compare blinded alternatives if needed, and resolve disagreements without weakening gates. No numeric rating can override MCA/AURA. For substantial tasks a required JEA check is part of the contract and certificate; missing or inconclusive evidence is not a pass. Preserve the rubric and review artifacts, independence record, and route.

## Gate 5 — defect closure

Blocking defects are fixed or explicitly unresolved. Add regression tests for confirmed failures where practical. Rerun affected checks. Environment/test failures are not product passes.

## Gate 6 — evidence and acceptance

Certificate validates against schema and ties to candidate digest. Required checks pass; skipped/blocked/inconclusive remain visible. No blocking issue remains unless an authorized exception is recorded. Project records reflect actual behavior.

## Result vocabulary

- Passed: executed and condition satisfied.
- Failed: executed and condition violated.
- Blocked: could not execute due to prerequisite/environment.
- Skipped/not-run: not executed.
- Inconclusive: did not establish pass/fail.
- Accepted with risk: authorized exception; not equivalent to verified.

A risk exception records risk, impact, mitigation, approver and revisit date. It cannot be relabelled as pass.

## Process evidence
For substantial implementation, preserve the plan-to-requirement mapping and intended pre-change failure where practical. Distinguish a failure caused by the defect from a broken test harness. Review feature compliance before code quality; run final checks again after integration. Missing process evidence is not fabricated or silently labeled verified.
