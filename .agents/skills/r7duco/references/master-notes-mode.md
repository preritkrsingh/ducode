# Master Notes Mode — Cornell + Zettelkasten Knowledge Base

Use this reference when building **Master Notes** HTML pages (comprehensive, exam/production-ready, single-source-of-truth study notes) with `r7duco`.

---

## 1. Core Pedagogical Principles

- **Cornell + Zettelkasten Hybrid:** Every note block pairs:
  1. **Cue Question (Left / Header):** An active-recall question that forces retrieval before reading.
  2. **Atomic Concept Body (Main):** Concise explanation + concrete example + formula/code.
  3. **Synthesis / Rule of Thumb (Bottom):** 1-line invariant takeaway.
- **Progressive Summarization (4 Layers):**
  - **Layer 1:** Executive 80/20 Summary at the top (`#overview`).
  - **Layer 2:** Bolded key rules inside each note card.
  - **Layer 3:** Collapsible `<details>` for deep edge cases, proofs, and derivations.
- **Evergreen Concept Organization:** Group by *mental model, comparison, and failure mode*—never chronological lecture order.
- **Single-Column Reading Flow:** Render Executive Summary, Diagrams, Cornell Note Cards, Tables, and Flashcards in a clean **single-column stack** (`max-width: 1360px`, prose `72ch`) so dense notes read naturally top-to-bottom. Reserve 2-column grids strictly for `Naive vs. Idiomatic` code contrasts or compact 2-part cheat-sheet summaries—never force the entire notes page into 2 columns.

---

## 2. Required Master Notes Sections

1. **Executive 80/20 Summary (`#overview`):** Core mental model + high-yield formula/rule index.
2. **Interactive Filter & Search Toolbar:**
   - Instant keyword search `<input type="search">` filtering note cards live.
   - Category filter pills (`All`, `Concept`, `Fact`, `Procedure`, `Formula`, `Gotcha`) matching `data-tag` on each note card.
3. **Visual Architecture (Editorial Inline SVGs):**
   - At least 1–2 editorial SVGs from [diagram-types.md](diagram-types.md) anchoring the core system/taxonomy.
4. **Cornell Note Cards (`#notes`):**
   - Each card includes a category `.badge`, a **Cue Question**, bolded key takeaways, concrete trace/code, and optional `<details>` deep dive.
5. **Contrastive & Formula Tables (`#tables`):**
   - Side-by-side comparison, decision matrix, and gotchas tables.
6. **Active Recall Deck & Printable Cheat Sheet (`#recall`, `#cheatsheet`):**
   - Clean interactive `<details>` flashcards (`Got It` / `Review Again`) without a bloated deck toolbar + `@media print` support.
