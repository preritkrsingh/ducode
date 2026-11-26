# Mode 1: Visual Learning Page (7-Stage Flow)

Use this specification when teaching a single concept or topic end-to-end as a self-contained HTML learning page.

## Required Foundation Files
- Pedagogy: [learning-science.md](learning-science.md)
- UI & Botanical Themes: [ui-system.md](ui-system.md) + [html-boilerplate.html](html-boilerplate.html)
- Inline SVGs: [diagram-integration.md](diagram-integration.md) + [diagram-types.md](diagram-types.md)

---

## Required 7-Stage Page Architecture

Follow this exact flow from fastest-to-grasp down to active recall:

1. **60-Second Overview & Meta-Learning Map (`#overview`)**
   - **1-Sentence Mental Model:** Plain-English invariant truth of the topic.
   - **Pareto 80/20 Takeaways:** 3–5 bullets covering the 20% of rules that solve 80% of real-world cases.
   - **Meta-Learning Deconstruction Table (DiSSS):** Categorize into `Concept (Understand)` | `Fact (Memorize)` | `Procedure (Practice)` with priority badges.

2. **Intuition First (`#intuition`)**
   - **Feynman Hook:** Plain-English real-world analogy with zero unexplained buzzwords.
   - **Where the Analogy Breaks:** 1–2 explicit limits so the metaphor never creates misconceptions.
   - **Why Before How:** State what problem this solves and trace the causal chain (`X → Y → Z`).

3. **Core Mechanisms — Concrete → Visual → Abstract (`#mechanisms`)**
   - **Concrete Trace:** A specific input/output, numerical example, or case trace.
   - **Editorial Inline SVG:** Placed directly beside/below the trace with a 1-line **"What to notice"** caption.
   - **Abstract Rule / Formula / Code:** Presented *after* the concrete trace and visual.
   - **Faded Worked Example:** A "Predict Before Revealing" prompt inside `<details>` (Generation Effect).

4. **Contrastive Tables (`#tables`)**
   - **Comparison Matrix:** `Dimension | Option A | Option B`
   - **Decision Table:** `If your situation is... | Use... | Why`
   - **Gotchas & Traps Table:** `Common Mistake | Why It Happens | How to Fix`

5. **Deep Dive — Progressive Disclosure (`#deep-dive`)**
   - Edge cases, formal proofs, and internals inside collapsible `<details>` accordions.

6. **Active Recall & Memorization Kit (`#recall`)**
   - Sticky 1-line **Mnemonic / Rule of Thumb**.
   - **5–8 Atomic Flashcards** (`.flashcard` `<details>`) with `Got It` / `Review Again` (`localStorage`-persisted), **Shuffle (Interleave)**, **Copy Anki TSV**, and **Copy Markdown**.

7. **One-Screen Cheat Sheet (`#cheatsheet`) & Compact Footer (`footer.site-footer`)**
   - High-density printable summary (`@media print` ready) + slim single-row footer (`Topic · r7duco` | `Back to top ↑`).
