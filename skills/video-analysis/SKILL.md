---
name: video-analysis
description: Inspect authorized video recordings with real timestamped visual evidence, frame sampling, scene detection and transcripts; summarize content, compare takes and verify render quality.
---

# video-analysis

For substantial production, load the full playbook and task-relevant sources. For limited context use one stage at a time; inspect evidence rather than relying on memory.

1. Verify source access and permission, metadata and target questions. Use local files by default; don't bypass access controls or upload private media.
2. Use actual video/vision capability if available; otherwise extract representative timestamped frames with FFmpeg, retaining presentation timestamps and coverage notes.
3. Sample boundaries and scene changes plus requested intervals; inspect chronological batches, add denser frames around uncertain events. If using real agents, pass disjoint bounded time ranges.
4. Align transcript/audio evidence separately, distinguish observed visual facts, spoken claims and inferences. Do not infer unsampled events, actual identities or precise timings from generic thumbnails.
5. Deliver timestamped findings with source, sampling limitations, confidence and unverified intervals. For QC, inspect final candidate at cuts, motion and audio in addition to structural validation.

## Resources
- [Quick guide](references/guide.md)
- [Execution playbook](references/implementation.md)
- [Source library](references/sources.md)


## Completion
Deliver the requested artifact or explicitly identify missing capabilities, unrun checks and work still pending. Do not claim a generated, watched or rendered video without actual evidence.
