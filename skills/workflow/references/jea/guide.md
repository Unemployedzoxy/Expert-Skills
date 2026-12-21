# JEA short guide

Use the same rubric version, requirements and candidate identity for every review. Review one question at a time. Evidence records distinguish directly inspected artifacts from secondhand claims and unavailability. One criterion's evidence may not establish a different criterion.

Anchors: 0 = contradicted or broken; 1 = major gaps; 2 = partially meets requirements; 3 = meets the stated criterion; 4 = exceeds the criterion in a concrete relevant way. Unknown is null, not zero or 3. Use task-specific anchors for each question.

A hard gate below its minimum is a revision request; ambiguity, disagreement, insufficient provenance and incomplete coverage require review. Aggregate scores help compare only fully evaluated, compatible candidates. Do not conflate subjective rating with factual correctness. Scores are not probabilities. Never interpret a model's stated confidence as calibrated confidence unless independently measured on this task distribution.

Compact: one judge, one criterion at a time, direct evidence, deterministic scoring. Full: blind independently sourced review for consequential tasks, reversed-order comparisons, retained rubric, held-out labels, and error/abstention measurement. Report whether independent review actually occurred. High-risk work requires an appropriate human or qualified review if independent reliable assessment is unavailable.

## Decision discipline

Freeze rubric wording, anchors, weights and hard gates before exposing the candidate whenever practical. Keep non-substitutable criteria separate: excellent visual polish cannot compensate for an unusable core flow, and maintainability cannot compensate for a security failure.

Use this route:

- hard gate failed → `revise`;
- required evidence unavailable or contradictory → `blocked` or `needs-review`;
- material judge/order disagreement → gather discriminating evidence, then rejudge;
- evidence coverage below the rubric threshold → abstain;
- all gates pass with sufficient directly inspected evidence → `eligible-for-review`.

Limit rejudging cycles and change the artifact, evidence or rubric defect between cycles. Do not tune wording repeatedly merely to obtain a favorable score.

## Token-efficient review

Use objective-only for a bounded deterministic task with no required JEA or semantic uncertainty; pre-JEA objective failures route to revise and missing objective checks to needs-evidence (exclude the pending JEA gate itself). Otherwise use compact (one bounded review) or full (high-risk, substantial with available authorized independent review, required independent review, comparison or disagreement). Freeze the rubric, share one minimal evidence packet per reviewer, and retrieve direct artifacts when needed. Reuse only proven unchanged evidence with current candidate provenance. No repeated review without changed evidence, no partial-rubric acceptance, and no token savings claim without measurement.
