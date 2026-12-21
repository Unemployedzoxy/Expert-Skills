# Specialist depth review — 2026-12-21

Scope: the 38 skills whose previous source files contained 13 or fewer distinct URLs. This is a maintenance selection criterion, not runtime priority. All 52 skills are selected by relevance, dependencies and risk.

Each upgraded entrypoint contains a domain execution recipe; the implementation reference contains a concrete scenario, action, acceptance evidence, negative control and handoff; the source reference adds routes retrieved in this review. Existing research boundaries, frontmatter and core instructions were retained. Current source links are discovery leads; validate exact version and rights when implementing. URL counts are per skill, and repeated links across skills are counted once per skill.

| Skill | Previous URL count | Current URL count | Scenario |
|---|---:|---:|---|
| expert-bootstrap | 13 | 17 | Only global skills exist and host has no delegate API |
| delivery-planning | 8 | 12 | DB migration and API both edit schema.ts |
| test-first | 8 | 12 | Clock-dependent regression sometimes passes |
| architecture | 9 | 14 | Split order domain from a deployment-heavy monolith |
| database | 12 | 16 | Add required field to populated table with old app running |
| flutter | 13 | 18 | Navigate away during async fetch; rotate or suspend app |
| game-design | 9 | 13 | 1,000 generated puzzle stages |
| mobile-game | 13 | 18 | Force close while completing a level |
| roblox | 13 | 18 | Duplicate synthetic remote request with persisted reward |
| unity | 11 | 15 | Enter and exit gameplay scene repeatedly |
| godot | 9 | 14 | Replace scene during deferred signal callback |
| unreal | 8 | 13 | Two local clients interact with one persistent object |
| web-game | 11 | 16 | Hide a tab for 60 seconds and restore |
| blender-3d | 11 | 14 | Export mesh with mirrored transform and texture |
| ai-ml | 13 | 18 | RAG answers unsupported question with confident citation |
| local-llm | 11 | 17 | 6 GB VRAM model OOM at long context |
| systems | 13 | 18 | Low-memory desktop service retains memory each cycle |
| devops | 13 | 17 | Canary fails after schema expansion |
| qa | 12 | 17 | User completes an offline edit then reconnects |
| code-review | 9 | 13 | Migration looks safe on a fresh database only |
| security | 11 | 15 | User A can access synthetic User B record |
| verification | 9 | 14 | Test passes because no legal states generated |
| adversarial-testing | 10 | 16 | Random failure reproduces only every few runs |
| debugging | 9 | 13 | Crash occurs after long async workload |
| performance | 10 | 15 | p99 increases but average improves |
| embedded | 12 | 16 | Simulated sensor disconnected then reconnects |
| data-engineering | 12 | 17 | Duplicate events plus restart between sink and checkpoint |
| judgment | 8 | 14 | A/B preference reverses when swapped |
| technical-writing | 8 | 13 | Global installation instructions use project-only update |
| video-production | 9 | 14 | Two shots disagree on prop placement |
| film-direction | 8 | 12 | Scene reveals important object without insert |
| ai-video-generation | 12 | 16 | Generated subject changes clothing mid-shot |
| video-editing | 10 | 15 | VFR clip with audio offset must trim correctly |
| motion-graphics | 10 | 14 | Text should appear at narration beat |
| video-analysis | 7 | 12 | Single sampled image misses a short event |
| audio-captions | 10 | 14 | Caption drift increases across a clip |
| ux-research | 7 | 12 | Two products use conflicting onboarding flows |
| ui-audit | 12 | 17 | Desktop layout passes but keyboard/mobile reflow fails |

Total across all skills: 1009 per-skill source links, 759 distinct URL strings. A qualitative before/after review used 38 representative task scenarios and checked the candidate instructions against concrete artifacts, test oracles and missing-tool handling. Independent reviewers found the baseline plans generally competent; the upgraded procedures improve explicit evidence and failure-case guidance. The reviewers identified generic negative controls, which were replaced with domain-specific fixtures. Actual application builds, media renders and cross-model performance were not tested in this review.

An actual model-evaluation benchmark across local and hosted models is still required before claiming improved one-shot performance or equivalent capabilities. The scenarios define acceptance checks suitable for actual task runs; they do not establish model quality by themselves.
