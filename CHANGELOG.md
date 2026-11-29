# Changelog

Notable changes are listed here. This project follows [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [0.2.0] - 2026-11-29

Guidance for architecture and method figures, with a worked example.

### Added

- Google Antigravity CLI (`agy`) install instructions and an install prompt in both README languages.
- Prompt examples for nine common situations, in English and Traditional Chinese.
- A worked example on a made-up project: the plan and the review written by Codex with the skill, the figures drawn from the plan, their scripts, and a draft before and after review.
- `references/architecture-diagrams.md`: diagram types, how to draw model and method parts (token rows, stacked layers, operators, frozen and trained modules, training-only paths, losses), layout, color by role, and a drawing brief to hand to whoever draws the figure.
- Review checks for architecture and method figures.
- A second worked example, the method overview of a made-up segmentation paper: the plan with its drawing brief, the figure drawn from it (script, SVG, PNG and PDF), and the review of a flowchart-style draft. The READMEs show it first.

### Changed

- The skill asks for a drawing brief before an architecture, model or method figure is drawn. A drawing skill's references and style decide the look unless the user, the project or the venue sets a style.
- Figure style no longer limits a figure to one dark module. The part the figure is about gets the strongest color, and white fills with thin gray borders now apply to flowcharts only.
- An overview and its detail panels can share one multi-panel paper figure, linked by color and a callout, as an alternative to a thumbnail with a red box.

## [0.1.0] - 2026-11-28

First release.

### Added

- `SKILL.md` for planning and reviewing research figures: one question per figure, an overview before detail figures, a source for every element, separate paper and slide exports, and review at the final size.
- References for figure style, flowchart conventions, overview and detail figures, a review checklist, and a native PowerPoint flowchart example.
- Install steps for the skills CLI, git, Claude Code, Codex, Cursor, GitHub Copilot, OpenCode, Claude.ai and other agents, in English and Traditional Chinese.
- `agents/openai.yaml` with the Codex display name and default prompt.

### Changed

- Renamed the skill from `academic-figures-tw` to `academic-figures`, and the repository to `academic-figures.skill`. The content does not depend on Chinese.
- Rewrote the instructions in English. Figure text follows the language of the deliverable.
- Replaced tool-specific advice with tool-neutral steps. Drawing skills are listed as optional companions.

[Unreleased]: https://github.com/KageRyo/academic-figures.skill/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/KageRyo/academic-figures.skill/releases/tag/v0.2.0
[0.1.0]: https://github.com/KageRyo/academic-figures.skill/releases/tag/v0.1.0
