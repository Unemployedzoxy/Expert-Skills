# mobile-game: comprehensive execution playbook

## Decision and implementation

Choose stack by actual game genre, rendering needs, team tools, target device and export size. Use native Canvas/Compose for suitable turn-based puzzles, Godot/Unity for richer game scenes, Flame/libGDX where fit. Create a headless rule engine with board, legal moves, transitions, win/loss; renderer observes results and animations cannot change rule state. Validate every authored/generated level with solution replay or solver; define difficulty features and store stable level IDs. A story library contains chapters/pages, prose/art references and unlock rules separate from gameplay; use original licensed assets. Save atomic versioned progression, migrate old data and recover interrupted writes; make undo/restart consistent. Touch hitboxes, forgiving drag, no color-only cues, readable UI and alternate input. Measure low-tier device frame pacing, textures/audio, startup, resume, interruption, offline launch and memory. Construct one complete polished book/level loop then scale a validated content pipeline; no manual duplication of thousands of levels.

## Execution notes

For puzzles keep a headless solver independent of animations; generate a manifest with stable stage IDs, content version, difficulty and known solution/replay. Check invalid levels at build time, progress migrations, and pause/resume during transitions. Test 30/60 FPS behavior and density scaling.

## Integration and verification

- Identify the actual target, baseline, existing conventions, required inputs and expected observable outputs. Preserve unrelated work and configuration.
- For complex tasks decompose into coherent working slices; keep contracts stable and finish integration. Do not stop after a proposal, placeholder or scaffold if usable implementation was requested. Where tools allow, run the real build and exercise core paths. If a required dependency is unavailable, document the exact blocker and complete independent work.
- Apply relevant failure-path tests from the procedure in SKILL.md: include a normal case, boundary or interruption, and recovery/regression check where meaningful. Record exact evidence; scope and test depth depend on risk.
- Handoff: outcome, paths or artifacts, decisions and sources, observed check results, candidate revision, missing evidence and unresolved tradeoffs.
