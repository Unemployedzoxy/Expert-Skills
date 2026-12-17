# ios: comprehensive execution playbook

## Decision and implementation

Inspect deployment target, package resolution, Xcode and signing constraints. Model identity and state ownership using the existing SwiftUI/UIKit approach; use actor isolation for shared state and cancellation for view-bound tasks. Persist durable data through existing storage; test schema changes and background/resume. Use design conventions for navigation, sheets, Dynamic Type, VoiceOver, safe areas, multitasking and system gestures. For device capabilities handle unsupported hardware and permission denial. Run available build, unit and UI tests; distinguish simulator from physical device behavior; never claim signing or store readiness without evidence.

## Execution notes

Use task cancellation for view work and avoid data races across actor isolation. Test VoiceOver labels, accessibility size, and deep links. Use dependency injection for persistence and network behavior; never include signing credentials.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.
