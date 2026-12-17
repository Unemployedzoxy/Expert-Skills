# Research and design sources

## Typed decisions and judge limitations

| Source | Use |
|---|---|
| https://docs.typesafe.ai/introduction | Jev / System One: discrete questions, score and boolean-like decisions; compose their results in application code. Inspiration only, not an SDK dependency. |
| https://arxiv.org/abs/2306.05685 | MT-Bench / Arena: judge limitations including order, verbosity, self-preference and limited reasoning. |
| https://arxiv.org/abs/2406.07791 | Position bias: reverse alternative positions, distinguish preference consistency from validity. |
| https://arxiv.org/abs/2410.12784 | JudgeBench: objectively challenging knowledge, math, reasoning and coding pairs. |
| https://github.com/ScalerLab/JudgeBench | Dataset/code discovery; check license and current usage. |
| https://arxiv.org/abs/2608.26623 | AgentJudgeBench preprint: evaluating agent tool-call judges and the limits of structured rubrics. |
| https://github.com/danielgshea/jev-as-a-judge | Public experiment on Jev as an agent evaluator; inspect methodology and limits. |
| https://json-schema.org/ | Structured records and validation. |

These sources motivate the approach. No model weights, vendor implementation or experimental performance claims are imported. Check current docs before using any external service, and get authorization before transmitting project data. JEA has no external API requirement.
