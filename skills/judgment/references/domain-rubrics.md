# Domain rubric construction

Adapt the default rubric to the user's actual task before computing its digest. Treat use-case-specific mandatory requirements as gates, not bonus points. Scores use 0 broken, 1 major gaps, 2 partial, 3 meets, 4 exceeds in a relevant measurable way. For each question write concrete anchors and acceptable evidence into the rubric.

| Domain | Atomic questions | Evidence |
|---|---|---|
| Code and backend | Does the implementation satisfy each stated behavior? Are errors handled and ownership enforced? Are tests capable of detecting the relevant defect? Is code comprehensible and appropriately scoped? | exact diff/callers; compiler, contract and negative tests; isolated fixtures; review |
| UI/UX | Can a user complete the primary journey? Is the hierarchy legible at target viewport? Do states and navigation behave as specified? Are accessibility and motion requirements met? Is the design visually coherent and original? | rendered wide/narrow screenshots, real interactions, keyboard/focus and contrast checks, reference matrix |
| Games | Is the core loop playable and comprehensible? Do rules produce valid progression? Does progress survive restart? Are input, failure/retry and performance adequate on representative devices? Is the visual direction cohesive? | replay/solver, playable build, save test, interaction/video/frame profile, playtest |
| 3D/graphics | Does silhouette/material suit the goal? Do exported assets preserve scale, normals and textures? Is renderer quality/performance within target budget? | actual render, reimport, shader/build diagnostics, measured frame results |
| Architecture | Are interfaces/ownership explicit? Are failure boundaries handled? Does design fit actual limits with acceptable complexity? Is migration/reversal understood? | ADR, diagrams and actual code/test contracts, measured constraints where available |
| Research | Do sources support claims at exact version? Are alternatives comparable and limitations disclosed? Is recommendation tied to constraints? | primary documentation/source paths, observed experiments, exact dates/revisions |

Split any compound row into independently assessable criteria when consequential. Mark unavailable evidence as abstention instead of scoring imagined behavior. For subjective design preferences, prefer blinded comparative review against the stated art direction, rather than universal claims that a particular aesthetic is superior. 
