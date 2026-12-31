<div align="center">

# academic-paper-diagrammer

**面向计算机与 AI+X 跨学科 SCI 期刊的通用科研绘图 Agent Skill**

[![简体中文](https://img.shields.io/badge/%E8%AF%AD%E8%A8%80-%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-487199?style=for-the-badge)](./README.md)
[![English](https://img.shields.io/badge/Language-English-64748B?style=for-the-badge)](./README_EN.md)

*适用期刊与顶会：IEEE TPAMI / TKDE / TNNLS / TII / Information Fusion / KBS / ESWA / Pattern Recognition / ACM TOIS / NeurIPS / ICLR / ICML / KDD / WWW / SIGIR / ACL*

</div>

---

## 一、这是什么？能帮你解决什么问题？

写论文配图时，最常见的两个痛点是：**直接用 AI 画容易有塑料感、堆满小字、逻辑不严谨；自己用 PPT / Draw.io 画又容易满屏方框、配色杂乱、全篇图风格不统一。**

`academic-paper-diagrammer` 是一个**通用型科研绘图 Skill**。你只需要把论文文档、方法章节、实验表格或粗糙草图发给 Agent，剩下的全部由 Skill 自动统筹完成：

1. **模糊需求与明确需求都能接住**
   * **需求明确**（如“绘制 Fig. 1 系统架构图”或给出具体布局约束）：直接按要求执行，不废话反问。
   * **需求模糊或画全篇多图**（如“这是我的论文，帮我找合适的图并画出来”）：通读全文后，先帮你梳理一份《全篇配图规划表》（图号、建议内容、图类型、AI 画还是程序画、数据是否齐全），再稳步推进。
2. **自动判断“AI 精绘”还是“Python 编程绘图”**
   * **原理图、总体框架图、模型架构图、机理示意图、系统流程图、PPT/手绘草图重绘** → 自动走 **Track A（五段式流程）**：信息减法 → 纯白底手绘感起稿定骨 → 科学严谨度微调 → 锁版转 2K 纯平精雕矢量 → 双尺度投稿验收。画出来的图干净、留白足、**像论文作者亲手推敲出来的出版级配图**。
   * **所有含真实数值的实验图**（对比柱状图、消融瀑布图、热力图、置信带折线、ROC/PR、Pareto 前沿、分布图、UMAP/SHAP 等）→ 自动走 **Track P（600 DPI Python Matplotlib）**，严格按真实数据出图，缺数会直接提醒，绝不编造。
3. **全篇视觉与符号全局一致性**
   * 画同一篇论文的多张图时，从 Fig. 1 起即锁定同一套 **Paper Style Sheet**：全篇共享纯白纯平哑光质感、莫兰迪中间档配色、**模块/方法 → 颜色的一一对应**（例如核心方法在架构图和所有实验曲线/柱状图中保持同一主色），以及完全统一的数学符号和上下标。

---

## 二、快速安装与使用指南

### 第 1 步：安装 Skill

将本仓库克隆或解压到你的本地 Agent Skills 目录，重启或新开对话即可自动生效：

* **全局生效（推荐，所有论文项目都能直接调用）**：
  ```bash
  git clone https://github.com/wth1998/academic-paper-diagrammer.git ~/.gemini/config/skills/academic-paper-diagrammer
  ```
* **仅在单篇论文工作区内生效**：
  ```bash
  git clone https://github.com/wth1998/academic-paper-diagrammer.git <你的论文目录>/.agents/skills/academic-paper-diagrammer
  ```

### 第 2 步：安装 Python 绘图依赖（画实验数据图时需要）

```bash
pip install matplotlib seaborn numpy scipy pillow
```

> 可选：如果你希望在本地通过 `scripts/render_svg_pub.py` 将自定义 SVG 渲染为 600 DPI 无损 PNG，可额外安装 `pip install playwright && playwright install chromium`。

### 第 3 步：像平时一样直接发论文提需求

不需要背任何专业提示词，直接上传你的 **论文全文（PDF / Word / Markdown / 文本）**、**实验数据表** 或 **粗糙草图**，用大白话提问即可：

| 你的使用场景 | 直接这样说就行 | Skill 会自动做什么 |
| :--- | :--- | :--- |
| **还没想好怎么配图** | “这是我的论文，帮我找到合适的图形绘制方式并绘制。” | 通读全文 → 输出《全篇配图规划表》→ 区分 AI / Python 引擎 → 按确认顺序逐张绘制 |
| **画单张核心框架 / 原理图** | “阅读论文内容，绘制 Fig. 1 这张系统架构图（或原理图 / 框架图）。” | 自动提炼骨架与因果/阶段边界 → 先出清爽手绘草稿定骨 → 精修细节 → 锁版转 2K 严谨平涂矢量 |
| **一次画完全篇所有图** | “阅读论文内容，绘制这里的所有图形。” | 锁定全篇统一配色与符号表 → 原理/架构图走 AI 精雕，实验图走 Python 600 DPI，确保全篇视觉统一 |
| **升级旧草图 / PPT 图** | “附件是我用 PPT 画的模型草图，结合论文方法章节帮我重绘成顶刊风格。” | 保留拓扑逻辑，去除杂乱方框与廉价图标，重绘为纯白通透的 SCI 期刊质感 |
| **画真实实验结果图** | “根据论文表 2 和表 3 的真实数据，绘制 600 DPI 对比图和消融图。” | 自动匹配最合适的实验图表类型，用 Python 确定性输出 600 DPI 无损 PNG |

### 第 4 步：推荐的分阶段微调方式

高质量的科研配图通常不是一步到位，推荐按 **2–3 轮轻量协作**完成：
1. **先看草稿定骨架**：确认模块划分、箭头流向、阶段/因果边界是否符合论文逻辑；
2. **指出局部微调点**：修正具体符号、模块主次或排版留白（只修真实问题，避免越加越乱，文字解释留给 Figure Caption）；
3. **锁版输出终图**：骨架满意后直接锁版转成 2K 纯平哑光矢量终图，插进双栏 PDF 清晰耐看。

---

## 三、绘制效果展示（手绘草稿 → 2K 严谨矢量对照）

以下 3 组实测案例覆盖计算机与交叉学科论文的典型结构，展示同一套通用 Skill 如何从**手绘定骨草稿**平滑进化为**可直接投稿的 2K 纯平精雕矢量终图**：

### 案例 1 · 前向因果 / 特征融合与排序架构

| 手绘感定稿前草稿（先确立自然留白与因果骨架） | 锁版 2K 严谨平涂矢量终图（莫兰迪哑光 + 同色系细边） |
| :---: | :---: |
| <img src="docs/showcase/01_causal_routing_draft.png" alt="前向因果架构手绘草稿" width="100%" /> | <img src="docs/showcase/01_causal_routing_final.png" alt="前向因果架构严谨矢量终图" width="100%" /> |

### 案例 2 · 双阶段训练/推理与信号分解架构

| 手绘定骨草稿（暴露并修严残差溯源与符号对称） | 锁版 2K 严谨平涂矢量终图（同算子同色、双页叠边） |
| :---: | :---: |
| <img src="docs/showcase/02_dual_phase_generative_draft.png" alt="双阶段生成架构手绘草稿" width="100%" /> | <img src="docs/showcase/02_dual_phase_generative_final.png" alt="双阶段生成架构严谨矢量终图" width="100%" /> |

### 案例 3 · 循环迭代型系统 / 智能体工作流

| 手绘初稿（识别出 UI 图标卡片化与跨线交叉问题） | 锁版 2K 严谨平涂矢量终图（零交叉周界回环 + 显式收敛出口） |
| :---: | :---: |
| <img src="docs/showcase/03_cyclic_agent_system_draft.png" alt="循环迭代系统手绘初稿" width="100%" /> | <img src="docs/showcase/03_cyclic_agent_system_final.png" alt="循环迭代系统严谨矢量终图" width="100%" /> |

<details>
<summary><b>展开查看：内置 18 张精选 CS+X 黄金参考图板（宁缺毋滥）</b></summary>

<p align="center">
  <img src="docs/boards/board_01_cs_x_architectures.png" alt="精选 CS+X 架构与模型参考图板" width="96%" />
</p>
<p align="center">
  <img src="docs/boards/board_02_experiments_and_workflow.png" alt="精选定量实验图与工作流示范图板" width="96%" />
</p>

</details>

---

## 四、仓库目录说明

```text
academic-paper-diagrammer/
├── SKILL.md                             # Agent 自动读取执行的核心技能规范（含需求研判、引擎路由与五段式流程）
├── README.md                            # 中文使用手册与跨范式效果图展示（默认）
├── README_EN.md                         # English Documentation
├── references/
│   ├── aesthetic_rules.md               # 美学规范、莫兰迪哑光配色表与全篇一致性约束
│   ├── reviewer_prompts.md              # 6 项一票否决闸门与双尺度投稿前审稿协议
│   ├── task_to_chart_matrix.md          # 18 张精选参考库与任务→图表路由矩阵
│   ├── matplotlib_style_guide.md        # 600 DPI Python Matplotlib 出版级绘图样式规范
│   └── sample_catalog.json              # 精标参考库元数据（含可借鉴基因与避坑提示）
├── scripts/
│   ├── pub_style.py                     # 600 DPI Matplotlib 统一配色与出版样式模块
│   ├── fetch_reference.py               # 离线优先参考图调用脚本
│   └── render_svg_pub.py                # 确定性 SVG -> 600 DPI PNG 渲染器
├── resources/
│   └── samples/                         # 18 张精选离线高清 CS+X 参考原图
└── docs/
    ├── showcase/                        # 3 类异构范式「手绘草稿 → 2K 严谨矢量」完整对照图
    └── boards/                          # 2 张高清分类参考图板
```
