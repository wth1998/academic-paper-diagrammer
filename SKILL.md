---
name: academic-paper-diagrammer
description: >-
  Publication-grade academic figures for CS / ML / DL papers and cross-disciplinary AI+X work (Finance, Supply Chain, Sports, Education, Healthcare, Energy). Activate when the user provides a paper, manuscript, abstract, data table or rough sketch (Chinese or English) and asks for Fig. 1 / overall framework, model architecture, mechanism diagram, system workflow, or experimental result charts. Ideation-first with interactive 3-direction selection backed by a 24-sample Director-audited Gold Reference Library (Nature / NMI / NHB / NeurIPS); renders structured ML/causal/math frameworks as zero-box Nature-editorial precision vector SVG -> 600 DPI PNG, exact-data charts with Python Matplotlib, and soft artistic conceptual teasers with Nano Banana 3; audits every deliverable through a ruthless User-Proxy Chief Design Director (>= 9.0/10) before delivery; outputs one lossless English PNG at 600 DPI.
---

# Academic Paper Diagrammer

Turn a paper (or sketch / tables) into a figure that belongs in *Nature* / *Nature Machine Intelligence* / *Nature Communications* / IEEE Transactions. The user supplies materials and intent; rendering internals and internal review loops stay invisible. The curated 24-sample Gold Reference Library serves as **structural and aesthetic inspiration**, never a rigid template to clone.

> **Core design truth:** Foundation quality and early conceptual direction decide ~85% of the final result. Never polish a weak skeleton or stiff clipart draft, and never ship without passing the User-Proxy **Chief Design Director** (`>= 9.0/10`).

---

## Principle 0 — Independent Editorial Judgment

1. **Push back before wasting rounds.** If a request will hurt peer review (30 equations in one column, 10 models on one radar, neon 3D, "invent the metrics"), explain why in 2–3 sentences and propose the publication-grade alternative.
2. **Vague prompt ("帮我画张图")**: read the whole paper, identify the highest-impact figure (default: Fig. 1 overall framework), and infer structure from the Method section.
3. **Never fabricate numbers.** Missing data (`TBD`, blank cells) → stop and list exactly what is missing. For conceptual figures from an abstract, infer the pipeline faithfully and disclose any assumed labels.
4. **Rough sketch / ugly PPT**: treat it strictly as topology truth; rebuild every visual primitive from scratch.
5. **Cross-figure consistency**: reuse the same module→color map, typography, and mathematical notation across every figure of a paper.
6. **Zero self-approval & zero unvetted references**: the producer never self-certifies its own figure (Step 4), and no new reference figure enters the library without full-resolution `chief-design-director` approval (`>= 8.0/10`).

---

## Output Standard

- Concise academic English labels (unless the user explicitly asks for another language).
- Deliver **ONE lossless `.png` at 600 DPI** (no extra PDF/TIF unless requested).
- Match journal geometry: double-column banner `~16:9` / `3:2`, single column `~4:3` / `1:1`.

---

## Step 1 — Paper Reading, Gold Reference Consultation & 3-Direction Ideation

1. **Read the full paper** and extract: the exact research question, narrative spine, core innovative mechanism (ONE hero), key mathematical/causal constraints (e.g. strict time cutoffs, graph-matrix isomorphism, offline vs. online split, loss direction), and verifiable metrics.
2. **Consult the 24-sample Director-Audited Gold Reference Library** (`docs/boards/board_01..04_*.png`, `references/task_to_chart_matrix.md`, `references/sample_catalog.json`):
   - Inspect 2–3 relevant boards via `view_file` to draw genuine structural inspiration (just as a human researcher flips through *Nature* figures before sketching).
   - Fetch matched anchors offline-first when needed:
     `python3 scripts/fetch_reference.py ED-01 ED-03 --out /tmp/fig_refs`
3. **Interactive 3-Direction Concept Selection** (for Fig. 1 / complex frameworks, unless the user already locked an exact layout or explicitly delegated choice):
   - Propose **3 genuinely different structural & visual directions** in concise bullet form (each naming its **visual idiom**, **hero centerpiece**, **1–2 Gold Reference anchors**, and **why it fits the paper**).
   - **Anti-"大同小异" Rule**: Never offer 3 rearrangements of the same boxes/icons. Each direction must change the actual visual metaphor (e.g., *Direction A: Split Causal Firewall + Continuous Temporal Spine* vs. *Direction B: Paradigm Failure-vs-Solution Contrast Bands* vs. *Direction C: Operator Zoom-In + Cyclic Verification*).
   - Use `ask_question` (or a concise 3-option prompt) so the user picks their preferred direction in 5 seconds before precision rendering begins.
4. **Lock a short Design Brief** (5–8 lines, kept in context):
   - Narrative spine, ONE hero focal point, restrained 2-accent color bijection (same module = same color everywhere), exact allowed label list & math symbols, visual-to-math isomorphism checks, and 1–2 Gold Reference anchors.

---

## Step 2 — Choose the Right Craft Engine

| Figure Type | Engine | Craft Standard |
| :--- | :--- | :--- |
| **Structured ML/DL Frameworks, Causal / Temporal / Graph / Routing / Math Architectures** (default for CS/ML Fig. 1 & method diagrams) | **Track V: *Nature*-Editorial Zero-Box Precision Vector** (Programmatic SVG + `STIXGeneral` `@font-face` + real data/math micro-primitives → `scripts/render_svg_pub.py --scale 4.0` true 600 DPI PNG) | Zero 4-sided thick boxes! Pure `#FFFFFF` canvas, borderless ultra-light tonal washes anchored on ONE edge by a `3px` accent bar, `0.75pt` hairlines, restrained 2-accent editorial palette, real data/math visual primitives (white-haloed scatter, white-gap heatmap, ranked stem plot, calibrated threshold strip, multi-trajectory fan, true stacked fractions), silky translucent Bezier ribbons, zero clipart, 100% causal & typographic precision. |
| **Quantitative Experimental Charts** (radar, time series + CI, SHAP, diverging heatmap, waterfall ablation, grouped bar, UMAP, raincloud, Pareto, Sankey) | **Track P: Python Matplotlib 600 DPI** (`scripts/pub_style.py` + `scripts/01..10_*.py`) | Mandatory whenever real numbers are plotted. Liberation Sans + `mathtext.fontset="stixsans"`, top frameless legend, Unicode minus, 600 DPI single lossless PNG. |
| **Soft Artistic / Conceptual / Physical / Biological / Illustrated Narrative Teasers** (3D manifold shells, clinical/physical scenes, organic metaphors without dense axes or matrices) | **Track A: Nano Banana 3 (`generate_image`)** anchored on 1–2 `PUBLISHED-GOLD` references (`ED-01`, `ED-02`, `MC-02`, etc.) | Open-canvas art direction with minimal English labels (≤ 35 words). Never ask NB3 to draw clipart funnels, stick-figure binary trees, thick-outlined icons, or precision data plots/causal timelines (those belong on Track V). Upscale clean white-background output to lossless PNG with 600 DPI metadata and disclose raster vs. vector honestly. |

Honor an explicit user engine request unless it violates data integrity (e.g. plotting real benchmark tables in an image generator).

---

## Step 3 — Precision Build & Visual Self-Inspection

- **Track V (Zero-Box *Nature* Precision Vector)**:
  - Build cleanly in Python → SVG with embedded `STIXGeneral` fonts (`Regular`, `Italic`, `Bold`) and `Liberation Sans` sans-serif hierarchy.
  - Avoid global CSS `text { fill: ... }` overrides (put default fill on `<svg fill="#161E2E">` so explicit white-on-dark heatmap values and accent text render cleanly!).
  - Render via `python3 scripts/render_svg_pub.py <in.svg> <out.png> --scale 4.0 --pad 32` for razor-sharp 600 DPI lossless PNG.
  - Inspect EVERY rendered PNG at full resolution via `view_file` for label-arrow collisions, unbroken firewall/axis lines, white-on-dark contrast, variable/italic math consistency, and zero X-crossings BEFORE calling reviewers.
- **Track P (Python Matplotlib)**:
  - Use `scripts/pub_style.py` + matching template (`01..10_*.py`) with exact manuscript values; inspect full PNG via `view_file`.
- **Track A (Nano Banana 3)**:
  - Pass 1–2 matched `PUBLISHED-GOLD` refs (`ImagePaths`); never paste numbered lists into prompts; iterate via surgical edits (*"Keep 98% identical. Make only these N fixes..."*); if precision geometry or typography drifts after 2 edits, switch to Track V rather than patching endlessly.

---

## Step 4 — Mandatory User-Proxy Director Audit (Before Any User Delivery)

Define and invoke read-only subagents from `references/reviewer_prompts.md`:
1. **`chief-design-director`** (Mandatory User-Proxy Art Director — `enable_write_tools: false`):
   - Inspects the candidate PNG at full resolution side-by-side against the selected Gold Reference anchors (`resources/samples/`).
   - Hunts ruthlessly for: stiff/clipart/low-craft elements, 4-sided box-grid templates, thick dark outlines, text/arrow collisions, X-crossings, causal/direction contradictions, color soup, and cramped typography.
   - **Delivery Gate**: ONLY **`READY_FOR_USER` (Craft Grade `>= 9.0/10`)** may be delivered to the user. Anything `< 9.0/10` (`POLISH` / `REBUILD` / `REJECT`) MUST be fixed and re-audited (passing `vN-1` and `vN` side-by-side) until certified.
2. **`paper-fidelity-reviewer`** (Read-only Technical & Data Auditor — invoke alongside Director for formula-heavy, table-backed, or dense multi-module papers):
   - Verifies every number, equation, symbol, subscript, and causal arrow character-by-character against the manuscript.

Hard ceiling: 4 focused iteration rounds; if a subtle constraint conflict remains, disclose it transparently rather than declaring false perfection.

---

## Step 5 — Delivery

Deliver the single 600 DPI lossless PNG plus 2–3 concise lines summarizing: visual structure, focal hero, semantic color logic, and any assumed labels.

---

## Bundled Resources

- `references/aesthetic_rules.md` — *Nature*-editorial zero-box precision vector grammar, anti-clipart rules, palettes, and Track A/V/P recipes.
- `references/reviewer_prompts.md` — `chief-design-director` (User-Proxy) and `paper-fidelity-reviewer` system prompts, gates, and arbitration protocol.
- `references/task_to_chart_matrix.md` — routing across all 24 Director-audited Gold References (`ED`, `CT`, `MC`, `SY`, `EX`) and 10 Python chart templates.
- `references/sample_catalog.json` — metadata, `PUBLISHED-GOLD` / `HOUSE-GOLD` provenance tier, Director score (`8.0–9.5/10`), craft DNA, and HEX palettes.
- `resources/samples/` — 24 offline high-res Gold Reference PNGs (`01_editorial_overview` .. `05_experiment`).
- `docs/boards/` — 5 high-resolution contact sheets (`board_01..05_*.png`) for ideation & side-by-side comparison; `docs/gallery.html` — offline interactive gallery.
- `scripts/fetch_reference.py`, `scripts/render_svg_pub.py`, `scripts/pub_style.py`, `scripts/01..10_*.py`.
- `docs/PLAYBOOK.md` — full Chinese handbook and curated reference index.
