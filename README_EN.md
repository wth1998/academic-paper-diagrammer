<div align="center">

# academic-paper-diagrammer

**End-to-End Publication-Grade Academic Figure Engineering Skill for Cross-Disciplinary CS & ML/DL Papers**

[![简体中文](https://img.shields.io/badge/%E8%AF%AD%E8%A8%80-%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-959CA6?style=for-the-badge)](./README.md)
[![English](https://img.shields.io/badge/Language-English-4A6B82?style=for-the-badge)](./README_EN.md)

*Hand over a complete manuscript (Chinese or English) and your goal—receive a crisp, English-labeled, zero-AI-plastic, high-resolution lossless PNG ready for Q1/Q2 journal submission.*

</div>

---

> [!IMPORTANT]
> **Zero-Friction Black-Box Experience**: Users should never have to micromanage whether Nano Banana 3, Python Matplotlib, or deterministic vector SVG builds a figure—nor track internal review rounds. You simply provide the manuscript and goal; the skill autonomously handles engine selection, pushback on counter-productive constraints, independent multi-agent blind review, full rebuilds, and micro-polishing before delivering **one single lossless high-resolution English `.png`** (true **600 DPI** for code and vector renders).

---

## Core Capability Cards

<table>
<tr>
<td width="50%" valign="top">

### 1. Built from Scratch + Invisible 3-Track Engine
- **100% Freshly Drawn**: All 48 curated Q1/Q2 journal figures serve strictly as visual/layout anchors, never copy-pasted templates.
- **Frameworks, Architectures & Principles**: Primary generation via **Nano Banana 3** anchored to Q1/Q2 samples, with seamless automatic escalation to **precision vector SVG → 600 DPI lossless PNG** for formula-heavy layouts or stubborn typography issues.
- **Experimental Result Charts**: 100% programmatic **Python Matplotlib** rendering real paper tables at true **600 DPI lossless PNG**—zero data hallucination.

</td>
<td width="50%" valign="top">

### 2. Separation of Powers: Adversarial Blind Review & Debate
- **Eliminates Self-Approval Blindness**: The Lead Producer is banned from approving its own output and spawns two read-only blind critics in parallel:
  - `paper-fidelity-reviewer`: Audits logic, arrow directions, math symbols, and character-by-character English spelling;
  - `journal-aesthetics-critic`: Audits plastic feel, color restraint, typography, and spacing side-by-side against Q1/Q2 reference anchors.
- **Rebuild Over Patching & Consensus Gate**: Votes `REBUILD` on cluttered skeletons, mediates fidelity-vs-whitespace conflicts via explicit cross-critic debate, verifies `[FIXED / STILL BROKEN / REGRESSED]` across rounds, and stops only at near-100 consensus (Fidelity >= 96, Aesthetics >= 95).

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 3. Independent Editorial Judgment & Edge-Case Handling
- **Constructive Pushback**: Challenges counter-productive constraints (overloaded single-column figures, 10-model tangled radars, neon 3D styles, fabricated metrics) and recommends Q1 alternatives.
- **Ambiguous Prompts**: Reads the full paper to infer the highest-impact figure cleanly when requests are underspecified.
- **Sketch Redraw & Paper-Wide Consistency**: Rebuilds rough PPT/hand sketches into journal polish while preserving semantic module-to-color consistency across all figures in a paper.

</td>
<td width="50%" valign="top">

### 4. Offline 48-Sample Q1/Q2 Reference Library
- Focused on **AI + Cross-Disciplinary ML/DL** (Finance, Supply Chain, Sports, Education, Management, Social Science, Healthcare, Energy), excluding photo-heavy CV and cybersecurity diagrams.
- Curated from *Nature Communications*, *Nature Machine Intelligence*, *Nature Human Behaviour*, *IEEE TKDE / TNNLS / TON*, *ACM TIST*, *Information Fusion*, *KBS*, *ESWA*, and *Financial Innovation*.
- Includes **16 Overall Method Frameworks** + 7 Model Architectures + 7 Core Mechanisms + 6 System Workflows + 12 Task-Aware Experimental Charts + 10 executable 600 DPI Python templates.

</td>
</tr>
</table>

---

## Visual Preview

<details open>
<summary><b>Expand / Collapse: Curated Overall Frameworks (FW-09 – FW-16) & 10 Verified 600 DPI Python Chart Templates</b></summary>

<p align="center">
  <img src="docs/boards/board_01b_framework.png" alt="Overall Method Frameworks Showcase" width="96%" />
</p>

<p align="center">
  <img src="docs/boards/board_06_python_templates.png" alt="600 DPI Python Experimental Chart Templates" width="96%" />
</p>

> Browse all 7 visual boards in [docs/PLAYBOOK.md](docs/PLAYBOOK.md) or open [docs/gallery.html](docs/gallery.html) locally in any browser for offline interactive filtering and one-click HEX copy.

</details>

---

## Repository Layout

```text
academic-paper-diagrammer/
├── SKILL.md                      # Main Agent Skill specification
├── README.md                     # Chinese documentation (default)
├── README_EN.md                  # English documentation
├── references/
│   ├── aesthetic_rules.md        # Principle 0, 4 aesthetic laws & 5 Q1/Q2 HEX palettes
│   ├── reviewer_prompts.md       # Dual blind-critic prompts & cross-critic debate protocol
│   ├── task_to_chart_matrix.md   # 48-sample routing & task-to-chart matrix
│   └── sample_catalog.json       # Full metadata, OA URLs & extracted HEX swatches
├── scripts/
│   ├── fetch_reference.py        # Offline-first reference loader (uses resources/samples/)
│   ├── render_svg_pub.py         # Deterministic SVG -> 600 DPI lossless PNG renderer
│   ├── pub_style.py              # 600 DPI single-PNG publication Matplotlib theme
│   └── 01_*.py ... 10_*.py       # 10 verified 600 DPI experimental chart templates
├── resources/
│   └── samples/                  # 48 offline high-res Q1/Q2 reference PNGs
└── docs/
    ├── PLAYBOOK.md               # Full handbook & visual reference boards
    ├── gallery.html              # Offline interactive 48-sample HTML gallery
    └── boards/                   # 7 high-resolution category boards
```

---

## Local Installation & Usage

### 1. Clone into Your Local Skills Directory

- **Antigravity Global (all local projects)**:
  ```bash
  git clone https://github.com/wth1998/academic-paper-diagrammer.git ~/.gemini/config/skills/academic-paper-diagrammer
  ```
- **Single Paper Workspace**:
  ```bash
  git clone https://github.com/wth1998/academic-paper-diagrammer.git <your-paper-dir>/.agents/skills/academic-paper-diagrammer
  ```
- **Other Agent-Skill-Compatible Tools**: Clone into `~/.claude/skills/academic-paper-diagrammer` or `<project>/.cursor/skills/academic-paper-diagrammer`.

### 2. Install Local Rendering Dependencies (One-Time)

```bash
pip install matplotlib seaborn numpy scipy pillow playwright
# Optional if Chrome is not installed locally:
playwright install chromium
```

### 3. Usage & Ongoing Maintenance

Attach any complete manuscript and ask directly (e.g., *"Draw Fig. 1 overall framework for this paper"* or *"Plot 600 DPI comparison and ablation figures from Tables 2–3"*). Maintain and sync updates anytime via standard `git commit && git push` / `git pull`.
