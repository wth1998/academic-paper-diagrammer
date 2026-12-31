<div align="center">

# academic-paper-diagrammer

**General-Purpose Academic Figure Engineering Skill for CS & Cross-Disciplinary AI+X SCI Papers**

[![简体中文](https://img.shields.io/badge/%E8%AF%AD%E8%A8%80-%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-64748B?style=for-the-badge)](./README.md)
[![English](https://img.shields.io/badge/Language-English-487199?style=for-the-badge)](./README_EN.md)

*Target Venues: IEEE TPAMI / TKDE / TNNLS / TII / Information Fusion / KBS / ESWA / Pattern Recognition / ACM TOIS / NeurIPS / ICLR / ICML / KDD / WWW / SIGIR / ACL*

</div>

---

## Core Capabilities

Just attach your manuscript, method section, tables, or rough sketch—no diagramming jargon required:

1. **Adaptive Triage (Vague & Explicit Prompts)**
   * *Clear single-figure requests* -> execute directly following your constraints.
   * *Open-ended or full-paper requests* (e.g., *"Here is my paper—recommend and draw suitable figures"*) -> reads the full paper first, proposes a concise **Paper Figure Plan**, and proceeds smoothly.
2. **Automatic AI vs. Python Routing**
   * **Principle diagrams, frameworks, model architectures, mechanism schematics, system workflows, sketch redraws** -> **Track A (Five-Stage Workflow)**: information subtraction -> organic hand-drawn draft -> surgical scientific polishing -> style-locked 2K editorial flat vector -> dual-scale audit.
   * **Real-data quantitative charts** (bars, waterfalls, heatmaps, CI curves, ROC/PR, Pareto fronts, violin/box, UMAP/SHAP) -> **Track P (Deterministic 600 DPI Python Matplotlib)** using real manuscript tables only.
3. **Paper-Wide Visual & Notation Consistency**
   * Locks one **Paper Style Sheet** across every figure of a manuscript: unified `#FFFFFF` flat matte finish, Morandi middle-tier palette with fine darker-same-hue borders, 1-to-1 module-to-color mapping across both architectures and experimental plots, and exact math notation.

---

## Cross-Paradigm Showcase (Hand-Drawn Draft → 2K Editorial Flat Vector)

### 1. Feedforward / Causal Routing Paradigm

| Hand-Drawn Pre-Final Draft | Style-Locked 2K Editorial Flat Vector |
| :---: | :---: |
| <img src="docs/showcase/01_causal_routing_draft.png" alt="Causal Routing Hand-Drawn Draft" width="100%" /> | <img src="docs/showcase/01_causal_routing_final.png" alt="Causal Routing Final Flat Vector" width="100%" /> |

### 2. Dual-Phase Training / Inference & Signal Decomposition Paradigm

| Hand-Drawn Composition Draft | Style-Locked 2K Editorial Flat Vector |
| :---: | :---: |
| <img src="docs/showcase/02_dual_phase_generative_draft.png" alt="Dual-Phase Generative Hand-Drawn Draft" width="100%" /> | <img src="docs/showcase/02_dual_phase_generative_final.png" alt="Dual-Phase Generative Final Flat Vector" width="100%" /> |

### 3. Cyclic Iterative Agent / System Workflow Paradigm

| Hand-Drawn Initial Draft (Diagnozing UI-Card & Crossing Flaws) | Style-Locked 2K Editorial Flat Vector (Zero Crossings + Exit) |
| :---: | :---: |
| <img src="docs/showcase/03_cyclic_agent_system_draft.png" alt="Cyclic Agent System Initial Draft" width="100%" /> | <img src="docs/showcase/03_cyclic_agent_system_final.png" alt="Cyclic Agent System Final Flat Vector" width="100%" /> |

<details>
<summary><b>Expand / Collapse: Curated 18-Sample CS+X Gold Reference Boards</b></summary>

<p align="center">
  <img src="docs/boards/board_01_cs_x_architectures.png" alt="Curated CS+X Architecture & Model References" width="96%" />
</p>
<p align="center">
  <img src="docs/boards/board_02_experiments_and_workflow.png" alt="Curated Quantitative Plots & Workflow Exemplars" width="96%" />
</p>

</details>

---

## Quick Start

### 1. Install the Skill

* **Global (Recommended)**:
  ```bash
  git clone https://github.com/wth1998/academic-paper-diagrammer.git ~/.gemini/config/skills/academic-paper-diagrammer
  ```
* **Single Paper Workspace**:
  ```bash
  git clone https://github.com/wth1998/academic-paper-diagrammer.git <your-paper-dir>/.agents/skills/academic-paper-diagrammer
  ```

### 2. Optional Python Dependencies (for Track P 600 DPI Charts)

```bash
pip install matplotlib seaborn numpy scipy pillow
```

### 3. Everyday Prompts

* *"Here is my paper—find suitable figure types and draw them."*
* *"Read this paper and draw Fig. 1 system architecture (or principle / framework diagram)."*
* *"Generate all figures for this paper with consistent colors and math notation throughout."*
* *"Redraw my attached PPT sketch into a clean SCI journal figure."*
