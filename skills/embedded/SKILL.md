---
name: embedded
description: Develop embedded firmware and safe low-voltage microcontroller prototypes with sensors and testability.
---

# embedded

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Identify board, datasheet, voltage compatibility, supported pins and software library versions.
2. Define sensor inputs, state machine, output behavior and safe error state before wiring or code.
3. Use nonblocking scheduling, bounded buffers, calibration and debouncing as relevant.
4. Test with mocks or low-voltage bench fixtures; verify startup, sensor disconnect and reset behavior.
5. Record hardware configuration, observed serial traces and limits; seek qualified supervision for hazardous hardware.

## Guardrails

Do not bypass safety interlocks or give instructions for high-voltage, hazardous substance or dangerous machinery work.

## Example

A classroom temperature logger validates input, reports missing sensor and records samples without blocking UI.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
