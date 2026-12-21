# Motion graphics playbook

## Choose renderer
FFmpeg filters for straightforward overlays, subtitle burn-in, simple transforms; Remotion/React for reusable frame-driven layouts, data visualizations, animation and graphics over footage; browser/HTML render pipelines only with an actual deterministic capture/render setup; Blender for 3D camera/lighting or procedural animation. Verify installed Node/browser/renderer and dependencies before generating code. Remotion has its own license terms; check current official licensing, do not buy or provision anything automatically.

## Measured timeline
Probe source and actual audio. Convert source timestamp cues into a fixed master frame grid with a documented rounding rule, account for trimmed material and VFR conversion. Use half-open frame intervals, avoid gaps and overlap in base picture; transition/overlay layers are intentional. Word captions and beats derive from aligned audio, not synthetic text timings. Use complete asset paths and versioned JSON props; avoid time-dependent URLs.

## Composition
Define composition ID, width/height/fps/durationInFrames and validated props. Use the installed Remotion package documentation for Composition, Sequence, frame hooks, interpolation, spring, audio/video components, asset loading, and waiting for fonts/media. Animation is a function of frame, not wall clock: deterministic seeds, stable layout, namespaced styles. Compute animation boundaries from frame and clamp values. Make transitions meaningful, preserve text legibility and safe areas for each aspect. Check keyboard/reduced motion if an interactive player is also delivered. Use accurate charts rather than decorative data.

## Render
Preview keyframes, motion and actual audio. Render a short interval to catch missing fonts/black frames, expensive effects, alpha issues, clipping and async hangs. Use local assets where possible and correct render flags for installed version; wait for font/image loading and fail explicitly on error. For transparent overlays choose a compatible codec/pixel format and composite test it over actual footage. Conform color space purposely, especially SDR on HDR media. Keep separate master and platform exports.

## Review
Check all scene boundaries, first/last frames, caption sync, audio tracks, frame count and duration with probe/decode. Watch actual export; preview alone is not proof of final render. Record user-visible visual judgments separately from technical checks in JEA.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | Text should appear at narration beat |
| Action | Convert timestamps to frame indices; inspect boundary frames |
| Acceptance evidence | Text absent before entry, visible during required span and synchronized after export |
| Negative control | Shift a required overlay one frame beyond its declared entry boundary; boundary frame inspection must detect it. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
