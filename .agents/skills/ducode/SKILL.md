---
name: ducode
description: >-
  Use when the user asks to create an HTML learning page, learning roadmap,
  master notes, study guide, visual explainer, cheatsheet, or diagram-driven
  reference for any topic, or asks to teach a concept using active-recall,
  memorization, and deep-understanding techniques with inline editorial SVG
  diagrams and structured tables and UI.
---

# ducode — Modular Learning Artifact Router

Build self-contained, single-file HTML learning artifacts engineered for **rapid acquisition**, **deep mental-model understanding**, **crystal-clear explanation**, and **long-term memorization**.

---

## Step 0: Adaptive Ask Gate (Never Guess When Missing)

Before generating any HTML file, check if the user specified:
1. **Mode:** Visual Learning Page, Learning Roadmap, Master Notes, Comparison Guide, or Diagram Only
2. **Learner Level:** Beginner, Intermediate, or Advanced
3. **Goal:** Fast 80/20 Crash Course, Deep Mastery, or Exam/Interview Prep
4. **Theme:** `Calm Botanical` (default), `Misty Moss`, `Coastal Kelp`, `Cedar & Clay`, or `Twilight Thyme`

**If any of these are missing or ambiguous**, pause and ask using `ask_question` before writing code. Skip this gate only when the user already specified them or explicitly said to proceed with defaults.

---

## Skill File Architecture & Relationships

`SKILL.md` is the **router**. Each work type has its own mode file, and every mode composes the shared foundation files below:

```text
SKILL.md (Step 0 Ask Gate + Mode Router)
 │
 ├── Modes (Pick ONE per task)
 │    ├── Mode 1: Visual Learning Page ──▶ references/learning-page-mode.md
 │    ├── Mode 2: Learning Roadmap     ──▶ references/roadmap-mode.md
 │    ├── Mode 3: Master Notes         ──▶ references/master-notes-mode.md
 │    ├── Mode 4: Comparison Guide     ──▶ references/comparison-mode.md
 │    └── Mode 5: Standalone Diagram   ──▶ references/diagram-mode.md
 │
 └── Shared Foundations (Composed by Modes)
      ├── Pedagogy & Memory   ──▶ references/learning-science.md
      ├── UI, Themes & Craft  ──▶ references/ui-system.md + references/html-boilerplate.html
      ├── SVG Rules & Types   ──▶ references/diagram-integration.md + references/diagram-types.md
      ├── Ingestion & Domains ──▶ references/source-and-domains.md (PDF/repo, Math, RTL, Multi-page)
      └── Geometry Verifier   ──▶ scripts/verify_svgs.py
```

| Mode | Required Mode File | Required Foundation Files |
|---|---|---|
| **1. Visual Learning Page** | [learning-page-mode.md](references/learning-page-mode.md) | `learning-science.md`, `ui-system.md`, `diagram-integration.md`, `html-boilerplate.html` |
| **2. Learning Roadmap** | [roadmap-mode.md](references/roadmap-mode.md) | `learning-science.md`, `ui-system.md`, `diagram-integration.md`, `html-boilerplate.html` |
| **3. Master Notes** | [master-notes-mode.md](references/master-notes-mode.md) | `learning-science.md`, `ui-system.md`, `diagram-integration.md`, `html-boilerplate.html` |
| **4. Comparison Guide** | [comparison-mode.md](references/comparison-mode.md) | `learning-science.md`, `ui-system.md`, `diagram-integration.md`, `html-boilerplate.html` |
| **5. Standalone Diagram** | [diagram-mode.md](references/diagram-mode.md) | `ui-system.md`, `diagram-integration.md`, `html-boilerplate.html` |

*Add [source-and-domains.md](references/source-and-domains.md) whenever the user provides a source file/repo, asks for Math/History/RTL, requests strict offline HTML, or asks for a multi-page course hub.*

---

## Execution Workflow

1. **Run Step 0 (Adaptive Ask Gate)** if Mode, Level, Goal, or Theme is missing.
2. **Load Only What You Need:** Read the **1 Mode file** + its **Shared Foundation files** + `references/diagram-types.md`.
3. **Assemble:** Start from [html-boilerplate.html](references/html-boilerplate.html) and write a single self-contained `.html` file (`creation/<topic-slug>.html` by default unless the user specifies a path; `18px` root scale, `1360px` canvas, `72ch` prose, serif headings, borderless `.badge`s, Botanical palette, compact `footer.site-footer`).
4. **Verify Before Finishing:**
   - [ ] Run `python3 .agents/skills/ducode/scripts/verify_svgs.py <output.html>` (`0 finding(s)`).
   - [ ] Craft check: sentence-case labels, no `<em>` emphasis, no emojis in UI, `4px`-grid spacing, `tabular-nums` on tables/counters.
   - [ ] Interactive controls work (Theme toggle, `<details>`, Flashcards/MCQs/Checklists/Filters, Code Copy, Print).
