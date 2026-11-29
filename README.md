# Academic Figures

[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-6f42c1)](https://agentskills.io/)
[![Release](https://img.shields.io/github/v/release/KageRyo/academic-figures.skill)](https://github.com/KageRyo/academic-figures.skill/releases)
[![License: MIT](https://img.shields.io/github/license/KageRyo/academic-figures.skill)](LICENSE)

English | [正體中文](README.zh-TW.md)

Academic Figures helps you plan figures for theses, papers, academic slides, and research meetings, then check each export. Draw with your usual tool.

## What it does

| Step | What the agent does |
| --- | --- |
| Plan | Writes the one question each figure answers, checks where the figure goes and how large it will appear, and proposes an overview figure before any detail figures. For architecture and method figures, it also writes a drawing brief: what is new, the panels, training and inference paths, and what each color and symbol means. |
| Trace | Finds a source for every box, arrow, number and formula. Flags missing or conflicting sources for review. |
| Build | Keeps the editable source (`.drawio`, native PowerPoint shapes, TikZ, a plotting script). Exports the paper and slide versions separately with the same colors and terms. |
| Review | Looks at each export at its final size and checks text, arrows, legends, units, contrast and numbers. Lists the checks it could not finish. |

## Examples

### Method overview

The [method overview example](examples/method-overview/) plans and reviews Figure 2 of a made-up segmentation paper. The plan's drawing brief set the diagram type, the colors by role, the frozen and trained parts and the training-only paths, and the figure was drawn from it.

![Method overview with the inside of one fusion block](examples/method-overview/figures/fig2-method-overview.png)

The [review](examples/method-overview/review.md) of a flowchart-style [draft](examples/method-overview/figures/draft-fig2.png) found a wrong channel count (512 instead of 768), a block count that took one side of a conflict between the paper and the config, a missing trained layer, an undefined ⊗, a decision diamond the model does not have, and 4.5 pt text.

### Field survey

The [field survey example](examples/field-survey/) runs the skill on a small made-up project. Codex planned the figures with `$academic-figures`, the figures were drawn from that plan, and a draft with common mistakes was reviewed and fixed.

| Overview figure | Detail figure, with its place in the overview |
| --- | --- |
| ![Overview of record processing and evaluation](examples/field-survey/figures/fig1-overview.png) | ![Field check detail with a thumbnail of the overview](examples/field-survey/figures/fig2-field-check.png) |

| Draft | After the review |
| --- | --- |
| ![Draft bar chart with a truncated axis and a mistyped value](examples/field-survey/figures/draft-fig3.png) | ![Revised bar chart on a 0 to 100 percent scale with counts](examples/field-survey/figures/fig3-completeness.png) |

The [review](examples/field-survey/review.md) caught a mistyped value (86.3% instead of 83.6%), an axis that started at 0.8, a 90% target line with no source, red and green fills, missing units and counts, and 5 pt text. The [plan](examples/field-survey/plan.md) also flagged a conflict between the method text and the code.

## Install

Install the whole folder as `academic-figures`, including `SKILL.md` and `references/`. The folder name must match the `name` in `SKILL.md`.

### Ask your agent to install it

Open your project and paste the prompt below into a coding agent with access to your project files.

```text
Install academic-figures from https://github.com/KageRyo/academic-figures.skill for my current project.
Read the README and install the skill in this project using the method your agent supports.
Install the full skill folder as academic-figures, including SKILL.md and references/.
Keep any existing installation and tell me if the destination is already in use.
Verify the installed files and, if available, check the agent's skill list.
Report the installed path and how to invoke it. If you can't install it here, give me the manual steps.
```

### With the skills CLI

[`skills`](https://github.com/vercel-labs/skills) installs Agent Skills for many agents at once. It needs Node.js 22.20 or later.

```sh
npx skills add KageRyo/academic-figures.skill
```

Pick the agents when it asks, or name them with `-a`, for example `-a claude-code -a codex`. Add `-g` to install for your user instead of the current project.

### With git

Clone once into the shared `~/.agents/skills` folder. Codex reads it directly, and Cursor and OpenCode also read it. Link the same folder for agents that only read their own folder:

```sh
git clone https://github.com/KageRyo/academic-figures.skill.git ~/.agents/skills/academic-figures

# Claude Code
mkdir -p ~/.claude/skills
ln -sn ~/.agents/skills/academic-figures ~/.claude/skills/academic-figures
```

`ln -sn` stops if `~/.claude/skills/academic-figures` already exists. In that case, check where it points before you replace it. On Windows, copy the folder instead of linking it. To update, run `git -C ~/.agents/skills/academic-figures pull`. To stay on a release, run `git -C ~/.agents/skills/academic-figures checkout v0.2.0`.

Where each agent looks, and how to call the skill:

| Agent | For your user | For one project | Call it with |
| --- | --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/academic-figures` | `.claude/skills/academic-figures` | `/academic-figures` |
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/academic-figures` | `.agents/skills/academic-figures` | `$academic-figures`, or choose it from `/skills` |
| [Google Antigravity CLI (`agy`)](https://antigravity.google/docs/skills/#cli-skill-locations) | `~/.gemini/config/skills/academic-figures` | `.agents/skills/academic-figures` | `/academic-figures` |
| [Cursor](https://cursor.com/docs/skills) | `~/.cursor/skills/academic-figures` or `~/.agents/skills/academic-figures` | `.cursor/skills/academic-figures` or `.agents/skills/academic-figures` | `/academic-figures` |
| [GitHub Copilot in VS Code](https://code.visualstudio.com/docs/copilot/customization/agent-skills) | `~/.copilot/skills/academic-figures` | `.github/skills/academic-figures` | `/academic-figures` |
| [OpenCode](https://opencode.ai/docs/skills/) | `~/.config/opencode/skills/academic-figures` or `~/.agents/skills/academic-figures` | `.opencode/skills/academic-figures` or `.agents/skills/academic-figures` | Name the skill in your prompt |

Each agent also loads the skill on its own when a request matches the description in `SKILL.md`. If the skill doesn't show up after installation, use the links in the table to check where your agent loads skills.

#### Google Antigravity CLI (`agy`)

Run this from the project root.

```sh
git clone https://github.com/KageRyo/academic-figures.skill.git .agents/skills/academic-figures
```

For all projects, clone to `~/.gemini/config/skills/academic-figures`. In an open `agy` session, run `/skills reload`, then use `/academic-figures`.

### Claude.ai

Download `academic-figures.zip` from the [latest release](https://github.com/KageRyo/academic-figures.skill/releases/latest) and upload it under **Customize > Skills**. Code execution must be turned on. The ZIP holds one `academic-figures/` folder, which is the layout Claude.ai expects.

### Other agents

If your agent only supports project rules or a system prompt, add the text of `SKILL.md` there and provide the reference files as needed.

## Use it

Give the agent three things: the content the figure should explain, the sources it can check (paper draft, code, result files), and where the figure will go.

Plan a set of figures:

```text
Use $academic-figures to plan one overview figure and the detail figures it needs for
my data pipeline. Base it on docs/method.md and src/. For each figure, write the question
it answers, what goes on it, and the source of each element. The figures go into my thesis
and my defense slides.
```

Review a finished figure:

```text
/academic-figures Review figures/fig3.pdf as an 88 mm single-column figure. Check the labels,
arrows and units, and check every number against results/metrics.csv.
```

Use `$academic-figures` in Codex and `/academic-figures` in Claude Code, Cursor and Copilot. For architecture figures, tracing sources, reviewing slides, splitting a crowded figure and more, see the [prompt examples](examples/prompts.md).

## Works well with

Draw with tools such as Draw.io, PowerPoint, TikZ, Matplotlib or ggplot2. The skills below can help with drawing. See each project for its license and installation instructions.

- [drawio-research-skill](https://github.com/HaoyangPing0324/drawio-research-skill): editable Draw.io research diagrams with export-based review.
- [academic-diagram-skill](https://github.com/plbbl/academic-diagram-skill): architecture and method diagrams styled after published papers.
- [scientific-visualization](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/scientific-visualization): Matplotlib, Seaborn and Plotly figures for publication.
- [paper-plot-skills](https://github.com/Trae1ounG/paper-plot-skills): Matplotlib charts in preset paper styles.

## Files

| Path | Contents |
| --- | --- |
| [SKILL.md](SKILL.md) | The instructions the agent reads first. |
| [references/figure-style.md](references/figure-style.md) | Colors, emphasis, grouping, three-line tables, and paper, slide and meeting versions. |
| [references/architecture-diagrams.md](references/architecture-diagrams.md) | Diagram types, how to draw model and method parts, color by role, and the drawing brief. |
| [references/flowchart-conventions.md](references/flowchart-conventions.md) | Flowchart shapes, decision branches and connectors. |
| [references/overview-and-detail.md](references/overview-and-detail.md) | Splitting an overview into detail figures and recording sources. |
| [references/review-checklist.md](references/review-checklist.md) | The checklist for each figure before delivery. |
| [references/powerpoint-native-flowchart.md](references/powerpoint-native-flowchart.md) | A `python-pptx` example with editable shapes and glued arrows. |
| [agents/openai.yaml](agents/openai.yaml) | Display name and default prompt for Codex. |
| [examples/](examples/) | Prompt examples and two worked examples. |

## License

Released under the [MIT License](LICENSE). Copyright © 2026 Chien-Hsun Chang.
