# Origin and adaptation

This repository derives workflow ideas, role guidance, reference catalog, schemas and templates from the maintainer's [Multiagent Workflow](https://github.com/Unemployedzoxy/Multiagent-Workflow/tree/7f7609aec26ce3e441c697d6a7ff71adf45d59fc). The source is LGPL-3.0-only. Role frontmatter was removed for portable instructions, project record paths adapted, and host-specific plugin/installer instructions excluded. Detailed source catalogs and implementation playbooks are additional work. The inherited source links and new discovery links must be checked at task time. Nothing here installs a marketplace plugin or grants capabilities.

## Superpowers reference

Inspired by [Superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195) by Jesse Vincent (MIT, copyright 2025 Jesse Vincent; [upstream license](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/LICENSE)). The inspected revision is `522986dabe61efd8bee711a6ffe30df679cf6195`. The planning, test-first, staged review and host adapter guidance here is newly written; no upstream plugin runtime, hooks, agent definitions or verbatim skill files are distributed. This repository retains its existing LGPL-3.0-only license. Preserve the applicable MIT notices if actual upstream code or substantial text is incorporated in future.

## Video production references

The video suite is an original adaptation of production methods studied across eleven user-supplied repositories. Pinned links, GitHub-reported licenses and the scope of inspiration appear in [video production audit](VIDEO_PRODUCTION.md). Sources with unknown license metadata are reference-only. No third-party code/assets or model weights were imported, and no plugin/vendor integration was added.

## UX and frontend references

The expanded UI suite adapts engineering concepts from wshobson/agents and mattbx/shadcn-skills (MIT), and research/critique concepts from awesome-ux-skills (no top-level license identified). The new prose is original; no upstream skill files or third-party components/assets are distributed. See [UX frontend audit](UX_FRONTEND.md) for pinned source revisions, website references, access limitations and scope of adaptation. The repository license remains unchanged.

## December 2026 method and low-level references

The following repositories were inspected as both sources and design-method inspiration. The repository uses original adapted prose; it does not redistribute their skill files.

- [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/82d613b20ae1ef6e8c1951232d8f8edabf784f95), pinned at `82d613b20ae1ef6e8c1951232d8f8edabf784f95`, MIT: animation purpose, interruption/reduced-motion decisions, real-device mobile checks and targeted UI-library selection.
- [jakubkrehel/skills](https://github.com/jakubkrehel/skills/tree/2c72762dbc0c87b787ee4ec3e8c9de2579e57c5a), pinned at `2c72762dbc0c87b787ee4ec3e8c9de2579e57c5a`, MIT: evidence-over-taste interface critique, motion restraint, layout, writing, accessibility and viewport review.
- [mattpocock/skills](https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb), pinned at `6634aff3416b6cd9cc6ac825ab68349096ff35eb`, MIT: primary-source research, public-seam behavioral tests and implementation/review sequencing.
- [anthropics/rattle](https://github.com/anthropics/rattle/tree/3237c1496bb7566637d2bacf51c67d8c984d4e56), pinned at `3237c1496bb7566637d2bacf51c67d8c984d4e56`, Apache-2.0: research inspiration for contracts, invariants and low-level proof obligations. Rattle remains explicitly research-only in this repository; no Rattle code is imported and it is not presented as a production or security-audited dependency.

Expert Skills remains LGPL-3.0-only. If a future change copies third-party code or substantial text instead of adapting ideas, its license and notice obligations must be reviewed separately before distribution.

## 3D, shader and liquid-material references

- [pmndrs/react-three-fiber](https://github.com/pmndrs/react-three-fiber/tree/d23a8b4b6415ba8df3516a37d379c076c5343e28), pinned at `d23a8b4b6415ba8df3516a37d379c076c5343e28`, MIT: declarative Three.js scene/lifecycle and interaction techniques.
- [dashersw/liquid-glass-js](https://github.com/dashersw/liquid-glass-js/tree/78cb6ccb0b9987bb60a88b14ccbd13a9e6e8ab2a), pinned at `78cb6ccb0b9987bb60a88b14ccbd13a9e6e8ab2a`, MIT: browser WebGL refraction, blur, masking and page-capture technique study.
- [ruucm/shadergradient](https://github.com/ruucm/shadergradient/tree/68bdd740037a11c639f8b91fd775949c71d718d0), pinned at `68bdd740037a11c639f8b91fd775949c71d718d0`: the published package metadata declares MIT, but no recognized top-level repository license was found during inspection. Treat repository source as reference-only unless the exact reused package/file rights are verified.
- [collidingScopes/liquid-logo](https://github.com/collidingScopes/liquid-logo/tree/c733c38a043009b873cb9a6062c0defa9c70ee7d), pinned at `c733c38a043009b873cb9a6062c0defa9c70ee7d`, MIT: WebGL/GLSL mask, contour, liquid-metal animation and client-side export techniques. Inspect its documented upstream shader inspiration and asset rights before reuse.

No upstream code, shaders, assets or packages are bundled by this update. The adapted reference-to-target procedure is original prose. Exact third-party code reuse still requires applicable notices and transitive provenance review.

## Image generation references

The `image-generation` skill uses an original provider-neutral workflow and a routed catalog of 102 primary or maintained references spanning official hosted APIs, Diffusers, ComfyUI, InvokeAI, open model repositories/model cards, ControlNet/T2I-Adapter/IP-Adapter, consent-sensitive identity methods, segmentation and depth preprocessors, restoration, LoRA training, compositional benchmarks, C2PA and provenance guidance. No model weights, provider SDKs, checkpoints, training data or third-party code are bundled.

References are research starting points, not automatic dependencies or endorsements. Code, model weights, adapters, datasets, example media and hosted outputs can carry different licenses and terms. The skill requires exact model-card, rights, privacy, cost and provenance review before execution.

### Taste Skill

[Leonxlnx / Taste Skill 2.6](https://github.com/leonxlnx/taste-skill/blob/bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb/skills/taste-skill/SKILL.md) informs art direction, interface writing and responsive critique. Use it when the design feels interchangeable or the primary action gets lost. Ask which asset or task deserves emphasis, what can be removed and where the mobile composition breaks. Judge the result against the brief. No fixed section count, style preset, external hook or script is required.

Adapted guidance, with the upstream notice below.

```text
MIT License

Copyright (c) 2026 Leonxlnx

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Design research

The [design research guide](../skills/workflow/references/design-research.md) uses a three-pass audit and one integrated report inspired by [hamelsmu/design-research at e4b1d22](https://github.com/hamelsmu/design-research/blob/e4b1d225945b691469d885c7a287cdbcc44dd55b/skills/design-research/SKILL.md). Expert-Skills supports selective research during builds, a full audit on request and sequential execution without Claude-specific browser tooling.
