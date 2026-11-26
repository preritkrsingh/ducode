# Learning Science & Fast-Comprehension Playbook

Apply these evidence-based cognitive science and instructional design principles to every `r7duco` HTML page.

---

## 1. Learn Fast (Speed & Cognitive Load Management)

| Technique | Core Principle | How to Apply in HTML |
|---|---|---|
| **Pareto Triage (80/20)** | 20% of concepts solve 80% of real-world cases. | Put the 3–5 highest-leverage rules in `#overview`. Defer rare edge cases to `#deep-dive` `<details>`. |
| **Cognitive Load Theory (Sweller)** | Working memory holds ~4 items. Extraneous clutter kills comprehension. | Short paragraphs (2–4 sentences), generous whitespace, 1 idea per card, zero decorative noise. |
| **Chunking (Cowan's 3–5 Rule)** | Grouping items into meaningful chunks multiplies working-memory capacity. | Never emit 10+ flat bullets. Group into 3–5 named chunks with bold lead-ins. |
| **Meta-Learning / DiSSS** | Map *what* kind of knowledge you're learning before grinding. | Include a 3-row **Meta-Learning Map** (`Concepts` to understand, `Facts` to memorize, `Procedures` to practice). |
| **Just-in-Time Definitions** | Unfamiliar terms before context cause cognitive overload. | Define each term inline at the exact sentence it first appears—never a front-loaded glossary. |

---

## 2. Deep Understanding (Mental Models & Comprehension)

### Feynman Technique
- Explain every core concept in plain English without buzzwords, as if teaching a smart beginner.
- Test: *If you removed every technical term from the intuition paragraph, would the core mechanism still make sense?* If not, rewrite it.

### Concrete → Representational → Abstract (CRA)
Never open with an abstract formula, formal definition, or full API signature. Always progress in 3 steps:
1. **Concrete:** A tangible, specific example or step-by-step trace (e.g., `input = [4, 1, 7] -> step 1...`).
2. **Representational (Visual):** An editorial inline SVG showing the spatial/structural movement.
3. **Abstract:** The general rule, mathematical invariant, or syntax.

### Analogical Mapping (+ Where It Breaks)
- Anchor new ideas to physical, everyday systems (e.g., *"Hash table = library coat-check ticket"*).
- **Mandatory guardrail:** Add a 1-sentence **"Where the analogy breaks"** note so learners don't over-generalize the metaphor.

### Elaborative Interrogation ("Why" Before "How")
- State **what problem this solves** and trace the **causal chain** (`Because X happens → Y follows → therefore Z`) before explaining implementation details.

---

## 3. Clear Explanation (Pedagogy & Multimedia)

- **Dual Coding (Paivio):** Pair verbal explanations (2–4 sentences) with an editorial inline SVG. Two separate encoding channels double retrieval probability.
- **Spatial Contiguity (Mayer):** Place the diagram *immediately* beside or below the text it explains—never across the page in a separate gallery.
- **Worked Examples → Faded Guidance:**
  1. First show a **complete annotated example** pointing to the exact step where the insight happens.
  2. Next include a **Faded / Completion Example** where 1–2 steps are hidden inside a `<details>` ("Predict what happens at Step 3 before clicking").
- **Contrastive Framing (Minimal Pairs):** Memory and understanding sharpen on boundaries. Always contrast `X vs. Y`, `Before vs. After`, or `Buggy vs. Fixed` in an HTML table.
- **Progressive Disclosure:** Keep the main reading path fast and linear; hide proofs, history, and corner cases in `<details>` blocks.

---

## 4. Memorization & Long-Term Retention

- **Active Recall (Testing Effect — Roediger & Karpicke):** Passive re-reading creates an *illusion of competence*. Every page MUST end with interactive `<details>` flashcards where the learner must retrieve the answer before revealing it.
- **Generation Effect:** Prompting the learner to *produce* an answer (even a wrong guess) before seeing the solution strengthens encoding. Use "Predict the Output" / "Fill the Step" prompts.
- **Spaced Repetition & Atomic Cards:** Write each flashcard so it tests **one atomic fact or decision rule** (not a 5-part essay), making it ready for Day 1 / Day 3 / Day 7 / Day 30 review or Anki export.
- **Interleaving:** In the flashcard deck, include a **Shuffle / Interleave** control so learners practice discriminating between different concept types rather than answering 5 identical questions in a row.
- **Mnemonics & Rules of Thumb:** Close major sections with a sticky 1-line **Rule of Thumb** or mnemonic anchor (e.g., *"Stack = Plates (LIFO); Queue = Line (FIFO)"*).

---

## 5. Visual vs. Table vs. Prose Decision Matrix

| If you are communicating... | Use this format | Why |
|---|---|---|
| Structure, data flow, states, sequence, hierarchy, or timelines | **Editorial Inline SVG** | Spatial layout encodes relationships faster than prose (Dual Coding). |
| Feature comparisons, `X vs. Y`, decision rules, or common mistakes | **Structured HTML Table** | Scannable rows/columns beat diagrams and prose walls for multi-attribute comparison. |
| Causal narrative, analogy, or "why it matters" | **2–4 Sentence Prose + Callout** | Narrative hooks build intuition; keep paragraphs short to protect working memory. |
| Edge cases, internals, or self-test Q&A | **Collapsible `<details>` Card** | Enforces progressive disclosure and active recall without cluttering the page. |
