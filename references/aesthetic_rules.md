# Aesthetic Rules — *Nature*-Editorial Zero-Box Craft System

Distilled from our 24-sample Director-audited Gold Reference Library (*Nature*, *Nature Medicine*, *Nature Human Behaviour*, *Nature Machine Intelligence*, *Nature Communications*, *NeurIPS*, *IEEE Transactions* — every sample full-resolution vetted `>= 8.0/10`) and live visual critiques.

---

## 1. Core Editorial Laws (Why *Nature* Figures Look Effortless)

1. **Zero 4-sided thick boxes.** Pure `#FFFFFF` canvas with generous whitespace (`>= 40%`). Group regions using ultra-light borderless alabaster/blush/mist tonal washes (`#F6F8FB`, `#FDF0EC`, `#EBF3F8`) anchored on **ONE edge only** by a crisp `3px` accent bar (inspired by `ED-03` & `ED-06`) and separated by `0.75pt` hairline rules (`#DCE3EC`).
2. **Real scientific & data primitives — ZERO clipart.** Replace kitchen funnels, stick-figure binary trees, robot/brain icons, and thick-outlined colored balls with authentic scientific graphics:
   - White-haloed borderless scatter plots with residual arrows (`ED-01`, `ED-06`)
   - White-gap heatmaps with crisp diagonal slashes and white-on-dark numerals (`ED-06`, `EX-03`)
   - Ranked lollipop/stem distributions with dashed cutoff gates (`ED-06`)
   - Calibrated 1D threshold tracks & proportional compression bars (`ED-04`, `ED-06`)
   - Multi-trajectory breakout fans & continuous horizontal time spines (`CT-01`, `ED-06`)
   - True stacked typographic fractions (`out(k) − in(k)` over `out(k) + in(k)`) and `STIXGeneral` italic math (`ED-04`, `MC-01`)
3. **2-accent editorial color restraint.** Keep ~85% of the canvas crisp charcoal ink (`#161E2E`), slate neutral (`#475569` / `#8795A6`), and pure white. Reserve **at most 2 signature semantic accents** (e.g., Deep Petrol `#1B5278` + Signature Vermilion `#C84B2B`, with optional Muted Teal `#267365` strictly for relational/graph primitives) — never muddy 5-color Morandi soup.
4. **1-to-1 semantic color bijection.** Identical concepts, streams, and stacked vector bands MUST share the exact same HEX color across the entire figure (and across all figures in one paper).
5. **Silky flow, zero X-crossings.** Order upstream outputs and downstream destination lanes top-to-bottom so primary arrows and translucent Bezier ribbons (`ED-03`) NEVER cross each other. Reserve bold straight/curved strokes for primary inference flow and fine dashed strokes for pre-cutoff lookups, thresholds, or offline training brackets.
6. **Strict visual-to-math & causal isomorphism.**
   - An $n$-node directed graph matches an $n \times n$ matrix with empty/slashed diagonal and matching row/column weights.
   - Any causal firewall (`t = τ₀`) is sacrosanct: offline training brackets stay strictly to its left (`t < τ₀`); real-time routing features enter strictly at `t = τ₀`; unobserved post-hoc trajectories start flat at `τ₀` and evolve strictly to its right (`t > τ₀`) with zero back-leaking arrows.
   - Variable notation and italicization stay 100% uniform (`Time t` matches `t = τ₀`, `t < τ₀`, `t > τ₀`; math variables `f`, `k`, `s_ψ(f)`, `φ(f)`, `R(f)` are consistently italic).
7. **Clear focal hierarchy & metric anchors.** One unmistakable visual centerpiece pulls the eye within 3 seconds; anchor key claims cleanly in header strips or card footers (e.g. `0.0016 ms / frame · 0 tokens`) rather than verbose paragraphs.
8. **Typography discipline.** Pair one crisp sans-serif (`Liberation Sans` / `Helvetica Neue` / `Arial`) with `STIXGeneral` serif math (`Regular`, `Italic`, `Bold`). Keep 3 clean size tiers, generous vertical padding, and razor-sharp white-on-dark contrast (`#FFFFFF` text whenever fill luminance is dark).

---

## 2. Anti-List (Any Hit → Rebuild, Never Patch)

| Forbidden ("AI Template / Cheap Clipart") | Do Instead (*Nature* Editorial Craft) |
| :--- | :--- |
| 4-sided boxed dashboard cards with colored title banners, boxes-in-boxes, equal grids | Pure white canvas, single-edge `3px` accent bar + ultra-light borderless wash + `0.75pt` hairlines |
| Thick dark comic outlines around circles, bars, dots, or heatmap cells | Borderless fills or delicate `0.7px` white halos (`stroke="#FFFFFF"`) |
| Kitchen funnels, stick-figure trees, cartoon brains/robots, pitch-deck clipart | Real proportional bars, ranked stem plots, calibrated 1D strips, white-gap heatmaps, real trajectory curves |
| `1 2 3 4` numbered badges or gratuitous `(a)(b)(c)` grids on a continuous flow | Let spatial rhythm, alignment, and arrows carry sequence; use `(a)/(b)` only for genuine zoom-ins or independent panels |
| Crossing arrows (X-crossings) or labels intersecting vertical firewall/axis lines | Reorder target cards vertically to eliminate crossings; align labels on clean open typographic spines |
| Muddy 5-color rainbow / over-bleached pastel soup | 85% crisp charcoal/slate/white + max 2 authoritative semantic accents |
| Asking Nano Banana 3 to render exact axes, matrices, causal timelines, or dense math | Use **Track V (Zero-Box Precision Vector SVG → 600 DPI PNG)** |
| Mixing 3+ reference images in one NB3 call or cloning reference topology | Borrow craft DNA & whitespace only from 1–2 matched Gold References |

---

## 3. Engine-Specific Craft Recipes

### Track V — Zero-Box *Nature*-Editorial Precision Vector (Primary for Structured ML/DL & Causal Frameworks)
- **Canvas & SVG hygiene**: Set default ink on `<svg fill="#161E2E">` — NEVER put `text { fill: #161E2E; }` in `<style>` (CSS rules override SVG presentation `fill="#FFFFFF"` on dark cells/nodes!).
- **Fonts**: Embed local `STIXGeneral` (`Regular`, `Italic`, `Bold`) via `@font-face` alongside `Liberation Sans`.
- **Render**: `python3 scripts/render_svg_pub.py <in.svg> <out.png> --scale 4.0 --pad 32` → lossless true 600 DPI PNG.
- **Exemplars**: `ED-01`, `ED-03`, `ED-04`, `ED-06`, `MC-01`.

### Track A — Nano Banana 3 (Conceptual / Illustrated / Organic Teasers Only)
- Use ONLY when soft editorial illustration shines (3D manifold shells, physical/clinical scenes, high-level conceptual metaphors) without exact axes/matrices/causal cutoffs.
- Pass 1–2 `PUBLISHED-GOLD` references (`ED-01`, `ED-02`, `MC-02`). Specify pure `#FFFFFF` background, ≥ 45% whitespace, exact allowed English labels (≤ 35 words), and `"use references for visual restraint and craft only; zero cartoon icons, zero thick black borders"`.
- Iterate via surgical edits (*"Keep 98% identical. Make only these N fixes..."*); switch to Track V if geometry or text drifts after 2 edits.

### Track P — Python Matplotlib 600 DPI (Mandatory for All Quantitative Charts)
- Import `scripts/pub_style.py` (`Liberation Sans`, `mathtext.fontset="stixsans"`, top frameless legend, Unicode minus, `dpi=600` single lossless PNG).
- Never invent or smooth over missing manuscript numbers.

---

## 4. Curated Publication Palettes

| Palette ID | Best Venues & Scenarios | Core HEX Swatches (Primary / Secondary / Accent / Warm / Neutral / Soft Wash) |
| :--- | :--- | :--- |
| **`nature_editorial` (Default for Track V)** | *Nature*, *NMI*, *Nature Medicine*, Zero-Box Precision Vector Frameworks | `#1B5278` (Deep Petrol) / `#267365` (Relational Teal) / `#C84B2B` (Signature Vermilion) / `#7D94A8` (Cool Slate) / `#8795A6` (Muted Ink) / `#F6F8FB` (Alabaster Wash) |
| **`nature_clean`** | *Nature Comm.*, *NMI*, 4–5 series quantitative plots | `#2B5B84` / `#4E9A9A` / `#D96B43` / `#E0A458` / `#7F8C9A` / `#EDF3F8` |
| **`morandi_soft`** | *Information Fusion*, *KBS*, *ESWA*, soft multi-band frameworks & 2–4 series charts | `#4A6B82` / `#6E9887` / `#C97A63` / `#D4A76A` / `#959CA6` / `#F2F4F7` |
| **`finance_exec`** | *Financial Innovation*, *DSS*, *EJOR*, Econ / Finance / OR | `#1F4E79` / `#3D7A6E` / `#C85A32` / `#C79B3B` / `#8C96A0` / `#F0F3F6` |
| **`ieee_crisp`** | *IEEE TKDE/TNNLS/TCSS*, *ACM TIST* dense technical comparisons | `#26547C` / `#2A9D8F` / `#E06D53` / `#E9B44C` / `#6C757D` / `#EEF3F7` |
| **`okabe_soft`** | Dense 5–7 model curves requiring colorblind-safe separation | `#0072B2` / `#009E73` / `#D55E00` / `#E69F00` / `#CC79A7` / `#F3F6FA` |
