---
name: data-engineering
description: Build reliable data pipelines, parsing, validation, ETL and reproducible datasets.
---

# data-engineering

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Define schema, provenance, expected volume, freshness and privacy constraints.
2. Inspect sample data and identify nulls, duplicates, encoding, malformed records and schema drift.
3. Implement deterministic transforms with explicit types and rejection/reporting rules.
4. Test with fixtures, idempotent reruns, partial failures and reconciliation counts.
5. Record input/output versions, data quality metrics and recovery strategy.

## Guardrails

Do not silently discard rows, leak personal data or mix evaluation data into training inputs.

## Example

An import pipeline validates CSV headers, handles malformed rows separately and reports accepted/rejected counts.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
