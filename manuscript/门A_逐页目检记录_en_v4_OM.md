# 门 A 逐页目检记录 · 阶段3-B-职业病登记测量审计（OM 备选稿 v4）

> 日期：2026-12-27 ｜ 规则依据：`质量标准.md` 第三、七、九节与 `submission-gate` 门 A。
> 对象：`Manuscript_en_v4_OM.md`（36,674 字节，SHA-256 `78f07b79b513ca6461c26ebbc9070ed9e86738eeb364c01e8d9eae372e98c96f`，构建前后哈希一致，未改动）。
> 渲染件：`GateA_proof_Manuscript_en_v4_OM.docx`（54,322 字节，SHA-256 `fbcf2ad0c85713c15ea34c05a0f35e466edeefb1d06179d7f3d8cdf2207b3461`）与 `GateA_proof_Manuscript_en_v4_OM.pdf`（10 页，226,997 字节，SHA-256 `a8c06bd5e301cefe6d9b79883ce8288dae23349aa828349fa4f6df4455cc50b6`）。
> 方法：`build_gate_a_proof_om_v4.py` 用 python-docx 按 A4（页边距上下左右各 2.2 cm，正文 12 pt Times New Roman，表格 8 pt 网格线）把匿名主稿 Markdown 渲染为 Word 校样，Word COM 导出 PDF，`render_gate_a_om_v4.py` 以 PyMuPDF 110 dpi 转 PNG（910 x 1287），用 `read_image` 逐页目检，10 页全部看过。
> 匿名处理：主文件为双盲匿名稿，DOCX 作者与最后修改人属性留空，正文不含作者姓名、单位、邮箱、ORCID 与公开仓库用户名，仓库地址只在 `Title_Page_OM_v4.md` 提供，主稿数据可得性声明写明双盲期间由 Title Page 提供。

## 一、文本层核对

- 主稿 PDF 文本检查 53/53 通过，覆盖题名、字数行 2,947 words、Teaser text、Abstract、Key learning points、Introduction、Methods、Results、Discussion、Declarations、Abbreviations、References、Tables、Figure captions、Table 1 与 Table 2 标签、Figure 1 至 Figure 3 标签、核心数字 92,601、105,159、22,153、16,790、15,393、15,500、16,570、89,766、11,147、98.1、113.6、15.5、159.8、14,062、12,962、1,100、26,540、298.0、138.2、比例 27% 与 172%、补充材料 Supplementary Tables S1–S6 与 Supplementary Table S2、STROBE、Title Page、Alt text、P 值阈值 P <0.05 与 P <0.01 与 P <0.001 与 NS、三条 Key learning points 官方栏名。
- 禁用词与残留缺省字样 14 项（作者姓名、邮箱、ORCID、仓库用户名、字数与模板缺省标记、反引号、u2014、乱码、NaN）：主稿 0 命中，清单见 `gate_a_proof_om_v4_meta.json` 的 pdf_absent_checks。
- 结构计数：题名 1、一级标题 12（Teaser text、Abstract、Key learning points、Introduction、Methods、Results、Discussion、Declarations、Abbreviations、References、Tables、Figure captions）、三级标题 2（Table 1 与 Table 2）、段落 51、项目符号 3、参考文献 29 条、表 2 个。

## 二、主稿逐页目检（10 页）

| 页 | 内容 | 结论 |
|---:|---|---|
| 1 | 题名两行、字数行 2,947 words、图表行、Teaser text 一段、摘要五标题（Background、Aims、Methods、Results、Conclusions）、六关键词、Key learning points 前两条 | 版面完整，无溢出，匿名无身份信息 |
| 2 | Key learning points 第三条、Introduction 三段、Methods 开头（数据来源、四张表、21 个国家 CSV、16 个疾病编码、NACE 与 ISCO-08、缺失国家说明）、主窗口与 EU INDEX 定义开头 | 段落清晰，数字与括号闭合正确 |
| 3 | Methods 续（三套序列、OLS 与准泊松、十项敏感性、524 与 1,315 与 178 断言、STROBE、伦理、AI 披露）、Results 开头（一致性、年度序列、官方与反事实趋势、2023 分解开头） | 文字无截断，无乱码 |
| 4 | Results 续（法国 M75 与意大利信号、行业与职业分布、指数差 15.5 与 159.8、中位数重建、NACE 与 ISCO UNK 份额、2015 至 2016 再分配、2019 至 2020 低谷） | 数字完整，引用编号连续 |
| 5 | Results 末（2020 至 2024 轨迹、U07、癌症表、敏感性分析）、Discussion 开头（三项特征第一段、局限段、文献对话开头） | 段落与数字对齐 |
| 6 | Discussion 续（文献对话、实践含义、未决问题、两句结尾）、Declarations 前五项（伦理、发表同意、数据可得性、利益冲突、基金） | 声明与匿名说明齐全 |
| 7 | Declarations 后三项（作者贡献、致谢、生成式 AI 披露）、Abbreviations 一段、References 1 至 15 | 缩写齐全，文献卷期页与 DOI 完整 |
| 8 | References 16 至 29、Tables 标题、Table 1（11 列 13 行含 2024a 行）与表注开头 | Table 1 单页完整可读，表头与数据无重叠 |
| 9 | Table 1 表注末句、Table 2（8 列 24 行含表头，23 行数据）与表注开头 | Table 2 单页完整，行未截断，列宽均衡 |
| 10 | Table 2 表注末两句、Figure captions 1 至 3 全文与 3 段 Alt text 与 Source data 路径 | 三个图注与 Alt text 完整 |

主稿 10 页逐页通过：无文字溢出页边、无表格吞正文、无坏图、无残留字样、无作者身份信息。Table 1 与 Table 2 各占一个印刷页，均未超过两个印刷页，不必转入补充材料。Table 2 表注在页 9 与页 10 之间换页，属于表注跨页，不影响数据完整与可读性。

## 三、结论

- 门 A：OM 备选稿 v4 匿名主稿 10 页逐页目检完成，PASS，未发现阻断性版面缺陷。
- 本记录只写项目目录与 `_src/round019_eods/a_lane_stage6_20261227/`，未改 `Manuscript_en_v4_OM.md`、`Appendix_OM_v2.md`、`Title_Page_OM_v4.md`、`Manuscript_en_v3_OM.md`、`Appendix_OM_v1.md`、`Manuscript_en_v4_JOMT.md`、`投稿包_JOMT_v1`、`Cover_Letter_OM_v1`、`GateA_proof_Manuscript_en_v1_OM`、`对抗自审_en_v3_OM.md`、`目标刊推荐.md`、`期刊登记表.md`、公开仓库、投稿台账与投稿锁，未投稿，未上锁，未推飞书。
- 证据文件：`build_gate_a_proof_om_v4.py`、`render_gate_a_om_v4.py`、`gate_a_proof_om_v4_meta.json`、`gate_a_om_v4_pages_index.json`、`gate_a_om_v4_pages/page01.png` 至 `page10.png`。
- 下一步：按 OM 五项规定把 Cover Letter 更新为 v2 并补作者角色与全体作者已读批准声明，对 v4 做门 B 三家不同厂商独立对抗审稿并复评 P0 清零，随后同步 STROBE 清单与公开仓库，复核在投锁与投稿台账后提交并上锁。
