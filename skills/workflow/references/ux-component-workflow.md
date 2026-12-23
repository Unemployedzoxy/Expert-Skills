## Research procedure

Choose sources by specialty. No website has automatic priority. Break the request into questions and consult only sources that can answer them. For each choice, state what you need to learn, why the source fits the platform and task, and which decision the evidence supports. Skip unrelated sites. When a user supplies a reference, inspect it for the requested qualities where accessible. Consult the [research brief](RESEARCH_BRIEF.md), record current observations, then compare implementable original directions and plan before production edits. Official platform docs govern implementation.
1. State the decision, target users, scenario, task and evidence needed. Separate observed user needs from assumptions; if no real research exists, label personas and journey maps hypotheses.
2. Choose a method suited to the question: interview/field observation for needs; moderated task test for barriers; telemetry or survey for frequency and reported attitudes; controlled experiment only with a safe, valid measurement plan. Do not invent participant data.
3. Inspect 3–5 relevant, contrasting permitted references. For journey questions compare product screens or Mobbin flows. For implementation choose one official platform pattern and one implementation reference. Prioritize tasks over popularity or screenshots. Record exact pages and what was actually observed; if access is blocked use public docs, supplied screenshots or existing app sources.
4. Map a journey: entry context, goal, action, feedback, decision, failure/recovery and exit. Identify high-friction steps and accessibility barriers. Make a small set of hypotheses, prioritize by user impact, evidence and implementation effort; unknowns are not zero.
5. Compare 2 feasible original directions, then select one with rationale. Define success measures and prototype a task-completion test. Do not equate competitor patterns with proven effectiveness.

## Research record
Use one row per observation: reference or participant ID | scenario | observed behavior | confidence/limitation | principle | original adaptation | test. Keep participant data anonymized and do not claim research was run if no participant was recruited.

## Component discovery before implementation
1. Inspect existing component tree, dependency manifest, lockfile, framework/version, token definitions, local registry settings and project conventions; preserve local modifications. Never assume React, Tailwind or shadcn is installed.
2. Search for needed behaviors, not visual buzzwords: first project primitives, then official framework/design system, then compatible community libraries. Use a gallery for inspiration and inspect exact source for implementation. Compare native HTML/native platform controls, existing components and custom code before adding dependencies.
3. Record candidates: exact URL/item, purpose, primitive base, version, dependency graph, license, responsive/keyboard behavior, theming, SSR/native compatibility, and expected cost. Reject missing rights, incompatible primitives, unneeded complexity and inaccessible behavior.
4. Choose semantic design tokens (surface/content/accent/status/border/focus), text roles, spacing scale, radius/elevation and purposeful motion; map tokens to platform units. Keep stock primitive behavior, compose appropriate variants, use standard slots/props where actual project uses them. Do not force a theme or library onto unrelated projects.
5. Preview any authorized registry additions in a disposable or controlled project, inspect files, dependencies, registry origin and diff before apply; some CLI discovery commands can modify registry config, so check current docs and repo state. No automatic MCP setup or global configuration changes.
6. Re-audit built components for token drift, duplicate wrappers, focus and state coverage, keyboard/touch, responsive behavior, localized text, reduced motion and performance. Test actual rendered UI.

## Practical selection matrix
- Application menus, dialogs, forms: project primitives, official shadcn/base, Arc or Kobra where compatible.
- AI product UI: Affect UI, Arc and Kobra as reference for state, citations, approvals, activity and retry controls; show real tool events, not fabricated traces.
- Microinteraction: Bencho, beUI, Transitions.dev; start static and add subtle meaningful feedback, with keyboard/touch alternatives.
- Visual treatment: HorizonX, Libraries.dev; inspect license, source, GPU cost and fallback. Avoid effects that obscure interface.
- Native apps: native components, platform guidance or compatible beUI Native; do not transplant DOM/Tailwind components into native without proven support.

## Audit procedure
1. Freeze candidate revision, required routes/screens, devices, themes, input modes and user tasks. Record available browser/device and assistive tools. If unable to render, label visual checks unverified.
2. Inspect actual screen or component at meaningful widths and states. Distinguish computed or measured properties from visual estimates, and visible behavior from inferred code. Identify hierarchy, readable labels, spacing, contrast, motion, overflow and standardized token use; no screenshot copying.
3. Exercise the primary journey and alternate states: loading/error/empty, input validation, interruption, back navigation, keyboard/touch/screen-reader where available, large text, long labels and reduced motion. Use realistic fixtures, not fake success.
4. Review usability: can the user discover the next action, understand status, correct mistakes, undo/exit, preserve work and recover? Minimize unnecessary steps or text without concealing meaningful choices, consent or costs. For AI products show honest model/tool status, scope, approvals and recoverable failure; no fake evidence or simulated progress.
5. Report atomic findings: route/state | actual observation | expected behavior | impact | severity | evidence | fix | retest. Fix blocking problems first; run targeted and broad regression. Use JEA to compare remaining design alternatives, never to override broken behavior or accessibility requirements.

## Acceptance matrix
For each required screen, mark actual rendered review, functional task result, input method, layout adaptation, visual hierarchy, keyboard/focus and relevant accessibility checks. Use pass/fail/blocked/not-run. A screenshot or lint alone cannot establish a functional or accessible interface. Do not claim user-tested design without real users.

## Selected references

| Source | Use |
|---|---|
| [Affect UI](https://www.affectui.com/components) | AI product and SaaS component patterns; chat composition, status and meaningful feedback |
| [HorizonX](https://horizonx.so/) | Visual direction, kits, textures, shaders and mockups; premium content is inspiration only unless authorized |
| [Libraries.dev](https://libraries.dev/) | Candidate effects and UI libraries, including graphics and model-assisted components; inspect dependencies |
| [Bencho](https://bencho.dev/) | Interactive demos for charts, scrubbers, input and feedback; inspect behavior rather than copy |
| [beUI](https://beui.dev/) | Animated React and React Native components; filter to appropriate application UI |
| [Arc UI](https://uiarc.dev/) | React components, blocks, charts, application screens; inspect individual free/paid terms and CSS-module integration |
| [Kobra Systems](https://kobra.systems/) | Motion-enabled React primitives, data display, command menus and agent control surfaces |
| [Transitions.dev](https://transitions.dev/) | State transitions, interaction timing and motion craft |
| [Mobbin websites](https://mobbin.com/discover/sites/latest) | Web product layouts, screen hierarchy and real task flows; look only at authorized visible references |
| [Mobbin iOS](https://mobbin.com/discover/apps/ios/latest) | Mobile navigation, onboarding, forms and state transitions; adapt platform principles, not exact screens |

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
