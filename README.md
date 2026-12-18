# Expert Skills

A portable, reference-driven engineering workforce built on [Multiagent Workflow](https://github.com/Unemployedzoxy/Multiagent-Workflow). It brings the original chief orchestrator, 14 specialist roles, MCA mathematical correctness architecture, AURA adversarial testing, JEA evidence-backed judgment, reference library, project records and evidence templates into independent skills. It adds Superpowers-inspired staged delivery, test-first engineering and CLI capability adapters without requiring a plugin.

**48 skills, 512 domain-specific source entries** (some overlap across domains), plus the original and expanded UI/game/app reference catalog. Source links are research starting points, not guaranteed working dependencies. No particular model or CLI is guaranteed to one-shot complex projects; this project is designed to improve complete-project delivery through research, implementation and verification.

## What Expert Skills does

Expert Skills is a portable library of engineering and creative production playbooks, not a single trained model or plugin. Skills contain actionable instructions, domain-specific decision rules, reference libraries, examples and (where applicable) local validators. The main entrypoints contain adapted methods from studied upstream projects; they are not merely lists of links.

| Capability | Included |
|---|---|
| Complete software projects | Architecture, frontend, backend, native/mobile, embedded, AI/ML, systems, data, DevOps and security. |
| Original games and visuals | Roblox, Unity, Godot, Unreal, mobile/web games, game design, Blender and rendering. |
| Video and creative production | Film direction, shot/asset continuity, AI video generation, local FFmpeg editing, Remotion motion graphics, visual analysis and audio/captions. |
| Execution discipline | Superpowers-inspired planning and test-first execution, real tool discovery, specialist routing and sequential fallback. |
| Verification and judgment | MCA contracts, AURA challenges, JEA evidence-based review, and local verification/plan/media utilities. |

For a large project start with `workflow`; select relevant specialists for each slice. For a small/local model, use one primary entrypoint and its compact procedure at a time. Installing skills does not automatically create a runtime subagent, install tools, or replace the model.

## Disclaimer and licensing

- **Original adaptation and attribution:** Expert Skills studies and adapts publicly available methods and workflows from upstream projects, including Superpowers and all eleven video references. Their ideas are expressed as original procedures directly within the core skill files, with pinned links and attribution in the documentation. This project is not an official fork, endorsement or integration of those tools. No upstream code, assets, model weights or plugins are bundled unless separately identified with applicable license notices.
- **Licenses:** Expert Skills is LGPL-3.0-only (see [LICENSE](LICENSE)). Referenced projects, assets, model weights, fonts and services have their own conditions. A public repository or permissive license is not blanket permission to reuse every asset. Where a license could not be identified, the project is reference-only; users must verify applicable rights before reuse.
- **Capabilities:** The host CLI and chosen model determine available tools, context, vision, delegation and actual generation capability. AI-generated video requires an available compatible generator; FFmpeg, Remotion, Blender and speech models require their own installed dependencies. Skills never imply automatic paid access, cloud calls or permission to upload or publish content.
- **Reliability:** Structural checks and local utilities do not prove universal correctness, creative quality, runtime compatibility or one-shot success. Inspect artifacts, run actual tests, validate evidence against the final candidate, and review results before release. See [evaluation protocol](docs/EVALUATION.md) for model/host benchmarking.
- **Responsible use:** Use original or authorized inputs, respect privacy, consent and intellectual property, and review generated content and outputs. Avoid destructive actions, external uploads, purchases and publication without the relevant permission.

See [origins and adaptation](docs/ORIGINS.md) for provenance and [video production audit](docs/VIDEO_PRODUCTION.md) for the source-by-source mapping.

## Built-in engineering and judgment systems

| System | Full name | Responsibility |
|---|---|---|
| **MCA** | Mathematical Correctness Architecture | Specify contracts, invariants, legal states and mandatory evidence; verify objective conditions. |
| **AURA** | Adaptive Uncertainty & Reliability Assessment | Challenge implementations with property tests, fuzzing, mutation, state-machine and isolated fault tests; reproduce counterexamples. |
| **JEA** | Judgment and Evidence Assessment | Evaluate individual semantic criteria against an anchored rubric; use evidence, blind comparison, abstention and deterministic routing. |

```mermaid
flowchart TD
    A[User requirements] --> B[MCA: contract and gates]
    B --> P[Dependency-ordered plan and test-first checks]
    P --> C[Specialist implementation]
    C --> D[Deterministic tests and AURA challenges]
    D --> E[JEA: atomic evidence-based review]
    E --> F{Required checks and review resolved?}
    F -->|No| C
    F -->|Yes| G[Scoped verification certificate]
```

JEA takes inspiration from [TypeSafe Jev's structured decisions](https://docs.typesafe.ai/introduction), [MT-Bench judge research](https://arxiv.org/abs/2306.05685), [position-bias research](https://arxiv.org/abs/2406.07791) and [JudgeBench](https://arxiv.org/abs/2410.12784). It is an original skill and local Python decision utility, **not the Jev model or vendor integration**. No remote API, paid service, credentials, or extra dependencies are needed. The active model or authorized reviewer supplies judgments; deterministic code validates identity and input structure, handles abstention and conflicting review, and calculates conservative weighted scores. An eligible decision is advisory and cannot override MCA/AURA failures or authorize release.

Example: a visually polished app with broken persistence fails its correctness/evidence gate instead of gaining acceptance through a high aesthetics score. A preference that reverses when alternatives change order needs review. A small model can judge one criterion at a time; for high-consequence decisions use actual independent review if required and available. No claim of improved judgment accuracy, calibrated confidence or one-shot success is made until model evaluations are performed.

- [Judgment specialist](skills/judgment/SKILL.md)
- [JEA design and protocol](skills/judgment/references/implementation.md)
- [Judge calibration](skills/judgment/references/calibration.md)

The workflow includes JEA's rubric, schemas and script, so installing workflow alone retains judgment support.

## Superpowers-inspired engineering discipline

The original MCA/AURA/JEA integrity and judgment systems remain in place. The new process layer adds capability-aware session startup, design clarification, executable dependency-ordered planning, test-first feedback, bounded implementation and separate requirement/quality reviews. These practices complement the existing evidence gates rather than replacing them.

| Skill | Purpose |
|---|---|
| [expert-bootstrap](skills/expert-bootstrap/SKILL.md) | Detect actual CLI capabilities, safely discover skills and choose execution mode. |
| [delivery-planning](skills/delivery-planning/SKILL.md) | Cover requirements with executable slices and validate dependencies/write ownership. |
| [test-first](skills/test-first/SKILL.md) | Reproduce defects and demonstrate meaningful pre/post-change checks. |

Workflow includes the corresponding local playbooks, so a workflow-only install keeps the core behavior. See [CLI setup](docs/CLI_SETUP.md) for host-specific installation and activation, and [origins](docs/ORIGINS.md) for pinned Superpowers attribution. No Superpowers plugin, hooks or runtime code is installed. Native auto-activation and actual runtime delegation depend on the host.

## Video production suite

Seven independent media specialists cover film direction, AI shot generation, video editing, motion graphics, footage analysis and timed captions, coordinated by video-production. Each primary `SKILL.md` now directly contains the adapted production recipes, shot and asset records, measured edit decisions, frame-driven composition, timestamped video analysis, caption retiming and sound review. They remain usable without opening upstream repositories. They incorporate ideas from OpenVideo, Remotion skills, FFmpeg skills, WhisperX transcription, film-studio-skills and other user-supplied repositories. Local editing and verification do not require API keys; generative video requires an actual compatible model or service. No media provider, dependency installation or paid generation is implied.

[Video production guide, upstream audit and usage](docs/VIDEO_PRODUCTION.md).

## Install and update

From the intended project directory, with Node.js installed:

```sh
npx skills add Unemployedzoxy/Expert-Skills
```

Choose your skills and supported host when prompted. For explicit commands across 15 clients, see the [CLI setup and portability guide](docs/CLI_SETUP.md). To install selected skills:

```sh
npx skills add Unemployedzoxy/Expert-Skills --skill workflow --skill mobile-game
```

Check and update existing installs using `npx skills check` and `npx skills update` after checking scope and changes; these can affect unrelated installed skills. Do not update unrelated skills or overwrite local modifications without authorization. Verify installed files and discovery afterward. Refer to the [installer documentation](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) for version-specific flags. If the host lacks installation support, copy the complete skill directory to its documented location, including references and scripts. Project-local scope is recommended. Do not replace unrelated settings.

## Start a complete project

Example prompt:

> Load expert-bootstrap if available, then use the workflow skill and relevant installed specialists to implement this complete project. Inspect our environment and existing files. Load the full specialist guidance and version-appropriate reference libraries for consequential decisions. Create a task contract and dependency-ordered plan, use meaningful test-first checks where practical, build a real vertical slice, complete the requested features, integrate them, and run real checks. Fix confirmed issues and report exact evidence and blockers. If the host supports authorized delegation, assign non-overlapping work and independently review integration; otherwise work sequentially. Apply JEA to the final candidate and material design/architecture alternatives; fix or investigate evidence-backed failures and unresolved disagreements.

For UI/game work, inspect several references for distinct design/implementation principles, make an original composition, implement real interactions and test rendered designs. Avoid generic template aesthetics, placeholders, copied commercial assets and false claims of completion.

## Model and context modes

| Mode | How to load |
|---|---|
| Compact (small local models) | One skill, one slice, core procedure and short notes; use deterministic tools between steps. |
| Full (substantial tasks) | Core + execution playbook + specialist role (where available) + task-relevant source library; load extra references on demand. |
| Complete-project | Start with workflow; use MCA contracts, role packets, AURA challenges, JEA judging, verification evidence and project records. Delegate only if actually supported and authorized. |

Every skill owns its required local resources. No plugin, permission grant, runtime subagent or dependency installation is implicit. The workflow's candidate digest and consistency checker use Python 3.9+; they do not run tests, validate JSON Schemas or establish correctness. See [evaluation](docs/EVALUATION.md) for model benchmarking plans. Compatibility with particular models/clients and actual one-shot success remain unmeasured.

## Skill catalog

| Skill | Domain | Source entries |
|---|---|---:|
| [workflow](skills/workflow/SKILL.md) | Coordinate an engineering task, select specialist skills, plan changes and verify results. | 10 |
| [expert-bootstrap](skills/expert-bootstrap/SKILL.md) | Discover host skills and permissions; select execution mode and fallback. | 11 |
| [delivery-planning](skills/delivery-planning/SKILL.md) | Plan executable slices, dependencies, write ownership and integration. | 8 |
| [test-first](skills/test-first/SKILL.md) | Reproduce defects, test behavior first, refactor and verify. | 8 |
| [architecture](skills/architecture/SKILL.md) | Design software boundaries, interfaces, data ownership, migration and system architecture. | 9 |
| [frontend](skills/frontend/SKILL.md) | Build responsive accessible web UI, components, state, interaction and visual polish. | 14 |
| [ui-design](skills/ui-design/SKILL.md) | Create original UX, visual systems, interaction patterns and reference-driven interfaces. | 16 |
| [backend](skills/backend/SKILL.md) | Implement APIs, server-side logic, authentication, data consistency and resilient services. | 13 |
| [database](skills/database/SKILL.md) | Design schemas, queries, indexes, migrations, backups and persistence. | 12 |
| [mobile](skills/mobile/SKILL.md) | Build mobile applications across platforms, lifecycle, offline data, permissions and accessibility. | 12 |
| [android](skills/android/SKILL.md) | Build native Android Kotlin/Java, Compose, Gradle, lifecycle and platform integrations. | 12 |
| [ios](skills/ios/SKILL.md) | Build Swift and SwiftUI iOS apps, lifecycle, persistence and platform UI. | 10 |
| [flutter](skills/flutter/SKILL.md) | Build Flutter and Dart apps with responsive widgets, state and platform integration. | 10 |
| [react-native](skills/react-native/SKILL.md) | Build React Native or Expo apps, navigation, native modules and device UI. | 10 |
| [game-design](skills/game-design/SKILL.md) | Design original 2D/3D games, core loops, mechanics, levels and player progression. | 9 |
| [mobile-game](skills/mobile-game/SKILL.md) | Develop original Android or iOS casual games, touch controls, scalable puzzles and saved progression. | 13 |
| [roblox](skills/roblox/SKILL.md) | Build original Roblox experiences using Luau, Studio, server/client replication, UI and persistence. | 13 |
| [unity](skills/unity/SKILL.md) | Build Unity C# games, scenes, prefabs, input, physics, UI and platform builds. | 11 |
| [godot](skills/godot/SKILL.md) | Build Godot GDScript or C# games with scenes, nodes, signals, resources and exports. | 9 |
| [unreal](skills/unreal/SKILL.md) | Build Unreal Engine games with C++, Blueprints, Gameplay Framework and assets. | 8 |
| [web-game](skills/web-game/SKILL.md) | Build browser 2D or 3D games with Canvas, WebGL, WebGPU or game frameworks. | 11 |
| [blender-3d](skills/blender-3d/SKILL.md) | Create original Blender 3D models, scenes, materials, lighting, UVs and exports. | 11 |
| [graphics-rendering](skills/graphics-rendering/SKILL.md) | Implement rendering, shaders, material systems, graphics pipelines and GPU performance. | 13 |
| [ai-ml](skills/ai-ml/SKILL.md) | Design machine learning, LLM inference, RAG, evaluation and model selection. | 13 |
| [local-llm](skills/local-llm/SKILL.md) | Run and evaluate local models, quantization, memory budgets, prompts and tool reliability. | 11 |
| [systems](skills/systems/SKILL.md) | Engineer OS, IPC, runtimes, drivers, processes, file systems and low-resource systems. | 12 |
| [rust-c-cpp](skills/rust-c-cpp/SKILL.md) | Implement Rust, C and C++ native code, FFI, ABI, memory and performance. | 13 |
| [devops](skills/devops/SKILL.md) | Build reproducible CI, packaging, release, deployment and rollback workflows. | 13 |
| [qa](skills/qa/SKILL.md) | Create risk-based test plans, reproduce defects and verify changes across unit, integration and UI tests. | 12 |
| [code-review](skills/code-review/SKILL.md) | Review diffs for correctness, regressions, maintainability, security and compatibility. | 9 |
| [security](skills/security/SKILL.md) | Perform authorized defensive code review, threat modeling, privacy and secure implementation. | 11 |
| [verification](skills/verification/SKILL.md) | Specify verifiable task contracts, invariants, preconditions, postconditions and evidence. | 9 |
| [adversarial-testing](skills/adversarial-testing/SKILL.md) | Challenge software correctness with property tests, fuzzing, mutation and state-machine tests in isolated fixtures. | 10 |
| [research](skills/research/SKILL.md) | Research current technical docs, implementation references, dependencies and evidence-backed decisions. | 11 |
| [debugging](skills/debugging/SKILL.md) | Diagnose build failures, runtime bugs, broken tests and unexpected behavior systematically. | 9 |
| [performance](skills/performance/SKILL.md) | Profile and optimize CPU, GPU, memory, latency, startup and resource use. | 10 |
| [embedded](skills/embedded/SKILL.md) | Develop embedded firmware and safe low-voltage microcontroller prototypes with sensors and testability. | 11 |
| [accessibility](skills/accessibility/SKILL.md) | Audit and implement accessible web, mobile and game interfaces for diverse users. | 11 |
| [data-engineering](skills/data-engineering/SKILL.md) | Build reliable data pipelines, parsing, validation, ETL and reproducible datasets. | 12 |
| [judgment](skills/judgment/SKILL.md) | Judge candidates and alternatives with atomic rubrics, evidence, bias checks and deterministic routing. | 8 |
| [technical-writing](skills/technical-writing/SKILL.md) | Write useful README files, API guides, architecture records and troubleshooting documentation. | 8 |
| [video-production](skills/video-production/SKILL.md) | Coordinate original video generation, filmmaking, editing, motion graphics, transcription and final media verification; route full productions from brief through master export. | 9 |
| [film-direction](skills/film-direction/SKILL.md) | Develop original film scripts, narrative beats, shot lists, cinematography, storyboards, continuity passports and production-ready shot specifications. | 8 |
| [ai-video-generation](skills/ai-video-generation/SKILL.md) | Plan and generate original video shots using available text-to-video, image-to-video, local video models or mixed production; manage character consistency, prompt versions, cost and take review. | 12 |
| [video-editing](skills/video-editing/SKILL.md) | Edit, cut, join, reframe, convert, overlay, mix, optimize and export local video/audio with FFmpeg and measurable output checks; preserve original media. | 10 |
| [motion-graphics](skills/motion-graphics/SKILL.md) | Create original programmatic videos, animated titles, explainer graphics, product demos, chart animation and overlays with Remotion, browser rendering or Blender; render repeatably. | 10 |
| [video-analysis](skills/video-analysis/SKILL.md) | Inspect authorized video recordings with real timestamped visual evidence, frame sampling, scene detection and transcripts; summarize content, compare takes and verify render quality. | 7 |
| [audio-captions](skills/audio-captions/SKILL.md) | Transcribe authorized audio/video, align word and phrase captions, edit voice/music levels, produce SRT/VTT subtitles and synchronized accessibility-ready audio deliverables. | 10 |

## Documentation

- [Video production suite](docs/VIDEO_PRODUCTION.md): pipeline, installation and eleven source revisions.
- [CLI setup and host capability guidance](docs/CLI_SETUP.md).
- [Reference library](docs/REFERENCE_SOURCES.md): original UI components, motions, open-source apps and games; additional reference discovery by specialist.
- [Workflow](skills/workflow/SKILL.md): complete delivery, smart delegation, MCA, AURA, JEA, evidence and project memory.
- [Judgment](skills/judgment/SKILL.md): standalone rubric-based evaluator and local scoring utility.
- [Verification](skills/verification/SKILL.md): contract and certificate schemas, templates and deterministic evidence consistency.
- [Catalog validation](docs/VALIDATION.md) and [model evaluation](docs/EVALUATION.md).
- [Origins and adaptation](docs/ORIGINS.md). LGPL-3.0-only; see [LICENSE](LICENSE). Verify third-party code and asset licenses separately.
