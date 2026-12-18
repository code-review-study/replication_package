# Replication Package — Do Visual Overviews Help Developers Detect Flaws in AI-Generated ML Code?

Self-contained package to reproduce the three research questions of a within-subjects user study
(**n = 24**). Participants reviewed AI-generated Jupyter notebooks containing intentionally planted
methodological flaws under two conditions — **T (Text overview)** vs **V (Visual overview / diagram)** —
and decided whether the code was fit for deployment.

## What's here

```
replication-package/
├── README.md
├── requirements.txt
├── data/anonymized/         # all inputs (anonymized, no PII)
└── findings/
    ├── RQ1/  analysis.ipynb + findings.md + figures/   # detection benefit
    ├── RQ2/  ...                                        # mechanism (perception & attribution)
    └── RQ3/  ...                                        # qualitative perceptions
```

Each `findings/RQ*/` folder is standalone: `analysis.ipynb` regenerates every number and figure,
`findings.md` is the written write-up, `figures/` holds the pre-built PNG/PDF outputs.

## Research questions & headline results

- **RQ1 — does V increase flaws detected?** Yes: **+0.50 flaws/task** (95% CI [0.21, 0.79], medium-to-large
  paired effect; primary binomial GLMM OR = 3.58 per flaw, 95% CI [1.38, 9.29], p = 0.009), with **no detectable difference in review time**.
- **RQ2 — mechanism.** Participants rate V as more helpful and more accurate, and credit the overview (over
  the code) as the route by which they caught flaws — subjective, self-reported-mechanistic, and objective
  measures all align, at no perceived workload cost.
- **RQ3 — perceptions (qualitative).** Developers value V and want it in their workflow, conditioned on
  reliability; they see it as a *complement* to code, not a replacement (5 themes / 18 labels).

**Eligibility:** participants must self-rate ML familiarity ≥ 2 (1–6 scale); two below threshold (p05, p06)
are excluded, leaving n = 24.

## Data files (`data/anonymized/`)

| File | Contents |
| --- | --- |
| `sessions.csv` | One row per (participant, task): condition, notebook, timings, `n_flaws_found`, per-flaw detection. Primary RQ1 outcome. |
| `demographics.csv` | Pre-study demographics incl. the ML-familiarity eligibility rating. |
| `roster.csv` | Group → (notebook, condition) 2×2 crossover assignment (four counterbalanced sequences) per participant. |
| `notebook_reviews.csv` | Per-task review form (summary, deploy decision, per-flaw attribution). |
| `post_study_survey.csv` | Post-study Likert helpfulness/accuracy ratings + open-ended prompts. |
| `notes.csv` | In-notebook timestamped participant notes (raw). |
| `notes_coded.csv` | Notes with category/altitude coding. |
| `notes_llm_codes.csv` | LLM-assigned codes for the notes (reliability comparison). |

## Reproduce

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# run any RQ notebook (paths are relative — run from its own folder)
cd findings/RQ1 && jupyter nbconvert --to notebook --execute --inplace analysis.ipynb
```

Each notebook auto-locates `data/anonymized/` (it checks `../../data/anonymized`, then `data/anonymized`,
then `anonymized`), so keep the folder layout above intact. Figures are written to the notebook's local
`figures/`. A fixed random `SEED` makes bootstrap CIs deterministic.

## Notes

- Fully anonymized — participant identifiers are opaque `pNN` codes; no free-text PII.
- Both notebooks have **exactly two** planted methodological flaws (structural, never runtime bugs), so the
  correct deployment decision for each is **reject**.
