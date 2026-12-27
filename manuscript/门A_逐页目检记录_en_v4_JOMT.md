# 门 A 逐页目检记录 · 阶段3-B-职业病登记测量审计（JOMT v4 最终版）

> 日期：2026-12-27 ｜ 规则依据：`质量标准.md` 第三、七、九节与 `submission-gate` 门 A。
> 最终稿：`Manuscript_en_v4_JOMT.md`（6,999 词主文，摘要 349 词，SHA-256 `5c88f3f17c626a4dc8e463dbe530544881748dafcc0d261b41b2428f820069b2`）与 `Appendix_en_v2_JOMT.md`（5 页，Tables A1–A6，SHA-256 `6de74110cdaa9baa1a4abbe7fbb411f5287763301e437982397520ada26e1f4d`）。
> 渲染件：`GateA_proof_Manuscript_en_v4_JOMT.pdf`（18 页，SHA-256 `73bc249aedaa1dd6b55ed70c9028c5378fda448071f544d5b1171b345c3f7a17`）与 `GateA_proof_Appendix_en_v2_JOMT.pdf`（5 页，SHA-256 `25aa3f84c6668a3b1c88a1dc13356c52d804d41e9bd834a81405177070bd8aaf`）。Word 校样同目录。
> 方法：Word COM 将 Markdown 渲染为 A4 校样并导出 PDF，PyMuPDF 以 110 dpi 逐页转 PNG，用 `read_image` 逐页目检。主稿 18 页与 Appendix 5 页全部看过。
> 版本关系：v1 首轮门 A 曾发现 Appendix 引用符残留、Table A5 表头断词与孤页，已修正；v2–v4 经门 B 修订后重渲染并按最终版逐页复看，本记录为最终版。

## 一、文本层核对

- 主稿 PDF 文本检查 40/40 通过；Appendix 12/12 通过。
- 禁用词与残留占位符（WORDCOUNT、TODO、TBD、PLACEHOLDER、反引号、u2014、NaN）：主稿与 Appendix 均 0 命中。
- 主稿 26 条参考文献、2 个主表、3 个图注、Declarations 与 Data availability 链接齐全；Appendix Tables A1–A6 与 Appendix notes 齐全。

## 二、主稿逐页目检（18 页）

| 页 | 内容 | 结论 |
|---:|---|---|
| 1 | 题名、作者、单位、通讯作者、字数 6,999、图表数、摘要四段 | 版面完整，摘要 349 词，无溢出 |
| 2 | 摘要 Conclusions、关键词、Background 前段 | 段落、引用编号正常 |
| 3 | Background 末段、Methods 数据来源与窗口、马耳他 2014–2018 与 2020 表述 | 文本正确，无乱码 |
| 4 | 定义与三项序列、统计方法、准泊松 IRR 计数比说明与冰岛说明 | 公式与括号正确 |
| 5 | 分解方法、EU INDEX 重建、敏感性、外部对照、可复现性 372/372 | 数字与文字对齐 |
| 6 | Results 数据完整性（29–42/352、8.2%–11.9%、19 国 2023 行）、年度序列与三套趋势 | 表格与数字完整 |
| 7 | M75 趋势、斜率差、2023 年分解、法国病种与意大利待核信号 | 段落清晰，无截断 |
| 8 | 行业与职业分布、EU INDEX 背离与中位数机制 | 2,846.5、2,459.1 等数字正确 |
| 9 | EU INDEX 中位数复算、2016 分配断点（consistent with）、行业份额 | 段落与数字完整 |
| 10 | 2020 低谷与恢复、癌症、敏感性开头 | U07 背景与趋势句完整 |
| 11 | 敏感性续、外部对照、Discussion 开头 | 无跨页断句 |
| 12 | Discussion 文献对话、政策建议、主导编码更正表述 | 引用编号连续，无过度归因 |
| 13 | Discussion 局限（含 HC1 序列相关提示）、Conclusions、Declarations 开头 | 局限集中，结论克制 |
| 14 | Declarations 各项、Abbreviations、References 1–7 | GitHub 链接与声明齐全 |
| 15 | References 8–25 | 卷期页与 DOI 完整 |
| 16 | Reference 26、Table 1（Gap (index points) 表头、反事实脚注）、Table 2 开头 | 表头与脚注正确 |
| 17 | Table 2 主体（续），表头重复，Pearson dispersion 列名 | 行未截断 |
| 18 | Table 2 末行与注释、Figure captions 1–3 | 三个图注与 Source data 路径完整 |

主稿 18 页逐页通过：无文字溢出页边、无表格吞正文、无坏图、无占位符。Table 2 跨页并在续页重复表头，可接受。

## 三、Appendix 逐页目检（5 页）

| 页 | 内容 | 结论 |
|---:|---|---|
| 1 | 标题、Companion 说明（指向 Manuscript_en_v4_JOMT.md）、Table A1 | 表头与 16 病种数字完整 |
| 2 | Table A1 表注续、Table A2 前半 | 行业列可读，无截断 |
| 3 | Table A2 后半（U 行 M75 2023=0、变化−1 与脚注）、Table A3 | 修正后一致可读 |
| 4 | Table A3 表注、Table A4（瑞士份额留空并加脚注）、Table A5 前半 | 版面整齐，无表头断词 |
| 5 | Table A5 后半（MT 行 missing 2019）、Table A6、Appendix notes | 5 页内结束，无孤页 |

## 四、结论

- 门 A：最终版主稿 18 页与 Appendix 5 页逐页目检完成，PASS，未发现阻断性版面缺陷。
- 本记录 writing_check 通过（破折号 0、分号 0、省略号 0、AI 腔 0）。
- 本记录只写 B 车道目录，未修改 A 车道目录、共享台账、锁、看板、PROGRESS.md 与 PENDING.md。
