---
name: expert-bootstrap
description: Start or resume an Expert Skills session on any supported coding CLI or local harness; discover skills and actual host tools, route the task and avoid configuration conflicts.
---

# Expert session bootstrap

Use when starting a substantial task, changing CLI, installing/updating skills or resuming work after context loss. This is an explicit skill, not an automatic startup hook.

1. Identify project root, current branch/dirty state if Git exists, requested action, host version if known, and actual tools.
2. Locate the installed skill directories via native discovery. Resolve name collisions by confirming the intended source and path. Do not modify global settings.
3. Load workflow for broad projects; for a small task choose one relevant domain skill. For complex work use delivery-planning and test-first if installed, or workflow's bundled equivalents.
4. Select the smallest suitable procedure: compact for local/context-limited models; full for material design decisions; complete-project for integrated multi-feature work.
5. Follow the actual host tool interfaces using the [host map](references/hosts.md). Delegate only if permitted and available, or work sequentially. Keep a live checklist and evidence.
6. Resume from current project records and diff; do not repeat completed steps unless evidence is stale.

## Resources

- [Quick guide](references/guide.md)
- [Execution playbook](references/implementation.md)
- [Host map](references/hosts.md)
- [Source library](references/sources.md)

## Completion

State what was actually loaded, current scope, available tools and fallbacks. Then perform the requested task; bootstrap alone is not completion.
