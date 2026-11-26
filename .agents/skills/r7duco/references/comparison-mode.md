# Comparison Mode — Head-to-Head (`X vs. Y vs. Z`)

Use this reference when the user asks to compare 2–4 technologies, patterns, algorithms, or concepts (e.g., *"PostgreSQL vs. MongoDB vs. Redis"* or *"REST vs. GraphQL vs. gRPC"*).

---

## Required Comparison Page Flow

1. **60-Second Decision Summary (`#overview`):**
   - 1-line **TL;DR Verdict** per option (*"Pick X when..., Pick Y when..., Pick Z when..."*).
   - **Quick Decision Matrix Table:** `If your priority is... | Best Choice | Why | Watch Out For`.
2. **Visual Contrast (`#mechanisms` — Editorial Inline SVGs):**
   - Use **Quadrant**, **Architecture Delta**, or **Radar** from [diagram-types.md](diagram-types.md) for trade-offs, structural differences, or multi-criteria scoring.
3. **Side-by-Side Deep Comparison Table (`#tables`):**
   - `Dimension | Option A | Option B | Option C` with scannable `.badge` pills (`Best`, `Trade-off`, `Avoid`).
4. **Migration / Gotchas Table:**
   - `Switching From → To | Biggest Surprise | How to Handle`.
5. **Scenario-Based MCQ Quiz (`#recall`):**
   - 4–6 real-world scenarios (*"You need sub-millisecond leaderboard reads..."*) using `.mcq-card` so the learner practices *choosing* the right option (Interleaving + Discrimination).
6. **One-Screen Cheat Sheet & Footer (`#cheatsheet`):**
   - Printable summary + Spaced Review footer.
