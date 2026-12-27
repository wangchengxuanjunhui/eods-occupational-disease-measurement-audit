# -*- coding: utf-8 -*-
"""阶段2-B-职业病登记测量审计：文档数字对账。核对 结果.md 引用的关键数字与 results_stage2.json 一致。"""
import os, sys, json
sys.stdout.reconfigure(encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
EODS = os.path.dirname(HERE)
ROOT = os.path.abspath(os.path.join(EODS, "..", ".."))
S2 = os.path.join(ROOT, "阶段2-B-职业病登记测量审计")
res = json.load(open(os.path.join(S2, "results_stage2.json"), encoding="utf-8"))
ver = json.load(open(os.path.join(S2, "verify_stage2_result.json"), encoding="utf-8"))
doc = open(os.path.join(S2, "结果.md"), encoding="utf-8").read()

CHECKS = []


def c(name, token, cond=True):
    present = token in doc
    CHECKS.append({"name": name, "token": token, "present_in_doc": present, "pass": bool(present and cond)})


an = res["annual_series"]
tr = res["three_series_trends"]
mj = res["m75_jump"]
idv = res["index_divergence"]
un = res["unk_composition"]
tw = res["trough_2020_2024"]
ca = res["cancer"]
se = res["sensitivity"]
ev = res["external_validation"]

# 1 integrity & annual
c("total_2013", "92,601", an["2013"]["total_nr"] == 92601)
c("total_2023", "105,159", an["2023"]["total_nr"] == 105159)
c("total_2024", "117,979", an["2024"]["total_nr"] == 117979)
c("m75_2023", "26,540", an["2023"]["m75_nr"] == 26540)
c("m75_2024", "29,798", an["2024"]["m75_nr"] == 29798)
c("delta_2023", "22,153", tr["changes"]["total_2022_2023_delta"] == 22153)
c("yoy_2023", "+26.69%", abs(tr["changes"]["total_2022_2023_pct"] - 26.69) < 0.01)
c("m75_yoy_2023", "+172.21%", abs(tr["changes"]["m75_2022_2023_pct"] - 172.21) < 0.01)
c("count_index_2023", "113.6", an["2023"]["count_index_2013"] == 113.6)
c("eu_index_2023", "98.1", an["2023"]["eu_index_total"] == 98.1)
c("gap_2023", "15.5", an["2023"]["gap_count_minus_index"] == 15.5)
c("gap_2024", "40.3", an["2024"]["gap_count_minus_index"] == 40.3)
c("gap_2019", "7.9", an["2019"]["gap_count_minus_index"] == 7.9)
c("m75_ci_2023", "298.0", an["2023"]["m75_count_index_2013"] == 298.0)
c("m75_eu_2023", "138.2", an["2023"]["m75_eu_index"] == 138.2)
c("m75_gap_2023", "159.8", an["2023"]["m75_gap"] == 159.8)
c("m75_gap_2024", "201.2", an["2024"]["m75_gap"] == 201.2)

# 2 trends
c("apc_official_total_13_23", "−0.522%", abs(tr["official_total"]["annual_pct"] + 0.522) < 0.001)
c("apc_official_total_13_22", "−1.815%", abs(tr["official_total_2013_2022"]["annual_pct"] + 1.815) < 0.001)
c("apc_cf_total_13_23", "−1.235%", abs(tr["counterfactual_total"]["annual_pct"] + 1.235) < 0.001)
c("apc_official_m75_13_23", "+6.444%", abs(tr["official_m75"]["annual_pct"] - 6.444) < 0.001)
c("apc_official_m75_13_22", "+1.296%", abs(tr["official_m75_2013_2022"]["annual_pct"] - 1.296) < 0.001)
c("apc_cf_m75_13_23", "+2.329%", abs(tr["counterfactual_m75"]["annual_pct"] - 2.329) < 0.001)
c("apc_alt_cf", "−1.295%", abs(tr["alternative_full_france_delta_total"]["annual_pct"] + 1.295) < 0.001)
c("p_official_total_13_23", "0.640", abs(tr["official_total"]["p"] - 0.63977) < 0.0002)
c("p_official_total_13_22", "0.004", abs(tr["official_total_2013_2022"]["p"] - 0.00363) < 0.0005)
c("p_cf_total", "0.037", abs(tr["counterfactual_total"]["p"] - 0.03665) < 0.0005)
c("p_official_m75", "0.139", abs(tr["official_m75"]["p"] - 0.1385) < 0.0006)
c("p_official_m75_22", "0.289", abs(tr["official_m75_2013_2022"]["p"] - 0.28896) < 0.0006)
c("p_cf_m75", "0.061", abs(tr["counterfactual_m75"]["p"] - 0.06124) < 0.0005)
c("disp_total", "913.691", tr["quasi_poisson"]["official_total_2013_2023"]["pearson_dispersion"] == 913.691)
c("disp_m75", "1598.534", tr["quasi_poisson"]["official_m75_2013_2023"]["pearson_dispersion"] == 1598.534)
c("qp_total_13_22", "0.9825", tr["quasi_poisson"]["official_total_2013_2022"]["irr"] == 0.9825)
c("qp_cf_total", "0.988", tr["quasi_poisson"]["counterfactual_total_2013_2023"]["irr"] == 0.988)
c("qp_m75", "1.0972", tr["quasi_poisson"]["official_m75_2013_2023"]["irr"] == 1.0972)
c("qp_m75_22", "1.0137", tr["quasi_poisson"]["official_m75_2013_2022"]["irr"] == 1.0137)
c("qp_cf_m75", "1.025", tr["quasi_poisson"]["counterfactual_m75_2013_2023"]["irr"] == 1.025)
c("cf_total", "89,766", int(tr["counterfactual_derived"]["cf_total_2023"]) == 89766)
c("cf_m75", "11,147", int(tr["counterfactual_derived"]["cf_m75_2023"]) == 11147)
c("cf_total_idx", "96.9", tr["counterfactual_derived"]["cf_total_count_index_2023"] == 96.9)
c("cf_m75_idx", "125.1", tr["counterfactual_derived"]["cf_m75_count_index_2023"] == 125.1)
c("cf_gap_total", "−1.2", tr["counterfactual_derived"]["cf_total_gap_vs_eu_index_2023"] == -1.2)
c("cf_gap_m75", "−13.1", tr["counterfactual_derived"]["cf_m75_gap_vs_eu_index_2023"] == -13.1)
c("change_total_13_23", "+13.56%", abs(tr["changes"]["total_2013_2023_pct"] - 13.56) < 0.01)
c("change_total_13_22", "−10.36%", abs(tr["changes"]["total_2013_2022_pct"] + 10.36) < 0.01)
c("cf_2023_pct", "+8.14%", abs(tr["changes"]["counterfactual_total_2022_2023_pct"] - 8.14) < 0.01)
c("alt_2023_pct", "+6.73%", abs(tr["changes"]["full_france_delta_total_2022_2023_pct"] - 6.73) < 0.01)
c("cf_m75_2023_pct", "+14.33%", abs(tr["changes"]["counterfactual_m75_2022_2023_pct"] - 14.33) < 0.01)
c("cf_m75_2013_2023", "+25.15%", abs(tr["changes"]["counterfactual_m75_2013_2023_pct"] - 25.15) < 0.01)

# 3 M75 jump
c("fr_m75_2013", "2,422", int(mj["france_m75_2013"]) == 2422)
c("fr_m75_2019", "188", int(mj["france_m75_2019"]) == 188)
c("fr_m75_2022", "107", int(mj["france_m75_2022"]) == 107)
c("fr_m75_2023", "15,500", int(mj["france_m75_2023"]) == 15500)
c("fr_m75_delta", "15,393", int(mj["france_m75_delta"]) == 15393)
c("fr_index_2023", "640.0", mj["france_m75_index_2023_vs_2013"] == 640.0)
c("fr_share_m75", "91.7%", mj["france_share_of_eu_m75_delta_pct"] == 91.7)
c("fr_share_m75_2023", "58.4%", mj["france_m75_share_of_eu_m75_2023_pct"] == 58.4)
c("fr_total_delta", "16,570", int(mj["france_total_delta"]) == 16570)
c("fr_share_total", "74.8%", mj["france_share_of_eu_total_delta_pct"] == 74.8)
c("fr_total_share_2023", "41.3%", mj["france_total_share_of_eu_total_2023_pct"] == 41.3)
c("fr_m75_share_of_fr_delta", "92.9%", mj["france_m75_share_of_france_total_delta_pct"] == 92.9)
c("fr_M77_delta", "+843", mj["france_disease_deltas"][1]["delta"] == 843)
c("fr_M77_share", "5.09%", mj["france_disease_deltas"][1]["share_of_france_total_delta_pct"] == 5.09)
c("it_total_delta", "4,952", int(mj["italy_total_delta"]) == 4952)
c("it_total_growth", "+21.5%", mj["italy_total_growth_pct"] == 21.5)
c("it_share_total", "22.4%", mj["italy_share_of_eu_total_delta_pct"] == 22.4)
c("it_m75_delta", "1,346", int(mj["italy_m75_delta"]) == 1346)
c("it_share_m75", "8.0%", mj["italy_share_of_eu_m75_delta_pct"] == 8.0)
c("it_M51_delta", "1,613", mj["italy_disease_deltas"][0]["delta"] == 1613)
c("es_total_delta", "938", int(mj["spain_total_delta"]) == 938)
c("rest_total", "−307", int(mj["rest_eu_aggregate_total_delta"]) == -307)
c("rest_m75", "+51", int(mj["rest_eu_aggregate_m75_delta"]) == 51)
c("rest_csv_m75", "−33", int(mj["rest_csv_excl_fr_it_es_m75_delta"]) == -33)
c("excl_fr_total_pct", "+9.95%", mj["exclude_france"]["total_pct_change"] == 9.95)
c("excl_fr_m75_pct", "+14.49%", mj["exclude_france"]["m75_pct_change"] == 14.49)
c("excl_it_total_pct", "+28.69%", mj["exclude_italy"]["total_pct_change"] == 28.69)
c("excl_fr_it_total", "+1.91%", mj["exclude_france_and_italy"]["total_2023_vs_2022_pct"] == 1.91)
c("excl_fis_total", "−2.36%", mj["exclude_france_italy_spain"]["total_2023_vs_2022_pct"] == -2.36)
c("excl_fis_m75", "−3.22%", mj["exclude_france_italy_spain"]["m75_2023_vs_2022_pct"] == -3.22)
c("sector_C_delta", "+3,771", mj["m75_by_sector"][0]["delta"] == 3771)
c("sector_C_share", "22.46%", mj["m75_by_sector"][0]["share_of_eu_m75_delta_pct"] == 22.46)
c("sector_G_delta", "+2,691", mj["m75_by_sector"][1]["delta"] == 2691)
c("sector_F_delta", "+2,546", mj["m75_by_sector"][2]["delta"] == 2546)
c("sector_Q_delta", "+2,140", mj["m75_by_sector"][3]["delta"] == 2140)
c("sector_spearman_level", "0.905", mj["m75_by_sector_summary"]["spearman_level_delta"]["rho"] == 0.905)
c("sector_spearman_total", "0.957", mj["m75_by_sector_summary"]["spearman_total_delta"]["rho"] == 0.957)
c("occ_manual_delta", "11,906", mj["m75_by_occupation_summary"]["manual_delta"] == 11906)
c("occ_manual_share", "70.91%", mj["m75_by_occupation_summary"]["manual_share_of_delta_pct"] == 70.91)
c("occ_nonmanual_delta", "4,650", mj["m75_by_occupation_summary"]["nonmanual_delta"] == 4650)
c("occ_nonmanual_share", "27.7%", mj["m75_by_occupation_summary"]["nonmanual_share_of_delta_pct"] == 27.7)
c("occ_manual_plus_nonmanual", "98.6%", mj["m75_by_occupation_summary"]["share_of_delta_manual_plus_nonmanual_pct"] == 98.6)

# 4 index divergence
c("conc_top3", "88.03%", idv["concentration"]["2023"]["top3_share_pct"] == 88.03)
c("conc_FR", "41.39%", idv["concentration"]["2023"]["top1"]["share_pct"] == 41.39)
c("conc_IT", "26.66%", idv["concentration"]["2023"]["top3"][1]["share_pct"] == 26.66)
c("conc_ES", "19.97%", idv["concentration"]["2023"]["top3"][2]["share_pct"] == 19.97)
c("conc_hhi", "2846.5", idv["concentration"]["2023"]["hhi"] == 2846.5)
c("conc_2018_top3", "83.5%", idv["concentration"]["2018"]["top3_share_pct"] == 83.5)
c("conc_2018_hhi", "2459.1", idv["concentration"]["2018"]["hhi"] == 2459.1)
c("conc_2013_top1", "51.93%", idv["concentration"]["2013"]["top1"]["share_pct"] == 51.93)
c("gap_C34", "+17.3", idv["by_code"]["C34"]["gap_2023"] == 17.3)
c("gap_M51", "+52.6", idv["by_code"]["M51"]["gap_2023"] == 52.6)
c("gap_G56", "−8.9", idv["by_code"]["G56"]["gap_2023"] == -8.9)
c("gap_J92", "−25.3", idv["by_code"]["J92"]["gap_2023"] == -25.3)
c("gap_MSK", "+17.1", idv["by_code"]["MSK"]["gap_2023"] == 17.1)
c("median_M75_2023_incl", "120.6", idv["median_reconstruction"]["M75"]["years"]["2023"]["variants"]["incl_CH_drop"]["median"] == 120.6)
c("median_M75_2023_excl", "77.3", idv["median_reconstruction"]["M75"]["years"]["2023"]["variants"]["excl_CH_drop"]["median"] == 77.3)
c("median_TOTAL_2023_excl", "68.8", idv["median_reconstruction"]["TOTAL"]["years"]["2023"]["variants"]["excl_CH_drop"]["median"] == 68.8)
c("median_TOTAL_2014", "102.2", idv["median_reconstruction"]["TOTAL"]["years"]["2014"]["variants"]["incl_CH_drop"]["median"] == 102.2)
c("exact_M75", "2016、2017、2019、2021、2022", idv["median_reconstruction"]["M75"]["exact_matches"] == ["2016", "2017", "2019", "2021", "2022"])
c("exact_C34", "2018、2019、2022、2023", idv["median_reconstruction"]["C34"]["exact_matches"] == ["2018", "2019", "2022", "2023"])
c("country_idx_total_median", "74.8", idv["country_index_2023"]["TOTAL"]["median"] == 74.8)
c("country_idx_m75_median", "74.8", idv["country_index_2023"]["M75"]["median"] == 74.8)

# 5 UNK & composition
c("unk_2013", "27,397", int(un["nace_unk_series"]["2013"]["unk_nr"]) == 27397)
c("unk_share_2013", "29.59%", un["nace_unk_series"]["2013"]["unk_share_pct"] == 29.59)
c("unk_2016", "11,193", int(un["nace_unk_series"]["2016"]["unk_nr"]) == 11193)
c("unk_share_2016", "12.26%", un["nace_unk_series"]["2016"]["unk_share_pct"] == 12.26)
c("unk_2023", "8,062", int(un["nace_unk_series"]["2023"]["unk_nr"]) == 8062)
c("unk_share_2023", "7.67%", un["nace_unk_series"]["2023"]["unk_share_pct"] == 7.67)
c("unk_2016_change", "−14,062", int(un["unk_2016_break"]["unk_change"]) == -14062)
c("known_2016_change", "+12,962", int(un["unk_2016_break"]["known_change"]) == 12962)
c("total_2016_change", "−1,100", int(un["unk_2016_break"]["total_change"]) == -1100)
c("sectors_pos_2016", "19 个", un["unk_2016_break"]["n_known_sectors_positive"] == 19)
c("isco_unk_2023", "2.62%", un["isco_unk_series"]["2023"]["unk_share_pct"] == 2.62)
c("isco_manual_2023", "67.79%", un["isco_unk_series"]["2023"]["manual_share_pct"] == 67.79)
c("isco_manual_excl_2013", "71.41%", un["isco_unk_series"]["2013"]["manual_share_excl_unk_pct"] == 71.41)
c("isco_manual_excl_2023", "69.62%", un["isco_unk_series"]["2023"]["manual_share_excl_unk_pct"] == 69.62)
c("sector_C_share_2023", "25.39%", un["sector_composition"]["2023"]["incl_unk_pct"]["C"] == 25.39)
c("sector_C_share_2013_incl", "22.86%", un["sector_composition"]["2013"]["incl_unk_pct"]["C"] == 22.86)
c("sector_C_share_2013_excl", "32.47%", un["sector_composition"]["2013"]["excl_unk_pct"]["C"] == 32.47)
c("sector_C_share_2023_excl", "27.50%", un["sector_composition"]["2023"]["excl_unk_pct"]["C"] == 27.5)
c("sector_change_C_excl", "−4.97", un["sector_change_2013_2023"]["C"]["share_excl_unk_change_pp"] == -4.97)
c("sector_change_C_incl", "+2.53", un["sector_change_2013_2023"]["C"]["share_incl_unk_change_pp"] == 2.53)
c("sector_change_G_incl", "+4.32", un["sector_change_2013_2023"]["G"]["share_incl_unk_change_pp"] == 4.32)
c("sector_change_G_excl", "+1.80", un["sector_change_2013_2023"]["G"]["share_excl_unk_change_pp"] == 1.8)
c("known_trend", "+2.413%", abs(se["exclude_unk_industry_shares"]["known_sector_total_trend_2013_2023"]["annual_pct"] - 2.413) < 0.001)
c("unk_trend", "−14.57%", abs(se["exclude_unk_industry_shares"]["unk_sector_total_trend_2013_2023"]["annual_pct"] + 14.57) < 0.01)
c("pilot_gap_2013", "+10.41", un["pilot_completeness_comparison"]["gap_2013_pp"] == 10.41)
c("pilot_gap_2022", "−2.78", un["pilot_completeness_comparison"]["gap_2022_pp"] == -2.78)

# 6 trough
c("drop_2020", "减少 22,562", int(tw["drop_2019_2020"]["total_delta"]) == -22562)
c("drop_2020_pct", "−24.1%", tw["drop_2019_2020"]["pct_change"] == -24.1)
c("drop_ES", "−7,451", tw["drop_2019_2020"]["country_contributions"][0]["delta"] == -7451)
c("drop_FR", "−6,621", tw["drop_2019_2020"]["country_contributions"][1]["delta"] == -6621)
c("drop_IT", "−6,142", tw["drop_2019_2020"]["country_contributions"][2]["delta"] == -6142)
c("drop_share", "89.6%", tw["drop_2019_2020"]["es_fr_it_share_pct"] == 89.6)
c("drop_G56", "−6,635", tw["drop_2019_2020"]["disease_contributions"][0]["delta"] == -6635)
c("recovery_2023", "34,035", int(tw["recovery_2020_2023"]["total_delta"]) == 34035)
c("recovery_2023_pct", "+47.9%", tw["recovery_2020_2023"]["pct_change"] == 47.9)
c("recovery_2024_pct", "+65.9%", tw["recovery_2020_2024"]["pct_change"] == 65.9)
c("trend_2020_2024", "+13.532%", abs(tw["trends_2020_2024"]["annual_pct"] - 13.532) < 0.001)
c("ratio_2023", "112.2%", tw["ratios_to_2019"]["2023"] == 112.2)

# 7 cancer
c("cancer_2013", "3,978", int(ca["2013"]["C_total"]) == 3978)
c("cancer_2023", "3,500", int(ca["2023"]["C_total"]) == 3500)
c("cancer_2024", "3,572", int(ca["2024"]["C_total"]) == 3572)
c("cancer_share_2013", "4.30%", ca["2013"]["share_of_shortlist_total_pct"] == 4.3)
c("cancer_share_2023", "3.33%", ca["2023"]["share_of_shortlist_total_pct"] == 3.33)
c("cancer_trend_2023", "−2.077%", abs(ca["trends_C_2013_2023"]["annual_pct"] + 2.077) < 0.001)
c("cancer_C34_2023", "1,226", int(ca["2023"]["C34"]) == 1226)
c("cancer_C45_2023", "1,553", int(ca["2023"]["C45"]) == 1553)
c("cancer_C45_share", "44.4%", ca["2023"]["C45_share_pct"] == 44.4)

# 8 sensitivity
c("sens_excl_fr_m75_13_23", "+4.605%", abs(se["exclude_france"]["m75_2013_2023"]["annual_pct"] - 4.605) < 0.001)
c("sens_excl_fr_m75_13_22", "+3.895%", abs(se["exclude_france"]["m75_2013_2022"]["annual_pct"] - 3.895) < 0.001)
c("sens_excl_fi_m75_13_23", "+3.922%", abs(se["exclude_france_and_italy"]["m75_2013_2023"]["annual_pct"] - 3.922) < 0.001)
c("sens_excl_fi_m75_13_22", "+4.095%", abs(se["exclude_france_and_italy"]["m75_2013_2022"]["annual_pct"] - 4.095) < 0.001)
c("sens_excl_it_m75_13_22", "−2.23%", abs(se["exclude_italy"]["m75_2013_2022"]["annual_pct"] + 2.23) < 0.01)
c("sens_excl_fr_total_13_23", "+0.161%", abs(se["exclude_france"]["total_2013_2023"]["annual_pct"] - 0.161) < 0.001)
c("sens_excl_fi_total_13_23", "−0.981%", abs(se["exclude_france_and_italy"]["total_2013_2023"]["annual_pct"] + 0.981) < 0.001)
c("sens_2020_21_total_13_22", "−0.923%", abs(se["exclude_2020_2021"]["total_2013_2022"]["annual_pct"] + 0.923) < 0.001)
c("sens_2020_21_m75_13_22", "+2.282%", abs(se["exclude_2020_2021"]["m75_2013_2022"]["annual_pct"] - 2.282) < 0.001)
c("sens_2024_total", "+0.696%", abs(tr["official_total_2013_2024_provisional"]["annual_pct"] - 0.696) < 0.001)
c("sens_2024_m75", "+9.758%", abs(tr["official_m75_2013_2024_provisional"]["annual_pct"] - 9.758) < 0.001)

# 9 external & assertions
c("ext_sum21", "107,062", int(ev["country_csv_2023_sum21_with_ch_total"]) == 107062)
c("ext_sum20", "105,040", int(idv["concentration"]["2023"]["sum_total"]) == 105040)
c("ext_gap_total", "119", int(ev["country_csv_2023_gap_total"]) == 119)
c("ext_m75_sum21", "26,522", int(ev["country_csv_2023_sum21_m75"]) == 26522)
c("ext_m75_gap", "18", int(ev["country_csv_2023_gap_m75"]) == 18)
c("ext_algo", "6 个国家年抽样值", ev["eu_index_example_match"] is True)
c("assertions_main", "524 项断言", res["assertion_summary"]["total"] == 524 and res["assertion_summary"]["failed"] == 0)
c("assertions_verify", "1,315 项断言", ver["summary"]["total"] == 1315 and ver["summary"]["failed"] == 0)

passed = sum(1 for x in CHECKS if x["pass"])
out = {
    "meta": {
        "generated": "2026-12-27",
        "script": "_src/round019_eods/stage2/verify_stage2_doc_numbers_eods.py",
        "purpose": "check key numbers cited in 结果.md are present and equal to results_stage2.json",
    },
    "summary": {"total": len(CHECKS), "passed": passed, "failed": len(CHECKS) - passed},
    "checks": CHECKS,
}
with open(os.path.join(S2, "stage2_numbers_reconciliation.json"), "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)
print("DOC NUMBER CHECKS", len(CHECKS), "passed", passed, "failed", len(CHECKS) - passed)
for x in CHECKS:
    if not x["pass"]:
        print("FAIL", x["name"], repr(x["token"]), "present", x["present_in_doc"])
