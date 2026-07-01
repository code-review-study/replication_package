# RQ1 — Do visual overviews increase the average number of detected flaws?

> **Question.** Do visual overviews (**V**) increase the *average number of detected flaws* relative
> to the textual overview (**T**)?

**Answer: yes.** Visual overviews raise the average number of detected flaws by **+0.50 per task**
(95% CI [0.21, 0.79]), a medium-to-large within-subjects effect that holds across model forms and
exclusion thresholds — **with no statistically detectable difference in review time**.

## Design & measure

Within-subjects, Latin-square counterbalanced: each participant reviewed one notebook under **T** and
one under **V**. The outcome is the number of planted flaws detected per task, `n_flaws_found` ∈
{0, 1, 2} (each notebook has exactly two). All comparisons are **paired**.

**Eligibility.** Participants must self-rate their ML familiarity (1–6 scale) at **≥ 2**; two
participants below this threshold (p05, p06) are excluded, leaving **n = 24**. We take an
estimation-first stance — mean paired difference with a bootstrap 95% CI and paired effect sizes are
the headline; the Wilcoxon signed-rank *p* is secondary.

## Result

| Metric | Value |
| --- | --- |
| Mean flaws / task — **V** | **1.67** |
| Mean flaws / task — **T** | **1.17** |
| Mean paired difference (V − T) | **+0.50** |
| Bootstrap 95% CI | [0.21, 0.79] |
| Cohen's *d_z* | 0.69 (medium–large) |
| Matched-pairs rank-biserial *r* | 0.75 |
| Wilcoxon signed-rank *p* | 0.005 |
| Participants up / tie / down | 13 / 9 / 2 |
| Caught **both** flaws — V vs T | 67% vs 29% |

The entire 95% CI lies above zero, so V reliably increases detection.

![RQ1 — detection accuracy by condition](figures/rq1_detection_accuracy.png)

## Robustness

**Three model forms agree.** Beyond the paired test, the V − T (`condition_v`) effect holds across
specifications on the primary sample (n = 24):

| Model | Outcome | V − T effect | 95% CI | *p* |
| --- | --- | --- | --- | --- |
| Linear mixed model | flaws/task (0–2) | +0.50 flaws | [0.22, 0.78] | <0.001 |
| Ordinal logistic | flaws/task (ordered) | OR 5.51 | [1.63, 18.59] | 0.006 |
| Complete detection (GEE logistic) | would deploy a correct model | OR 5.02 | [1.50, 16.79] | 0.009 |

The **complete-detection** row is the deployment-relevant one: catching *both* planted flaws means the
reviewer identified every issue and would therefore fix them and ship a **correct** model — that share
rose from **29% (T) to 67% (V)**. The mixed model adjusts for notebook and order; the ordinal model
respects the ordered {0,1,2} outcome; the GEE clusters the two sessions per participant. The mixed
model's fixed effects explain 18% of the variance in detection (marginal *R²* = 0.18; conditional
*R²* = 0.33 with the participant random intercept).

**Order split (between-subjects).** A participant's V and T tasks sit at different *positions*, so we
also compare V vs T within each session position (independent groups, 12 per cell). Both positions
show the V advantage in the same direction (+0.42 and +0.58, *d* ≈ 0.7–1.1), ruling out an
order/learning trend; the second-session split reaches significance (*p* = 0.016), the first does
not (*p* = 0.148) at this n.

| Session | V mean (n) | T mean (n) | diff (V−T) | Mann–Whitney *p* | Cohen's *d* |
| --- | --- | --- | --- | --- | --- |
| order 1 (first) | 1.58 (12) | 1.17 (12) | +0.42 | 0.148 | 0.67 |
| order 2 (second) | 1.75 (12) | 1.17 (12) | +0.58 | 0.016 | 1.12 |

**Eligibility-threshold sensitivity.** The ML ≥ 2 cut is one analyst choice. Refitting the mixed model
at every threshold — including no exclusion — shows the effect is not an artifact of it.

| Sample | n | `condition_v` (flaws) | 95% CI | *p* |
| --- | --- | --- | --- | --- |
| none (all participants) | 26 | +0.39 | [0.09, 0.69] | 0.010 |
| ML ≥ 2 (primary) | 24 | +0.50 | [0.22, 0.78] | <0.001 |
| ML ≥ 3 | 22 | +0.49 | [0.19, 0.79] | 0.001 |
| ML ≥ 4 | 21 | +0.45 | [0.13, 0.77] | 0.005 |

## Effects across all outcomes

The forest standardises **every** regression to Cohen's *d* so detection and timing effects share one
axis (continuous outcomes: the condition coefficient on the z-scored outcome; the two logistic
detection models converted from log-odds). Bars are amber where the 95% CI excludes zero, grey
otherwise.

![RQ1 — standardized effects forest](figures/rq1_effects_forest.png)

| Group | Model / outcome | Cohen's *d* | 95% CI | *p* |
| --- | --- | --- | --- | --- |
| Detection | Flaws detected — linear mixed | 0.82 | [0.36, 1.27] | <0.001 |
| Detection | Flaws detected — ordinal logistic | 0.94 | [0.27, 1.61] | 0.006 |
| Detection | Complete detection — GEE logistic | 0.89 | [0.22, 1.56] | 0.009 |
| Timing | Time to first flaw | −0.13 | [−0.57, 0.32] | 0.581 |
| Timing | Time to second flaw\* | −0.60 | [−0.95, −0.24] | 0.001 |
| Timing | Time to finish | 0.15 | [−0.21, 0.50] | 0.415 |
| Timing | Effective finish (finish or 2nd flaw, whichever first) | −0.20 | [−0.60, 0.20] | 0.328 |

\* Conditional subsample (n = 22): restricted to sessions that caught **both** flaws with a usable
BEGIN timestamp. The negative sign means V reviewers reached the second flaw *faster*.

All three detection effects are large and significant. The timing picture is more limited: for total
time to finish and the effective finish, the V−T difference is small and **not statistically
distinguishable from zero**, so this study **neither demonstrates nor rules out** a time cost (or
saving) for overall review — that comparison is inconclusive, not evidence of equivalence. The one
timing outcome that does reach significance runs *in V's favour*: among reviewers who caught both
flaws, V reached the second one sooner. In short, visual overviews clearly increase detection, with
**no evidence that they slow reviewers down**.

## Reproduce

`analysis.ipynb` is self-contained — Run All. It reads only `data/anonymized/sessions.csv` and
`data/anonymized/demographics.csv` (the ML-familiarity eligibility filter), recomputes every number
above, and regenerates both figures (`figures/rq1_detection_accuracy.png`,
`figures/rq1_effects_forest.png`).
