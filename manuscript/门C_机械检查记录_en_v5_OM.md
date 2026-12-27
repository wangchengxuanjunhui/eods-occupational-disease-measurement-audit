# 门 C 机械检查记录 · Manuscript_en_v5_OM.md

> 日期：2026-12-27 ｜ 对象：Occupational Medicine 长格式 v5 文档集 ｜ 工具：`~/.dsh/skills/submission-gate/scripts/gate_text.py` 与 `~/.dsh/tools/writing-gate/writing-gate.py`

## 一、gate_text 机械检查

| 文档 | 字数 | 结论 |
|---|---:|---|
| `Manuscript_en_v5_OM.md` | 36,150 | FAIL 0 / WARN 0，可交付 |
| `Appendix_OM_v3.md` | 13,931 | FAIL 0 / WARN 0，可交付 |
| `STROBE_checklist_en_v5_OM.md` | 15,356 | FAIL 0 / WARN 0，可交付 |
| `Title_Page_OM_v5.md` | 2,184 | FAIL 0 / WARN 0，可交付 |

日志存 `_src/round019_eods/a_lane_stage6_20261227/`，分别为 `gate_text_manuscript_v5.txt`、`gate_text_appendix_v3.txt`、`gate_text_strobe_v5.txt`、`gate_text_titlepage_v5.txt`。

## 二、writing-gate 写作门禁

| 文档 | AI 率 | 判定 |
|---|---:|---|
| `Manuscript_en_v5_OM.md` | 29.1（low） | PASS，无阻断无警告 |
| `Appendix_OM_v3.md` | 56.5（low） | PASS，无阻断无警告 |
| `STROBE_checklist_en_v5_OM.md` | 58.6（low） | PASS，无阻断无警告，5 处提示均为清单条目 19 的 limitation 表述 |
| `Title_Page_OM_v5.md` | 26.4（low） | PASS，无阻断无警告 |

日志同目录，分别为 `writing_gate_manuscript_v5.txt`、`writing_gate_appendix_v3.txt`、`writing_gate_strobe_v5.txt`、`writing_gate_titlepage_v5.txt`。

## 三、数字对账与文本核验

- `verify_numbers_en_v5_OM.py` 运行 216 项检查全部通过，0 失败，0 未覆盖数字 token，结果存 `verify_numbers_en_v5_OM_result.json`，SHA-256 `c83752216dc8e5c49c257a248519400452bba0eac1ca0adc61c01231b7be7931`。
- 结构口径为摘要 239 词、Teaser 73 词、正文 2,947 词、题名 10 词、Key learning points 三条正文句 19/29/31 词、参考文献 29 条、本刊自引 4 条、主表 2 个、图 3 幅、Table 2 共 23 行、Alt text 3 段、P 值仅 `P <0.001`、`P <0.01`、`P <0.05` 与 NS。
- 与冻结 v4 的差异仅为方法第 45 行 `analyzed` 改为 `analysed`，对照由 `verify_numbers_en_v5_OM.py` 与 `om_v5_diff.txt` 留存。

## 四、结论

门 C PASS。四份 v5 文档 gate_text 均 FAIL 0 / WARN 0，writing-gate 均 PASS，数字对账 216/216 通过。
