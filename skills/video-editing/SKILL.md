---
name: video-editing
description: Edit, cut, join, reframe, convert, overlay, mix, optimize and export local video/audio with FFmpeg and measurable output checks; preserve original media.
---

# video-editing

For substantial production, load the full playbook and task-relevant sources. For limited context use one stage at a time; inspect evidence rather than relying on memory.

1. Inspect media with ffprobe; identify target format, time ranges, actual source streams and color/timing properties.
2. Plan edit operations and output filenames; preserve source footage. Choose stream copy only when compatible and not requiring exact decoded changes.
3. Use version-matched FFmpeg commands, explicit stream mapping and safe arguments. Test small previews, then render.
4. Review actual picture and audio, timeline, captions and delivery specifications. Decode/check output and compare duration, dimensions, fps and streams.
5. Deliver non-destructive output plus reusable commands/project record. Do not claim visual quality from metadata alone.

## Resources
- [Quick guide](references/guide.md)
- [Execution playbook](references/implementation.md)
- [Source library](references/sources.md)


## Completion
Deliver the requested artifact or explicitly identify missing capabilities, unrun checks and work still pending. Do not claim a generated, watched or rendered video without actual evidence.
