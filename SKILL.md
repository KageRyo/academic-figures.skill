---
name: academic-figures
description: Plan and review research figures for theses, papers, slides and meetings, from flowcharts and architecture or method diagrams to data plots. Use to choose what to draw, write a drawing brief, link detail figures to an overview, trace content to sources, or check final-size exports.
license: MIT
---

# Academic Figures

Plan research figures before anyone draws them, and review them after export. This skill does not draw. Use the diagram or plotting tool the project already uses, and keep the editable source.

Write the text on a figure in the language of the deliverable. When the user, the project (for example `AGENTS.md` or `CLAUDE.md`) or a school or journal template asks for something different, follow that instead of the defaults here.

## Decide what each figure answers

1. Write the question the figure answers as one sentence. Then decide which objects, relations or comparisons the reader needs to see. Give each figure one question. The panels of a multi-panel figure can answer the same question from different angles.
2. Confirm where the figure goes (thesis, paper, slides or research meeting) and how large it will appear. Drop details that do not help answer the question. Keep the conditions, branches, units and limits that change how the figure is read.
3. Pick the diagram type that fits the content. Use a flowchart for steps and decisions. For a system, model, method or mechanism figure, read [Architecture and method diagrams](references/architecture-diagrams.md) and fill in its drawing brief: what is new in this work, the reading direction and panels, repeated parts, training and inference paths, and what each color, line style and symbol means.
4. Propose one overview figure first, then the detail figures split from it. Reuse an existing overview when the sources support it, or build one from the current sources. Mark where each detail figure sits in the overview. Link each result figure to the evaluation step that produced it. When the task is to revise existing slides, propose this structure before editing.

## Trace every element to a source

- Find a source for every box, arrow, number and formula. Record enough to check it again, such as the paper section, the code version and location, or the result file version and column. An arrow needs a source too: its start, its end, and whether it carries data, control or another relation.
- When data is missing or sources disagree, mark the open items and finish the supported parts first. Do not draw modules, data or math relations that the research does not have.
- When a term first appears in a figure, explain it in a label, the caption or the slide: what it is, where it comes from, how it is computed (when that applies) and how this research uses it. When presenting aloud, say the full or plain name before the abbreviation. If an abbreviation already has an established, different meaning in the field, use the full name or another clear name.

## Choose tools and keep the source

- Draw architecture, method and flow diagrams in an editable tool, such as Draw.io, native PowerPoint shapes, TikZ or SVG. Deliver the editable file. In PowerPoint, keep the shapes, text and connectors native.
- Make data figures from a script, for example Python with Matplotlib or R with ggplot2. Keep the script and the data source so someone else can redraw the same figure.
- If a drawing or plotting skill is installed, give it the plan or the drawing brief. Its reference figures and style decide the look, unless the user, the project or the venue sets a style. Keep using this skill for content, sources and review.
- Export the paper version and the slide version as separate files. Adjust size, font size and level of detail for each layout. Keep colors, symbols, fonts and terms the same across versions.

## Review each figure

Use a white background. Keep fonts, line widths and arrowheads the same for elements of the same kind, and give each line style one meaning. Export each figure at its target size, place it back in the paper layout or on the slide, and look at it there. Check for text that overflows or overlaps, arrow directions and endpoints, legends, units, numerators and denominators. Confirm the contrast is high enough and that color is not the only way to tell items apart. In architecture and method figures, also check that the contribution stands out first, that training-only paths are marked, and that stacks, token rows and operator symbols stay readable. Check the numbers against their sources once more. After each change, export again and look at the new version. When sources or rendering conditions are missing (for example the renderer, the fonts or the final layout), say at delivery which checks are still open.

## References

Read these when the task needs them:

- [Figure style](references/figure-style.md): colors, emphasis, grouping, three-line tables, and what to change between papers, slides and meetings.
- [Architecture and method diagrams](references/architecture-diagrams.md): diagram types, how to draw model and method parts, layout, color by role, and the drawing brief.
- [Flowchart conventions](references/flowchart-conventions.md): what each shape means, how to label decision branches and how to check connectors.
- [Overview and detail figures](references/overview-and-detail.md): how to split figures, mark where a detail figure belongs and record sources.
- [Review checklist](references/review-checklist.md): check each figure before delivery, or review existing figures.
- [Native PowerPoint flowchart example](references/powerpoint-native-flowchart.md): build editable shapes and glued arrows with `python-pptx`.
