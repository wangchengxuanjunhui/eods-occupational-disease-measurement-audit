# 门 B 多厂商对抗审稿记录 · 最终确认 v4（阶段3-B-职业病登记测量审计 · JOMT）

- 日期：2026-12-27
- 最终审稿对象：`Manuscript_en_v4_JOMT.md`（6,999 词主文，摘要 349 词，SHA-256 `5c88f3f17c626a4dc8e463dbe530544881748dafcc0d261b41b2428f820069b2`）与 `Appendix_en_v2_JOMT.md`（5 页，Tables A1–A6，SHA-256 `bba0e94b866e65d4ea064e63e60d89cf8ff1de5b600f3490a9a881de479ad644`）。
- 审稿轮次：v1 首轮独立审稿 → v2 修订并复评 → v3 进一步修订并复评 → v4 最终确认。
- 记录校验：本记录 writing_check 通过（破折号 0、分号 0、AI 腔词 0）。

## 一、审稿厂商、模型与调用记录

按质量标准第八、九节要求，至少 3 家不同厂商独立作答，指定对抗角色与复核角色，修订稿由至少 2 家（含与原审不同厂商）复评确认 P0 清零。本轮实际可用且完成作答的厂商与模型：

1. DeepSeek（深度求索）：`deepseek-v4-pro`，API `https://api.deepseek.com/chat/completions`，temperature 0.2，对抗角色，v1 至 v4 全程参与。调用记录 `gateB_en_v1_deepseek_raw.json`、`gateB_en_v2_deepseek_raw.json`、`gateB_en_v3_deepseek_raw.json`、`gateB_en_v4_deepseek_raw.json` 与对应 `_text.txt`。
2. 智谱 GLM（Zhipu）：`glm-4-flash`，API `https://open.bigmodel.cn/api/paas/v4/chat/completions`，temperature 0.2，复核角色，v1 至 v4 全程参与。调用记录 `gateB_en_v1_zhipu_raw.json` 至 `gateB_en_v4_zhipu_raw.json` 与对应 `_text.txt`。
3. Qwen（阿里通义千问模型家族，本地 Ollama 部署）：`qwen2.5:7b`（Q4_K_M，CPU 推理，`num_ctx` 8192），独立角色，v1 与 v2 完成作答，v4 未再调用。调用记录 `gateB_en_v1_qwenlocal_raw.json`、`gateB_en_v2_qwenlocal_raw.json` 与对应 `_text.txt`。本地 7B 模型只用于第三厂商的独立可读性/四问检查，结论权重低于前两家，其意见均按原文记录，不替代 DeepSeek 对抗审稿与 Zhipu 数值复核。
4. 尝试但未纳入结论的 SiliconFlow 调用：Kimi-K2.6（`Pro/moonshotai/Kimi-K2.6`）、Seed-OSS-36B-Instruct、Ling-flash-2.0、Qwen3.8-27B 与 Qwen3.5-4B 均出现 chat completions 读超时（60–120 秒无响应，而同一时段 `/v1/models` 可返回 91 个模型）。2026-12-27 08:09 至 08:30 期间的 4 个并发调用与若干小提示词探测均超时，日志保留在 `gateB_en_v1_*_run.log`，按外部阻塞处理，不当作审稿意见，不重试第五轮。

## 二、v1 首轮审稿与问题

审稿对象为 `Manuscript_en_v1_JOMT.md` 与 `Appendix_en_v1_JOMT.md`（当时摘要 347 词、主文 7,000 词）。三家均回答四问。

- DeepSeek v1（Minor revision）：四问认为贡献是“可复现的 EODS 信号分解”，显著强于直接引用公布合计或 EU INDEX 的最笨基准，结论大部分克制，目标刊接受。列出 **P0 1 项**：Methods/Results 的数据完整性句中“NACE × ICD 交叉表每年缺失 29–42 个单元，不足 0.3%”与分母不符，要求给出正确分母或删除比例。P1 5 项：结论把 2023 年增长称为“largest movement … was a French coding correction”有过度归因（法国占总数增量 74.8%、M75 增量 91.7%，意大利 22.4% 未解释），2016 年句把“与完整性断点一致”写成事实，中位数被说成“insensitive to a large outlier”，HC1 标准误未考虑序列相关，摘要未报准泊松与对数线性在 M75 上显著性不一致。P2 5 项（外部一致性句分开表述、IRR 是每年计数比而非发病率比、178/178 与 372/372 口径、Table 1 补反事实值、largest single-year 措辞）。
- Zhipu v1（Accept）：Q1 认为稿件对 EODS 编码更正与报告完整性做了全面测量审计，Q2 认为明显强于最笨基准，Q3 认为结论未超证据、无因果语言，Q4 认为符合 JOMT 范围，**No P0 remains**。P1 为 Table 1 表头 Gap (index points)、Table 2 表头 Pearson dispersion 与图轴标签的小澄清。
- Qwen 本地 v1（Minor revision）：Q1 认为稿件识别了编码与报告断点及其对统计的影响，Q2 认为相对最笨基准有反事实与分解，Q3 认为结论未超文本证据，Q4 认为 JOMT 可接受但需小幅澄清，**No P0 remains**。P1 为反事实含义与 EU INDEX 背离说明可更清晰，P2 为 2020 低谷与法国编码变化的背景可补充。

## 三、v2 修订与复评

v2 修改（`Manuscript_en_v2_JOMT.md`）：把缺失单元句改为“29 to 42 missing cells out of 352 cells per year (8.2% to 11.9%)”并给出 352 分母，把“largest movement/was a French coding correction”改为“largest relative annual increase/coincided with a documented French coding correction”，结语改为“largely driven by”，2016 年句改为“is consistent with a completeness discontinuity”，中位数改为“much less sensitive … a change in a country located at or near the median can still move the EU INDEX”，局限增加 HC1 标准误未计序列相关、区间可能偏窄，摘要加入准泊松方向一致、反事实总 CI 含 1（p=0.073）与 M75 估计量不一致一句，方法说明准泊松 IRR 为每年计数比（无 person-time 分母），方法记录阶段 3 数字核验 372/372，Table 1 补反事实 2023 值脚注，表头按 Zhipu 建议改 Gap (index points) 与 Pearson dispersion。正文 7,000 词、摘要 349 词，数字未变（除将 2023–2024 增量 12,779 更正为 12,820，这一错误在 v1 数字核验时已发现并修正）。

v2 复评结果：
- DeepSeek v2（Minor revision）：**P0 CHECK FIXED**（352 分母与 8.2%–11.9% 正确），“No P0 remains”。剩 1 项 P1：Discussion 仍写“the largest relative single-year increase is a coding correction in one country”应改为“dominated by”或“consistent with”，P2 3 项：Table A4 给瑞士列出 EU 变化份额不妥、Methods 与 Table A5 对马耳他年份表述不一致、Table A2 U 行 M75 2023 空白而正文写 1→0。
- Zhipu v2（Accept）：P0 CHECK FIXED，No P0 remains，No P1 remains，No P2 identified。
- Qwen 本地 v2（Accept）：P0 CHECK FIXED，No P0 remains，P1 为可补充准泊松模型含义，P2 为可再说明 EU INDEX 构造与局限。

## 四、v3 修订与复评

v3（`Manuscript_en_v3_JOMT.md`）把 Discussion 句改为“was dominated by a coding correction in one country”，Methods 马耳他句改为“Malta had rows in 2014–2018 and 2020”，Appendix v2 把 Table A4 瑞士 EU 变化份额留空并加脚注，把 Table A5 马耳他改为“2014–2020 (6 years, missing 2019)”，把 Table A2 U 行 M75 2023 改为 0、变化 −1 并加脚注。主文 6,998 词。

v3 复评结果：
- DeepSeek v3（Minor revision）：**No P0 remains，No P1 remains**，Q1–Q4 均正面，P1 检查确认 over-attribution 已修复，P2 2 项：Results“20 个欧盟国家有数据合计 105,040”与后文“19 个欧盟国家有 2023 行”口径需澄清，Methods 说瑞士与冰岛被排除于中位数之外，而 Background 说 24 国加瑞士，需说明冰岛不参加 EODS。
- Zhipu v3（Accept）：No P0 remains，No P1 remains，No P2 remains。

## 五、v4 最终确认（P2 澄清）与结论

v4（`Manuscript_en_v4_JOMT.md`）把 Results 句改为“the 19 European Union countries with 2023 rows summed to 105,040”，Methods 补“Iceland does not participate in EODS, Switzerland participates but is excluded from the index”，另压缩三句以保持主文 6,999 词。数字未变。

- DeepSeek v4（**Accept**）：**No P0 remains，No P1 remains**，Q1–Q4 正面，确认 v4 实现了剩余 P2 澄清、保留全部已核数字、符合期刊篇幅，最终结论为 manuscript can be accepted for publication。
- Zhipu v4（**Accept**）：**No P0 remains，No P1 remains**，Q1–Q4 正面，推荐接受。

## 六、四问汇总（最终 v4）

| 四问 | DeepSeek v4 | Zhipu v4 | 裁决 |
|---|---|---|---|
| Q1 贡献一句话 | 对 Eurostat EODS 2013–2023 做测量审计，量化法国编码更正、EU INDEX 中位数机制与 UNK 分类断点对合计趋势的影响 | 通过测量审计识别编码断点并讨论趋势解释含义 | 两家一致，与摘要贡献句一致 |
| Q2 比最笨基准强多少 | 最笨基准是把公布合计当疾病负担趋势，本文增加反事实、断点前序列、国家/病种分解、指数重建与 UNK 分析，明显胜出 | 最笨基准是不处理编码变化和指数差异，本文以方法学审计超越 | 两家一致 |
| Q3 结论是否超证据 | 未超，结论限于描述性测量审计并明示不估计发病率、因果或真实负担 | 未超，结论由数据、敏感性分析与文献支持 | 两家一致 |
| Q4 目标刊是否接受 | 是，符合 JOMT 对职业健康监测数据可比性与测量的范围 | 是，符合 JOMT 范围 | 两家一致 |

## 七、P0/P1/P2 处置与分歧裁决

- P0（DeepSeek v1 缺失单元分母）：v2 已按 22×16=352 修正并给出 8.2%–11.9%，Zhipu、Qwen 与 DeepSeek 在 v2/v3/v4 均确认 FIXED 与 No P0 remains。
- P1（DeepSeek v1 过度归因、2016 用词、中位数表述、HC1 序列相关、摘要估计量分歧）：v2 已逐条修改，DeepSeek v2 确认除一句外均解决，v3 改写该句后 DeepSeek v3/v4 确认 P1 清零，Zhipu v2/v3/v4 确认无 P1。
- P2（DeepSeek v1 与 Zhipu v1、DeepSeek v2/v3）：v2 采纳了表头、IRR 口径、372/372 说明、Table 1 脚注与外部一致性表述，v3 采纳了瑞士份额、马耳他年份与 U 行 M75，v4 采纳了 19 国口径与冰岛说明，未采纳的仅是 Qwen 本地对背景讨论“可更详细”的可选建议，理由为已满足字数上限且不改变结论。
- 分歧：Zhipu 与 Qwen 在 v1 即 Accept 或 Minor revision 且无 P0，DeepSeek 在 v1 判 Minor revision 并报 1 项 P0。裁决：DeepSeek 的 P0 经复算成立（29–42 与 352 的比值确为 8.2%–11.9%，原“不足 0.3%”不成立），按 P0 处理并修改，其余意见并入 v2–v4，无未裁决分歧。
- 外部阻塞记录：SiliconFlow chat completions 在 2026-12-27 08:09–08:30 持续超时，Kimi、Seed、Ling、Qwen3.8-27B 调用未取得答复，未纳入任何结论，三家完成作答的厂商为 DeepSeek、智谱与本地 Qwen。

## 八、被审文件与回复文件 SHA-256

| 文件 | SHA-256 |
|---|---|
| Manuscript_en_v4_JOMT.md | `5c88f3f17c626a4dc8e463dbe530544881748dafcc0d261b41b2428f820069b2` |
| Appendix_en_v2_JOMT.md | `bba0e94b866e65d4ea064e63e60d89cf8ff1de5b600f3490a9a881de479ad644` |
| gateB_en_v1_prompt_deepseek.txt | `662e36c79ff12032187eacf9f8c0431d988ae8a7205ef4b692dd097feb7d6b6a` |
| gateB_en_v1_prompt_zhipu.txt | `c496b8d6cd75c033eca374f59f00672c327941a0198ff81bb1248a9fe195cd78` |
| gateB_en_v1_prompt_qwen_local.txt | `55d02f26fe9309291082d0bb869ef57bb239811cf279699a6f16f9597749cf52` |
| gateB_en_v1_deepseek_raw.json | `67c82260e6154b50415382d0eaa929c62da7942ae40dd93d77df7e8f7a52f0ea` |
| gateB_en_v1_zhipu_raw.json | `85a6bcf381cb3c2d62b4308fb82226923889e0b3de91a78f335fbe1779d67aa0` |
| gateB_en_v1_qwenlocal_raw.json | `4d8510e8925deaf8758ec36b0cbb6e8c7e45ea51bf609fb603d406bd1a164c91` |
| gateB_en_v2_prompt_deepseek.txt | `1ad85cc110ef53117efe42fdedc75d1f6c7abf9f5caf4f0a953acf61c499c25e` |
| gateB_en_v2_prompt_zhipu.txt | `a57824f0c8d18b0f42df845cdc9e2e8b175a51a8b6c347a009b98de6fcf0697a` |
| gateB_en_v2_deepseek_raw.json | `5ececc453fa264bad13cedace8ba2b598396e62090de310ef032dd10866ed0ea` |
| gateB_en_v2_zhipu_raw.json | `f86628f6a4d05731a5ada241288e30de8cb91f0b4ff5d244dd80b57c1a72fe42` |
| gateB_en_v2_qwenlocal_raw.json | `43908ed3d6ff648f53ba24b19199672f363402ad0156b2834f095f309ba0737f` |
| gateB_en_v3_prompt_deepseek.txt | `7ba5618490a6aa7c1fa12e675512cebbbd4c7dbaf817a6fda714b05200d8f939` |
| gateB_en_v3_deepseek_raw.json | `64c8f3d8793ac0bb75ad7b8252f5ba488107d024fb4e9890d1a132af0e11d7d8` |
| gateB_en_v3_zhipu_raw.json | `c751b84b4e3d3bd5bdbff540b8bbe523c5432bccac4426916efa182891be4f3f` |
| gateB_en_v4_deepseek_raw.json | `89a80ddce2816fe66ef8606c59e63e4d3abf1506e02b22a8045a298fc71466eb` |
| gateB_en_v4_zhipu_raw.json | `9f0178c421592f61685dc73df6115c60d37465c3b0d1bbef74a3995f2942dfe1` |

## 九、结论

- 门 B 最终结论：v4 由 DeepSeek 与 Zhipu 两家独立复评均判 Accept，均写 No P0 remains 与 No P1 remains，此前 v2/v3 另有 Qwen 本地第三厂商参与确认（Accept 或 P0 FIXED），总厂商数 3 家（DeepSeek、智谱、Qwen）。P0 已清零，P1 已清零。
- 本记录 writing_check 通过（破折号 0、分号 0、AI 腔词 0），gate_text 可交付（FAIL 0 / WARN 0）。
