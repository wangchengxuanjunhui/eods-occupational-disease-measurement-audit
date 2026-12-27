# 移交 A 车道投稿清单 · 阶段3-B-职业病登记测量审计（JOMT v4）

> 日期：2026-12-27 ｜ 状态：阶段 3 完成，**未投稿、未上锁、未改共享台账** ｜ 移交给 A 车道投稿。
> 目标刊：Journal of Occupational Medicine and Toxicology（JOMT，BMC / Springer Nature，eISSN 1745-6673），首选档；备选 Annals of Work Exposures and Health，保底 Journal of Occupational Health。选刊依据见 `目标刊推荐.md` 与 `投稿前检查记录_JOMT.md`。

## 一、最终交付文件（均在 `论文流水线/阶段3-B-职业病登记测量审计/`）

| 类别 | 文件 | 状态 |
|---|---|---|
| 主稿 | `Manuscript_en_v4_JOMT.md`（6,999 词，摘要 349 词，2 表 3 图，26 条参考文献，5 条 JOMT 自引） | 门禁全过 |
| 补充材料 1 | `Appendix_en_v2_JOMT.md`（5 页，Tables A1–A6） | 门禁全过 |
| 补充材料 2 | `STROBE_checklist_en_v4.md`（33/33 适用子项 Reported，100%） | 通过 |
| Proof 渲染 | `GateA_proof_Manuscript_en_v4_JOMT.pdf`（18 页）、`GateA_proof_Appendix_en_v2_JOMT.pdf`（5 页）与同名 .docx | 门 A 逐页 PASS |
| 数字对账 | `verify_numbers_en_v4.py`、`verify_numbers_en_v4_result.json`、`Numbers_traceability.md` | 372/372 通过，0 失败，0 未覆盖 |
| 图件 | `figures/Figure1–3.png/.tif`（600 dpi）、`Figure1–3_source.csv`、`figure_sources.json`、`verify_figures.json` | 179/179 通过 |
| 门 A | `门A_逐页目检记录_en_v4_JOMT.md` | PASS（18+5 页逐页目检） |
| 门 B | `对抗自审_en_v4_JOMT.md` 与 `gateB_en_v1..v4_*` 原始记录 | 最终 DeepSeek 与 Zhipu 均 Accept，No P0/P1；总 3 厂商 |
| 门 C | `门C_机械检查记录_en_v4_JOMT.md` | FAIL 0 / WARN 0 |
| writing-gate | `writing_gate_记录_en_v4_JOMT.md`、`writing_gate_manuscript_v4.json` 等 | PASS_WITH_WARN（AI 32.9 ≤ 40） |
| 质量门 | `Quality_gate_report.md` | paper_quality_gate 100/100 PASS |
| 选刊与自引 | `目标刊推荐.md`、`本刊自引检索与核验_JOMT.md`、`本刊自引核验.json` | 自引 5 条，5/5 VERIFIED、5/5 clear |
| 创新性 | `创新性评估.md`（34/40） | 达到门槛 |
| 投稿前检查 | `投稿前检查记录_JOMT.md` | scope 与格式逐项核对完成 |
| 公开仓库 | `https://github.com/wangchengxuanjunhui/eods-occupational-disease-measurement-audit` | 匿名回读一致（`public_repo_readback_final.json`） |
| 阶段 1/2 依据 | `阶段1-B-职业病登记测量审计/`、`阶段2-B-职业病登记测量审计/` | 数据与断言齐备 |

## 二、A 车道接手后要做的事

1. 复核 `_ops/submission-locks.json` 与 `投稿台账.md`：JOMT 当前无在投锁；确认后按 `_ops/policies/one-submission.md` 上锁与登记，仍遵守一稿一投。
2. 请作者确认 APC 路径：JOMT APC 约 £2,290 / $3,090 / €2,590（超 5,000 元），或确认所在机构 Springer Nature Read & Publish 转换协议覆盖；未确认不付款。
3. 直读 JOMT 最新 Guide for Authors 复核硬性格式（本轮官网 503，按 BMC Research article 标准撰写）；如需微调格式，保留数字与结论不变。
4. 在投稿系统填写作者与通讯信息（Chengxuan Wang，School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China；通讯邮箱 16263597@cumt.edu.cn；ORCID 0009-0002-9609-2968），上传主稿、Appendix（Additional file 1）、STROBE（Additional file 2）、Cover Letter，并填写 Data availability、Ethics、Competing interests、Funding、AI 使用披露。
5. 投稿后把稿号/回执写入投稿台账并按规则上锁；如被拒，按 `质量标准.md` 第六节先定刊再升级改投，不直接换刊照投。

## 三、边界记录

- B 车道本轮未投稿、未撤稿、未修改 `_ops/submission-locks.json`、`投稿台账.md`、`论文流水线/PROGRESS.md`、`PENDING.md`、看板 `board.md`、`期刊登记表.md` 与任何 A 车道候选目录。
- B 车道本轮只写入 `阶段3-B-职业病登记测量审计/`、`阶段2-B-职业病登记测量审计/结果.md`（仅修正缺失单元百分比一处事实错误并复跑对账 178/178）、`_src/round019_eods/stage3/`、公开仓库与 `LANE_B_PROGRESS.md`、`B车道任务池.md`。
- 完成状态与移交以 `LANE_B_PROGRESS.md` 末尾记录为准。
