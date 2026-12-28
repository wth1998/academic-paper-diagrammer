<div align="center">

# academic-paper-diagrammer

**面向计算机跨学科机器学习/深度学习论文的端到端出版级科研绘图 Agent Skill**

[![简体中文](https://img.shields.io/badge/%E8%AF%AD%E8%A8%80-%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-4A6B82?style=for-the-badge)](./README.md)
[![English](https://img.shields.io/badge/Language-English-959CA6?style=for-the-badge)](./README_EN.md)

*发来一篇完整论文（中文或英文），提出需求，直接收获无“AI 塑料感”、默认全英文的高分辨率无损顶刊级成品图*

</div>

---

> [!IMPORTANT]
> **对使用者完全无感（黑盒体验）**：你不需要关心底层什么时候调用 Nano Banana 3、什么时候切 Python 代码、什么时候悄悄切入高精度矢量渲染，也不需要操心多轮盲审和推倒重构——你只管给论文和需求，中间所有选型、权衡、审图、辩论与细节打磨全部由 Skill 内部自主完成，默认交付 **1 份高分辨率无损英文 `.png`**（代码与矢量图默认 **600 DPI**）。

---

## 核心能力卡片

<table>
<tr>
<td width="50%" valign="top">

### 1. 全新绘制 + 无感三轨道引擎
- **全新从零绘制**：48 张 Q1/Q2 顶刊样本仅作视觉与构图锚点，每张图均按你的论文逻辑全新构建。
- **架构图与原理图**：主力调用 **Nano Banana 3** 对标顶刊样本生成；遇密集公式/表格或顽固拼写瑕疵时，自动无感切入 **确定性 SVG → 600 DPI 无损 PNG** 兜底。
- **实验结果图**：100% 由 **Python Matplotlib 代码**基于论文真实表格精确渲染（600 DPI 无损单 PNG），杜绝数据幻觉。

</td>
<td width="50%" valign="top">

### 2. 制作与盲审分离的多专家辩论闭环
- **根治主 Agent 极度自信**：画图的主控 Agent 严禁自评放行，自动拉起两位独立只读审稿专家并行盲审：
  - `paper-fidelity-reviewer`：核查逻辑、箭头方向与逐字符英文拼写；
  - `journal-aesthetics-critic`：对照 Q1/Q2 原图审查塑料感、配色、字号与留白。
- **推倒重构 + 冲突辩论 + 细节不偷懒**：烂骨架直接 `REBUILD` 重画；专家意见冲突时发起辩论达成折中共识；连续轮次强制对照上一版验证 `FIXED / STILL BROKEN / REGRESSED`，直至双专家共识 ≥ 95 分。

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 3. 独立专业判断 & 复杂场景自主兜底
- **质疑不合理需求**：如果把几十个公式硬塞单栏、把 10 个模型挤进一张雷达图或要求编造实验数据，先专业指出审稿风险并给出更优方案。
- **模糊需求自主补全**：仅给整篇论文说“画张图”时，自动定位全篇最核心的 Fig. 1 总体框架并构建。
- **草图重绘 & 全篇配色统一**：支持把粗糙 PPT/手绘草图按顶刊质感重画，并锁定全篇多图的“同模块同色”体系。

</td>
<td width="50%" valign="top">

### 4. 48 张 Q1/Q2 离线顶刊样本库
- 聚焦 **AI + 交叉学科**（金融、供应链、体育、教育、管理、社科、医疗、能源等），刻意剔除纯 CV 实拍与网络安全协议图。
- 精选自 *Nature Communications*、*Nature Machine Intelligence*、*Nature Human Behaviour*、*IEEE TKDE / TNNLS / TON*、*ACM TIST*、*Information Fusion*、*KBS*、*ESWA*、*Financial Innovation* 等期刊。
- 内含 **16 张总体方法框架图** + 7 张模型结构 + 7 张原理机制 + 6 张系统流程 + 12 张多任务实验结果图 + 10 套 600 DPI Python 模板。

</td>
</tr>
</table>

---

## 精选样本与模板预览

<details open>
<summary><b>展开 / 收起：总体方法框架图代表样本（部分：FW-09 – FW-16）与 10 套 600 DPI 莫兰迪实验图模板</b></summary>

<p align="center">
  <img src="docs/boards/board_01b_framework.png" alt="Overall Method Frameworks Showcase" width="96%" />
</p>

<p align="center">
  <img src="docs/boards/board_06_python_templates.png" alt="600 DPI Python Experimental Chart Templates" width="96%" />
</p>

> 完整 7 张分类高清展示板与选型对照表见 [docs/PLAYBOOK.md](docs/PLAYBOOK.md)，离线交互式画廊直接用浏览器打开 [docs/gallery.html](docs/gallery.html)。

</details>

---

## 目录结构

```text
academic-paper-diagrammer/
├── SKILL.md                      # Agent 自动读取并执行的主技能规范
├── README.md                     # 中文文档（默认）
├── README_EN.md                  # English Documentation
├── references/
│   ├── aesthetic_rules.md        # 独立审美判断原则、四大铁律与 5 套 Q1/Q2 HEX 配色
│   ├── reviewer_prompts.md       # 双盲审子 Agent 提示词与跨专家辩论协议
│   ├── task_to_chart_matrix.md   # 48 样本构图选型与任务→实验图组合矩阵
│   └── sample_catalog.json       # 48 张顶刊样本元数据、原文链接与 HEX 色卡
├── scripts/
│   ├── fetch_reference.py        # 离线优先参考图定位脚本（自动优先读取 resources/samples/）
│   ├── render_svg_pub.py         # 精准矢量 SVG → 600 DPI 无损 PNG 渲染器
│   ├── pub_style.py              # 600 DPI 单 PNG 出版级 Matplotlib 样式模块
│   └── 01_*.py ... 10_*.py       # 10 套可执行 600 DPI 实验绘图脚本模板
├── resources/
│   └── samples/                  # 48 张离线高清 Q1/Q2 顶刊原图（按 5 大类归档）
└── docs/
    ├── PLAYBOOK.md               # 完整中文实战手册与选型索引
    ├── gallery.html              # 本地双击即可打开的离线交互式 48 图样本画廊
    └── boards/                   # 7 张高清分类总览图板
```

---

## 本地安装与使用

### 1. 克隆到你的本地 Skill 目录

- **Antigravity 本地全局生效（推荐，所有论文目录通用）**：
  ```bash
  git clone https://github.com/wth1998/academic-paper-diagrammer.git ~/.gemini/config/skills/academic-paper-diagrammer
  ```
  > Windows PowerShell 路径：`git clone https://github.com/wth1998/academic-paper-diagrammer.git "$HOME\.gemini\config\skills\academic-paper-diagrammer"`

- **仅在单篇论文工作区内生效**：
  ```bash
  git clone https://github.com/wth1998/academic-paper-diagrammer.git <你的论文目录>/.agents/skills/academic-paper-diagrammer
  ```

- **其他兼容 Agent Skills 标准的本地工具**：同样克隆至 `~/.claude/skills/academic-paper-diagrammer` 或 `<项目>/.cursor/skills/academic-paper-diagrammer`。

### 2. 安装 Python 依赖（一次性）

```bash
pip install matplotlib seaborn numpy scipy pillow playwright
# 若本机未安装 Chrome，可选执行：
playwright install chromium
```

### 3. 日常使用方式

安装完成后，在新对话里直接附上论文全文（PDF / Word / Markdown / 文本皆可）并提出诉求即可：
- *“这是我写的论文初稿，帮我绘制图 1 总体方法框架图。”*
- *“根据论文表 2 和表 3 的真实实验数据，帮我选最合适的图表类型绘制实验对比图和消融图。”*
- *“附件是我自己用 PPT 画的模型草图和正文第三章，帮我重画成顶刊风格的模型架构图。”*

### 4. 定期维护与更新

```bash
# 本地新增样本或微调规则后，一键同步到 GitHub
git add . && git commit -m "Update samples or aesthetic rules" && git push

# 在其他电脑拉取最新技能库
git pull
```
