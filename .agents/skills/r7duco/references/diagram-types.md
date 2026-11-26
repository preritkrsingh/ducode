# Editorial Diagram Types (`r7duco` Spec)

Every SVG in `r7duco` uses Botanical CSS tokens (`var(--svg-paper)`, `var(--svg-paper-2)`, `var(--svg-ink)`, `var(--svg-muted)`, `var(--svg-soft)`, `var(--svg-rule)`, `var(--svg-accent)`, `var(--svg-accent-tint)`, `var(--svg-link)`), a `4px` coordinate grid, `rx="6"` on node boxes, and orthogonal elbow connectors (`r=8`, min `r=6`):

```
Horizontal -> Vertical -> Horizontal elbow:
M x1,y1 H (mx - r) Q mx,y1 mx,(y1 + dy*r) V (y2 - dy*r) Q mx,y2 (mx + r),y2 H x2
```

Choose **one** type per diagram (max 9 nodes, max 12 arrows, max 2 accent focal nodes):

| Type | Layout & Connector Rules | Best Used For |
|---|---|---|
| **Architecture** | Grouped zone containers (`var(--svg-paper-2)`, `stroke-dasharray`) painted first; orthogonal ports spaced `>= 12px` apart on box edges. | System components, memory layout, boundaries |
| **Architecture Delta** | Two side-by-side zones (`Before` muted vs `After` accented); highlight only changed nodes/edges with `var(--svg-accent)`. | Before vs After topology or refactor |
| **Flowchart** | Top-to-bottom or left-to-right flow; decision nodes as rotated diamonds or pill-tagged branch boxes; clear `YES`/`NO` mask labels. | Branching logic, algorithm decisions |
| **Sequence** | Top actor headers with vertical dashed lifelines; horizontal message arrows (`solid` request, `dashed` return) ordered top-down. | Request/response, protocol handoffs |
| **State Machine** | Rounded state boxes (`rx="6"`), filled dot start node, double-ring terminal state, labeled transition elbows. | Lifecycle, protocol states, retry/error paths |
| **Steps / Pipeline** | Numbered horizontal or 2-row serpentine stages (`01`, `02`, ...); accent on the bottleneck or key step. | Ordered methods, build/data pipelines |
| **Data Flow** | Sources on left -> transforms in middle -> sinks on right; label payload/type on every arrow mask. | ETL, event streams, request pipelines |
| **Layer Stack** | Full-width horizontal bands stacked vertically with `8px` gaps; vertical bidirectional arrows on one side for cross-layer calls. | OSI/TCP layers, OS/kernel stacks, security |
| **Loop** | 3–5 nodes arranged in a clean rectangle/ring with clockwise orthogonal elbows; label reinforcing/balancing polarity. | Feedback cycles, event loop, PDCA |
| **Tree** | Root at top (or left), orthogonal parent-to-child bus elbows (never diagonal); accent root or target leaf. | DOM/AST hierarchy, decision trees, taxonomies |
| **Nested** | Concentric containers with `16px+` padding and top-left eyebrow labels; inner-to-outer contrast via `paper` vs `paper-2`. | Lexical scope, closures, network encapsulation |
| **Dependency Graph** | Left-to-right topological columns (prereqs -> targets); no backward edges; accent critical-path nodes. | Learning roadmaps, module/package deps |
| **Quadrant (2x2)** | Centered axes with arrow tips and axis-end labels; 4 light tint quadrants; plot 4–8 labeled dots/chips. | Trade-off matrices (e.g., Latency vs Consistency) |
| **Radar** | Regular polygon grid (4–6 axes, 3 concentric rings) + semi-transparent `var(--svg-accent-tint)` and `var(--svg-link)` polygons. | Multi-criteria comparison across 2 options |
| **ER / Data Model** | Multi-row entity boxes (header band + field rows); orthogonal crow's-foot or `1:N` / `N:M` labeled connectors. | Database schemas, object relationships |
| **Timeline** | Horizontal spine with alternating top/bottom event stems (`rx="6"` cards); accent milestone markers. | Chronological history, release milestones |
| **Fishbone** | Horizontal spine to right-hand effect box; orthogonal stepped ribs (not steep diagonals) for 4–6 root-cause categories. | Root-cause analysis, debugging taxonomy |
| **Venn** | 2–3 overlapping translucent circles (`fill-opacity="0.16"`) with centered set labels and one highlighted intersection callout. | Set overlaps, shared vs unique traits |
| **Pyramid** | 3–5 stacked horizontal trapezoids/bars narrowing upward; right-side annotations aligned to each tier. | Ranked hierarchies (memory, testing, Maslow) |
