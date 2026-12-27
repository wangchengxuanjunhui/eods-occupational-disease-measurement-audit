# 门 B 多厂商对抗审稿记录 · 最终确认 v4（阶段3-B-职业病登记测量审计 · Occupational Medicine 长格式稿）

- 日期：2026-12-27
- 审稿对象与版本链：v1 `Manuscript_en_v1_OM.md`（SHA-256 `f2846311337d1db34c744c633f30690f45c96b0d57d1c20312a4c2bd71802f92`）至 v2 `Manuscript_en_v2_OM.md`（`bac6c1e390e6d8d37abb652e1d374676d20fa5359d036e5cb306c4995fad543b`）至 v3 `Manuscript_en_v3_OM.md`（`00371fdb214e7ecda470c97c375bce581311f2e7a889f0725c7d00e5d970f6fc`）至 v4 `Manuscript_en_v4_OM.md`（`78f07b79b513ca6461c26ebbc9070ed9e86738eeb364c01e8d9eae372e98c96f`，36,674 字节）。补充材料 `Appendix_OM_v2.md`（`d9f5ee9f30e15a8c0f6158c6e2e52c9ed3259d0d812d5d57fbcff75e86c95c8c`，14,206 字节）。匿名标题页 `Title_Page_OM_v4.md`（`a503323fc7231c24bc276af56851adae0f06c7c69c37fb2aad91495b6e34cba1`，2,221 字节）。
- 审稿轮次：v1 首轮三家独立审稿，v2 修订后复评三家（新增第四家厂商 Moonshot Kimi），v3 修订后复评三家，v4 按 OM 官方 Instructions for Authors 压缩改写（正文 7,075 词至 2,947 词）后由三家不同厂商独立审稿。
- 记录校验：本记录 writing_check 通过，gate_text FAIL 0 / WARN 0，writing-gate PASS，paper_quality_gate PASS 100/100。

## 一、审稿厂商、模型与调用记录

按质量标准第八、九节要求，至少 3 家不同厂商独立作答，指定对抗角色与复核角色。v4 实际完成作答的厂商与模型：

1. DeepSeek（深度求索）：`deepseek-v4-pro`，API `https://api.deepseek.com/chat/completions`，temperature 0.2，对抗角色。2026-12-27 12:22:40 首次调用在 12:24:50 返回 `finish_reason=length`，12,000 个 completion token 全部耗于 reasoning（reasoning_tokens 12,000），content 为 0 字，未计为审稿意见。12:33:38 以 max_tokens 32,000 重试，12:37:06 返回 `finish_reason=stop`，耗时 208.3 秒，reasoning_tokens 17,914，completion_tokens 18,356，正文 1,903 字。调用记录 `gateB_om_v4_deepseek_raw.json`（SHA-256 `a4d67b70511cc6c6bcf0905107b229853dc8a5ff8e10d4951e833caff9cf00a2`）与 `gateB_om_v4_deepseek_text.txt`（`1978bf3833571ec34649df2602544a10139631832d90ffa1460c9390b15a3b1e`）。
2. 智谱 GLM（Zhipu）：`glm-4-flash`，API `https://open.bigmodel.cn/api/paas/v4/chat/completions`，temperature 0.2，复核角色。12:24:50 至 12:24:56，耗时 6.3 秒，completion_tokens 314，正文 1,560 字。调用记录 `gateB_om_v4_zhipu_raw.json`（`69e72ff4e3dc9ef4585eb22933baf8f532aa666da2b99b07724aa1b39c24a78a`）与 `gateB_om_v4_zhipu_text.txt`（`abfe964cea16d3446c3b7032587ba39c00a930337caa1f5232d1e3587d0163bc`）。
3. Moonshot Kimi（月之暗面）：`Pro/moonshotai/Kimi-K2.6`，经 SiliconFlow API `https://api.siliconflow.cn/v1/chat/completions`，temperature 0.2，独立新厂商角色。12:24:56 至 12:33:45，耗时 529.1 秒，completion_tokens 15,847（其中 reasoning_tokens 15,448），正文 1,959 字。调用记录 `gateB_om_v4_kimi_raw.json`（`639c7fdc2519bf04a7fca14c48ac695d55adddd3d5950406e7151c7627b5c348`）与 `gateB_om_v4_kimi_text.txt`（`880cada72f3ba5d04ff4accac9bba3d295ad679dd897848dd59c4557db0d73c7`）。

三家 prompt 由同一模板生成，仅角色段不同，正文均为脱敏后的 v4 匿名主稿与 Appendix_OM_v2.md（邮箱、ORCID 与仓库账户名已替换）。`gateB_om_v4_prompts_meta.json` 记 `Manuscript_en_v4_OM.md` 哈希 `78f07b79…98c96f` 与 `Appendix_OM_v2.md` 哈希 `d9f5ee9f…95c8c`，三份 prompt 分别为 `gateB_om_v4_prompt_deepseek.txt`（`e19836e1…38f5d`）、`gateB_om_v4_prompt_zhipu.txt`（`98f7420d…84206`）、`gateB_om_v4_prompt_kimi.txt`（`ddfbb01d…8f2de0`）。提示词首段列明 OM 官方 Instructions for Authors 已确认硬性要求（长格式正文不超过 3,000 词、题名不超过 10 词、摘要少于 250 词且仅用 Background、Aims、Methods、Results、Conclusions 五标题、Teaser 不超过 75 词、Key learning points 三栏官方名称、正文仅四个一级标题且无其他小标题、Discussion 按规定顺序且不设独立结论、参考文献 Vancouver 方括号编号且不超过 40 条、表图合计不超过 6 个、补充材料 S 编号、图注后 Alt text、双盲主稿与独立 Title Page、P 值仅 NS 与阈值式、表格百分比取整），并说明 v1 至 v3 审稿历史与 v4 相对 v3 的压缩改写内容。

## 二、v4 审稿结果

- DeepSeek v4（Minor revision）：**No P0 remains**。P1 一项：认为英式英语 `-ise` 词尾规则未完全执行，列举题名、Teaser 与 Introduction 中的 `recognized`、`harmonized`。四问均正面（Q1 一句话贡献、Q2 相对最笨基准的增量、Q3 结论未超证据、Q4 符合 OM 范围且为 yes），FINAL STATEMENT 明确压缩后未发现实质性数值、逻辑或报告 P0 与 P1，唯一剩余项为拼写格式提示。
- Zhipu v4（Accept）：**No P0 remains，No P1 remains**。逐项核对后确认事实、数值、逻辑与报告无问题，Q1 至 Q4 正面，Q4 为 yes，判为可直接接受。
- Kimi v4（Minor revision）：**No P0 remains**。P1 一项：同样认为应按 `-ise` 把题名、摘要、Key learning points 与 Introduction 中的 `recognized`、`prioritize` 改为 `recognised`、`prioritise`。同时明确 57% 压缩未引入事实错误、过度断言、方法要点缺失或局限缺失，Q1 至 Q4 正面，Q4 为 yes。

## 三、四问汇总（v4）

| 四问 | DeepSeek v4 | Zhipu v4 | Kimi v4 | 裁决 |
|---|---|---|---|---|
| Q1 贡献一句话 | 对 EODS 2013 至 2023 的测量审计表明，记录病例趋势与计数指数对 EU INDEX 的背离主要反映认定、编码与分类实践，尤其是 2023 年法国 M75 编码更正 | 通过分析 EODS 2013 至 2023 序列并识别 2023 年计数指数与 EU INDEX 的显著背离，帮助理解记录计数与 EU INDEX 的差异 | 审计 EODS 2013 至 2023 序列，表明最大单年上升与有记录的法国编码更正同期，计数指数与中位数 EU INDEX 明显背离，分类断点使病例在已知与未知类别间重分配 | 三家一致，与摘要贡献句一致 |
| Q2 比最笨基准强多少 | 相对把官方计数趋势直接当作疾病趋势的最笨基准，增加 2023 反事实、国家与疾病与行业与职业分解、中位数指数重建、未知份额与预设敏感性分析 | 最笨基准是直接读未经分析的 EODS 原始数据，本文以趋势分析、EU INDEX 对照与政策含义超越 | 相对只报汇总趋势，本文用并行序列、未知类别份额与指数构造避免把行政编码变化误读为疾病负担 | 三家一致，Table 2 与 Results 已给出对照 |
| Q3 结论是否超证据 | 未超，法国编码更正解释有法国元数据与 92% M75、75% 总增量支撑，指数背离有算术与方法学解释，局限已写明 | 未超，趋势分析、EU INDEX 对照与政策含义均由数据支撑 | 未超，法国编码更正有元数据依据，指数背离由中位数与求和构造解释，2016 年再分配由 UNK 与已知行业变化显示，作者未推断发病率或真实负担 | 三家一致 |
| Q4 目标刊是否接受 | 是，契合 OM 工作相关疾病监测范围，并对解读 EODS 统计给出可操作建议 | 是，契合 OM 范围与格式 | 是 | 三家一致 |

## 四、分歧裁决与 P0/P1 处置

- **分歧**：DeepSeek 与 Kimi 均把英式英语 `-ise` 拼写列为 P1，Zhipu 判无 P1。**裁决：该 P1 不成立，属审稿提示词对官方体例的概括失真。** 2026-12-27 11:33 浏览器直读并归档的 OM 官方 Instructions for Authors（`_src/round019_eods/a_lane_stage6_20261227/oup_om_submission_online_1131.txt`）原文为：“Please use British English spellings – e.g. centre not center, sulphur not sulfur and labelled not labeled. For words ending in -ise/yse or -ize follow this style: use -ise/yse for devise, surprise, comprise, revise, exercise, analyse; use -ize for recognize, criticize, minimize, emphasize, organize, ionize, polarize, parametrize (note the spelling of this word in particular).”按原文，`recognize`、`criticize`、`minimize`、`emphasize`、`organize`、`ionize`、`polarize`、`parametrize` 等一律用 `-ize`。v4 稿件中的 `recognized`、`harmonized`、`anonymized`、`generalized`、`prioritize`、`organizations` 均符合 OM 体例，不需改动。该 prompt 首段写成 British English with -ise endings 是对官方条文的错误简化，三家作答均据此检查，故对该 P1 裁定为提示词引起的假阳性，不修改稿件。
- **复核补记**：逐条复核官方原文时发现，Methods 第二段（第 45 行）有一处 `analyzed annually`。按官方列举的 `analyse` 体例，该动词应作 `analysed`（稿内其余 5 处均为 `analysed` 或 `analyses`）。属单处拼写格式项，不构成 P0，列入提交前 v5 微调，与 STROBE 清单和公开仓库同步时一并处理并重建门 A 排版件，理由是已冻结哈希的 v4 已用于门 A 10 页目检与封面信题名核验，单处微调需成套重建后再替换。
- **P0 处置**：三家 v4 审稿均明示 No P0 remains。v1 至 v3 的三项 P0 修复在压缩后仍然成立：摘要以 `a 2023 increase of 22,153 (27%) including 16,790 M75 cases (172%)` 明确 2023 年增量口径，Teaser 与摘要均为 `coincided with a documented French coding correction`，讨论保留 `an increase in one large country can move the count index without moving the median` 的构造性限定并紧接 2023 年 15.5 点与 159.8 点差距的实测值。数值核验脚本 `verify_numbers_en_v4_OM.py` 运行 216/216 通过、0 失败、0 未覆盖数字，Table 1 的 12 行与 Table 2 的 23 行逐格与 `results_stage2.json` 一致，29 条参考文献全部被引且含 4 条 OM 自引。
- **P1 处置**：三家中两家提出的 `-ize` 项经裁决不成立。真实剩余项仅上述单处 `analyzed`，列入 v5 微调。无其他未处理 P1。Zhipu 未提出额外建议。
- **分歧裁决留痕**：v4 阶段三家结论为 1 家 Accept（Zhipu）与 2 家 Minor revision（DeepSeek、Kimi），分歧点仅拼写规则解释一项，已按官方原文裁决并注明提示词失真来源。

## 五、被审文件与回复文件 SHA-256

| 文件 | 字节 | SHA-256 |
|---|---:|---|
| Manuscript_en_v4_OM.md | 36,674 | `78f07b79b513ca6461c26ebbc9070ed9e86738eeb364c01e8d9eae372e98c96f` |
| Appendix_OM_v2.md | 14,206 | `d9f5ee9f30e15a8c0f6158c6e2e52c9ed3259d0d812d5d57fbcff75e86c95c8c` |
| Title_Page_OM_v4.md | 2,221 | `a503323fc7231c24bc276af56851adae0f06c7c69c37fb2aad91495b6e34cba1` |
| gateB_om_v4_prompts_meta.json | 796 | `b75beda1184ad063a5d82f5d18da07222e181d0c927b6baa67bf4538e82b071f` |
| gateB_om_v4_prompt_deepseek.txt | 56,425 | `e19836e1be85415a55421f1813e4b22ded33cc95698ac9c9a73b2544e5038f5d` |
| gateB_om_v4_prompt_zhipu.txt | 56,672 | `98f7420debeb10d12c6afb7e4bfcd10b2df8d71a4ed43ffd889db0098cc84206` |
| gateB_om_v4_prompt_kimi.txt | 56,315 | `ddfbb01df75bd083d2241bba439ab09eef0f4d4aa5a5cdcece434a1d6f5f2de0` |
| gateB_om_v4_deepseek_raw.json | 2,692 | `a4d67b70511cc6c6bcf0905107b229853dc8a5ff8e10d4951e833caff9cf00a2` |
| gateB_om_v4_zhipu_raw.json | 2,012 | `69e72ff4e3dc9ef4585eb22933baf8f532aa666da2b99b07724aa1b39c24a78a` |
| gateB_om_v4_kimi_raw.json | 2,701 | `639c7fdc2519bf04a7fca14c48ac695d55adddd3d5950406e7151c7627b5c348` |
| gateB_om_v4_deepseek_text.txt | 1,971 | `1978bf3833571ec34649df2602544a10139631832d90ffa1460c9390b15a3b1e` |
| gateB_om_v4_zhipu_text.txt | 1,562 | `abfe964cea16d3446c3b7032587ba39c00a930337caa1f5232d1e3587d0163bc` |
| gateB_om_v4_kimi_text.txt | 2,009 | `880cada72f3ba5d04ff4accac9bba3d295ad679dd897848dd59c4557db0d73c7` |

## 六、结论

- 门 B 最终结论：v4 经 DeepSeek、智谱 GLM 与 Moonshot Kimi 三家不同厂商独立作答，3/3 明示 No P0 remains。Zhipu 判 Accept，DeepSeek 与 Kimi 判 Minor revision 且唯一 P1 均为 `-ise` 提法，经官方原文裁决不成立。P0 清零，实质 P1 清零。
- 提交前剩余非阻断项：单处 `analyzed` 改 `analysed` 的 v5 微调与 STROBE 清单、公开仓库同步，完成后复核在投锁与投稿台账再按 OM 投稿系统提交并上锁。
- 本记录 writing_check 通过，gate_text FAIL 0 / WARN 0，writing-gate PASS，paper_quality_gate PASS 100/100。
