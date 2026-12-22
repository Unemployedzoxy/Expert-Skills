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
