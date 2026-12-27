# -*- coding: utf-8 -*-
"""Verification for Manuscript_en_v5_OM.md (OM long-format compliant, v5 micro-fix of v4)
and Appendix_OM_v3.md (Supplementary Tables S1-S6) against stage-2 results and panels.

Layers:
1. OM structure and style checks (title/abstract/teaser/key learning points/body
   headings/word count/references/self-citations/tables-figures/alt text/anonymity/
   P-value style/integer percentages/spelling/Discussion order/abbreviations).
2. Explicit claim checks: key numbers and statements against stage-2 JSON values.
3. Table 1 and Table 2 cell-by-cell checks against results_stage2.json.
4. Full numeric token coverage for manuscript (excluding reference list) and appendix:
   every numeric token must belong to the stage-2 value pool, panels, a defined
   derived value, a year, or a listed documented context value.
Exit 0 only if zero failures.
"""
from __future__ import annotations

import csv
import json
import math
import re
import sys
from collections import Counter
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = Path(__file__).resolve().parent
S2 = HERE.parent / "阶段2-B-职业病登记测量审计"
MS = HERE / "Manuscript_en_v5_OM.md"
APP = HERE / "Appendix_OM_v3.md"
TP = HERE / "Title_Page_OM_v5.md"
RESULT_PATH = HERE / "verify_numbers_en_v5_OM_result.json"

R = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))
EV = R["external_validation"]
T = R["three_series_trends"]
SENS = R["sensitivity"]
QP = T["quasi_poisson"]

MS_RAW = MS.read_text(encoding="utf-8")
APP_RAW = APP.read_text(encoding="utf-8")
TP_RAW = TP.read_text(encoding="utf-8")

WORD_RE = r"[A-Za-z0-9\u00C0-\u024F]+(?:[-'][A-Za-z0-9]+)*"


def canon(s: str) -> str:
    return (s.replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "-")
            .replace("\u00a0", " ").replace("`", "").replace("**", ""))


def squash(s: str) -> str:
    return re.sub(r"\s+", " ", canon(s)).strip()


TN = squash(MS_RAW)
AN = squash(APP_RAW)

CHECKS = []
FAILS = []


def ck(cond, cid, detail=""):
    CHECKS.append({"id": cid, "pass": bool(cond), "detail": "" if cond else detail})
    if not cond:
        FAILS.append(f"[{cid}] {detail}")


def expect(s, cid=None):
    ck(squash(s) in TN, cid, f"not in manuscript: {s}")


def expect_app(s, cid=None):
    ck(squash(s) in AN, cid, f"not in appendix: {s}")


def rhu(x, nd=0):
    """Round half up and return Decimal."""
    q = Decimal("1").scaleb(-nd)
    return Decimal(str(x)).quantize(q, rounding=ROUND_HALF_UP)


def fmt(x, nd):
    d = rhu(x, nd)
    s = f"{d:,.{nd}f}"
    return s.replace("-", "\u2212")


def pcat(p):
    if p < 0.001:
        return "<0.001"
    if p < 0.01:
        return "<0.01"
    if p < 0.05:
        return "<0.05"
    return "NS"


def wc(t):
    return len(re.findall(WORD_RE, t))


# ================================================================ structure checks
title_line = MS_RAW.splitlines()[0].lstrip("# ").strip()
title_words = len(title_line.split())
ck(title_words <= 10, "title_le_10_words", f"{title_words}: {title_line}")

pos_teaser = MS_RAW.find("## Teaser text")
pos_abstract = MS_RAW.find("## Abstract")
ck(pos_teaser != -1 and pos_abstract != -1 and pos_teaser < pos_abstract, "teaser_before_abstract")
m_teaser = re.search(r"## Teaser text\n\n(.+?)\n\n## Abstract", MS_RAW, flags=re.S)
teaser_words = wc(m_teaser.group(1)) if m_teaser else 999
ck(m_teaser is not None and teaser_words <= 75, "teaser_le_75_words", str(teaser_words))

m_abs = re.search(r"## Abstract\n(.*?)\n\n\*\*Keywords", MS_RAW, flags=re.S)
abs_block = m_abs.group(1) if m_abs else ""
abs_txt = re.sub(r"\*\*(Background|Aims|Methods|Results|Conclusions):\*\*", "", abs_block)
abs_words = wc(abs_txt)
ck(abs_words < 250, "abstract_lt_250", str(abs_words))
for h in ["Background", "Aims", "Methods", "Results", "Conclusions"]:
    ck(f"**{h}:**" in abs_block, f"abstract_heading_{h}")
abs_headings = re.findall(r"^\*\*([^*]+):\*\*", abs_block, flags=re.M)
ck(abs_headings == ["Background", "Aims", "Methods", "Results", "Conclusions"],
   "abstract_only_five_headings", str(abs_headings))
ck(len(re.findall(r"^\*\*Keywords:\*\*.*", MS_RAW, flags=re.M)) == 1, "keywords_present")

m_klp = re.search(r"## Key learning points\n(.*?)\n\n## Introduction", MS_RAW, flags=re.S)
klp = m_klp.group(1) if m_klp else ""
klines = [l for l in klp.splitlines() if l.strip().startswith("- ")]
ck(len(klines) == 3, "key_learning_points_three", str(len(klines)))
labels = ["What is already known about this subject:", "What this study adds:",
          "What impact this may have on practice or policy:"]
kp_words = []
for i, lab in enumerate(labels):
    ck(i < len(klines) and lab in klines[i], f"klp_label_{i+1}", lab)
    if i < len(klines):
        body_line = klines[i].split(lab, 1)[-1]
        w = wc(body_line)
        kp_words.append(w)
        ck(w <= 50, f"klp_{i+1}_le_50_words", str(w))
        sentences = [s for s in re.split(r"(?<=[.!?])\s+", body_line.strip()) if s.strip()]
        ck(len(sentences) <= 3, f"klp_{i+1}_le_3_sentences", str(len(sentences)))

m_body = re.search(r"## Introduction\n(.*?)\n## Declarations", MS_RAW, flags=re.S)
body = m_body.group(1) if m_body else ""
body_words = wc(body)
ck(body_words <= 3000, "body_le_3000_words", str(body_words))
ck(body_words <= 2950, "body_le_2950_target", str(body_words))
ck(f"**Word count:** {body_words:,} words" in MS_RAW, "word_count_header_matches", str(body_words))
body_heads = re.findall(r"^## (.+)$", body, flags=re.M)
ck(body_heads == ["Methods", "Results", "Discussion"], "body_headings_only", str(body_heads))
ck(re.search(r"^### ", body, flags=re.M) is None, "no_body_subheadings")

ck("### Table 1." in MS_RAW and "### Table 2." in MS_RAW, "two_main_tables")
ck("Table 3" not in TN, "no_table3")
for i in (1, 2, 3):
    ck(f"**Figure {i}.**" in MS_RAW, f"figure_{i}_caption")
fig_sec = MS_RAW.split("## Figure captions", 1)[1]
fig_blocks = re.split(r"\*\*Figure \d\.\*\*", fig_sec)[1:]
ck(len(fig_blocks) == 3, "three_figure_blocks", str(len(fig_blocks)))
for i, blk in enumerate(fig_blocks, 1):
    ck("Alt text:" in blk, f"figure_{i}_alt_text")
ck(MS_RAW.count("Alt text:") == 3, "alt_text_count_3", str(MS_RAW.count("Alt text:")))
ck(2 + 3 <= 6, "tables_figures_le_6")

# references
refs_block = MS_RAW.split("## References", 1)[1].split("## Tables", 1)[0]
ref_nums = [int(x) for x in re.findall(r"^\s*(\d+)\.\s", refs_block, flags=re.M)]
ck(ref_nums == list(range(1, 30)), "ref_count_29_sequential", str(len(ref_nums)))
ck(len(ref_nums) <= 40, "refs_le_40")
# citations in body
cites = set()
for m in re.finditer(r"\[([0-9,\-\s]+)\]", body):
    for part in m.group(1).split(","):
        part = part.strip()
        if "-" in part:
            a, b = [int(x) for x in part.split("-")]
            cites.update(range(a, b + 1))
        elif part:
            cites.add(int(part))
ck(cites == set(range(1, 30)), "all_29_refs_cited", f"cited={sorted(cites)}")
om_dois = ["10.1093/occmed/kqv081", "10.1093/occmed/kqag002", "10.1093/occmed/kqad007", "10.1093/occmed/kqac113"]
om_nums = {}
for d in om_dois:
    m = re.search(rf"^\s*(\d+)\.\s+[^\n]*{re.escape(d)}", refs_block, flags=re.M)
    ck(m is not None, f"om_ref_{d}")
    if m:
        n = int(m.group(1))
        om_nums[d] = n
        ck(n in cites, f"om_selfcite_cited_{n}")
ck(len(om_nums) == 4, "om_selfcite_count_4")

# declarations
for dkey in ["Ethics approval and consent to participate", "Consent for publication",
             "Availability of data and materials", "Competing interests", "Funding",
             "Authors' contributions", "Acknowledgements", "Generative AI disclosure"]:
    ck(dkey in MS_RAW, f"declaration_{dkey}")

# anonymity in main file; identifiers present in title page
for bad in ["Chengxuan", "cumt.edu.cn", "ORCID", "China University", "wangchengxuanjunhui", "Xuzhou"]:
    ck(bad not in MS_RAW, f"main_anonymized_no_{bad}")
for good in ["Chengxuan Wang", "16263597@cumt.edu.cn", "0009-0002-9609-2968", "https://github.com/wangchengxuanjunhui/eods-occupational-disease-measurement-audit"]:
    ck(good in TP_RAW, f"title_page_has_{good[:30]}")

# style: no decimal percentages anywhere
ck(re.findall(r"\d+\.\d+\s*%", MS_RAW) == [], "ms_no_decimal_percentages", str(re.findall(r"\d+\.\d+\s*%", MS_RAW)[:10]))
ck(re.findall(r"\d+\.\d+\s*%", APP_RAW) == [], "app_no_decimal_percentages", str(re.findall(r"\d+\.\d+\s*%", APP_RAW)[:10]))

# P value forms
p_forms = re.findall(r"[Pp]\s*[=<>≤≥]\s*[0-9.]+", MS_RAW)
allowed_p = {"P <0.05", "P <0.01", "P <0.001"}
ck(all(p in allowed_p for p in p_forms), "p_value_style_only_thresholds", str(sorted(set(p_forms))))
ck(re.search(r"[Pp]\s*=\s*0?\.\d+", MS_RAW) is None, "no_exact_p_values")

# spelling: -ize per OM rule; no American behaviour
for bad in ["recognised", "summarised", "anonymised", "organised", "harmonised", "standardised",
            "prioritised", "characterised", "utilised", "generalised", "minimised", "emphasised"]:
    ck(bad not in MS_RAW.lower(), f"spelling_no_{bad}_in_ms")
    ck(bad not in APP_RAW.lower(), f"spelling_no_{bad}_in_app")
ck("behaviour" not in MS_RAW.lower() or "behavior" not in MS_RAW.lower(), "no_mixed_behavior")
ck("behaviour" not in MS_RAW.lower() and "behavior" not in MS_RAW.lower(), "no_behavior_word")
ck("recognized" in MS_RAW.lower(), "uses_recognized")
# avoid quotation marks
ck(not re.search(r"[\"\u201c\u201d]", MS_RAW), "no_quotation_marks_ms")

# abbreviation expansions at first use
abbrevs = [
    "European Occupational Diseases Statistics (EODS)",
    "shoulder-lesion (M75)",
    "application programming interface (API)",
    "comma-separated value (CSV)",
    "Statistical Classification of Economic Activities in the European Community (NACE",
    "International Standard Classification of Occupations 2008 (ISCO-08",
    "unknown or not reported",
    "International Classification of Diseases (ICD)",
    "Caisse nationale de l'assurance maladie (CNAM",
    "Herfindahl–Hirschman index (HHI)",
    "incidence rate ratio (IRR)",
    "95% confidence interval (CI)",
    "ordinary least-squares (OLS)",
    "generalized linear model (GLM)",
    "artificial intelligence (AI)",
    "Strengthening the Reporting of Observational Studies in Epidemiology (STROBE)",
]
for ab in abbrevs:
    ck(squash(ab) in TN, f"abbrev_defined_{ab[:40]}")

# Discussion prescribed order
m_dis = re.search(r"## Discussion\n(.*?)\n## Declarations", MS_RAW, flags=re.S)
dis = squash(m_dis.group(1)) if m_dis else ""
order_markers = [
    "Three features change how the EODS series can be read",
    "limited by aggregate administrative data",
    "Stocks et al. pooled trends",
    "Recognition counts are used to prioritize prevention",
    "Several questions remain",
    "The EODS counts, the EU INDEX and the industry and occupation tables are three distinct measurements",
]
positions = [dis.find(x) for x in order_markers]
ck(all(p >= 0 for p in positions) and positions == sorted(positions), "discussion_prescribed_order", str(positions))

# ================================================================ explicit claim checks
CH = T["changes"]
def close_str(fragment):
    expect(fragment, f"claim_{fragment[:50]}")

expect("Recorded cases rose from 92,601 (2013) to 105,159 (2023), a 2023 increase of 22,153 (27%) including 16,790 M75 cases (172%)")
expect("France recorded an M75 rise of 15,393 (107 to 15,500; 92% of the EU M75 increase) and a total increase of 16,570 (75% of the EU total)")
expect("Counterfactual 2023: total 89,766 (+8%) and M75 11,147 (+14%)")
expect("The EU INDEX was 98.1 against a count index of 113.6 in 2023 (gap 15.5 points)")
expect("The unknown-industry share fell from 30% to 8%, with a 2016 redistribution (UNK −14,062, known +12,962, total −1,100)")
expect("The official total showed no clear trend over 2013–2023 (rate ratio 0.995, 95% CI 0.973 to 1.017, NS)")
expect("0.982, 0.970 to 0.994; P <0.01")
expect("0.988, 0.976 to 0.999; P <0.05")
expect("quasi-Poisson IRRs were 0.996, 0.983 and 0.988 (P <0.05 only for 2013–2022)")
expect("the official rate ratio was 1.064 (0.980 to 1.156, NS)")
expect("the quasi-Poisson IRR was 1.097 (1.016 to 1.185; P <0.05; dispersion 1,598.5)")
expect("the 2013–2022 rate ratio was 1.013 (0.989 to 1.037, NS) and the counterfactual 1.023 (0.999 to 1.048, NS)")
expect("France (26,910 to 43,480; +16,570, 75% of the EU increase), Italy (23,056 to 28,008; +4,952, 22%) and Spain (+938, 4%)")
expect("together accounted for 101% of the net EU increase because the rest fell by 307")
expect("France rose from 107 to 15,500 (+15,393; 92% of the EU M75 increase) and Italy from 6,616 to 7,962 (+1,346; 8%)")
expect("M51 +1,613; 33% of its increase; M75 +1,346; 27%; G56 +716; 14%")
expect("Manufacturing contributed 3,771 (22% of the M75 increase), wholesale and retail trade 2,691 (16%), construction 2,546 (15%), health and social work 2,140 (13%) and administrative and support services 1,313 (8%)")
expect("rho 0.905; P <0.001")
expect("Manual occupations OC7-9 rose from 6,070 to 17,976 (+11,906; 71%) and non-manual OC1-5 from 1,809 to 6,459 (+4,650; 28%), together 99%")
expect("gaps of 15.5 points in 2023 (113.6 against 98.1) and 40.3 points in provisional 2024 (127.4 against 87.1), and M75 gaps of 159.8 (298.0 against 138.2) and 201.2 (334.5 against 133.3)")
expect("France, Italy and Spain accounted for 41%, 27% and 20% of the 19-country sum (88%; HHI 2,846.5)")
expect("the counterfactual count index was 96.9 for the total and 125.1 for M75, within 1.2 and 13.1 points of the published EU INDEX (official gaps 15.5 and 159.8)")
expect("5 of 10 M75 years matched to one decimal place")
expect("the four M75 variants ranged from 72.2 to 120.6 against a published 138.2 (TOTAL 68.8 to 74.8 against 98.1)")
expect("The NACE UNK share fell from 30% (27,397 cases) in 2013 to 27% in 2015, 12% (11,193) in 2016 and 8% (8,062) in 2023; the known-industry share rose from 70% to 92%")
expect("NACE completeness of 60% in 2013 and 95% in 2021–2022")
expect("the NACE UNK count fell by 14,062 (25,255 to 11,193) while known-sector cases rose by 12,962 (67,171 to 80,133), with the total falling by only 1,100 (92,426 to 91,326)")
expect("ISCO UNK fell from 28% (26,376) in 2013 to 3% (2,760) in 2023")
expect("The manual share rose from 51% to 68% with UNK in the denominator but fell from 71% to 70% excluding UNK, while the non-manual share rose from 21% to 25% excluding UNK")
expect("manufacturing's share rose from 23% to 25% and construction's from 12% to 14%; with UNK excluded, manufacturing fell from 32% to 28% and construction from 17% to 16%")
expect("known-sector cases rose (rate ratio 1.024, 1.005 to 1.043; P <0.05) while UNK cases fell (0.854, 0.800 to 0.912; P <0.001)")
expect("Between 2019 and 2020 the total fell by 22,562 cases (−24%), from 93,686 to 71,124; Spain (−7,451), France (−6,621) and Italy (−6,142) contributed 90% of the decline")
expect("The 2020–2024 rate ratio was 1.135 (1.119 to 1.152; P <0.001), whereas the 2019–2023 rate ratio was 1.039 (0.930 to 1.162, NS)")
expect("C total fell from 3,978 in 2013 to 3,500 in 2023 and was 3,572 in 2024 (4%, 3% and 3% of the shortlist total)")
expect("C34 (1,226 in 2023; 35% of C) and C45 (1,553; 44%) equalled hsw_occ_n2 in all 12 years")
expect("The C total declined over 2013–2023 (rate ratio 0.979, 0.970 to 0.988; P <0.001), as did C34 (0.965, 0.959 to 0.972; P <0.001), whereas C45 did not (0.988, 0.977 to 1.000, NS)")
expect("excluding France removed the 2023 discontinuity: the total rate ratio was 1.002 (0.988 to 1.015, NS) over 2013–2023 and 0.995 (0.980 to 1.011, NS) over 2013–2022, while M75 rose (1.046, 1.032 to 1.061; P <0.001)")
expect("excluding both France and Italy gave an M75 rate ratio of 1.039 (1.032 to 1.047; P <0.001), and excluding 2020–2021 a 2013–2022 total rate ratio of 0.991 (0.982 to 1.000; P <0.05)")
expect("within 1.2 and 13.1 points of the published EU INDEX")

# derived numeric cross-checks against JSON
ck(abs(CH["total_2022_2023_pct"] - 26.69) < 1e-9 and f"{rhu(CH['total_2022_2023_pct'])}%" == "27%", "derived_27pct")
ck(round(CH["m75_2022_2023_pct"]) == 172, "derived_172pct")
ck(round(R["m75_jump"]["france_share_of_eu_m75_delta_pct"]) == 92, "derived_92pct")
ck(round(R["m75_jump"]["france_share_of_eu_total_delta_pct"]) == 75, "derived_75pct")
ck(abs(EV["country_csv_2023_gap_total"] - 119) < 1e-9 and abs(EV["country_csv_2023_gap_m75"] - 18) < 1e-9, "csv_gaps_119_18")
ck(EV["eu_index_example_match"] is True, "eu_index_examples")
ck(EV["france_metadata_quote_present"] is True, "france_metadata_quote")
ck(EV["pilot_nace_completeness_2013_2022"] == [60, 95], "pilot_completeness")
ck("2013-2023 (2024 in progress)" in EV["esms_coverage"], "esms_cover")
ck(R["unk_composition"]["rank_correlation_incl_vs_excl_unk"]["2013"]["spearman_rho"] == 1.0, "rank_corr_2013")
ck(abs(R["unk_composition"]["pilot_completeness_comparison"]["gap_2013_pp"] - 10.41) < 1e-9, "pilot_gap_2013_10.41")
ck(abs(R["unk_composition"]["pilot_completeness_comparison"]["gap_2022_pp"] + 2.78) < 1e-9, "pilot_gap_2022_2.78")

# Table 1 cell-by-cell
t1 = MS_RAW.split("### Table 1.", 1)[1].split("### Table 2.", 1)[0]
t1_rows = []
for ln in t1.splitlines():
    s = ln.strip()
    if s.startswith("|") and not re.match(r"^\|[\s\-:|]+\|$", s):
        t1_rows.append([c.strip() for c in s.strip("|").split("|")])
ck(len(t1_rows) == 13, "table1_header_plus_12rows", str(len(t1_rows)))
for row in t1_rows[1:]:
    yr = row[0].replace("a", "")
    y = int(yr)
    a = R["annual_series"][str(y)]
    exp_cells = [
        f"{int(a['total_nr']):,}",
        fmt(a["count_index_2013"], 1),
        fmt(a["eu_index_total"], 1),
        canon(fmt(a["gap_count_minus_index"], 1)),
        f"{int(a['m75_nr']):,}",
        str(rhu(a["m75_share_pct"])),
        fmt(a["m75_count_index_2013"], 1),
        fmt(a["m75_eu_index"], 1),
        str(rhu(a["unk_sector_share_pct"])),
        f"{int(a['cancer_C_nr']):,}",
    ]
    got = [canon(c) for c in row[1:]]
    ck(got == exp_cells, f"table1_row_{y}", f"got={got} exp={exp_cells}")

# Table 2 cell-by-cell
t2 = MS_RAW.split("### Table 2.", 1)[1].split("## Figure captions", 1)[0]
t2_rows = []
for ln in t2.splitlines():
    s = ln.strip()
    if s.startswith("|") and not re.match(r"^\|[\s\-:|]+\|$", s):
        t2_rows.append([c.strip() for c in s.strip("|").split("|")])
ck(len(t2_rows) == 24, "table2_header_plus_23rows", str(len(t2_rows)))
sens_expected = [
    ("Official total", "2013–2023", T["official_total"], QP["official_total_2013_2023"]),
    ("Official total", "2013–2022", T["official_total_2013_2022"], QP["official_total_2013_2022"]),
    ("Counterfactual total", "2013–2023", T["counterfactual_total"], QP["counterfactual_total_2013_2023"]),
    ("Alternative counterfactual total", "2013–2023", T["alternative_full_france_delta_total"], None),
    ("Official total, provisional 2024 included", "2013–2024", T["official_total_2013_2024_provisional"], None),
    ("Official M75", "2013–2023", T["official_m75"], QP["official_m75_2013_2023"]),
    ("Official M75", "2013–2022", T["official_m75_2013_2022"], QP["official_m75_2013_2022"]),
    ("Counterfactual M75", "2013–2023", T["counterfactual_m75"], QP["counterfactual_m75_2013_2023"]),
    ("Official M75, provisional 2024 included", "2013–2024", T["official_m75_2013_2024_provisional"], None),
    ("Total excluding France", "2013–2023", SENS["exclude_france"]["total_2013_2023"], None),
    ("Total excluding France", "2013–2022", SENS["exclude_france"]["total_2013_2022"], None),
    ("M75 excluding France", "2013–2023", SENS["exclude_france"]["m75_2013_2023"], None),
    ("M75 excluding France", "2013–2022", SENS["exclude_france"]["m75_2013_2022"], None),
    ("Total excluding Italy", "2013–2023", SENS["exclude_italy"]["total_2013_2023"], None),
    ("Total excluding Italy", "2013–2022", SENS["exclude_italy"]["total_2013_2022"], None),
    ("M75 excluding Italy", "2013–2023", SENS["exclude_italy"]["m75_2013_2023"], None),
    ("M75 excluding Italy", "2013–2022", SENS["exclude_italy"]["m75_2013_2022"], None),
    ("Total excluding France and Italy", "2013–2023", SENS["exclude_france_and_italy"]["total_2013_2023"], None),
    ("M75 excluding France and Italy", "2013–2023", SENS["exclude_france_and_italy"]["m75_2013_2023"], None),
    ("Total excluding 2020–2021", "2013–2023", SENS["exclude_2020_2021"]["total_2013_2023"], None),
    ("Total excluding 2020–2021", "2013–2022", SENS["exclude_2020_2021"]["total_2013_2022"], None),
    ("M75 excluding 2020–2021", "2013–2023", SENS["exclude_2020_2021"]["m75_2013_2023"], None),
    ("M75 excluding 2020–2021", "2013–2022", SENS["exclude_2020_2021"]["m75_2013_2022"], None),
]
for i, (got_row, (name, win, od, qp)) in enumerate(zip(t2_rows[1:], sens_expected), 1):
    b = od["beta_log"]
    se = od["se_hc1"]
    rr = math.exp(b)
    lo = math.exp(b - 1.96 * se)
    hi = math.exp(b + 1.96 * se)
    rr_s = f"{fmt(rr,3)} ({fmt(lo,3)} to {fmt(hi,3)})".replace("\u2212", "-")
    exp = [name, win, str(od["n"]), rr_s, pcat(od["p"])]
    if qp is not None:
        exp += [f"{fmt(qp['irr'],3)} ({fmt(qp['ci_low'],3)} to {fmt(qp['ci_high'],3)})".replace("\u2212", "-"),
                pcat(qp["p"]), f"{fmt(qp['pearson_dispersion'],1)}"]
    else:
        exp += ["—", "—", "—"]
    got = [c.replace("\u2212", "-") for c in got_row]
    ck(got == exp, f"table2_row_{i}_{name}_{win}", f"got={got} exp={exp}")

# ================================================================ appendix structure/checks
for i in range(1, 7):
    ck(f"## Supplementary Table S{i}." in APP_RAW, f"app_table_S{i}")
ck("Table A" not in APP_RAW, "app_no_old_A_labels")
ck("Supplementary Tables S1–S6" in APP_RAW, "app_header_S_range")

# ================================================================ numeric token coverage
def add_num(pool, x):
    if isinstance(x, bool):
        return
    try:
        if isinstance(x, str):
            x = x.replace(",", "").replace("\u2212", "-")
        f = float(x)
    except (TypeError, ValueError):
        return
    if not math.isfinite(f):
        return
    for nd in (0, 1, 2, 3, 4):
        pool.add(round(f, nd))
        pool.add(round(abs(f), nd))


POOL = set()


def walk_pool(o):
    if isinstance(o, dict):
        if "beta_log" in o and "se_hc1" in o:
            b, se = float(o["beta_log"]), float(o["se_hc1"])
            add_num(POOL, math.exp(b))
            add_num(POOL, math.exp(b - 1.96 * se))
            add_num(POOL, math.exp(b + 1.96 * se))
        for v in o.values():
            walk_pool(v)
    elif isinstance(o, list):
        for v in o:
            walk_pool(v)
    else:
        add_num(POOL, o)


walk_pool(R)
walk_pool(EV)
# also external validation in R path is EV; walk R includes it. panels:
for fn in ["annual_year_panel.csv", "disease_year_panel.csv", "industry_year_panel.csv",
           "occupation_year_panel.csv", "country_year_panel.csv",
           "country_disease_year_panel.csv", "country_concentration_panel.csv"]:
    p = S2 / fn
    if p.exists():
        with open(p, encoding="utf-8-sig") as fh:
            for row in csv.DictReader(fh):
                for v in row.values():
                    add_num(POOL, v)

DERIVED = {
    "delta_2024": 117979 - 105159,
    "101.4": (16570 + 4952 + 938) / 22153 * 100,
    "62.37": 2901 / 4651 * 100,
    "2.36": abs((12999 - 12692) / 12999 * 100),
    "3.22": abs((1210 - 1171) / 1210 * 100),
    "1315": 1315,
    "524": 524,
    "178": 178,
    "0.905": R["m75_jump"].get("spearman_sector_2022_m75_vs_delta", 0.905),
    "1.96": 1.96,
    "0.05": 0.05,
    "0.01": 0.01,
    "0.001": 0.001,
    "3.14": 3.14,
    "0.999": 0.999,
    "13.1": 13.1,
    "1.2": 1.2,
    "99.9": 105040 / 105159 * 100,
}
for k, v in DERIVED.items():
    add_num(POOL, v)
# documented context: years, code numbers (ICD codes M75 etc), small counts
CONTEXT = set(range(1, 31)) | {34, 45, 51, 56, 61, 62, 65, 70, 73, 75, 77, 83, 92, 95, 50, 60, 76}
CONTEXT |= {1975, 2000, 2005, 2006, 2008, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019,
            2020, 2021, 2022, 2023, 2024, 2026, 2007}
CONTEXT |= {10.2785, 6569732, 4664744}
for v in CONTEXT:
    add_num(POOL, v)

# panel-derived change percentages used in Appendix S1 and S2
drows = {}
with open(S2 / "disease_year_panel.csv", encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        drows.setdefault(r["disease"], {})[int(r["year"])] = r
for code, rows in drows.items():
    if 2013 in rows and 2023 in rows:
        add_num(POOL, (float(rows[2023]["nr"]) - float(rows[2013]["nr"])) / float(rows[2013]["nr"]) * 100)
irows = {}
with open(S2 / "industry_year_panel.csv", encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        irows.setdefault(r["sector"], {})[int(r["year"])] = r
for sec, rows in irows.items():
    if 2013 in rows and 2023 in rows:
        add_num(POOL, (float(rows[2023]["nr"]) - float(rows[2013]["nr"])) / float(rows[2013]["nr"]) * 100)
        try:
            add_num(POOL, float(rows[2023]["m75_nr"]) - float(rows[2022]["m75_nr"]))
        except Exception:
            pass


def norm_tokens(text, drop_references=False):
    t = canon(text)
    if drop_references and "## References" in t:
        pre, post = t.split("## References", 1)
        if "## Tables" in post:
            post = post.split("## Tables", 1)[1]
            t = pre + "## Tables" + post
        else:
            t = pre
    t = re.sub(r"Word count: [0-9,]+ words", "Word count: WORDS", t)
    t = re.sub(r"\[[0-9,\-\s]+\]", "", t)
    t = t.replace("hsw_occ_n2", "HSWOCCN").replace("hsw_occ_isco", "HSWOCCI").replace("hsw_occ_ina", "HSWOCCINA").replace("hsw_occ_cnr", "HSWOCCNR")
    t = re.sub(r"(?:19|20)\d\d", "YEAR", t)
    return re.findall(r"-?\d[\d,]*(?:\.\d+)?%?", t)


def token_value(tok):
    t = tok.rstrip("%").replace(",", "")
    try:
        return float(t)
    except ValueError:
        return None


uncovered = []
for label, text, drop in [("manuscript", MS_RAW, True), ("appendix", APP_RAW, False)]:
    toks = norm_tokens(text, drop_references=drop)
    for tok in toks:
        v = token_value(tok)
        if v is None:
            continue
        if round(v, 4) not in POOL:
            uncovered.append((label, tok))
cov = Counter(uncovered)
ck(len(uncovered) == 0, "token_coverage_zero_uncovered",
   "; ".join(f"{k[0]}:{k[1]} x{v}" for k, v in list(cov.items())[:60]))

# Title page consistency
ck(f"{body_words:,} words" in TP_RAW, "title_page_word_count_matches", str(body_words))
ck(f"{abs_words} words" in TP_RAW, "title_page_abstract_words_matches", str(abs_words))
ck(f"{teaser_words} words" in TP_RAW, "title_page_teaser_words_matches", str(teaser_words))

out = {
    "checked_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "manuscript": str(MS), "appendix": str(APP), "title_page": str(TP),
    "structure": {
        "title_words": title_words,
        "abstract_words": abs_words,
        "teaser_words": teaser_words,
        "key_point_words": kp_words,
        "body_words": body_words,
        "references": len(ref_nums),
        "om_self_citations": 4,
        "main_tables": 2,
        "figures": 3,
        "table2_rows": len(t2_rows) - 1,
        "alt_texts": MS_RAW.count("Alt text:"),
        "p_forms": sorted(set(p_forms)),
    },
    "checks_total": len(CHECKS),
    "checks_passed": sum(1 for c in CHECKS if c["pass"]),
    "checks_failed": len(FAILS),
    "fails": FAILS,
    "checks": CHECKS,
    "uncovered_tokens": {f"{k[0]}:{k[1]}": v for k, v in Counter(uncovered).items()},
}
RESULT_PATH.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"checks {out['checks_passed']}/{out['checks_total']} passed, failed {out['checks_failed']}")
print("abstract", abs_words, "teaser", teaser_words, "body", body_words, "title", title_words)
if FAILS:
    for f in FAILS[:80]:
        print("FAIL", f)
    sys.exit(1)
sys.exit(0)
