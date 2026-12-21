# Token-efficient engineering policy

## Goal

Reduce unnecessary model context and calls without reducing verification, correctness, clarity or safety. Token minimization is not permission to skip required checks or the Researcher gate. Avoid duplicate research, but never shortcut relevant source inspection solely for speed; depth follows the task and uncertainty.

## Deterministic first

Use formatters, linters, compilers, type checkers, schema validators, static analysis, focused tests, Git diff/status and reproducible harnesses before LLM reasoning when they can answer the question. Ask agents to interpret unexplained failures, resolve ambiguity or design corrections—not manually perform deterministic checks.

## Bounded context packs

Each agent receives task contract, relevant invariants, exact files/symbols, interface definitions, architecture decisions, allowed scope, relevant defect evidence, expected artifacts and acceptance checks. Avoid full repository dumps, unrelated chat history, duplicate excerpts and full logs. Provide concise excerpts and paths to complete evidence.

## Delegation economics

Delegate only when expertise, independent verification or concurrency justifies context/coordination cost. Do not invoke all roles by default. Avoid duplicate research and overlapping file ownership. A trivial change may need one agent and deterministic checks, not a swarm.

## Progressive verification

1. Syntax, formatting and schema validation.
2. Lint, types and static analysis.
3. Focused unit tests.
4. Relevant integration tests.
5. Bounded property/fuzz/mutation campaigns.
6. Full end-to-end tests and independent review when risk requires.

A cheap pass never substitutes for a mandatory expensive check. Record skipped gates and reasons.

## Evidence and caching

Reuse results only when source revision, test inputs, tool version, configuration and relevant environment are unchanged. Invalidate when dependencies, compiler flags, harness or affected code change. Record cache provenance.

## Code quality

Prefer smallest coherent change. Avoid premature abstractions, duplicate helpers, unnecessary dependencies and speculative rewrites. Optimize hot paths only with measurements. Do not compress code or remove useful comments merely to reduce tokens.

## Handoffs

Return result, files changed, decisions/assumptions, exact commands and concise outputs, evidence paths/revision, defects/risks and next dependency. The orchestrator synthesizes once instead of asking every agent to repeat the same summary.

## JEA adaptive token routing

Before a model review, classify the task and run applicable pre-JEA objective checks. The required JEA review itself is excluded from this preflight; its contract gate remains open until the complete review resolves. Choose the cheapest **eligible** route, not the lowest token count at any cost.

| Condition | Route |
|---|---|
| Pre-JEA mandatory objective check failed | `revise`: fix the defect; defer semantic judging of the rejected candidate. |
| Pre-JEA mandatory objective evidence missing, stale or pending | `needs-evidence`: collect or rerun it; never report a pass. |
| Bounded objective task, no required JEA or unresolved semantic criterion | `objective-only`: record direct results; no extra model judge call. |
| Semantic criterion remains, standard task | `compact`: one bounded judge pass over the frozen criterion set; group questions sharing evidence. |
| Consequential/high-risk work, substantial work with an available authorized independent reviewer, required independent review, material alternative comparison, or disagreement | `full`: retain required independent/blind review and both comparison orders where applicable. |

For substantial work keep the required integrated JEA check; do not downgrade it to objective-only. A planning comparison can occur before final gates, but cannot certify the candidate. Use the optional deterministic routing utility to select a route from observed task facts; it does not score or authorize work.

Load the compact procedure first. Read only relevant sections of the playbook, rubric, sources or schema on demand. Send each judge one concise packet: candidate ID, contract/rubric ID and digest, relevant requirement IDs, atomic question/anchors, direct evidence IDs + locators and necessary excerpts. Retrieve raw logs, code or renders on demand. Never substitute a summary for evidence the judge must inspect. Return criterion ID, score or null, evidence IDs, one short factual reason and next action; preserve required schema fields. Do not ask for repeated prose, hidden reasoning, separate summaries per criterion or a new agent per routine check.

Reuse inspected evidence only when the complete dependency scope, content/test inputs, configuration, tools and relevant environment are demonstrably unchanged. Candidate changes invalidate affected and dependent judgments; register independently verified unchanged evidence with its provenance and the new candidate binding, then review affected criteria. Every final review must cover the entire frozen rubric with current candidate-matched evidence. A partial delta review is not final eligibility. Rejudge only after a concrete change or new discriminating evidence; if the same evidence is inconclusive, abstain and escalate rather than loop.

Measure prompt/output/reasoning tokens (when exposed), number of model calls, cache hits and completed checks for matched tasks on the same model/host. Compare quality, unresolved gates and rework alongside usage; do not promise a percentage or treat a length estimate as actual billed tokens. A soft budget triggers focused retrieval or a handoff, never skipping mandatory evidence.


For an optional route suggestion, run `python scripts/budget_route.py --gates passed --semantic` from the installed workflow root. Count route, actual input/output tokens where available, model calls and gate coverage in equivalent-task benchmarks; do not confuse reduced context length with guaranteed billed savings.
