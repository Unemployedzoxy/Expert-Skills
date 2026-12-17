---
name: backend
description: Implement APIs, server-side logic, authentication, data consistency and resilient services.
---

# backend

For a small or context-constrained task, follow the numbered procedure. For substantial implementation, unfamiliar APIs, difficult bugs or complete-project work, read the execution playbook and relevant source library **before** deciding on implementation. Read the full specialist role for consequential decisions and handoffs. Load only more references relevant to the current slice; do not dump every catalog into the model context.

## Core procedure

1. Map request through routing, validation, authorization, storage and response.
2. Specify request/response/error contracts and domain invariants; validate untrusted inputs.
3. Enforce authorization on server-side objects and operations; use transactions for coupled writes.
4. Bound request size, retry policy, timeouts and concurrency; make repeated operations idempotent where needed.
5. Test success, invalid input, unauthorized access, race conditions and dependency failures.

## Guardrails

Do not log secrets or trust client ownership fields. Retries can duplicate writes; use stable idempotency keys and unique constraints.

## Example

Create a note: owner derived from authenticated session, validate length, transaction, and test cross-user read denial.

## Bundled resources (load on demand)

- [execution playbook](references/implementation.md)
- [source library](references/sources.md)
- [full specialist role](references/specialist.md)

- [short domain notes](references/guide.md) (quick refresher)

## Completion

Report files/artifacts changed, decisions, sources used, checks actually executed, observed results and gaps. Do not claim a result, independent agent run or proof without evidence.
