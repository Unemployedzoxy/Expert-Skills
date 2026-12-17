# Validation

Run `python scripts/validate_catalog.py` from the repository root (Python 3.9+). It checks the subset of the Agent Skills format used here, expected resources, local Markdown links and schema JSON syntax. This is not equivalent to the official YAML/Agent Skills validator. See https://agentskills.io/specification for the normative format. Run the official validator and test installer discovery in a disposable project when tools are available. See [evaluation protocol](EVALUATION.md) for actual model and CLI testing.

Run `python -m unittest discover -s skills/judgment/tests -v` for JEA routing and evidence validation. These unit tests exercise synthetic cases and do not measure model-level judgment accuracy.