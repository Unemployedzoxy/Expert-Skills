# Image generation implementation playbook

## 1. Convert the request into an image contract

Create a short contract before choosing a model:

- purpose, audience and distribution channel;
- subject, relationships, action and environment;
- composition, viewpoint, lens/perspective and crop;
- lighting, material, palette and medium;
- output dimensions, aspect ratio, format, alpha and color profile;
- elements that must remain exact;
- elements allowed to change;
- unacceptable artifacts and safety constraints;
- references, their rights and what each is allowed to influence;
- evaluation criteria and approval owner.

Classify each requirement as a hard gate, controlled preference or exploratory freedom. Exact text, diagrams, logos, UI and product geometry normally require deterministic post-production or compositing rather than pure generation.

## 2. Route by operation

| Need | Preferred starting route |
|---|---|
| New composition | Text-to-image with a small candidate set |
| Preserve most of an image | Inpainting with a tight feathered mask |
| Extend a canvas | Outpainting with perspective/light continuity checks |
| Restyle while preserving layout | Low/medium-strength img2img plus structure control |
| Preserve pose/depth/edges | ControlNet or T2I-Adapter with the matching preprocessor |
| Use a visual reference without training | IP-Adapter or equivalent reference conditioning |
| Consistent authorized identity | Consent-checked identity adapter or trained adapter; verify limitations |
| Exact object/product | Licensed product render, 3D render or compositing; generation for environment only |
| Exact text/logo | Typeset/vector layer after generation |
| Fix resolution/noise/face detail | Restoration only after composition and identity are approved |
| Remove background | Segmentation/matting, then edge and transparency inspection |

Choose the least destructive operation. Do not regenerate a whole approved composition to repair one finger, label or edge.

## 3. Build a provider-neutral generation packet

Store:

- model/provider/revision and access route;
- positive prompt and provider-supported negative constraints;
- width, height, count and format;
- seed, sampler/scheduler, steps and guidance if exposed;
- input asset IDs and hashes;
- masks, edge/depth/pose maps and strengths;
- adapter/LoRA identifiers, weights and licenses;
- privacy/upload approval and cost ceiling;
- locked constraints, allowed changes and hard gates.

Use `generation-plan.schema.json` and `validate_plan.py` for a deterministic structural check. The validator does not contact providers, verify licenses or inspect images.

## 4. Candidate and refinement loop

1. Generate 2–4 low-cost candidates unless the user requests one.
2. Reject hard-gate failures before aesthetic ranking.
3. Compare candidates under the same criteria and display conditions.
4. Select one failure at a time: composition, relationship, identity, local anatomy, material, lighting, text or edge.
5. Change the smallest relevant control. Keep the candidate identity and settings record.
6. Stop after a bounded number of iterations; escalate to masks, compositing, 3D/vector work or a different route instead of endlessly rewriting prompts.

Do not claim a seed guarantees identical output across providers, model revisions, hardware or nondeterministic kernels.

## 5. Editing and masking

Keep the original immutable. Save mask versions and define whether white/black means edit for the chosen tool. Inspect mask edges at 100–200%, include context around the edit, and preserve shadow/reflection/light direction. For outpainting, check horizon, vanishing lines, repeated textures and border seams.

For people, verify consent and inspect identity drift, age changes, skin texture, asymmetry and accessories. Face restoration can alter identity; compare before/after rather than assuming improvement.

## 6. Control and reference balance

Too much conditioning can freeze composition, copy unwanted source details or fight the prompt. Too little loses structure. Sweep a small range and record it. Keep distinct controls for pose, depth, edges, segmentation, identity and style rather than asking one reference to do every job.

When transferring a reference across tools, map its function—not merely its file:
`pose → keypoints`, `structure → edges/depth`, `palette → color reference`, `identity → consented embedding`, `style → descriptive attributes or licensed adapter`.

## 7. Evaluation

Use direct visual inspection as the acceptance surface. Automatic metrics are diagnostic:

- prompt/relationship adherence: VQA-based or compositional benchmarks;
- preference ranking: PickScore/ImageReward/HPS-style scorers;
- similarity: CLIP or perceptual metrics;
- distributional research: FID/KID with adequate sample sizes;
- restoration: compare structure, identity and artifacts, not sharpness alone.

A score trained on other preferences can reward polished errors. Preserve per-criterion findings, abstain when an image cannot establish a claim, and use human/qualified review for consequential outputs.

## 8. Export and provenance

Verify pixel dimensions, orientation, alpha, color profile, compression and file integrity. Preserve model/settings metadata where compatible and safe. Add visible disclosure or Content Credentials when required. Keep the source prompt/plan and rights record separately because ordinary re-encoding can strip metadata.

## 9. Failure routing

- unavailable model/provider → choose an authorized fallback or return a plan;
- insufficient memory → lower resolution/batch, use approved offload/quantization or hosted route;
- repeated text failure → deterministic typesetting;
- identity failure → stop claiming fidelity; use authorized compositing or specialist workflow;
- structural failure → add a matching control/preprocessor;
- style copying concern → describe general visual properties and redesign;
- unresolved hard gate → do not upscale or publish.
