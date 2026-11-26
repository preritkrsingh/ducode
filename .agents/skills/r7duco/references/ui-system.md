# UI System — 70-20-10 Botanical Study Kit

`r7duco` uses a **70-20-10 visual hierarchy** (`70%` glare-free canvas, `20%` structural surfaces, `10%` 5-cue semantic accents) paired with **5 calibrated Botanical Themes** (each supporting Light & Dark mode) and unified **Diagram + UI CSS tokens**.

---

## 1. Five Botanical Themes (Light & Dark)

| Theme (`data-palette`) | Light Mode (`canvas / surface / border / accent`) | Dark Mode (`canvas / surface / border / accent`) | Best For |
|---|---|---|---|
| `calmBotanical` (Default) | `#F6F8F6` / `#E8EEEA` / `#D4DFD8` / `#1B6B4D` | `#131816` / `#1C2421` / `#2B3632` / `#52B788` | Dense Reading & Memorisation |
| `mistyMoss` | `#F7F8F4` / `#ECEEE5` / `#D8DDD0` / `#4D6B24` | `#161813` / `#20241C` / `#30362A` / `#94B865` | Ultra-Long Low-Fatigue Study |
| `coastalKelp` | `#F5F9F9` / `#E7F0F0` / `#D0E0E0` / `#136B67` | `#121819` / `#1B2426` / `#2A373A` / `#4DB6AC` | Analytical Problem-Solving |
| `cedarClay` | `#F8F5F1` / `#EFE9E1` / `#DDD3C6` / `#964B16` | `#191614` / `#24201C` / `#36302A` / `#D99559` | Late-Night & Low Blue-Light |
| `twilightThyme` | `#F7F6FA` / `#ECEAF2` / `#DAD6E6` / `#5B3FA6` | `#16151A` / `#201E26` / `#312E3A` / `#A68FD9` | Creative Synthesis & Mapping |

### 5-Cue 10% Semantic System
- **Core Concept (`5%`):** `--cue-core-fg/bg/border` (derived from active theme `--accent`)
- **High-Yield Recall (`2%`):** `#8A4F04` light / `#E9B44C` dark
- **Pitfall / Edge Case (`1%`):** `#B43434` light / `#E87A7A` dark
- **Insight / Intuition (`1%`):** `#5E4396` light / `#B39DDB` dark *(shifts to `#2B59B0` / `#89B4FA` on `twilightThyme`)*
- **Mastered / Verified (`1%`):** `#0F6E6E` light / `#4CC9C0` dark *(shifts to `#157347` / `#5CE0A8` on `coastalKelp`)*

---

## 2. Unified Diagram & UI Token Bridge

Inline SVGs **never** hardcode `#f5f5f5` or `#bf4520`. They inherit directly from the active Botanical theme:
- `--svg-paper: var(--bg)` (70% canvas)
- `--svg-paper-2: var(--muted)` (20% surface)
- `--svg-ink: var(--fg)` (primary text & strokes)
- `--svg-muted: var(--fg-muted)` (secondary text & default arrows)
- `--svg-soft: var(--fg-muted)` (sublabels & arrow tags)
- `--svg-rule: var(--border)` (hairline zones & dividers)
- `--svg-accent: var(--accent)` (focal nodes & primary flow)
- `--svg-accent-tint: var(--accent-tint)` (focal node fill)
- `--svg-link: var(--cue-insight-fg)` (secondary / insight / external flow)

---

## 3. Layout & Ergonomics

- **18px Root Scale:** `html { font-size: 18px; }` renders comfortable typography at 100% browser zoom with zero horizontal overflow (`overflow-x: clip`).
- **Single-Column Reading Flow (with Targeted 2-Column Contrasts):** Use `max-width: 1360px` outer container width, keeping prose (`p`, `li`) at `max-width: 72ch`. Stack primary note cards, diagrams, and multi-column tables vertically; use 2-column grids only for side-by-side code contrasts or compact cheat-sheet pairs.
- **Full-Width Diagram Wrapper (`.diagram-card`):** Wraps `.diagram-frame` inside a `20%` surface card (`var(--card)`) with `1px solid var(--border)` and `12px` radius, scaling the SVG to `width: 100%; height: auto;` on `var(--bg)` with a crisp `figcaption` below.

---

## 4. Interactive Components & Craft Contract

- **Code Panes & Syntax Tokens:** Use `.code-pane` + `--code-bg` / `--code-fg` and `.tok-kw`, `.tok-type`, `.tok-str`, `.tok-num`, `.tok-cmt` calibrated per theme, with inline `Copy` buttons.
- **Sticky Topbar:** `2px` `transform: scaleX(...)` progress bar, `IntersectionObserver` Scroll-Spy pills, Theme Light/Dark toggle (`aria-pressed`), and Print button.
- **Persistence (`localStorage`):** Saves Light/Dark mode, Flashcard mastery, and Roadmap milestones.
- **Editorial Craft:** Strict `4px` grid, nested radii (`12px` / `8px` / `4px`), sentence case everywhere, weights `400`–`500`, `tabular-nums`, no `<em>` emphasis, no emojis in UI, `prefers-reduced-motion`, and `:focus-visible` outlines.
