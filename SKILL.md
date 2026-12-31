---
name: academic-paper-diagrammer
description: General-purpose publication-grade academic figure engineering skill for Computer Science and cross-disciplinary AI+X SCI papers (IEEE TPAMI, TKDE, TNNLS, TII, Information Fusion, KBS, ESWA, ACM TOIS, NeurIPS, ICLR, ICML, KDD, WWW, SIGIR, ACL). Activate whenever the user provides a manuscript, abstract, method section, data table, or rough sketch (Chinese or English) and asks to figure out what plots to make, draw Fig. 1 / principle diagram / overall framework / model architecture / system workflow, plot experimental charts, or generate all figures for a paper. Automatically triages vague vs. explicit prompts, routes conceptual/structural figures (Track A Five-Stage Human-Crafted Workflow) vs. real-data quantitative charts (Track P 600 DPI Python Matplotlib), and enforces a Paper-Wide Consistency Contract (unified style, palette, module-to-color mapping, and math notation across every figure).
---

# academic-paper-diagrammer

Turn any Computer Science or cross-disciplinary AI+X manuscript into publication-ready figures—spanning **principle diagrams, overall frameworks, model architectures, mechanism schematics, system workflows, and quantitative experimental charts**—that look thoughtfully crafted by the paper authors rather than stiff Draw.io flowcharts or glossy AI infographics.

## Stage 0: Adaptive Intent Triage, Engine Routing & Paper-Wide Consistency

Never apply a rigid one-size-fits-all script to user prompts. Read the manuscript and judge how specific the request is before acting:

### 1. Adaptive Prompt Handling (Vague vs. Explicit)
- **Explicit single-figure or detailed instructions** (e.g., *"Read the paper and draw Fig. 1 architecture"* or a list of exact layout constraints): Follow the user's explicit requirements directly without unnecessary back-and-forth. Only push back briefly if a constraint would harm peer review (e.g., fabricating missing numbers or cramming dense tables into an architecture figure).
- **Vague, exploratory, or full-paper requests** (e.g., *"Here is my paper—find suitable figure types and draw them"* or *"Draw all figures in this paper"*): Read the entire manuscript first (existing figure references, Method section, and experimental tables), then output a concise **Paper Figure Plan** (`Fig # | Purpose | Figure Type | Engine (AI vs. Python) | Data Ready?`).
  - If critical decisions are genuinely open (e.g., multiple figures to prioritize or missing table values), ask one focused question to confirm scope before drawing.
  - If the user expects immediate momentum and Fig. 1 is unmistakable, present the Paper Figure Plan together with the initial Stage 2 draft of Fig. 1 so the user can approve both structure and style at once.

### 2. Automatic Engine Routing (AI vs. Programmatic Python)
Choose the right engine autonomously based on figure nature:
- **Track A — AI Five-Stage Human-Crafted Workflow**: Use for **principle diagrams, overall frameworks, model architectures, mechanism schematics, system/agent workflows, and redrawing rough PPT/hand sketches** across any domain or topology.
- **Track P — Deterministic 600 DPI Python Matplotlib**: Mandatory for **any quantitative experimental chart backed by real numbers** (grouped/stacked bars, ablation waterfalls, diverging heatmaps, multi-horizon/scaling curves with CI bands, ROC/PR curves, Pareto fronts, violin/box/raincloud plots, UMAP/t-SNE/SHAP). Never draw real data tables in an image generator, and never fabricate missing values—if numbers are missing, stop and list what is needed.

### 3. Paper-Wide Visual & Notation Consistency Contract (Mandatory for Multi-Figure Papers)
Whenever generating multiple figures for the same manuscript (Fig. 1, Fig. 2, ..., experimental plots), lock one **Paper Style Sheet** before Fig. 1 and enforce it strictly across EVERY figure:
- **Unified Visual Grammar**: Identical background (`#FFFFFF`), flat matte finish, stroke weight hierarchy, corner radius, and font hierarchy across all conceptual figures.
- **1-to-1 Semantic Color Bijection**: Identical modules, data modalities, branches, proposed method (`Ours`), and baseline/external components MUST keep the **exact same color family** across every Track A diagram AND every Track P quantitative chart (e.g., if the proposed core is dusty steel blue in Fig. 1, `Ours` uses the matching steel blue in all ablation/comparison curves and bars).
- **Exact Notation & Terminology Lock**: Preserve identical variable names, subscripts/superscripts, capitalization, abbreviations, and mathematical symbols across all figures and captions.

## Core Craft Principles

1. **Information Subtraction First**: Conceptual and architectural figures communicate topology, core operators, key notation, and phase/causal boundaries only. Never dump experimental table numbers or multi-sentence prose into Fig. 1; leave nuance to the Figure Caption.
2. **Hand-Draft First, Then Lock to Editorial Flat Vector**: Establish natural spacing, open breathing room (`>= 40%` white), and box-free rhythm via an organic hand-drawn draft before converting 1:1 into flat matte vector craft (zero gradients, zero watercolor fuzz, zero drop shadows).
3. **Balanced Morandi Matte Palette + Harmonious Same-Hue Borders**: Color strictly serves functional grouping—never overpowering text or central flow. Pair medium-low saturation Morandi matte fills with fine darker-same-hue vector borders (`~1.1pt`) and high-contrast dark charcoal ink (`#1E293B`). Keep external/third-party modules in neutral pale cool gray.
4. **Surgical Fixes Only (No Over-Polishing)**: Refinement fixes confirmed scientific, notational, or geometric flaws only. Never add extra container boxes, curly brackets, winding detour arrows, or explanatory micro-subtitles to patch minor points.
5. **Quality Over Quantity in References**: Consult `references/task_to_chart_matrix.md` (curated 18-sample CS+X Gold Library) to borrow clean structural craft rather than cloning clutter.

## Track A: Five-Stage Workflow (Principle, Framework, Model & System Figures)

### Stage 1: Information Subtraction & Topology Lock
1. Extract the minimal structural spine: inputs, 3–5 core modules/stages, key mathematical or physical operators, and explicit boundaries (e.g., offline vs. online, training vs. inference, physical vs. cyber, inner loop vs. converged output).
2. Cut ~60% of raw prose and 100% of benchmark scores so every label remains effortless to read at double-column PDF width (~17 cm).
3. Choose routing geometry natural to the paper (never force a paper into an ill-fitting template):
   - *Linear / Feedforward / Causal Pipelines*: Single unidirectional flow with zero backward connector jogs, solid vs. dashed separation for online vs. offline/lookup streams, and level top phase baselines.
   - *Dual-Phase / Encoder-Decoder / Generative Models*: Clean horizontal split (e.g., Training above, Inference below) separated by a single thin dashed divider; keep residual/decomposition provenance exact, repeated operators color-identical, predictor-to-output symbols exact, and stochastic inputs symmetric.
   - *Cyclic / Iterative / Agent / Closed-Loop Systems*: Route outer feedback loops smoothly along the canvas perimeter, keep interior read/write arrows strictly non-crossing, and include an explicit converged/output exit.
   - *Physical / Engineering / Cross-Disciplinary Principle Diagrams*: Combine clean geometric domain primitives (sensors, graphs, waveforms, matrices, blocks) on pure white without cartoon clipart.
4. **Ban UI-Icon Cards & Heading Pills**: Never draw rows of identical square cards filled with generic UI clip-art (play buttons, checklists, folders, cartoon robots) or wrap headings in colored pill boxes. Use plain bold headings and domain-native geometric primitives.

### Stage 2: Organic Hand-Drafted Composition
1. Draft the layout in a clean technical pen-and-soft-wash style on pure white to achieve human-authored spatial calm and avoid rigid flowchart boxes.
2. Audit **macro layout only** (whitespace balance, non-crossing topology, zero UI-icon cards, zero nested boxes). Rebuild immediately if cramped or tangled.

### Stage 3: Surgical Scientific Rigor Polishing
Apply minimal targeted edits while keeping the approved composition intact:
- Enforce exact math notation, operator provenance, color-identical repeated operators, accurate curve monotonicity, and clean line-type semantics.
- Eliminate arrow-text collisions, dangling connectors, backward jogs, or crossing interior arrows.
- Stop before adding clutter—never introduce extra outer frames, brackets, or multi-line explanatory subtitles.

### Stage 4: Style-Locked 2K Editorial Flat Vector Conversion
Freeze the approved Stage 3 structure and convert at **2K resolution** (`image_size: "2K"`):
- Pure `#FFFFFF` solid white background (zero paper grain, zero corner artifacts); at most ONE ultra-pale borderless neutral wash (`#F7F9FC`) when softly grouping an inner loop or sub-engine.
- Balanced Morandi matte solid fills (grayscale ~190–232/255, WCAG >= 7:1 against `#1E293B` charcoal ink) paired with fine darker-same-hue vector borders (`~1.1pt`)—zero gradients, zero drop shadows, zero watercolor blotches.
- Subtle line-weight hierarchy: crisp medium charcoal (`~1.4–1.5pt`) for primary forward flow; finer strokes (`~1.0–1.1pt`) for auxiliary inputs, memory reads/writes, and dashed offline/feedback links.

### Stage 5: Dual-Scale Pre-Submission Audit
Inspect the 2K output at BOTH full zoom and simulated double-column print width (~17 cm) using `references/reviewer_prompts.md`:
- Verify all 6 Macro Veto Gates AND the **Paper-Wide Consistency Check** (matching Fig. 1's palette, module-to-color mapping, visual finish, and math notation on every subsequent figure).
- Fix only confirmed defects; never over-edit a clean, balanced figure.

## Track P: Deterministic 600 DPI Experimental Charts (Python Matplotlib)

For all real-data quantitative plots, execute Python Matplotlib following `references/matplotlib_style_guide.md` (and `scripts/pub_style.py`):
- Pure `#FFFFFF` canvas, thin L-spines (top/right hidden), `mathtext.fontset="stixsans"`, muted academic palettes aligned with the paper's **Paper Style Sheet** (`Ours` always highlighted in the paper's primary hue), clean frameless legends, Unicode minus signs.
- Export single lossless 600 DPI `.png` (add `.pdf` only on explicit request). Never nest `<tspan>` tags in programmatic SVG.
