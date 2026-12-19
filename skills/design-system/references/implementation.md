# Design-system engineering playbook

## Existing architecture
Read package and lockfiles, project styling conventions, actual design system and installed versions. Shadcn source is project code; preserve user edits and primitive contracts. Radix and Base UI expose different composition APIs; do not mix conventions. Tailwind v3 and v4 use distinct configuration conventions, so verify version rather than migrating arbitrarily. In native projects use supported native primitives and units.

## Discovery and safe integration
Check project-owned registry and already installed components; then official docs, then vetted community catalogs. Query by concrete component need. Use installed version's CLI help; newer shadcn versions document info, search, view, and add preview flags. For example, only in an existing authorized shadcn project with compatible CLI, inspect a configured public registry using search with a concrete keyword, view an exact item and inspect add preview/diff where supported. Do not run a package from an unknown source, blindly initialize registries or use overwrite flags. Search can auto-register namespace entries in newer releases, so use a disposable checkout if a read-only request. Review generated code, transitive dependencies, licenses, CSS, network calls and paths. A public demo does not grant paid code access.

## Token and component architecture
Start with semantic roles: foreground/background, surface, muted text, actionable accent, border, focus and status. Define contrast in all required themes. Compose role-based typography, spacing, control density, radius and elevation. Use variants for meaningful differences (size/state/intent), not dozens of one-off classes. Keep the component's accessibility contract, event semantics, focus, labels and supported refs. For stock primitives use the project's conventions; do not mandate data-slot or a specific class utility when irrelevant. Theme tokens may differ in native apps; preserve platform appearance and scaling.

## State and motion
Record normal, hover (if relevant), pressed, focus, disabled, loading, success/error, empty and long-label states. Specify transitions as trigger → state → property → duration/easing → interruption → fallback. Prefer targeted opacity/transform where suitable, avoid widespread layout thrash and unnecessary motion; keyboard and reduced-motion paths remain functional. Measure frame timing on representative hardware before claiming smoothness. Visual effects, sound and haptics are optional, never necessary to understand or complete a task.

## Example
For an editable list: reuse the existing list and dialog primitives, choose a token-based row density, add one accessible edit control and show pending/success/failure. Inspect narrow and wide screenshots and exercise keyboard, screen reader labels, long translated strings and repeated updates. Evaluate a community component only if it provides meaningful needed functionality.
