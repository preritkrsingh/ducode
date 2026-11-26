# Mode 5: Standalone Diagram Explainer

Use this specification when the user wants a pure visual explainer (single-diagram or overview + detail HTML page) without full study-guide sections.

## Required Foundation Files
- Diagram Rules & Types: [diagram-integration.md](diagram-integration.md) + [diagram-types.md](diagram-types.md)
- UI & Botanical Themes: [ui-system.md](ui-system.md) + [html-boilerplate.html](html-boilerplate.html)

---

## Standalone Diagram Page Structure

1. **Header & Context (`1–2` sentences max):**
   - Eyebrow + `h1` serif title + 1-sentence **"What this diagram shows"** subtitle.
   - Sticky topbar keeps Light/Dark toggle and Print button (omit multi-section pill nav if there is only 1–2 diagrams).
2. **Primary Visual (`.diagram-card` → `.diagram-frame`):**
   - Complexity budget: **4/10 density** (≤ 9 nodes, ≤ 12 arrows, ≤ 2 coral/accent focal nodes).
   - If the system exceeds 9 nodes, split into **Overview Diagram** + **Detail Diagram**.
   - Include a 1-line **"What to notice"** `figcaption`.
3. **Optional Key Takeaways Table (3 rows max):**
   - `Component / Step | Role | Key Constraint` — only if a quick legend/summary table adds clarity.
4. **Compact Footer (`footer.site-footer`)** + verify with `python3 .agents/skills/r7duco/scripts/verify_svgs.py <output.html>`.
