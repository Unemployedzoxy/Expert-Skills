# UX, frontend and component research suite

## Choosing a source for each question

Choose sources by specialty. No website has automatic priority. Break the request into questions and consult only sources that can answer them. For each choice, state what you need to learn, why the source fits the platform and task, and which decision the evidence supports. Skip unrelated sites. When a user supplies a reference, inspect it for the requested qualities where accessible. Check exact examples, compatibility and permissions. If access is blocked, use an accessible equivalent and record the limitation. See [plan-first delivery](RESEARCH_FIRST.md).

Three standalone specialists add research, design system/component discovery and evidence-based audit. The main workflow, frontend, UI design, mobile, native platform, accessibility, QA and research entrypoints directly carry adapted procedures. The UI catalogs bundled with all visual specialists include the new reference families.

## Upstream methods and provenance

| Source | License metadata | Adapted methods |
|---|---|---|
| [wshobson/agents](https://github.com/wshobson/agents/tree/ec7a90c03fcb6a453bf79e14de611b23d04c1c53/plugins/frontend-mobile-development/skills) | MIT | Version-aware App Router, state ownership, design system and native architecture patterns. |
| [mattbx/shadcn-skills](https://github.com/mattbx/shadcn-skills/tree/5d0f4a801a36e7b5858e3d2936507524cfbbad1a) | MIT | Discover existing primitives before building; compare registry fit and audit token/composition drift after implementation. |
| [tommyjepsen/awesome-ux-skills](https://github.com/tommyjepsen/awesome-ux-skills/tree/4e5d0925e1a0d34894734611b225205aa10e5a2f) | No top-level license identified | Research method selection, journey mapping, measured design review, usability critique and responsible AI interaction patterns. Reference only; original procedures, no upstream files copied. |

## Public discovery sources

| Source | Useful investigation |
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

Public pages are not blanket reuse permission. Some offer both free and premium content; use only explicitly licensed/authorized items, and inspect actual source before any integration. Gallery observations are not implementation, accessibility, user-research or performance evidence. Mobbin discovery links were reachable as page shells on 2026-12-19; actual gallery entries were not inspected. Use accessible alternatives or supplied references when unavailable. Do not bypass paywalls, sign-in requirements or usage restrictions.

### Web design and motion examples

Use the question in the brief to choose an example. The rows have no ranking.

| Source | What to inspect |
|---|---|
| [Details](https://www.details.so/inspo) | Compare how similar sections use spacing and hierarchy to draw attention to the next action. |
| [MaxiBestOf](https://maxibestof.one/) | Compare typography and page rhythm across sites in the same category. |
| [Smooothy](https://smooothy.federic.ooo/) | Study slider drag, momentum and snapping. Test keyboard access and touch scrolling. |
| [Osmo](https://www.osmo.supply/) | Study interaction timing and page transitions. Check access and reuse terms for each resource. |
| [Annnimate](https://annnimate.com/) | Inspect GSAP patterns for React or Vue. Check lifecycle cleanup and reduced motion. |

Record the exact example, the decision it informed and how to test it. Treat previews as inspiration unless reuse rights are confirmed.

## Integrate with workflow

1. Define task, device, states and acceptance criteria; gather evidence or label assumptions.
2. Inspect user journeys, relevant platform conventions and implementation patterns. Record observed principles and make an original composition.
3. Select a component solution by functionality, rights, accessibility, dependencies and fit. Search project/official primitives first.
4. Build one real flow with semantic tokens, meaningful motion, state ownership and recovery. Test at actual target sizes and inspect rendered states.
5. Apply MCA functional/visual requirements, AURA interaction challenges and JEA evidence-backed craft assessment; record missing tests. Do not claim measured quality without actual renders or user testing.

## Install

```sh
npx skills add Unemployedzoxy/Expert-Skills --skill workflow --skill frontend --skill ui-design --skill ux-research --skill design-system --skill ui-audit --skill accessibility
```

For mobile select the appropriate native specialist. The reference list does not automatically install components or connect services.

- [UX research](../skills/ux-research/SKILL.md)
- [Design system](../skills/design-system/SKILL.md)
- [UI audit](../skills/ui-audit/SKILL.md)
- [Workflow](../skills/workflow/SKILL.md)

## First pass for website work

Treat “build a website” and “make it better” as requests for current design research and polished interaction by default. Do this on the first pass without waiting for the user to name JavaScript, a library, motion or a component. Apply within the requested scope. Preserve explicit constraints, approved designs and existing stacks. For research, planning or audit roles, hand off or evaluate the same criteria without taking over implementation.

1. **Plan the search.** Show the visitor goal, opening idea, main action, needed components and checks. Pair each unknown with a question and a type of site to inspect. This is the provisional plan for the whole task.
2. **Investigate at task time.** Search multiple relevant websites against those questions. After the initial content sketch and before choosing a layout, use available authorized web tools for separate searches on the product category, current visual directions and interaction techniques. Inspect at least three relevant live examples from distinct projects plus one implementation source when accessible. Seek recent work from the past six months, widen the window if necessary and include a contrasting approach. Follow links beyond search snippets and gallery indexes. If the results repeat one template, change the query or source type. No site has priority.
3. **Show what changed.** Refine the provisional plan and list the chosen ideas, sources and checks before implementation. In a compact research note before coding, give exact links, access dates, publication dates when known and a concrete observation per example. Distinguish behavior you tested from what an author described. Call something a trend only when independent examples support it. Name one idea to adapt and one to reject with reasons tied to this brief. If access is limited, identify the gap and use local evidence without claiming live research.
4. **Design the interaction.** Compare candidates inside the layout options. Invent alternatives around the actual content and the structural differences in the plan. Pick one distinctive interaction and supporting feedback for the main action. Record trigger, visible response, touch and keyboard equivalents and reduced-motion behavior. Avoid repeating the same effect across unrelated projects.
5. **Build and test it now.** On new interactive sites default to a loaded external `.js` module or the project's existing equivalent. A menu toggle alone does not satisfy a product experience. Connect the interaction to real content and state. For a carousel, test next, previous, direct selection and boundary behavior. Keep important content reachable without motion. Test the main action in a browser at desktop and phone widths, inspect focus, scroll, motion and load cost, then fix and retest weak spots before delivery. Report what ran and what remains unverified. Respect static-only, no-script and narrow maintenance requests.

### Taste Skill

[Leonxlnx / Taste Skill 2.6](https://github.com/leonxlnx/taste-skill/blob/bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb/skills/taste-skill/SKILL.md) informs art direction, interface writing and responsive critique. Use it when the design feels interchangeable or the primary action gets lost. Ask which asset or task deserves emphasis, what can be removed and where the mobile composition breaks. Judge the result against the brief. No fixed section count, style preset, external hook or script is required.

Adapted guidance, with the upstream notice below.

```text
MIT License

Copyright (c) 2026 Leonxlnx

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Design research

The [design research guide](../skills/workflow/references/design-research.md) uses a three-pass audit and one integrated report inspired by [hamelsmu/design-research at e4b1d22](https://github.com/hamelsmu/design-research/blob/e4b1d225945b691469d885c7a287cdbcc44dd55b/skills/design-research/SKILL.md). Expert-Skills supports selective research during builds, a full audit on request and sequential execution without Claude-specific browser tooling.
