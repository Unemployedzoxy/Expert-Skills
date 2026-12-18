---
name: delivery-planning
description: Turn a feature, large project or ambiguous design into an executable requirement-linked plan, bounded implementation slices, and verified integration; use for greenfield and multi-file work.
---

# Delivery planning

1. Inspect project, baseline, constraints and requested outcome. Settle blocking uncertainty, document reversible assumptions.
2. Specify observable requirements, non-goals, invariants, test cases and shared interfaces. Use the existing MCA contract where available.
3. Map every requirement to at least one executable slice; name exact files, dependencies, owner, checks and expected outcomes. Prefer a functioning vertical slice first.
4. Review the plan for dependency order, missing behaviors, write collisions, unauthorized effects and verification feasibility. Confirm only materially ambiguous or irreversible choices with the user.
5. Execute in dependency order; use test-first for behavior changes; review scope then quality; integrate and re-verify. Delegate only supported, authorized independent work. Track progress; do not stop at planning if asked to implement.
6. Finish with candidate-bound evidence and remaining gaps; use AURA/JEA/MCA when operating under workflow.

## Resources
- [Quick guide](references/guide.md)
- [Full playbook](references/implementation.md)
- [Example plan](references/example-plan.json)
- [Plan validator](scripts/validate_plan.py)
- [Sources](references/sources.md)

Run the validator with Python 3.9+ and the path to a plan JSON. It checks structural properties, dependency cycles, requirement coverage and unordered overlapping write paths, not correctness of the plan, existence of files, or command outcomes. It never executes plan commands.
