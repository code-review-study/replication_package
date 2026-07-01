# RQ3 — How developers perceive the value, reliability, and future role of visual overviews

> **Question.** RQ1/RQ2 showed *that* visual overviews help and *why*. RQ3 is qualitative: **how do
> developers perceive the value, reliability, and future role of visual overviews in AI-assisted code
> review?**

**Answer.** Developers see clear **value** in visual overviews and want them in their review workflow,
but their endorsement is explicitly conditioned on **reliability**: the diagram is trusted only insofar as
it matches the code. The **future role** they envision is a *complement* to code — not a replacement —
that must scale and stay faithful, and that fits the AI-assisted/agentic era. Reactions are notably
**emotional**: delight at the visual, fatigue at the text.

**Method.** Thematic analysis of the six post-study open-ended prompts (overall preference; a moment the
documentation helped; what felt confusing/missing/misleading; fit into normal review; what they would
change; other thoughts), coded into **5 themes / 18 labels**. Each label's **count is the number of
distinct participants** expressing it (one quote per participant). Same eligibility criterion as RQ1/RQ2
(ML familiarity ≥ 2); with the newly added participants the sample is **n = 24**. Triangulated with the
in-notebook code annotations.

## Overall preference

Asked which documentation they preferred, the large majority chose the **visual** overview.

| Preference | Participants |
| --- | --- |
| **Visual** | **18 / 24 (75%)** |
| Textual | 5 / 24 (p10, p11, p21, p25, p26) |
| Mixed / depends | 1 / 24 (p16) |

## Thematic codebook

The codebook is the core of RQ3. Quotes are verbatim (trimmed with … where long); the notebook prints
*every* coded quote per label. *n* is the number of distinct participants.

| Theme / Category | Label | Definition | Representative quotes (participant) | n |
| --- | --- | --- | --- | --- |
| **Perceived value** | Comprehension at a glance | The overview conveys the overall pipeline/structure quickly, giving a holistic mental model before detailed reading. | *"quicker grasping overall pipeline and where each step falls"* —p15 <br> *"Visual was better in terms of understanding the big picture and getting a holistic view"* —p10 <br> *"gave me context in one look"* —p14 | **11** <br><sub>p01 p03 p09 p10 p14 p15 p16 p17 p18 p20 p22</sub> |
| | Data-flow tracing exposes errors | Following the arrows/connections lets reviewers trace how data flows and spot flow-level flaws (e.g. shared train/eval data). | *"seeing the arrows of the dataset and where they flowed into … was really helpful in catching the evaluation set bugs"* —p22 <br> *"the diagram was really helpful to visualize that the test data was being used for one of the models but not the other"* —p23 <br> *"it helped to see the disconnection between steps"* —p24 | **7** <br><sub>p01 p17 p19 p20 p22 p23 p24</sub> |
| | Less effort, faster review | Reduces cognitive load relative to reading code plus verbose text, and speeds up orientation. | *"Reading large amounts of code is already tiring … The visual aid relieved this"* —p01 <br> *"the mental load to keep track of what step im reviewing was much easier"* —p14 <br> *"it is quicker to see what might be wrong"* —p24 | **6** <br><sub>p01 p02 p08 p12 p14 p24</sub> |
| **Reliability & trust** | Trust contingent on matching the code | Value holds only if the diagram is accurate; reviewers still verify it against the code. | *"whether the things depicted in the visuals is actually being implemented needs to be verified … might not be enough if they are imperfect"* —p16 <br> *"My only fear would be the visual representation not being a faithful representation of the actual thing"* —p23 <br> *"extra work checking whether the visual doc matches the code"* —p21 | **8** <br><sub>p03 p14 p16 p17 p20 p21 p22 p23</sub> |
| | Inaccurate overviews mislead | When the overview is wrong it confuses or misleads rather than helps; AI-generated diagrams are seen as error-prone. | *"incorrect documentation of random noise being used instead of the actual model was misleading and not helpful"* —p16 <br> *"task 2 overview was not aligned to the notebook and that was confusing"* —p19 | **4** <br><sub>p02 p04 p16 p19</sub> |
| | Blind to value-level errors | Some flaw types (wrong parameter values, a model never called) are not visible in the diagram; text/code catch these better. | *"incorrect use of training data / model never being called were not evident in the visual format"* —p16 <br> *"The high level idea is in the image, but no information about implementation details. Not enough information"* —p25 | **4** <br><sub>p10 p16 p21 p25</sub> |
| **Future role & workflow fit** | Would adopt for code review | Willing to use visual overviews in their review workflow. | *"will be helpful and i will use daily"* —p04 <br> *"a really handy way for doing code reviews"* —p17 <br> *"in theory … a very valuable idea and I am a big advocate of more visual mediums"* —p23 | **11** <br><sub>p03 p04 p10 p11 p13 p14 p15 p17 p20 p23 p24</sub> |
| | Complement, not replacement | Positioned as a supplement to code and existing documentation, not a standalone artifact. | *"I would definitely use it as a supplementary to existing forms of documentation"* —p15 <br> *"a quick way to see what's probably wrong … before doing the actual revision"* —p24 <br> *"looking at the code itself is important"* —p18 | **5** <br><sub>p15 p18 p20 p22 p24</sub> |
| | Scalability is the open question | Sees promise but raises concern about whether the benefit holds for large/complex codebases. | *"in more complex projects, the visual documentation will inevitably be more complex and may not have the same effect"* —p12 <br> *"concerned about scalability to large projects … for the large projects will be very helpful"* —p19 | **5** <br><sub>p08 p12 p14 p17 p19</sub> |
| | Fits the AI-assisted / agent era | Especially valuable alongside AI coding agents and AI-generated code. | *"In the world of agents this seems very useful! … especially with coding agents"* —p02 <br> *"would want to use documentation or AI tools for a deeper understanding"* —p20 | **2** <br><sub>p02 p20</sub> |
| | Conditional on review depth / role | Adoption depends on how deep the review is, or on personal workflow. | *"Possibly. It depends on the level of review I'm expected to do"* —p22 <br> *"not sure if I would use it on a daily basis … not so much in my case"* —p07 | **3** <br><sub>p07 p22 p26</sub> |
| **Emotional response** | Delight / enthusiasm | Spontaneous positive affect toward the visual format. | *"gorgeous!"* —p02 <br> *"VERY GOOD!"* —p12 <br> *"Great job!"* —p01 | **4** <br><sub>p01 p02 p04 p12</sub> |
| | Overwhelm / fatigue with text | Negative affect toward the textual / code-only reading. | *"textual felt overwhelming"* —p03 <br> *"The text only task felt cumbersome compared to the visual one"* —p14 <br> *"I found it too verbose"* —p08 | **4** <br><sub>p01 p03 p08 p14</sub> |
| | From skepticism to reliance | An initial distrust of the diagram that turned into reliance once its value was recognized. | *"At first … subconsciously, I couldn't trust it. Over time … it was essential for finding the second mistake"* —p04 | **1** <br><sub>p04</sub> |
| **Desired improvements** | Code-linking & interactivity | Clickable / live links between diagram boxes and the corresponding code. | *"clickable functionality … click in a box and it would redirect me to the code"* —p09 <br> *"make it interlinked with the code cells (i.e. click a reference in the image)"* —p01 <br> *"be dinamic and make the conenction live with the code"* —p04 | **5** <br><sub>p01 p02 p04 p09 p10</sub> |
| | Layout & legibility | Fix overlapping arrows/text, alignment, orientation, and size/zoom. | *"The text between arrows is overwritten by the arrows themselves"* —p07 <br> *"the arrows were overlapping in the final steps which made it confusing"* —p21 <br> *"To many arrows and not structured by order as the text"* —p25 | **8** <br><sub>p01 p03 p04 p07 p12 p21 p23 p25</sub> |
| | Clearer legend / symbol meaning | The color-coding, arrows, and boxes need an explicit key — what each symbol means. | *"I'd like a legend for color coding … the red vs blue"* —p20 <br> *"A better legend of what the colors in the boxes mean"* —p17 | **4** <br><sub>p13 p17 p20 p26</sub> |
| | Explicit cell / variable mapping | Show which code cells/variables each box maps to (dims, labels) and the reasoning for each step; allow filtering to a section. | *"know which code blocks are being referenced in different blocks in the diagram"* —p10 <br> *"have the input and output label and dimension in each box"* —p04 | **5** <br><sub>p04 p10 p14 p20 p26</sub> |

![RQ3 — distinct participants per label, grouped by theme (of 24)](figures/rq3_themes.png)

### Skepticism is not confined to low-AI-literacy reviewers

Reliability concerns are widespread, not an artifact of AI-naivety: **13 of 24 eligible (ML ≥ 2)
reviewers** voiced at least one — including reviewers at the top of the ML-familiarity scale. For contrast we
also include — explicitly — the two participants excluded from the quantitative frame, **p05 and p06 (ML
familiarity < 2)**, among the study's outright textual preferrers. They echo the *same*
reliability theme, only more bluntly:

> *"I basically only read the code as its the actual source of truth … AI generated documentation tends to
> be inaccurate when generating diagrams … it's outdated the day you make it, so the code is more important
> to me"* —p06 (ML<2) · *"since I don't already use it, it felt like a burden to try to use"* —p05 (ML<2)

So skepticism toward the diagram's fidelity does **not** come only from those least familiar with ML —
the same caveat runs straight through the eligible, ML-literate sample (p16, p20, p21, p23). The two
excluded participants are counted **nowhere** in the table above; they appear here as corroboration only.

## Triangulation — the code annotations

Participants also left in-notebook annotations while reviewing (the `.n` snippet). These are flaw-spotting
notes, not opinions, but they show *where reasoning happened*. Annotation volume is comparable across
conditions (visual **3.50** vs textual **3.26** notes/session), and under the **visual** condition the
notes frequently verbalize the **data-flow** reasoning the diagram affords — the same mechanism credited
in the survey quotes:

> *"this eval uses a different dataset than for the linear regression model. the two should use the same
> dataset…"* —p01 (visual) · *"the test and trainnind dataset should have the same configuration and
> 'clean'"* —p04 (visual)

## Synthesis

The three facets of RQ3 interlock. **Value** is real and widely felt — comprehension at a glance,
data-flow tracing, less effort — and it drives a **75% preference** for the visual and a broad
willingness to adopt. But that endorsement is **gated by reliability**: the same developers insist the
diagram is only as good as its fidelity to the code, that code remains the source of truth, and that the
format misses value-level errors. The **future role** they sketch follows directly — a faithful,
scalable *complement* to code review, well-matched to AI-assisted coding, improved by code-linking and
clearer visuals. The recurring imperative across all themes is **fidelity**: visual overviews are
perceived as valuable and adoptable *provided they remain faithful to the code* — a requirement the
artifact, and any AI that generates such diagrams, must meet.

## Reproduce

`analysis.ipynb` is self-contained — Run All. It reads only `data/anonymized/{post_study_survey, notes,
demographics}.csv`, prints every coded quote, recomputes all counts and the preference tally, and
regenerates `figures/rq3_themes.{png,pdf}`.
