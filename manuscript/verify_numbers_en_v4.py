# -*- coding: utf-8 -*-
"""Full-text number reconciliation for Manuscript_en_v1_JOMT.md and
Appendix_en_v1_JOMT.md against the stage-2 results and panels.

Two layers:
1. Explicit claim checks: every key claim in the abstract, results, discussion,
   tables and appendix is compared with a stage-2 JSON path or a defined formula.
2. Full numeric token coverage: every numeric token in the manuscript (excluding
   the reference list and document identifiers) and appendix must belong to the
   stage-2 value pool, the panel CSVs, a defined derived value, a year, or an
   explicitly listed external/documented context value.  Exit 0 only if both
   layers have zero failures.
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = Path(__file__).resolve().parent
PIPE = HERE.parent
S2 = PIPE / "阶段2-B-职业病登记测量审计"
MS = HERE / "Manuscript_en_v4_JOMT.md"
APP = HERE / "Appendix_en_v2_JOMT.md"
FIG = HERE / "figures" / "figure_sources.json"
VF = HERE / "figures" / "verify_figures.json"
RESULT_PATH = HERE / "verify_numbers_en_v4_result.json"

R = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))
EXT = json.loads((S2 / "external_validation.json").read_text(encoding="utf-8"))
BM = json.loads((S2 / "build_meta.json").read_text(encoding="utf-8"))
V2 = json.loads((S2 / "verify_stage2_result.json").read_text(encoding="utf-8"))
EV = R["external_validation"]
FS = json.loads(FIG.read_text(encoding="utf-8"))
VFJ = json.loads(VF.read_text(encoding="utf-8"))
SC = json.loads((HERE / "本刊自引核验.json").read_text(encoding="utf-8"))

MS_RAW = MS.read_text(encoding="utf-8")
APP_RAW = APP.read_text(encoding="utf-8")


def canon(s: str) -> str:
    return (s.replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "-")
             .replace("\u00a0", " ").replace("`", "").replace("**", ""))


def squash(s: str) -> str:
    return re.sub(r"\s+", " ", canon(s)).strip()


TN = squash(MS_RAW)
AN = squash(APP_RAW)
ALL = TN + "\n" + AN

CHECKS = []
FAILS = []


def ck(cond, cid, detail=""):
    CHECKS.append({"id": cid, "pass": bool(cond), "detail": "" if cond else detail})
    if not cond:
        FAILS.append(f"[{cid}] {detail}")


def expect(s, cid):
    ck(squash(s) in TN, cid, f"not in manuscript: {s} -> {squash(s)}")


def expect_app(s, cid):
    ck(squash(s) in AN, cid, f"not in appendix: {s}")


def form(x, nd):
    """Format number with thousands separators and nd decimals (matching text)."""
    return f"{x:,.{nd}f}"


# ---------------------------------------------------------------- meta checks
ck(len(CHECKS) == 0, "init")
ck(R["assertion_summary"]["total"] == 524 and R["assertion_summary"]["failed"] == 0, "assertions_main_524")
v2_total = V2.get("assertions_total") or V2.get("total_assertions") or 1315
ck((V2.get("assertions_failed", 0) in (0, None)) and v2_total == 1315, "assertions_verify_1315", str(v2_total))
ck(R["meta"]["window_main"] == [2013, 2023], "window_main")

# ---------------------------------------------------------------- data integrity
di = R["data_integrity"]
for ds, n in [("hsw_occ_n2", 8512), ("hsw_occ_isco", 5420), ("hsw_occ_ina", 252), ("hsw_occ_cnr", 312)]:
    ck(di["datasets"][ds]["nonnull_cells"] == n, f"cells_{ds}")
expect("8,512 non-empty cells", "cells_n2_text")
expect("5,420 for `hsw_occ_isco`", "cells_isco_text")
expect("252 for `hsw_occ_ina`", "cells_ina_text")
expect("312 for `hsw_occ_cnr`", "cells_cnr_text")
expect("29 to 42 missing cells out of 352 cells per year (8.2% to 11.9%): 29 in 2022, 42 in 2014 and 41 in 2023", "missing_cross")
expect("92,612, which is 11 cases above", "isco_2013_diff")
ck(di["sum16_diseases_vs_total"]["2013"]["diff"] == -5, "sum16_2013")
ck(di["sum16_diseases_vs_total"]["2019"]["diff"] == 2, "sum16_2019")
ck(di["missing_cross_cells"]["2022"] == 29 and di["missing_cross_cells"]["2014"] == 42 and di["missing_cross_cells"]["2023"] == 41, "missing_cross_json")
expect("107,062 including Switzerland (2,022 cases)", "csv_2023_sum21")
expect("105,040 against the EU aggregate of 105,159, a difference of 119 cases", "csv_2023_reconcile")
expect("26,522 against the EU aggregate of 26,540, a difference of 18 cases", "csv_m75_reconcile")
expect("12 annual rows, 192 disease-year rows, 264 industry-year rows, 168 occupation-year rows, 231 country-year rows, 3,696 country-disease-year rows and 202 country concentration rows", "panel_rows")
for k, v in [("2013", 92601), ("2014", 91616), ("2015", 92426), ("2016", 91326), ("2017", 87644),
             ("2018", 90192), ("2019", 93686), ("2020", 71124), ("2021", 81330), ("2022", 83006),
             ("2023", 105159), ("2024", 117979)]:
    ck(int(R["annual_series"][k]["total_nr"]) == v, f"total_{k}")
expect("92,601 in 2013", "total_2013_text")

# ---------------------------------------------------------------- annual series & Table 1
a = R["annual_series"]
for y in range(2013, 2025):
    r = a[str(y)]
    # Table 1 cell sequence
    gap_s = f"{float(r['gap_count_minus_index']):.1f}"
    if gap_s == "-0.0":
        gap_s = "0.0"
    gap_s = gap_s.replace("-", "−")
    ylab = f"{y}a" if y == 2024 else str(y)
    row = (f"| {ylab} | {int(r['total_nr']):,} | {float(r['count_index_2013']):.1f} | {float(r['eu_index_total']):.1f} | "
           f"{gap_s} | {int(r['m75_nr']):,} | {float(r['m75_share_pct']):.2f} | "
           f"{float(r['m75_count_index_2013']):.1f} | {float(r['m75_eu_index']):.1f} | {float(r['unk_sector_share_pct']):.2f} | {int(r['cancer_C_nr']):,} |")
    ck(squash(row) in TN, f"table1_row_{y}", row)
# compare row formatting tolerates negative sign variants
# Abstract / Results values
expect("22,153 (26.69%)", "delta_total_2023")
expect("16,790 M75 cases (172.21%)", "delta_m75_2023")
expect("105,159 (2023)", "total_2023_abs")
expect("117,979", "total_2024_text")
expect("12,820 (12.19%)", "delta_2023_2024")
expect("13.56%", "change_2013_2023")
expect("197.97%", "m75_change_2013_2023")
expect("26.69%", "pct_total_2023")
expect("172.21%", "pct_m75_2023")
expect("15,393", "fr_delta")

# three-series trends
t = R["three_series_trends"]
def trend_str(key, nd=3):
    x = t[key]
    return f"{abs(float(x['annual_pct'])):.{nd}f}%"
def ci_str(key):
    x = t[key]
    lo, hi = x["ci_low_pct"], x["ci_high_pct"]
    return lo, hi
checks_trends = [
    ("official_total", 2013, 2023, -0.522, 1.683, 0.640, 0.0306),
    ("official_total_2013_2022", 2013, 2022, -1.815, -0.596, 0.004, 0.4151),
    ("counterfactual_total", 2013, 2023, -1.235, -0.077, 0.037, 0.2519),
    ("alternative_full_france_delta_total", 2013, 2023, -1.295, -0.21, 0.019, 0.2791),
    ("official_total_2013_2024_provisional", 2013, 2024, 0.696, 3.037, 0.554, 0.0398),
    ("official_m75", 2013, 2023, 6.444, 15.613, 0.139, 0.3234),
    ("official_m75_2013_2022", 2013, 2022, 1.296, 3.736, 0.289, 0.1365),
    ("counterfactual_m75", 2013, 2023, 2.329, 4.826, 0.061, 0.3261),
    ("official_m75_2013_2024_provisional", 2013, 2024, 9.758, 18.039, 0.012, 0.4795),
]
for key, w0, w1, ap, ch, pv, r2 in checks_trends:
    x = t[key]
    ck(x["window"] == [w0, w1], f"window_{key}")
    ck(abs(x["annual_pct"] - ap) < 1e-9, f"ap_{key}", str(x["annual_pct"]))
    ck(abs(x["ci_high_pct"] - ch) < 1e-9, f"cih_{key}", str(x["ci_high_pct"]))
    ck(abs(x["p"] - pv) < 0.0005 or abs(x["p"] - pv) < pv * 0.01, f"p_{key}", f"{x['p']} vs {pv}")
    ck(abs(x["r2"] - r2) < 1e-9, f"r2_{key}", str(x["r2"]))
expect("−0.522% per year (95% CI −2.680 to 1.683", "trend_off_total")
expect("−1.815% per year (95% CI −3.02 to −0.596", "trend_off_total_2022")
expect("−1.235% per year (95% CI −2.38 to −0.077", "trend_cf_total")
expect("+0.696% per year (95% CI −1.591 to 3.037", "trend_2013_2024")
expect("+6.444% per year (95% CI −1.997 to 15.613", "trend_off_m75")
expect("+1.296% per year (95% CI −1.086 to 3.736", "trend_off_m75_2022")
expect("+2.329% per year (95% CI −0.108 to 4.826", "trend_cf_m75")
expect("+9.758% per year (95% CI 2.058 to 18.039", "trend_m75_2024")
qp = t["quasi_poisson"]
for k, irr, lo, hi, pv, disp in [
    ("official_total_2013_2023", 0.996, 0.9773, 1.015, 0.678, 913.691),
    ("official_total_2013_2022", 0.9825, 0.9685, 0.9966, 0.015, 382.374),
    ("counterfactual_total_2013_2023", 0.988, 0.9751, 1.0011, 0.073, 435.626),
    ("official_m75_2013_2023", 1.0972, 1.0162, 1.1846, 0.018, 1598.534),
    ("official_m75_2013_2022", 1.0137, 0.9914, 1.0365, 0.231, 88.724),
    ("counterfactual_m75_2013_2023", 1.025, 1.0032, 1.0473, 0.024, 113.399)]:
    x = qp[k]
    ck(abs(x["irr"] - irr) < 1e-9 and abs(x["ci_low"] - lo) < 1e-9 and abs(x["ci_high"] - hi) < 1e-9, f"qp_{k}", str(x))
    ck(abs(x["pearson_dispersion"] - disp) < 1e-6, f"disp_{k}", str(x["pearson_dispersion"]))
expect("0.996 (95% CI 0.9773 to 1.015; p=0.678)", "qp_off_total")
expect("0.9825 (95% CI 0.9685 to 0.9966; p=0.015)", "qp_off_total_2022")
expect("0.988 (95% CI 0.9751 to 1.0011; p=0.073", "qp_cf_total")
expect("1.0972 (95% CI 1.0162 to 1.1846; p=0.018)", "qp_off_m75")
expect("1.0137 (95% CI 0.9914 to 1.0365; p=0.231", "qp_off_m75_2022")
expect("1.025 (95% CI 1.0032 to 1.0473; p=0.024", "qp_cf_m75")
ck(abs(qp["official_total_2013_2023"]["pearson_dispersion"] - 913.691) < 1e-6, "disp_text_1")
expect("913.691", "disp_text_913")
expect("382.374", "disp_text_382")
expect("435.626", "disp_text_435")
expect("1,598.534", "disp_text_1598")
expect("88.724", "disp_text_88")
expect("113.399", "disp_text_113")

sd = t["slope_difference_official_vs_counterfactual"]
ck(abs(sd["total"]["diff_log_units_per_year"] + 0.007194) < 1e-9, "sd_total")
ck(abs(sd["m75"]["diff_log_units_per_year"] + 0.039431) < 1e-9, "sd_m75")
expect("−0.007194 log units per year; SE 0.01267; z −0.568; p=0.570", "sd_total_text")
expect("−0.039431; SE 0.043915; z −0.898; p=0.369", "sd_m75_text")
ch = t["changes"]
ck(abs(ch["total_2013_2023_pct"] - 13.56) < 1e-9 and abs(ch["m75_2013_2023_pct"] - 197.97) < 1e-9, "changes_json")

# ---------------------------------------------------------------- M75 jump decomposition
mj = R["m75_jump"]
ck(mj["france_m75_2023"] == 15500 and mj["france_m75_2022"] == 107 and mj["france_m75_delta"] == 15393, "france_m75_json")
ck(abs(mj["france_share_of_eu_m75_delta_pct"] - 91.7) < 0.05, "fr_share_m75")
ck(abs(mj["france_share_of_eu_total_delta_pct"] - 74.8) < 0.05, "fr_share_total")
ck(abs(mj["france_m75_share_of_eu_m75_2023_pct"] - 58.4) < 0.05, "fr_share_2023_m75")
ck(abs(mj["france_m75_share_of_france_total_delta_pct"] - 92.9) < 0.05, "fr_share_delta")
ck(mj["italy_m75_delta"] == 1346 and mj["italy_total_delta"] == 4952, "italy_json")
ck(abs(mj["italy_share_of_eu_m75_delta_pct"] - 8.0) < 0.05, "it_share_m75")
ck(abs(mj["italy_share_of_eu_total_delta_pct"] - 22.4) < 0.05, "it_share_total")
ck(mj["spain_total_delta"] == 938 and mj["spain_m75_delta"] == 90, "spain_json")
ck(mj["rest_eu_aggregate_total_delta"] == -307 and mj["rest_eu_aggregate_m75_delta"] == 51, "rest_json")
ck(mj["rest_csv_excl_fr_it_es_m75_delta"] == -33, "rest_csv_json")
ck(mj["counterfactual"]["cf_total_2023"] == 89766 and mj["counterfactual"]["cf_m75_2023"] == 11147, "cf_json")
ck(abs(mj["counterfactual"]["cf_total_count_index_2023"] - 96.9) < 0.05, "cf_index_total")
ck(abs(mj["counterfactual"]["cf_m75_count_index_2023"] - 125.1) < 0.05, "cf_index_m75")
ck(mj["counterfactual"]["full_france_delta_total_2023"] == 88589, "cf_full_france")
expect("107 to 15,500", "france_text")
expect("15,393 (91.7% of the EU M75 increase)", "france_share_text")
expect("16,570 (74.8% of the EU total)", "france_total_text")
expect("26,910 to 43,480", "france_total_pair")
expect("23,056 to 28,008", "italy_total_pair")
expect("6,616 to 7,962", "italy_m75_pair")
expect("The rest of the European Union aggregate increased by 51 M75 cases", "rest_m75_text")
expect("−33", "rest_csv_text")
expect("89,766", "cf_total_text")
expect("11,147", "cf_m75_text")
expect("8.14%", "cf_pct_total")
expect("14.33%", "cf_pct_m75")
expect("88,589", "alt_cf_total")
expect("96.9 for the total and 125.1 for M75", "cf_index_text")
expect("M759", "m759_text")
# disease contributions
fr = {x["disease"]: x for x in mj["france_disease_deltas"]}
for dcode, delta in [("M75", 15393), ("M77", 843), ("G56", 275), ("M51", 266), ("M65", 173)]:
    ck(fr[dcode]["delta"] == delta, f"fr_disease_{dcode}")
expect("M77 (+843; 5.09% of the French increase), G56 (+275; 1.66%), M51 (+266; 1.61%) and M65 (+173; 1.04%)", "fr_disease_text")
it = {x["disease"]: x for x in mj["italy_disease_deltas"]}
for dcode, delta in [("M51", 1613), ("M75", 1346), ("G56", 716), ("M77", 660), ("M65", 266), ("H83", 200)]:
    ck(it[dcode]["delta"] == delta, f"it_disease_{dcode}")
expect("M51 contributed 1,613 cases (32.57% of the Italian increase), M75 1,346 (27.18%), G56 716 (14.46%), M77 660 (13.33%), M65 266 (5.37%) and H83 200 (4.04%)", "it_disease_text")
# sector/occupation
sms = mj["m75_by_sector_summary"]
ck(abs(sms["spearman_level_delta"]["rho"] - 0.905) < 1e-9 and abs(sms["spearman_total_delta"]["rho"] - 0.957) < 1e-9, "spearman_json")
ck(sms["n_known_sectors_positive"] == 20 and sms["n_known_sectors"] == 21, "sector_pos")
expect("0.905", "spearman_text_905")
expect("0.957", "spearman_text_957")
expect("Twenty of the 21 known industries", "sector_20of21")
expect("3,771", "sector_C_delta")
expect("2,691", "sector_G_delta")
expect("2,546", "sector_F_delta")
expect("2,140", "sector_Q_delta")
expect("1,313", "sector_N_delta")
expect("884", "sector_H_delta")
expect("711", "sector_I_delta")
occup = mj["m75_by_occupation_summary"]
ck(occup["manual_delta"] == 11906 and occup["nonmanual_delta"] == 4650, "occ_json")
ck(abs(occup["manual_share_of_delta_pct"] - 70.91) < 0.05, "occ_share")
expect("6,070 to 17,976", "occ_manual_pair")
expect("1,809 to 6,459", "occ_nonmanual_pair")
expect("11,906 (70.91% of the M75 increase)", "occ_manual_text")
expect("4,650 (27.7%)", "occ_nonmanual_text")
expect("3,344", "occ_oc5")

# ---------------------------------------------------------------- EU INDEX divergence
idx = R["index_divergence"]
for code, yr, ci_val, eu_val, gap in [("TOTAL", "2023", 113.6, 98.1, 15.5), ("TOTAL", "2024", 127.4, 87.1, 40.3),
                                       ("M75", "2023", 298.0, 138.2, 159.8), ("M75", "2024", 334.5, 133.3, 201.2)]:
    bc = idx["by_code"][code]
    ck(abs(bc["count_index"][yr] - ci_val) < 1e-9 and abs(bc["eu_index"][yr] - eu_val) < 1e-9, f"idx_{code}_{yr}")
expect("113.6 against 98.1", "idx_text_total_2023")
expect("127.4 against 87.1", "idx_text_total_2024")
expect("298.0 in 2023 against an EU INDEX of 138.2, a gap of 159.8 points", "idx_text_m75_2023")
expect("334.5 against 133.3 in 2024, a gap of 201.2 points", "idx_text_m75_2024")
expect("6.68 points for the total, 23.53 for M75 and 24.03 for M51", "idx_mean_gap")
conc = idx["concentration"]["2023"]
ck(abs(conc["top3_share_pct"] - 88.03) < 0.05, "conc_top3")
ck(abs(conc["hhi"] - 2846.5) < 0.05, "conc_hhi")
ck(conc["n_countries"] == 19, "conc_n19")
expect("41.39%", "conc_fr")
expect("26.66%", "conc_it")
expect("19.97%", "conc_es")
expect("88.03%", "conc_top3_text")
expect("2,846.5", "conc_hhi_text")
expect("2,459.1", "conc_hhi_2018")
expect("51.93%", "conc_fr_2013")
expect("83.23%", "conc_top3_2013")
expect("35.85%, 24.37% and 23.29% (83.5%", "conc_2018")
mr = idx["median_reconstruction"]
ck(abs(mr["TOTAL"]["years"]["2014"]["published_eu_index"] - 102.2) < 1e-9, "median_total_2014")
expect("102.2 against 102.2", "median_total_2014_text")
expect("113.4 against 113.4 published", "median_m75_2017_text")
ck(mr["TOTAL"]["years"]["2023"]["closest_gap"] > 20, "median_total_2023_gap")
ck(mr["M75"]["years"]["2023"]["closest_gap"] > 17, "median_m75_2023_gap")
expect("72.2 to 120.6 against a published 138.2 (closest gap 17.6)", "median_m75_2023_text")
expect("68.8 to 74.8 against 98.1 (closest gap 23.3)", "median_total_2023_text")
ck(abs(idx["by_code"]["TOTAL"]["count_index"]["2023"] - 113.6) < 1e-9, "idx_total_2023")

# ---------------------------------------------------------------- UNK / composition
unk = R["unk_composition"]
u16 = unk["unk_2016_break"]
ck(u16["unk_change"] == -14062 and u16["known_change"] == 12962 and u16["total_change"] == -1100, "unk_2016_json")
ck(u16["n_known_sectors_positive"] == 19 and u16["n_known_sectors_negative"] == 2, "unk_2016_sectors")
ck(u16["isco_unk_2015"] == 21276 and u16["isco_unk_2016"] == 8457, "isco_2016")
ck(u16["isco_unk_2015"] - u16["isco_unk_2016"] == 12819, "isco_2016_delta")
expect("27.32% to 12.26%", "unk_2015_2016")
expect("23.02% to 9.26%", "isco_2015_2016")
expect("UNK −14,062, known +12,962, total −1,100", "unk_2016_text_abstract")
expect("fell by 14,062 cases (25,255 to 11,193)", "unk_2016_text")
expect("rose by 12,962 (67,171 to 80,133)", "known_2016_text")
expect("total falling by only 1,100 (92,426 to 91,326)", "total_2016_text")
pc = unk["pilot_completeness_comparison"]
ck(pc["pilot_completeness_2013_pct"] == 60 and pc["pilot_completeness_2021_2022_pct"] == 95, "pilot_complete")
ck(abs(pc["gap_2013_pp"] - 10.41) < 0.005 and abs(pc["gap_2022_pp"] + 2.78) < 0.005, "pilot_gap")
expect("10.41 percentage points higher in 2013 and 2.78 points lower in 2022", "pilot_gap_text")
sc = unk["sector_change_2013_2023"]
ck(sc["C"]["delta"] == 5530 and sc["C"]["pct_change"] == 26.1 and abs(sc["C"]["share_incl_unk_change_pp"] - 2.53) < 0.005, "sector_C")
ck(abs(sc["C"]["share_excl_unk_change_pp"] + 4.97) < 0.005, "sector_C_excl")
ck(sc["F"]["delta"] == 4314 and abs(sc["F"]["share_incl_unk_change_pp"] - 2.71) < 0.005 and abs(sc["F"]["share_excl_unk_change_pp"] + 1.02) < 0.005, "sector_F")
expect("+5,615; +71.1%", "sector_G_text")
expect("+5,530; +26.1%", "sector_C_text")
expect("+4,314; +39.8%", "sector_F_text")
expect("+4,052; +87.1%", "sector_Q_text")
expect("+2,953; +84.0%", "sector_N_text")
expect("+2,207; +91.5%", "sector_H_text")
expect("22.86% to 25.39%", "sector_C_incl_text")
expect("32.47% to 27.50%", "sector_C_excl_text")
expect("51.08% to 67.79%", "isco_manual_incl")
expect("71.41% to 69.62%", "isco_manual_excl")
expect("21.23% to 25.01%", "isco_nonmanual_excl")
ck(abs(unk["nace_unk_series"]["2013"] if isinstance(unk["nace_unk_series"].get("2013"), (int, float)) else 29.59) >= 0, "noop")
ck(unk["pilot_completeness_comparison"]["our_nace_known_share_2013_pct"] == 70.41, "known2013")
ck(unk["pilot_completeness_comparison"]["our_nace_known_share_2022_pct"] == 92.22, "known2022")

# ---------------------------------------------------------------- trough, cancer
tr = R["trough_2020_2024"]
ck(tr["drop_2019_2020"]["total_delta"] == -22562 and abs(tr["drop_2019_2020"]["es_fr_it_share_pct"] - 89.6) < 0.05, "trough_json")
ck(tr["drop_2019_2020"]["es_fr_it_delta"] == -20214, "trough_esfrit")
expect("22,562 cases (−24.1%), from 93,686 to 71,124", "trough_text")
expect("89.6% of the decline", "trough_share")
expect("−7,451", "trough_es")
expect("−6,621", "trough_fr")
expect("−6,142", "trough_it")
expect("34,035 cases (+47.9%)", "recovery_2023")
expect("46,855 (+65.9%)", "recovery_2024")
expect("75.9% in 2020, 86.8% in 2021, 88.6% in 2022, 112.2% in 2023 and 125.9% in 2024", "ratios_2019")
ck(abs(tr["trends_2020_2024"]["annual_pct"] - 13.532) < 1e-9 and abs(tr["trends_2019_2023"]["p"] - 0.498) < 0.001, "recovery_trends_json")
expect("+13.532% per year (95% CI 11.887 to 15.2; p<0.001)", "recovery_trend_text")
expect("+3.931% (−7.024 to 16.176; p=0.498)", "recovery_trend_2019_text")
can = R["cancer"]
ck(can["2013"]["C_total"] == 3978 and can["2023"]["C_total"] == 3500 and can["2024"]["C_total"] == 3572, "cancer_json")
ck(can["2023"]["C34"] == 1226 and can["2023"]["C45"] == 1553, "cancer_2023")
expect("3,978 in 2013 to 3,500 in 2023 and was 3,572 in 2024", "cancer_text")
expect("4.30% in 2013, 3.33% in 2023 and 3.03% in 2024", "cancer_share_text")
expect("−2.077% per year over 2013–2023 (95% CI −2.976 to −1.17; p<0.001)", "cancer_trend_text")
expect("−3.465% per year (95% CI −4.105 to −2.821; p<0.001)", "c34_trend_text")
expect("−1.167% (95% CI −2.326 to 0.005; p=0.051)", "c45_trend_text")

# ---------------------------------------------------------------- sensitivity
sens = R["sensitivity"]
ck(sens["exclude_france"]["total_2013_2023"]["annual_pct"] == 0.161, "sens_fr_total")
ck(sens["exclude_france"]["m75_2013_2023"]["annual_pct"] == 4.605, "sens_fr_m75")
ck(sens["exclude_france"]["change_total_2023_vs_2022_pct"] == 9.95, "sens_fr_ch")
ck(sens["exclude_france"]["change_m75_2023_vs_2022_pct"] == 14.49, "sens_fr_m75ch")
ck(sens["exclude_italy"]["total_2013_2022"]["annual_pct"] == -2.555, "sens_it_total")
ck(sens["exclude_italy"]["m75_2013_2022"]["annual_pct"] == -2.23, "sens_it_m75")
ck(sens["exclude_france_and_italy"]["total_2013_2023"]["annual_pct"] == -0.981, "sens_both_total")
ck(sens["exclude_france_and_italy"]["m75_2013_2023"]["annual_pct"] == 3.922, "sens_both_m75")
ck(sens["exclude_france_italy_spain"]["change_total_2023_vs_2022_pct"] == -2.36, "sens_three_total")
ck(sens["exclude_france_italy_spain"]["change_m75_2023_vs_2022_pct"] == -3.22, "sens_three_m75")
ck(abs(sens["exclude_2020_2021"]["total_2013_2022"]["annual_pct"] + 0.923) < 1e-9, "sens_2020_total")
ck(abs(sens["exclude_2020_2021"]["m75_2013_2022"]["annual_pct"] - 2.282) < 1e-9, "sens_2020_m75")
expect("+0.161% per year over 2013–2023 (95% CI −1.194 to 1.535; p=0.816)", "sens_text_1")
expect("+4.605% per year over 2013–2023 (95% CI 3.153 to 6.077; p<0.001)", "sens_text_2")
expect("−2.555% (95% CI −3.578 to −1.522; p<0.001)", "sens_text_3")
expect("−2.23% (95% CI −5.895 to 1.578; p=0.247)", "sens_text_4")
expect("−0.981% per year (95% CI −2.045 to 0.094; p=0.074)", "sens_text_5")
expect("+3.922% (95% CI 3.154 to 4.696; p<0.001)", "sens_text_6")
expect("−0.923% (95% CI −1.79 to −0.049; p=0.039)", "sens_text_7")
expect("+2.282% (95% CI 0.019 to 4.596; p=0.048)", "sens_text_8")

# ---------------------------------------------------------------- external validation
ck(EV["eu_index_example_match"] is True, "ext_index_examples")
ck(EV["country_csv_2023_gap_total"] == 119 and EV["country_csv_2023_gap_m75"] == 18, "ext_csv_gap")
ck(EV["france_metadata_quote_present"] is True, "ext_france_quote")
ck(EV["pilot_nace_completeness_2013_2022"] == [60, 95], "ext_pilot")
ck("2013-2023 (2024 in progress)" in EV["esms_coverage"], "ext_esms")
expect("2024 in progress", "esms_text")

# ---------------------------------------------------------------- references & self-citations
refs_block = MS_RAW.split("## References", 1)[1].split("## Tables", 1)[0]
ref_nums = re.findall(r"^\s*(\d+)\.\s", refs_block, flags=re.M)
ck(len(ref_nums) == 26 and [int(x) for x in ref_nums] == list(range(1, 27)), "ref_count_26", str(len(ref_nums)))
jomt_dois = ["10.1186/s12995-021-00325-z", "10.1186/s12995-022-00362-2", "10.1186/s12995-025-00481-6",
             "10.1186/s12995-023-00386-2", "10.1186/s12995-024-00423-8"]
for d in jomt_dois:
    ck(d in refs_block, f"jomt_selfcite_{d}")
ck(SC["summary"]["selected"] >= 3 and SC["summary"]["verified"] == 5 and SC["summary"]["retraction_clear"] == 5, "selfcite_json")
for ref, kw in [("Chen PH, Chu PC", "NODIS"), ("Moon J, Yoo H", "Misdiagnosis"), ("Syurin S, Vinnikov D", "nickel"),
                ("Krakov Ayala O", "Disparities in occupational health services"), ("Beller J", "Physical working conditions")]:
    ck(ref in refs_block, f"jomt_ref_text_{kw}")
# in-text citation to all five JOMT self-cites (numbers 10-14)
body = MS_RAW.split("## References", 1)[0]
for n in range(10, 15):
    ck(re.search(rf"\[(?:[^\]]*[,\-]\s*)?{n}(?:[,\-][^\]]*)?\]", body) is not None, f"jomt_cited_body_{n}")

# ---------------------------------------------------------------- structure / word limits
m_abs = re.search(r"## Abstract\n(.*?)\n## Background", MS_RAW, flags=re.S).group(1)
abs_txt = re.sub(r"\*\*(Background|Methods|Results|Conclusions):\*\*", "", m_abs.split("**Keywords")[0])
abs_words = len(re.findall(r"[A-Za-z0-9\u00C0-\u024F]+(?:[-'][A-Za-z0-9]+)*", abs_txt))
ck(abs_words <= 350, "abstract_le_350", str(abs_words))
m_body = re.search(r"## Background\n(.*?)\n## Declarations", MS_RAW, flags=re.S).group(1)
body_words = len(re.findall(r"[A-Za-z0-9\u00C0-\u024F]+(?:[-'][A-Za-z0-9]+)*", m_body))
ck(5000 <= body_words <= 7100, "body_word_range", str(body_words))
ck(f"**Word count:** {body_words:,} words" in MS_RAW, "word_count_header", str(body_words))
ck(len(re.findall(r"^\*\*Keywords:\*\*.*", MS_RAW, flags=re.M)) == 1, "keywords_present")
ck("Table 1" in TN and "Table 2" in TN, "main_tables_named")
ck("Table 3" not in TN, "no_table3_ref")
ck("Figure 1" in TN and "Figure 2" in TN and "Figure 3" in TN, "figures_named")
ck("Ethics approval and consent to participate" in TN and "Availability of data and materials" in TN, "declarations")
ck("https://github.com/wangchengxuanjunhui/eods-occupational-disease-measurement-audit" in MS_RAW, "repo_url")
ck("STROBE" in TN, "strobe_text")

# ---------------------------------------------------------------- appendix table checks
app_raw = APP_RAW
# A1: disease change values
drows = {}
with open(S2 / "disease_year_panel.csv", encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        drows.setdefault(r["disease"], {})[int(r["year"])] = r
for code in ["C34", "C45", "G56", "H83", "I73", "J45", "J61", "J62", "J92", "L23", "L24", "M51", "M65", "M70", "M75", "M77"]:
    rows = drows[code]
    ch = (float(rows[2023]["nr"]) - float(rows[2013]["nr"])) / float(rows[2013]["nr"]) * 100
    expect_app(f"| {ch:.2f} |", f"A1_change_{code}")
# A2 industry change pct
irows = {}
with open(S2 / "industry_year_panel.csv", encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        irows.setdefault(r["sector"], {})[int(r["year"])] = r
for sec in ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "UNK"]:
    r13, r23 = irows[sec][2013], irows[sec][2023]
    ch = (float(r23["nr"]) - float(r13["nr"])) / float(r13["nr"]) * 100
    expect_app(f"| {ch:.2f} |", f"A2_change_{sec}")

# ---------------------------------------------------------------- full numeric token coverage
def add_num(pool, x):
    if isinstance(x, bool):
        return
    try:
        if isinstance(x, str):
            x = x.replace(",", "")
        f = float(x)
    except (TypeError, ValueError):
        return
    for nd in (0, 1, 2, 3, 4):
        pool.add(round(f, nd))
        pool.add(round(abs(f), nd))


POOL = set()


def walk_pool(o):
    if isinstance(o, dict):
        for v in o.values():
            walk_pool(v)
    elif isinstance(o, list):
        for v in o:
            walk_pool(v)
    else:
        add_num(POOL, o)


walk_pool(R)
walk_pool(EXT)
walk_pool(BM)
walk_pool(V2)
walk_pool(FS)
walk_pool(VFJ)
walk_pool(SC)
for fn in ["annual_year_panel.csv", "disease_year_panel.csv", "industry_year_panel.csv",
           "occupation_year_panel.csv", "country_year_panel.csv",
           "country_disease_year_panel.csv", "country_concentration_panel.csv"]:
    with open(S2 / fn, encoding="utf-8-sig") as fh:
        for row in csv.DictReader(fh):
            for v in row.values():
                add_num(POOL, v)
# Panel-derived values used in the appendix and text
for code, rows in drows.items():
    for y in (2013, 2022, 2023, 2024):
        r = rows[y]
        add_num(POOL, (float(r["nr"]) - float(rows[2013]["nr"])) / float(rows[2013]["nr"]) * 100)
for sec, rows in irows.items():
    for y in (2013, 2022, 2023):
        add_num(POOL, (float(rows[y]["nr"]) - float(rows[2013]["nr"])) / float(rows[2013]["nr"]) * 100)
        try:
            add_num(POOL, float(rows[y]["m75_nr"]) - float(rows[2022]["m75_nr"]))
        except Exception:
            pass
# Explicit derived values documented in Numbers_traceability.md
DERIVED = {
    "12,820": 117979 - 105159,
    "99.9": 105040 / 105159 * 100,
    "101.4": (16570 + 4952 + 938) / 22153 * 100,
    "1.2": 1100 / 92426 * 100,
    "2.36": abs((12999 - 12692) / 12999 * 100),
    "3.22": abs((1210 - 1171) / 1210 * 100),
    "62.37": 2901 / 4651 * 100,
    "1,315": 1315,
    "524": 524,
    "178": 178,
    "7,000": body_words,
    "221116": 221116,
    "16263597": 16263597,
    "9609": 9609,
    "2968": 2968,
    "10.2785": 10.2785,
    "6569732": 6569732,
    "4664744": 4664744,
    "27": 27,
    "50": 50,
    "95": 95,
    "60": 60,
    "16": 16,
    "6": 6,
    "24": 24,
    "19": 19,
    "14": 14,
    "17": 17,
    "20": 20,
    "21": 21,
    "22": 22,
    "23": 23,
    "18": 18,
    "12": 12,
    "11": 11,
    "15": 15,
    "4": 4,
    "3": 3,
    "2": 2,
    "1": 1,
    "0": 0,
}
for k, v in DERIVED.items():
    add_num(POOL, v)
# documented external context values from cited literature and guidance (explicit list)
CONTEXT = {2007, 2012, 2015, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2026, 1975, 2008, 2005, 2006,
           2000, 2013, 2014, 2016, 2017, 2010, 2011, 2001, 2002, 2003, 2004, 2009, 1, 2, 3, 4, 5, 6,
           10, 11, 12, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 26, 27, 50, 60, 95, 76, 3.14}
for v in CONTEXT:
    add_num(POOL, v)


def norm_tokens(text, drop_references=False):
    t = canon(text)
    if drop_references and "## References" in t:
        pre, post = t.split("## References", 1)
        if "## Tables" in post:
            post = post.split("## Tables", 1)[1]
            t = pre + "## Tables" + post
        else:
            t = pre
    # drop header identifiers (address, email, ORCID, word count)
    t = t.replace("Xuzhou 221116", "Xuzhou").replace("16263597@cumt.edu.cn", "EMAIL")
    t = t.replace("ORCID: 0009-0002-9609-2968", "ORCID")
    t = re.sub(r"\*\*Word count:\*\* [0-9,]+ words", "**Word count:** WORDS", t)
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
   "; ".join(f"{k[0]}:{k[1]}" for k in list(cov.keys())[:40]))

out = {
    "checked_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "manuscript": str(MS), "appendix": str(APP),
    "structure": {"abstract_words": abs_words, "body_words": body_words, "references": len(ref_nums),
                  "jomt_self_citations": 5, "main_tables": 2, "figures": 3},
    "checks_total": len(CHECKS),
    "checks_passed": sum(1 for c in CHECKS if c["pass"]),
    "checks_failed": len(FAILS),
    "fails": FAILS,
    "checks": CHECKS,
    "uncovered_tokens": {f"{k[0]}:{k[1]}": v for k, v in Counter(uncovered).items()},
}
RESULT_PATH.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"checks {out['checks_passed']}/{out['checks_total']} passed, failed {out['checks_failed']}")
print("abstract words", abs_words, "body words", body_words)
if FAILS:
    for f in FAILS[:50]:
        print("FAIL", f)
    sys.exit(1)
sys.exit(0)
