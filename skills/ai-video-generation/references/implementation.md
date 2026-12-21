# AI shot generation playbook

## Model routing
Choose text-to-video for exploratory scenes; image-to-video when asset continuity and initial composition matter; first/last frame or video conditioning only when supported and appropriate. Local diffusion/video pipelines require compatible runtime, GPU memory, disk, model weights and licenses. For low-resource devices use short/lower-resolution previews, sequential jobs and programmatic motion/2D animation where practical. External providers are optional, not installed or paid automatically. Verify current API/model duration, accepted reference formats, fps, aspect, output type, pricing and safety terms against official docs. Never expose tokens, upload private footage or imply consent from possession of a recording.

## Shot packet
Write shot ID, asset IDs/revisions, intent, start/end poses, one primary subject action, secondary environmental action, camera/framing, light/color, temporal rhythm, background and composition, audio instructions only if supported, and unacceptable artifacts. Specify text overlays separately for exact typography. Include only supported negative prompts/seed/reference arguments. Prompt length, order and controls vary by model. Use actual documented parameter names instead of invented universal flags.

## Test and iterate
Produce representative stills or low-cost previews first. Review identity, scale, scene geometry, contact/sliding, object permanence, direction, exposure, text, temporal flicker and cut compatibility. Watch transitions and the full short take. Categorize issue as asset, motion, composition, timing, render or tool limitation; change one variable and retest. Limit attempts by actual budget, avoid automatic paid retries. Prefer an alternate achievable shot if repeated results fail, with continuity checked.

## Output and safety
Record shot ID, take/revision, source reference IDs, model/version, input parameters, actual output path, duration, resolution, status, reason, and required disclosure. Preserve original references and accepted takes. If the user requests a specific copyrighted character or proprietary artwork, offer original creative alternatives; no impersonation, deceptive endorsements or unlabeled synthetic representation of real events. Do not import or redistribute third-party model weights/assets merely because a repository links them.

## Integration
Conform accepted clips to the master's frame grid and color space with explicit decisions. Avoid repeated generation for simple edits that can be solved with compositing, trim or motion graphics. Pass accepted clip plus observed defect notes and metadata to video-editing. Render exact captions/graphics in motion-graphics instead of trusting generated letters.

## Scenario acceptance check

Use this as a reusable example, adapting the fixture and thresholds to the actual project.

| Field | Record |
|---|---|
| Scenario | Generated subject changes clothing mid-shot |
| Action | Compare frame triplets and cut boundary against authorized asset packet |
| Acceptance evidence | Reject disrupted take; chosen clip settings and visual evidence retained |
| Negative control | Use a synthetic reject take with a changed wardrobe field or visible discontinuity; the rubric review must flag the mismatch with actual frame evidence. |
| Handoff | Requirement ID, target version, source and exact section, candidate ID, commands or observation method, raw evidence, pass/fail/not-run and remaining risks. |

For substantial work use the task contract and MCA/AURA/JEA roles as available. An objective failure stays open even if a semantic review is favorable. For creative work, use the negative control only where an objective oracle exists; otherwise record a rubric criterion, direct observation, and uncertainty. A documented scenario is a test design, not evidence that an actual implementation has passed.
