# Plan-first delivery

Expert Skills uses **Plan → Research → Refine and list → Build → Verify** across all 52 skills. For small tasks, use local evidence and a brief checklist. For substantive work, follow these steps:

1. Before external search, show a short provisional plan based on the request and local context. State the outcome, steps, success checks and unresolved questions. Match each question to a source specialty and say what decision the answer could change. Keep choices open. Proceed without waiting for approval unless required.
2. Research current directions: recent real products, maintained approaches and authoritative technical developments in the specific domain.
3. Inspect exact reference implementations or components, including versions, code, rights, accessibility, compatibility and failure behavior.
4. Refine the plan. Compare alternatives, synthesize an original direction and create a dependency-ordered implementation plan.
5. Show an ordered checklist of deliverables and acceptance checks before starting. The plan can serve as the checklist if it includes both.
6. Execute and verify the actual result against the brief, requirements and evidence.

The Researcher produces a dated [research brief](../skills/research/references/RESEARCH_BRIEF.md) before substantive implementation. If an authorized researcher subagent is actually available, route a read-only packet; otherwise the main agent performs the same role sequentially. Workflow-only installs include the brief. A compact model can complete one evidence row at a time and does not need to read every source.

## Example of a plan before search

For a bottle store, plan to help a visitor choose a size and inspect the lid before adding a variant to the cart. Sketch a comparison view, a detail view and the cart handoff. Check selection with touch and keyboard and confirm the correct variant reaches the cart.

| Open question | Where to look | What could change |
|---|---|---|
| Is the actual model available? | Supplied files, authorized manufacturer assets and downloadable catalogs such as Sketchfab | Verify the lid, finish, usage rights and device cost before scene design. Flag any missing exact product. |
| How can a visitor judge capacity? | Real product pages and comparison tools | Side-by-side silhouettes or a labeled size selector |
| Does dragging help inspection? | Slider demos and accessible interaction patterns | A draggable detail gallery or direct labeled views |
| Can a low-end phone handle rotation? | Renderer documentation and measured device tests | A live model or a lightweight set of product photos |

After discovery, cite the examples actually inspected, revise the choices and list the build checks. Omit a carousel if the product has only one useful view.

## Web and mobile source selection

**Match sources to the request.** Choose sources by specialty. No website has automatic priority. Break the request into questions and consult only sources that can answer them. For each choice, state what you need to learn, why the source fits the platform and task, and which decision the evidence supports. Skip unrelated sites. When a user supplies a reference, inspect it for the requested qualities where accessible.

- For onboarding and navigation, compare real products, supplied screens or [Mobbin web](https://mobbin.com/discover/sites/latest) and [iOS flows](https://mobbin.com/discover/apps/ios/latest).
- For section composition, try [Details](https://www.details.so/inspo). For typography across whole sites, try [MaxiBestOf](https://maxibestof.one/).
- For slider inertia, inspect [Smooothy](https://smooothy.federic.ooo/). For page transitions, try [Osmo](https://www.osmo.supply/). For GSAP components in React or Vue, try [Annnimate](https://annnimate.com/).
- For component behavior, inspect compatible implementations and tests. Verify APIs against version-matched documentation and native behavior against platform conventions.

If inaccessible, record the attempt and choose an accessible source with the same specialty. Never bypass access controls or claim unseen evidence. A preview is not a code registry or blanket reuse license. Verify permission before reuse.

Choose the evidence type that fits each question.

- **Product flows:** real products, authorized screenshots or Mobbin for journeys, hierarchy, navigation and state coverage.
- **Visual-direction sources:** typography, spacing, layout, art direction and interaction tone.
- **Component sources:** exact behavior and implementation candidates only after the brief identifies a need.
- **Motion/3D sources:** purposeful transitions, feedback, shaders or assets with performance and rights checks.
- **Official documentation and dependency evidence:** technical correctness, compatibility, maintenance and security.

For implementation questions, search the routed reference libraries for the exact required components, animations, graphics, and behaviors, and inspect the actual implementation and license. A gallery is not necessarily an open-source project. Mobbin's materials have their own [terms](https://mobbin.com/terms); use them for inspiration and transferable principles rather than copying distinctive designs. Reuse only properly authorized code/assets with applicable notices. Create a coherent original direction rather than combining arbitrary effects. Current design styles change; inspect current examples at task time instead of mandating a motif like dot-matrix or particle effects.

## Every other domain

The same process applies to software architecture, APIs, games, mobile, video, graphics, ML, infrastructure, data and systems. The skill's domain evidence lens routes the research. Recent authoritative sources and real implementation evidence outrank popularity. For debugging, reproduce the actual defect; for correctness, security and accessibility, applicable standards and verified evidence outrank trends. Small targeted changes can use a brief relevant evidence pass; urgent defensive remediation is not delayed by unrelated research. Existing user choices remain authoritative. Respect host permissions, privacy, licensing, and network limits. If current evidence is unavailable, make limitations clear instead of inventing research or refusing unrelated safe work.

Do not skip the research and planning steps merely for faster execution. This is a skill instruction and review contract, not a guarantee that a particular model browses or follows every gate. Actual tool capability and authorized access determine what can be observed. [Security policy](../SECURITY.md) remains in force.

### Website design decisions

For a new site or substantial redesign with creative freedom, complete this comparison before choosing components or writing production code. Keep it brief and proceed without waiting for approval unless requested. Preserve explicit user choices, established brand systems and familiar accessible controls. Skip this exercise for narrow fixes and faithful implementation of an approved design.

1. **Start from the content.** Before browsing galleries, identify the visitor's first question, the most useful action and one piece of real content or behavior unique to this product. Sketch an opening around that material. For each influential reference, name the principle it demonstrates, what you will leave behind and how the brief changes the idea.
2. **Compare three structural directions.** Use compact, unstyled outlines with real headings or controls. Show the opening viewport, the next two content or interaction steps and the mobile reading order. Each pair must differ in at least two of composition, information order, navigation model and primary interaction. Changing color, type, corner radius, imagery or animation alone counts as the same design. Compare task clarity, content fit, accessibility and feasibility. Show the selected direction and a concrete drawback of each rejected one in the plan.
3. **Check for repetition.** Compare the choice with the closest reference and any relevant prior sites supplied or available in the authorized project context. If prior work is unavailable, say so briefly. Strip away branding, color and motion. Would swapping the logo and nouns make this work unchanged for an unrelated product? Would the same opening, section sequence and primary action still be recognizable from a previous site? If so, revise the structure around the visitor's task or explain the specific requirement that justifies reuse. A centered slogan, two buttons, feature cards and a final call to action need a reason just like any other layout.
4. **Review the first working slice.** Render the opening and first interaction at desktop and mobile widths before extending the pattern across the site. Check what draws attention, what visitors can do and what changes on small screens. Repeat the comparison on the actual result. Correct unexplained overlap and recheck. If rendering is unavailable, inspect the markup and layout rules and label the visual check unverified. Never claim a comparison you could not perform.

### Example of a meaningful comparison

For a skill library, a visitor might need to choose the right tools for an existing project. One direction opens with a searchable directory and filters. Another starts with a task description and previews a recommended bundle. A third shows a completed project with an annotated timeline of the skills involved. If the audience knows its stack but needs an installation command quickly, a filterable directory with a live command preview may win. The task description adds ambiguity and the timeline delays installation. For a brief focused on explaining how specialists collaborate, the timeline could win instead.

These examples illustrate how the brief changes the decision. Generate fresh options for the actual project.

## First pass for website work

Treat “build a website” and “make it better” as requests for current design research and polished interaction by default. Do this on the first pass without waiting for the user to name JavaScript, a library, motion or a component. Apply within the requested scope. Preserve explicit constraints, approved designs and existing stacks. For research, planning or audit roles, hand off or evaluate the same criteria without taking over implementation.

1. **Plan the search.** Show the visitor goal, opening idea, main action, needed components and checks. Pair each unknown with a question and a type of site to inspect. This is the provisional plan for the whole task.
2. **Investigate at task time.** Search multiple relevant websites against those questions. After the initial content sketch and before choosing a layout, use available authorized web tools for separate searches on the product category, current visual directions and interaction techniques. Inspect at least three relevant live examples from distinct projects plus one implementation source when accessible. Seek recent work from the past six months, widen the window if necessary and include a contrasting approach. Follow links beyond search snippets and gallery indexes. If the results repeat one template, change the query or source type. No site has priority.
3. **Show what changed.** Refine the provisional plan and list the chosen ideas, sources and checks before implementation. In a compact research note before coding, give exact links, access dates, publication dates when known and a concrete observation per example. Distinguish behavior you tested from what an author described. Call something a trend only when independent examples support it. Name one idea to adapt and one to reject with reasons tied to this brief. If access is limited, identify the gap and use local evidence without claiming live research.
4. **Design the interaction.** Compare candidates inside the layout options. Consider a draggable carousel for browsing variants, a pixel or dot-matrix reveal for a change of state, animated typography for an editorial sequence, or an interactive 3D view for inspecting form. Invent alternatives around the actual content. Pick one distinctive interaction and supporting feedback for the main action. Record trigger, visible response, touch and keyboard equivalents and reduced-motion behavior. Avoid repeating the same effect across unrelated projects.
5. **Build and test it now.** On new interactive sites default to a loaded external `.js` module or the project's existing equivalent. A menu toggle alone does not satisfy a product experience. Connect the interaction to real content and state. For a carousel, test next, previous, direct selection and boundary behavior. Keep important content reachable without motion. Test the main action in a browser at desktop and phone widths, inspect focus, scroll, motion and load cost, then fix and retest weak spots before delivery. Report what ran and what remains unverified. Respect static-only, no-script and narrow maintenance requests.
