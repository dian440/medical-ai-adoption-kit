# medical-ai-adoption-kit｜医疗 AI 临床采纳工具包

> ### 医疗 AI 往往不是败在模型，而是败在“采纳”。

> *我们的工作假设：工作流适配与临床采纳是医疗 AI 落地的主要卡点；本工具包聚焦这一层，不评价模型本身优劣。这是一个问题框架，不是普适因果结论。*

**一个 Agent Skill + 模板 + 可运行参考实现：把临床痛点变成可验收的需求、可回退/可反馈/可复核的工作流，以及一个有边界的首轮试点计划（尚未启动）。**

[![Agent Skill](https://img.shields.io/badge/Agent-Skill-0b223d)](#-使用方式)
[![Demo included](https://img.shields.io/badge/Demo-included-b58b46)](demo/hui-yuan-tu/)
[![License MIT](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Not medical advice](https://img.shields.io/badge/Not-medical%20advice-c0392b)](#-它不是什么)

[English README](README.md)

![参考实现：回原图工作台](demo/hui-yuan-tu/screenshots/02_叠加复核_反馈.png)

*参考实现：**回原图（Back-to-Original）** 影像 AI 采纳工作台 **v0.4 本机上传版**——内置图为**合成教学示意**（非真实患者）；R1–R4 + R7–R9 已实现（开发+自动自测；覆盖为子集，详见 `README.md` 的 “What was actually self-tested”）、R5 部分、R6 真实用户测试未执行。上传图仅本机内存、不上传服务器/不写localStorage；无后端/登录/真实审计留存。*

## 为什么做这个

大多数医疗 AI 项目只展示一个**模型**：分割图、分数、聊天回复。然后撞上真正的墙：

- 医生问：**“叠加层会不会遮住原图？能不能一键回到原图？”**
- 评估者问：**“做到什么算完成？验收标准是什么？”**
- 科室问：**“如果标错了，怎么反馈？谁复核？谁负责？”**
- 开发者问：**“能不能不接真实患者，先做一个小而安全的试点？”**

**采纳是产品问题，不是模型问题。** 它需要需求、验收、人机控制、反馈、升级复核、评测和边界试点。这个工具包把这套流程打包给 AI Agent 和人使用。

## 谁适合用

- 做医疗 AI / 医疗 Agent 的**工程师、独立开发者、创业者**：让 demo 可评审、可测试、可安全地给医生看。
- **医疗 AI 产品经理/实习生**：需求—验收—测试—试点的结构化方法。
- **医生/临床老师/医学生**：不用真实患者数据，也能结构化评审一个医疗 AI 原型。
- **Agent Skill 用户**：一个真正有领域壁垒的 skill，输出真实交付物，不是聊天。

## 仓库内容

| 部分 | 内容 |
|---|---|
| **[SKILL.md](SKILL.md)** | 核心 Agent Skill：5个可执行流程（adoption brief、验收、测试、试点、red-team）+ 证据边界规则 |
| **[references/](references/)** | 深入指南：验收卡、测试计划、试点、red-team、证据边界、政策地图 |
| **[templates/](templates/)** | 模板：adoption brief、可机检 `acceptance.json`、测试记录CSV、医生评审卡 |
| **[scripts/validate_acceptance.py](scripts/validate_acceptance.py)** | 零依赖验收卡校验器：Given/When/Then、rollback/visibility/feedback/review 标签、证据状态、数据边界、过度宣称扫描 |
| **[examples/hui-yuan-tu/](examples/hui-yuan-tu/)** | 完整案例：现场→adoption brief→R1–R8验收→T1–T5测试→30天试点 |
| **[examples/model-not-switched/](examples/model-not-switched/)** | 证据边界示例（来自内部实验笔记）：0.9148 vs 0.9155，报告 p=0.535——不显著，不换模型；**样本数/聚合方式/检验方法/原始记录尚未核验** |
| **[demo/hui-yuan-tu/](demo/hui-yuan-tu/)** | **v0.4 本机上传版**：在 v0.3（收件箱/审计/看板/导出/重置）之上新增**上传本机图像**（白光必选+荧光/预测/叠加可选；JPG/PNG/WebP；非DICOM）；上传图仅内存 blob URL，不上传服务器/不写localStorage/刷新恢复演示；上传模式隐藏演示Dice/疾病指标、复核包标“本机上传/未运行推理”；仍不运行真实推理、非临床；详见 `docs/data-and-open-datasets.md` |

## 快速开始（3种方式）

1. **点开 demo（10秒）**：打开 [`demo/hui-yuan-tu/app/index.html`](demo/hui-yuan-tu/app/index.html)（Chrome/Edge；无需安装/联网）；试：叠加→回到原图→关叠加标记→标漏标/误标→需复核→生成上级复核包。
2. **在你的 Agent 里用 Skill（2分钟）**：把 `SKILL.md`、`references/`、`templates/`、`scripts/` 放进你的 agent skills 目录（任何读取 `SKILL.md` 的加载器；DSH/Codex/Claude Code 风格目录，具体路径按你的工具调整）；然后说：`Use $medical-ai-adoption to ...`。*已在本机 DSH 本地 skill 运行时加载测试（2026-12-20）；Codex/Claude Code 安装说明已给但尚未实测，详见 [docs/agent-compatibility.md](docs/agent-compatibility.md)。*
3. **校验验收卡**：
   ```bash
   python scripts/validate_acceptance.py examples/hui-yuan-tu/acceptance.json
   python -m unittest discover -s scripts/tests -v
   ```

## 5个流程

| 流程 | 输入 | 输出 | 护栏 |
|---|---|---|---|
| `adopt-brief` | 临床痛点、观察、工作流 | 一页 Adoption Brief：角色、before/after、卡点、数据边界、成功指标、假设 | 观察≠访谈；假设要标注 |
| `write-acceptance` | brief + 工作流 | R1–Rn 验收卡（Given/When/Then；rollback/visibility/feedback/review 标签） | 可测试；不写“临床验证” |
| `design-test` | 验收卡 | T1–T5 任务、U1–Un 记录表、医生评审卡、暂定目标 | 不编结果；R6 未跑就是未跑 |
| `plan-pilot` | 验收+场景 | 30天试点：阶段、角色、指标、停止条件、数据规则 | 仅演示/脱敏数据；不是临床试验 |
| `red-team` | 声明/README/PPT | 证据审计：demo/用户/临床/统计/审批；能说/不能说/还缺什么 | 抓过度宣称、小样本p值、“医生认可”、“1000用户” |

**Skill 会拒绝：** 编造医生/用户/医院/临床验证/样本量/奖项/用户数；把 demo 说成“临床验证/NMPA/FDA”；使用真实患者数据或给诊断/治疗建议；把 p>0.05 说成赢家；把规则助手说成大模型。

## 参考案例：回原图

影像 AI 中，医生需要把模型叠加与原图对照：**一键回到原图**、关掉叠加层、标出漏标/误标/遮挡、选采纳/需复核/退回、生成**复核包**交给上级。

- [Adoption brief](examples/hui-yuan-tu/adoption-brief.md)
- [验收卡 R1–R8](examples/hui-yuan-tu/acceptance.json)：R1–R4 + R7–R8 已实现（开发+自动自测）、R5 部分、**R6 未执行**；演示数据、非临床
- [测试计划](examples/hui-yuan-tu/test-plan.md)：T1–T5、U1–U5；无编造结果
- [30天试点计划](examples/hui-yuan-tu/pilot-plan.md)：**未启动**
- [可点 demo](demo/hui-yuan-tu/)
- [证据边界案例](examples/model-not-switched/evidence-boundary.md)：0.9148 vs 0.9155，p=0.535→不换模型

## 它不是什么

- **不是医疗器械**，不用于诊断/治疗；无临床验证；仅演示/示例数据。
- **不是已部署医院产品**；不接真实患者、不接 HIS/PACS。
- **不是模型训练/评测基准**；它关注模型周围的“采纳层”。
- **不声称学生项目有临床影响**；需要真实临床证据时，请走伦理/数据治理/预先设定的评价/监管评估/受监督试点。

## 贡献/评审

- **医生/医学生**：用 [`templates/clinical-review.md`](templates/clinical-review.md) 花15分钟评审：哪个是真需求？哪一步最不真实？进科室还缺什么？——不是求背书；不接受真实患者信息。
- **开发者/产品**：用 skill 跑你的工作流；开 issue 带输入/输出；欢迎 PR（见 [CONTRIBUTING.md](CONTRIBUTING.md)）。
- **不要**：买星/互星；虚构临床价值；在 issue 里发真实患者数据。

## 路线图

- [x] v0.1：skill + 模板 + 验收卡 validator + 参考 demo + 完整案例
- [x] demo v0.3：复核收件箱 + 审计日志 + 数据看板 + 审计JSON/指标CSV导出 + Chrome CDP E2E 29/29（本机原型；无后端/登录/真实审计留存）
- [x] DSH 本地 skill loader 实测（2026-12-20）；[ ] v0.2：更多 Agent 加载器实测；`adopt-brief` 生成器；更多案例；中文文档；demo GIF
- [ ] v0.4：后端 API/DB/登录/角色/服务端审计；真实用户测试 + 医生评审；可选 LLM adapter；更多政策地图
- [ ] **需要**：愿意评审或贡献案例的医生、医学生、医疗 AI 开发者。

## 来源与声明

- 中国政策背景：十五五规划纲要（2026-03-13）、国卫办规划发〔2025〕30号（2025-10-20）；详见 [references/policy-map.md](references/policy-map.md)（中文语境；工具包本身不限于中国）。
- 本仓库不声称任何公司/医院合作或临床验证。参考 demo 为交互原型；影像为作者现有原型的演示数据界面裁切，不含真实患者数据。
- 代码/文档：MIT（见 [LICENSE](LICENSE)）。欢迎 star/watch；更希望收到一条真实批评。
