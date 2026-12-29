<div align="center">

# academic-paper-diagrammer

**面向计算机与 AI+X 跨学科论文的 *Nature* 编辑部级科研绘图 Agent Skill**

[![简体中文](https://img.shields.io/badge/%E8%AF%AD%E8%A8%80-%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-1B5278?style=for-the-badge)](./README.md)
[![English](https://img.shields.io/badge/Language-English-8795A6?style=for-the-badge)](./README_EN.md)

*发来完整论文（中文或英文）与需求，5 秒锁定构思方向，直接收获零方框、无“AI 模板/剪贴画味”、经用户代理首席设计总监 `≥ 9.0/10` 严审的 600 DPI 无损英文顶刊成品图*

</div>

---

> [!IMPORTANT]
> **对使用者低摩擦，对质量零妥协**：先通读全文并基于 24 张总监严审黄金样本提供 **3 个真差异视觉方向**供你 5 秒选择；确定方向后，底层矢量精密排版、600 DPI Python 实验绘图、以及交付前 `chief-design-director` 像素级把关全部由 Skill 自动完成，默认交付 **1 份 600 DPI 无损英文 `.png`**。

---

## 核心能力卡片

<table>
<tr>
<td width="50%" valign="top">

### 1. 3 方向交互式构思 + 24 张总监严审黄金参考库
- **先找灵感再落笔**：通读全文后对照黄金参考图板提出 **3 个真正不同视觉隐喻的构图方向**（严禁“换个顺序摆同样方框”的伪发散），用户 5 秒定方向。
- **地基零妥协（Gate 0）**：全部参考图经 `chief-design-director` 全分辨率盲审达到 `≥ 8.0/10`，涵盖 23 张 *Nature* / *Nature Medicine* / *Nature Human Behaviour* / *NMI* / *Nature Comm.* / *NeurIPS* / *IEEE* `PUBLISHED-GOLD` 原图 + 1 张 `HOUSE-GOLD`（`9.3/10`）认证精密矢量标杆。

</td>
<td width="50%" valign="top">

### 2. 零方框 *Nature* 编辑部级精密矢量系统
- **结构化 ML/DL 方法、因果/时序/图与数学架构（Track V）**：彻底抛弃四边硬框与廉价剪贴画（漏斗/火柴人树/粗黑边球），采用单侧 `3px` 锚定色条 + 极浅无框色洗、`0.75pt` 发丝细线、`STIXGeneral` 数学排版与堆叠分式、真实散点/白缝热力图/排序棒棒糖/多轨迹扇与零交叉贝塞尔丝带，真 600 DPI 无损输出。
- **定量实验图（Track P）**：Python Matplotlib 600 DPI 零幻觉精确绘图；纯艺术概念/物理场景插画按需调用 Nano Banana 3（Track A）。

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 3. 用户代理首席设计总监（`chief-design-director`）把关
- 永久内置只读子 Agent **`chief-design-director`** 充当“严苛审稿人 + 顶刊美编总监”，在交付前全分辨率逐像素检查碰撞、线交叉、白字对比度、因果逻辑漏洞与廉价元素。
- **硬门槛**：仅当总监给出 **`READY_FOR_USER`（`≥ 9.0 / 10`）** 才允许交付，复杂公式/表格图同步并联 `paper-fidelity-reviewer` 逐字核验。

</td>
<td width="50%" valign="top">

### 4. 独立专业判断 & 全篇视觉一致
- **主动质疑不合理约束**：面对“一栏硬塞几十公式”“10 模型挤单张雷达图”“编造缺失指标”等高拒稿风险诉求，直接说明审稿隐患并给出顶刊替代方案。
- **草图重绘 & 全篇同色**：将粗糙 PPT/手绘草图按拓扑重建为顶刊质感，并确保同一篇论文所有图共享同一套模块→配色与数学符号体系。

</td>
</tr>
</table>

---

## 黄金参考样本与模板预览

<details open>
<summary><b>展开 / 收起：顶刊编辑部级总览黄金样本（ED-01 – ED-06，全部 ≥ 9.0/10）与 10 套 600 DPI Python 实验图模板</b></summary>

<p align="center">
  <img src="docs/boards/board_01_editorial_overview.png" alt="Editorial Overview Gold Samples (ED-01 to ED-06)" width="96%" />
</p>

<p align="center">
  <img src="docs/boards/board_05_python_templates.png" alt="600 DPI Python Experimental Chart Templates" width="96%" />
</p>

> 完整 5 张高清展示板与选型索引见 [docs/PLAYBOOK.md](docs/PLAYBOOK.md)，离线交互式画廊直接用浏览器打开 [docs/gallery.html](docs/gallery.html)。

</details>

---

## 目录结构

```text
academic-paper-diagrammer/
├── SKILL.md                      # Agent 自动读取并执行的主技能规范
├── README.md                     # 中文文档（默认）
├── README_EN.md                  # English Documentation
├── references/
│   ├── aesthetic_rules.md        # Nature 零方框精密矢量美学规范、反剪贴画红线与 6 套出版配色
│   ├── reviewer_prompts.md       # 用户代理 chief-design-director 三重闸门与 paper-fidelity-reviewer 协议
│   ├── task_to_chart_matrix.md   # 24 黄金样本构图路由与任务→实验图组合矩阵
│   └── sample_catalog.json       # 24 张黄金样本元数据、总监评分、工艺基因与 HEX 色卡
├── scripts/
│   ├── fetch_reference.py        # 离线优先参考图定位脚本（自动读取 resources/samples/）
│   ├── render_svg_pub.py         # 精准矢量 SVG → 真 600 DPI 无损 PNG 渲染器
│   ├── pub_style.py              # 600 DPI 单 PNG 出版级 Matplotlib 样式模块
│   └── 01_*.py ... 10_*.py       # 10 套可执行 600 DPI 实验绘图脚本模板
├── resources/
│   └── samples/                  # 24 张总监严审离线高清黄金参考原图（5 大类）
└── docs/
    ├── PLAYBOOK.md               # 完整中文实战手册与选型索引
    ├── gallery.html              # 本地双击即可打开的离线交互式 24 图黄金样本画廊
    └── boards/                   # 5 张高清分类总览图板
```

---

## 本地安装与使用

### 1. 克隆到你的本地 Skill 目录

- **Antigravity 本地全局生效（推荐）**：
  ```bash
  git clone https://github.com/wth1998/academic-paper-diagrammer.git ~/.gemini/config/skills/academic-paper-diagrammer
  ```
- **仅在单篇论文工作区内生效**：
  ```bash
  git clone https://github.com/wth1998/academic-paper-diagrammer.git <你的论文目录>/.agents/skills/academic-paper-diagrammer
  ```

### 2. 安装 Python 依赖（一次性）

```bash
pip install matplotlib seaborn numpy scipy pillow playwright
playwright install chromium
```

### 3. 日常使用方式

直接附上论文全文（PDF / Markdown / 文本）或数据表提出诉求即可：
- *“这是我写的论文初稿，帮我绘制图 1 总体方法框架图。”*
- *“根据论文表 2 和表 3 的真实实验数据，帮我选最合适的图表类型绘制 600 DPI 对比图和消融图。”*
- *“附件是我用 PPT 画的模型草图和第三章方法，帮我重画成 Nature 风格的模型架构图。”*
