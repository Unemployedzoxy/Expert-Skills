# Video production: end-to-end delivery

## Route the task
- Existing footage, cuts, subtitles or conversion: video-editing; use audio-captions for speech and video-analysis for evidence.
- Original fiction, story, educational demo or animation: film-direction, then choose actual generation, local animation or mixed footage. Use ai-video-generation only if an appropriate model/tool is available.
- Animated typography, app demo, graphs or reusable compositions: motion-graphics; prefer programmatic render when exact text and repeatability matter.
- Understand an existing clip: video-analysis, audio-captions if speech is relevant. A transcript does not establish visuals.

## Production phases and artifacts
1. Scope: audience, message, deliverable, intended runtime, aspect ratio, frame rate, resolution, language, accessibility, source rights, budget limits and allowed tools. Check local disk/CPU/GPU and installed binaries. Use explicit commands only when supported. A user request for editing does not authorize uploads, paid generation or publishing.
2. Design: treatment, beat sheet, video/audio script, shot list, visual references, continuity asset register and timeline plan. Choose one visual direction, use distinct original design choices, avoid excessive decorative transitions. Confirm claimed facts against actual sources.
3. Validate: lock only tested assets; plan integer timeline frames and rational fps. Define required media checks, caption sync and creative rubric up front. Test a short preview before costly generations. If a specific missing capability blocks execution, offer local slides, animated graphics or a transparent prompt/shot package rather than simulated generated footage.
4. Produce: record takes by shot ID: source, reference versions, generation tool/model, actual settings, cost when known, artifact and disposition. Do not overwrite source. Use small batches, bounded retries, and review consistency before proceeding.
5. Assemble: align narration and cuts, preserve pacing, use clear transitions, avoid mixing incompatible frame/color spaces silently. Keep project files, editable timeline, licensed assets and audio/caption sidecars. Use separate output versions.
6. Evaluate: inspect actual video and audio (beginning/middle/end and all edit boundaries; full playback for short films). Check duration, frame rate, dimensions, stream presence, decoding, audio sync, clipping, captions, safe zones, continuity and factual accuracy. JEA separately rates clarity, craft and continuity against actual observations; MCA handles technical requirements; AURA tests boundary conditions, failed frames and mismatched assets. Fix and re-render affected work; never waive mandatory failures with an aesthetic score.
7. Deliver: verified master plus requested variants; provenance and rights manifest, editable project and transcript/captions when appropriate. Report exact paths, actual checks, limitations, and disclose generated content where appropriate. No automatic posting.

## Local-only and small-model path
Use ffprobe -> a short shot plan -> one clip at a time -> FFmpeg assembly -> review frame samples -> verify actual output. Optional Remotion/Blender if already available. If no vision model, inspect with available viewer or request human review; metadata alone is not visual QC. No API key required for standard local editing; generated footage itself requires a suitable generator and may have cost, model terms and capability limits.

## Worker handoffs
A director owns shot order and continuity; a generator produces only assigned shots; an editor owns the master timeline; a sound/caption worker owns timed transcript/audio; verifier reads rendered candidate independently where available. Parallelize only disjoint outputs after contracts are frozen. If no delegation, run sequentially and label review accordingly. Use existing MCA/AURA/JEA records alongside the production manifest, not a competing approval system.

## Format contracts
Master shot intervals are half-open [start_frame, end_frame) with no gaps for the primary edited picture. Transitions/overlays are separate tracks or precomposed within those shots. Media timestamps from variable-frame-rate sources need explicit mapping to the master frame grid. Keep a source file path, trim start/end and edit operation records separately from generation prompts. Never derive speech timings from word counts.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | Two shots disagree on prop placement |
| Action | Check continuity fields and rough edit before final generation |
| Acceptance evidence | Continuity resolved or deliberate transition documented; output streams conform |
| Negative control | Swap a prop ID or shot metadata field in a synthetic continuity sheet; the manifest check must detect it, or record a rubric judgment backed by frames. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
