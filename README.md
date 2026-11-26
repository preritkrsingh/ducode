# r7duco

An open AI agent skill that generates self-contained, interactive HTML learning guides, roadmaps, master notes, comparison guides, and verified editorial SVG diagrams.

## Features

- **5 Artifact Modes:** Visual Learning Page, Learning Roadmap, Master Notes, Comparison Guide, and Standalone Diagram.
- **5 Botanical Light/Dark Themes:** Calm Botanical, Misty Moss, Coastal Kelp, Cedar & Clay, and Twilight Thyme.
- **Self-Contained Output:** Single-file HTML pages with `localStorage` progress/flashcards, Anki TSV & Markdown export, interactive quizzes, and print stylesheets.
- **Built-in SVG Verifier:** Includes `scripts/verify_svgs.py` (Python stdlib-only) to catch `viewBox` clipping, overlapping nodes, and diagonal connector lines.

## Installation

### Project-level
Clone or copy `.agents/skills/r7duco` into your project's `.agents/skills/` directory.

### Global (all projects)
```bash
cp -r .agents/skills/r7duco ~/.agents/skills/r7duco
```

## Usage

Prompt any `.agents/skills`-compatible AI coding agent (Antigravity, Claude Code, Cursor, Codex CLI, Gemini CLI):

- *"Use `r7duco` to teach me `[topic]`"*
- *"Use `r7duco` to build a roadmap for mastering `[topic]`"*
- *"Use `r7duco` to create master notes on `[topic]`"*

## Repository Structure

- `.agents/skills/r7duco/` — Skill router (`SKILL.md`), mode specifications (`references/`), and SVG geometry verifier (`scripts/verify_svgs.py`).
- `creation/` — Example generated HTML learning pages and roadmaps.
