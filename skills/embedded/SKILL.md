---
name: embedded
description: Develop embedded firmware and safe low-voltage microcontroller prototypes with sensors and testability. Use when this work is requested.
---

# embedded

## Procedure

1. Identify board, datasheet, voltage compatibility, supported pins and software library versions.
2. Define sensor inputs, state machine, output behavior and safe error state before wiring or code.
3. Use nonblocking scheduling, bounded buffers, calibration and debouncing as relevant.
4. Test with mocks or low-voltage bench fixtures; verify startup, sensor disconnect and reset behavior.
5. Record hardware configuration, observed serial traces and limits; seek qualified supervision for hazardous hardware.

## Guardrails

Do not bypass safety interlocks or give instructions for high-voltage, hazardous substance or dangerous machinery work.

## Example

A classroom temperature logger validates input, reports missing sensor and records samples without blocking UI.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
