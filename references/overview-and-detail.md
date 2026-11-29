# Overview and Detail Figures

## Start with an Overview, Then Choose What to Expand

1. Propose an architecture overview showing the main inputs, processing stages, outputs, and how they relate. Group minor steps under the main nodes they belong to. If you reuse an overview, check that it matches the version of the research or code in use.
2. Make a detail figure only when part of the overview needs to answer its own question. Record which node or section of the overview each detail figure covers. Match its external inputs, outputs, and direction to the overview. Link data results to the step in the overview that produced them.
3. Show readers where each detail belongs. In a paper, the overview and its details can share one figure: the overview as panel (a), and the details as (b), (c), and so on. Link each detail panel to its module with the same color and a thin callout. For a separate detail figure, put a thumbnail of the overview on it. Mark the expanded area with a red box and add the node name or number. If there is no room for a thumbnail, use the same name or number as the overview in the figure title or caption. If the detail spans several connected nodes, mark the full area it covers.

## How to Record Sources

Record the source of each box, arrow, number, and formula in working notes alongside the figure draft. Keep the citations and definitions readers need in the main text or caption.

| Element | What to record |
| --- | --- |
| Box | The paper section or code location and the matching module, data, or operation. |
| Arrow | The start, end, and direction, plus the data or control conditions actually passed in the source. |
| Number | The results file version, rows and columns or filter conditions, units, and how the values were aggregated. |
| Formula | The equation number in the paper or where the code calculates it, plus definitions of the symbols, numerator, and denominator. |

A source can support several elements. Make each link clear in the notes. If sources disagree, mark the difference and leave the affected part of the draft pending review.

## Example of Splitting a Figure

In this fictional example, assume the sources confirm that the process checks, cleans, and evaluates the data.

| Figure | Question it answers | Where it fits in the overview |
| --- | --- | --- |
| Architecture overview | How does raw data lead to evaluation results? | Show the main flow. |
| Data check detail | Which branch does the data take when fields are missing? | Draw a red box around "Data Check" and use the same label. |
| Evaluation results figure | How do completeness rates compare across batches? | Name "Evaluation" in the caption. Include a thumbnail if there is room. |

At first use, define "completeness rate" for this example as the share of a batch's input records with all required fields present. Take the numerator from the field check results and the denominator from the batch's input records. Use the rate to compare completeness across batches.
