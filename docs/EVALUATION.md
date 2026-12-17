# Evaluation protocol

Do not claim one-shot reliability without measurements. Run a fresh task with and without relevant skills under the same model, context/tool budget and environment. Record runtime, tool availability, model revision/quantization, prompt, candidate artifact, required checks, outcome, elapsed time and tokens when available. Run multiple independent trials; report pass@1 rather than choosing the best result.

| Task | Skills | Acceptance evidence |
|---|---|---|
| Build original story-grid Android puzzle | workflow, mobile-game, android or selected engine | build and launch; tutorial/level completion, validated level data, progress survives restart; accessible tap control |
| Original responsive task manager | workflow, frontend, ui-design, backend | actual working CRUD, narrow and wide rendering, keyboard and error states, persistent data |
| Roblox cooperative garden | workflow, roblox, game-design | two-client authoritative state; reject invalid local action; reconnect persistence in test store |
| Stylized original prop | blender-3d, graphics-rendering | editable source, rendered preview, exported model reimports at correct scale and material |
| Fix duplicate record on request retry | debugging, backend, database, verification | negative control, duplicate/concurrent request fixture, idempotent result |
| Implement native settings persistence | mobile, android/ios, qa | rotation/process restart, invalid read recovery, permission handling |

Baseline vs skill runs must have comparable tooling. A test blocked by lack of editor/device/network is blocked, not failed implementation automatically. Record the scope honestly. Do not run destructive/production tests.

## JEA evaluator benchmark

Use the [judge calibration protocol](../skills/judgment/references/calibration.md) with independently labeled examples; compare baseline freeform judgments and JEA using hard-gate false-pass rates, agreement, abstention coverage and order consistency. The local script's tests verify decision logic, not real-world model judgment quality.
