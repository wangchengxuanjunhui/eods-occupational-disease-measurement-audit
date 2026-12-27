# 本刊自引检索与核验 · Journal of Occupational Medicine and Toxicology（阶段3-B-职业病登记测量审计）

> 日期：2026-12-27 ｜ 目标刊：Journal of Occupational Medicine and Toxicology（JOMT，BMC / Springer Nature，eISSN 1745-6673）｜ 规则依据：`质量标准.md` 第三、五、七、九节，`00_运行手册.md` 第十节，`目标刊推荐.md` 第四节第 9 项。
> 结论：检索并逐条核验 JOMT 自身文章 5 条（2021–2025 年），`reference_verify` 5/5 VERIFIED，`retraction_check` 5/5 clear，Crossref 元数据 5/5 命中该刊。拟正文实质引用 5 条，满足本刊自引至少 3 条并留有余量。

## 一、检索执行记录

- 检索时间：2026-12-27。
- 检索通道一：Crossref REST API 期刊端点 `https://api.crossref.org/journals/1745-6673/works`，6 组主题词（occupational disease、surveillance、reporting、registry registries、underreporting、occupational disease burden、incidence trends、compensation、European Union、musculoskeletal disorders、recognition、time series 等）合并去重 55 条，再加 12 组检索式合并去重 40 条。
- 检索通道二：Europe PMC REST API，检索式 `ISSN:1745-6673 AND PUB_YEAR:[2021 TO 2026] AND (surveillance OR "reporting system" OR "notification system" OR registry OR registries OR statistics)` 命中 168 条，`ISSN:1745-6673 AND PUB_YEAR:[2021 TO 2026] AND (compensation OR recognition OR underreporting OR "under-reporting" OR comparability OR "occupational disease")` 命中 108 条，去重后 88 条。`ISSN:1745-6673` 总记录 782 条，确认该刊在 Europe PMC 的收录与检索覆盖。
- 筛查口径：近 5 年（2021–2026）优先，主题限定为职业病监测与登记、职业病报告与认定、职业健康服务比较、职业暴露趋势测量、职业病误诊与识别。按此口径从去重结果筛出 6 条候选，其中 1 条为 2026 年棕榈油工人自报事故研究，与本文职业病登记主题关联较弱，不列入，保留 5 条。
- 逐条核验：Crossref REST API 取作者、卷、期、文章号、上线日期、许可，Europe PMC 取 PMID、PMCID 与摘要，`reference_verify` 逐条验真，`retraction_check` 逐条查撤稿与更正通知。

| 组 | 检索式或端点 | 来源 | 年份限定 | 返回或命中 |
|---|---|---|---|---:|
| 1 | 期刊 1745-6673 主题词 occupational disease 等 6 组 | Crossref | 2020 起 | 去重 55 条 |
| 2 | 期刊 1745-6673 主题词 notification、registry、compensation 等 12 组 | Crossref | 2020 起 | 去重 40 条 |
| 3 | ISSN:1745-6673 全文词 surveillance、registry、statistics 等 | Europe PMC | 2021–2026 | 168 条 |
| 4 | ISSN:1745-6673 全文词 compensation、recognition、occupational disease 等 | Europe PMC | 2021–2026 | 108 条 |
| 5 | ISSN:1745-6673 全量核对该刊收录 | Europe PMC | 全部 | 782 条 |

- 检索缺口：未查询 Google Scholar 与 CNKI，理由是 Crossref 为 BMC 的 DOI 注册库，覆盖 JOMT 全部 DOI，Europe PMC 全文索引已交叉核对 2021–2026 年记录，两个通道足以覆盖该刊。OpenAlex 本轮未使用。5 条均按摘要与 Crossref 元数据核对主题，未做全文精读，正文只引用摘要中明确报告的事实，不引申未报告内容。

## 二、5 条候选逐条核验

| 编号 | 引用键 | 作者与年份 | 题名（原文） | 卷（期）：文章号 / 上线日期 | DOI | PMID / PMCID | 核验 |
|---:|---|---|---|---|---|---|---|
| 1 | Chen_2025 | Chen PH, Chu PC, Huang CC, Chen CH, Guo YL, Su TC, Chen PC (2025) | Referral criteria for occupational musculo-skeletal diseases: analysis of 7-year (2012–2018) NODIS data | 20(1): 33 / 2025-10-08 | 10.1186/s12995-025-00481-6 | 41063143 / PMC12506402 | VERIFIED / clear |
| 2 | Moon_2021 | Moon J, Yoo H (2021) | Misdiagnosis in occupational and environmental medicine: a scoping review | 16(1): 33 / 2021-08-24 | 10.1186/s12995-021-00325-z | 34429147 / PMC8383455 | VERIFIED / clear |
| 3 | Syurin_2022 | Syurin S, Vinnikov D (2022) | Occupational disease predictors in the nickel pyrometallurgical production: a prospective cohort observation | 17(1): 21 / 2022-11-05 | 10.1186/s12995-022-00362-2 | 36335380 / PMC9636620 | VERIFIED / clear |
| 4 | KrakovAyala_2023 | Krakov Ayala O, Zack O, Sagiv OY, Slodownik D, Raanan R, Alperovitch-Najenson D, Rinsky-Halivni L, Moshe S (2023) | Disparities in occupational health services: an international comparative study | 18(1): 21 / 2023-09-14 | 10.1186/s12995-023-00386-2 | 37710277 / PMC10503138 | VERIFIED / clear |
| 5 | Beller_2024 | Beller J, Graßhoff J, Safieddine B (2024) | Physical working conditions over time: a repeated cross-sectional study in German employees | 19(1): 24 / 2024-06-10 | 10.1186/s12995-024-00423-8 | 38858744 / PMC11165766 | VERIFIED / clear |

各条摘要要点（正文引用只写这些事实）：

1. Chen 2025：使用台湾职业病与伤害服务网络（NODIS）2012–2018 年数据，纳入 4,651 例报告的职业性肌肉骨骼疾病（MSD）病例，其中 2,901 例（62.37%）被认定为可能病例。作者指出 ICD 编码用作转诊标准时对多病因的 MSD 阳性预测值低，用二项回归模型识别工作相关性的预测因素（工龄、性别、病假、行业与职业类别），并建议用一组特征组合成转诊标准。本文引用其说明职业病报告病例的“认定为职业性”比例本身取决于认定标准与数据系统，并非真实发病率的直接读数。
2. Moon 2021：职业与环境医学误诊范围综述，纳入 79 篇文献。误诊分布在呼吸科（30 篇）与皮肤科或变态反应科（13 篇）最常见，标准框架中最易出错的是第一步“疾病的证据”（38 篇），因果模型中最易出错的是知识基础环节（42 篇），假阴性报告（55 篇）多于假阳性（15 篇）。本文引用其支持“报告病例数受到识别与诊断环节影响”的测量效度论点。
3. Syurin 2022：俄罗斯高北地区某大型镍冶炼厂 1,424 名工人的前瞻队列（2007–2021 年，18,843 人年），129 人（9%）确认职业病索赔。前三位诊断为慢性支气管炎（3.81/1000 人年）、感音神经性耳聋（2.36/1000 人年）与肌肉骨骼疾病（1.90/1000 人年）。本文引用其说明职业病索赔记录是认定后的登记结果，受暴露、吸烟与职业类别等因素影响，不能等同于人群职业暴露负担。
4. Krakov Ayala 2023：国际比较研究，职业医师与工人比值（OP/worker ratio）在人均 GDP 高于 3 万美元的国家中美国、韩国与以色列约为 1:50,000，其他国家约为 1:5,000。卫生支出占 GDP 比例与 OP/worker 比值负相关（rs = -0.54，p = 0.01），基尼指数与 OP/worker 比值正相关（rs = 0.47，p = 0.04）。本文引用其说明成员国职业卫生服务能力差异是跨国职业病登记计数差异的背景因素之一。
5. Beller 2024：德国 BIBB/BAuA 就业调查 2006、2012、2018 年三轮共 59,006 人的重复横断面研究。多数物理性职业暴露指标总体改善，但笨拙姿势、微生物与噪声暴露增加，职业组间差异显著。本文引用其说明暴露趋势测量依赖自报口径与调查年份，与行政职业病登记计数的趋势解释需要分开。

## 三、正文实质引用方案

规则要求本刊文章在正文实质引用，不得只在参考文献表硬凑。5 条均给出拟引用章节与对应本文结果的对话位置。

| 编号 | 拟引用章节 | 对应本文结果或论述位置 |
|---:|---|---|
| 1 | Background 与 Discussion | Background 引出“报告病例数由认定标准与报告系统决定”，Discussion 对照本文 2023 年法国 M75 由 107 升至 15,500 的断点与其他欧盟国家 M75 报告水平差异 |
| 2 | Background 与 Discussion | 支持“识别与诊断环节导致假阴性为主”，Discussion 解释 2020 年低谷与 2023 年 M75 跳升为何不能读作真实发病率变化 |
| 3 | Discussion | 对照本文 2013–2023 年官方总数趋势 −0.522%/年与三套序列差值，说明索赔或认定记录与暴露负担的区别 |
| 4 | Discussion | 解释成员国间报告水平差距（2023 年法国 41.39%、意大利 26.66%、西班牙 19.97%，合计 88.03%）的卫生服务背景 |
| 5 | Discussion | 对照本文 UNK 行业份额下降与已知行业构成变化，说明行政登记计数与调查暴露趋势是两类不同测量工具 |

## 四、核验记录与边界

- `reference_verify` 2026-12-27 运行结果：5 条全部 VERIFIED，0 CHECK，0 NOT FOUND。
- `retraction_check` 2026-12-27 运行结果：5 条全部 clear。该工具提示 clear 仅表示 Crossref 无登记更新通知，不等于论文有效性证明，且未查询 Retraction Watch，按原样记录。
- Crossref 元数据 5 条均确认期刊为 Journal of Occupational Medicine and Toxicology，文章类型为 journal-article，许可为 CC BY 4.0。
- 本文件只记录检索、核验与拟引用方案，未改 A 车道目录、共享台账、锁、看板、PROGRESS.md、PENDING.md、期刊登记表与既有候选目录，未投稿。
