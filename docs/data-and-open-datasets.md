# 真实影像、开源数据与训练路径研究

日期：2026-12-20｜作者：孙浴滇｜用于：「回原图」工作台 v0.4 / 医疗AI产品路线

> 结论先行：**图看起来假，是因为它确实是合成的“教学示意图”，不是真实 CT/CBCT/ICG。** 这个批评成立。  
> **可以用真实图像**，但分三条路：①**开源许可数据**（只能按许可用，且大多不是颌骨骨髓炎/双模态）；②**用户自己上传**（已做 v0.4 本机上传；只做显示/复核，不运行推理、不上传）；③**医院合作+伦理+标注的真实数据**（真正训练目标模型必须走这条）。  
> **不要把“开源数据”当成“可以随便下载来训练并声称临床有效”**：许可、去标识、任务不匹配、外部验证都要过关。目前**没有找到可直接下载的“颌骨骨髓炎 白光+ICG 配对”公开数据集**；相关最强研究也只说影像“合理请求提供”，Zenodo 只有代码。

---

## 1. 为什么内置图看起来像“卡通”？

- 内置的四张图是 v0.2 起的**合成教学示意图**：灰度“白光”是画出来的颌骨/牙列截面；荧光是模糊化示意；预测/叠加是画出来的红蓝区域。没有真实解剖纹理、骨小梁、伪影、金属伪影、窗宽窗位、ICG 时相变化。
- 它原本是**为了先把交互流程（回原图/显隐/反馈/复核）跑通**而做的占位演示；界面一直标了“演示数据/非临床”，但视觉可信度低，评委会/医生一眼看出“学生 demo”。这个批评是对的。
- 更关键：**当前工作台不运行真实 AI 推理**；界面里的 0.925/0.979/0.871 是演示数字，不是模型在该图上的输出。只把合成图换成真实图、却仍显示原数字，会更糟——那是误导。
- 所以必须同时改三件事：**数据来源**（开源/用户上传/合作数据分开标注）、**是否真实推理**（先明确“显示已有图层”还是“模型输出”）、**证据口径**（非临床/开放数据基准/临床研究分层）。

---

## 2. 本轮找到的开源数据（已核许可/访问，按“能用来干什么”排序）

> 重要：以下不是“都能直接进 MIT 仓库”。**数据集许可独立于代码**；多数是 **CC BY-NC-SA（非商业+相同方式共享+署名）** 或需注册/申请。使用时单独建 `data/`（不进 git）并遵守原许可/引用；对外展示前逐一核对。不要把真实患者图像直接放进公开 GitHub。

| 数据集 | 模态/任务 | 规模/标注 | 访问与许可 | 对我们能做什么 | 不能做什么 |
|---|---|---|---|---|---|
| **ToothFairy3** | CBCT 多结构分割（77类：牙、牙髓、下颌管、上颌骨等） | 582 例 CBCT（532 公开标注 + 50 私有测试）；0.3mm 各向同性；NIfTI/HU | 训练集 **CC BY-NC-SA**，需注册：[数据集页](https://toothfairy3.grand-challenge.org/dataset/)；[总览](https://toothfairy3.grand-challenge.org/) | 颌面/CBCT 预处理、解剖分割、牙/下颌管/下颌骨分割的**真实影像 baseline/迁移**；用于证明“我们能跑真实影像 pipeline” | **不是骨髓炎**；无炎症/ICG标签；NC 许可不可商用；不能把其分割结果称为骨髓炎诊断 |
| **DENTEX** | 口腔全景 X 光：异常牙检测 + FDI 编号 + 诊断（龋/深龋/根尖周病变/阻生牙） | 3 家机构；分层标注；HF 可下 | 数据 **CC BY-NC-SA 4.0**（非商业/署名/相同方式共享）；[GitHub](https://github.com/ibrahimethemhamamci/DENTEX) / [HF](https://huggingface.co/datasets/ibrahimhamamci/DENTEX) / [Grand Challenge](https://dentex.grand-challenge.org/) | 真实口腔放射影像的异常检测/分类/定位；做“公开数据基准”demo（口腔病损/异常牙）的可信真实影像 | 不是颌骨骨髓炎；不是双模态；NC 限制；全景图不能冒充 CT/CBCT |
| **AbscessHeNe** | 头颈增强 CT：脓肿分割（clinically confirmed head & neck abscess） | 4,926 张 CT 切片 + 专家 mask；train/test + 临床元数据 CSV | 数据在 Google Drive；[GitHub](https://github.com/drthaodao3101/AbscessHeNe)；代码 MIT；**数据自身许可/二次使用条款需另行确认**；[arXiv 2512.01589](https://arxiv.org/abs/2512.01589) | 与“感染性病灶分割”最接近的公开 CT 数据；可做感染分割/迁移/域适应研究；学习头颈 CT 分割流程 | 不是颌骨骨髓炎；切片级数据；不能直接当“骨髓炎诊断”；用前确认数据许可/隐私条款 |
| **STIR**（Surgical Tattoos in Infrared） | ICG 荧光手术：立体 endoscopic 视频、可见光帧、ICG 起止帧与分割标注、>3000 标注点 | 数百段视频/立体序列；36.25GB zip；需 IEEE 免费账号 | **CC BY 4.0**；[IEEE DataPort](https://ieee-dataport.org/open-access/stir-surgical-tattoos-infrared)；DOI [10.21227/w8g4-g548](https://doi.org/10.21227/w8g4-g548) | 真实 ICG 荧光图像/视频处理、荧光分割/追踪、术中配准的**技术 pipeline**；比合成荧光图有说服力 | 手术跟踪数据集，不是颌面骨髓炎，不是诊断；没有配对颌骨 CT；视频含术野，公开传播需谨慎/遵循条款 |
| **Abdi & Kasaei 全景牙片 + 下颌骨分割** | 全景 X 光 + 下颌骨二值分割 | 公开 Mendeley 数据 | Mendeley Data，DOI [10.17632/hxt48yk462.2](https://doi.org/10.17632/hxt48yk462.2)；访问/许可以页面为准 | 下颌骨轮廓/牙科影像分割的真实基线 | 不是骨髓炎；许可需核对 |
| **TCIA 头颈影像集合**（如 Head-Neck CT/MR/PET 等） | 多中心头颈肿瘤 CT/MR/PET；部分含分割/放疗结构 | 取决于集合；多为数十~数百例 | [TCIA](https://www.cancerimagingarchive.net/)；各集合许可不同（CC BY / CC BY-NC / 需 DUA）；需逐个看 | 真实头颈 CT 的解剖/窗宽/预处理/浏览器展示；可做“真实 DICOM→阅片流程”演示 | 多为肿瘤/放疗，不是骨髓炎；许可/去标识/下载条件逐集合确认 |
| **ORN CT（放疗后颌骨坏死）** | 头颈放疗后 ORN：60 例 CT + 分割/ClinRad 分期、RT 剂量 | 60 例 | 预印本 [medRxiv 2025.09.09.25333678](https://doi.org/10.1101/2025.09.09.25333678)；**访问条件/是否可下载未确认** | 与“颌骨骨坏死/炎症”最接近的公开研究之一；若可申请，可作相关任务参考 | 是 ORN（放疗后骨坏死），不是感染性骨髓炎；未确认开放下载；应用前查数据可得性与许可 |

### 没找到的：颌骨骨髓炎公开原始影像
- Sci Rep 2026 单中心研究（[文章](https://www.nature.com/articles/s41598-026-59810-2)）：**400 例**（训练280 + 验证40 + 独立测试80；颌骨肿物 vs 骨髓炎）；**原始影像“来自通讯作者合理请求”，不公开**；**Zenodo 只有代码**（[10.5281/zenodo.20607923](https://doi.org/10.5281/zenodo.20607923)），明确不含患者图像/可识别数据。  
- 结论：**本轮未发现可直接下载、带许可的“颌骨骨髓炎 CT/CBCT 原始图像 + 标注”公开数据集**（不排除有小样本或未检索到的数据）。因此：
  - 想训练**真正的骨髓炎模型**：需要医院/科室合作、伦理审批、去标识、标注协议；不能靠开源“平替”。
  - 现在可以做的：用 **ToothFairy3 / DENTEX / AbscessHeNe / STIR** 做**公开数据基准/预训练/工程 pipeline**，明确写“任务不是骨髓炎/不是临床”；或者把项目定位改为“口腔影像公开数据基准 + 采纳工作流”。
  - **不能**把“牙齿分割/脓肿分割/ICG 追踪”的结果包装成“颌骨骨髓炎诊断”。

### 许可红线（开源 ≠ 随便用）
- **CC BY-NC-SA**（ToothFairy3、DENTEX）：仅非商业；署名；衍生作品同许可；不能把图片直接并入 MIT 仓库后声称整体 MIT。若做公开 demo，单独目录/单独 LICENSE、给 attribution，或只提供“下载脚本+用户自行获取”。
- **CC BY 4.0**（STIR）：允许商用/改编，但需署名/引用；仍有术野/人体影像的伦理与传播边界。
- **AbscessHeNe**：repo MIT ≠ 数据许可；数据在 Drive，使用前核对条款；不默认可以再分发。
- **TCIA**：各 collection 许可不同；有的需申请/DUA；不默认全部开放。
- 许可/条款**不是法律意见**；发布/商用前让学校/法务/伦理确认。
- **去标识**：DICOM 元数据（姓名/ID/日期/设备/机构）、烧录文字、面像/字幕都可能泄露；公开演示只用许可数据或自行去标识并在授权范围内；**不能上传真实患者影像到第三方/公开仓库**。

---

## 3. 我们已做的更新（v0.4：用户可上传自己手上的图像）

**已实现并测试**（`v60-回原图工作台_v0.4/index.html`；E2E 28/28 PASS；截图 `v04_01_上传弹窗.png`、`v04_02_本机上传模式.png`）：

- 顶栏「上传本机图像」：白光原图（必选）+ 荧光/预测/叠加（可选）；JPG/PNG/WebP；**暂不支持 DICOM**。
- 勾选“已获授权、已去标识、仅本机、不上传服务器”后才能加载；**不勾选不能加载**。
- 上传图只在浏览器内存（blob URL）：**不上传、不写 localStorage、刷新/关闭即恢复演示**；恢复演示/重置会释放。
- 上传模式下：来源标签改「本机上传图像 / 未上传服务器」；右侧卡片从“AI 分析摘要”切换为 **「图像与图层」**（用户上传图层；白光原图 已加载；叠加层/预测层 已上传/未提供；不显示 Dice/疾病指标）；复核包写「本机上传图像（授权/去标识由上传者确认）」「未运行真实推理；预测/叠加为用户上传图层」，不显示 demo 指标；未提供的可选视图禁用，避免演示图冒充。
- 保留 v0.3 复核收件箱/审计/看板/导出/重置。
- **不是**：真实推理、DICOM 阅片器、上传平台、临床系统；R6 真实用户测试仍未执行。

**边界**：上传者必须自己确认图像授权/去标识；本页不做自动隐私检测；不接 HIS/PACS；无真实模型；只能显示用户提供的图层。

---

## 4. 参考市面上成熟的 AI 影像识别：我们应该学什么/不学什么

### 代表产品（公开信息）
- **Pearl Second Opinion 3D**：2025-05 获 FDA 510(k) 许可，进入 3D CBCT；此前已获 2D/3D 牙科影像 AI 许可（识别下颌骨、牙、鼻腔等结构）。[官方新闻](https://hellopearl.com/news/pearl-launches-second-opinion-3d-bringing-fda-cleared-3d-imaging-ai-to-general-dentists-for-the-first-time)
- **Overjet CBCT Assist**：2025-12 获 FDA 510(k)（CBCT 解剖/修复结构识别与测量）；[Oral Health Group 时间线](https://www.oralhealthgroup.com/dental-industry/timeline-five-fda-clearances-for-3d-dental-ai-as-pearl-launches-cbct-software-for-general-dentists-1003998767)
- **Aidoc** 等：FDA 许可的影像分诊/工作流 AI（如 CTA 血管闭塞分诊）；[JNIS 摘要](https://jnis.bmj.com/content/18/Suppl_1/A329.1)
- **国内**：推想 InferRead、深睿、数坤、联影智能等，覆盖肺/脑/冠脉/骨等影像辅助诊断与工作流；[行业概览（中商情报网，2025-03）](https://m.askci.com/news/chanye/20250308/180543274142834217834562.shtml)（行业媒体，非官方认证清单）
- **ICG 灌注**：Stryker SPY-PHI、Intuitive Firefly 等把 ICG 荧光做成术中灌注/导航工具；主要是成像/灌注评估，不等于 AI 诊断。ICG 公开数据也多为手术跟踪/灌注研究（如 STIR），不是颌骨骨髓炎诊断数据集。

### 成熟产品共性（我们该抄的）
1. **真实数据入口**：DICOM/PACS/设备；序列/窗宽窗位/多平面重建；不是只支持 PNG；严格去标识/权限/审计。
2. **输出紧扣临床任务**：轮廓、测量（mm/体积/角度）、分级、结构化报告；可信度/不确定提示；可追溯原始图像；而不是“一个彩色遮罩”。
3. **人机闭环**：医生确认/编辑/驳回；反馈；复核；版本/审计；不自动下诊断；责任明确。
4. **证据与监管**：明确的 intended use/禁忌；FDA/NMPA 许可；临床评价（多阅片者、外部验证、真实世界）；上市后监测；不是 demo 准确率。
5. **工作流与安全**：预检/质控（图像质量、扫描协议）；与 HIS/RIS/EMR 集成；权限/加密/日志/数据驻留；故障回退。
6. **产品定位克制**：辅助/分诊/量化/随访，不宣称替代医生。

### 我们不该抄的
- 不要把“一个模型/一个 demo 分数”包装成诊断产品；不要用合成图或开源邻任务数据冒充骨髓炎；不要做“上传真实患者图到公网”的演示；不要假造临床验证/医生背书/注册证。
- 我们已有的优势是**采纳层**（回原图、显隐、反馈、复核、收件箱、审计、可回退）；下一步补**真实影像/真实任务/真实 DICOM**，而不是再堆界面动画。

---

## 5. 如果真要“训练”：路线图（建议，不假装已经完成）

### 阶段 0（现在–2周）：用开源数据做真实影像的最小闭环（不称骨髓炎）
- 选 **一个** 公开任务做真实基准（建议优先级）：
  1. **DENTEX**：全景 X 光异常牙检测/分类（数据较小、任务清楚、可解释）；或
  2. **AbscessHeNe**：头颈 CT 脓肿分割（与“感染”最近；先确认数据条款）；或
  3. **ToothFairy3**：CBCT 多结构分割（更重；NIfTI/注册/NC 许可）。
- 产出：`DICOM→NIfTI/PNG` 预处理、患者级 split、训练/验证、Dice/HD95/敏感度等；写好数据卡（许可/引用/局限）；**不写临床有效**。
- 把这些明确放在“open-data benchmark（非目标疾病）”而不是“回原图骨髓炎模型”。

### 阶段 1（2–6周）：真实数据合作（骨髓炎/颌面感染）
- 找口腔颌面外科/影像科：**伦理审批 + 数据使用协议 + 去标识**。
- 明确纳入/排除：感染性骨髓炎 vs 囊肿/肿瘤 vs 正常；CT/CBCT；是否有 ICG/白光配对；是否手术/病理/随访确认。
- 标注：病灶边界、骨破坏、死骨、炎症范围、牙源性来源等；2位以上标注者+仲裁；报告 inter-reader agreement；**患者级划分、外部测试**。
- 试点规模：先 40–60 例做可行性/标注一致性；正式研究需样本量与终点预先设计（可参考 Sci Rep 400例，但那是单中心研究，不是我们的现成数据）。

### 阶段 2：模型与工程
- 基线：**MONAI / nnU-Net**；分割优先；可试 **MedSAM / SAM** 做交互式辅助；多任务（分割+分类）。
- 真实 DICOM 读取（pydicom/Cornerstone）；窗宽窗位/多平面重建；测量；本地/院内推理；审计；模型版本；不确定性；对原图回退。
- 评价：患者级外部验证、Dice/HD95、敏感度/特异度/AUROC、校准、失败案例；多阅片者研究是另一层，不混为产品 demo。
- 合规：医疗器械软件（SaMD）/数据安全/伦理；在完成前**只能称研究原型**。

### 阶段 3：把“回原图”接到真实模型
- 真实模型输出（分割/检测）→ v0.4 的四个图层（原图/预测/叠加/荧光）→ 回原图/反馈/复核包→ 医生确认；**模型输出与人工修改分开存**；审计/回退；不把“预测”写回原图。
- 先本地/院内；不上传公共云；不把真实患者数据发到第三方。

---

## 6. 对当前比赛材料的建议
1. **明确说**：内置图为合成教学示意；真实图用**开放数据基准**或**用户上传（本机）**；老师/医生可带自己的去标识图现场试；这比硬撑“像真的”更可信。
2. **v0.4 上传是展示/评审流程工具，不是 AI 诊断**；PPT/答辩不要说“已用真实影像训练/已临床”。
3. 若时间只够做一件事：**选 DENTEX 或 AbscessHeNe 做一个真实公开数据 baseline**（明确非目标疾病、非临床），比继续做合成图/UI 更能加“真实影像”分量；同时用你现有“回原图”演示采纳层；两者边界分清。
4. 想冲“颌骨骨髓炎 AI”：没有公开数据；必须找导师/医院合作+伦理；这是 3 个月以上的真实工作，不能靠包装。
5. 参考成熟产品时：把 **DICOM/PACS、去标识、许可、人机复核、审计、临床证据/许可** 写进路线图；不要把“Pearl/Overjet 已获 FDA”当成自己的证据。

---

## 7. 来源（本轮检索，2026-12-20）
- ToothFairy3 数据集/许可：https://toothfairy3.grand-challenge.org/dataset/ ；总览：https://toothfairy3.grand-challenge.org/ ；论文：Bolelli et al., CVPR 2025 / Medical Image Analysis（见 challenge 页引用）
- DENTEX：https://github.com/ibrahimethemhamamci/DENTEX ；https://huggingface.co/datasets/ibrahimhamamci/DENTEX ；许可 CC BY-NC-SA 4.0（README License）
- AbscessHeNe：https://github.com/drthaodao3101/AbscessHeNe ；arXiv:2512.01589；数据 Google Drive（README）；数据条款需自行核对
- STIR：https://ieee-dataport.org/open-access/stir-surgical-tattoos-infrared ；DOI 10.21227/w8g4-g548；CC BY 4.0
- Abdi & Kasaei：https://doi.org/10.17632/hxt48yk462.2
- Nature Sci Rep 2026（颌骨骨髓炎 vs 肿物，400例，影像仅合理请求；代码 Zenodo 无影像）：https://www.nature.com/articles/s41598-026-59810-2 ；代码 https://doi.org/10.5281/zenodo.20607923
- ORN 60例预印本：https://doi.org/10.1101/2025.09.09.25333678（访问条件待核）
- TCIA：https://www.cancerimagingarchive.net/
- Pearl 3D 新闻：https://hellopearl.com/news/pearl-launches-second-opinion-3d-bringing-fda-cleared-3d-imaging-ai-to-general-dentists-for-the-first-time
- Overjet CBCT Assist / 牙科 AI 时间线：https://www.oralhealthgroup.com/dental-industry/timeline-five-fda-clearances-for-3d-dental-ai-as-pearl-launches-cbct-software-for-general-dentists-1003998767
- Aidoc CTA 分诊摘要：https://jnis.bmj.com/content/18/Suppl_1/A329.1
- 国内 AI 影像行业概览（媒体）：https://m.askci.com/news/chanye/20250308/180543274142834217834562.shtml
- 上传功能：`v60-回原图工作台_v0.4/README.md`、`_build/test_v04.mjs`（28/28 PASS）
