---
name: verification
description: Specify verifiable task contracts, invariants, preconditions, postconditions and evidence.
---

# verification

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. Read the full specialist role for consequential decisions and handoffs. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Capture inputs, assumptions, legal transitions, observable outputs and exclusions before change.
2. Turn each claim into a required check with expected result; identify whether deterministic, empirical or formal.
3. Run tools against an exact candidate snapshot and record version, output, exit status and candidate identity.
4. Map each requirement to evidence; unresolved or stale evidence is not acceptance. For substantial work, inspect JEA review records from workflow or judgment (rubric digest, candidate, directly observed evidence, conflict resolution and route). A required missing judgment is not a pass, and a favorable judgment cannot bypass MCA or AURA.
5. Publish scoped verification result with limitations; recompute after any relevant change.

## Guardrails

Never describe testing as formal proof. Do not claim independent verification if the same executor performed it.

## Example

A board move preserves tile inventory and changes state only on valid moves; test invariants and rejected moves.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)
- [full specialist role](references/specialist.md)
- [mathematical-correctness](references/mathematical-correctness.md)
- [quality-gates](references/quality-gates.md)
- [bug-report.schema.json](references/bug-report.schema.json)
- [task-contract.schema.json](references/task-contract.schema.json)
- [verification-certificate.schema.json](references/verification-certificate.schema.json)
- [BUG_REPORT.md](references/BUG_REPORT.md)
- [TASK_CONTRACT.md](references/TASK_CONTRACT.md)
- [VERIFICATION_CERTIFICATE.md](references/VERIFICATION_CERTIFICATE.md)

- [short domain notes](references/guide.md) (quick refresher)

## Evidence utility

Python 3.9+: use `python scripts/check_evidence.py digest --root <project> <explicit-file-paths...>` from the installed skill directory (or use the absolute script path). The digest is SHA-256 of compact UTF-8 JSON containing sorted [normalized POSIX path, SHA-256 of bytes] pairs for the explicitly named candidate files. Include all files affecting the claim, not just one convenient file. For a clean commit use an exact commit SHA as identity instead. Run `python scripts/check_evidence.py check <contract.json> <certificate.json> --candidate <independently-computed-identity>` to check required results and identity consistency. This is not a schema validator or test runner; validate both JSON objects against the bundled schemas using an available JSON Schema validator and inspect the actual artifacts/reviews separately.

## Judgment handoff

If JEA is required in the task contract, map its review and deterministic routing artifact to a required check with ID `jea-review` and include the judgment review record in the certificate. Verify actual evidence and independence separately. A rating is not test or proof evidence.

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
