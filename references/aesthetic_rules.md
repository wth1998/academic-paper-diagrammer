# Academic Diagram Aesthetic Rules, Calibrated Judgment & Anti-Plastic Playbook

Distilled from 48 visually audited figures across *Nature Communications*, *Nature Machine Intelligence*, *Nature Human Behaviour*, *npj Digital Medicine*, *IEEE TKDE/TNNLS/TASE/TON*, *ACM TIST*, *Information Fusion*, *KBS*, *ESWA*, and *Financial Innovation*.

---

## 0. Principle 0 — Independent Editorial Judgment (Anti-Sycophancy Rule)

Treat user style preferences as **high-priority priors, NOT blind dogma**:
- **Palette Calibration**: `morandi_soft` is the default for conceptual frameworks, models, and 2–4 series charts because its calm low-saturation aesthetic naturally prevents AI glare. **HOWEVER**, if a specific figure has 5–7 overlapping experimental curves or dense multi-tier IEEE blocks where washed-out Morandi tones lose visual distinguishability, switch rationally to `nature_clean`, `ieee_crisp`, or `okabe_soft` and explain why!
- **Cohesive Canvas vs. Justified Sub-Panels (`a/b`)**: Prefer ONE seamless unified flow canvas for method frameworks; **forbid** gratuitous fragmented `(a)(b)(c)(d)` infographic cards and decorative `1. 2. 3.` / `①②③` circles that scream "AI template." **HOWEVER**, when a genuinely complex model requires an Overview + 1–2 focused Module Zoom-in callouts (cf. `FW-03`, `FW-10`), or an experimental figure pairs two complementary views (e.g., Global Importance + SHAP Beeswarm, `EX-05`), clean minimal `(a)/(b)` indexing IS authentic Q1 practice—never ban a structurally superior layout dogmatically!
- **Push Back Constructively**: If a user's ad-hoc request would harm clarity, overcrowd a single panel, or violate academic conventions (e.g., squeezing 40 boxes into one tiny single-column diagram), respectfully explain the trade-off and propose the publication-grade solution.

---

## 1. Four Aesthetic Iron Laws

### Law 1 — Same Module = Same Color, Restrained Restraint
- **Semantic Binding**: Bind every functional role to ONE hue family across the entire figure—and keep that exact mapping consistent across Fig. 1, Fig. 2, and experimental charts in the same paper.
  - Default Morandi semantic roles: `Input / Raw Data` = Stone Gray (`#F4F6F8` fill / `#959CA6` border); `Proposed Core Module` = Dusty Denim Blue (`#EEF2F5` fill / `#4A6B82` border); `Fusion / Interaction` = Muted Sage (`#EEF5F1` fill / `#6E9887` border); `Feedback / Loss / Key Decision` = Dusty Terracotta (`#FBF1EE` fill / `#C97A63` border).
- **Color Budget Rule**: Pure white background (`#FFFFFF`) MUST occupy >= 35% of the canvas. Chromatic fills should be **soft 10%–20% pastel tints**, reserving medium-dark saturated hues ONLY for compact header bars, primary flow arrows, or highlighted "Ours" curves.
- **Anti-Hijack Test**: Squint at the figure. If bright boxes jump out louder than the main logical spine, desaturate fills by 40%.

### Law 2 — Line-Weight & Nesting Hierarchy ("粗细结合、层次分明")
- **3-Tier Stroke System**:
  - **Tier 1 (Primary Spine)**: Bold crisp solid arrow (`1.8–2.4 pt`, `#1E293B` or primary hue) guiding the eye along the core pipeline.
  - **Tier 2 (Sub-Module Internal Flow)**: Medium solid arrow (`1.1–1.4 pt`, `#475569`).
  - **Tier 3 (Auxiliary / Residual / Feedback / Gradient)**: Thin dashed or dotted arrow (`0.8–1.1 pt`, `#64748B` or muted semantic accent). Add a tiny compact **Arrow Legend** whenever >2 arrow styles appear (cf. `MD-03`, `SY-05`).
- **Container Nesting**:
  - Outer macro stage container: Ultra-light tint (`#F7F9FC`) + thin dashed border (`1.0 pt`) OR frameless soft swimlane band (`FW-01`).
  - Inner computation block: Crisp solid rounded rectangle (`radius 4–6 px`, `1.2 pt` border, white or pale tinted fill).
  - Never nest more than 3 box levels deep—if a sub-module is complex, use **Overview + Focused Zoom-In Callout** (`FW-03`, `FW-10`, `MD-05`).

### Law 3 — Zero "AI Plastic Feel" (Hard Negative List)

| Strictly Forbidden (Plastic / Amateur AI Signs) | Mandatory Q1/Q2 Replacement |
| :--- | :--- |
| Gratuitous `(a)(b)(c)(d)` card-grid fragmentation or decorative `1. 2. 3.` / `①②③` circles on a linear flow | Seamless single-canvas unified flow guided by whitespace, container nesting, and clean arrows (`FW-05`, `FW-09`, `FW-11`, `FW-13`, `FW-16`) |
| 3D beveled buttons, glossy highlights, glassmorphism | Pure 2D flat vector rectangles with uniform 1–1.5pt borders |
| Heavy fuzzy drop shadows / glowing neon halos | Zero drop shadows (flat hairline strokes only) |
| Rainbow/vibrant multi-stop gradients | Flat solid low-saturation pastel fills (10%–20% tint) on pure `#FFFFFF` canvas |
| Cyberpunk circuits, glowing brains, futuristic robots | Minimal geometric abstractions (feature slabs, node-edge graphs, small matrix grids, crisp line icons) |
| Cluttered decorative backgrounds / textured paper | Pure `#FFFFFF` background with >=35% disciplined whitespace |
| Cartoonish commercial pitch-deck icons | Thin uniform monochrome/duotone vector glyphs |
| Mixed random fonts, stretched glyphs, or cramped text | Uniform clean sans-serif (Arial / Helvetica / Liberation Sans), 2–3 crisp size tiers with generous box padding |

### Law 4 — Concise All-English Typography & Micro-Polish Standard
- Default to clean, natural academic English regardless of manuscript language.
- **Word Budget**: Macro stage header = 2–4 words; inner module box = 1–3 words (+ optional compact formula symbol like `X_t`, `z_fused`, `L_cls`); arrow label = 1–2 words.
- **Micro-Polish Discipline (No Laziness)**: Crossing 85/100 is NOT finished. Always scrutinize font size legibility at real 2-column/1-column journal width, box vertical alignment, equal horizontal spacing, padding around text, arrow-to-border attachment points, and subtle hue balance.

---

## 2. Five Verified Q1/Q2 Color Systems (Smart Selection by Figure Type)

| Palette ID | Best Venues & Scenarios | Core HEX Swatches (Primary / Secondary / Accent / Warm / Neutral / Light Fill) | AI Prompt Color Descriptor |
| :--- | :--- | :--- | :--- |
| **`morandi_soft` (Default for Frameworks)** | *Information Fusion*, *KBS*, *ESWA*, General AI+X frameworks & 2–4 series charts | `#4A6B82` / `#6E9887` / `#C97A63` / `#D4A76A` / `#959CA6` / `#F2F4F7` | `low-saturation Morandi editorial palette of dusty denim blue, muted sage green, dusty rose-terracotta, warm sand, light stone-gray containers on pure white` |
| **`nature_clean`** | *Nature Comm.*, *NMI*, General Science & crisp 4–5 series experimental plots | `#2B5B84` / `#4E9A9A` / `#D96B43` / `#E0A458` / `#7F8C9A` / `#EDF3F8` | `restrained Nature-journal palette of muted steel blue, soft sage-teal, warm terracotta accents, pale ice-blue fills on pure white` |
| **`finance_exec`** | *Financial Innovation*, *DSS*, *EJOR*, Econ/Finance/Ops | `#1F4E79` / `#3D7A6E` / `#C85A32` / `#C79B3B` / `#8C96A0` / `#F0F3F6` | `executive academic palette of deep navy blue, muted forest teal, restrained burnt sienna, soft ochre gold, crisp neutral gray` |
| **`ieee_crisp`** | *IEEE TKDE/TNNLS/TCSS/TII*, *ACM TIST* dense technical systems | `#26547C` / `#2A9D8F` / `#E06D53` / `#E9B44C` / `#6C757D` / `#EEF3F7` | `crisp IEEE Transactions flat vector palette of deep cobalt navy, clean muted cyan-teal, restrained coral, cool slate gray` |
| **`okabe_soft`** | Dense 5–7 model experimental curves requiring maximum distinguishability | `#0072B2` / `#009E73` / `#D55E00` / `#E69F00` / `#CC79A7` / `#F3F6FA` | `colorblind-safe Okabe-Ito academic palette softened for publication clarity` |

---

## 3. Seven Surgical Defect-Repair Prompt Recipes (For Track A Edits)

*(Note: If a figure's macro skeleton is broken, DO NOT PATCH—trigger **FULL REBUILD** or escalate to **Track C Precision SVG**!)*

1. **Garbled / Misspelled English Labels**:
   > *"Keep the layout and palette identical, fix ALL misspelled or blurry text to razor-sharp Arial/Helvetica sans-serif English: replace '[garbled]' with '[Exact Term]', widen box padding so no glyph touches borders."*
2. **Lingering "AI Plastic Feel"**:
   > *"Flatten the entire graphic into a strict 2D publication vector diagram: remove ALL drop shadows, 3D bevels, gloss, gradients, and glows; set canvas to pure flat #FFFFFF white; use uniform hairline strokes and flat low-saturation Morandi pastel fills only."*
3. **Color Chaos / Violating Same-Module-Same-Color**:
   > *"Unify color semantics strictly: color all [Module A] blocks muted denim-blue (#EEF2F5 fill, #4A6B82 border), all [Module B] blocks muted sage (#EEF5F1 fill, #6E9887 border), and neutral helper boxes stone gray (#F4F6F8 fill, #959CA6 border)."*
4. **Messy / Crossing / Ambiguous Arrows**:
   > *"Route all arrows strictly orthogonally with zero unnecessary crossings. Make primary spine arrows visibly thicker solid dark-slate and convert feedback/loss paths to thin dashed arrows; add a compact 2-item arrow legend."*
5. **Crowded / Poor Column Aspect Ratio**:
   > *"Increase pure-white breathing space to >= 35%, align parallel stages on a strict grid with uniform box heights, and enlarge labels so they remain crisp when scaled to double-column print width."*
6. **Style Drift / Copied Irrelevant Reference Elements**:
   > *"Strip all leftover icons or domain artifacts inherited from the reference sample; retain ONLY its clean flat-vector editorial quality and proportion while rendering exclusively our paper's modules and labels."*
7. **Fragmented AI `(a)(b)(c)` / `1. 2. 3.` Clutter**:
   > *"Remove gratuitous circular numbered step badges (1, 2, 3) and artificial (a)/(b)(c) card divisions; unify into ONE cohesive, continuous academic architecture flow connected by clean orthogonal arrows and subtle dashed containers."*
