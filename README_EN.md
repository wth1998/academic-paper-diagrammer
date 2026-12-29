<div align="center">

# academic-paper-diagrammer

***Nature*-Editorial Grade Academic Figure Engineering Skill for CS & Cross-Disciplinary AI+X Papers**

[![简体中文](https://img.shields.io/badge/%E8%AF%AD%E8%A8%80-%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-8795A6?style=for-the-badge)](./README.md)
[![English](https://img.shields.io/badge/Language-English-1B5278?style=for-the-badge)](./README_EN.md)

*Provide a complete manuscript (Chinese or English), pick a structural direction in 5 seconds, and receive a zero-box, zero-clipart, 600 DPI lossless English PNG audited to `>= 9.0/10` by an embedded User-Proxy Chief Design Director.*

</div>

---

> [!IMPORTANT]
> **Low Friction for Researchers, Zero Compromise on Craft**: The skill reads your full manuscript, consults a 24-sample Director-audited Gold Reference Library to propose **3 genuinely distinct visual directions** for a 5-second pick, then handles precision vector rendering, 600 DPI Python plotting, and ruthless pre-delivery review autonomously—delivering **one single 600 DPI lossless English `.png`**.

---

## Core Capability Cards

<table>
<tr>
<td width="50%" valign="top">

### 1. Interactive 3-Direction Ideation & 24-Sample Gold Library
- **Inspiration before pixels**: Reads the full paper and consults the curated Gold Reference boards to propose **3 genuinely different visual metaphors** (never 3 shuffles of the same boxes) for rapid user selection.
- **Zero-compromise foundation (Gate 0)**: Every single reference is full-resolution audited by `chief-design-director` (`>= 8.0/10`)—23 `PUBLISHED-GOLD` figures (*Nature*, *Nature Medicine*, *Nature Human Behaviour*, *NMI*, *Nature Comm.*, *NeurIPS*, *IEEE*) plus 1 explicitly tagged `HOUSE-GOLD` (`9.3/10`) precision vector exemplar.

</td>
<td width="50%" valign="top">

### 2. Zero-Box *Nature*-Editorial Precision Vector System
- **Structured ML/DL, Causal, Temporal, Graph & Math Architectures (Track V)**: Eliminates 4-sided card grids and cheap clipart (kitchen funnels, stick trees, thick-outlined icons) in favor of single-edge `3px` accent bars, ultra-light borderless tonal washes, `0.75pt` hairlines, `STIXGeneral` math + stacked fractions, authentic scatter/white-gap heatmap/ranked stem/multi-trajectory primitives, and zero-crossing Bezier ribbons at true 600 DPI.
- **Quantitative Charts (Track P)**: Deterministic 600 DPI Python Matplotlib from real manuscript tables; Nano Banana 3 (Track A) reserved strictly for soft artistic/physical conceptual teasers anchored on `PUBLISHED-GOLD` references.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 3. Embedded User-Proxy Chief Design Director (`chief-design-director`)
- A read-only Art Director subagent audits every candidate at full native resolution against Gold References—catching text/arrow collisions, X-crossings, low contrast, causal leakage, and cheap graphics before the user ever sees a draft.
- **Hard Delivery Gate**: Only **`READY_FOR_USER` (`>= 9.0 / 10`)** ships; paired with `paper-fidelity-reviewer` for equation- or table-dense figures.

</td>
<td width="50%" valign="top">

### 4. Independent Editorial Judgment & Paper-Wide Consistency
- **Constructive Pushback**: Flags peer-review red flags (overloaded single-column figures, 10-model tangled radars, fabricated metrics) and recommends Q1 alternatives.
- **Sketch Redraw & Unified Visual Language**: Rebuilds rough PPT/hand sketches into editorial quality while enforcing identical module-to-color and notation mapping across every figure of a manuscript.

</td>
</tr>
</table>

---

## Visual Preview

<details open>
<summary><b>Expand / Collapse: Editorial Overview Gold Samples (ED-01 – ED-06, all ≥ 9.0/10) & 10 Verified 600 DPI Python Templates</b></summary>

<p align="center">
  <img src="docs/boards/board_01_editorial_overview.png" alt="Editorial Overview Gold Samples (ED-01 to ED-06)" width="96%" />
</p>

<p align="center">
  <img src="docs/boards/board_05_python_templates.png" alt="600 DPI Python Experimental Chart Templates" width="96%" />
</p>

> Browse all 5 contact boards in [docs/PLAYBOOK.md](docs/PLAYBOOK.md) or open [docs/gallery.html](docs/gallery.html) locally for offline interactive filtering and one-click HEX copy.

</details>

---

## Repository Layout

```text
academic-paper-diagrammer/
├── SKILL.md                      # Main Agent Skill specification
├── README.md                     # Chinese documentation (default)
├── README_EN.md                  # English documentation
├── references/
│   ├── aesthetic_rules.md        # Zero-box Nature-editorial precision vector laws & 6 palettes
│   ├── reviewer_prompts.md       # User-Proxy chief-design-director 3 gates & paper-fidelity-reviewer
│   ├── task_to_chart_matrix.md   # 24-sample Gold Reference routing & task-to-chart matrix
│   └── sample_catalog.json       # Metadata, provenance tier, Director scores, craft DNA & HEX swatches
├── scripts/
│   ├── fetch_reference.py        # Offline-first Gold Reference loader (uses resources/samples/)
│   ├── render_svg_pub.py         # Deterministic SVG -> true 600 DPI lossless PNG renderer
│   ├── pub_style.py              # 600 DPI single-PNG publication Matplotlib theme
│   └── 01_*.py ... 10_*.py       # 10 verified 600 DPI experimental chart templates
├── resources/
│   └── samples/                  # 24 Director-audited offline high-res Gold Reference PNGs
└── docs/
    ├── PLAYBOOK.md               # Full handbook & curated reference boards
    ├── gallery.html              # Offline interactive 24-sample Gold gallery
    └── boards/                   # 5 high-resolution category contact boards
```

---

## Local Installation & Usage

### 1. Clone into Your Local Skills Directory

- **Antigravity Global**:
  ```bash
  git clone https://github.com/wth1998/academic-paper-diagrammer.git ~/.gemini/config/skills/academic-paper-diagrammer
  ```
- **Single Paper Workspace**:
  ```bash
  git clone https://github.com/wth1998/academic-paper-diagrammer.git <your-paper-dir>/.agents/skills/academic-paper-diagrammer
  ```

### 2. Install Local Rendering Dependencies (One-Time)

```bash
pip install matplotlib seaborn numpy scipy pillow playwright
playwright install chromium
```

### 3. Usage

Attach any complete manuscript or data table and ask directly (e.g., *"Draw Fig. 1 overall framework for this paper"* or *"Plot 600 DPI comparison and ablation figures from Tables 2–3"*).
