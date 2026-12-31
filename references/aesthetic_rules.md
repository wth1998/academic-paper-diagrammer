# Aesthetic Rules — CS+X SCI Publication Standard

General-purpose visual standards for Computer Science and cross-disciplinary AI+X SCI papers (IEEE TPAMI/TKDE/TNNLS/TII, Information Fusion, KBS, ESWA, ACM TOIS, NeurIPS, ICLR, ICML, KDD, WWW, SIGIR, ACL)—covering principle diagrams, frameworks, model architectures, system workflows, and quantitative charts.

## 1. Seven Core Laws

1. **Spatial Calm, Single Baseline & Zero Box Nesting**
   - Pure `#FFFFFF` canvas with >= 40% open white breathing room and balanced visual weight.
   - Align top-level phase/zone titles on a single crisp horizontal baseline.
   - At most ONE ultra-pale borderless neutral zone wash (`#F7F9FC`) or thin dashed divider. Never stack boxes inside boxes, and never wrap section titles in colored pill boxes—use plain bold typography.

2. **Morandi Matte Middle-Tier + Harmonious Darker-Same-Hue Borders**
   - Color strictly differentiates functional roles and must never overpower the central dataflow or text.
   - Pair **balanced medium-low saturation Morandi matte fills** (grayscale ~190–232/255, WCAG >= 7:1 against `#1E293B` charcoal ink) with **crisp fine (`~1.1pt`) darker-same-hue vector borders** instead of heavy uniform black outlines. Avoid both garish/saturated fills and overly bleached faint fills.
   - **Operator Color Consistency**: Identical operators appearing multiple times MUST share the exact same fill and border hue.
   - Reserve neutral pale cool gray (`#EEF1F6` fill, `#64748B` border) for external tools, third-party models, raw inputs, or generic utility blocks so they stay visually decoupled from proposed core modules.

3. **Architectural Rhythm & Domain-Native Primitives**
   - Express principles, algorithms, and structures with concise scientific primitives: waveforms, flat double-sheet neural blocks, minimal trace-fault bars, mini directed graphs with highlighted nodes, white-haloed scatter plots, segmented feature/memory bars, additive tree ensembles, or circled math operators (`⊖`, `⊕`, `⊗`).
   - **Anti-UI-Card & Anti-Monotony Rule**: Never draw a row of identical square bricks decorated with generic UI clip-art (play buttons, checklists, folders, cartoon robots). Vary module widths purposefully according to content while keeping main pipelines to 3–5 clean structural modules.

4. **Clean Routing & Subtle Line-Weight Hierarchy**
   - Prefer crisp 90-degree orthogonal connectors with generous gaps from labels and zero backward jogs.
   - **Line-Weight Hierarchy**: Crisp medium charcoal (`~1.4–1.5pt`) for primary forward dataflow arrows; finer strokes (`~1.0–1.1pt`) for auxiliary inputs, memory reads/writes, and dashed offline/iteration links.
   - Adapt topology naturally to the paper (unidirectional causal/feedforward, horizontal split for dual-phase train/infer, perimeter feedback loop with explicit converged output exit for cyclic systems, or domain-native multi-branch principle diagrams).

5. **Minimalist Labeling & Caption Delegation**
   - Keep labels short, crisp, and legible at ~17 cm double-column print width (max/min base font ratio <= 1.5x).
   - Never pack benchmark numbers, multi-word explanations, or extra brackets/micro-subtitles into conceptual diagrams—put detailed definitions in the Figure Caption.

6. **Editorial Flat Vector Finality (Stage 4)**
   - Organic pen-and-wash is strictly a Stage 2–3 composition tool.
   - Final 2K deliverables must have zero hand-wobble, zero watercolor blotches, zero gradients, zero drop shadows, and zero warm paper tint.

7. **Paper-Wide Consistency Contract (All Figures in One Paper)**
   - Lock one **Paper Style Sheet** before drawing Fig. 1 and reuse it across Fig. 1, Fig. 2, ..., Fig. N (spanning both Track A conceptual/architecture figures AND Track P Python quantitative plots):
     * **Same Visual Finish**: Identical pure `#FFFFFF` canvas, stroke hierarchy, corner radius, and sans-serif + LaTeX math typography.
     * **Same Module-to-Color Bijection**: If Branch A is dusty steel blue and Branch B is muted sage green in Fig. 1, they remain dusty steel blue and muted sage green in Fig. 2 zoom-ins and in every experimental chart (`Ours` always maps to the primary hue; baselines use consistent secondary/neutral hues).
     * **Same Mathematical & Terminological Notation**: Exact symbol, subscript, capitalization, and abbreviation match across every figure and caption.

## 2. Reference Morandi Matte + Harmonious Border Palette

| Functional Role | Flat Matte Fill (Track A) | Harmonious Fine Border / Chart Line (Track P) | Monochrome Check |
| :--- | :--- | :--- | :--- |
| **Core / Primary Branch / Ours** | `#CFE0F0` (dusty steel blue) | `#487199` | Clean light-mid gray, WCAG >= 10:1 |
| **Secondary / Seasonal / Loop / Key Accent** | `#EFC7BC` (muted coral / terracotta) | `#B35042` (dashed for loops/cutoffs) | Distinct light-mid gray, WCAG >= 9:1 |
| **Structure / Memory / Trend Branch** | `#CFE4D8` (muted sage green) | `#3B785E` | Clean light-mid gray, WCAG >= 10:1 |
| **Auxiliary / Diagnosis / Role** | `#F1DEC0` (muted warm sand) | `#A8763A` | Clean warm-light gray, WCAG >= 11:1 |
| **External / Utility / Inputs / Baselines** | `#EEF1F6` (pale cool gray) | `#64748B` | Neutral subtle gray, WCAG >= 12:1 |
| **Optional Single Inner-Zone Wash** | `#F7F9FC` (alabaster tint) | None (borderless) | Virtually white, zero print muddiness |

## 3. Automatic Veto Anti-Patterns

- Cross-figure inconsistency within the same paper (shifting palettes, inconsistent module-to-color mapping, or mismatched math symbols between Fig. 1 and Fig. 2/experimental plots).
- Rows of identical square cards with generic UI clip-art icons or colored heading pills.
- Heavy uniform dark-black box outlines, multi-layer nested containers, gradients, drop shadows, or leftover watercolor/paper texture in final renders.
- Crossing arrows, backward connector jogs, or cyclic systems missing a clean converged output exit.
- Identical operators painted in different colors, or mismatched math symbols between predictors and outputs.
- Over-saturated neon/garish fills OR over-bleached faint fills; metric dumping or over-polishing bloat.
