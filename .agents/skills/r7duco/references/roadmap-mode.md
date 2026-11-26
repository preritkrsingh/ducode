# Roadmap Mode — Deep Dependency-Driven Learning Path Builder

Use this reference when building a **Learning Roadmap** HTML page with `r7duco`. Never produce a shallow "bullet-list syllabus"—every stage must give the learner enough concrete depth, code/mental-model contrast, and interview-grade internals to actually *learn and verify* each step.

---

## 1. Core Pedagogical Principles

- **Topological Dependency Ordering:** Sequence topics strictly by prerequisite (`A → B`). Never place an advanced topic before its required mental model.
- **Spiral Curriculum (3 Passes):** Structure the roadmap into 3 progressive passes:
  - **Pass 1 — Foundation (Core 20%):** Essential mental models and idioms to get productive fast.
  - **Pass 2 — Applied Fluency (Multipliers):** Concurrency, frameworks, debugging, and contrastive trade-offs.
  - **Pass 3 — Production & Mastery:** Persistence, performance tuning, testing, and architecture.
- **Deep Stage Anatomy (Mandatory per Stage):** Every stage card MUST include:
  1. **Core Mental Model & Language Translation:** Plain-English invariant + contrast with prior knowledge.
  2. **Sub-Topic Breakdown Table:** `Topic | Exact APIs / Concepts | Why It Matters | Done When...` (4–6 rows per stage).
  3. **Idiomatic Contrast (`Naive / Wrong` vs. `Production / Idiomatic`):** A concrete code snippet or architectural comparison showing *how experts actually write it*.
  4. **Granular Milestone Checkboxes (5–6 per stage):** Persisted in `localStorage`, each testing a specific skill.
  5. **Deep-Dive `<details>` Accordion:** Internals, edge cases, and 2–3 real interview/debugging questions for that stage.
  6. **Prove-It Deliverable Spec:** A concrete mini-project with 3 explicit acceptance criteria.
- **Pareto Tagging:** Tag every stage with a `.badge` (`Core 20%`, `Multiplier`, `Production`).

---

## 2. Required Roadmap Page Sections

1. **60-Second Overview (`#overview`):** Target outcome, total estimated hours, and a 3-row Spiral Summary table.
2. **Dependency Map (`#map` — Editorial Inline SVG):**
   - Use **Steps**, **Tree**, or **Dependency Graph** from [diagram-types.md](diagram-types.md) (≤ 9 nodes, ≤ 2 coral focal nodes) showing the exact prerequisite flow across stages.
3. **Deep Interactive Stages (`#stages`):**
   - Live **Roadmap Progress Counter** (`X / N milestones completed`) + `Reset Progress` button.
   - 5–6 deep Stage Cards following the **Deep Stage Anatomy** above.
4. **Common Detours & Traps Table (`#tables`):**
   - `Stage | Common Detour / Trap | How to Stay on Track`
5. **Readiness Self-Check (`#recall`) & Footer (`footer.site-footer`):**
   - Scenario-based `.mcq-card` questions + Spaced Review footer.
