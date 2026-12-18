# Supplementary Analysis

## S1. Experimental Setup

**Table S1a. Observed design (n = 24, 15 min per review).**

| Sequence | First review | Second review | Participants |
| -------- | ------------ | ------------- | -----------: |
| 1        | IMDB (T)     | Energy (V)    |            6 |
| 2        | Energy (V)   | IMDB (T)      |            6 |
| 3        | IMDB (V)     | Energy (T)    |            6 |
| 4        | Energy (T)   | IMDB (V)      |            6 |

**Table S1b. Effect of adding notebooks (two reviews per participant, full counterbalancing of notebook × condition × order).**

|    Notebooks | Planted flaws | Sequences, 2N(N−1) | Participants available per sequence (n = 24) | Reviews per notebook–condition pair (n = 24) | Participants needed for 12 reviews per notebook–condition pair | Participants needed for 6 per sequence (as in our study) |
| -----------: | ------------: | -----------------: | -------------------------------------------: | -------------------------------------------: | -------------------------------------------------------------: | -------------------------------------------------------: |
| **2 (ours)** |         **4** |              **4** |                                        **6** |                                       **12** |                                                         **24** |                                                   **24** |
|            3 |             6 |                 12 |                                            2 |                                            8 |                                                             36 |                                                       72 |
|            4 |             8 |                 24 |                                            1 |                                            6 |                                                             48 |                                                      144 |
|            5 |            10 |                 40 |                   0.6 (some sequences empty) |                                          4.8 |                                                            120 |                                                      240 |
|            6 |            12 |                 60 |                   0.4 (some sequences empty) |                                            4 |                                                            360 |                                                      360 |

*Last two columns:* 12 reviews of each notebook under each condition, rounded up so that every sequence is used equally often; and 6 participants per sequence, the depth that lets us check the effect across notebooks and orders (Tables S3, S4).

---

## S2. Comparison with prior work

| Dimension             | Asenov (2016)               | Ramasamy (2023)                    | WaitGPT (2024)          | Loops (2024)                  | CellFlow (2026)                    | This paper                     |
| --------------------- | --------------------------- | ---------------------------------- | ----------------------- | ----------------------------- | ---------------------------------- | ------------------------------ |
| **Scenario**          | Reading single methods      | Third-party notebook comprehension | Live LLM chat analysis  | Notebook history tracking     | Understanding unfamiliar notebooks | Pre-deployment notebook review |
| **Visual unit**       | Code constructs             | Notebook cell                      | Data operation          | Cell × version                | Notebook cell                      | ML pipeline step               |
| **Generation**        | Structured editor rendering | Precomputed cell metadata          | Static code analysis    | Execution provenance tracking | Static analysis + LLM              | LLM, fixed layout rules        |
| **Control**           | Syntax-highlighted code     | Notebook without graph             | Chat without diagram    | None                          | None                               | Matched textual overview       |
| **Same information?** | Yes, code level             | No                                 | No                      | —                             | —                                  | Yes, workflow level            |
| **Outcome**           | Code-structure questions    | Comprehension score                | Error judgment, ratings | Qualitative feedback          | Usability ratings                  | Methodological flaw detection  |
| **Participants**      | 33                          | 35                                 | 12                      | 4                             | 10                                 | 24                             |


---

## S3. Per-flaw detection rates by condition

| Notebook             | Planted flaw                                                            | Text (T)          | Visual (V)        | Δ (V − T)    |
| -------------------- | ----------------------------------------------------------------------- | ----------------- | ----------------- | ------------ |
| `imdb_reviews`       | P1 (train/test preprocessing mismatch)                                  | 7/12 (58.3%)      | 11/12 (91.7%)     | +33.3 pp     |
| `imdb_reviews`       | P2 (synthetic labels and predictions used to score Model B)             | 4/12 (33.3%)      | 12/12 (100.0%)    | +66.7 pp     |
| `energy_consumption` | P1 (random training features and target)                                | 5/12 (41.7%)      | 8/12 (66.7%)      | +25.0 pp     |
| `energy_consumption` | P2 (Model A tested on training data, models compared on different sets) | 12/12 (100.0%)    | 9/12 (75.0%)      | −25.0 pp     |
| **All four flaws**   |                                                                         | **28/48 (58.3%)** | **40/48 (83.3%)** | **+25.0 pp** |

---

## S4. Results analyses

| Analysis                                               | Adjusts for                         | V − T effect            | 95% CI        | *p*  |
| ------------------------------------------------------ | ----------------------------------- | ----------------------- | ------------- | ---- |
| Paired mean difference, bootstrap CI                   | nothing                             | +0.50 flaws/review      | [0.21, 0.79]  | —    |
| Wilcoxon signed-rank (paired)                          | nothing                             | 13 up / 9 tied / 2 down | —             | .005 |
| First review only (between-subjects)                   | removes carry-over                  | +0.42 flaws/review      | —             | .148 |
| Second review only (between-subjects)                  | same session position               | +0.58 flaws/review      | —             | .016 |
| Binomial GLMM (primary model)                          | notebook, order, participant        | OR 3.58                 | [1.38, 9.29]  | .009 |
| Ordinal logistic                                       | notebook, order                     | OR 5.51                 | [1.63, 18.59] | .006 |
| GEE logistic, both flaws caught                        | participant clustering              | OR 5.02                 | [1.50, 16.79] | .009 |
| Logistic regression with the specific flaw as a factor | flaw, participant clustering        | OR 3.98                 | [1.52, 10.42] | .005 |
| Full sample, paired Wilcoxon (n = 26)                  | nothing; no exclusions              | +0.38 flaws/review      | —             | .025 |
| Full sample, flaw as a factor (n = 26)                 | flaw, participant clustering        | OR 2.83                 | [1.15, 6.94]  | .023 |
| Condition × order interaction                          | flaw, order, participant clustering | OR 1.91 (interaction)   | [0.21, 16.98] | .56  |

**NOTE**: The GLMM's participant variance is estimated at zero, so it reduces to ordinary logistic regression. 

---

## S5. Refresher items (order of presentation)


|    # | Refresher item                        | IMDB         | Energy       |
| ---: | ------------------------------------- | ------------ | ------------ |
|    1 | Scaling before the split              | No           | No           |
|    2 | Target leakage (future features)      | No           | No           |
|    3 | Inconsistent train/test preprocessing | **Yes (P1)** | No           |
|    4 | Tuning on the test set                | No           | No           |
|    5 | Placeholder data to train/test        | **Yes (P2)** | **Yes (P1)** |
|    6 | Train/test split missing              | No           | No           |
|    7 | Wrong metric                          | No           | No           |
|    8 | No random seed                        | No           | No           |
|    9 | No baseline model                     | No           | No           |
|   10 | Models evaluated on different data    | **Yes (P2)** | **Yes (P2)** |
|   11 | Swapped class labels                  | No           | No           |
|   12 | Cross-validation misapplied           | No           | No           |



---

## S6. Notes that matched no planted flaw

**Table S6. Notes per condition (n = 24).** Source: [notes.csv](data/anonymized/notes.csv).

| Condition  | Notes on a planted flaw | Other notes | Other notes per review (mean) |
| ---------- | ----------------------: | ----------: | ----------------------------: |
| Text (T)   |                      28 |          47 |                          1.96 |
| Visual (V) |                      40 |          44 |                          1.83 |

Other notes did not differ between conditions (paired Wilcoxon *p* = .76). The diagram raised planted-flaw detection without raising other reports.

---

## S7. Perceived helpfulness and diagram features

![Figure S7. Helpfulness difference per participant.](findings/supplementary/s7_helpfulness_diff.png)

