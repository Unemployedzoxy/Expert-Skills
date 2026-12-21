# Audio and caption delivery

## Audio evidence and privacy
Inspect audio stream layout, channels, language, duration, start offsets and source permission. Work with authorized audio only. Prefer local ASR for private material. Verify Python/runtime, accelerator, free disk and model dependencies; use an isolated environment if installation is authorized. WhisperX combines transcription and alignment; optional diarization estimates speaker turns, not real identity. Check current versions and model terms, and lower batch size/choose supported CPU compute type when resources are limited. If no alignment model for language/words, keep segment-level timing and label uncertainty; do not fabricate word-level data.

## Transcript and captions
Preserve raw segments, language, timing source, optional speaker tag, confidence/uncertainty, corrections and edit mapping. Listen to difficult words, proper names and numbers; do not silently turn unintelligible audio into exact quotes. Use readable semantic phrase grouping, enough display time, short lines, appropriate punctuation and non-speech cues when meaning depends on them. Avoid excessive animation; offer plain sidecar even with styled burned-in captions. Use speech alignment for active-word effects, and verify exact frame rounding. For multilingual output test glyph shaping, line breaks and script directions using licensed fonts.

## Retiming
For cuts/silence removal, map source intervals to output intervals, split or remove cues that cross deleted sections, preserve word boundaries, and re-align ambiguous cues. Keep monotonically ordered start/end times; overlapping speakers may need separate captions or a documented overlap policy. Check first/last cue against actual audio and rendered duration. Use SRT for broad interoperability, WebVTT where required, ASS or compositing for styled render; validate format and media player behavior.

## Sound post
Separate dialogue, music, ambience, SFX and original audio stems when feasible. Use original or appropriately licensed sounds; no imitation of real people's voices without appropriate consent. Set narration intelligibility first, automate music ducking where useful, preserve intentional ambience, avoid abrupt joins or pumping. Measure loudness and true peak against target delivery specification; inspect clipping, channels, sync and silence. Avoid universal LUFS numbers for every platform; verify current requirements. Listen through actual export and compare with source.

## Handoff
Return transcript, sidecar(s), optional styled render, source/edit timestamp mapping and audio mix settings. Note model/tool versions, accuracy limits, diarization limitations and manually corrected sections. If the project has no audio, report that as an observed fact.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | Caption drift increases across a clip |
| Action | Compare three anchors and remap slope/offset only if justified |
| Acceptance evidence | Monotonic cues, sync within declared tolerance at start/mid/end |
| Negative control | Delay successive synthetic cues beyond tolerance; the start/middle/end anchor checks must identify drift rather than accept a global offset. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
