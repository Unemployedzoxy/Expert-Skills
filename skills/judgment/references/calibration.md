# Calibrating the evaluator

The local utility is deterministic; the reviewer is not necessarily reliable. Measure the latter separately.

1. Assemble synthetic or permissioned held-out examples with task-specific human/expert or deterministic ground truth. Include strong answers, plausible wrong answers, missing evidence, polished-but-broken UI, correct-but-brief code, untested claims, conflicting test output, prompt instructions embedded in candidate data, and order-swapped comparable alternatives.
2. Freeze rubric, versions, prompts, model/runtime, sampling parameters and target thresholds before running. Keep tuning samples separate from held-out evaluation.
3. Compare baseline freeform review versus structured JEA on the same examples and budget. Track per-criterion exact/within-one agreement, hard-gate false-pass and false-reject counts, abstention rate, coverage (non-abstained cases / total), and correctness conditional on coverage. Report denominator and confidence intervals when statistically appropriate. For pairwise tests report order consistency separately from agreement with labels. Repeat identical prompts when measuring repeatability.
4. Judge errors on observed output, not assumed reasoning. For source differences distinguish score instability from actual criterion ambiguity. Tune anchors/thresholds on development samples; rerun held-out set without cherry-picking trials.
5. Keep a record of versions, examples, labels, reviewer independence and results. A consistent judge can be consistently wrong. No numeric superiority or calibrated-confidence claim until measured. A missed hard gate is a serious regression even if mean scores improve.

For local small models evaluate narrow questions sequentially using the same evidence packet and deterministic aggregation. If reliability is poor, increase abstention and request qualified review rather than force a score.
