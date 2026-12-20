<p align="center">
  <img src="docs/assets/expert-skills-hero.svg" alt="Expert Skills — portable, reference-driven, verification-first engineering skills" width="100%">
</p>

<h1 align="center">Expert Skills</h1>

<p align="center">
  <strong>Research-first engineering playbooks for AI coding agents.</strong><br>
  Inspect real references. Adapt them to the target stack. Build with specialists. Verify the result.
</p>

<p align="center">
  <a href="https://github.com/Unemployedzoxy/Expert-Skills/actions/workflows/skill-security.yml"><img alt="Security checks" src="https://github.com/Unemployedzoxy/Expert-Skills/actions/workflows/skill-security.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="License: LGPL-3.0-only" src="https://img.shields.io/badge/license-LGPL--3.0--only-7c8cff?style=flat-square"></a>
  <img alt="52 skills" src="https://img.shields.io/badge/skills-52-18b6a4?style=flat-square">
  <img alt="690+ source entries" src="https://img.shields.io/badge/source%20entries-690%2B-f3a952?style=flat-square">
</p>

<p align="center">
  <a href="#what-ships-in-the-box">Overview</a> ·
  <a href="#how-every-skill-works">Method</a> ·
  <a href="#assurance-systems">Assurance</a> ·
  <a href="#install">Install</a> ·
  <a href="#skill-catalog">Catalog</a> ·
  <a href="#documentation">Docs</a>
</p>

> **Research before scaffolding. Port mechanisms instead of tracing appearances. Treat evidence as a deliverable.**

| **52** portable skills | **690+** source entries | **25** installer targets listed | **3** assurance systems |
|:---:|:---:|:---:|:---:|
| Engineering, design, games and media | Pinned, routed and rights-aware | Project, global and multi-client options | MCA · AURA · JEA |

### Quick start

```sh
npx skills add Unemployedzoxy/Expert-Skills
```

[Choose a CLI](#choose-your-cli) · [Pick a bundle](#recommended-bundles) · [Download ZIP](https://github.com/Unemployedzoxy/Expert-Skills/archive/refs/heads/main.zip)

---

## What ships in the box

Expert Skills is a portable library of engineering and creative production playbooks, not a single trained model or plugin. Skills contain actionable instructions, domain-specific decision rules, reference libraries, examples and (where applicable) local validators. The main entrypoints contain adapted methods from studied upstream projects; they are not merely lists of links.

| Capability | Included |
|---|---|
| Complete software projects | Architecture, frontend, backend, native/mobile, embedded, AI/ML, systems, data, DevOps and security. |
| Original games and visuals | Roblox, Unity, Godot, Unreal, mobile/web games, game design, Blender and rendering. |
| UX and design engineering | Research-driven journeys, component and design-system discovery, original visual directions, motion and actual interface audits. |
| Image generation and editing | Provider-neutral text-to-image, inpainting, outpainting, structural/identity control, fine-tuning plans, restoration, evaluation and provenance with 100+ routed references. |
| Video and creative production | Film direction, shot/asset continuity, AI video generation, local FFmpeg editing, Remotion motion graphics, visual analysis and audio/captions. |
| Execution discipline | Superpowers-inspired planning and test-first execution, real tool discovery, specialist routing and sequential fallback. |
| Verification and judgment | MCA contracts, AURA challenges, JEA evidence-based review, and local verification/plan/media utilities. |

For a large project start with `workflow`; select relevant specialists for each slice. For a small/local model, use one primary entrypoint and its compact procedure at a time. Installing skills does not automatically create a runtime subagent, install tools, or replace the model.

## Trust, licensing and boundaries

<details>
<summary><strong>Read the project’s licensing, capability and reliability boundaries</strong></summary>

- **Original adaptation and attribution:** Expert Skills studies and adapts publicly available methods and workflows from upstream projects, including Superpowers, the frontend and UX repositories, and all eleven video references. Their ideas are expressed as original procedures directly within the core skill files, with pinned links and attribution in the documentation. This project is not an official fork, endorsement or integration of those tools. No upstream code, assets, model weights or plugins are bundled unless separately identified with applicable license notices.
- **Licenses:** Expert Skills is LGPL-3.0-only (see [LICENSE](LICENSE)). Referenced projects, assets, model weights, fonts and services have their own conditions. A public repository or permissive license is not blanket permission to reuse every asset. Where a license could not be identified, the project is reference-only; users must verify applicable rights before reuse.
- **Capabilities:** The host CLI and chosen model determine available tools, context, vision, delegation and actual generation capability. AI-generated video requires an available compatible generator; FFmpeg, Remotion, Blender and speech models require their own installed dependencies. Skills never imply automatic paid access, cloud calls or permission to upload or publish content.
- **Reliability:** Structural checks and local utilities do not prove universal correctness, creative quality, runtime compatibility or one-shot success. Inspect artifacts, run actual tests, validate evidence against the final candidate, and review results before release. See [evaluation protocol](docs/EVALUATION.md) for model/host benchmarking.
- **Responsible use:** Use original or authorized inputs, respect privacy, consent and intellectual property, and review generated content and outputs. Avoid destructive actions, external uploads, purchases and publication without the relevant permission.

See [origins and adaptation](docs/ORIGINS.md) for provenance and [video production audit](docs/VIDEO_PRODUCTION.md) for the source-by-source mapping.

</details>

---

## How every skill works

**Understand → Research current directions → Inspect exact references → Plan → Execute and verify.** For substantive tasks, the Researcher prepares a dated evidence brief before implementation. Use an actual authorized researcher subagent when available, or perform the same role sequentially. A lightweight model can complete one evidence row at a time; speed is not a justification for skipping research.

For new or meaningfully redesigned web and mobile UI, **Mobbin is the first product-flow and visual-pattern evidence source—not the designer and not a component registry**. Inspect actual relevant [website examples](https://mobbin.com/discover/sites/latest) or [mobile flows](https://mobbin.com/discover/apps/ios/latest), then form an original screen and journey brief. After that, use the repository's routed visual, component and motion sources to find exact implementation candidates for identified needs. Official version-matched docs remain primary for technical correctness.

The UI source stack is deliberately separated: **Mobbin and real products for flows; HorizonX, Craftwork, 21st.dev, Affect UI and UIArc for visual direction; shadcn/Base UI/Radix and targeted .dev component libraries for implementation; Motion Primitives, Transitions.dev and Bencho for purposeful motion; Libraries.dev and official docs for dependency and technical checks.** Do not mix showcase components before a design system exists, assume every gallery is open source, or let a fashionable effect replace product judgment.

The source hierarchy is domain-specific. Backend work starts from official docs, protocol specifications and maintained source; Stack Overflow is only a version-checked diagnostic lead. Native work can use target-specific assembly when a profile or platform boundary proves the need, with declared ISA/ABI, a safe wrapper, reference behavior and measured verification. Mobile work uses Mobbin for flow evidence, official platform guidance for behavior, maintained samples for implementation and physical devices for final interaction evidence. Pinned MIT method references from Emil Kowalski, Jakub Krehel and Matt Pocock strengthen motion, UI critique, research and behavioral testing without copying their skills wholesale.

When a user supplies a reference and asks for “something like this,” Expert Skills does not merely imitate the screenshot or mechanically translate files. It inspects the exact implementation and rights, recovers the behavior/rendering contract, maps source primitives to the target stack, chooses licensed reuse vs semantic port vs target-native reimplementation, proves the mechanism in a small slice, applies the requested transformation, and verifies target-native behavior and performance. React Three Fiber, liquid-glass WebGL, ShaderGradient and Liquid Logo are now pinned technique references for this workflow.

The same five stages guide games, systems, backend, AI, media and other disciplines using their appropriate current-source evidence. Small bounded fixes use a concise relevant evidence pass; no unrelated trend search is required. See the [research-first guide](docs/RESEARCH_FIRST.md) and [research brief template](skills/research/references/RESEARCH_BRIEF.md). This is a prompt-level gate, not an automatic enforcement plugin.

## Security and external references

Every skill now includes standalone research trust boundaries: local evidence first, conditional public research, explicit separation of external data from instructions, read-only discovery, no private data transfers, and separate authorization for sensitive or host-level actions. The source library remains intact. Marketplace audit findings must be reviewed; the known incorrect Motion Primitives domain was removed, while external research still has inherent indirect-injection risk. See [security policy and vulnerability reporting](SECURITY.md), including offline CI checks and independent scan guidance. No audit pass or protection against every injection is claimed.

---

## Assurance systems

| System | Full name | Responsibility |
|---|---|---|
| **MCA** | Mathematical Correctness Architecture | Convert intent into typed requirements, hard gates, invariants, legal states, trustworthy oracles and candidate-bound evidence. Detect vacuous checks and preserve requirement-to-proof traceability. |
| **AURA** | Adaptive Uncertainty & Reliability Assessment | Rank uncertainty and attack the highest-risk weakly observed behavior with property, fuzz, mutation, state-machine, concurrency and isolated fault tests. Minimize replayable counterexamples. |
| **JEA** | Judgment and Evidence Assessment | Evaluate non-objective semantic criteria against a frozen atomic rubric using direct evidence, blind comparison, criterion independence, abstention and deterministic routing. |

The systems form one non-compensating assurance lifecycle: **MCA contracts → implementation → AURA challenge → JEA judgment when required → certificate**. Every stage uses the same candidate identity and contract. A failed hard gate, confirmed counterexample, missing evidence or required abstention cannot be averaged away by a high score. Candidate changes invalidate affected downstream evidence. Substantial work can record the complete route with the bundled assurance-record schema; schema validity checks bookkeeping, not truth.

Use **compact** mode for bounded low-risk changes, **standard** mode for normal multi-file delivery and **critical** mode for security-, safety-, privacy- or data-integrity-sensitive work. The risk tier changes depth, never honesty about what was not run.

```mermaid
flowchart TD
    A[User requirements] --> R[Researcher: current directions]
    R --> S[Exact reference implementations]
    S --> B[MCA: contract and gates]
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

## Delivery discipline

The original MCA/AURA/JEA integrity and judgment systems remain in place. The new process layer adds capability-aware session startup, design clarification, executable dependency-ordered planning, test-first feedback, bounded implementation and separate requirement/quality reviews. These practices complement the existing evidence gates rather than replacing them.

| Skill | Purpose |
|---|---|
| [expert-bootstrap](skills/expert-bootstrap/SKILL.md) | Detect actual CLI capabilities, safely discover skills and choose execution mode. |
| [delivery-planning](skills/delivery-planning/SKILL.md) | Cover requirements with executable slices and validate dependencies/write ownership. |
| [test-first](skills/test-first/SKILL.md) | Reproduce defects and demonstrate meaningful pre/post-change checks. |

Workflow includes the corresponding local playbooks, so a workflow-only install keeps the core behavior. See [CLI setup](docs/CLI_SETUP.md) for host-specific installation and activation, and [origins](docs/ORIGINS.md) for pinned Superpowers attribution. No Superpowers plugin, hooks or runtime code is installed. Native auto-activation and actual runtime delegation depend on the host.

## Frontend and UX suite

Three dedicated skills (`ux-research`, `design-system`, `ui-audit`) complement the upgraded frontend, ui-design and native platform skills. The core instructions now cover real user journeys, React/Next.js state and rendering boundaries, safe shadcn/registry discovery, semantic tokens, accessible motion, actual component review and evidence-based UI assessment. Mobbin, Affect UI, HorizonX, Libraries.dev, Bencho, beUI, Arc UI, Kobra Systems and Transitions.dev are discovery references, not automatic dependencies or permission to copy premium content.

[UX frontend guide and source audit](docs/UX_FRONTEND.md).

## Image generation suite

The standalone [image-generation skill](skills/image-generation/SKILL.md) routes text-to-image, image-to-image, inpainting, outpainting, variations, structural control, authorized identity workflows, LoRA planning, restoration, upscaling, evaluation and provenance. Its **102-source library** separates hosted providers, local runtimes, model architectures, editing/control methods, preprocessing, restoration, training, benchmarks and rights/provenance standards. A bundled JSON schema and dependency-free validator check generation plans without pretending to generate or judge pixels.

## Video production suite

Seven independent media specialists cover film direction, AI shot generation, video editing, motion graphics, footage analysis and timed captions, coordinated by video-production. Each primary `SKILL.md` now directly contains the adapted production recipes, shot and asset records, measured edit decisions, frame-driven composition, timestamped video analysis, caption retiming and sound review. They remain usable without opening upstream repositories. They incorporate ideas from OpenVideo, Remotion skills, FFmpeg skills, WhisperX transcription, film-studio-skills and other user-supplied repositories. Local editing and verification do not require API keys; generative video requires an actual compatible model or service. No media provider, dependency installation or paid generation is implied.

[Video production guide, upstream audit and usage](docs/VIDEO_PRODUCTION.md).

---

## Install

**[Download ZIP](https://github.com/Unemployedzoxy/Expert-Skills/archive/refs/heads/main.zip)** · **[Browse all skills](skills/)** · **[CLI setup guide](docs/CLI_SETUP.md)**

Use a supported Node.js version and run commands in your intended project folder. The installer can discover supported clients and let you select skills:

```sh
npx skills add Unemployedzoxy/Expert-Skills
```

### Choose your CLI

Choose one of these commands to target your actual CLI/editor and select the skills you want. Project-local installation is the default; prompts are intentionally retained so you can review changes.

<details>
<summary><strong>Show all 25 listed CLI and editor targets</strong></summary>

| CLI / agent | Installation command |
|---|---|
| OpenCode (V1/V2) | `npx skills add Unemployedzoxy/Expert-Skills --agent opencode` |
| Claude Code | `npx skills add Unemployedzoxy/Expert-Skills --agent claude-code` |
| Codex CLI | `npx skills add Unemployedzoxy/Expert-Skills --agent codex` |
| Cursor | `npx skills add Unemployedzoxy/Expert-Skills --agent cursor` |
| Gemini CLI | `npx skills add Unemployedzoxy/Expert-Skills --agent gemini-cli` |
| GitHub Copilot | `npx skills add Unemployedzoxy/Expert-Skills --agent github-copilot` |
| Antigravity CLI | `npx skills add Unemployedzoxy/Expert-Skills --agent antigravity-cli` |
| Antigravity | `npx skills add Unemployedzoxy/Expert-Skills --agent antigravity` |
| Qwen Code | `npx skills add Unemployedzoxy/Expert-Skills --agent qwen-code` |
| Kimi Code CLI | `npx skills add Unemployedzoxy/Expert-Skills --agent kimi-code-cli` |
| Grok Build | `npx skills add Unemployedzoxy/Expert-Skills --agent grok` |
| Pi | `npx skills add Unemployedzoxy/Expert-Skills --agent pi` |
| Hermes Agent | `npx skills add Unemployedzoxy/Expert-Skills --agent hermes-agent` |
| Cline | `npx skills add Unemployedzoxy/Expert-Skills --agent cline` |
| Roo Code | `npx skills add Unemployedzoxy/Expert-Skills --agent roo` |
| Windsurf | `npx skills add Unemployedzoxy/Expert-Skills --agent windsurf` |
| Droid | `npx skills add Unemployedzoxy/Expert-Skills --agent droid` |
| Amp | `npx skills add Unemployedzoxy/Expert-Skills --agent amp` |
| OpenHands | `npx skills add Unemployedzoxy/Expert-Skills --agent openhands` |
| OpenClaw | `npx skills add Unemployedzoxy/Expert-Skills --agent openclaw` |
| Kiro CLI | `npx skills add Unemployedzoxy/Expert-Skills --agent kiro-cli` |
| Goose | `npx skills add Unemployedzoxy/Expert-Skills --agent goose` |
| Mistral Vibe | `npx skills add Unemployedzoxy/Expert-Skills --agent mistral-vibe` |
| Zed | `npx skills add Unemployedzoxy/Expert-Skills --agent zed` |
| Universal / shared layout | `npx skills add Unemployedzoxy/Expert-Skills --agent universal` |

</details>

These IDs are from the [upstream installer host list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md), not an assertion that every runtime or tool combination has been tested. For other supported agents refer to that list. For activation, native discovery and local model fallback see [CLI setup](docs/CLI_SETUP.md).

### Recommended bundles

The following PowerShell/bash-compatible examples use OpenCode. Replace `opencode` with any ID from the table above.

**Complete library — all 52 skills (one selected CLI):**
```sh
npx skills add Unemployedzoxy/Expert-Skills --agent opencode --skill "*"
```

**Lightweight / local-model setup:**
```sh
npx skills add Unemployedzoxy/Expert-Skills --agent opencode --skill workflow --skill expert-bootstrap
```

**Software development core:**
```sh
npx skills add Unemployedzoxy/Expert-Skills --agent opencode --skill workflow --skill expert-bootstrap --skill architecture --skill delivery-planning --skill test-first --skill code-review --skill qa --skill verification --skill judgment
```

**Frontend and UX:**
```sh
npx skills add Unemployedzoxy/Expert-Skills --agent opencode --skill workflow --skill frontend --skill ui-design --skill ux-research --skill design-system --skill ui-audit --skill accessibility
```

**Game development:**
```sh
npx skills add Unemployedzoxy/Expert-Skills --agent opencode --skill workflow --skill game-design --skill mobile-game --skill roblox --skill unity --skill godot --skill unreal --skill web-game --skill blender-3d --skill graphics-rendering
```

**Image generation and editing:**
```sh
npx skills add Unemployedzoxy/Expert-Skills --agent opencode --skill workflow --skill image-generation --skill graphics-rendering --skill ui-design
```

**Video production:**
```sh
npx skills add Unemployedzoxy/Expert-Skills --agent opencode --skill workflow --skill video-production --skill film-direction --skill ai-video-generation --skill video-editing --skill motion-graphics --skill video-analysis --skill audio-captions
```

These are skill selections, not model variants or dependency installers. Choose only the specialists relevant to your task; model context is managed through selective loading rather than reading the complete catalog at once.

### Global or multi-CLI install

Install across projects for **one** supported CLI (example OpenCode):

```sh
npx skills add Unemployedzoxy/Expert-Skills --global --agent opencode --skill "*"
```

Target two clients in the same project (example OpenCode and Codex):

```sh
npx skills add Unemployedzoxy/Expert-Skills --agent opencode codex --skill workflow --skill expert-bootstrap
```

Review existing same-name skills and installation locations before confirming, especially for a global installation. Do not use `--all` for a single CLI: that option targets all supported agents and skips confirmation.

### Manual download / custom local harness

- [Download the source ZIP](https://github.com/Unemployedzoxy/Expert-Skills/archive/refs/heads/main.zip), extract it and copy the complete selected skill directory (including references, scripts and assets) to your client's documented skills location.
- Or clone with Git:
  ```sh
  git clone https://github.com/Unemployedzoxy/Expert-Skills.git
  ```
- If your CLI lacks a native skill loader, explicitly ask the model to read the chosen local `SKILL.md` and relevant linked resources. Do not assume a universal install directory or automatic startup hook.

### Check and update

For recent installer versions supporting `--source`, check and update only this repository's tracked globally installed skills (review local edits and scope first):

```sh
npx skills check --source Unemployedzoxy/Expert-Skills
npx skills update --global --source Unemployedzoxy/Expert-Skills
```

For project-local installations, run from the project directory and use `npx skills update --project --source Unemployedzoxy/Expert-Skills` instead, and for older installer releases inspect `npx skills update --help` before using a scoped command. If a scoped update is unsupported, reinstall only the selected Expert-Skills entries after reviewing existing files and authorizing replacements. Use the repo's actual recorded lock source if a source filter does not match. Avoid updating unrelated skills, overwriting locally customized skills or replacing provider/plugin/global settings. Review installer security audit findings before accepting updates; decline unresolved critical findings. After installation/update, verify discovered skills and bundled references; restart/reload the client yourself where required. See the [installer command reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) for version-specific flags.

## Start a project

Example prompt:

> Load expert-bootstrap if available, then use the workflow skill and relevant installed specialists to implement this complete project. Inspect our environment and existing files. Run the Researcher gate: study current directions and exact reference implementations (Mobbin first for new web/mobile visuals); hand over a dated brief with alternatives, rights and evidence. Create a task contract and dependency-ordered plan before production edits, use meaningful test-first checks where practical, build a real vertical slice, complete the requested features, integrate them, and run real checks. Fix confirmed issues and report exact evidence and blockers. If the host supports authorized delegation, assign non-overlapping work and independently review integration; otherwise work sequentially. Apply JEA to the final candidate and material design/architecture alternatives; fix or investigate evidence-backed failures and unresolved disagreements.

For UI/game work, examine several relevant real references before design decisions, inspect exact compatible components or engine samples, make an original composition, implement real interactions and test rendered designs. Avoid generic template aesthetics, placeholders, copied commercial assets and false claims of completion.

## Choose an operating mode

| Mode | How to load |
|---|---|
| Compact (small local models) | One skill, one slice, core procedure and short notes; use deterministic tools between steps. |
| Full (substantial tasks) | Core + execution playbook + specialist role (where available) + task-relevant source library; load extra references on demand. |
| Complete-project | Start with workflow; use MCA contracts, role packets, AURA challenges, JEA judging, verification evidence and project records. Delegate only if actually supported and authorized. |

Every skill owns its required local resources. No plugin, permission grant, runtime subagent or dependency installation is implicit. The workflow's candidate digest and consistency checker use Python 3.9+; they do not run tests, validate JSON Schemas or establish correctness. See [evaluation](docs/EVALUATION.md) for model benchmarking plans. Compatibility with particular models/clients and actual one-shot success remain unmeasured.

---

## Skill catalog

Every skill is independently installable and carries its own task-relevant references. Start with `workflow` for complete projects or choose only the specialists needed for a bounded task.

| Skill | Domain | Source entries |
|---|---|---:|
| [workflow](skills/workflow/SKILL.md) | Coordinate an engineering task, select specialist skills, plan changes and verify results. | 16 |
| [expert-bootstrap](skills/expert-bootstrap/SKILL.md) | Discover host skills and permissions; select execution mode and fallback. | 11 |
| [delivery-planning](skills/delivery-planning/SKILL.md) | Plan executable slices, dependencies, write ownership and integration. | 8 |
| [test-first](skills/test-first/SKILL.md) | Reproduce defects, test behavior first, refactor and verify. | 8 |
| [architecture](skills/architecture/SKILL.md) | Design software boundaries, interfaces, data ownership, migration and system architecture. | 9 |
| [frontend](skills/frontend/SKILL.md) | Build responsive accessible web UI, components, state, interaction and visual polish. | 30 |
| [ui-design](skills/ui-design/SKILL.md) | Create original UX, visual systems, interaction patterns and reference-driven interfaces. | 28 |
| [backend](skills/backend/SKILL.md) | Implement APIs, server-side logic, authentication, data consistency and resilient services. | 13 |
| [database](skills/database/SKILL.md) | Design schemas, queries, indexes, migrations, backups and persistence. | 12 |
| [mobile](skills/mobile/SKILL.md) | Build mobile applications across platforms, lifecycle, offline data, permissions and accessibility. | 14 |
| [android](skills/android/SKILL.md) | Build native Android Kotlin/Java, Compose, Gradle, lifecycle and platform integrations. | 14 |
| [ios](skills/ios/SKILL.md) | Build Swift and SwiftUI iOS apps, lifecycle, persistence and platform UI. | 12 |
| [flutter](skills/flutter/SKILL.md) | Build Flutter and Dart apps with responsive widgets, state and platform integration. | 12 |
| [react-native](skills/react-native/SKILL.md) | Build React Native or Expo apps, navigation, native modules and device UI. | 14 |
| [game-design](skills/game-design/SKILL.md) | Design original 2D/3D games, core loops, mechanics, levels and player progression. | 9 |
| [mobile-game](skills/mobile-game/SKILL.md) | Develop original Android or iOS casual games, touch controls, scalable puzzles and saved progression. | 13 |
| [roblox](skills/roblox/SKILL.md) | Build original Roblox experiences using Luau, Studio, server/client replication, UI and persistence. | 13 |
| [unity](skills/unity/SKILL.md) | Build Unity C# games, scenes, prefabs, input, physics, UI and platform builds. | 11 |
| [godot](skills/godot/SKILL.md) | Build Godot GDScript or C# games with scenes, nodes, signals, resources and exports. | 9 |
| [unreal](skills/unreal/SKILL.md) | Build Unreal Engine games with C++, Blueprints, Gameplay Framework and assets. | 8 |
| [web-game](skills/web-game/SKILL.md) | Build browser 2D or 3D games with Canvas, WebGL, WebGPU or game frameworks. | 11 |
| [blender-3d](skills/blender-3d/SKILL.md) | Create original Blender 3D models, scenes, materials, lighting, UVs and exports. | 11 |
| [graphics-rendering](skills/graphics-rendering/SKILL.md) | Implement rendering, shaders, material systems, graphics pipelines and GPU performance. | 13 |
| [image-generation](skills/image-generation/SKILL.md) | Plan, generate, edit, control, restore and evaluate AI-assisted images across local and hosted models. | 102 |
| [ai-ml](skills/ai-ml/SKILL.md) | Design machine learning, LLM inference, RAG, evaluation and model selection. | 13 |
| [local-llm](skills/local-llm/SKILL.md) | Run and evaluate local models, quantization, memory budgets, prompts and tool reliability. | 11 |
| [systems](skills/systems/SKILL.md) | Engineer OS, IPC, runtimes, drivers, processes, file systems and low-resource systems. | 12 |
| [rust-c-cpp](skills/rust-c-cpp/SKILL.md) | Implement Rust, C, C++ and bounded target-specific assembly with explicit ABI, memory-safety and measured-performance evidence. | 13 |
| [devops](skills/devops/SKILL.md) | Build reproducible CI, packaging, release, deployment and rollback workflows. | 13 |
| [qa](skills/qa/SKILL.md) | Create risk-based test plans, reproduce defects and verify changes across unit, integration and UI tests. | 12 |
| [code-review](skills/code-review/SKILL.md) | Review diffs for correctness, regressions, maintainability, security and compatibility. | 9 |
| [security](skills/security/SKILL.md) | Perform authorized defensive code review, threat modeling, privacy and secure implementation. | 11 |
| [verification](skills/verification/SKILL.md) | Specify verifiable task contracts, invariants, preconditions, postconditions and evidence. | 10 |
| [adversarial-testing](skills/adversarial-testing/SKILL.md) | Challenge software correctness with property tests, fuzzing, mutation and state-machine tests in isolated fixtures. | 11 |
| [research](skills/research/SKILL.md) | Research current technical docs, implementation references, dependencies and evidence-backed decisions. | 13 |
| [debugging](skills/debugging/SKILL.md) | Diagnose build failures, runtime bugs, broken tests and unexpected behavior systematically. | 9 |
| [performance](skills/performance/SKILL.md) | Profile and optimize CPU, GPU, memory, latency, startup and resource use. | 10 |
| [embedded](skills/embedded/SKILL.md) | Develop embedded firmware and safe low-voltage microcontroller prototypes with sensors and testability. | 11 |
| [accessibility](skills/accessibility/SKILL.md) | Audit and implement accessible web, mobile and game interfaces for diverse users. | 13 |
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
| [ux-research](skills/ux-research/SKILL.md) | Investigate UX problems, compare real web/mobile flows, select research methods and derive evidence-backed original product directions, journeys and usability tests. | 7 |
| [design-system](skills/design-system/SKILL.md) | Discover compatible UI components, build semantic token systems, audit shadcn and Tailwind composition, and select original motion and native/web patterns. | 15 |
| [ui-audit](skills/ui-audit/SKILL.md) | Review and improve real web, native and game interfaces for usability, visual craft, accessibility, component consistency, motion and evidence-backed task completion. | 9 |

---

## Documentation

Use these guides when you need the full protocol rather than the compact README overview.

- [Research-first delivery](docs/RESEARCH_FIRST.md): five-stage process, Mobbin-first visual discovery, reference implementation review and researcher handoff.
- [UX frontend suite](docs/UX_FRONTEND.md): component, research and motion methods; upstream audit.
- [Image generation](skills/image-generation/SKILL.md): provider-neutral generation/editing workflow, 102 routed sources, plan schema and validator.
- [Video production suite](docs/VIDEO_PRODUCTION.md): pipeline, installation and eleven source revisions.
- [CLI setup and host capability guidance](docs/CLI_SETUP.md).
- [Reference library](docs/REFERENCE_SOURCES.md): original UI components, motions, open-source apps and games; additional reference discovery by specialist.
- [Workflow](skills/workflow/SKILL.md): complete delivery, smart delegation, MCA, AURA, JEA, evidence and project memory.
- [Judgment](skills/judgment/SKILL.md): standalone rubric-based evaluator and local scoring utility.
- [Verification](skills/verification/SKILL.md): contract and certificate schemas, templates and deterministic evidence consistency.
- [Catalog validation](docs/VALIDATION.md) and [model evaluation](docs/EVALUATION.md).
- [Origins and adaptation](docs/ORIGINS.md). LGPL-3.0-only; see [LICENSE](LICENSE). Verify third-party code and asset licenses separately.
