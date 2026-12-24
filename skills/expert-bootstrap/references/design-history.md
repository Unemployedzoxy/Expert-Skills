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

## Generate options for the brief

After a provisional plan, use the installed skill folder in place of SKILL. Use an existing authorized history path or a new project-local one. A missing file counts as empty. Prepare a temporary brief outside the served files.

```json
{"idea":"drinkware-store","goals":["choose","inspect"],"assets":["model","photo"]}
```

```sh
node SKILL/scripts/design-history.mjs ideas .expert-skills/designs.jsonl brief.json
```

Set goals in visitor priority order. Choose from choose, inspect, learn, explore, act and trust. List only verified available asset categories from copy, data, photo, image (such as a diagram), video, demo and model. Use an empty array when nothing is confirmed. Never include private asset contents. For a skill directory, explore and act could pair with verified command text and a working demo. For a bottle store, rerun after obtaining the model.

The tool offers up to six directions from 36 starting points. It filters close structural repeats, favors available material, considers goal order and variety, and breaks ties randomly. A ready flag reflects the supplied category only. Check the exact asset, permissions, usefulness and implementation yourself. Search for missing assets when warranted. If options run short, invent new structures. Treat the ranking as a shortlist. The agent selects the best fit and proceeds. Add type and motion to the actual selected shape and run check before building, then record the verified result as described below. Without Node, use the table manually.

| Goal | Material | Opening | Interaction idea |
|---|---|---|---|
| choose | data | size guide | Show options at a common scale, then isolate the best fit |
| choose | model | finish studio | Apply a finish to a specific part under consistent lighting |
| choose | photo | contact sheet | Pin two real images and align their details |
| choose | copy | use case | Ask one decisive question and explain the match |
| choose | data | budget | Show which features survive a changing constraint |
| choose | photo | context | Select a visible item in a real setting to open its specification |
| inspect | model | cutaway | Separate actual mesh parts and restore the assembly |
| inspect | model | inspection | Frame the object and jump between named camera positions |
| inspect | photo | material detail | Reveal the full object from a macro crop |
| inspect | data | blueprint | Use verified dimensions to answer a fit question |
| inspect | video | mechanism | Scrub a motion sequence with labeled stops |
| inspect | copy | question index | Keep a compact question index beside the supporting text |
| learn | data | outcome | Vary a real input and explain the resulting difference |
| learn | copy | worked example | Open on a completed example and reconstruct its steps |
| learn | video | demonstration | Pair each chapter with one small practice task |
| learn | image | diagram | Let readers trace one route through a labeled system |
| learn | copy | misconception | Contrast a common assumption with a sourced explanation |
| learn | demo | sandbox | Let visitors change a working sample before explaining the API |
| explore | image | collection | Navigate a collection by visual properties |
| explore | copy | directory | Start with a compact searchable inventory and inline previews |
| explore | data | timeline | Connect dated milestones with their outcomes |
| explore | photo | feature story | Use contrasting crops to move from context into one case |
| explore | video | showreel | Use stills to pick a clip and reveal the work behind it |
| explore | model | exhibit | Move between curated views and short object notes |
| act | copy | task entry | Lead with a verb and reveal only relevant next steps |
| act | data | availability | Show real availability before requesting any details |
| act | demo | builder | Construct an output from compatible pieces with a live preview |
| act | copy | command | Choose a platform and copy the verified instruction |
| act | data | status | Prioritize the item needing attention and expose its next action |
| act | image | template | Start from a visible example and open a usable draft |
| trust | data | benchmark | Make each reported value lead to its methodology |
| trust | photo | process | Trace how the product was made through real process photos |
| trust | copy | case file | Show constraints and a documented outcome in one case |
| trust | image | before after | Compare matched views and explain the measured change |
| trust | video | field test | Let visitors inspect the relevant moment in a recorded test |
| trust | demo | verification | Run a safe local example and show what the result establishes |
