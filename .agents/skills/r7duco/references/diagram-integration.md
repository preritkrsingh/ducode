# Self-Contained Editorial Diagram Specification

All **19 learning-focused visual diagram types** are specified in [diagram-types.md](diagram-types.md)—this skill has **zero external skill dependencies**.
Never use Mermaid, Chart.js, D3, ASCII boxes, or ad-hoc AI-slop SVGs.

---

## 1. Pre-Draw Workflow

Before writing any `<svg>` in a learning page:
1. Ask: *"Would a 3-column HTML table communicate this faster?"* If yes, use a table instead.
2. Choose **one** primary visual type from the **19 supported learning types** in [diagram-types.md](diagram-types.md) before drawing.

| Learning Concept | Visual Type |
|---|---|
| System components, memory layout, boundaries | **Architecture** |
| Before vs. After topology change | **Architecture Delta** |
| Branching logic, algorithm decision tree | **Flowchart** |
| Request/response or actor handoffs over time | **Sequence** |
| Lifecycle, protocol states, retry/error transitions | **State Machine** |
| Ordered method or multi-stage pipeline | **Steps** / **Data Flow** |
| Abstraction layers or security/protocol stack | **Layer Stack** |
| Feedback cycle / reinforcing loop | **Loop** |
| Concept hierarchy, AST/DOM, or scope containment | **Tree** / **Nested** |
| Prerequisite roadmaps or module dependencies | **Dependency Graph** |
| Trade-off 2×2 matrix or multi-criteria comparison | **Quadrant** / **Radar** |
| Entities, fields, and foreign keys | **ER / Data Model** |
| Chronological events or root-cause analysis | **Timeline** / **Fishbone** |
| Set overlaps or ranked hierarchy | **Venn** / **Pyramid** |

---

## 2. Hard Complexity & Visual Rules

- **Target density: 4/10.**
  - Max **9 nodes** per diagram
  - Max **12 arrows** per diagram
  - Max **2 coral (`var(--svg-accent)`) focal elements** per diagram
  - Max **2 italic serif callouts** per diagram
  - If a topic needs more, split into **Overview + Detail** diagrams.
- **4px Grid:** All node origins (`x`, `y`), widths, heights, and gaps must be multiples of 4.
- **Typography inside SVG:**
  - Node names: `Inter, system-ui, sans-serif`, `12px`, weight `600`
  - Sublabels (ports, types, commands): `IBM Plex Mono, monospace`, `9px`, weight `400`
  - Eyebrow / type tags: `IBM Plex Mono, monospace`, `7–8px`, weight `500`, uppercase, tracked `0.18em`
  - Arrow labels: `IBM Plex Mono, monospace`, `8px`, uppercase, ≤ 14 chars
  - Editorial callouts: `Newsreader, Georgia, serif`, `italic`, `14px`
  - **Never** use JetBrains Mono. **Never** use `box-shadow` or `drop-shadow` filters. **Never** use `rx > 10` on boxes (`rx="6"` for nodes, `rx="2"` for rectangular type tags).

---

## 3. Six Mandatory Connector Rules

1. **Orthogonal only:** Rounded right-angle elbows (`r=8`, min `r=6`) or straight `<line>` when aligned on `x` or `y`. No diagonal slants.
2. **Label gap:** Every arrow label sits on an opaque `fill="var(--svg-paper)"` masking `<rect>` with a visible `6–10px` gap from its stroke (beside vertical segments, never colliding with the line).
3. **No overlaps:** Offset parallel routes by `≥ 12px`; use a bridge/hop if two paths must cross.
4. **Fan attach points:** Multiple arrows on one box edge each get their own attach point spaced `≥ 12px` apart (`L * k / (N + 1)`).
5. **No transit behind non-endpoint boxes:** Reroute around intervening boxes.
6. **Draw order:** `<defs>` markers → zones/containers → arrows + label masks → node boxes (with opaque paper mask rects behind them) → bottom horizontal legend strip (`~60px` extra `viewBox` height).

---

## 4. Accessible & Responsive SVG Wrapper

Every diagram must sit inside `.diagram-frame` (`overflow-x: auto`) and obey the accessible SVG contract:

```html
<figure class="diagram-card">
  <div class="diagram-frame">
    <svg role="img"
         aria-labelledby="topic-flow-title topic-flow-desc"
         viewBox="0 0 760 320"
         style="min-width: 760px; width: 100%; height: auto; display: block;">
      <title id="topic-flow-title">Short Diagram Title (<= 60 chars)</title>
      <desc id="topic-flow-desc">One-sentence summary of what the diagram shows.</desc>
      <defs></defs>
    </svg>
  </div>
  <figcaption class="diagram-caption">
    <strong>What to notice:</strong> One crisp sentence pointing the learner to the key insight.
  </figcaption>
</figure>
```

- **Theme-Aware SVG Tokens:** Use CSS variables (`var(--svg-paper)`, `var(--svg-paper-2)`, `var(--svg-ink)`, `var(--svg-muted)`, `var(--svg-soft)`, `var(--svg-rule)`, `var(--svg-accent)`, `var(--svg-accent-tint)`, `var(--svg-link)`) mapped to the active Botanical palette (`Calm Botanical`, `Misty Moss`, `Coastal Kelp`, `Cedar & Clay`, `Twilight Thyme`) so Light/Dark mode and theme switches update both UI and diagrams seamlessly.
- **Original Diagram Frame:** Wrap `.diagram-frame` inside `.diagram-card` (`background: var(--card); border: 1px solid var(--border); border-radius: var(--radius); padding: 12px;`) so the SVG sits cleanly on `var(--bg)` inside a `20%` surface card rather than a generic flat grey box.
