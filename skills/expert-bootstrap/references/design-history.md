# Comparing fresh designs across runs

Use a stable, non-identifying idea key such as drinkware-store across fresh versions, even when their names differ. Keep the same tags for equivalent structures. Describe what dominates the screen and what the visitor actually does. For instance, a 3D viewer can be the opening scene, a detail inspector inside a comparison, or a later step in a configurator. Its presence alone does not define the layout.

Use a local project history at `.expert-skills/designs.jsonl` when project writes are allowed. Create the parent directory if needed. Keep history out of web builds and public commits. Reuse a shared path across projects only when the user has designated one. Do not crawl unrelated directories. In an isolated workspace, use supplied prior designs or the seed command. Without accessible history there is no cross-session guarantee.

Before committing to a direction, create a temporary candidate JSON outside the served files. Use short lower-case tags with hyphens. This example describes a structure to compare, not a preferred design.

```json
{"idea":"drinkware-store","opening":"product-hero","layout":"split","sequence":"brand-then-options","interaction":"select-finish","type":"bold-sans","motion":"orbit"}
```

With Node 18+ replace SKILL with the installed skill folder. Only the implementing lead records a result. Compare proposals using check and record only the final verified layout. Seed offers one optional question and composition for a new exploration.

```sh
node SKILL/scripts/design-history.mjs seed
node SKILL/scripts/design-history.mjs check .expert-skills/designs.jsonl draft.json
node SKILL/scripts/design-history.mjs record .expert-skills/designs.jsonl draft.json
```

Exit 2 means a repeated design and prevents recording. Read the shared traits and change the underlying layout or journey. Exit 1 indicates invalid input or a file error. Exit 0 with no comparisons is a baseline only. The script compares tags, so verify them against real screenshots. Never rename tags just to pass. Without Node, use the same six dimensions manually.
