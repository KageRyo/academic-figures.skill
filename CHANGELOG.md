# Changelog

Notable changes are listed here. This project follows [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- Google Antigravity CLI (`agy`) install instructions and an install prompt in both README languages.
- Prompt examples for eight common situations, in English and Traditional Chinese.
- A worked example on a made-up project: the plan and the review written by Codex with the skill, the figures drawn from the plan, their scripts, and a draft before and after review.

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

[Unreleased]: https://github.com/KageRyo/academic-figures.skill/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/KageRyo/academic-figures.skill/releases/tag/v0.1.0
