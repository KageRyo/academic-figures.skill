# Figure plan for Sections 3.2 and 3.3

Plan three figures for the thesis at a text width of 150 mm and one figure for a 16:9 defense slide. The overview in Section 3.2 locates **Field check** and **Evaluation**. The detail figure expands the first step, and the results figure shows the output of the second. The planned labels follow the English method draft. Figure names below are working titles.

## Sources

Line references refer to the supplied files in this example project.

| Reference | File and version |
| --- | --- |
| Method | [inputs/method.md](inputs/method.md), §3.2 Record processing and §3.3 Evaluation |
| Code | [inputs/pipeline.py](inputs/pipeline.py), v0.3.1 (line 1) |
| Results | [inputs/results/metrics.csv](inputs/results/metrics.csv), SHA-256 `2318cb0dea8987edcc16748fe24d95fc38a79053b832ef1ee38d986cb8d424eb` |

## 1. Record processing and evaluation overview

**Placement.** Section 3.2, 150 mm wide. Read from left to right, with the two record outputs on separate rows and evaluation below the main path. Define a *batch* in the caption as the observation records from one field survey, stored in one CSV file (Method, line 7).

**Question.** How does a batch of survey records become output files and an evaluation result?

| Element on the figure | Source |
| --- | --- |
| Input **Batch CSV**, `data/raw/<batch>.csv`, and step **Load records**. The input arrow carries the CSV to the reader. | Method, lines 7–9. Code, `load`, lines 9–11, and `run_batch`, line 41. |
| Step **Field check**. The arrow from **Load records** carries all loaded records to the check. | Method, line 10. Code, `run_batch`, lines 41–43. |
| Step **Clean records** and output **Cleaned records**, `data/clean/<batch>.csv`. The **Pass** arrow carries records to cleaning. The next arrow carries cleaned records to the output file. | Method, lines 10–11. Code, `clean` and `to_iso_date`, lines 18–27, and `run_batch`, lines 42 and 45. |
| Output **Missing-fields list**, `data/missing/<batch>.csv`. The **Fail** arrow carries failed records to the list for the survey team to fix by hand. | Method, line 10. Code, `run_batch`, lines 43–44. |
| Step **Evaluation**. Label its two incoming data arrows **All loaded records** from **Load records** and **Passing records** from **Field check**. Evaluation counts those two lists. | Method, §3.3, lines 13–15. Code, `run_batch`, lines 41–42 and 46–50. |
| Output **Batch metrics CSV**, `results/metrics.csv`. The arrow from **Evaluation** carries one summary row per batch to the CSV. | Method, line 15. Code, lines 46–50 and 54–57. Results, lines 1–5. |

In the caption, describe cleaning as trimming whitespace, converting dates to ISO 8601, and mapping known species names to codes. The implementation retains the original name when the mapping has no entry (Method, line 11. Code, lines 18–27). Note that each record-output file is written when its branch has records (Code, lines 30–37 and 44–45).

## 2. Field check and record routing

**Placement.** Section 3.2, 150 mm wide. Use a top-to-bottom flow with the decision branches side by side. Identify it in the caption as the **Field check** step in Figure 1, with the same incoming records and **Pass** and **Fail** paths.

**Question.** What determines whether a loaded record goes to cleaning or to the missing-fields list?

| Element on the figure | Source |
| --- | --- |
| Input **Loaded observation record** and an arrow carrying that individual record to the decision. | Method, lines 7 and 9–10. Code, `run_batch`, lines 41–43. |
| Decision diamond **Do all configured required fields have a value?** Define a value as nonempty text after trimming whitespace. Place a caption note identifying the v0.3.1 fields as `site_id`, `date`, and `species`. | Code, `REQUIRED_FIELDS`, line 6, and `has_required_fields`, lines 14–15. The field list in Method, line 10, also includes `observer`. See the open item below. |
| **Yes (pass)** arrow to **Clean records**. It carries the original record selected for cleaning. | Method, lines 10–11. Code, `run_batch`, lines 42 and 45. |
| **No (fail)** arrow to **Missing-fields list**. It carries the record selected for manual follow-up. The list is written when at least one record fails. | Method, line 10. Code, `write`, lines 30–37, and `run_batch`, lines 43–44. |

For the draft, label this detail as the **v0.3.1 implementation**. Confirm the intended rule and the rule used for the reported results before finalizing the field list in the thesis.

## 3. Completeness rate by survey batch

**Placement.** Section 3.3, 150 mm wide. Use horizontal bars in batch order A, B, C, D, with one text column beside the bar area for percentages and passed/input counts. The caption links the plot to **Evaluation** in Figure 1.

**Question.** How did the reported completeness rate vary across survey batches A through D?

| Element on the figure | Source |
| --- | --- |
| Category labels **Batch** and **A, B, C, D**, in CSV order. The four batches come from four survey rounds. | Method, §3.3, line 15. Results, `batch`, lines 2–5. |
| Horizontal axis **Completeness rate (%)**, spanning 0–100. Plot the reported `completeness_rate` multiplied by 100 and label it to one decimal place. | Results, `completeness_rate`, lines 2–5. Code, line 50, rounds the fraction to three decimals. The axis limits are a layout choice based on the percentage scale. |
| Batch A bar and label **95.0% (114/120)**. | Results, line 2, `completeness_rate`, `complete_records`, `input_records`. |
| Batch B bar and label **87.8% (86/98)**. | Results, line 3, same columns. |
| Batch C bar and label **97.0% (131/135)**. | Results, line 4, same columns. |
| Batch D bar and label **83.6% (92/110)**. | Results, line 5, same columns. |
| Caption definition **Completeness rate = passing records ÷ all input records in the same batch**. The percentage is this fraction multiplied by 100. `complete_records` counts records that pass the field check before cleaning, and `input_records` counts all loaded records in the batch. | Method, §3.3, line 15. Code, lines 41–42 and 46–50. Results, column headers, line 1. |

Show the four observed batch summaries as a descriptive comparison. All four CSV rates match the recorded counts after rounding as in the code.

## 4. Defense slide figure

**Placement.** One 16:9 slide. Use the Figure 3 bars as the main visual and place a short definition above them. Enlarge the axis, batch labels, and direct value labels. Keep the common 0–100% scale and the thesis batch order and terminology.

**Question.** Which survey batches had the highest and lowest reported completeness rates?

| Element on the slide | Source |
| --- | --- |
| Title **Completeness rate by survey batch** and the line **Completeness rate = records that pass the field check ÷ all input records in the batch**. | Method, §3.3, line 15. Code, lines 41–42 and 46–50. This line identifies **Field check** as the step feeding **Evaluation** in Figure 1. |
| A–D bars, percentage axis, and direct percentage and passed/input labels, using exactly the values in Figure 3. | Results, lines 1–5, all four columns. Figure 3 lists each value and its row. |
| Direct emphasis on **C (97.0%)** and **D (83.6%)** as the highest and lowest. Use text or type weight so the emphasis reads in grayscale. | Compare `completeness_rate` across Results, lines 2–5. The values for C and D come from lines 4 and 5. |

If the rule used for the CSV is still open, add the short line **Field list used for these results is unconfirmed**. Keep the workflow paths, field list, and cleaning operations in the thesis figures.

## Open items and final-size checks

- **Field list.** Method, line 10, specifies four fields including `observer`. Code v0.3.1, lines 6 and 14–15, checks three. The CSV supports the reported counts and rates. It has no field-list or run-version column, and the supplied sources include no raw batch files or run record. A run record could confirm which rule produced the CSV. Raw batches could also help if the two rules yield different counts. Keep the rule for Figures 3 and 4 open until it can be confirmed.
- **Later drawing.** Keep the editable source for both workflow diagrams and the plotting script for the results. Export the thesis and slide layouts separately. Use the same terms, white backgrounds, readable contrast, and direct labels across both versions.
- **Later review.** Check the thesis exports at 150 mm in the chapter layout and the slide at presentation size. Verify branch labels and arrow endpoints, text fit, contrast, and the four percentages and denominators against the source CSV. Final fonts and rendered layouts are still open.
