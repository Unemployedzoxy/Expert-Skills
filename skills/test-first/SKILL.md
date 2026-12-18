---
name: test-first
description: Implement behavior changes and bug fixes using a meaningful failing check, minimal implementation, passing regression and safe refactoring; adapt to games, UI, systems and non-code work.
---

# Test-first engineering

1. Specify the observable behavior and test fixture; inspect baseline. For a bug, reproduce the original issue.
2. Write a focused check before changing implementation. Run it and confirm the failure is for the intended reason; a broken harness is not valid evidence.
3. Implement the smallest coherent fix or feature. Run the same check; then relevant boundary, regression and integration checks.
4. Refactor with checks passing. Never weaken the test to obtain success. If tests cannot run or the existing behavior already passes, record the honest alternative procedure.
5. Verify the final candidate; preserve command, result, candidate identity and untested behavior.

## Resources
- [Quick guide](references/guide.md)
- [Full playbook and domain adaptations](references/implementation.md)
- [Sources](references/sources.md)

Do not treat test counts as proof. For substantial work, test-first complements MCA, AURA, JEA and the final build/playtest.
