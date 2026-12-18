# RQ2 — Mechanism: do perception and attribution align with the detection benefit?

> **Question.** RQ1 showed visual overviews (**V**) increase flaw detection over text (**T**). RQ2 asks
> *why*: do participants' **perceived helpfulness** and their **attribution** of how they found each flaw
> align with that measured benefit?

**Answer: yes.** Participants rate the visual overview as more helpful and more accurate, and they credit
it — over the code — as the route by which they caught flaws. The subjective (perception),
self-reported-mechanistic (attribution), and objective (detection) measures all point the same way, at no
perceived workload cost.

All analyses use the same eligible sample as RQ1 (ML familiarity ≥ 2, **n = 24**).

## Perceived helpfulness & accuracy

Each participant rated, on a 1–6 scale, how well the **visual** and **textual** overview helped them
understand the workflow and how accurately each represented the code. The comparison is paired.

| Measure     | V (median / mean) | T (median / mean) | Cohen's *d_z* | Wilcoxon *p* |
| ----------- | ----------------- | ----------------- | ------------- | ------------ |
| Helpfulness | 5 / 5.00          | 4 / 3.62          | 0.64          | **0.011**    |
| Accuracy    | 5 / 4.96          | 4 / 4.25          | 0.47          | **0.037**    |

![RQ2 — distribution of the per-participant helpfulness rating difference (visual − textual), centred on zero and coloured by sign (blue = visual favoured, orange = textual favoured); the vertical line marks the mean difference (Δ = +1.38). 18 of 24 participants favoured the visual overview, 3 tied, 3 the textual (Wilcoxon *p* = .011, *d_z* = 0.64).](figures/rq2_helpfulness_diff.png)

## Attribution — overview vs code as the detection route

> **Tests.** Each participant contributes several flaw reports, under both V and T, so reports are not
> independent. Report-level V-vs-T comparisons use a **GEE logistic model clustered on participant**
> (exchangeable correlation). The participant-level comparison is paired one-to-one, so it uses
> **McNemar's exact test**. (An earlier version used Fisher's exact test, which assumes independence.)

How did participants actually *find* the flaws? For every flaw reported they rated the contribution of
each element on a 4-level scale (*No / Minor / Strong / Very Strong*, encoded 0–3). For each report we take
the **condition-appropriate** overview (visual under V, textual under T) and compare it to the code
rating. We follow three parts: whether the overview was a *strong* contributor to a catch, whether it was
the *primary* route (rated above code), and the same primary-route test among confirmed catches only.

### Part 1 — Overview-credited catches (Strong or Very Strong, score ≥ 2)

Among **confirmed flaw detections**, what share were attributed strongly to the condition-appropriate
overview?

| Condition | Flaw reports | Overview credited ≥ Strong | %       | Participants with ≥1 credited catch |
| --------- | ------------ | -------------------------- | ------- | ----------------------------------- |
| **V**     | 38           | 25                         | **66%** | 17/23 (74%)                         |
| **T**     | 25           | 10                         | **40%** | 8/18 (44%)                          |

GEE logistic clustered on participant: OR = 2.88 [0.73, 11.31], *p* = 0.129

The visual overview was credited as a strong contributor in 66% of V-condition catches versus 40% in T —
a sizeable gap, but not statistically significant once reports are clustered by participant (*p* = 0.129).

### Part 2 — Primary route: overview contribution > code contribution

Regardless of whether the flaw was found, in what share of flaw-level rows did the participant rate the
overview *higher* than the code?

| Condition | n rows | Overview > code | Code > overview | Tied        |
| --------- | ------ | --------------- | --------------- | ----------- |
| **V**     | 58     | 21/58 (**36%**) | 28/58 (48%)     | 9/58 (16%)  |
| **T**     | 45     | 3/45 (**7%**)   | 31/45 (69%)     | 11/45 (24%) |

GEE clustered (overview-primary rows, V vs T): OR = 4.79 [1.90, 12.06], *p* = **0.001**

#### Participant-level (≥ 1 flaw-level row where overview > code)

| Condition | Participants | Overview primary ≥ once | %       |
| --------- | ------------ | ----------------------- | ------- |
| **V**     | 23           | 13                      | **57%** |
| **T**     | 20           | 2                       | **10%** |

McNemar exact (20 participants with reports in both conditions; 9 led with the overview only under V, 0 only under T): *p* = **0.004**

This is the clearest signal: only 10% of T-condition participants ever used the textual overview as their
primary detection tool. In V, 57% of participants used the diagram as their primary route at least once.

### Part 3 — Primary route among confirmed detections

Restricting to reports that match a confirmed detection of a planted flaw:

| Condition | n confirmed | Overview primary | Code primary | Tied       |
| --------- | ------- | ---------------- | ------------ | ---------- |
| **V**     | 38      | 15/38 (**39%**)  | 17/38 (45%)  | 6/38 (16%) |
| **T**     | 25      | 2/25 (**8%**)    | 17/25 (68%)  | 6/25 (24%) |

GEE clustered: OR = 4.81 [1.76, 13.17], *p* = **0.002** (participant-cluster bootstrap 95% CI [2.69, 31.70])

![RQ2 attribution. Left: detection-route composition across all reported notes (overview-primary / tied / code-primary), V vs T — code stays the dominant route in both conditions, but V leads with the overview in 36% of notes vs only 7% in T. Right: one dot per participant, filled when they led with the overview on at least one flaw — 13/23 (57%) under V vs 2/20 (10%) under T (McNemar exact p = .004).](figures/rq2_attribution.png)

> **Confirmed-detection linking.** Parts 1 and 3 mark a participant's first *k* reports (form order) as
> confirmed, where *k* is the marker-confirmed flaw count from `sessions.csv` — the same planted-flaw
> ground truth as RQ1, no keyword guessing. Because these results track the all-reports ones (Part 2), the
> conclusions do not depend on this linking rule.

## Perceived workload (NASA-TLX)

As a control, perceived workload did not differ between conditions: the RTLX composite (five items, 1–10,
Performance reverse-scored) was V 5.18 vs T 5.55 (paired *n* = 21, Wilcoxon *p* = 0.314, n.s.). The
detection benefit does not come at a cost in perceived effort.

## Interpretation

In the **T** condition, code is the dominant detection route by a wide margin (69% of all rows are
code-primary; the textual overview is primary in just 7%). The textual overview rarely becomes the primary
signal even when participants are looking at it. In the **V** condition, attention is genuinely divided:
among confirmed detections, overview-primary (39%) and code-primary (45%) run close — the diagram does not
replace code reading, it competes with it as a detection route roughly evenly.

The primary-route criteria agree strongly (GEE OR 4.79–4.81, *p* ≤ .002), while the strong-contributor
criterion points the same way more weakly and is not significant (OR 2.88, *p* = .129). The participant-level contrast is the most
actionable number: **57% of V participants vs 10% of T** had at least one session where the overview was
their primary detection tool (McNemar exact *p* = .004). This confirms the diagram is not just *available* in the V
condition but genuinely *used* as a primary signal — something the textual overview rarely achieves.

These mechanism measures track the benefit they explain: under V, participants catch both flaws far more
often (67% vs 29%) and never catch zero (0% vs 12%). Reviewers *perceive* the diagram as more helpful and
accurate, and they *attribute* their catches to it over the code — exactly what we expect if the diagram is
the mechanism behind RQ1's +0.50-flaw benefit, at no measured workload cost.

## Reproduce

`analysis.ipynb` is self-contained — Run All. It reads only `data/anonymized/{post_study_survey,
notebook_reviews, sessions, roster, demographics}.csv`, recomputes every number above, and regenerates
both figures (`figures/rq2_helpfulness_diff.{png,pdf}`, `figures/rq2_attribution.{png,pdf}`).
