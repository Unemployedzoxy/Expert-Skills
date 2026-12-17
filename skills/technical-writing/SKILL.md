---
name: technical-writing
description: Write useful README files, API guides, architecture records and troubleshooting documentation.
---

# technical-writing

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Identify reader, prerequisites, expected outcome and current project behavior.
2. Inspect actual commands, configuration and outputs before documenting them.
3. Write shortest working path first; add examples, alternatives, errors and recovery only where needed.
4. Check links, commands, filenames, version assumptions and consistency with implementation.
5. Run examples if possible and label untested instructions; update stale claims.

## Guardrails

Do not claim features or compatibilities not present. Keep one canonical install path.

## Example

A README includes install, verify, update, uninstall and troubleshooting steps matched to actual tooling.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
