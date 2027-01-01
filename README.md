<p align="center">
  <img src="docs/assets/expert-skills-workflow-e5a9870.svg" alt="Expert Skills — 52 skills for AI coding agents. Example: trace a retry, reuse the request key and verify that two tries create one order." width="100%">
</p>

<h1 align="center">Expert Skills</h1>

> [!IMPORTANT]
> **BETA TESTING**  
> Skills and setup instructions may change. If something breaks, open an issue with your coding agent, its version, the skill name, and steps to reproduce the problem. Remove secrets and private project details before posting.

<p align="center">
  <strong>Plan-first engineering playbooks for AI coding agents.</strong><br>
  Inspect real references. Adapt them to the target stack. Build with specialists. Verify the result.
</p>

<p align="center">
  <a href="https://github.com/Unemployedzoxy/Expert-Skills/actions/workflows/skill-security.yml"><img alt="Security checks" src="https://github.com/Unemployedzoxy/Expert-Skills/actions/workflows/skill-security.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="License: LGPL-3.0-only" src="https://img.shields.io/badge/license-LGPL--3.0--only-7c8cff?style=flat-square"></a>
  <a href="https://github.com/Unemployedzoxy/Expert-Skills/releases"><img alt="Releases" src="https://img.shields.io/github/v/release/Unemployedzoxy/Expert-Skills?style=flat-square&amp;label=release"></a>
  <img alt="52 skills" src="https://img.shields.io/badge/skills-52-18b6a4?style=flat-square">
  <img alt="1360 source links" src="https://img.shields.io/badge/source%20links-1360-f3a952?style=flat-square">
</p>

<p align="center">
  <a href="#what-ships-in-the-box">Overview</a> ·
  <a href="#how-every-skill-works">Method</a> ·
  <a href="#assurance-systems">Assurance</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#skill-catalog">Catalog</a> ·
  <a href="#documentation">Docs</a> ·
  <a href="https://github.com/Unemployedzoxy/Expert-Skills/releases">Releases</a> ·
  <a href="docs/LICENSING.md">Licensing</a>
</p>

> **Research before scaffolding. Port mechanisms instead of tracing appearances. Treat evidence as a deliverable.**

| **52** portable skills | **1360** source links | **25** installer targets listed | **3** assurance systems |
|:---:|:---:|:---:|:---:|
| Engineering, design, games and media | Pinned, routed and rights-aware | Project, global and multi-client options | MCA · AURA · JEA |

## Quick start

[Install](#install) · [Update](#check-and-update) · [Bundles](#recommended-bundles) · [Choose a CLI](#choose-your-cli) · [Manual download](#manual-download--custom-local-harness)

### Install

**[Latest release](https://github.com/Unemployedzoxy/Expert-Skills/releases/latest)** · **[Development ZIP](https://github.com/Unemployedzoxy/Expert-Skills/archive/refs/heads/main.zip)** · **[Browse all skills](skills/)** · **[CLI setup guide](docs/CLI_SETUP.md)**

Use a supported Node.js version and run commands in your intended project folder. The installer can discover supported clients and let you select skills:

```sh
npx skills add Unemployedzoxy/Expert-Skills
```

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

### Check and update

**Global installation (recommended update command for globally installed skills):**

```sh
npx skills update --global --source Unemployedzoxy/Expert-Skills
```

Run this directly if you installed Expert Skills globally. No separate check command is required. If you installed skills only inside a project, run the project-local update from that project directory instead:

```sh
npx skills update --project --source Unemployedzoxy/Expert-Skills
```

For older installer releases, inspect `npx skills update --help` for supported flags. If the installer reports no installed skills, verify the installation scope and recorded source before retrying. Review local customizations and installer security findings before accepting updates. After updating, verify discovery in your client and restart/reload it if needed. See the [installer command reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) for version-specific flags.

### Recommended bundles

The following PowerShell/bash-compatible examples use OpenCode. Replace `opencode` with any ID from the CLI table below.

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

**3D web experiences and product motion:**
```sh
npx skills add Unemployedzoxy/Expert-Skills --agent opencode --skill workflow --skill frontend --skill graphics-rendering --skill ui-design --skill design-system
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

### Manual download / custom local harness

- [Download the source ZIP](https://github.com/Unemployedzoxy/Expert-Skills/archive/refs/heads/main.zip), extract it and copy the complete selected skill directory (including references, scripts and assets) to your client's documented skills location.
- Or clone with Git:
  ```sh
  git clone https://github.com/Unemployedzoxy/Expert-Skills.git
  ```
- If your CLI lacks a native skill loader, explicitly ask the model to read the chosen local `SKILL.md` and relevant linked resources. Do not assume a universal install directory or automatic startup hook.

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

**LGPL-3.0-only** · [Licensing and reuse guide](docs/LICENSING.md) · [Full LGPL text](LICENSE) · [Full GPLv3 text](COPYING) · [Release notes](RELEASE_NOTES.md)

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

**Creative decisions by default.** On open-ended website requests the agent infers the visitor goal, checks available assets and chooses a direction. The [ideas command](skills/frontend/references/design-history.md#generate-options-for-the-brief) offers 36 starting points across six goals. The agent can invent more and should explain its choice briefly before building.

**Fresh takes on the same idea.** For new concepts, the [design history tool](skills/frontend/references/design-history.md) compares six traits with previous versions of that idea. It rejects cosmetic variations and preserves existing designs for maintenance tasks. Separate projects need a shared, authorized history file or supplied prior work for reliable comparison.

For interface work, the bundled [Taste Skill review](skills/frontend/SKILL.md#taste-skill-review) adapts [Leonxlnx’s design guidance](https://github.com/leonxlnx/taste-skill) for visual hierarchy, concise copy, purposeful interaction and responsive review. It runs as instructions within existing skills and needs no additional installation.

**A plain website request includes design research and JavaScript interaction.** The [frontend skill](skills/frontend/SKILL.md#first-pass-for-website-work) checks recent work in the relevant category, shows which examples informed the design and tests a content-specific interaction on desktop and mobile. No follow-up prompt for animation is needed. If results seem unchanged, check the loaded skill path for an older copy with a similar name.

**For new websites and substantial redesigns**, compare three layouts using real content before choosing components. Explain how they differ without styling, check for overlap with available previous work, and review the first interaction on desktop and mobile. See the [worked example](docs/RESEARCH_FIRST.md#example-of-a-meaningful-comparison). This applies when the brief leaves room for design choices.

**Plan → Research → Refine and list → Build → Verify.** Before external search, show a short provisional plan based on the request and local context. State the outcome, steps, success checks and unresolved questions. Match each question to a source specialty and say what decision the answer could change. Keep choices open. Proceed without waiting for approval unless required. After research, update the checklist with sources, decisions and checks. For small tasks, a brief checklist can double as the plan. For substantive tasks, the Researcher prepares a dated evidence brief before implementation. Use an actual authorized researcher subagent when available, or perform the same role sequentially. A lightweight model can complete one evidence row at a time; speed is not a justification for skipping research.

Choose sources by specialty. No website has automatic priority. Break the request into questions and consult only sources that can answer them. For each choice, state what you need to learn, why the source fits the platform and task, and which decision the evidence supports. Skip unrelated sites. When a user supplies a reference, inspect it for the requested qualities where accessible. For example, a request to fix carousel inertia can go directly to a slider example and the project’s input handlers. A checkout redesign may need real purchase flows and accessible form controls. See the [source guide](docs/REFERENCE_SOURCES.md).

The UI source stack is deliberately separated: **Mobbin and real products for flows; HorizonX, Craftwork, 21st.dev, Affect UI and UIArc for visual direction; shadcn/Base UI/Radix and targeted .dev component libraries for implementation; Motion Primitives, Transitions.dev and Bencho for purposeful motion; Libraries.dev and official docs for dependency and technical checks.** Do not mix showcase components before a design system exists, assume every gallery is open source, or let a fashionable effect replace product judgment.

### Web design and motion examples

Use the question in the brief to choose an example. The rows have no ranking.

| Source | What to inspect |
|---|---|
| [Details](https://www.details.so/inspo) | Compare how similar sections use spacing and hierarchy to draw attention to the next action. |
| [MaxiBestOf](https://maxibestof.one/) | Compare typography and page rhythm across sites in the same category. |
| [Smooothy](https://smooothy.federic.ooo/) | Study slider drag, momentum and snapping. Test keyboard access and touch scrolling. |
| [Osmo](https://www.osmo.supply/) | Study interaction timing and page transitions. Check access and reuse terms for each resource. |
| [Annnimate](https://annnimate.com/) | Inspect GSAP patterns for React or Vue. Check lifecycle cleanup and reduced motion. |

Record the exact example, the decision it informed and how to test it. Treat previews as inspiration unless reuse rights are confirmed.

Match evidence to the claim. Backend work starts from official docs, protocol specifications and maintained source; Stack Overflow is only a version-checked diagnostic lead. Native work can use target-specific assembly when a profile or platform boundary proves the need, with declared ISA/ABI, a safe wrapper, reference behavior and measured verification. Mobile work can use real products or Mobbin for flow evidence, official platform guidance for behavior, maintained samples for implementation and physical devices for final interaction evidence. Pinned MIT method references from Emil Kowalski, Jakub Krehel and Matt Pocock strengthen motion, UI critique, research and behavioral testing without copying their skills wholesale.

When a user supplies a reference and asks for “something like this,” Expert Skills does not merely imitate the screenshot or mechanically translate files. It inspects the exact implementation and rights, recovers the behavior/rendering contract, maps source primitives to the target stack, chooses licensed reuse vs semantic port vs target-native reimplementation, proves the mechanism in a small slice, applies the requested transformation, and verifies target-native behavior and performance. React Three Fiber, liquid-glass WebGL, ShaderGradient and Liquid Logo are now pinned technique references for this workflow.

The same five stages guide games, systems, backend, AI, media and other disciplines using their appropriate current-source evidence. Small bounded fixes use a concise relevant evidence pass; no unrelated trend search is required. See the [plan-first guide](docs/RESEARCH_FIRST.md) and [research brief template](skills/research/references/RESEARCH_BRIEF.md). This is a prompt-level gate, not an automatic enforcement plugin.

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

<p align="center">
  <a href="docs/assets/assurance-flow.svg"><img src="docs/assets/assurance-flow.svg" width="100%" alt="From requirements to a scoped certificate through MCA, AURA and JEA. Unresolved checks return to implementation."></a>
</p>

[Open the full-size workflow](docs/assets/assurance-flow.svg)

<details>
<summary>Read the workflow as text</summary>

1. Define the user’s requirements and success criteria.
2. Research current approaches and inspect the relevant implementations.
3. **MCA** maps requirements to a contract with explicit checks.
4. Plan in dependency order, write tests first and implement the change.
5. Run deterministic checks and **AURA** challenges. Reproduce any failures.
6. **JEA** reviews the evidence for each required judgment.
7. If a check fails or evidence is missing, return to implementation and repeat the affected checks. Once all required checks and reviews pass, issue a scoped certificate recording the revision, results and limits.

</details>

JEA takes inspiration from [TypeSafe Jev's structured decisions](https://docs.typesafe.ai/introduction), [MT-Bench judge research](https://arxiv.org/abs/2306.05685), [position-bias research](https://arxiv.org/abs/2406.07791) and [JudgeBench](https://arxiv.org/abs/2410.12784). It is an original skill and local Python decision utility, **not the Jev model or vendor integration**. No remote API, paid service, credentials, or extra dependencies are needed. The active model or authorized reviewer supplies judgments; deterministic code validates identity and input structure, handles abstention and conflicting review, and calculates conservative weighted scores. An eligible decision is advisory and cannot override MCA/AURA failures or authorize release.

Example: a visually polished app with broken persistence fails its correctness/evidence gate instead of gaining acceptance through a high aesthetics score. A preference that reverses when alternatives change order needs review. A small model can judge one criterion at a time; for high-consequence decisions use actual independent review if required and available. No claim of improved judgment accuracy, calibrated confidence or one-shot success is made until model evaluations are performed.

- [Judgment specialist](skills/judgment/SKILL.md)
- [JEA design and protocol](skills/judgment/references/implementation.md)
- [Judge calibration](skills/judgment/references/calibration.md)

The workflow includes JEA's rubric, schemas and script, so installing workflow alone retains judgment support.

### MCA strict contract audit 2.0

MCA now supports a strict local `mca_audit.py` preflight and evidence audit in workflow and verification. Freeze versioned oracle-backed obligations before coding; reject uncovered requirement IDs, changed contract definitions, mismatched per-check candidate identities, missing or modified evidence files, unverified negative controls and unsupported formal claims. Standard/critical contracts retain AURA and JEA gates. The tool verifies bookkeeping and local file hashes, not the truth of recorded evidence; legacy checks remain available for v1 contracts. No new external dependencies.

### AURA adaptive campaign 2.0

AURA now has a deterministic local `aura_plan.py` scheduler in both workflow and adversarial-testing. It prioritizes mandatory probes, then impact, evidence weakness, exposure and estimated cost; it defers optional work when mandatory probes cannot fit. Oracle negative controls, recorded original/minimized replays, actual coverage, fault isolation, flaky/harness classification and candidate-bound regression evidence make the campaign more reproducible. The planner neither runs tests nor certifies results. A failed or missing mandatory probe cannot be averaged away by JEA.

### JEA adaptive token routing

JEA now routes bounded objective tasks to deterministic checks without an extra judge call, defers judgment when pre-JEA objective evidence fails or is missing, uses a compact evidence packet for standard semantic review, and retains full independent/comparative review where required. Substantial projects retain mandatory JEA. Reuse only demonstrably unchanged evidence; rejudge affected criteria after changes. The optional local `scripts/budget_route.py` utility in workflow and judgment selects a route without an LLM call; it does not assess acceptance. Actual token savings depend on model/CLI and must be measured on matched tasks.

## Delivery discipline

The original MCA/AURA/JEA integrity and judgment systems remain in place. The new process layer adds capability-aware session startup, design clarification, executable dependency-ordered planning, test-first feedback, bounded implementation and separate requirement/quality reviews. These practices complement the existing evidence gates rather than replacing them.

| Skill | Purpose |
|---|---|
| [expert-bootstrap](skills/expert-bootstrap/SKILL.md) | Detect actual CLI capabilities, safely discover skills and choose execution mode. |
| [delivery-planning](skills/delivery-planning/SKILL.md) | Cover requirements with executable slices and validate dependencies/write ownership. |
| [test-first](skills/test-first/SKILL.md) | Reproduce defects and demonstrate meaningful pre/post-change checks. |

Workflow includes the corresponding local playbooks, so a workflow-only install keeps the core behavior. See [CLI setup](docs/CLI_SETUP.md) for host-specific installation and activation, and [origins](docs/ORIGINS.md) for pinned Superpowers attribution. No Superpowers plugin, hooks or runtime code is installed. Native auto-activation and actual runtime delegation depend on the host.

## Frontend and UX suite

**Website design research.** The [ten-area procedure](skills/workflow/references/design-research.md) adapts ideas from [hamelsmu/design-research](https://github.com/hamelsmu/design-research) for MAW and sequential clients. For an audit, ask the workflow or ux-research skill to study a site on desktop and mobile and return one evidence-backed report. For a build, focus on the questions that affect the design. See the [runnable task plan](skills/workflow/scripts/design-research.json).

**JavaScript-first web implementation:** New interactive websites default to real, loaded `.js` modules for interactions, animations and 3D scenes, with HTML/CSS for structure and styling. Existing TypeScript, native and explicitly requested stacks are preserved. Browser execution, not just script-file presence, is required as evidence.

Three dedicated skills (`ux-research`, `design-system`, `ui-audit`) complement the upgraded frontend, ui-design and native platform skills. The core instructions now cover real user journeys, React/Next.js state and rendering boundaries, safe shadcn/registry discovery, semantic tokens, accessible motion, actual component review and evidence-based UI assessment. Mobbin, Affect UI, HorizonX, Libraries.dev, Bencho, beUI, Arc UI, Kobra Systems and Transitions.dev are discovery references, not automatic dependencies or permission to copy premium content.

[UX frontend guide and source audit](docs/UX_FRONTEND.md).

## Image generation suite

The standalone [image-generation skill](skills/image-generation/SKILL.md) routes text-to-image, image-to-image, inpainting, outpainting, variations, structural control, authorized identity workflows, LoRA planning, restoration, upscaling, evaluation and provenance. Its **102-source library** separates hosted providers, local runtimes, model architectures, editing/control methods, preprocessing, restoration, training, benchmarks and rights/provenance standards. A bundled JSON schema and dependency-free validator check generation plans without pretending to generate or judge pixels.

## Video production suite

[HyperFrames production guide](skills/video-production/HYPERFRAMES.md) · [MAW video plan](skills/workflow/scripts/video-example.json). Includes an offline timing checker and optional ffprobe export checks. Remotion and FFmpeg remain available.

Seven independent media specialists cover film direction, AI shot generation, video editing, motion graphics, footage analysis and timed captions, coordinated by video-production. Each primary `SKILL.md` now directly contains the adapted production recipes, shot and asset records, measured edit decisions, frame-driven composition, timestamped video analysis, caption retiming and sound review. They remain usable without opening upstream repositories. They incorporate ideas from OpenVideo, Remotion skills, FFmpeg skills, WhisperX transcription, film-studio-skills and other user-supplied repositories. Local editing and verification do not require API keys; generative video requires an actual compatible model or service. No media provider, dependency installation or paid generation is implied.

[Video production guide, upstream audit and usage](docs/VIDEO_PRODUCTION.md).

---

## Multiagent Workflow (MAW)

Use the [MAW coordinator and desktop guide](skills/workflow/scripts/maw-desktop.md) to plan dependencies, assign non-overlapping work and check evidence for the current revision. The optional Vercel Labs agent-desktop v1.4.1 adapter supports native UI verification. Host agents perform the work. The planner also runs sequentially without desktop access.

```sh
node skills/workflow/scripts/maw.mjs plan skills/workflow/scripts/maw-example.json --parallel
node skills/workflow/scripts/maw.mjs status
```

## Start a project

Example prompt:

> Load expert-bootstrap if available, then use the workflow skill and relevant installed specialists to implement this complete project. Inspect our environment and existing files. Show a provisional plan and map open questions to relevant source types before browsing. Run the Researcher gate: study current directions and exact reference implementations selected for the specific task and platform; hand over a dated brief with alternatives, rights and evidence. Create a task contract and dependency-ordered plan, list deliverables and checks before production edits, use meaningful test-first checks where practical, build a real vertical slice, complete the requested features, integrate them, and run real checks. Fix confirmed issues and report exact evidence and blockers. If the host supports authorized delegation, assign non-overlapping work and independently review integration; otherwise work sequentially. Apply JEA to the final candidate and material design/architecture alternatives; fix or investigate evidence-backed failures and unresolved disagreements.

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

All specialist domains carry equal importance when relevant to a task. The December 2026 depth upgrade expands the 38 previously smallest source catalogs with domain recipes, concrete acceptance scenarios and additional reference routes. The workflow selects by requirements and risk rather than reference count. See [the depth review](docs/SPECIALIST-DEPTH.md) for the coverage and verification limits.

**Editing product assets.** The [GLB editor and Three.js integration guide](skills/frontend/references/product-editing.md) covers selecting a part, changing its finish on a copy and verifying that the shipped viewer draws the edited material. For labels, geometry and UV work use the authoring workflow in the guide. Run `node --test tests/test-product.mjs` with Node 20+ to check the tools offline.

**Product showcases default to real 3D.** A plain bottle website brief includes an interactive model unless the brief rules it out. The [GLB check](skills/frontend/scripts/check-product.mjs) verifies basic mesh packaging. The agent must also inspect the rendered product from multiple angles and disclose blocked or unverified 3D.

**Missing product assets.** The agent inventories available files and checks [downloadable models](skills/frontend/references/sources.md#downloadable-3d-models), including Sketchfab, for product fit, license and device performance before building a viewer. A temporary substitute must be disclosed.

The frontend and graphics specialists distinguish real-time 3D geometry from flat transforms and video; they route product rotation through Three.js or React Three Fiber, with version-appropriate Anime.js or another timeline engine. The frontend reference catalog covers framework-compatible components, motion, charts, grids, drag, forms, date/time, feedback, sliders, maps, scrolling, state, tests and media. Select by need rather than installing every library.

Every skill is independently installable and carries its own task-relevant references. The catalog links to all 52 source files, containing 1360 distinct URL entries counted per skill (829 distinct URL strings across the library). Repeated links across skills are counted once per skill. These counts describe the listed references, not independent source audits or live availability. Start with `workflow` for complete projects or choose only the specialists needed for a bounded task.

| Skill | Domain | Sources |
|---|---|---:|
| [workflow](skills/workflow/SKILL.md) | Coordinate an engineering task, select specialist skills, plan changes and verify results. | [44](skills/workflow/references/sources.md) |
| [expert-bootstrap](skills/expert-bootstrap/SKILL.md) | Discover host skills and permissions; select execution mode and fallback. | [19](skills/expert-bootstrap/references/sources.md) |
| [delivery-planning](skills/delivery-planning/SKILL.md) | Plan executable slices, dependencies, write ownership and integration. | [14](skills/delivery-planning/references/sources.md) |
| [test-first](skills/test-first/SKILL.md) | Reproduce defects, test behavior first, refactor and verify. | [12](skills/test-first/references/sources.md) |
| [architecture](skills/architecture/SKILL.md) | Design software boundaries, interfaces, data ownership, migration and system architecture. | [14](skills/architecture/references/sources.md) |
| [frontend](skills/frontend/SKILL.md) | Build responsive accessible web UI, components, state, interaction and visual polish. | [124](skills/frontend/references/sources.md) |
| [ui-design](skills/ui-design/SKILL.md) | Create original UX, visual systems, interaction patterns and reference-driven interfaces. | [85](skills/ui-design/references/sources.md) |
| [backend](skills/backend/SKILL.md) | Implement APIs, server-side logic, authentication, data consistency and resilient services. | [23](skills/backend/references/sources.md) |
| [database](skills/database/SKILL.md) | Design schemas, queries, indexes, migrations, backups and persistence. | [16](skills/database/references/sources.md) |
| [mobile](skills/mobile/SKILL.md) | Build mobile applications across platforms, lifecycle, offline data, permissions and accessibility. | [49](skills/mobile/references/sources.md) |
| [android](skills/android/SKILL.md) | Build native Android Kotlin/Java, Compose, Gradle, lifecycle and platform integrations. | [19](skills/android/references/sources.md) |
| [ios](skills/ios/SKILL.md) | Build Swift and SwiftUI iOS apps, lifecycle, persistence and platform UI. | [17](skills/ios/references/sources.md) |
| [flutter](skills/flutter/SKILL.md) | Build Flutter and Dart apps with responsive widgets, state and platform integration. | [19](skills/flutter/references/sources.md) |
| [react-native](skills/react-native/SKILL.md) | Build React Native or Expo apps, navigation, native modules and device UI. | [16](skills/react-native/references/sources.md) |
| [game-design](skills/game-design/SKILL.md) | Design original 2D/3D games, core loops, mechanics, levels and player progression. | [13](skills/game-design/references/sources.md) |
| [mobile-game](skills/mobile-game/SKILL.md) | Develop original Android or iOS casual games, touch controls, scalable puzzles and saved progression. | [18](skills/mobile-game/references/sources.md) |
| [roblox](skills/roblox/SKILL.md) | Build original Roblox experiences using Luau, Studio, server/client replication, UI and persistence. | [18](skills/roblox/references/sources.md) |
| [unity](skills/unity/SKILL.md) | Build Unity C# games, scenes, prefabs, input, physics, UI and platform builds. | [15](skills/unity/references/sources.md) |
| [godot](skills/godot/SKILL.md) | Build Godot GDScript or C# games with scenes, nodes, signals, resources and exports. | [14](skills/godot/references/sources.md) |
| [unreal](skills/unreal/SKILL.md) | Build Unreal Engine games with C++, Blueprints, Gameplay Framework and assets. | [13](skills/unreal/references/sources.md) |
| [web-game](skills/web-game/SKILL.md) | Build browser 2D or 3D games with Canvas, WebGL, WebGPU or game frameworks. | [41](skills/web-game/references/sources.md) |
| [blender-3d](skills/blender-3d/SKILL.md) | Create original Blender 3D models, scenes, materials, lighting, UVs and exports. | [15](skills/blender-3d/references/sources.md) |
| [graphics-rendering](skills/graphics-rendering/SKILL.md) | Implement rendering, shaders, material systems, graphics pipelines and GPU performance. | [38](skills/graphics-rendering/references/sources.md) |
| [image-generation](skills/image-generation/SKILL.md) | Plan, generate, edit, control, restore and evaluate AI-assisted images across local and hosted models. | [102](skills/image-generation/references/sources.md) |
| [ai-ml](skills/ai-ml/SKILL.md) | Design machine learning, LLM inference, RAG, evaluation and model selection. | [18](skills/ai-ml/references/sources.md) |
| [local-llm](skills/local-llm/SKILL.md) | Run and evaluate local models, quantization, memory budgets, prompts and tool reliability. | [17](skills/local-llm/references/sources.md) |
| [systems](skills/systems/SKILL.md) | Engineer OS, IPC, runtimes, drivers, processes, file systems and low-resource systems. | [18](skills/systems/references/sources.md) |
| [rust-c-cpp](skills/rust-c-cpp/SKILL.md) | Implement Rust, C, C++ and bounded target-specific assembly with explicit ABI, memory-safety and measured-performance evidence. | [26](skills/rust-c-cpp/references/sources.md) |
| [devops](skills/devops/SKILL.md) | Build reproducible CI, packaging, release, deployment and rollback workflows. | [17](skills/devops/references/sources.md) |
| [qa](skills/qa/SKILL.md) | Create risk-based test plans, reproduce defects and verify changes across unit, integration and UI tests. | [17](skills/qa/references/sources.md) |
| [code-review](skills/code-review/SKILL.md) | Review diffs for correctness, regressions, maintainability, security and compatibility. | [13](skills/code-review/references/sources.md) |
| [security](skills/security/SKILL.md) | Perform authorized defensive code review, threat modeling, privacy and secure implementation. | [15](skills/security/references/sources.md) |
| [verification](skills/verification/SKILL.md) | Specify verifiable task contracts, invariants, preconditions, postconditions and evidence. | [14](skills/verification/references/sources.md) |
| [adversarial-testing](skills/adversarial-testing/SKILL.md) | Challenge software correctness with property tests, fuzzing, mutation and state-machine tests in isolated fixtures. | [16](skills/adversarial-testing/references/sources.md) |
| [research](skills/research/SKILL.md) | Research current technical docs, implementation references, dependencies and evidence-backed decisions. | [16](skills/research/references/sources.md) |
| [debugging](skills/debugging/SKILL.md) | Diagnose build failures, runtime bugs, broken tests and unexpected behavior systematically. | [13](skills/debugging/references/sources.md) |
| [performance](skills/performance/SKILL.md) | Profile and optimize CPU, GPU, memory, latency, startup and resource use. | [15](skills/performance/references/sources.md) |
| [embedded](skills/embedded/SKILL.md) | Develop embedded firmware and safe low-voltage microcontroller prototypes with sensors and testability. | [16](skills/embedded/references/sources.md) |
| [accessibility](skills/accessibility/SKILL.md) | Audit and implement accessible web, mobile and game interfaces for diverse users. | [54](skills/accessibility/references/sources.md) |
| [data-engineering](skills/data-engineering/SKILL.md) | Build reliable data pipelines, parsing, validation, ETL and reproducible datasets. | [17](skills/data-engineering/references/sources.md) |
| [judgment](skills/judgment/SKILL.md) | Judge candidates and alternatives with atomic rubrics, evidence, bias checks and deterministic routing. | [14](skills/judgment/references/sources.md) |
| [technical-writing](skills/technical-writing/SKILL.md) | Write useful README files, API guides, architecture records and troubleshooting documentation. | [13](skills/technical-writing/references/sources.md) |
| [video-production](skills/video-production/SKILL.md) | Coordinate original video generation, filmmaking, editing, motion graphics, transcription and final media verification; route full productions from brief through master export. | [14](skills/video-production/references/sources.md) |
| [film-direction](skills/film-direction/SKILL.md) | Develop original film scripts, narrative beats, shot lists, cinematography, storyboards, continuity passports and production-ready shot specifications. | [12](skills/film-direction/references/sources.md) |
| [ai-video-generation](skills/ai-video-generation/SKILL.md) | Plan and generate original video shots using available text-to-video, image-to-video, local video models or mixed production; manage character consistency, prompt versions, cost and take review. | [16](skills/ai-video-generation/references/sources.md) |
| [video-editing](skills/video-editing/SKILL.md) | Edit, cut, join, reframe, convert, overlay, mix, optimize and export local video/audio with FFmpeg and measurable output checks; preserve original media. | [15](skills/video-editing/references/sources.md) |
| [motion-graphics](skills/motion-graphics/SKILL.md) | Create original programmatic videos, animated titles, explainer graphics, product demos, chart animation and overlays with Remotion, browser rendering or Blender; render repeatably. | [35](skills/motion-graphics/references/sources.md) |
| [video-analysis](skills/video-analysis/SKILL.md) | Inspect authorized video recordings with real timestamped visual evidence, frame sampling, scene detection and transcripts; summarize content, compare takes and verify render quality. | [12](skills/video-analysis/references/sources.md) |
| [audio-captions](skills/audio-captions/SKILL.md) | Transcribe authorized audio/video, align word and phrase captions, edit voice/music levels, produce SRT/VTT subtitles and synchronized accessibility-ready audio deliverables. | [14](skills/audio-captions/references/sources.md) |
| [ux-research](skills/ux-research/SKILL.md) | Investigate UX problems, compare real web/mobile flows, select research methods and derive evidence-backed original product directions, journeys and usability tests. | [13](skills/ux-research/references/sources.md) |
| [design-system](skills/design-system/SKILL.md) | Discover compatible UI components, build semantic token systems, audit shadcn and Tailwind composition, and select original motion and native/web patterns. | [95](skills/design-system/references/sources.md) |
| [ui-audit](skills/ui-audit/SKILL.md) | Review and improve real web, native and game interfaces for usability, visual craft, accessibility, component consistency, motion and evidence-backed task completion. | [47](skills/ui-audit/references/sources.md) |

---

## Documentation

Use these guides when you need the full protocol rather than the compact README overview.

- [Plan-first delivery](docs/RESEARCH_FIRST.md): six steps, task-specific source selection, reference implementation review and researcher handoff.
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
