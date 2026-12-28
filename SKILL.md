---
name: academic-paper-diagrammer
description: >-
  End-to-end, publication-grade figure engineering system for cross-disciplinary CS & ML/DL papers (AI + Finance, Supply Chain, Sports, Education, Social/Management, Healthcare, Energy). Activate whenever the user provides a full paper, manuscript, abstract, data table, or rough sketch (Chinese or English) and asks to draw Fig. 1 / overall framework, model architecture, mechanism/principle diagram, system workflow, or experimental result charts. Operates as a zero-friction black box for the user: autonomously selects and switches across rendering engines (Q1/Q2-anchored image generation, 600 DPI Python Matplotlib charts, and precision SVG-to-600DPI lossless PNG escalation), handles vague or unreasonable requests with constructive pushback, draws every figure cleanly from scratch, and enforces a mandatory adversarial multi-agent blind-review & debate loop (Lead Producer separated from independent Paper-Fidelity and Journal-Aesthetics critic subagents) before delivering a single high-resolution lossless English PNG.
---

# Academic Paper Diagrammer

Use this skill whenever the user provides research materials (a full Chinese or English paper, manuscript section, rough sketch, or experimental tables) and asks for a publication-ready academic figure.

**Zero-Friction Black-Box Promise**: The user only provides materials and intent—they do NOT need to know or care whether the underlying engine uses Nano Banana 3 (`generate_image`), Python Matplotlib, or deterministic SVG rendering, nor how many internal blind-review and rebuild rounds occurred. Every figure is **drawn cleanly from scratch** for the user's paper (curated Q1/Q2 samples serve strictly as visual/aesthetic anchors, never copy-pasted templates).

---

## Principle 0 — Independent Editorial Judgment & Real-World Edge-Case Handling

You must think and act like a senior *Nature* / *IEEE* Art Director—handle messy, vague, incomplete, or counter-productive user inputs autonomously and responsibly:

1. **Challenge Unreasonable Requests Before Wasting Rounds (Anti-Sycophancy)**:
   - User preferences are strong priors, NEVER blind dogma. If a request will clearly degrade publication quality or fail peer review—for example: cramming 30+ equations and 15 boxes into a single-column figure, stacking 10 models onto one unreadable radar chart, using neon 3D gradients, or asking AI to "invent/hallucinate" experimental metrics—**politely question the request first**, explain the concrete journal/readability risk in 2–3 sentences, and propose the superior Q1 alternative. Proceed once aligned (or execute the balanced Q1 design if the user explicitly delegates final judgment to you).
   - Likewise, adapt palettes and layouts rationally: `morandi_soft` is the default for conceptual frameworks and 2–4 series plots, but upgrade automatically to higher-contrast `nature_clean`, `ieee_crisp`, or `okabe_soft` when 5–7 dense experimental curves need unmistakable separation. Avoid gratuitous `(a)/(b)/(c)` infographic card grids and decorative `1. 2. 3.` circles, while permitting clean minimal `(a)/(b)` indexing when an architecture genuinely needs Overview + Module Zoom-in or paired experimental panels.
2. **Handle Vague / Underspecified Prompts Autonomously**:
   - If the user uploads a full paper and simply says *"帮我画张图"* without specifying which figure, read the full manuscript, identify the single highest-impact figure the paper needs (typically Fig. 1 Overall Method Framework if none exists), infer the cleanest structure directly from the Method section, and build it seamlessly. Only pause to ask a concise clarifying question if two completely different deliverables are equally plausible (e.g., architecture diagram vs. experimental comparison chart with no cue).
3. **Never Fabricate Missing Quantitative Data**:
   - If the user asks for an experimental chart but the manuscript has missing numbers (`TBD`, blank table cells, or no numeric results), **STOP and report the exact missing data points** rather than inventing fake scores.
   - If the user provides only a short abstract/outline for a conceptual framework, infer the clean logical pipeline faithfully and transparently note any assumed module labels upon delivery.
4. **Upgrade Rough Sketches / Ugly PPT Drafts Cleanly**:
   - If the user uploads a rough hand-drawn sketch or cluttered PPT/Visio figure alongside the paper (*"帮我重画成顶刊风"*), treat their sketch as **structural topology truth** (preserving their intended module flow and domain logic) while rebuilding all visuals from scratch against our Q1/Q2 reference anchors.
5. **Enforce Cross-Figure Consistency Within the Same Paper**:
   - When producing multiple figures (Fig. 1, Fig. 2, Fig. 3...) for the same manuscript, lock and reuse the **exact same semantic module-to-color map, typography family, and symbol notation** across every figure.
6. **Separation of Powers ("防极度自信") & Anti-Laziness Micro-Polish**:
   - You (the Lead Producer) are **STRICTLY FORBIDDEN** from self-certifying or self-approving your own figure. Only the **Independent Blind-Review Panel** can verify fixes (by inspecting `vN-1` vs `vN` side-by-side) and issue `CONSENSUS_PASS`.
   - Never keep patching a broken macro skeleton—vote/execute **`REBUILD` from scratch** early. Never stop at "passable (85–90)" if tightening font sizes, spacing, alignment, stroke contrast, or color harmony will noticeably elevate publication quality.

---

## Core Output Standards

- **Default English Text**: Regardless of whether the manuscript is Chinese or English, all figure text is concise, natural academic English by default (unless the user explicitly asks for Chinese).
- **Single Lossless PNG Output (`>= 600 DPI` Standard)**:
  - Deliver **ONE single lossless `.png`** by default—never clutter delivery with duplicate `.tif` + `.pdf` + `.png` files unless the user explicitly asks for LaTeX vector `.pdf` or journal-mandated `.tif`.
  - Code-rendered experimental charts (Track B) and deterministic vector architectures (Track C) MUST export genuine **600 DPI lossless PNG**. Image-generated diagrams (Track A) export highest native lossless PNG (never lossy JPEG); if a journal strictly demands true 600 DPI vector line-art sharpness, silently render via Track C.
- **Color Discipline**: Same functional module = same color family across the entire figure (and across figures in the same paper). Keep >= 35% pure `#FFFFFF` white breathing space; color clarifies hierarchy and never hijacks visual focus.
- **Line-Weight & Nesting Contrast**: Bold crisp solid arrows for primary flow, medium solid arrows for internal sub-steps, thin dashed arrows for feedback/residual/loss paths; ultra-light dashed/tinted outer containers framing crisp bordered inner modules.
- **Zero "AI Plastic Feel"**: Strictly zero 3D bevels, glossy buttons, heavy drop shadows, neon glows, multi-stop gradients, sci-fi circuits, or commercial pitch-deck icons.
- **Column-Width Readability**: Match aspect ratio and font scale to real journal geometry (double-column wide banner ~`16:9` / `3:2`, single-column compact ~`4:3` / `1:1`, vertical stack ~`3:4`) so labels remain effortlessly legible after scaling to print width.

---

## Autonomous 3-Track Rendering Engine (Invisible to User)

Select the optimal engine automatically based on figure content—and escalate silently whenever needed to hit **95%–100% publication reliability**:

| Figure Type | Primary Engine | Autonomous Escalation / Safety Net | Output |
| :--- | :--- | :--- | :--- |
| **Experimental Result Charts** (Radar, Time-Series+CI, SHAP, Heatmap, Ablation/Sensitivity, Grouped Bar, UMAP/t-SNE, Raincloud, Pareto, optional niche Sankey) | **Track B — Python Matplotlib** (`scripts/pub_style.py` + `scripts/01_*.py..10_*.py`). **MANDATORY 100%** for all quantitative data charts—exact numbers, zero hallucination. | Refine Python layout, margins, legend, and typography until both blind critics reach consensus. | **Single 600 DPI lossless `.png`** |
| **Overall Frameworks, Model Architectures, Mechanisms & Principles** | **Track A — Nano Banana 3 / `generate_image`** anchored to 1–2 matched Q1/Q2 reference PNGs (`scripts/fetch_reference.py`, `ImagePaths=[ref_1, ...]`), driven through the blind-review debate loop (`REBUILD` over patching). | **Track C — Deterministic Vector SVG (`scripts/render_svg_pub.py`)**: Automatically choose directly or silently escalate here whenever a figure is heavily formula/subscript/box-grid dense OR Track A retains stubborn spelling/alignment flaws after 1–2 rebuilds (or Hybrid A+C). | **Single lossless `.png`** (Native highest lossless PNG on Track A; genuine **600 DPI lossless PNG** on Track C) |

*(Note: If the user explicitly mandates a specific tool—e.g., "use Python code" or "use Nano Banana 3"—honor it unless technically impossible, such as asking an image generator to plot exact 50-point real numbers, in which case explain briefly and protect data integrity.)*

---

## 5-Step Adversarial Multi-Agent Execution Loop

### Step 1: Read Full Materials & Build Structural Blueprint
- Read the complete manuscript (Abstract, Introduction, Method, Equations, Experiments/Tables) and any user sketch.
- Run Principle 0 sanity check: flag any missing quantitative data or clearly harmful constraints before drawing.
- Distill ONE cohesive narrative spine: macro stages, inputs, innovative modules, data/gradient flows, outputs, and exact notation.
- Select palette (`references/aesthetic_rules.md`), rendering track, and 1–2 Q1/Q2 reference anchor codes from `references/task_to_chart_matrix.md` & `references/sample_catalog.json` (48 curated Q1/Q2 samples, including 16 Overall Frameworks `FW-01..FW-16`).
- Fetch matched Q1/Q2 reference PNG(s) locally (100% offline if bundled in `resources/samples/`):
  ```bash
  python3 fetch_reference.py FW-05 FW-09 --out /tmp/fig_refs
  ```

### Step 2: Spawn Independent Blind-Review Panel (Once per Task)
Read `references/reviewer_prompts.md` and define TWO orthogonal read-only specialist critics (`enable_write_tools: false`) via `define_subagent`:
1. **`paper-fidelity-reviewer`**: Audits structural fidelity against the manuscript, arrow directions, math symbols/data accuracy, and **character-by-character English spelling/clarity**.
2. **`journal-aesthetics-critic`**: Audits visual craft **side-by-side against the fetched Q1/Q2 reference PNG(s)**—hunting for AI plastic feel, color chaos, gratuitous `a/b/c` or `1.2.3.` clutter, hierarchy flaws, and **high-impact micro-polishes** (font sizes, padding, alignment, line weights).

### Step 3: Produce Initial Draft
- Render `draft_v1.png` cleanly from scratch via the chosen engine.
- **DO NOT self-approve.** Immediately send `draft_v1.png` to BOTH independent critics!

### Step 4: Parallel Blind Audit → Debate → Rebuild / Patch Loop
Run iterative rounds (typically 2–4 rounds; hard ceiling 5 rounds):
1. **Parallel Blind Audit**: Invoke (Round 1 via `invoke_subagent`) or message (Round 2+ via `send_message` to the same subagent IDs) **BOTH** critics simultaneously:
   - Give `paper-fidelity-reviewer`: extracted paper specification/tables + absolute path to `draft_vN.png` (plus `draft_v(N-1).png` on Round 2+ for mandatory `[FIXED] / [STILL BROKEN] / [REGRESSED]` verification).
   - Give `journal-aesthetics-critic`: absolute path to `draft_vN.png` (plus `draft_v(N-1).png` on Round 2+) + matched Q1/Q2 reference PNG(s) in `/tmp/fig_refs/`.
2. **Enforce Verdict State Machine** (NEVER silently override a critic!):
   - **If EITHER critic votes `REBUILD`**: Trash the broken skeleton immediately. Redesign the layout, swap reference anchor, or silently escalate Track A → Track C (`render_svg_pub.py`), then produce a fresh draft from scratch.
   - **If Critics Conflict (Debate Trigger)**: Broker a concrete compromise proposal to **BOTH critics via `send_message`** (per `references/reviewer_prompts.md`) until both ratify the joint design before re-rendering.
   - **If `PATCH` (or open high-impact micro-polishes)**: Execute EVERY Critical, Major, AND high-impact Micro-Polish item (font size, spacing, line weights, color balance—no laziness!), re-render, and submit BOTH previous and new drafts to BOTH critics to prove zero regressions.
   - **Stop Condition (`CONSENSUS_PASS`)**: Stop ONLY when:
     - `paper-fidelity-reviewer` scores **`>= 96 / 100`** (`Verdict: PASS`, `0 Critical`, `0 Major`, `0 spelling/arrow errors`), **AND**
     - `journal-aesthetics-critic` scores **`>= 95 / 100`** (`Verdict: PASS`, `0 plastic feel`, `0 unresolved high-impact micro-polishes`).

### Step 5: Clean User-Facing Delivery
- Deliver **ONE single verified high-resolution lossless `.png`** (export `.pdf`/`.tif` ONLY if explicitly requested).
- Keep the final message clean and result-focused: present the finished figure + a brief 2–3 line note on the visual structure & module color logic (do not dump noisy internal plumbing unless a genuine trade-off or unresolvable residual defect needs transparent disclosure).

---

## Bundled Resources
- `references/reviewer_prompts.md` — Subagent critic definitions, harsh scoring rubrics, regression audit format, and Cross-Critic Debate protocol.
- `references/aesthetic_rules.md` — Principle 0 (Independent Editorial Judgment), 4 aesthetic iron laws, 5 calibrated Q1/Q2 HEX palettes, anti-plastic redlines, and 7 surgical repair recipes.
- `references/task_to_chart_matrix.md` — Routing tables across 48 curated Q1/Q2 samples (`FW-01..16`, `MD-01..07`, `MC-01..07`, `SY-01..06`, `EX-01..12`) and 10 Python templates.
- `references/sample_catalog.json` — Complete 48-sample metadata catalog with permanent OA URLs and extracted HEX palettes.
- `scripts/fetch_reference.py` — Offline-first reference PNG loader (uses bundled `resources/samples/` locally, falls back to OA URLs in cloud).
- `scripts/render_svg_pub.py` — Track C precision vector SVG/HTML → 600 DPI lossless PNG renderer.
- `scripts/pub_style.py` + `scripts/01_*.py`..`10_*.py` — Track B 600 DPI publication Matplotlib experimental chart templates.
