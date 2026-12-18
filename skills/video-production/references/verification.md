# Verify actual media

From the installed skill directory (or use absolute script paths), with Python 3.9+ and FFmpeg/ffprobe available:

```sh
python scripts/validate_production.py references/production.example.json
python scripts/verify_media.py "master.mp4" --width 1920 --height 1080 --fps 24/1 --duration 5 --require-audio
```

The first command checks structure only; example assets are placeholders, not actual files. The second requires a trusted local video and reads media metadata, decodes the primary picture and audio to a null output, and compares specified criteria. No network protocols beyond local file/pipe are permitted; still use only trusted media because formats may reference other local files. Timeout bounds each command. Expected width/height are encoded dimensions, fps is average fps and duration is container duration; check display rotation, actual frame PTS/CFR, exact frame count and individual stream lengths separately where required. A passing result does not establish visual/audio quality or sync.

For acceptance, play the whole short candidate and all important edit boundaries in longer work. Inspect subtitles and actual word timing, visible audio sync, crop/aspect, color, missing/black frames, character/prop continuity, facts, text and intelligibility. Apply target-specific accessibility, loudness and codec checks separately. Record exact candidate identity, command and observed result. Never claim these manual checks ran if only the script ran.
