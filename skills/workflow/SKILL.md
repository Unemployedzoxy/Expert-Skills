---
name: workflow
description: Coordinate an engineering task, select specialist skills, plan changes and verify results.
---

# workflow

For multi-file, greenfield, cross-platform, architecture or complete-project tasks, read the full specialist role, the architecture and quality-gate guidance, and the task-contract template before coding. Read MCA/AURA when selecting integrity checks. Choose applicable installed specialist skills; if unavailable, perform their responsibilities using local evidence. Use the project contract and memory templates for long tasks. Do not demand separate role installation.

## Complete-project execution
1. Inventory target, tools and existing work. Map requested features to concrete deliverables and dependencies. Specify requirements and success checks, including run/build instructions and real core flows.
2. Research critical architecture and visual decisions using the relevant specialists' sources. Select a stack and direction; resolve only blocking ambiguity. Create contracts for shared interfaces before parallel implementation.
3. Build a working vertical slice, then complete remaining features in coherent increments. Preserve user changes, resolve integration issues and avoid demo-only behavior.
4. Run deterministic checks, real UI/device tests where possible, and isolated AURA challenges. Fix confirmed failures and retest integration. If actual child agents are available and allowed, use bounded assignments and independent verification; otherwise perform sequential passes and disclose the limitation.
5. Bind verification to exact candidate, map evidence to requirements, report gaps and update project records. Continue until all authorized work is done or an exact blocker remains.


## Core procedure

1. Inspect the repo, user goal, constraints and available tools; record baseline status.
2. Define one small observable acceptance contract with tests and non-goals.
3. Select at most 2–3 specialist skills for the next slice. If real delegation exists, assign disjoint files, explicit inputs and deliverables; otherwise execute sequentially.
4. Implement one slice, run the relevant checks, then review against the contract.
5. Report exact changes, results, missing evidence and next scope.

## Guardrails

A clean diff does not prove correctness; check actual behavior. Never assert delegation without observed child execution. Do not let two workers edit the same files.

## Example

A request to add an offline setting: architect defines persistence, mobile implements, QA verifies cold launch and process death.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)
- [full specialist role](references/specialist.md)
- [mathematical-correctness](references/mathematical-correctness.md)
- [adversarial-testing](references/adversarial-testing.md)
- [delegation-protocol](references/delegation-protocol.md)
- [quality-gates](references/quality-gates.md)
- [shared-memory](references/shared-memory.md)
- [token-efficiency](references/token-efficiency.md)
- [overview](references/overview.md)
- [bug-report.schema.json](references/bug-report.schema.json)
- [task-contract.schema.json](references/task-contract.schema.json)
- [verification-certificate.schema.json](references/verification-certificate.schema.json)
- [ARCHITECTURE.md](references/ARCHITECTURE.md)
- [BUG_REPORT.md](references/BUG_REPORT.md)
- [PROJECT_STATE.md](references/PROJECT_STATE.md)
- [QUALITY_AND_ISSUES.md](references/QUALITY_AND_ISSUES.md)
- [TASK_CONTRACT.md](references/TASK_CONTRACT.md)
- [VERIFICATION_CERTIFICATE.md](references/VERIFICATION_CERTIFICATE.md)
- [parallel feature example](references/original-example.md)
- [shared agent contract](references/project-contract.md)

- [short domain notes](references/guide.md) (quick refresher)

## Evidence utility

Python 3.9+: use `python scripts/check_evidence.py digest --root <project> <explicit-file-paths...>` from the installed skill directory (or use the absolute script path). The digest is SHA-256 of compact UTF-8 JSON containing sorted [normalized POSIX path, SHA-256 of bytes] pairs for the explicitly named candidate files. Include all files affecting the claim, not just one convenient file. For a clean commit use an exact commit SHA as identity instead. Run `python scripts/check_evidence.py check <contract.json> <certificate.json> --candidate <independently-computed-identity>` to check required results and identity consistency. This is not a schema validator or test runner; validate both JSON objects against the bundled schemas using an available JSON Schema validator and inspect the actual artifacts/reviews separately.

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
