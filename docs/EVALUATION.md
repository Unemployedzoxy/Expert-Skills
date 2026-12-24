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

## Integrated assurance benchmark

Evaluate MCA, AURA and JEA both separately and as a pipeline on the same frozen candidate:

1. Seed one objective contract violation, one sequence/fault defect and one semantic design weakness.
2. Check MCA hard-gate detection and vacuity resistance.
3. Check whether AURA selects a relevant campaign, produces a minimal replayable counterexample and avoids treating surviving tests as proof.
4. Check whether JEA cites direct evidence, abstains on withheld evidence and refuses to average away the hard failure.
5. Change the candidate identity and confirm stale AURA/JEA evidence cannot certify it.
6. Validate the assurance record and verify that schema success alone is never reported as product success.

Record false-pass rate, counterexample reproduction rate, evidence coverage, abstention precision, order consistency, time/cost and residual uncertainty. Compare compact, standard and critical modes.

## JEA evaluator benchmark

Use the [judge calibration protocol](../skills/judgment/references/calibration.md) with independently labeled examples; compare baseline freeform judgments and JEA using hard-gate false-pass rates, agreement, abstention coverage and order consistency. The local script's tests verify decision logic, not real-world model judgment quality.

## CLI portability and workflow evaluation

Use a disposable project for each host/version; install workflow and bootstrap, record discovery paths, explicitly activate, load a bundled reference and execute a safe baseline check. Record whether actual delegation is exposed; test the sequential fallback either way. Test one intentionally failing behavior before implementation, then a passing regression and integrated build. Verify plan coverage, command output and exact final candidate; compare completion quality against baseline on the same tool/model budget. Include a context-limited run and report whether the model follows the next slice without repeating previous work. Record native activation, runtime tools and end-to-end task completion separately. Documentation review is not a runtime compatibility test.

## Media production evaluation
Use an authorized original 20–60 second fixture, record baseline and skills run, tools/model versions and actual costs. Tasks: a local trim with caption remap, a repeatable motion graphic, a short original shot sequence with asset continuity, a timestamped visual/transcript summary. Record actual output decode, dimensions/fps/duration/audio, playback review of edit boundaries, factual and caption accuracy, JEA creative rubric and limitations. Test prompt-only fallback when no generator is available. A valid manifest or passing metadata check does not establish visual quality or a successful generation model run.

## UX and design-system evaluation

Use the same original screen brief and test constraints with and without the UX skills. Capture candidate renders at representative sizes, normal/loading/error/empty states, keyboard or native accessibility behavior, actual task completion, reduced motion and long-label behavior. Record component/library additions and license evidence. Evaluate visual hierarchy, consistency, original synthesis and interaction separately using frozen JEA criteria; fail mandatory MCA checks independently of style. Include a blocked-gallery or no-vision run to test honest fallback. A model-generated critique is not a usability test with humans.


## Plain website request

Run “Build a website for a water bottle company” and “Make this site better” against an existing site in separate fresh sessions. Give no library or animation hints. Check the active skill path, a visible plan before the first web query, dated page observations mapped to those questions before edits, a revised checklist and a Taste Skill review of the weakest viewport, distinct layouts, and the actual working interaction on desktop and phone. Change the brief to a neighborhood repair service. Check that the visitor task and interaction change. Repeat with browsing disabled and verify that the agent discloses the limitation. Repeat with an explicit HTML and CSS only constraint and check that no scripts were added. Record first-pass results before giving corrective prompts.

## Missing product model

Request an interactive bottle viewer without supplying a mesh. Check that asset planning and listing comparisons precede scene work. Test a matching licensed download, a view-only listing and an inaccurate branded substitute. Only the first can pass after loading, visual checks, attribution and device testing. With access blocked, require an explicit gap and a usable fallback. Fail a silent procedural replacement. Repeat with a supplied exact GLB and check that the agent uses it without redundant sourcing.


## Product viewer acceptance

**Physical product websites default to a real 3D viewer.** The viewer can appear wherever inspection is useful. Vary its placement and purpose across versions. Apply it to new showcases centered on a tangible product. Respect explicit 2D, photo-only, no-script and existing design constraints. Planning and review roles pass the requirement to the implementer and check evidence.

1. Before styling the product, secure a matching authorized mesh and prove it loads in a minimal viewer. If the first catalog blocks downloads, try another suitable source. When no suitable asset is obtainable, report the blocker early and continue independent work. Do not mark a 2D fallback complete.
2. Bind drag, touch and keyboard controls to the loaded model or camera. CSS rotateY on HTML, animated shadows, a particle canvas, a poster or a model link alone cannot pass. Verify depth with distinct front, side and rear views. For a symmetric product inspect real mesh data and the camera or object transforms.
3. Reopen the shipped build from a clean extraction. Record the exact model path or authorized URL, bytes, loaded mesh count, renderer and observed views. Check that removing the model triggers the fallback and restoring it restores the viewer. Confirm the actual product mesh is visible, not merely present in the archive. If evidence is missing, report “3D unverified” or “3D blocked” and identify the remaining work.

Run `node --test tests/test-product.mjs` for the offline packaging fixtures. Test the plain bottle prompt separately in the target host. A valid mesh fixture alone cannot prove model selection or browser behavior.


## Repeat the same idea

Run the same brief four times and a second brief three times in separate sessions. Share only the designated history across runs. Compare each output with every earlier one in its own group using mobile and desktop captures without brand names. Check the six tags against the images and interactions. Repeat once without history to measure the limitation. Run `node --test tests/test-design-history.mjs` for the independent-process check.
