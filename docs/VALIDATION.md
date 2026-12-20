# Validation

Run `python scripts/validate_catalog.py` from the repository root (Python 3.9+). It checks the subset of the Agent Skills format used here, expected resources, local Markdown links and schema JSON syntax. This is not equivalent to the official YAML/Agent Skills validator. See https://agentskills.io/specification for the normative format. Run the official validator and test installer discovery in a disposable project when tools are available. See [evaluation protocol](EVALUATION.md) for actual model and CLI testing.

Run `python -m unittest discover -s skills/judgment/tests -v` for JEA routing and evidence validation. These unit tests exercise synthetic cases and do not measure model-level judgment accuracy.
Run `python -m unittest discover -s skills/delivery-planning/tests -v` for dependency, requirement coverage and path overlap checks. Run `python skills/delivery-planning/scripts/validate_plan.py skills/delivery-planning/references/example-plan.json` to exercise the sample. The utility does not run commands, inspect symlinks, verify real file ownership or prove project behavior.

[CLI setup](CLI_SETUP.md) describes native discovery and real host smoke tests. Documentation-derived compatibility is not tested runtime compatibility.

Run `python -m unittest discover -s skills/video-production/tests -v` for the primary-picture manifest and media checks, and the local synthetic FFmpeg smoke test (skips if binaries are missing). See [media verification](../skills/video-production/references/verification.md) for real-file commands and manual review boundaries.

## Security regression checks

Run `python scripts/validate_security.py` and `python -m unittest discover -s tests -v`. These offline checks cover the known domain typo, malformed/reference URLs and required trust-boundary statements in standalone skills and reference catalogues. They do not detect all prompt injection or test real agent compliance. GitHub Actions runs them together with structural validation; consult [SECURITY.md](../SECURITY.md) for manual review and independent scanner guidance.

## Research-first instruction regressions

The root test suite also checks the ordered five-stage gate and per-domain evidence lens in every standalone skill, Mobbin-first routing and fallback in visual skills, and identical bundled researcher briefs. These assertions verify the prompt structure, not real agent behavior. Test actual CLI/model compliance with the evaluation protocol.
