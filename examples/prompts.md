# Prompt examples

English | [正體中文](prompts.zh-TW.md)

Copy a prompt and replace the paths with your own. The examples use `$academic-figures` (Codex). In Claude Code, Cursor and GitHub Copilot, start with `/academic-figures` instead. In other agents, name the skill in plain words.

A good prompt gives the agent three things: what the figure should explain, the sources it can check, and where the figure will go (and how large).

## Plan figures for a chapter

```text
Use $academic-figures to plan the figures for chapter 3. Sources: drafts/chapter3.md, src/ and
results/. The figures go into my thesis (text width 150 mm). For each figure, write the question
it answers, what goes on it, and the source of each element. Do not draw yet.
```

## Plan a model or method architecture figure

```text
Use $academic-figures to plan the method overview from paper/method.tex and src/model/. It goes
into the paper at 178 mm wide. Write the drawing brief: which parts are new and which are reused,
the panels, repeated blocks, training-only paths and losses, and what each color and symbol means.
Do not draw yet.
```

## Trace an existing figure to its sources

```text
Use $academic-figures to check figures/fig4.drawio against paper/method.tex and src/train.py.
For every box, arrow, number and formula, give the source. List anything that has no source
or that the sources describe differently.
```

## Review an exported figure at its final size

```text
Use $academic-figures to review figures/fig3.pdf as an 88 mm single-column figure. Check labels,
arrows, units and contrast, and check every number against results/metrics.csv.
```

## Review the figures in a slide deck

```text
Use $academic-figures to review the figures in slides/defense.pptx at presentation size.
Check that each slide figure is readable from the back of a room, that terms match the thesis,
and that colors mean the same thing on every slide.
```

## Split a crowded figure

```text
Use $academic-figures on figures/overview.drawio. It is too dense at 150 mm wide. Propose an
overview figure plus detail figures, mark where each detail figure sits in the overview, and keep
every input and output consistent between them.
```

## Make paper and slide versions of one figure

```text
Use $academic-figures to plan a paper version and a 16:9 slide version of figures/pipeline.svg.
Keep colors, symbols and terms the same. Say what each version drops or enlarges.
```

## Prepare a figure for a research meeting

```text
Use $academic-figures to plan a rough figure for tomorrow's advisor meeting about the data
cleaning step. Show where I am stuck and which decisions are still open. Mark anything I have
not confirmed yet.
```

## Pair it with a drawing skill

```text
Use $academic-figures to plan the method overview from paper/method.tex and write its drawing
brief. Then draw it from the brief with $drawio-research-skill. When the export is ready, review
it with $academic-figures at 150 mm wide.
```
