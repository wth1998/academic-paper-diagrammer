# Aesthetic Rules — Open-Canvas Art Direction

Distilled from 48 audited Q1/Q2 figures (Nature Comm., NMI, IEEE TKDE/TNNLS, Information Fusion, KBS, ESWA…) and from live rejection feedback on box-style drafts.

## 1. Core Laws

1. **Design first.** Draft quality is 80% of the result; reviewers cannot fix a bad skeleton. Write the design brief (SKILL.md Step 1) before drawing.
2. **Zero-box open canvas.** Pure `#FFFFFF`, ≥ 45% white space. Group with borderless pale Morandi "mist" zones, never outlined containers.
3. **Word budget.** Fig. 1 ≈ 30-50 words (real refs: FW-01 ≈ 35, MD-02 ≈ 28). No tables, metrics, hyper-parameters, multi-line equations or bottom legend box. Only short symbols (τ₀, k₀, Ω_k, φ(f)).
4. **Single hero.** Exactly one core-method object is sculptural (soft 3D isometric, translucent, deepest color, ~2× weight). Everything else stays light and flat.
5. **Graceful flow.** Curved arrows of varied weight: thick navy primary flow, thin dashed auxiliary / loss paths. No 90° circuit-style elbows.
6. **1-to-1 color bijection.** Same module = same color everywhere (and across figures). Example: slate-blue = context, terracotta = account role, sage-teal = graph / lookup, navy = main model + online flow, muted rose = offline loss / cutoff. Concatenated vector bands match their incoming arrow colors.
7. **Visual-to-math isomorphism.** n-node graph ↔ n×n matrix with empty diagonal; cumulative curves monotone and flat until the threshold dot; loss arrow points INTO the model; the originator dot comes first on every timeline.
8. **Typography.** One clean sans-serif (Arial / Helvetica / Liberation Sans), 2-3 size tiers, legible at column width.

## 2. Anti-List (any hit → rebuild, not patch)

| Forbidden | Do instead |
| :--- | :--- |
| Dashboard cards with colored header strips; equal-height multi-column grids; boxes-in-boxes | Open canvas, mist zones, one hero |
| `1 2 3 4` badges, ①②③, decorative `(a)(b)(c)` grids on a flow that is not strictly sequential | Let position and arrows carry the order. Use `(a)/(b)` only for a genuine overview + zoom-in or paired panels |
| Clipart, humans, robots, glowing brains, pitch-deck icons | Abstract geometry: cube, prism, funnel, slab, curves, dots |
| Cargo-cult cloning a reference's topology | Borrow feel only; topology from this paper's data flow |
| Over-dense detail, everything equally loud | Cut words, promote the hero |
| Neon glow, rainbow gradients, heavy drop shadows, over-bleached mud | Low-saturation tints, soft translucency |
| 3+ reference images in one NB3 call | 1-2 matched refs |

## 3. Track A (Nano Banana 3) Prompt Recipes

- **First prompt**: pure white canvas; ~45-50% whitespace; borderless pale mist zones (name the hex colors); curved flow arrows thick/thin; ONE sculptural isometric translucent hero (name it); list the exact English labels allowed (≈ 30 words) and say "no other text". Refs: 1-2 anchors, say "use for feel only, do not copy layout".
- **Surgical edit** (primary iteration tool): *"Keep 98% identical to the previous image. Make only these N fixes: …"* Examples: add k₀ marker on all three timelines; make the 4×4 matrix diagonal empty and shade row 1; make the loss arrow point up into the cube; place the breakout dot on the flat baseline.
- **Garbled text**: *"Keep layout and palette identical; replace '[garbled]' with '[Exact Term]' in razor-sharp sans-serif; widen padding."*
- **Color drift**: restate the module→hex map and change only the offending element.
- **Style drift / copied reference elements**: strip inherited icons; keep only whitespace and weight feel.
- Never paste numbered lists (digits leak onto the canvas). After 2-3 failed edits on one defect, regenerate from a cleaner prompt.

## 4. Palettes (pick by figure type; default `morandi_soft` for open-canvas frameworks)

| Palette ID | Best Venues & Scenarios | Core HEX Swatches (Primary / Secondary / Accent / Warm / Neutral / Light Fill) | AI Prompt Color Descriptor |
| :--- | :--- | :--- | :--- |
| **`morandi_soft` (Default for Frameworks)** | *Information Fusion*, *KBS*, *ESWA*, General AI+X frameworks & 2–4 series charts | `#4A6B82` / `#6E9887` / `#C97A63` / `#D4A76A` / `#959CA6` / `#F2F4F7` | `low-saturation Morandi editorial palette of dusty denim blue, muted sage green, dusty rose-terracotta, warm sand, light stone-gray containers on pure white` |
| **`nature_clean`** | *Nature Comm.*, *NMI*, General Science & crisp 4–5 series experimental plots | `#2B5B84` / `#4E9A9A` / `#D96B43` / `#E0A458` / `#7F8C9A` / `#EDF3F8` | `restrained Nature-journal palette of muted steel blue, soft sage-teal, warm terracotta accents, pale ice-blue fills on pure white` |
| **`finance_exec`** | *Financial Innovation*, *DSS*, *EJOR*, Econ/Finance/Ops | `#1F4E79` / `#3D7A6E` / `#C85A32` / `#C79B3B` / `#8C96A0` / `#F0F3F6` | `executive academic palette of deep navy blue, muted forest teal, restrained burnt sienna, soft ochre gold, crisp neutral gray` |
| **`ieee_crisp`** | *IEEE TKDE/TNNLS/TCSS/TII*, *ACM TIST* dense technical systems | `#26547C` / `#2A9D8F` / `#E06D53` / `#E9B44C` / `#6C757D` / `#EEF3F7` | `crisp IEEE Transactions flat vector palette of deep cobalt navy, clean muted cyan-teal, restrained coral, cool slate gray` |
| **`okabe_soft`** | Dense 5–7 model experimental curves requiring maximum distinguishability | `#0072B2` / `#009E73` / `#D55E00` / `#E69F00` / `#CC79A7` / `#F3F6FA` | `colorblind-safe Okabe-Ito academic palette softened for publication clarity` |


Dense 5-7 curve charts: switch to `nature_clean`, `ieee_crisp` or `okabe_soft` for distinguishability.

## 5. Track B Charts

Same-module-same-color, top frameless legend, Unicode minus, Liberation Sans, `mathtext.fontset="stixsans"`, 600 DPI single PNG, ≥ 35% breathing space, never invented data.
