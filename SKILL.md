---
name: academic-paper-diagrammer
description: >-
  Publication-grade academic figures for CS / ML / DL papers and cross-disciplinary AI+X work (Finance, Supply Chain, Sports, Education, Healthcare, Energy). Activate when the user provides a paper, manuscript, abstract, data table or rough sketch (Chinese or English) and asks for Fig. 1 / overall framework, model architecture, mechanism diagram, system workflow, or experimental result charts. Design-first: writes a short design brief (one narrative spine, ONE hero module, 30-50 word budget, semantic color map, 1-2 reference anchors) before drawing; draws open-canvas, box-free figures with Nano Banana 3 (generate_image, iterated by surgical image edits), exact-data charts with Python Matplotlib, and dense-typography figures with HTML/SVG; pushes back on unreasonable requests; delivers one lossless English PNG at 600 DPI.
---

# Academic Paper Diagrammer

Turn a paper (or sketch / tables) into a figure that looks like it belongs in *Nature Communications* / IEEE Transactions. The user supplies materials and intent; engine choice and iteration are invisible to them. Curated Q1/Q2 samples are **aesthetic anchors only**, never templates to clone.

> **Lesson that shapes everything below:** the first draft decides ~80% of the result. Reviewers cannot rescue a bad skeleton, and a box-and-line "dashboard" figure scored 98/100 by critics was still rejected by the human. The human eye (and side-by-side comparison with the Q1 boards) is the final judge, not scores.

---

## Principle 0 — Independent Editorial Judgment

1. **Push back before wasting rounds.** If a request will fail peer review (30 equations in one column, 10 models on one radar, neon 3D, "invent the metrics"), say why in 2-3 sentences and propose the Q1 alternative. Proceed once aligned, or run the balanced design if the user delegates.
2. **Vague prompt ("帮我画张图")**: read the whole paper, pick the highest-impact figure (default: Fig. 1 overall framework), infer structure from the Method section. Ask only if two totally different deliverables are equally plausible.
3. **Never fabricate numbers.** Missing data (`TBD`, blank cells) → stop and list exactly what is missing. Conceptual figures from an abstract: infer the pipeline faithfully and disclose assumed labels.
4. **Rough sketch / ugly PPT**: treat it as topology truth, rebuild all visuals from scratch.
5. **Cross-figure consistency**: reuse the same module→color map, font and notation in every figure of one paper.
6. **No self-approval.** The producer does not certify its own figure (see Step 4).

---

## Output Standard

- All figure text is concise academic English (unless the user asks otherwise).
- Deliver **ONE lossless `.png`, 600 DPI metadata** (no extra pdf/tif unless requested).
- Match journal geometry: double-column banner ~16:9 / 3:2, single column ~4:3 / 1:1.

---

## Step 1 — Design Brief (mandatory, before any pixel)

Read the full paper, then write a brief (5-8 lines, keep it in the conversation):

1. **Narrative spine**: one sentence, left→right or center-out (input → core idea → output/effect).
2. **ONE hero module**: the paper's core contribution. It alone gets the sculptural 3D treatment and ~2× visual weight. Everything else is light.
3. **Word budget**: Fig. 1 = **30-50 English words total**. No tables, metrics, hyper-parameters or multi-line equations in Fig. 1; short symbols only (τ₀, Ω_k, φ(f)). No big bottom legend.
4. **Semantic color map**: 1-to-1 module↔color (same module = same color, everywhere). Concatenated bands must match the colors of their incoming arrows.
5. **Visual-to-math isomorphism**: n-node graph ↔ n×n matrix (empty diagonal); monotone curves stay flat until their threshold; a loss arrow points INTO the model it trains; the originator/first event is marked first on every timeline.
6. **Anchors**: 1-2 reference codes from `references/sample_catalog.json` / `references/task_to_chart_matrix.md` (e.g. `FW-01`, `MD-02`). Borrow *feel* (whitespace, weight, color restraint), never topology; the layout must come from THIS paper's data flow.

Fetch anchors offline-first: `python3 scripts/fetch_reference.py FW-01 MD-02 --out /tmp/fig_refs`

Then sanity-check Principle 0 (missing data, harmful constraints).

---

## Step 2 — Pick the Engine

| Figure | Engine | Notes |
| :--- | :--- | :--- |
| Overall framework / model / mechanism / system (Fig. 1 etc.) | **Track A: Nano Banana 3 (`generate_image`)** | Open-canvas art direction, see `references/aesthetic_rules.md` §3 for prompt recipes. |
| Experimental charts (radar, time series + CI, SHAP, heatmap, ablation, grouped bar, UMAP, raincloud, Pareto…) | **Track B: Python Matplotlib** (`scripts/pub_style.py` + `scripts/01..10_*.py`) | Mandatory for any figure with real numbers. 600 DPI PNG. |
| Formula/subscript-dense or vector-sharpness-critical figures | **Track C: HTML/SVG** (`scripts/render_svg_pub.py`, STIXGeneral `@font-face`) | Secondary / hybrid tool. NOT the default for Fig. 1: hand-coded SVG drifts to box grids that look like templates. Good for adding exact text/labels onto a generated art base. |

If the user explicitly demands a tool, honor it unless it breaks data integrity (e.g. asking an image model to plot 50 real points).

---

## Step 3 — Draw the First Draft (this is where quality is made)

**Track A loop**
1. Generate with 1-2 matched refs as `ImagePaths` (never 3+, which dilutes into clipart). Prompt = narrative spine + hero + color map + word list + style recipe. Do not paste numbered lists into the prompt (digits leak onto the canvas). Give the exact label strings to render.
2. Iterate by **image-edit on the previous output**: *"Keep 98% identical. Make only these N surgical fixes: …"*. This converges far faster than regenerating. After 2-3 failed edits on the same defect, regenerate from a cleaner prompt.
3. Run the **3-second squint test yourself** (below). Fail → rebuild now, do not call critics yet.

**Squint test (self, ≥ 4/5 required)**
- One focal object pulls the eye first (the hero)?
- ≥ 45% white space, no boxes-in-boxes, no card grids?
- Word count within budget; readable at column width?
- Colors map 1-to-1 to modules; arrows vary in weight and flow gracefully?
- Looks like it belongs next to FW-01 / MD-02 on the Q1 boards (`docs/boards/`), not like a PowerPoint flowchart?

**Track B**: `scripts/pub_style.py` (Liberation Sans first, `mathtext.fontset="stixsans"`, top frameless legend, Unicode minus) + the matching template.

**Final export (Track A)**: native output is ~1344×756 JPEG. Post-process: soft pure-white background cleanup → 3× Lanczos upscale + mild unsharp → save PNG with `dpi=(600,600)`. Be honest with the user: this is not vector sharpness; if the journal demands crisp line art, rebuild hybrid / Track C.

---

## Step 4 — Independent Review (only after the draft passes the squint test)

Define two read-only critics from `references/reviewer_prompts.md` (`paper-fidelity-reviewer`, `journal-aesthetics-critic`) and send them the draft + paper spec + anchor PNGs.

- Critics are **advisory**. Scores never override the squint test or the user's visual verdict.
- Auto-`REBUILD` redlines: box-and-line dashboard syndrome, word budget exceeded, no single hero, clipart / numbered badges, cargo-cult clone of a reference, color or dimension mismatch with the paper.
- Producer fixes every Critical/Major item, resubmits `vN-1` + `vN` for regression check. Ceiling 4 rounds; if a trade-off remains, disclose it honestly instead of declaring victory.

## Step 5 — Delivery

Hand over the single PNG plus 2-3 lines: structure, hero, color logic. Mention any assumed labels or residual limitation (e.g. resolution) briefly.

---

## Bundled Resources
- `references/aesthetic_rules.md` — open-canvas laws, hero rule, palettes, anti-list, Track A prompt recipes.
- `references/reviewer_prompts.md` — critic definitions, redlines, debate protocol.
- `references/task_to_chart_matrix.md` — routing across 48 curated Q1/Q2 samples (`FW`, `MD`, `MC`, `SY`, `EX`) and 10 Python templates.
- `references/sample_catalog.json` — sample metadata, OA URLs, HEX palettes.
- `resources/samples/` — 48 bundled reference PNGs. `docs/boards/` — contact sheets for side-by-side comparison.
- `scripts/fetch_reference.py`, `scripts/render_svg_pub.py`, `scripts/pub_style.py`, `scripts/01..10_*.py`.
- `docs/PLAYBOOK.md` — handover notes: proven, rejected, open problems.
