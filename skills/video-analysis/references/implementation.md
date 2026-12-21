# Analysis playbook

## Scope and source
Confirm permitted local input, question, duration and available viewing tools. Do not access private recordings beyond authorized scope; no scraping/download bypasses. Separate broad summary from frame-exact verification. Work in a temporary directory with bounded storage, never delete original media.

## Sampling
Read ffprobe stream metadata and timestamps. For short clips inspect all relevant moments and continuous playback if possible. For long clips use a coarse interval grid plus scene detection, then densify around events, cuts and uncertain frames. Avoid presenting sampled frames as exhaustive footage. Store timestamp with each frame, determined by actual PTS or a deliberate fixed sampling grid; document precision and VFR caveats. A contact sheet helps triage but may hide details. Inspect original-sized excerpts for text and subtle defects.

## Multimodal synthesis
Pair visual observations, audio and aligned transcript on a common timebase. Mark spoken claims as claims, not independently verified facts. Note what is visible versus inferred. If words or audio are unavailable, do not invent them. Avoid identification or sensitive inference from imagery; keep summaries relevant. Use authorized native vision/video tools when available. Local models with no vision may process transcript and metadata only; mark visual analysis blocked.

## Context control
For long footage chunk by time range, optionally delegate only with actual authorized vision workers. Include file/time range, requested fields, frame timestamp mapping, coverage and task question. Each worker returns observation, evidence timestamp, certainty and unresolved points. Deduplicate overlap and inspect conflicting evidence; no fake independence or assumed context savings. Sequential processing is equivalent in scope but not independence.

## Render review
For generated or edited video check identity and continuity, transitions, motion artifacts, missing/blank frames, text legibility, audio sync and unexpected cuts. Compare candidate revisions against frozen criteria. Report timestamps and evidence with suggested repairs; use JEA for subjective criteria and MCA for measurable gates. If scene sampling misses rapid motion, watch actual continuous segment before claiming it passed.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | Single sampled image misses a short event |
| Action | Identify sparse intervals and target dense sampling at event region |
| Acceptance evidence | Only observed intervals support claims; unresolved gaps explicitly listed |
| Negative control | Use a known short event absent from sparse sampled frames; the coverage report must label the interval unobserved, not infer the event was absent. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
