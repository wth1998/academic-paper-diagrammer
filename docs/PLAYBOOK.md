# 跨学科顶刊论文绘图参考样本库与实战手册

> [!IMPORTANT]
> 本手册已完整封装为标准技能 **`academic-paper-diagrammer`**，内置 **48 张** Q1/Q2 顶刊样本（含 16 张总体方法框架图）、**三轨道混合渲染引擎**（架构/原理图主力 Nano Banana 3 对标顶刊原图、实验图 100% Python 代码 600 DPI 渲染、矢量 SVG→600 DPI 无损 PNG 兜底）以及 **主控与盲审分离的多专家辩论闭环**（主控 Agent 严禁自评放行，必须经由独立的「论文逻辑审查员 + 顶刊美学主审」双盲审打分、回归核查与辩论共识后定稿，默认交付 1 份高分辨率无损英文 `.png`）。

---

## 一、核心机制：独立判断 + 三轨道渲染 + 多专家盲审辩论闭环

```mermaid
flowchart TD
    A["1. 通读完整论文 & 独立专业判断\n(理性权衡配色/版式，不盲从低效偏好)"] --> B["2. 选轨与顶刊对标\nTrack A Nano Banana 3 | Track B Python实验图 | Track C 矢量SVG兜底"]
    B --> C["3. 主控 Agent 生成候选稿\n(严禁主控自评通过)"]
    C --> D1["独立盲审专家 A\npaper-fidelity-reviewer\n(逐字核查逻辑/箭头/英文拼写)"]
    C --> D2["独立盲审专家 B\njournal-aesthetics-critic\n(对照Q1原图查塑料感/配色/字号间距)"]
    D1 --> E{"双盲审裁决 & 冲突辩论"}
    D2 --> E
    E -->|"任一票 REBUILD\n(骨架凌乱/需推倒)"| R["彻底弃稿重构\n(换骨架 / 必要时切入 Track C 矢量兜底)"]
    R --> C
    E -->|"两专家意见冲突\n(如信息量 vs 留白)"| M["主控发起跨专家辩论\n提出折中方案直至双方签署共识"]
    M --> C
    E -->|"PATCH 或存在高收益微调\n(字号/对齐/线宽/色差)"| P["定向修改 + 下轮强制对照上一版\n逐条标注 FIXED / STILL BROKEN / REGRESSED"]
    P --> C
    E -->|"双专家共识 PASS\n逻辑>=96 & 美学>=95 & 零遗留微调"| F["交付单一高分辨率无损英文 PNG\n(代码/矢量默认 600 DPI)"]
```

### 四条底线工程原则
1. **独立专业判断（反迎合）**：用户审美倾向（如偏爱莫兰迪、反感滥用 `a/b/c`）作为高权重先验，但绝不机械死守——例如多折线密集对比时优先保证高区分度，复杂模型确需“总览+局部放大”时保留克制的 `(a)/(b)`；有取舍直接坦诚说明。
2. **制作与盲审彻底分离（根治极度自信）**：画图的主 Agent 严禁给自己打分放行；两位盲审子 Agent 无沉没成本偏见，且后续轮次必须同时对照上一版与当前版，逐条核实旧缺陷到底是真的 `[FIXED]` 还是 `[STILL BROKEN / REGRESSED]`。
3. **推倒重构优先于烂骨架修补**：只要任一专家判 `REBUILD` 或 Track A 连续修补仍残留拼写/对齐问题，立即弃稿重构或切入 **Track C（确定性 SVG → 600 DPI 无损 PNG）**，实现字号、间距、公式上下标与 HEX 色号的像素级可控修改。
4. **细节打磨不偷懒**：85–90 分不算完工；只要字号层次、框内留白、箭头粗细对比、配色平衡等微小调整能明显拉升成图质感，专家会拒绝签发 `PASS`，直至打磨到 **双专家共识 ≥ 95 分**。

---

## 二、5 套实测 Q1/Q2 顶刊低饱和配色体系（框架默认：`morandi_soft`）

| 配色方案 ID | 适用期刊与学科气质 | 主色 (Ours/核心) | 辅色 (融合/交互) | 强调色 (反馈/重点) | 辅助暖色 | 中性灰 (基线) | 容器浅底 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`morandi_soft`（框架默认）** | *Information Fusion* / *KBS* / *ESWA* / 通用 AI+X | `#4A6B82` | `#6E9887` | `#C97A63` | `#D4A76A` | `#959CA6` | `#F2F4F7` |
| **`nature_clean`** | *Nature Comm.* / *NMI* / 综合科学 | `#2B5B84` | `#4E9A9A` | `#D96B43` | `#E0A458` | `#7F8C9A` | `#EDF3F8` |
| **`finance_exec`** | *Financial Innovation* / *DSS* / 金融运筹 | `#1F4E79` | `#3D7A6E` | `#C85A32` | `#C79B3B` | `#8C96A0` | `#F0F3F6` |
| **`ieee_crisp`** | *IEEE TKDE/TNNLS/TCSS/TII* / *ACM TIST* | `#26547C` | `#2A9D8F` | `#E06D53` | `#E9B44C` | `#6C757D` | `#EEF3F7` |
| **`okabe_soft`** | 5–7 模型高区分度色弱友好实验对比 | `#0072B2` | `#009E73` | `#D55E00` | `#E69F00` | `#56B4E9` | `#F3F6FA` |

---

## 三、48 张 Q1/Q2 精选顶刊样本图板与选型索引

### 1. 总体方法框架图（16 张：`FW-01` – `FW-16`）

#### Part 1：`FW-01` – `FW-08`

![01A. Overall Method Frameworks Part 1](boards/board_01a_framework.png)

#### Part 2：`FW-09` – `FW-16`

![01B. Overall Method Frameworks Part 2](boards/board_01b_framework.png)

| 编号 | 期刊来源 | 构图范式 | 最佳适用论文结构 |
| :---: | :--- | :--- | :--- |
| **FW-01** | *IEEE TKDE* (2026) | 三条浅色水平泳道 + 师生协同蒸馏 | 双分支/师生蒸馏、冻结 vs 可训练模块严格同色对比 |
| **FW-02** | *Knowledge-Based Systems* (2026) | 三层递进 + 深蓝顶栏核心卡片区 | 表格/统计 ML、金融风控、含核心公式推导的 3 阶段架构 |
| **FW-03** | *IEEE Transactions* (2026) | **总-分局部放大** (Overview + 3 Zoom-in) | 时序/缺失值/复杂多模块模型（上主干、下三细节放大盒） |
| **FW-04** | *Nature Human Behaviour* (2024) | 5 列端到端交叉研究路线图 | AI+经管/行为决策/教育/体育全流程（数据→训练→SHAP 评估） |
| **FW-05** | *IEEE TKDE* (2025) | **莫兰迪一体式因果解耦与去混杂框架** | 因果+深度学习、多模态缺失去偏（零编号连贯单画布典范） |
| **FW-06** | *NeurIPS* (2026) | 左侧源栏 + 右侧迭代优化与记忆循环 | 自动工作流优化、自反思修复、跨轮记忆反馈框架 |
| **FW-07** | Accepted Journal (2026) | 三栏彩边白底框架 (NL→条件→时序生成) | LLM + 结构化表格/时序生成，承载高密度 Schema 与曲线 |
| **FW-08** | *ACM TIST* (2026) | 横向阶段流 + 对齐 Problem/Solution 矩阵 | 多阶段训练/微调总览，直观呈现每阶段痛点与对策 |
| **FW-09** | *ESWA* (2026) | **莫兰迪双路平衡与门控融合表格回归** | 不平衡表格/信用风控/异常回归，数据级+算法级双路门控融合 |
| **FW-10** | *IEEE Transactions* (2026) | **中轴垂直主干 + 左右双侧放大微调** | 大模型+时间序列预测（金融/电力/需求）、LoRA 轻量化微调 |
| **FW-11** | *IEEE TNNLS* (2025) | **多跳图证据学习与不确定性融合一体流** | 图网络、级联违约风险、不确定性量化与可信决策融合 |
| **FW-12** | *IEEE Transactions* (2025) | **上下双层超图学习 + 大模型桥接融合** | 推荐/实体关系超图 + LLM 语义桥接（等明度柔和莫兰迪四色） |
| **FW-13** | *Nature Communications* (2026) | **三层极简大模型分层评估与聚合框架** | 教育评分、金融研报分析、多维度文本+指标综合风险分层 |
| **FW-14** | *Nature Communications* (2026) | **同心嵌套多层治理/约束/决策概念框** | 经管/治理/合规/多层次约束理论模型（极简高级嵌套构图） |
| **FW-15** | *IEEE TKDE* (2025) | **两阶段表格+LLM 粗筛与精排验证** | 金融财报数值核对、表格问答、两阶段检索-精排交叉建模 |
| **FW-16** | *IEEE TNNLS* (2026) | **极简端到端掩码时序自编码主干** | 自监督时序预训练、传感器/金融/体育序列重建（极致清爽零外框） |

---

### 2. ML/DL 模型结构图（`MD-01` – `MD-07`，7 张）

![02. ML/DL Model Architectures Showcase](boards/board_02_model.png)

### 3. 核心算法与机制原理图（`MC-01` – `MC-07`，7 张）

![03. Core Mechanisms & Principles Showcase](boards/board_03_mechanism.png)

### 4. 系统架构与多角色协作流程图（`SY-01` – `SY-06`，6 张 — 按需用于偏系统平台/多智能体论文）

![04. System Architectures & Workflows Showcase](boards/board_04_system.png)

### 5. 任务导向型实验结果图（`EX-01` – `EX-12`，12 张）

![05. Task-Aware Experimental Charts Showcase](boards/board_05_experiment.png)

#### 任务类型 → 推荐实验图组合速查表

| 论文核心任务类型 | 推荐实验图组合（2–3 种互补） | 对标顶刊样本 | 对应可执行 Python 模板 |
| :--- | :--- | :---: | :--- |
| **多指标综合分类/通用评测** | ① 跨数据集分组柱状+误差棒 ② 多维雷达图（单图/分面） ③ 混淆矩阵热力图 | `EX-01`, `EX-02`, `EX-12` | `06_grouped_bar_benchmark.py`<br>`01_radar_multimetric.py`<br>`04_annotated_heatmap.py` |
| **时序/需求/金融价格预测** | ① 多步预测拟合+95%置信带+局部放大窗 ② 多数据集敏感性/步长曲线 ③ 时序+SHAP 联合图 | `EX-05`, `EX-11` | `02_timeseries_forecast_ci.py`<br>`05_ablation_sensitivity.py` |
| **金融/管理/教育可解释性归因** | ① 双栏全局重要性+SHAP 蜂群图 ② 极简水平棒棒糖排序 ③ 相关性/注意力热力图 | `EX-03`, `EX-04`, `EX-05` | `03_shap_feature_attribution.py`<br>`04_annotated_heatmap.py` |
| **消融实验 & 超参稳健性（必画）** | ① 瀑布增益拆解图或双栏消融+敏感性曲线 ② 多基准发散差值热力矩阵（带 `*` 显著性） | `EX-06`, `EX-07`, `EX-11` | `05_ablation_sensitivity.py`<br>`04_annotated_heatmap.py` |
| **表征学习 / 聚类 / 领域迁移** | ① 对比式 UMAP/t-SNE 嵌入散点（含置信椭圆与轮廓系数） ② ID vs OOD 迁移对比 | `EX-12`, `FW-04` | `07_embedding_tsne_umap.py`<br>`06_grouped_bar_benchmark.py` |
| **跨组/跨折统计分布检验** | ① 云雨图（半小提琴+箱线+原始散点） ② 45° 对角线逐样本胜负散点 | `EX-10` | `08_raincloud_distribution.py` |
| **多目标优化 / 精度-效率权衡** | ① 帕累托前沿与精度-时延气泡图 ② 四合一综合优化与鲁棒性面板 | `EX-08`, `EX-12` | `09_pareto_tradeoff.py`<br>`06_grouped_bar_benchmark.py` |
| *（小众按需）***总量守恒分流/迁徙** | 仅在“流入总量 = 流出总量”的资金/物料/能量流转场景选用：极简莫兰迪细柱桑基图 | `EX-09` | `10_sankey_flow.py` |

---

## 四、10 套 600 DPI Python 实验图模板预览

全部 10 套脚本默认导出单一 **600 DPI 无损 PNG**，内置 5 套顶刊配色（默认 `morandi_soft`）：

![06. Verified Executable Python Experimental Chart Templates](boards/board_06_python_templates.png)
