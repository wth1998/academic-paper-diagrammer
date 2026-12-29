# Routing Matrix: Paper Structure → Director-Audited Gold Reference & Task → Experimental Chart

Every sample in this matrix has been full-resolution audited by the **Chief Design Director (`>= 8.0 / 10`)** — 23 `PUBLISHED-GOLD` figures (*Nature*, *Nature Medicine*, *Nature Human Behaviour*, *Nature Machine Intelligence*, *Nature Communications*, *NeurIPS*, *ICML*, *IEEE Transactions*) plus 1 explicitly tagged `HOUSE-GOLD` precision vector exemplar (`ED-06`).

---

## Table A: Conceptual, Framework, Contrast, Mechanism & Agent Routing (17 Gold Samples)

| Paper Figure Need / Structural Topology | Primary Ref | Secondary Ref | Recommended Track | Gold Craft DNA & Visual Advantage |
| :--- | :---: | :---: | :---: | :--- |
| **Zero-Box *Nature* Editorial Overview** (Data → Learning → Model → Applications) | **ED-01** (`9.0`) | **ED-03** (`9.0`) | **Track V** | 0.5pt hairlines, white-haloed micro-scatters, 2-accent ink+scarlet restraint, pure white open canvas |
| **Offline/Online Dual-Phase + Strict Causal Firewall + Graph-to-Ranking** | **ED-06** (`9.3`, *House*) | **ED-03** (`9.0`) | **Track V** | Borderless single-edge `3px` accent bars, vertical firewall `t = τ₀`, graph↔heatmap isomorphism, stem plot, zero-crossing Bezier ribbon, post-hoc cascade fan |
| **Multi-Layer Conceptual World-Model / Hierarchical System Architecture** | **ED-02** (`9.0`) | **ED-05** (`9.0`) | **Track V / A** | 3 ultra-light borderless functional bands + clean zoomed physical/domain inset |
| **Cross-Paradigm Taxonomy / Multi-Input Mapping via Ribbons** | **ED-03** (`9.0`) | **ED-01** (`9.0`) | **Track V** | Single-edge left accent stripes replacing 4-sided boxes + silky translucent Bezier ribbons |
| **Operational Routing / Triage / Uncertainty Gate / Specialist Deferral** | **ED-04** (`9.0`) | **ED-06** (`9.3`) | **Track V** | 2-stage accept/refer decision gate + calibrated thresholds + true stacked mathematical fractions |
| **Cross-Disciplinary Empirical Study Roadmap** (Problem → Datasets → Models → SHAP) | **ED-05** (`9.0`) | **ED-01** (`9.0`) | **Track V** | 5-column *Nature Human Behaviour* end-to-end empirical study pipeline with restrained semantic accents |
| **Continuous Temporal Evolution / Diffusion / Dynamical State Spine** | **CT-01** (`9.0`) | **MC-02** (`9.0`) | **Track V / P** | Full-width horizontal time spine (`0 .. t₄`) driving vertically aligned 1D curves & 2D smooth landscapes |
| **Fig. 1 Motivation Teaser: Conventional Failure vs. Proposed Paradigm** | **CT-02** (`8.0`) | **CT-04** (`8.0`) | **Track V** | Clean upper/lower split bands contrasting baseline failure mode directly against proposed solution |
| **Pruning / Token Compression / Structural Efficiency Contrast** | **CT-03** (`8.0`) | **ED-04** (`9.0`) | **Track V** | Visual before-vs-after sampling sparsity directly illustrating speedup without verbose text |
| **Online / Async / Preemptive Multi-Regime Execution Timeline** | **CT-04** (`8.0`) | **CT-01** (`9.0`) | **Track V** | Aligned horizontal execution rows sharing a single clock to contrast open-loop vs async monitoring |
| **Offline vs. Online Training Degradation + Loss Geometry + Stage Stability** | **CT-05** (`8.0`) | **MC-01** (`9.5`) | **Track V** | Multi-panel contrast pairing offline/online failure with equation zoom-in to 3D loss surface & 3-stage robustness curve |
| **Core Math / Attention / Generative Operator Anatomy + Search Loop** | **MC-01** (`9.5`) | **ED-01** (`9.0`) | **Track V** | Highest-craft (`9.5/10`) operator anatomy: global attention bias matrices, Fourier geometry & clean Pareto search feedback |
| **Zero-Box 3D Geometric Manifold / High-Dim Representation Cascade** | **MC-02** (`9.0`) | **CT-01** (`9.0`) | **Track A / V** | *Nature*/*Quanta*-caliber translucent 3D manifold shells on pure white canvas with zero bounding boxes |
| **Graph Neural Network + RL Policy/Value + Message-Passing Detail** | **MC-03** (`9.0`) | **MC-04** (`8.0`) | **Track V** | 3-tier *Nature* flat-vector stack: network snapshots → RL loop → clean message-passing zoom-in |
| **Dual-Head / Adversarial / Multi-Task Gradient & Loss-Flow Network** | **MC-04** (`8.0`) | **MC-03** (`9.0`) | **Track V** | Crisp line-style grammar separating forward pass, backprop gradient flow, and test inference |
| **Cyclic Agent Verification / Evolutionary Self-Refinement + Dual Tracks** | **SY-01** (`9.0`) | **ED-04** (`9.0`) | **Track V** | Clean evolutionary agent loop + expanded bidirectional translation tracks (zero robot clipart) |
| **Multi-Agent Population / Market / Ranked-Feed Simulation Ecosystem** | **SY-02** (`8.0`) | **SY-01** (`9.0`) | **Track V** | Minimal flat-vector population-state simulation and softmax/fitness feedback loop |

---

## Table B: Research Task → Quantitative Experimental Chart Matrix (7 Gold Samples + 10 Python Templates)

Choose **2–3 complementary chart types** per paper rather than repeating plain bar charts everywhere (all Python templates export single 600 DPI lossless PNGs via `scripts/pub_style.py`):

| Cross-Disciplinary ML/DL Task Type | Recommended Chart Combination | Gold Reference(s) | Executable Python Template(s) |
| :--- | :--- | :---: | :--- |
| **Multi-Metric Classification & General Benchmark** (Credit, Churn, NLP, Education, Sports) | 1) Grouped Bar w/ Error Bars across datasets<br>2) Multi-Metric Radar (single or faceted)<br>3) Annotated Confusion / Delta Heatmap | **EX-03** (`8.0`), **EX-07** (`9.0`) | `06_grouped_bar_benchmark.py`<br>`01_radar_multimetric.py`<br>`04_annotated_heatmap.py` |
| **Time-Series & Demand Forecasting** (Finance, Supply Chain, Energy, Traffic) | 1) Multi-Horizon Forecast + 95% CI + Zoom Inset<br>2) Temporal Trend + Paired Dual SHAP Attribution | **EX-01** (`8.0`), **EX-07** (`9.0`) | `02_timeseries_forecast_ci.py`<br>`03_shap_feature_attribution.py`<br>`05_ablation_sensitivity.py` |
| **Explainable AI / Factor & Risk Attribution** (Finance, Management, Healthcare, EdTech) | 1) Upper Temporal Trend + Lower Dual SHAP Bar & Beeswarm<br>2) Annotated Correlation / Attribution Heatmap | **EX-01** (`8.0`), **EX-03** (`8.0`) | `03_shap_feature_attribution.py`<br>`04_annotated_heatmap.py` |
| **Ablation Study & Hyperparameter Robustness** (Essential in every ML/DL paper) | 1) Multi-Model Waterfall Ablation Gain Breakdown<br>2) Diverging Delta Heatmap w/ `*` Significance Markers | **EX-02** (`8.0`), **EX-03** (`8.0`) | `05_ablation_sensitivity.py`<br>`04_annotated_heatmap.py` |
| **Representation Learning / Clustering / Domain Adaptation** | 1) Side-by-Side UMAP/t-SNE w/ Covariance Ellipses<br>2) Multi-Panel ID vs OOD Robustness Suite | **EX-07** (`9.0`), **ED-05** (`9.0`) | `07_embedding_tsne_umap.py`<br>`06_grouped_bar_benchmark.py` |
| **Statistical Group / Seed / Intervention Evaluation** (Sports, Education, Social Science) | 1) Raincloud (Half-Violin + Box + Raw Strip Points)<br>2) Diagonal Parity Scatter w/ Significance Markers | **EX-06** (`8.0`) | `08_raincloud_distribution.py` |
| **Multi-Objective Optimization / Accuracy-Latency Trade-Off** (OR, RL, LLM Routing) | 1) Multi-Loop Pareto Frontier + Density Contours / Bubble Plot<br>2) 4-Panel Optimality Gap + Compute + OOD + Recovery Suite | **EX-04** (`9.0`), **EX-07** (`9.0`) | `09_pareto_tradeoff.py`<br>`06_grouped_bar_benchmark.py` |
| *(Niche)* **Conserved Flow Accounting** (Energy / Capital / Material Routing) | Use ONLY when inflows = outflows across categorical stages: Muted 3-Stage Alluvial / Sankey | **EX-05** (`8.0`) | `10_sankey_flow.py` |
