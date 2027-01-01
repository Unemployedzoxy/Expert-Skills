# HyperFrames production and review

Choose by deliverable. Use HyperFrames for editable HTML scenes, kinetic type and browser-based walkthroughs. Keep Remotion for React components and prop-driven batches, Blender for modeled scenes and FFmpeg for cuts, conform and delivery. Preserve an existing working renderer unless migration solves a specific problem.

1. Record the aspect ratio, pixel dimensions, rational fps, frame budget, sound requirements and review criteria in SPEC.md. For an original narrative compare distinct openings, pacing and endings. Select one using audience needs and the available assets. For a small edit preserve unaffected shots.
2. Inventory real product screens, footage and licensed fonts. Inspect source dimensions and timing. Stage local assets under assets/ and record provenance, edits and shot IDs. Confirm each appears in the rendered frames. Flag absent media before designing shots around it.
3. Build index.html with a root carrying data-composition-id, data-width, data-height and data-duration in seconds. Give each timed clip a stable unique id, class="clip", data-start, data-duration and data-track-index. Use z-index for stacking. End poses must appear before the exclusive end frame. Keep nested scenes in scoped templates under compositions/.
4. Build a paused timeline per composition. After adding tweens register it with window.__timelines[compositionId] = tl. Animate children inside clips. Avoid timers, random values without seeds, runtime network requests and competing CSS transforms. Time video elements directly, with muted or data-has-audio="true". Give each audio element its own id. Keep key text inside the central 80% and inspect actual crops.

## Local checks

Use a trusted installed CLI and project. Inspect dependencies before opening HTML. No automatic installations, uploads, feedback or preference writes. Set HYPERFRAMES_NO_TELEMETRY=1 and DO_NOT_TRACK=1 in the process environment before CLI use. For example in PowerShell run `$env:HYPERFRAMES_NO_TELEMETRY='1'` and `$env:DO_NOT_TRACK='1'`. Confirm with `hyperframes telemetry status`. Stop CLI use if disabled status cannot be confirmed.

From the project directory, substitute the actual skill path, frame rate, audio expectation and a fresh output path. Use Python 3. The helper reads literal HTML without running scripts. It checks the first root and explicit timed clips, skips templates and cannot validate dynamic markup or timeline behavior. Use the native checker for those cases.

```sh
hyperframes doctor --json
hyperframes timeline --json
python /path/to/skill/scripts/hyperframes_check.py index.html
hyperframes check --json
hyperframes snapshot --review
```

Resolve errors and review warnings. Inspect the opening, cuts on both sides, text holds, last visible frame and any changed scenes. Record timestamps and fixes in REVIEW.md. For preview-only requests stop here. For a requested export, check local renderer options against the installed version and render the reviewed revision.

```sh
hyperframes render --fps 30 --output master-r1.mp4
python /path/to/skill/scripts/hyperframes_check.py index.html --output master-r1.mp4 --fps 30 --audio no
```

The output check uses ffprobe on a local constant-frame-rate master with stream duration metadata. Compare dimensions and duration to the brief independently. Review actual playback for black or frozen frames, sync, legibility, missing layers and clipping. Recheck after any FFmpeg finishing pass. Report the exact file, revision, checks and remaining gaps. If tooling is missing, distinguish editable source, preview and verified export.

Based on the [HyperFrames authoring contract](https://github.com/heygen-com/hyperframes/blob/ef0547fe2781e0638bcbc7d31df343ffc00ed5cf/skills/hyperframes/SKILL.md) and [privacy controls](https://hyperframes.heygen.com/privacy).
