# 跨学科顶刊论文绘图黄金参考样本库与实战手册

> [!IMPORTANT]
> 本手册对应技能 **`academic-paper-diagrammer`**：**24 张经用户代理首席设计总监（`chief-design-director`）全分辨率严审（全部 `≥ 8.0 / 10`）的顶刊黄金参考库**（23 张 `PUBLISHED-GOLD` + 1 张 `HOUSE-GOLD`）、**3 方向交互式构思选型**、**零方框 *Nature* 编辑部级精密矢量引擎（Track V）**、600 DPI Python 实验图模板（Track P），以及交付前 `≥ 9.0 / 10` 强制把关。默认交付 1 份 600 DPI 无损英文 `.png`。

---

## 一、核心工程结论（已验证 / 已否决）

### 已验证的核心做法
1. **打牢参考地基（Gate 0）**：宁缺毋滥。任何参考图入库前必须经 `chief-design-director` 全分辨率盲审达到 `≥ 8.0 / 10`，彻底清除普通 PPT/Draw.io/拼写错误/廉价剪贴画样本；自研认证标杆（`HOUSE-GOLD`）显式标注且占比严格控制在 `≤ 15–20%`。
2. **先读全文再给 3 个真差异构思方向（Gate 1）**：类比人类研究者翻阅顶刊找灵感的过程，先读完论文并检索黄金参考库，提出 **3 个真正不同视觉隐喻的构图方向**（杜绝“同一套素材换位置”的伪发散），让用户 5 秒定方向后再精雕细琢。
3. **零方框 *Nature* 编辑部级精密矢量系统（Track V）**：
   - 纯白画布 + `≥ 40%` 留白；用**单侧 `3px` 锚定色条 + 极浅无框色洗**和 `0.75pt` 发丝细线彻底取代四边硬方框。
   - **真实科学/数据视觉原语**：白边散点残差图、白缝热力图、排序棒棒糖分布、1D 阈值刻度条、多轨迹突破曲线扇、印刷级堆叠分式与 `STIXGeneral` 数学斜体，配合零交叉半透明贝塞尔丝带。
   - **2-Accent 克制配色**：约 85% 炭黑/灰白中性底色 + 最多 2 个权威强调色（默认深石油蓝 `#1B5278` + 标志朱红 `#C84B2B`，关系图/矩阵辅以静谧青 `#267365`），彻底杜绝 5 色泥浆配色。
4. **分轨引擎路由**：结构化 ML/DL 方法框架、因果截断/时序/图与数学架构 → **Track V（零方框 *Nature* 精密矢量 SVG → 600 DPI PNG）**；真实实验数据图 → **Track P（Python Matplotlib 600 DPI）**；偏艺术概念/物理生物场景插画 → **Track A（Nano Banana 3，严格锚定 1–2 张 `PUBLISHED-GOLD` 参考）**。
5. **用户代理总监把关（Gate 2）**：交付前必须经只读子 Agent `chief-design-director` 全分辨率对照黄金样本严审达到 **`READY_FOR_USER`（`≥ 9.0 / 10`）**，高密公式/数据图并联 `paper-fidelity-reviewer` 逐字核验。

### 已彻底否决的做法
- 四边硬框 + 彩色标题条 + 等高卡片网格的“AI 仪表盘式”框架图。
- 逼迫文生图模型绘制廉价漏斗、火柴人二叉树、粗黑边彩球、精确坐标轴或严格因果时间线。
- 用“同一批图标重新排列”充当多方向构思（大同小异）。
- 未经全分辨率总监审核就把普通 arXiv 图直接塞进参考库。
- 生产者自审自批，或拿“技术忠实度高分”掩盖低劣视觉工艺。

---

## 二、端到端工作流

```mermaid
flowchart TD
    A["通读论文全文 + 独立专业判断"] --> B["检索 24 张总监严审黄金参考库"]
    B --> C["提出 3 个真差异视觉方向 (5秒用户定方向)"]
    C --> D{"图类型与引擎路由"}
    D -->|"结构化框架 / 因果 / 图 / 数学"| E["Track V: 零方框 Nature 精密矢量 (SVG -> 600 DPI)"]
    D -->|"定量实验结果图"| F["Track P: Python Matplotlib (600 DPI)"]
    D -->|"纯艺术概念 / 物理场景插画"| G["Track A: Nano Banana 3 (1-2 张 PUBLISHED-GOLD 参考)"]
    E --> H["全分辨率自检 (零碰撞 / 零交叉 / 白字对比 / 因果保真)"]
    F --> H
    G --> H
    H --> I["Gate 2: chief-design-director 严审 (>= 9.0/10)"]
    I -->|"POLISH / REBUILD"| D
    I -->|"READY_FOR_USER"| J["交付单一 600 DPI 无损英文 PNG"]
```

---

## 三、出版级配色体系（Track V 默认：`nature_editorial`）

| 配色方案 ID | 适用期刊与场景 | 主色 | 辅色 | 强调色 | 辅助中性 | 弱化灰 | 浅色无框洗底 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`nature_editorial`（框架默认）** | *Nature* / *NMI* / *Nature Medicine* 零方框精密矢量 | `#1B5278` | `#267365` | `#C84B2B` | `#7D94A8` | `#8795A6` | `#F6F8FB` |
| **`nature_clean`** | *Nature Comm.* / *NMI* 4–5 组实验曲线 | `#2B5B84` | `#4E9A9A` | `#D96B43` | `#E0A458` | `#7F8C9A` | `#EDF3F8` |
| **`morandi_soft`** | *Information Fusion* / *KBS* / *ESWA* 柔和实验图 | `#4A6B82` | `#6E9887` | `#C97A63` | `#D4A76A` | `#959CA6` | `#F2F4F7` |
| **`finance_exec`** | *Financial Innovation* / *DSS* / *EJOR* 金融运筹 | `#1F4E79` | `#3D7A6E` | `#C85A32` | `#C79B3B` | `#8C96A0` | `#F0F3F6` |
| **`ieee_crisp`** | *IEEE TKDE/TNNLS/TCSS* / *ACM TIST* 高密对比 | `#26547C` | `#2A9D8F` | `#E06D53` | `#E9B44C` | `#6C757D` | `#EEF3F7` |
| **`okabe_soft`** | 5–7 模型色弱友好高区分度曲线 | `#0072B2` | `#009E73` | `#D55E00` | `#E69F00` | `#CC79A7` | `#F3F6FA` |

---

## 四、24 张总监全分辨率严审黄金样本库（全部 `≥ 8.0 / 10`）

### 1. 顶刊编辑部级总览框架（`ED-01` – `ED-06`，6 张，全部 `≥ 9.0 / 10`）

![01. Editorial Overview & Method Frameworks](boards/board_01_editorial_overview.png)

| 编号 | 级别 / 总监分 | 来源 | 核心构图与工艺基因 (Craft DNA) |
| :---: | :---: | :--- | :--- |
| **ED-01** | `PUBLISHED-GOLD` · `9.0` | *Nature*-Style Preprint (OMNI-P3x) | 零方框 `0.5pt` 发丝线、白边散点微图、炭黑+朱红极克制全景总览 |
| **ED-02** | `PUBLISHED-GOLD` · `9.0` | *Nature Medicine* Preprint (MedWorld) | 三层极淡无边框架构带 + 精致局部放大窗，零厚重描边 |
| **ED-03** | `PUBLISHED-GOLD` · `9.0` | *Nature Medicine* Preprint (MedWorld Fig.2) | 单侧 `3px` 色条无框区域 + 丝滑半透明贝塞尔映射宽丝带 |
| **ED-04** | `PUBLISHED-GOLD` · `9.0` | *Nature*-Style Clinical AI (RiskRoute) | 两阶段不确定性门控路由 + 印刷级堆叠数学分式指标 |
| **ED-05** | `PUBLISHED-GOLD` · `9.0` | *Nature Human Behaviour* (2024) | 5 列端到端交叉实证路线图（问题空间→数据→训练→SHAP 归因） |
| **ED-06** | `HOUSE-GOLD` · `9.3` | Certified Precision Vector (LLR) | 严格因果防火墙（`t = τ₀`）+ 离线/在线双相 + 图-矩阵同构 + 零交叉丝带与事后级联扇 |

---

### 2. 范式对比与连续时间演化（`CT-01` – `CT-05`，5 张，`8.0–9.0 / 10`）

![02. Paradigm Contrast & Temporal Evolution](boards/board_02_contrast_temporal.png)

### 3. 核心机制、模型与多智能体闭环（`MC-01` – `MC-04`, `SY-01` – `SY-02`，6 张，`8.0–9.5 / 10`）

![03. Core Mechanisms, Models & Agent Loops](boards/board_03_mechanism_system.png)

### 4. 出版级实验结果图（`EX-01` – `EX-07`，7 张，`8.0–9.0 / 10`）

![04. Publication-Grade Experimental Charts](boards/board_04_experiment.png)

### 5. 10 套 600 DPI Python 实验图模板

![05. Verified Executable Python Experimental Chart Templates](boards/board_05_python_templates.png)

> 完整离线交互式检索与 HEX 色卡复制画廊：直接用浏览器打开 [gallery.html](gallery.html)。
