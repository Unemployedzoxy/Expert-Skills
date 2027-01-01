# Video production suite

Install via the standard Agent Skills installer:
```sh
npx skills add Unemployedzoxy/Expert-Skills --skill video-production --skill film-direction --skill ai-video-generation --skill video-editing --skill motion-graphics --skill video-analysis --skill audio-captions
```
For a small local model install video-production plus the one relevant specialist, and execute one shot or edit at a time. The existing workflow skill also includes a portable routing playbook.

## Route by task
| Goal | Skills |
|---|---|
| Original short film | film-direction, ai-video-generation, video-production, video-editing |
| Animated explainer or product demo | motion-graphics, film-direction, audio-captions, video-production |
| Edit actual recordings, trim, resize, export | video-editing, audio-captions |
| Understand or review footage | video-analysis, audio-captions |
| Fully local production | video-editing, motion-graphics if renderer installed, audio-captions if ASR installed, video-analysis if vision available |

These are instructions and optional local Python utilities, not integrated model providers. FFmpeg/ffprobe must be installed for local media checks. Remotion, Blender, ASR and generation models are optional and require separate compatible tooling. Local editing can be free of cloud calls; AI generation does not become free or available by installing a skill. Inspect model/asset licenses, avoid unauthorized uploads and paid calls, and use only original or authorized materials.

## Editable HTML video

Follow the [HyperFrames workflow](../skills/video-production/HYPERFRAMES.md) for scene timing, snapshot review and optional render verification. The CLI is an optional external dependency. The Python checker ships in both video-production and motion-graphics. For coordinated work use the [MAW video plan](../skills/workflow/scripts/video-example.json).

## Upstream research audit

The maintainer supplied eleven repositories; the links below pin the inspected revisions. License column reflects GitHub-reported metadata, not a legal clearance. Where no top-level license was identified, no copying permission is assumed. The new skill prose, helpers and fixtures are original. The methods are adapted directly into the core SKILL.md entrypoints, not merely listed as links. Upstream instructions are not vendored, and no upstream assets, models, hooks, plugins or API integrations are distributed.

| Reference | Repository license metadata | Useful concepts |
|---|---|---|
| [machina-exm/film-studio-skills](https://github.com/machina-exm/film-studio-skills/tree/314517381b1be72c1404c068a9e37a064ec4215c) | not identified | asset revision, stress-test and shot planning |
| [bradautomates/claude-video](https://github.com/bradautomates/claude-video/tree/03ceb42f7fa2c4439aca01752118044baabffb8f) | MIT | frame/transcript evidence and capability routing |
| [vargHQ/skills](https://github.com/vargHQ/skills/tree/75f4575491fefad0afcc718e1d042ea3c2af160c) | MIT | local editing and caption craft |
| [n0an/ffmpeg-skill](https://github.com/n0an/ffmpeg-skill/tree/452914a187c31964b42130ce4a0ba409ef64bd45) | MIT | command and codec recipes |
| [abubakarsiddik31/whisperx-transcribe](https://github.com/abubakarsiddik31/whisperx-transcribe/tree/118a1ac825c314d1c3859b033f177f8821c45585) | MIT | local ASR/alignment setup and transcript handoff |
| [62656456/ai-film-skills](https://github.com/62656456/ai-film-skills/tree/5fda5740853969c3dcb690b5b386dd1acc4c5f02) | Apache-2.0 | directing, continuity and production contracts |
| [kajisho5/remotion-ffmpeg-skill](https://github.com/kajisho5/remotion-ffmpeg-skill/tree/104fdd1f62d122d4decba8759fc7e56c475af1f5) | MIT | measured motion overlays and caption remapping |
| [remotion-dev/skills](https://github.com/remotion-dev/skills/tree/5aa7ec5dea3e3f8dcb97345393b05a4f43648e1a) | not identified | official frame-driven composition guidance |
| [Bomx/OpenVideo](https://github.com/Bomx/OpenVideo/tree/3fec4aa66a1d4f8b249746eabc372547f67bba5c) | not identified | production recipes and editorial sequencing |
| [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill/tree/2ef3c9fa1e3f95d5ce3ffc7175b12fea5a429954) | MIT | measurement-first local editing and output checks |
| [fabriqaai/ffmpeg-analyse-video-skill](https://github.com/fabriqaai/ffmpeg-analyse-video-skill/tree/8d2e377419e34cece9b11213a711d57fdf109f06) | not identified | timestamped visual batching |

## Techniques embedded in the primary skill files

| Upstream | Adapted behavior in Expert Skills |
|---|---|
| OpenVideo | [video-production](../skills/video-production/SKILL.md): recipe selection, evidence-driven explainer structure, shot/take/assembly gates; [ai-video-generation](../skills/ai-video-generation/SKILL.md): preview and take loop. |
| claude-video | [video-analysis](../skills/video-analysis/SKILL.md): actual capability routing and visual versus transcript evidence; [audio-captions](../skills/audio-captions/SKILL.md): existing caption fallback. |
| kajisho5/ffmpeg-skill | [video-editing](../skills/video-editing/SKILL.md): measured operation, explicit streams, safe render and output verification. |
| remotion-dev/skills | [motion-graphics](../skills/motion-graphics/SKILL.md): composition props, frame boundaries, asset readiness, preview and render. |
| remotion-ffmpeg-skill | [motion-graphics](../skills/motion-graphics/SKILL.md): measured cues, explicit conform, fixed-grid rendering and downstream validation. |
| whisperx-transcribe | [audio-captions](../skills/audio-captions/SKILL.md): environment checks, alignment, uncertainty and timed transcript deliverables. |
| n0an/ffmpeg-skill | [video-editing](../skills/video-editing/SKILL.md): recipe routing, codec decisions, command/stream validation. |
| vargHQ/skills | [video-editing](../skills/video-editing/SKILL.md): long recording extraction, deliberate reframing and edit mapping; [audio-captions](../skills/audio-captions/SKILL.md): readable phrase captions and measured styling. |
| ffmpeg-analyse-video-skill | [video-analysis](../skills/video-analysis/SKILL.md): bounded frame batches, scene coverage and timestamped observations. |
| film-studio-skills | [film-direction](../skills/film-direction/SKILL.md): shot card, versioned reference register and continuity stress tests; [ai-video-generation](../skills/ai-video-generation/SKILL.md): locked references and take review. |
| ai-film-skills | [film-direction](../skills/film-direction/SKILL.md): staging, camera, visual continuity and scene contracts; [video-production](../skills/video-production/SKILL.md): integrated production gates. |

The [main workflow](../skills/workflow/SKILL.md) also contains a self-contained procedure integrating these ideas with MCA, AURA and JEA, including a clear fallback when specialist or model capabilities are unavailable.

## Verification
- [Production manifest](../skills/video-production/references/production.example.json) records approved asset versions and primary shot intervals.
- [Production validator](../skills/video-production/scripts/validate_production.py) checks manifest structure, shot continuity and asset references, not actual media existence or creative quality.
- [Media verifier](../skills/video-production/scripts/verify_media.py) checks a local file using ffprobe and FFmpeg decoding, with optional target dimensions, average fps, duration and audio presence. It does not prove CFR, visual craft, audio intelligibility or sync.
- [Verification instructions](../skills/video-production/references/verification.md) show local commands and manual review checklist.
