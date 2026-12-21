# Local media editing playbook

## Inspect
Use ffprobe JSON to read stream indexes, width/height, rotation/display matrix, codecs, pixel format, color primaries/transfer, sample aspect, duration, audio tracks, time bases and nominal/average frame rates. Average frame rate alone does not prove CFR. Inspect timestamps for timing-sensitive work. Determine edit and output contract before choosing flags.

## Select operation
- Remux / exact original stream preservation: stream copy if container and timing permit; keyframe constraints mean precise cuts need decoding/re-encoding.
- Frame-accurate edits: decode and trim; align audio and video starts; explicitly handle VFR, timestamp offsets, rotation, aspect, and sample rates.
- Concat: compatible streams may use concat demuxer; otherwise conform and use filter concat or edit timeline. Test audio/video lengths, transition duration, no dropped cut frame, and avoid unintended silence.
- Crop/reframe: choose subject-safe crop from actual shots; pad instead of losing important content when appropriate. Verify on motion and all relevant formats.
- Audio: distinguish destructive silence removal from pauses, music, ambience and word boundaries. Keep guard padding, inspect edited joins and retime captions. Use a measured loudness target from delivery spec; inspect true peak, clipping and meaningful speech-to-music balance. Preserve original stems.
- HDR/Log: inspect source metadata and actual colors; use explicit color transform/tone map as appropriate; do not silently assign SDR tags to HDR values.
- Captions: choose sidecar or rendered version, use verified fonts, escape paths/filter syntax correctly and test multilingual shaping. Keep an accessible plain sidecar.
- Encoding: determine container, compatible video/audio codecs, quality vs bitrate, resolution, sample format, color, seekability and device constraints. Hardware encoders depend on device/driver/build; test rather than assume. Prefer a high-quality intermediate when repeatedly compositing.

## Commands (local trusted inputs, no overwrite)
Probe: `ffprobe -v error -show_streams -show_format -of json "input.mp4"`
Simple example, H.264/AAC SDR output if source/target are SDR and encoder available:
`ffmpeg -n -i "input.mp4" -ss 2 -t 5 -map 0:v:0 -map 0:a:0? -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -c:a aac -movflags +faststart "cut.mp4"`
This is a starting recipe, not automatic suitability: inspect duration, color, source size and supported codecs; odd dimensions may require explicit scale/pad and HDR needs a deliberate conversion. Use argument arrays rather than shell interpolation for untrusted filenames; local authorized files only. Never overwrite originals or remove them on error.

## Finish
Decode final media, confirm streams, actual dimensions/fps/duration and playback target. Inspect opening/interior/ending and all edit boundaries, audio and caption sync. For clip variants test crop, safe zones and exact output specs from target platform's current docs. Preserve edit decisions and originals. A successful command exit is necessary, not sufficient.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | VFR clip with audio offset must trim correctly |
| Action | Probe PTS and audio; decode cut boundaries and validate muxed output |
| Acceptance evidence | Cut matches intended real timestamps; measured sync within declared tolerance |
| Negative control | Shift fixture audio beyond the declared sync tolerance; the measurement must fail before the corrected cut is accepted. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
