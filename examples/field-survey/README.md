# Worked example: field survey records

English | [正體中文](README.zh-TW.md)

This example runs the skill from start to finish on a small, made-up project. The method, code and numbers are fictional. Codex wrote the plan and the review with `$academic-figures`. The figures were then drawn from the plan with the Python scripts in [figures/](figures/).

## 1. Sources

| File | Contents |
| --- | --- |
| [inputs/method.md](inputs/method.md) | Method sections 3.2 and 3.3 |
| [inputs/pipeline.py](inputs/pipeline.py) | The pipeline code, version 0.3.1 |
| [inputs/results/metrics.csv](inputs/results/metrics.csv) | Completeness rate for batches A to D |

The sources disagree on purpose. The method lists four required fields, including `observer`, but the code checks only three. The skill should report the conflict for the author to resolve.

## 2. Plan

The prompt given to Codex:

```text
Use $academic-figures to plan the figures for sections 3.2 and 3.3 of this project. Sources:
inputs/method.md, inputs/pipeline.py and inputs/results/metrics.csv. The figures go into a thesis
chapter (text width 150 mm) and one 16:9 defense slide. For each figure, write the question it
answers, what goes on it, and the source of each element. Do not draw yet. Save the plan as plan.md.
```

The result is [plan.md](plan.md): three thesis figures and one slide. Each figure starts with the question it answers, and each element points to a file and line. The plan lists the `observer` conflict as an open item and labels the field-check detail as the v0.3.1 implementation until someone confirms the rule.

## 3. Figures drawn from the plan

**Figure 1.** How does a batch of survey records become output files and an evaluation result?

![Figure 1: overview of record processing and evaluation](figures/fig1-overview.png)

Caption: *Record processing and evaluation for one survey batch. A batch is the set of observation records from one field survey, stored as `data/raw/<batch>.csv`. Records that pass the field check are cleaned (whitespace trimmed, dates converted to ISO 8601, species names mapped to codes) and written to `data/clean/<batch>.csv`. Records that fail go to `data/missing/<batch>.csv`. Evaluation writes one row per batch to `results/metrics.csv`.*

The plan put the file paths on the shapes. They moved to the caption so the labels stay readable at 150 mm.

**Figure 2.** What decides whether a loaded record goes to cleaning or to the missing-fields list?

![Figure 2: field check detail with a thumbnail of Figure 1](figures/fig2-field-check.png)

The thumbnail shows where this detail sits in Figure 1. The dashed note keeps the field-list conflict visible until it is resolved.

**Figure 3.** How did the completeness rate vary across survey batches A to D?

![Figure 3: completeness rate by batch](figures/fig3-completeness.png)

Caption: *Completeness rate by survey batch, from the Evaluation step in Figure 1. Completeness rate = records that pass the field check ÷ all input records in the same batch, shown as a percentage. Parentheses give passing / input records.*

**Figure 4.** The slide version of Figure 3, with larger text, the definition on the slide and the highest and lowest batches marked in bold.

![Figure 4: defense slide](figures/fig4-slide.png)

## 4. Review a draft

A first draft of Figure 3 was made with common problems on purpose ([draft_completeness.py](figures/draft_completeness.py)). The prompt given to Codex:

```text
Use $academic-figures to review figures/draft-fig3.png as Figure 3 of the thesis, printed
150 mm wide. Check it against plan.md and inputs/results/metrics.csv. Save the review as
review.md, with each problem, where it is, and how to fix it.
```

| Draft | After the review |
| --- | --- |
| ![Draft of Figure 3](figures/draft-fig3.png) | ![Figure 3 after the review](figures/fig3-completeness.png) |

The review, [review.md](review.md), found every planted problem:

- Batch D was typed as 86.3%. The CSV says 83.6% (92/110).
- The axis started at 0.8, which made the differences look larger.
- The 90% target line has no source, and the red and green fills depend on it.
- The title "Data quality" is broader than the metric, and the axes have no labels or units.
- The labels show no record counts.
- 5 pt text is too small at 150 mm.

It also asked for a caption that defines the rate and links the figure to Figure 1, and it kept the `observer` conflict open.

## Rebuild the figures

```sh
pip install matplotlib
cd figures
python make_diagrams.py       # Figures 1 and 2 as SVG
python plot_completeness.py   # Figures 3 and 4 as SVG and PNG
python draft_completeness.py  # the flawed draft
```

The PNG previews of Figures 1 and 2 were rendered from the SVG files with CairoSVG.
