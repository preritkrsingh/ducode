# Source Ingestion, Domain Adaptation & Multi-Page Hubs

---

## 1. Ingesting Source Material (PDFs, Codebases, Transcripts, Notes)

When the user provides a source file, repo, or raw notes instead of a bare topic name:
1. **Chunk & Inventory First:** Scan headings/files and map items into `Concept | Fact | Procedure | Gotcha`.
2. **Ground Every Claim:** Only state facts, APIs, numbers, and behaviors directly observed in the source. If a concrete example is needed and none exists in the source, label it clearly as an *illustrative analogy*.
3. **Cite Source Anchors:** Add subtle source references (e.g., `[auth.ts#L42]` or `[Ch. 3]`) in Deep Dive `<details>` and Master Notes cards.
4. **Deduplicate:** Merge repeated explanations from transcripts/slides into one canonical explanation + contrastive table.

---

## 2. Domain Adaptation (Non-Software Topics)

Adapt section labels and visuals to the subject—never force software jargon onto non-software topics:

| Domain | Replace "Concrete Trace" With | Best SVG Visual Types | Extra UI Support |
|---|---|---|---|
| **Math / Physics / ML** | **Worked Numerical Example** (step-by-step substitution) | Flowchart, Line/Scatter, Layer Stack | Use `.math-block` & `.frac` for clean equations |
| **History / Law / Medicine** | **Primary Case / Timeline Event** | Timeline, Sequence, Fishbone, Swimlane | Cause → Effect → Precedent tables |
| **Languages (incl. RTL)** | **Sentence / Root Breakdown** | Tree, Steps, Nested | Set `dir="rtl" lang="ar"` (or `ur`/`he`) on `<html>`; use logical CSS (`border-inline-start`) |

---

## 3. Multi-Page Course / Hub-and-Spoke Linking

When the user asks for a full multi-topic course (e.g., *"A 6-part C course"*):
1. Build **`roadmap.html`** as the central hub (using [roadmap-mode.md](roadmap-mode.md)).
2. Build each topic as a sibling `.html` file in the same folder (e.g., `./c-primitive-types.html`, `./c-pointers-and-memory.html`).
3. Link each stage in `roadmap.html` to its sibling page, and add `<a class="btn" href="./roadmap.html">← Roadmap</a>` in `.topbar-actions` of each topic page.

---

## 4. Strict Offline / No-Network Mode

When the user requests **100% offline HTML** or **no external requests**:
- Omit the Google Fonts `<link>` tag completely from `<head>`.
- Keep the CSS font stacks (`Inter, system-ui, sans-serif`, `Newsreader, Georgia, serif`, `IBM Plex Mono, ui-monospace, monospace`) so local or system faces resolve cleanly with zero network calls.
