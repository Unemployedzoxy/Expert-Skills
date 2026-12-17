---
name: backend
description: Implement APIs, server-side logic, authentication, data consistency and resilient services. Use when this work is requested.
---

# backend

## Procedure

1. Map request through routing, validation, authorization, storage and response.
2. Specify request/response/error contracts and domain invariants; validate untrusted inputs.
3. Enforce authorization on server-side objects and operations; use transactions for coupled writes.
4. Bound request size, retry policy, timeouts and concurrency; make repeated operations idempotent where needed.
5. Test success, invalid input, unauthorized access, race conditions and dependency failures.

## Guardrails

Do not log secrets or trust client ownership fields. Retries can duplicate writes; use stable idempotency keys and unique constraints.

## Example

Create a note: owner derived from authenticated session, validate length, transaction, and test cross-user read denial.

## More detail

Read [domain guidance](references/guide.md) when the task requires deeper investigation. For limited context, follow the numbered procedure first and handle one step at a time. Report what was actually checked and what remains unverified.
