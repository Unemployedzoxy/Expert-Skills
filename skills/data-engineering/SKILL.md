---
name: data-engineering
description: Build reliable data pipelines, parsing, validation, ETL and reproducible datasets. Use when this work is requested.
---

# data-engineering

## Procedure

1. Define schema, provenance, expected volume, freshness and privacy constraints.
2. Inspect sample data and identify nulls, duplicates, encoding, malformed records and schema drift.
3. Implement deterministic transforms with explicit types and rejection/reporting rules.
4. Test with fixtures, idempotent reruns, partial failures and reconciliation counts.
5. Record input/output versions, data quality metrics and recovery strategy.

## Guardrails

Do not silently discard rows, leak personal data or mix evaluation data into training inputs.

## Example

An import pipeline validates CSV headers, handles malformed rows separately and reports accepted/rejected counts.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
