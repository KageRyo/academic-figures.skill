# Figure 3 review — Completeness rate by survey batch

**Revise before placing in thesis §3.3.** The figure should compare the reported completeness rates of survey batches A–D. The D bar and its label disagree with the results, and the truncated scale exaggerates the differences in bar length. Reviewed [draft-fig3.png](figures/draft-fig3.png) against the [Figure 3 plan](plan.md#3-completeness-rate-by-survey-batch) and [metrics.csv](inputs/results/metrics.csv).

## Problems and fixes

| Problem | Where | How to fix |
| --- | --- | --- |
| D is plotted and labeled `0.863` (86.3%). The CSV reports `0.836` (83.6%, 92/110). | Rightmost bar and the number above it. The hard-coded value is in `rates` in the [draft script](figures/draft_completeness.py), line 18. | Read each row directly from [metrics.csv](inputs/results/metrics.csv). Use `completeness_rate × 100` for both the bar and the percentage in its label. Set D to `83.6% (92/110)`. |
| The vertical bars start at `0.800`, making the differences look larger. The plan calls for horizontal bars on a 0–100% scale. | Plot area and the left scale, which runs from `0.800` to `1.000`. | Draw horizontal bars from zero on a shared 0–100 scale. Keep A, B, C, D from top to bottom and use a few evenly spaced ticks, such as 0, 25, 50, 75 and 100. |
| The draft leaves the measured quantity and axis units unstated. `Data quality` is a broader claim than the metric, and the category axis shows only letters. | Title, left decimal ticks and A–D ticks along the bottom. | Use “Completeness rate by survey batch” in the caption, label the horizontal axis “Completeness rate (%)” and label the category axis “Batch”. |
| The annotations show only three-decimal fractions. Readers cannot see how many records passed or how many were checked. | Text above all four bars. | Reserve a single aligned column to the right of the plot for one-decimal percentages and passing/input counts. Use the four verified labels below and leave enough right margin for the full strings. |
| The 90% target has no source in the plan or CSV. The red and green fills reinforce that unsupported split and are harder to interpret in grayscale. | Dashed line at `0.900`, top-left “Target” legend and the fill colors of all four bars. | Remove the line and legend. Use one neutral fill with clear contrast against the white background. The batch names, bar lengths and direct labels carry the comparison in color and grayscale. |
| The draft uses 5 pt text for category labels, ticks and values. These are small at 150 mm even though they fit inside the PNG. | A–D labels, decimal ticks and values above the bars. Font size is set in the [draft script](figures/draft_completeness.py), line 20. | Start at 8–9 pt for axis labels, ticks and direct labels in the 150 mm export. Use the space freed by the legend and dense ticks to improve legibility. Check the label column and margins again after re-exporting. |
| The review set has no thesis caption to verify. The planned link to Figure 1 and the definition of the rate need to appear there. | Figure 3 caption in thesis §3.3. | Name the **Evaluation** step in Figure 1 and define the percentage as records that passed the field check before cleaning divided by all input records in the same batch, multiplied by 100. Explain that the parentheses show passing/input counts. See [plan.md](plan.md), lines 49–63. |
| The required-field list that produced the CSV is unconfirmed. The method includes `observer`, while pipeline v0.3.1 checks only `site_id`, `date` and `species`. | Any Figure 3 caption or §3.3 text identifying the field-check rule. The discrepancy is recorded in the [plan’s open items](plan.md#open-items-and-final-size-checks). | Describe this as a comparison of the four reported batch summaries. Keep the field list unconfirmed until a run record or other evidence identifies the rule used for the CSV. [Method](inputs/method.md), line 10. [Pipeline](inputs/pipeline.py), lines 6 and 14–15. |

## Verified labels

| Batch | Draft fraction | CSV fraction | Correct label | CSV line |
| --- | ---: | ---: | --- | ---: |
| A | 0.950 | 0.950 | 95.0% (114/120) | 2 |
| B | 0.878 | 0.878 | 87.8% (86/98) | 3 |
| C | 0.970 | 0.970 | 97.0% (131/135) | 4 |
| D | 0.863 | 0.836 | 83.6% (92/110) | 5 |

The CSV SHA-256 matches the version listed in `plan.md`. All four CSV fractions match `complete_records / input_records` rounded to three decimals. The draft already follows CSV order A–D. [CSV](inputs/results/metrics.csv), lines 1–5. [Pipeline](inputs/pipeline.py), lines 46–50.

## Print-size check

The 1771 × 614 px PNG is 150 × 52 mm at about 300 ppi. I inspected it at full resolution and in a 567 × 197 px preview representing 150 mm at 96 ppi, in color and grayscale. The current text fits without clipping or overlap. The small type and the red/green grouping are the main legibility issues in the preview.

Re-export from the plotting source after the changes. The final thesis PDF and a physical print were unavailable for this review. Place the revised figure at 150 mm in §3.3 and check the caption, margins and readability in the final PDF and on paper at actual size.
