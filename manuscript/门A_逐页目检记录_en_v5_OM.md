# 门 A 逐页目检记录 · Manuscript_en_v5_OM.md

> 日期：2026-12-27 ｜ 对象：Occupational Medicine 长格式匿名主稿 v5（由冻结 v4 单处拼写微调而来） ｜ 目标刊：Occupational Medicine（Oxford University Press，Original paper, long format，订阅路线无 APC）

## 一、源稿与构建件

- 源稿 `Manuscript_en_v5_OM.md`，206 行，正文 2,947 词，摘要 239 词，Teaser 73 词，29 条参考文献，2 表 3 图。SHA-256 `86ce17dbb8b1e2f51ee968b824b8e5f5ae4a74b146c7b45ffe3e3729bef2836e`，36,674 字节。
- 与冻结 v4 的唯一差异为方法部分第 45 行 `analyzed` 改为 `analysed`，拼写等长，不改变数字、表格、结构或换行。构建前后源稿 SHA-256 一致，`source_unchanged=true`。
- 构建脚本 `_src/round019_eods/a_lane_stage6_20261227/build_gate_a_proof_om_v5.py`，按 A4、页边距 2.2 cm、正文 12 pt Times New Roman、表格 8 pt 网格线渲染，DOCX 作者与最后修改人属性留空，经 Word COM 导出 PDF。
- `GateA_proof_Manuscript_en_v5_OM.docx`，54,321 字节，SHA-256 `882cdab6f707ad2d5485a3b8101b2c6a6ec0a5e21d7405d056cd6a5e99102ada`。
- `GateA_proof_Manuscript_en_v5_OM.pdf`，10 页，226,992 字节，SHA-256 `9a885bb90d6fed1d0c88ba051e5208b813321cc4e33d2cc20a97e97e7a98a320`。
- 元数据 `_src/round019_eods/a_lane_stage6_20261227/gate_a_proof_om_v5_meta.json`，7,552 字节，SHA-256 `c320260d61689547618c8c12f8f9efb939de1abd6f55bd6bace69f1e7dbb3050`。
- 渲染索引 `_src/round019_eods/a_lane_stage6_20261227/gate_a_om_v5_pages_index.json`，4,169 字节，SHA-256 `a32abddb5c4cde0ec2e719b04af81b728ec2087a3be67c733daf31636f426b13`。

## 二、文本层与结构核对

- PDF 文本层检查 54/54 通过，含题名 10 词、2,947 words、Teaser text、Abstract 五标题、Key learning points 官方三栏名、Introduction 至 Discussion 四个一级标题、Declarations、Abbreviations、References、Tables、Figure captions、Table 1 与 Table 2、Figure 1 至 3、核心数字、Supplementary Tables S1–S6、STROBE、Title Page、Alt text、P 值阈值与 NS，并新增 `NACE and ISCO UNK changes were analysed annually` 一条。
- 禁用词与残留缺省字样 14/14 零命中，含作者姓名、单位、邮箱、ORCID、仓库用户名、`analyzed`、WORDCOUNT、TODO、TBD、PLACEHOLDER、反引号、u2014、乱码与 NaN。
- 结构计数为题名 1、一级标题 12、三级标题 2、段落 51、项目符号 3、参考文献 29 条、表 2 个。
- 页码映射与 v4 元数据逐页比对，10 页的字符数与页首文本全部一致，分页与排版未因拼写微调发生变化。

## 三、逐页目检

- 以 PyMuPDF 110 dpi 渲染 10 页，PNG 均为 910 x 1287，目录 `_src/round019_eods/a_lane_stage6_20261227/gate_a_om_v5_pages/`，`page01.png` 至 `page10.png`。
- 受影响页为第 3 页，`page03.png`，310,161 字节，SHA-256 `0cbbbe7c75ed53c21a63e012e8e0d3ad6d51578340fb2c129f88b6bd963c9f53`。用 read_image 目检第 3 页：方法末段包含 `NACE and ISCO UNK changes were analysed annually`，其下 Results 起始段完整，段落无溢出页边，无裁切，无表格吞正文，页脚为 `Page 3 of 10`。
- 其余 9 页与 v4 的逐页映射一致，版式未变，已在 `门A_逐页目检记录_en_v4_OM.md` 逐页目检通过。

## 四、结论

门 A PASS。v5 排版件 10 页，文本层 54/54 与禁用词 14/14 全部通过，受影响第 3 页目检正常，其余页与 v4 版式一致。
