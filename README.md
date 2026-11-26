# ducode

**Turn any topic into a self-contained, interactive HTML learning artifact — with verified editorial SVG diagrams, active-recall decks, and zero external dependencies.**

`ducode` is an open [Agent Skill](https://agentskills.io/) for AI coding agents (Antigravity, Claude Code, Cursor, Codex CLI, Gemini CLI). Instead of dumping walls of markdown that you forget in ten minutes, it builds a single offline-ready `.html` study guide engineered around cognitive science.

---

## What It Generates

Every output is a **100% self-contained single `.html` file** — no build step, no server, no framework runtime.

- **Interactive Learning Controls:** Light/Dark theme toggle, Scroll-Spy navigation, reading progress bar, auto-injected code Copy buttons, and `@media print` stylesheets.
- **Active Recall & Spaced Repetition:** Collapsible flashcard decks with `localStorage` mastery tracking, Shuffle/Interleave, and 1-click **Anki TSV** / **Markdown** export.
- **Persistent Roadmaps & Quizzes:** Granular milestone checkboxes persisted in `localStorage` plus scenario-based MCQs with instant per-option explanations.
- **Verified Editorial SVGs:** Inline diagrams styled with theme-aware CSS tokens (`4px` grid, orthogonal elbow connectors, paper-masked labels) and checked by the bundled `verify_svgs.py` geometry verifier.

---

## 5 Artifact Modes

| Mode | Best For | Key Elements |
|---|---|---|
| **Visual Learning Page** | Mastering a concept fast | 7-stage flow: 80/20 Overview → Intuition → Concrete-Visual-Abstract → Contrastive Tables → Deep Dive → Flashcards → Cheat Sheet |
| **Learning Roadmap** | Multi-week skill mastery | Topological dependency SVG, 3-Pass Spiral Curriculum, `Naive vs. Idiomatic` code contrasts, milestone checklists, Prove-It deliverables |
| **Master Notes** | Exam & production reference | Live search + tag filtering, high-density invariant tables, failure-mode playbooks, edge-case accordions |
| **Comparison Guide** | `X vs. Y` architecture choices | Side-by-side decision matrix, trade-off quadrant/radar SVG, "When to use which" rules |
| **Standalone Diagram** | Architecture & mental models | Full-bleed responsive SVG wrapped in `.diagram-card` with crisp editorial caption |

---

## 5 Botanical Themes (Light & Dark)

Every theme follows a **70-20-10 visual hierarchy** (`70%` glare-free canvas, `20%` structural surfaces, `10%` semantic accents):

| Theme | Light (`bg` / `accent`) | Dark (`bg` / `accent`) | Tuned For |
|---|---|---|---|
| **Calm Botanical** *(Default)* | `#F6F8F6` / `#1B6B4D` | `#131816` / `#52B788` | Dense reading & memorization |
| **Misty Moss** | `#F7F8F4` / `#4D6B24` | `#161813` / `#94B865` | Ultra-long low-fatigue study |
| **Coastal Kelp** | `#F5F9F9` / `#136B67` | `#121819` / `#4DB6AC` | Analytical problem-solving |
| **Cedar & Clay** | `#F8F5F1` / `#964B16` | `#191614` / `#D99559` | Late-night & low blue-light |
| **Twilight Thyme** | `#F7F6FA` / `#5B3FA6` | `#16151A` / `#A68FD9` | Creative synthesis & mapping |

---

## 19 Built-In Diagram Types

`ducode` includes native specifications for **19 editorial SVG types** (never Mermaid or ASCII boxes):

- **Systems & Flow:** Architecture, Architecture Delta, Flowchart, Sequence, State Machine, Steps / Pipeline, Data Flow, Layer Stack, Loop
- **Hierarchy & Models:** Tree, Nested, Dependency Graph, ER / Data Model
- **Analysis & Synthesis:** Quadrant (2×2), Radar, Timeline, Fishbone, Venn, Pyramid

---

## Installation

### Global Install (Recommended — Works in Every Project)

```bash
git clone https://github.com/preritkrsingh/r7duco.git /tmp/r7duco
mkdir -p ~/.agents/skills
cp -r /tmp/r7duco/.agents/skills/ducode ~/.agents/skills/ducode
rm -rf /tmp/r7duco
```

### Project-Level Install

Copy `.agents/skills/ducode/` into any repository's `.agents/skills/` folder so everyone who clones your project gets it automatically.

---

## Usage

Ask your AI agent naturally — `ducode` will ask up to 4 quick setup questions (Mode, Level, Goal, Theme) if you didn't specify them, then generate and verify your HTML file:

```text
Use ducode to teach me TCP vs UDP
```
```text
Use ducode to build a roadmap for mastering Java (Beginner, Twilight Thyme)
```
```text
Use ducode to create master notes on SQL indexing and query plans
```
```text
Use ducode to draw a state machine diagram for HTTP/2 stream lifecycles
```

### Verify Any Generated HTML File

```bash
python3 .agents/skills/ducode/scripts/verify_svgs.py path/to/output.html
```

---

## Repository Structure

```text
.agents/skills/ducode/
├── SKILL.md                        # Step 0 Ask Gate + Mode Router
├── references/
│   ├── learning-page-mode.md       # 7-stage Visual Learning Page spec
│   ├── roadmap-mode.md             # Spiral dependency-driven Roadmap spec
│   ├── master-notes-mode.md        # Searchable Master Notes spec
│   ├── comparison-mode.md          # X vs Y Comparison Guide spec
│   ├── diagram-mode.md             # Standalone Diagram spec
│   ├── learning-science.md         # CRA, Dual Coding, Active Recall, Faded Examples
│   ├── ui-system.md                # 70-20-10 tokens & 5 Botanical palettes
│   ├── diagram-integration.md      # Accessible SVG wrapper & connector rules
│   ├── diagram-types.md            # 19 editorial SVG type specs
│   ├── source-and-domains.md       # PDF/repo ingestion, math, RTL, offline rules
│   └── html-boilerplate.html       # Self-contained HTML/CSS/JS template
└── scripts/
    └── verify_svgs.py              # Stdlib-only SVG geometry & bounds verifier
```
