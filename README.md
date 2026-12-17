# Expert Skills

Portable, verification-first skill instructions for coding agents. Each skill works independently and can be followed sequentially; delegation depends on your host's capabilities.

## Install

From your project directory, with Node.js installed:

```sh
npx skills add Unemployedzoxy/Expert-Skills
```

Select the skills and supported agent in the interactive prompts. Inspect the repository and the installer before running third-party code. Project scope is recommended; use `-g` only if you intend a global install. Install a specific skill using `--skill mobile-game`.

Check and update installed skills using `npx skills check` and `npx skills update`; inspect local modifications and verify installed content afterward. Exact CLI behavior can change; consult [the CLI documentation](https://github.com/vercel-labs/skills/blob/main/docs/commands.md). If your host does not support the installer, copy the desired skill directory into its documented skills location, preserving its references.

## Catalog

- [workflow](skills/workflow/SKILL.md) — Coordinate an engineering task, select specialist skills, plan changes and verify results.
- [architecture](skills/architecture/SKILL.md) — Design software boundaries, interfaces, data ownership, migration and system architecture.
- [frontend](skills/frontend/SKILL.md) — Build responsive accessible web UI, components, state, interaction and visual polish.
- [ui-design](skills/ui-design/SKILL.md) — Create original UX, visual systems, interaction patterns and reference-driven interfaces.
- [backend](skills/backend/SKILL.md) — Implement APIs, server-side logic, authentication, data consistency and resilient services.
- [database](skills/database/SKILL.md) — Design schemas, queries, indexes, migrations, backups and persistence.
- [mobile](skills/mobile/SKILL.md) — Build mobile applications across platforms, lifecycle, offline data, permissions and accessibility.
- [android](skills/android/SKILL.md) — Build native Android Kotlin/Java, Compose, Gradle, lifecycle and platform integrations.
- [ios](skills/ios/SKILL.md) — Build Swift and SwiftUI iOS apps, lifecycle, persistence and platform UI.
- [flutter](skills/flutter/SKILL.md) — Build Flutter and Dart apps with responsive widgets, state and platform integration.
- [react-native](skills/react-native/SKILL.md) — Build React Native or Expo apps, navigation, native modules and device UI.
- [game-design](skills/game-design/SKILL.md) — Design original 2D/3D games, core loops, mechanics, levels and player progression.
- [mobile-game](skills/mobile-game/SKILL.md) — Develop original Android or iOS casual games, touch controls, scalable puzzles and saved progression.
- [roblox](skills/roblox/SKILL.md) — Build original Roblox experiences using Luau, Studio, server/client replication, UI and persistence.
- [unity](skills/unity/SKILL.md) — Build Unity C# games, scenes, prefabs, input, physics, UI and platform builds.
- [godot](skills/godot/SKILL.md) — Build Godot GDScript or C# games with scenes, nodes, signals, resources and exports.
- [unreal](skills/unreal/SKILL.md) — Build Unreal Engine games with C++, Blueprints, Gameplay Framework and assets.
- [web-game](skills/web-game/SKILL.md) — Build browser 2D or 3D games with Canvas, WebGL, WebGPU or game frameworks.
- [blender-3d](skills/blender-3d/SKILL.md) — Create original Blender 3D models, scenes, materials, lighting, UVs and exports.
- [graphics-rendering](skills/graphics-rendering/SKILL.md) — Implement rendering, shaders, material systems, graphics pipelines and GPU performance.
- [ai-ml](skills/ai-ml/SKILL.md) — Design machine learning, LLM inference, RAG, evaluation and model selection.
- [local-llm](skills/local-llm/SKILL.md) — Run and evaluate local models, quantization, memory budgets, prompts and tool reliability.
- [systems](skills/systems/SKILL.md) — Engineer OS, IPC, runtimes, drivers, processes, file systems and low-resource systems.
- [rust-c-cpp](skills/rust-c-cpp/SKILL.md) — Implement Rust, C and C++ native code, FFI, ABI, memory and performance.
- [devops](skills/devops/SKILL.md) — Build reproducible CI, packaging, release, deployment and rollback workflows.
- [qa](skills/qa/SKILL.md) — Create risk-based test plans, reproduce defects and verify changes across unit, integration and UI tests.
- [code-review](skills/code-review/SKILL.md) — Review diffs for correctness, regressions, maintainability, security and compatibility.
- [security](skills/security/SKILL.md) — Perform authorized defensive code review, threat modeling, privacy and secure implementation.
- [verification](skills/verification/SKILL.md) — Specify verifiable task contracts, invariants, preconditions, postconditions and evidence.
- [adversarial-testing](skills/adversarial-testing/SKILL.md) — Challenge software correctness with property tests, fuzzing, mutation and state-machine tests in isolated fixtures.
- [research](skills/research/SKILL.md) — Research current technical docs, implementation references, dependencies and evidence-backed decisions.
- [debugging](skills/debugging/SKILL.md) — Diagnose build failures, runtime bugs, broken tests and unexpected behavior systematically.
- [performance](skills/performance/SKILL.md) — Profile and optimize CPU, GPU, memory, latency, startup and resource use.
- [embedded](skills/embedded/SKILL.md) — Develop embedded firmware and safe low-voltage microcontroller prototypes with sensors and testability.
- [accessibility](skills/accessibility/SKILL.md) — Audit and implement accessible web, mobile and game interfaces for diverse users.
- [data-engineering](skills/data-engineering/SKILL.md) — Build reliable data pipelines, parsing, validation, ETL and reproducible datasets.
- [technical-writing](skills/technical-writing/SKILL.md) — Write useful README files, API guides, architecture records and troubleshooting documentation.

## Using smaller models

The numbered procedure is the compact path: provide one skill and one concrete task at a time, keep context focused and verify each result. The additional guidance is optional. Small-model compatibility is a design goal, not a measured guarantee. No model or CLI has been benchmarked with this catalog yet.

## Workflow and limitations

Start with `workflow` for a multi-step project, then select the specialists needed. These are instructions, not executable agents: they cannot create subagents, tools, permissions, tests or proof engines. Record actual checks, results and limitations. Do not claim unrun tests passed. Research references are starting points; check current documentation, version and license before reuse. Commercial games and interfaces are inspiration for original work, not assets or layouts to reproduce.

## Origins and license

The catalog builds on ideas from [Multiagent Workflow](https://github.com/Unemployedzoxy/Multiagent-Workflow), including its verification-first process and original skill roster. LGPL-3.0-only; see [LICENSE](LICENSE). Reference links are not bundled or endorsed dependencies.
