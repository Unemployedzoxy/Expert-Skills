# CLI setup and portability

Expert Skills is a collection of standalone Agent Skills, not a plugin. Start in the intended project. Install a currently supported Node.js version and inspect `npx skills --help` and `npx skills add --help` for the installed package's requirements and flags.

## Install by host

These project-scope examples use documented installer identifiers. Commands are single lines and work in a normal shell or PowerShell with Node.js installed; choose the one for your actual host. Review the installer confirmation and any existing same-name skills. Add relevant domain skills during selection.

| Host | Command |
|---|---|
| OpenCode | `npx skills add Unemployedzoxy/Expert-Skills --agent opencode` |
| Claude Code | `npx skills add Unemployedzoxy/Expert-Skills --agent claude-code` |
| Codex | `npx skills add Unemployedzoxy/Expert-Skills --agent codex` |
| Cursor | `npx skills add Unemployedzoxy/Expert-Skills --agent cursor` |
| Gemini CLI | `npx skills add Unemployedzoxy/Expert-Skills --agent gemini-cli` |
| GitHub Copilot | `npx skills add Unemployedzoxy/Expert-Skills --agent github-copilot` |
| Antigravity CLI | `npx skills add Unemployedzoxy/Expert-Skills --agent antigravity-cli` |
| Pi | `npx skills add Unemployedzoxy/Expert-Skills --agent pi` |
| Hermes | `npx skills add Unemployedzoxy/Expert-Skills --agent hermes-agent` |
| Qwen Code | `npx skills add Unemployedzoxy/Expert-Skills --agent qwen-code` |
| Cline | `npx skills add Unemployedzoxy/Expert-Skills --agent cline` |
| Roo Code | `npx skills add Unemployedzoxy/Expert-Skills --agent roo` |
| Windsurf | `npx skills add Unemployedzoxy/Expert-Skills --agent windsurf` |
| Droid | `npx skills add Unemployedzoxy/Expert-Skills --agent droid` |
| Amp | `npx skills add Unemployedzoxy/Expert-Skills --agent amp` |

For all 51 skills on one selected host, append `--skill "*"`. For compact install, append `--skill workflow --skill expert-bootstrap`. See the [README installation section](../README.md#install-and-download) for software, games, video, global, multi-client and manual-download options. A full project can also install `delivery-planning`, `test-first` and specific specialists if desired. Workflow already contains the core planning, test-first, host map and judgment resources.

See the [maintained installer host table](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) for exact project/global paths and additional clients. For unsupported clients (including custom local harnesses), copy the complete skill directory, including references/scripts, into the documented skill directory, or ask the model to read its SKILL.md explicitly. Do not guess a global directory. Avoid copying skill content into context all at once.

## Native activation and host-specific notes

- **OpenCode V1/V2:** use discovered skills and the native skill tool; the possible delegation and shell tool surfaces differ across versions. Confirm actual tools before invoking. Existing global workforce, bridge plugin, provider accounts and opencode.json must remain untouched. See [OpenCode skill docs](https://opencode.ai/docs/skills/).
- **Claude Code:** explicitly request workflow by its discovered name or use its native skill invocation. Use actual Agent/Skill/task tools only when available, following [Claude Code docs](https://code.claude.com/docs/en/skills).
- **Codex:** explicitly mention workflow, confirm discovered skill path; use available native skill/file loading. Delegate only through exposed agent tools and within permissions. See [Codex docs](https://developers.openai.com/codex/skills).
- **Cursor:** explicitly ask the agent to load workflow and confirm its path in the editor or CLI; inspect current [Cursor skill docs](https://cursor.com/docs/context/skills).
- **Gemini CLI:** inspect native skill listing and use activation when available; see [Gemini skill docs](https://geminicli.com/docs/cli/skills/).
- **GitHub Copilot:** inspect supported skill discovery and /skills help if available, then request workflow. See [Copilot skills docs](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills).
- **Antigravity, Pi, Hermes and Muse:** see [actual tool capability map](../skills/expert-bootstrap/references/hosts.md). Muse is a manual/native discovery path here; no installer ID assumed.
- **Other listed hosts:** use their native discovery and current tool interfaces. The installer supporting a host is not proof of every tool or runtime capability.

## Start prompt (any CLI)

> Load expert-bootstrap and workflow from Expert-Skills. Confirm actual host tools and skill paths. Then complete my task using the relevant specialists. Run the Researcher gate before production implementation: show a provisional plan with open questions, research current directions, inspect exact references by task and platform, refine the plan, list deliverables and checks, then execute with test-first checks, MCA, AURA and JEA as appropriate. Work sequentially if delegation is unavailable; never claim unrun checks or fake independence.

Optional persistent guidance: manually append the same short prompt to the existing host-specific project instructions file if supported. Do not replace AGENTS.md, CLAUDE.md, GEMINI.md or any other existing file. There is no automatic startup hook.

## Update safely

On installer versions supporting source filters, use `npx skills check --source Unemployedzoxy/Expert-Skills` and `npx skills update --project --source Unemployedzoxy/Expert-Skills` after reviewing scope and local edits. For global installations use `--global` on update. Confirm against the lock's actual source and installed help; older versions may not support scoped filters. Unfiltered commands can affect unrelated skills. If a scoped update is unsupported, reinstall the selected Expert-Skills entries from the reviewed repo/revision, with consent for replacements. Review installer security findings and decline unresolved critical warnings. When required, perform documented restart/reload yourself; session probes are read-only. Confirm discovered name, path and bundled reference access. Unrelated malformed local skill metadata must be repaired in its owning package, not by replacing global settings. See [security policy](../SECURITY.md).

## Runtime smoke test

In a disposable project: record host version, installed scope/path, activation result, a locally loaded reference, a safe tool invocation and delegation availability. If the skill is not discovered, explicitly read it or resolve the installation conflict. No native runtime smoke tests are implied by these documented mappings.

## MAW and native desktop checks

For multiagent work, use one lead and the same contract across roles. Plan and research, freeze interfaces, assign disjoint owners, integrate, test, challenge, review and retest. Dispatch only ready tasks. If the host cannot delegate, label the run sequential. Never claim independent approval from a single session.

When native UI verification is needed, assign one QA owner with the desktop lock. Use agent-desktop 1.4.1 only within the authorized scope. Check version, accessibility and state privacy before use. Use a private session, target one window, observe, perform one approved action and observe again. Never share refs, raw snapshots or desktop secrets. Stop on ambiguity or permission failure. Report sanitized before/after evidence bound to the candidate or mark the check blocked.

Use the workflow skill’s scripts/maw.mjs if installed. Otherwise follow the same protocol manually.
