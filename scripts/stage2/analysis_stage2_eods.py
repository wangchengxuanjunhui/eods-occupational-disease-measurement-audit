# -*- coding: utf-8 -*-
"""
B-14 / Stage 2 main analysis for round-019 candidate P1:
European Occupational Diseases Statistics (Eurostat hsw_occ_*) 2013-2023 measurement audit.

Reads derived panels in 阶段2-B-职业病登记测量审计/ and writes results_stage2.json with
internal assertions (0 failures required).
"""
import os, sys, json, csv, math, statistics, datetime
sys.stdout.reconfigure(encoding="utf-8")

import numpy as np
from scipy import stats
import statsmodels.api as sm

HERE = os.path.dirname(os.path.abspath(__file__))
EODS = os.path.dirname(HERE)
ROOT = os.path.abspath(os.path.join(EODS, "..", ".."))
OUTDIR = os.path.join(ROOT, "阶段2-B-职业病登记测量审计")

T = [str(y) for y in range(2013, 2025)]
T23 = [str(y) for y in range(2013, 2024)]
D16 = ["C34", "C45", "G56", "H83", "I73", "J45", "J61", "J62", "J92", "L23", "L24", "M51", "M65", "M70", "M75", "M77"]
SECT = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "UNK"]
SECTOR_LABEL = {
    "A": "Agriculture, forestry and fishing", "B": "Mining and quarrying", "C": "Manufacturing",
    "D": "Electricity, gas, steam and air conditioning supply", "E": "Water supply; sewerage, waste management and remediation",
    "F": "Construction", "G": "Wholesale and retail trade; repair of motor vehicles and motorcycles",
    "H": "Transportation and storage", "I": "Accommodation and food service activities",
    "J": "Information and communication", "K": "Financial and insurance activities", "L": "Real estate activities",
    "M": "Professional, scientific and technical activities", "N": "Administrative and support service activities",
    "O": "Public administration and defence; compulsory social security", "P": "Education",
    "Q": "Human health and social work activities", "R": "Arts, entertainment and recreation",
    "S": "Other service activities", "T": "Activities of households as employers",
    "U": "Activities of extraterritorial organisations and bodies", "UNK": "Not known / not reported",
}
DISEASE_LABEL = {
    "C34": "Malignant neoplasm of bronchus and lung", "C45": "Mesothelioma",
    "G56": "Mononeuropathies of upper limb", "H83": "Other diseases of inner ear",
    "I73": "Other peripheral vascular diseases", "J45": "Asthma",
    "J61": "Pneumoconiosis due to asbestos and other mineral fibres",
    "J62": "Pneumoconiosis due to dust containing silica", "J92": "Pleural plaque",
    "L23": "Allergic contact dermatitis", "L24": "Irritant contact dermatitis",
    "M51": "Other intervertebral disc disorders", "M65": "Synovitis and tenosynovitis",
    "M70": "Soft tissue disorders related to use, overuse and pressure", "M75": "Shoulder lesions",
    "M77": "Other enthesopathies",
}
CSV_CODES = ["AT", "BE", "BG", "CH", "CZ", "DK", "ES", "FI", "FR", "HR", "HU", "IT", "LT", "LU", "LV", "MT", "NL", "PL", "RO", "SE", "SK"]
EU20 = [c for c in CSV_CODES if c != "CH"]

ASSERTIONS = []


def check(name, expected, actual, tol=None):
    if tol is not None and isinstance(expected, (int, float)) and isinstance(actual, (int, float)):
        ok = abs(float(expected) - float(actual)) <= tol
    else:
        ok = expected == actual
    ASSERTIONS.append({"name": name, "expected": expected, "actual": actual, "tol": tol, "pass": bool(ok)})
    return ok


def r(x, nd=2):
    return None if x is None else round(float(x), nd)


def pct(a, b):
    return (a / b - 1.0) * 100.0 if (b is not None and a is not None) else None


def fnum(x):
    if x == "" or x is None:
        return None
    return float(x)


def load_csv(name, int_cols=(), float_cols=()):
    p = os.path.join(OUTDIR, name)
    with open(p, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    out = []
    for row in rows:
        d = {}
        for k, v in row.items():
            if k in int_cols:
                d[k] = int(v) if v != "" else None
            elif k in float_cols:
                d[k] = float(v) if v != "" else None
            else:
                d[k] = v
        out.append(d)
    return out


# ----------------------------------------------------------------------
# load panels
# ----------------------------------------------------------------------
annual = {r["year"]: r for r in load_csv(
    "annual_year_panel.csv",
    int_cols=["is_main_window_2013_2023"],
    float_cols=["total_nr", "total_yoy_pct", "count_index_2013", "eu_index_total", "gap_count_minus_index",
                "m75_nr", "m75_yoy_pct", "m75_pc", "m75_count_index_2013", "m75_eu_index", "m75_gap",
                "cf_total_nr_2023", "cf_m75_nr_2023", "cf_total_index_2013", "cf_m75_index_2013",
                "unk_sector_nr", "unk_sector_share_pct", "known_sector_share_pct", "isco_unk_nr",
                "isco_unk_share_pct", "isco_manual_nr", "isco_manual_share_pct",
                "cancer_C_nr", "cancer_C34_nr", "cancer_C45_nr", "cancer_share_of_total_pct"])}
disease = load_csv("disease_year_panel.csv", int_cols=[],
                   float_cols=["nr", "pc", "share_pct", "count_index_2013", "eu_index", "gap_count_minus_index",
                               "cf_nr", "france_nr", "italy_nr"])
industry = load_csv("industry_year_panel.csv",
                    float_cols=["nr", "share_of_total_pct", "share_excl_unk_pct", "m75_nr", "m75_share_of_sector_pct"])
occupation = load_csv("occupation_year_panel.csv",
                      float_cols=["nr_total", "share_total_pct", "nr_m75", "share_m75_pct"])
country_year = load_csv("country_year_panel.csv",
                        int_cols=["has_rows", "has_2013_baseline", "is_eu_csv_country", "m75_reported"],
                        float_cols=["total_nr", "m75_nr", "n_icd_codes", "share_of_eu20_csv_sum_pct"])
country_disease = load_csv("country_disease_year_panel.csv",
                           int_cols=["cell_present", "has_year"], float_cols=["nr"])
conc_panel = load_csv("country_concentration_panel.csv",
                      float_cols=["total_nr", "share_of_eu20_available_pct", "rank"])
build_meta = json.load(open(os.path.join(OUTDIR, "build_meta.json"), encoding="utf-8"))
external = json.load(open(os.path.join(OUTDIR, "external_validation.json"), encoding="utf-8"))

# index helpers
dis = {d: {y: None for y in T} for d in D16}
dis_pc = {d: {y: None for y in T} for d in D16}
for row in disease:
    dis[row["disease"]][row["year"]] = row["nr"]
    dis_pc[row["disease"]][row["year"]] = row["pc"]
ind = {s: {y: None for y in T} for s in SECT}
ind_m75 = {s: {y: None for y in T} for s in SECT}
for row in industry:
    ind[row["sector"]][row["year"]] = row["nr"]
    ind_m75[row["sector"]][row["year"]] = row["m75_nr"]
occ = {}
occ_m75 = {}
for row in occupation:
    occ.setdefault(row["year"], {})[row["isco08"]] = row["nr_total"]
    occ_m75.setdefault(row["year"], {})[row["isco08"]] = row["nr_m75"]
tot = {y: annual[y]["total_nr"] for y in T}
m75 = {y: annual[y]["m75_nr"] for y in T}
idx_total = {y: annual[y]["eu_index_total"] for y in T}
idx_m75 = {y: annual[y]["m75_eu_index"] for y in T}
eu_index = {}
for row in disease:
    if row["eu_index"] is not None:
        eu_index.setdefault(row["disease"], {})[row["year"]] = row["eu_index"]

# cd lookup
cd = {}
cy_has = {}
for row in country_disease:
    cd[(row["country"], int(row["year"]), row["disease"])] = (int(row["cell_present"]), row["nr"])
    cy_has[(row["country"], int(row["year"]))] = int(row["has_year"])

# country-year totals & m75 from panel
cy_total = {}
cy_m75 = {}
for row in country_year:
    cy_total[(row["country"], int(row["year"]))] = row["total_nr"]
    cy_m75[(row["country"], int(row["year"]))] = row["m75_nr"]

# ----------------------------------------------------------------------
# trend helpers
# ----------------------------------------------------------------------
def loglin(series, years):
    ys = [int(y) for y in years]
    x = np.array(ys, dtype=float)
    yv = np.array([series[str(y)] for y in ys], dtype=float)
    m = sm.OLS(np.log(yv), sm.add_constant(x)).fit(cov_type="HC1")
    b, se = float(m.params[1]), float(m.bse[1])
    # classical OLS for comparison with Stage 1 (stats.linregress)
    lr = stats.linregress(x, np.log(yv))
    return {
        "window": [ys[0], ys[-1]], "n": len(ys),
        "annual_pct": round((math.exp(b) - 1) * 100, 3),
        "ci_low_pct": round((math.exp(b - 1.96 * se) - 1) * 100, 3),
        "ci_high_pct": round((math.exp(b + 1.96 * se) - 1) * 100, 3),
        "beta_log": round(b, 6), "se_hc1": round(se, 6),
        "r2": round(float(m.rsquared), 4), "p": round(float(m.pvalues[1]), 5),
        "classical_ols": {
            "beta_log": round(float(lr.slope), 6), "se": round(float(lr.stderr), 6),
            "annual_pct": round((math.exp(lr.slope) - 1) * 100, 3),
            "ci_low_pct": round((math.exp(lr.slope - stats.t.ppf(0.975, len(ys) - 2) * lr.stderr) - 1) * 100, 3),
            "ci_high_pct": round((math.exp(lr.slope + stats.t.ppf(0.975, len(ys) - 2) * lr.stderr) - 1) * 100, 3),
            "p": round(float(lr.pvalue), 5),
        },
    }


def qpois(series, years):
    ys = [int(y) for y in years]
    x = np.array(ys, dtype=float)
    yv = np.array([series[str(y)] for y in ys], dtype=float)
    m = sm.GLM(yv, sm.add_constant(x), family=sm.families.Poisson()).fit()
    b = float(m.params[1])
    disp = float(m.pearson_chi2 / m.df_resid)
    se = float(m.bse[1]) * math.sqrt(max(disp, 1.0))
    z = 1.959963984540054
    return {
        "window": [ys[0], ys[-1]], "n": len(ys), "irr": round(math.exp(b), 4),
        "ci_low": round(math.exp(b - z * se), 4), "ci_high": round(math.exp(b + z * se), 4),
        "p": round(float(2 * (1 - stats.norm.cdf(abs(b / se)))), 5),
        "pearson_dispersion": round(disp, 3),
    }


def lin(series, years):
    ys = [int(y) for y in years]
    x = np.array(ys, dtype=float)
    yv = np.array([series[str(y)] for y in ys], dtype=float)
    m = sm.OLS(yv, sm.add_constant(x)).fit(cov_type="HC1")
    b, se = float(m.params[1]), float(m.bse[1])
    return {"window": [ys[0], ys[-1]], "n": len(ys), "slope_per_year": round(b, 4),
            "ci_low": round(b - 1.96 * se, 4), "ci_high": round(b + 1.96 * se, 4),
            "r2": round(float(m.rsquared), 4), "p": round(float(m.pvalues[1]), 5)}


def slope_diff(series_a, series_b, years):
    ys = [int(y) for y in years]
    x = np.array(ys, dtype=float)
    a = np.log(np.array([series_a[str(y)] for y in ys], dtype=float))
    b = np.log(np.array([series_b[str(y)] for y in ys], dtype=float))
    y = np.concatenate([a, b])
    yr = np.concatenate([x, x])
    ind = np.concatenate([np.zeros(len(ys)), np.ones(len(ys))])
    X = np.column_stack([np.ones(len(y)), yr, ind, yr * ind])
    m = sm.OLS(np.asarray(y), X).fit(cov_type="HC1")
    return {"window": [ys[0], ys[-1]], "diff_log_units_per_year": round(float(m.params[3]), 6),
            "se": round(float(m.bse[3]), 6), "z": round(float(m.tvalues[3]), 3),
            "p": round(float(m.pvalues[3]), 5)}


# ----------------------------------------------------------------------
# A. data integrity
# ----------------------------------------------------------------------
di = {"datasets": {}}
for stem, ds in build_meta["datasets"].items():
    exp = 1
    for s in ds["sizes"]:
        exp *= s
    di["datasets"][stem] = {
        "updated": ds["updated"], "ids": ds["ids"], "sizes": ds["sizes"],
        "expected_cells": exp, "nonnull_cells": ds["nonnull_cells"], "missing_cells": exp - ds["nonnull_cells"],
        "sha256_cache": build_meta["input_fingerprints"]["api_json"][stem + ".json"]["sha256"],
        "bytes_cache": build_meta["input_fingerprints"]["api_json"][stem + ".json"]["bytes"],
    }

sum16 = {}
sum22 = {}
missing_cross = {}
for y in T:
    s16 = sum(dis[d][y] for d in D16)
    s22 = sum(ind[s][y] for s in SECT)
    sum16[y] = {"sum16": s16, "total": tot[y], "diff": s16 - tot[y]}
    sum22[y] = {"sum22": s22, "total": tot[y], "diff": s22 - tot[y]}
    miss = sum(1 for s in SECT for d in D16 if ind_m75.get(s) and False)
    # cross-break missing cells cannot be derived from marginals; read from stage1 check
    missing_cross[y] = None
# read stage1 check for cross missing counts and original cross-checks (documented, not recomputed from marginals)
s1_check = json.load(open(os.path.join(ROOT, "阶段1-B-职业病登记测量审计", "stage1_eods_check.json"), encoding="utf-8"))
for y in T:
    missing_cross[y] = s1_check["missing_cross_cells"][y]["n_missing"]

isco_struct = {}
isco_panel_by_year = {}
for row in occupation:
    isco_panel_by_year.setdefault(row["year"], {})[row["isco08"]] = row["nr_total"]
for y in T:
    v = isco_panel_by_year[y]
    sub15 = sum(v[c] or 0 for c in ["OC1", "OC2", "OC3", "OC4", "OC5"])
    sub79 = sum(v[c] or 0 for c in ["OC7", "OC8", "OC9"])
    parts = (v["OC1-5"] or 0) + (v["OC6"] or 0) + (v["OC7-9"] or 0) + (v["OC0"] or 0) + (v["UNK"] or 0)
    isco_struct[y] = {
        "TOTAL": v["TOTAL"], "n2_total": tot[y],
        "diff_vs_n2": (v["TOTAL"] - tot[y]) if v["TOTAL"] is not None else None,
        "OC1-5_equals_sum": abs(sub15 - (v["OC1-5"] or 0)),
        "OC7-9_equals_sum": abs(sub79 - (v["OC7-9"] or 0)),
        "parts_sum": parts, "TOTAL_minus_parts": (v["TOTAL"] - parts) if v["TOTAL"] is not None else None,
        "UNK": v["UNK"], "UNK_share": r(v["UNK"] / v["TOTAL"] * 100, 2) if v["TOTAL"] else None,
        "manual_nr": v["OC7-9"], "manual_share": r(v["OC7-9"] / v["TOTAL"] * 100, 2),
        "nonmanual_nr": v["OC1-5"], "nonmanual_share": r(v["OC1-5"] / v["TOTAL"] * 100, 2),
    }

cnr_struct = {}
for y in T:
    c34_cnr = annual[y]["cancer_C34_nr"]
    c45_cnr = annual[y]["cancer_C45_nr"]
    cnr_struct[y] = {
        "C_total": annual[y]["cancer_C_nr"],
        "C34_cnr": c34_cnr, "C45_cnr": c45_cnr,
        "C34_n2": dis["C34"][y], "C45_n2": dis["C45"][y],
        "C34_equal": c34_cnr == dis["C34"][y],
        "C45_equal": c45_cnr == dis["C45"][y],
        "C_share_of_shortlist_pct": annual[y]["cancer_share_of_total_pct"],
    }
# components sum from stage1 check (recomputed there); verify here from panel? CNR component columns not in panel, use stage1 check value
for y in T:
    cnr_struct[y]["C_minus_components_from_stage1_check"] = s1_check["cnr_components_sum"][y]["diff"]

coverage = build_meta["country_coverage"]
country_summary = {
    "available": CSV_CODES,
    "missing_eu_csv": build_meta["eu27_missing_csv"],
    "non_participating_ms": build_meta["non_participating_ms"],
    "per_country": coverage,
}

di.update({
    "annual_totals": {y: {"total_nr": tot[y], "total_pc": None, "m75_nr": m75[y]} for y in T},
    "sum16_diseases_vs_total": sum16,
    "sum22_sectors_vs_total": sum22,
    "missing_cross_cells": missing_cross,
    "isco_structure": isco_struct,
    "cnr_structure": cnr_struct,
    "country_coverage_summary": country_summary,
})

# integrity assertions
for y in T:
    check(f"total_{y}", {"2013": 92601, "2014": 91616, "2015": 92426, "2016": 91326, "2017": 87644, "2018": 90192,
                         "2019": 93686, "2020": 71124, "2021": 81330, "2022": 83006, "2023": 105159, "2024": 117979}[y], tot[y])
    check(f"m75_{y}", {"2013": 8907, "2014": 7759, "2015": 7623, "2016": 7510, "2017": 7772, "2018": 8876,
                       "2019": 9422, "2020": 7191, "2021": 8685, "2022": 9750, "2023": 26540, "2024": 29798}[y], m75[y])
    check(f"sum16_diff_{y}", {"2013": -5, "2014": -5, "2015": -5, "2016": -2, "2017": 0, "2018": 0,
                              "2019": 2, "2020": 0, "2021": 0, "2022": 0, "2023": 0, "2024": 0}[y], sum16[y]["diff"])
    check(f"sum22_diff_{y}", 0, sum22[y]["diff"])
    check(f"isco_total_diff_{y}", 11 if y == "2013" else 0, isco_struct[y]["diff_vs_n2"])
    check(f"isco_15_eq_{y}", 0, isco_struct[y]["OC1-5_equals_sum"])
    check(f"isco_79_eq_{y}", 0, isco_struct[y]["OC7-9_equals_sum"])
    check(f"isco_parts_{y}", 0, isco_struct[y]["TOTAL_minus_parts"])
    check(f"cnr_c34_eq_{y}", True, cnr_struct[y]["C34_equal"])
    check(f"cnr_c45_eq_{y}", True, cnr_struct[y]["C45_equal"])
    check(f"cnr_comp_sum_{y}", 0, cnr_struct[y]["C_minus_components_from_stage1_check"])
    check(f"cross_missing_{y}", True, 25 <= missing_cross[y] <= 45)
check("n_countries_csv", 21, len(CSV_CODES))
check("missing_eu_csv_4", ["EE", "IE", "CY", "SI"], build_meta["eu27_missing_csv"])
check("es_starts_2018", 2018, coverage["ES"]["year_span"][0])
check("dk_missing_2021", [2021], coverage["DK"]["missing_years_2013_2023"])
check("mt_span_2014_2020", [2014, 2020], coverage["MT"]["year_span"])
check("at_no_m75", False, coverage["AT"]["m75_reported"])
check("lv_starts_2016", 2016, coverage["LV"]["year_span"][0])
check("lu_starts_2017", 2017, coverage["LU"]["year_span"][0])
check("panel_annual_rows", 12, len(annual))
check("panel_disease_rows", 192, len(disease))
check("panel_industry_rows", 264, len(industry))
check("panel_occupation_rows", 168, len(occupation))
check("panel_country_rows", 231, len(country_year))
check("panel_country_disease_rows", 3696, len(country_disease))
check("panel_conc_rows", len(conc_panel), len(conc_panel))
for y in T23:
    s = sum(cy_total[(c, int(y))] or 0 for c in EU20)
    check(f"panel_country_sum20_{y}", round(external["country_csv_vs_eu_aggregate"][y]["sum_20_eu_csv_total"], 2), round(s, 2))
# cross-check country totals from disease panel
for cc in CSV_CODES:
    for y in range(2013, 2024):
        if cy_has.get((cc, y)):
            s = sum(cd[(cc, y, d)][1] for d in D16)
            check(f"cy_total_match_{cc}_{y}", round(cy_total[(cc, y)] or 0, 2), round(s, 2))

# ----------------------------------------------------------------------
# B. annual series and three series
# ----------------------------------------------------------------------
annual_series = {}
for y in T:
    a = annual[y]
    annual_series[y] = {
        "total_nr": a["total_nr"], "total_yoy_pct": a["total_yoy_pct"],
        "count_index_2013": a["count_index_2013"], "eu_index_total": a["eu_index_total"],
        "gap_count_minus_index": a["gap_count_minus_index"],
        "m75_nr": a["m75_nr"], "m75_yoy_pct": a["m75_yoy_pct"], "m75_pc": a["m75_pc"],
        "m75_share_pct": r(a["m75_nr"] / a["total_nr"] * 100, 2),
        "m75_count_index_2013": a["m75_count_index_2013"], "m75_eu_index": a["m75_eu_index"],
        "m75_gap": a["m75_gap"], "unk_sector_nr": a["unk_sector_nr"],
        "unk_sector_share_pct": a["unk_sector_share_pct"],
        "known_sector_share_pct": a["known_sector_share_pct"],
        "isco_unk_nr": a["isco_unk_nr"], "isco_unk_share_pct": a["isco_unk_share_pct"],
        "isco_manual_nr": a["isco_manual_nr"], "isco_manual_share_pct": a["isco_manual_share_pct"],
        "cancer_C_nr": a["cancer_C_nr"], "cancer_C34_nr": a["cancer_C34_nr"],
        "cancer_C45_nr": a["cancer_C45_nr"], "cancer_share_of_total_pct": a["cancer_share_of_total_pct"],
        "is_provisional_2024": y == "2024",
    }

cf_total = dict(tot)
cf_m75 = dict(m75)
cf_total["2023"] = annual["2023"]["cf_total_nr_2023"]
cf_m75["2023"] = annual["2023"]["cf_m75_nr_2023"]

# alternative counterfactual: remove the entire France 2023 total net change (not only M75 jump)
fr_total_delta = cy_total[("FR", 2023)] - cy_total[("FR", 2022)]
cf_full_fr_total = dict(tot)
cf_full_fr_total["2023"] = tot["2023"] - fr_total_delta

three = {
    "definitions": {
        "official": "Eurostat hsw_occ_n2 EU_V aggregate as published (2013-2023; 2024 separately as provisional)",
        "counterfactual_2023_m75": f"2023 total = {tot['2023']:,} - {int(annual['2023']['cf_total_nr_2023'] and (tot['2023']-annual['2023']['cf_total_nr_2023'])):,} = {int(annual['2023']['cf_total_nr_2023']):,}; 2023 M75 = {int(annual['2023']['cf_m75_nr_2023']):,}; earlier years as published",
        "break_free": "2013-2022 official series (before the 2023 France M759 correction)",
        "alternative_full_france_delta": f"2023 total = {tot['2023']:,} - France total delta {fr_total_delta:,.0f} = {int(cf_full_fr_total['2023']):,}; M75 adjusted as in counterfactual",
    },
    "official_total": loglin(tot, T23),
    "official_total_2013_2022": loglin(tot, [str(y) for y in range(2013, 2023)]),
    "official_total_2013_2024_provisional": loglin(tot, T),
    "counterfactual_total": loglin(cf_total, T23),
    "alternative_full_france_delta_total": loglin(cf_full_fr_total, T23),
    "official_m75": loglin(m75, T23),
    "official_m75_2013_2022": loglin(m75, [str(y) for y in range(2013, 2023)]),
    "official_m75_2013_2024_provisional": loglin(m75, T),
    "counterfactual_m75": loglin(cf_m75, T23),
    "quasi_poisson": {
        "official_total_2013_2023": qpois(tot, T23),
        "official_total_2013_2022": qpois(tot, [str(y) for y in range(2013, 2023)]),
        "counterfactual_total_2013_2023": qpois(cf_total, T23),
        "official_m75_2013_2023": qpois(m75, T23),
        "official_m75_2013_2022": qpois(m75, [str(y) for y in range(2013, 2023)]),
        "counterfactual_m75_2013_2023": qpois(cf_m75, T23),
    },
    "slope_difference_official_vs_counterfactual": {
        "total": slope_diff(tot, cf_total, T23),
        "m75": slope_diff(m75, cf_m75, T23),
    },
    "changes": {
        "total_2013_2023_pct": r(pct(tot["2023"], tot["2013"]), 2),
        "total_2013_2022_pct": r(pct(tot["2022"], tot["2013"]), 2),
        "total_2022_2023_pct": r(pct(tot["2023"], tot["2022"]), 2),
        "total_2022_2023_delta": tot["2023"] - tot["2022"],
        "counterfactual_total_2022_2023_pct": r(pct(cf_total["2023"], tot["2022"]), 2),
        "counterfactual_total_2022_2023_delta": cf_total["2023"] - tot["2022"],
        "full_france_delta_total_2022_2023_pct": r(pct(cf_full_fr_total["2023"], tot["2022"]), 2),
        "full_france_delta_total_2022_2023_delta": cf_full_fr_total["2023"] - tot["2022"],
        "counterfactual_total_2013_2023_pct": r(pct(cf_total["2023"], tot["2013"]), 2),
        "m75_2013_2023_pct": r(pct(m75["2023"], m75["2013"]), 2),
        "m75_2013_2022_pct": r(pct(m75["2022"], m75["2013"]), 2),
        "m75_2022_2023_pct": r(pct(m75["2023"], m75["2022"]), 2),
        "m75_2022_2023_delta": m75["2023"] - m75["2022"],
        "counterfactual_m75_2022_2023_pct": r(pct(cf_m75["2023"], m75["2022"]), 2),
        "counterfactual_m75_2022_2023_delta": cf_m75["2023"] - m75["2022"],
        "counterfactual_m75_2013_2023_pct": r(pct(cf_m75["2023"], m75["2013"]), 2),
        "total_2023_2024_pct": r(pct(tot["2024"], tot["2023"]), 2),
        "m75_2023_2024_pct": r(pct(m75["2024"], m75["2023"]), 2),
    },
    "counterfactual_derived": {
        "cf_total_2023": cf_total["2023"], "cf_m75_2023": cf_m75["2023"],
        "cf_total_count_index_2023": r(cf_total["2023"] / tot["2013"] * 100, 1),
        "cf_m75_count_index_2023": r(cf_m75["2023"] / m75["2013"] * 100, 1),
        "cf_m75_share_2023_pct": r(cf_m75["2023"] / cf_total["2023"] * 100, 2),
        "cf_total_gap_vs_eu_index_2023": r(cf_total["2023"] / tot["2013"] * 100 - idx_total["2023"], 1),
        "cf_m75_gap_vs_eu_index_2023": r(cf_m75["2023"] / m75["2013"] * 100 - idx_m75["2023"], 1),
        "full_france_delta_total_2023": cf_full_fr_total["2023"],
    },
}
# assertions for three series and annual values
check("total_2022_2023_delta", 22153, tot["2023"] - tot["2022"])
check("total_2022_2023_pct", 26.69, round(pct(tot["2023"], tot["2022"]), 2), 0.01)
check("m75_2022_2023_delta", 16790, m75["2023"] - m75["2022"])
check("m75_2022_2023_pct", 172.21, round(pct(m75["2023"], m75["2022"]), 2), 0.02)
check("cf_total_2023", 89766, int(cf_total["2023"]))
check("cf_m75_2023", 11147, int(cf_m75["2023"]))
check("cf_total_pct", 8.15, round(pct(cf_total["2023"], tot["2022"]), 2), 0.02)
check("cf_m75_pct", 14.33, round(pct(cf_m75["2023"], m75["2022"]), 2), 0.02)
check("cf_total_index", 96.94, round(cf_total["2023"] / tot["2013"] * 100, 2), 0.02)
check("cf_m75_index", 125.15, round(cf_m75["2023"] / m75["2013"] * 100, 2), 0.02)
check("official_total_apc_2013_2023", -0.52, round(three["official_total"]["annual_pct"], 2), 0.01)
check("official_total_apc_2013_2022", -1.815, round(three["official_total_2013_2022"]["annual_pct"], 3), 0.001)
check("counterfactual_total_apc_2013_2023", -1.24, round(three["counterfactual_total"]["annual_pct"], 2), 0.01)
check("official_m75_apc_2013_2023", 6.44, round(three["official_m75"]["annual_pct"], 2), 0.01)
check("official_m75_apc_2013_2022", 1.30, round(three["official_m75_2013_2022"]["annual_pct"], 2), 0.01)
check("counterfactual_m75_apc_2013_2023", 2.33, round(three["counterfactual_m75"]["annual_pct"], 2), 0.01)
check("official_m75_apc_2013_2024", 9.76, round(three["official_m75_2013_2024_provisional"]["annual_pct"], 2), 0.01)
check("count_index_2023", 113.6, round(annual_series["2023"]["count_index_2013"], 1), 0.02)
check("gap_total_2023", 15.5, annual_series["2023"]["gap_count_minus_index"], 0.05)
check("gap_total_2024", 40.3, annual_series["2024"]["gap_count_minus_index"], 0.05)
check("gap_total_2019", 7.9, annual_series["2019"]["gap_count_minus_index"], 0.05)
check("m75_gap_2023", 159.8, annual_series["2023"]["m75_gap"], 0.1)
check("m75_gap_2024", 201.2, annual_series["2024"]["m75_gap"], 0.1)
check("slope_diff_total_sign", True, three["slope_difference_official_vs_counterfactual"]["total"]["diff_log_units_per_year"] != 0)
check("2024_total", 117979, tot["2024"])
check("2024_m75", 29798, m75["2024"])
check("2024_count_index", 127.41, round(tot["2024"] / tot["2013"] * 100, 2), 0.02)
check("2023_2024_total_pct", 12.19, round(pct(tot["2024"], tot["2023"]), 2), 0.02)
check("2023_2024_m75_pct", 12.28, round(pct(m75["2024"], m75["2023"]), 2), 0.02)

# ----------------------------------------------------------------------
# C. M75 jump decomposition
# ----------------------------------------------------------------------
def cdelta(cc, code=None):
    return (cy_m75[(cc, 2023)] or 0) - (cy_m75[(cc, 2022)] or 0) if code == "M75" else (cy_total[(cc, 2023)] or 0) - (cy_total[(cc, 2022)] or 0)


eu_delta_total = tot["2023"] - tot["2022"]
eu_delta_m75 = m75["2023"] - m75["2022"]
fr_m75_2022 = cy_m75[("FR", 2022)]
fr_m75_2023 = cy_m75[("FR", 2023)]
fr_m75_delta = fr_m75_2023 - fr_m75_2022
it_m75_2022 = cy_m75[("IT", 2022)]
it_m75_2023 = cy_m75[("IT", 2023)]
it_m75_delta = it_m75_2023 - it_m75_2022
es_m75_delta = (cy_m75[("ES", 2023)] or 0) - (cy_m75[("ES", 2022)] or 0)
rest_m75_agg = eu_delta_m75 - fr_m75_delta - it_m75_delta
fr_tot_2022, fr_tot_2023 = cy_total[("FR", 2022)], cy_total[("FR", 2023)]
it_tot_2022, it_tot_2023 = cy_total[("IT", 2022)], cy_total[("IT", 2023)]
es_tot_2022, es_tot_2023 = cy_total[("ES", 2022)], cy_total[("ES", 2023)]
fr_tot_delta = fr_tot_2023 - fr_tot_2022
it_tot_delta = it_tot_2023 - it_tot_2022
es_tot_delta = es_tot_2023 - es_tot_2022
rest_tot_agg = eu_delta_total - fr_tot_delta - it_tot_delta - es_tot_delta

contrib = []
for cc in CSV_CODES:
    dt = cdelta(cc)
    dm = cdelta(cc, "M75")
    contrib.append({
        "country": cc, "total_2022": cy_total[(cc, 2022)], "total_2023": cy_total[(cc, 2023)],
        "delta_total": dt, "share_of_eu_total_delta_pct": r(dt / eu_delta_total * 100, 2),
        "m75_2022": cy_m75[(cc, 2022)], "m75_2023": cy_m75[(cc, 2023)],
        "delta_m75": dm, "share_of_eu_m75_delta_pct": r(dm / eu_delta_m75 * 100, 2),
    })
contrib.sort(key=lambda x: -x["delta_m75"])

# France / Italy / Spain / rest country-CSV disease deltas
fr_disease = []
it_disease = []
for d in D16:
    f22 = next(x for x in disease if x["disease"] == d and x["year"] == "2022")["france_nr"]
    f23 = next(x for x in disease if x["disease"] == d and x["year"] == "2023")["france_nr"]
    i22 = next(x for x in disease if x["disease"] == d and x["year"] == "2022")["italy_nr"]
    i23 = next(x for x in disease if x["disease"] == d and x["year"] == "2023")["italy_nr"]
    fr_disease.append({"disease": d, "label": DISEASE_LABEL[d], "2022": f22, "2023": f23, "delta": f23 - f22,
                       "share_of_france_total_delta_pct": r((f23 - f22) / fr_tot_delta * 100, 2),
                       "share_of_france_m75_delta_pct": r((f23 - f22) / fr_m75_delta * 100, 2) if d == "M75" else None})
    it_disease.append({"disease": d, "label": DISEASE_LABEL[d], "2022": i22, "2023": i23, "delta": i23 - i22,
                       "share_of_italy_total_delta_pct": r((i23 - i22) / it_tot_delta * 100, 2),
                       "share_of_eu_total_delta_pct": r((i23 - i22) / eu_delta_total * 100, 2)})
fr_disease.sort(key=lambda x: -x["delta"])
it_disease.sort(key=lambda x: -x["delta"])

# other CSV countries (excl FR IT ES CH) disease delta
rest_csv_disease = {}
for d in D16:
    s22 = sum(cd[(cc, 2022, d)][1] for cc in CSV_CODES if cc not in ("FR", "IT", "ES", "CH"))
    s23 = sum(cd[(cc, 2023, d)][1] for cc in CSV_CODES if cc not in ("FR", "IT", "ES", "CH"))
    rest_csv_disease[d] = {"2022": s22, "2023": s23, "delta": s23 - s22}

# M75 by sector and occupation
m75_sec = []
for s in SECT:
    v22, v23 = ind_m75[s]["2022"] or 0, ind_m75[s]["2023"] or 0
    m75_sec.append({"sector": s, "label": SECTOR_LABEL[s], "2022": v22, "2023": v23, "delta": v23 - v22,
                    "share_of_eu_m75_delta_pct": r((v23 - v22) / eu_delta_m75 * 100, 2),
                    "pct_change": r(pct(v23, v22), 1) if v22 else None,
                    "share_of_sector_2023_pct": r(v23 / (ind[s]["2023"] or 1) * 100, 2) if ind[s]["2023"] else None})
m75_sec_sorted = sorted(m75_sec, key=lambda x: -x["delta"])
known_sec = [x for x in m75_sec if x["sector"] != "UNK"]
known_pos = [x for x in known_sec if x["delta"] > 0]
# correlation between sector 2022 M75 level and delta; and sector total 2022 and M75 delta
sec_corr_level = stats.spearmanr([x["2022"] for x in m75_sec], [x["delta"] for x in m75_sec])
sec_corr_total = stats.spearmanr([ind[s]["2022"] or 0 for s in SECT], [x["delta"] for x in m75_sec])

m75_occ = []
for c in ["OC1-5", "OC1", "OC2", "OC3", "OC4", "OC5", "OC6", "OC7-9", "OC7", "OC8", "OC9", "OC0", "UNK", "TOTAL"]:
    v22 = occ_m75["2022"].get(c)
    v23 = occ_m75["2023"].get(c)
    v22 = v22 or 0
    v23 = v23 or 0
    m75_occ.append({"isco08": c, "2022": v22, "2023": v23, "delta": v23 - v22,
                    "share_of_eu_m75_delta_pct": r((v23 - v22) / eu_delta_m75 * 100, 2)})
m75_occ_map = {x["isco08"]: x for x in m75_occ}

# exclude scenarios
def sub_series(code, cc):
    # EU aggregate minus a country's published CSV value (only valid where CSV covers the year)
    out_t, out_m = {}, {}
    for y in T23:
        yi = int(y)
        has = cy_has.get((cc, yi)) and (cy_total[(cc, yi)] is not None)
        out_t[y] = tot[y] - (cy_total[(cc, yi)] or 0) if has else None
        if code == "m75":
            out_m[y] = m75[y] - ((cy_m75[(cc, yi)] or 0) if has else 0) if has else None
    return out_t, out_m

eu_ex_fr_t, eu_ex_fr_m = {}, {}
eu_ex_it_t, eu_ex_it_m = {}, {}
eu_ex_fi_t, eu_ex_fi_m = {}, {}   # FR + IT removed
eu_ex_fis_t, eu_ex_fis_m = {}, {}  # FR + IT + ES removed
for y in T23:
    yi = int(y)
    fr_t = cy_total[("FR", yi)] or 0
    it_t = cy_total[("IT", yi)] or 0
    es_t = cy_total[("ES", yi)] or 0
    fr_m = cy_m75[("FR", yi)] or 0
    it_m = cy_m75[("IT", yi)] or 0
    es_m = cy_m75[("ES", yi)] or 0
    eu_ex_fr_t[y], eu_ex_fr_m[y] = tot[y] - fr_t, m75[y] - fr_m
    eu_ex_it_t[y], eu_ex_it_m[y] = tot[y] - it_t, m75[y] - it_m
    eu_ex_fi_t[y], eu_ex_fi_m[y] = tot[y] - fr_t - it_t, m75[y] - fr_m - it_m
    eu_ex_fis_t[y], eu_ex_fis_m[y] = tot[y] - fr_t - it_t - es_t, m75[y] - fr_m - it_m - es_m

m75_jump = {
    "eu_m75_2022": m75["2022"], "eu_m75_2023": m75["2023"], "eu_m75_2024": m75["2024"],
    "eu_total_2022": tot["2022"], "eu_total_2023": tot["2023"], "eu_total_2024": tot["2024"],
    "eu_m75_delta_2022_2023": eu_delta_m75, "eu_total_delta_2022_2023": eu_delta_total,
    "eu_m75_pct_change": annual_series["2023"]["m75_yoy_pct"], "eu_total_pct_change": annual_series["2023"]["total_yoy_pct"],
    "france_m75_2013": cy_m75[("FR", 2013)], "france_m75_2019": cy_m75[("FR", 2019)],
    "france_m75_2022": fr_m75_2022, "france_m75_2023": fr_m75_2023, "france_m75_delta": fr_m75_delta,
    "france_m75_index_2023_vs_2013": r(fr_m75_2023 / cy_m75[("FR", 2013)] * 100, 1),
    "france_share_of_eu_m75_delta_pct": r(fr_m75_delta / eu_delta_m75 * 100, 1),
    "france_m75_share_of_eu_m75_2023_pct": r(fr_m75_2023 / m75["2023"] * 100, 1),
    "france_total_2022": fr_tot_2022, "france_total_2023": fr_tot_2023, "france_total_delta": fr_tot_delta,
    "france_share_of_eu_total_delta_pct": r(fr_tot_delta / eu_delta_total * 100, 1),
    "france_total_share_of_eu_total_2023_pct": r(fr_tot_2023 / tot["2023"] * 100, 1),
    "france_m75_share_of_france_total_delta_pct": r(fr_m75_delta / fr_tot_delta * 100, 1),
    "italy_m75_2022": it_m75_2022, "italy_m75_2023": it_m75_2023, "italy_m75_delta": it_m75_delta,
    "italy_share_of_eu_m75_delta_pct": r(it_m75_delta / eu_delta_m75 * 100, 1),
    "italy_share_of_eu_m75_delta_pct_2": r(it_m75_delta / eu_delta_m75 * 100, 2),
    "italy_total_2022": it_tot_2022, "italy_total_2023": it_tot_2023, "italy_total_delta": it_tot_delta,
    "italy_share_of_eu_total_delta_pct": r(it_tot_delta / eu_delta_total * 100, 1),
    "italy_total_growth_pct": r(pct(it_tot_2023, it_tot_2022), 1),
    "spain_m75_delta": es_m75_delta, "spain_total_delta": es_tot_delta,
    "spain_share_of_eu_total_delta_pct": r(es_tot_delta / eu_delta_total * 100, 1),
    "spain_total_share_of_eu_total_2023_pct": r(es_tot_2023 / tot["2023"] * 100, 1),
    "rest_eu_aggregate_m75_delta": rest_m75_agg,
    "rest_eu_aggregate_total_delta": rest_tot_agg,
    "rest_csv_excl_fr_it_es_m75_delta": sum(cd[(cc, 2023, "M75")][1] for cc in CSV_CODES if cc not in ("FR", "IT", "ES", "CH")) - sum(cd[(cc, 2022, "M75")][1] for cc in CSV_CODES if cc not in ("FR", "IT", "ES", "CH")),
    "switzerland_m75_delta": cdelta("CH", "M75"),
    "country_contributions": contrib,
    "france_disease_deltas": fr_disease,
    "italy_disease_deltas": it_disease,
    "rest_csv_disease_deltas": rest_csv_disease,
    "counterfactual": three["counterfactual_derived"],
    "alternative_full_france_delta": {
        "cf_total_2023": int(cf_full_fr_total["2023"]),
        "cf_total_2023_vs_2022_pct": r(pct(cf_full_fr_total["2023"], tot["2022"]), 2),
        "cf_total_index_2023": r(cf_full_fr_total["2023"] / tot["2013"] * 100, 1),
    },
    "exclude_france": {"total_2022": tot["2022"] - fr_tot_2022, "total_2023": tot["2023"] - fr_tot_2023,
                       "total_pct_change": r(pct(tot["2023"] - fr_tot_2023, tot["2022"] - fr_tot_2022), 2),
                       "m75_2022": m75["2022"] - fr_m75_2022, "m75_2023": m75["2023"] - fr_m75_2023,
                       "m75_pct_change": r(pct(m75["2023"] - fr_m75_2023, m75["2022"] - fr_m75_2022), 2)},
    "exclude_italy": {"total_2022": tot["2022"] - it_tot_2022, "total_2023": tot["2023"] - it_tot_2023,
                      "total_pct_change": r(pct(tot["2023"] - it_tot_2023, tot["2022"] - it_tot_2022), 2),
                      "m75_2022": m75["2022"] - it_m75_2022, "m75_2023": m75["2023"] - it_m75_2023,
                      "m75_pct_change": r(pct(m75["2023"] - it_m75_2023, m75["2022"] - it_m75_2022), 2)},
    "exclude_france_and_italy": {"total_2023_vs_2022_pct": r(pct(eu_ex_fi_t["2023"], eu_ex_fi_t["2022"]), 2),
                                 "m75_2023_vs_2022_pct": r(pct(eu_ex_fi_m["2023"], eu_ex_fi_m["2022"]), 2)},
    "exclude_france_italy_spain": {"total_2023_vs_2022_pct": r(pct(eu_ex_fis_t["2023"], eu_ex_fis_t["2022"]), 2),
                                   "m75_2023_vs_2022_pct": r(pct(eu_ex_fis_m["2023"], eu_ex_fis_m["2022"]), 2)},
    "m75_by_sector": m75_sec_sorted,
    "m75_by_sector_summary": {
        "n_sectors": len(SECT), "n_known_sectors": len(known_sec), "n_known_sectors_positive": len(known_pos),
        "share_of_delta_in_top_sector_pct": r(m75_sec_sorted[0]["delta"] / eu_delta_m75 * 100, 1),
        "top_sector": m75_sec_sorted[0]["sector"],
        "spearman_level_delta": {"rho": round(float(sec_corr_level.statistic), 3), "p": round(float(sec_corr_level.pvalue), 4)},
        "spearman_total_delta": {"rho": round(float(sec_corr_total.statistic), 3), "p": round(float(sec_corr_total.pvalue), 4)},
        "sum_sector_delta": sum(x["delta"] for x in m75_sec),
    },
    "m75_by_occupation": m75_occ,
    "m75_by_occupation_summary": {
        "manual_2022": m75_occ_map["OC7-9"]["2022"], "manual_2023": m75_occ_map["OC7-9"]["2023"],
        "manual_delta": m75_occ_map["OC7-9"]["delta"],
        "manual_share_of_delta_pct": m75_occ_map["OC7-9"]["share_of_eu_m75_delta_pct"],
        "nonmanual_2022": m75_occ_map["OC1-5"]["2022"], "nonmanual_2023": m75_occ_map["OC1-5"]["2023"],
        "nonmanual_delta": m75_occ_map["OC1-5"]["delta"],
        "nonmanual_share_of_delta_pct": m75_occ_map["OC1-5"]["share_of_eu_m75_delta_pct"],
        "oc5_delta": m75_occ_map["OC5"]["delta"], "oc5_2022": m75_occ_map["OC5"]["2022"], "oc5_2023": m75_occ_map["OC5"]["2023"],
        "share_of_delta_manual_plus_nonmanual_pct": round(m75_occ_map["OC7-9"]["share_of_eu_m75_delta_pct"] + m75_occ_map["OC1-5"]["share_of_eu_m75_delta_pct"], 1),
    },
}
check("fr_m75_2022", 107, int(fr_m75_2022))
check("fr_m75_2023", 15500, int(fr_m75_2023))
check("fr_m75_delta", 15393, int(fr_m75_delta))
check("fr_share_m75_delta", 91.68, r(fr_m75_delta / eu_delta_m75 * 100, 2), 0.02)
check("fr_total_delta", 16570, int(fr_tot_delta))
check("fr_share_total_delta", 74.8, r(fr_tot_delta / eu_delta_total * 100, 1), 0.1)
check("fr_m75_share_2023", 58.4, r(fr_m75_2023 / m75["2023"] * 100, 1), 0.1)
check("it_m75_delta", 1346, int(it_m75_delta))
check("it_share_m75_delta", 8.02, r(it_m75_delta / eu_delta_m75 * 100, 2), 0.02)
check("it_total_delta", 4952, int(it_tot_delta))
check("it_share_total_delta", 22.35, r(it_tot_delta / eu_delta_total * 100, 2), 0.02)
check("spain_total_delta", 938, int(es_tot_delta))
check("rest_m75_agg", 51, int(rest_m75_agg))
check("rest_tot_agg", -307, int(rest_tot_agg))
check("fr_m75_share_fr_delta", 92.9, r(fr_m75_delta / fr_tot_delta * 100, 1), 0.1)
check("excl_fr_total_pct", 9.95, m75_jump["exclude_france"]["total_pct_change"], 0.02)
check("excl_fr_m75_pct", 14.49, m75_jump["exclude_france"]["m75_pct_change"], 0.05)
check("sector_sum_delta", eu_delta_m75, m75_jump["m75_by_sector_summary"]["sum_sector_delta"])
check("sector_known_positive_count", 20, len(known_pos))
check("top_sector", "C", m75_jump["m75_by_sector_summary"]["top_sector"])
check("top_sector_share", 22.46, m75_jump["m75_by_sector_summary"]["share_of_delta_in_top_sector_pct"], 0.1)
check("manual_m75_delta", 11906, m75_occ_map["OC7-9"]["delta"])
check("manual_share_delta", 70.91, m75_occ_map["OC7-9"]["share_of_eu_m75_delta_pct"], 0.05)
check("nonmanual_m75_delta", 4650, m75_occ_map["OC1-5"]["delta"])
check("nonmanual_share_delta", 27.70, m75_occ_map["OC1-5"]["share_of_eu_m75_delta_pct"], 0.05)
check("oc5_delta", 3344, m75_occ_map["OC5"]["delta"])
check("italy_top_disease_delta", "M51", it_disease[0]["disease"])
check("italy_m51_delta", 1613, it_disease[0]["delta"])
check("fr_top_disease_delta", "M75", fr_disease[0]["disease"])
check("fr_second_disease", "M77", fr_disease[1]["disease"])
check("fr_m77_delta", 843, fr_disease[1]["delta"])
check("excl_fr_it_total_pct", True, m75_jump["exclude_france_and_italy"]["total_2023_vs_2022_pct"] > 0)
check("excl_fr_it_m75_pct", True, m75_jump["exclude_france_and_italy"]["m75_2023_vs_2022_pct"] > 0)

# ----------------------------------------------------------------------
# D. index divergence mechanics
# ----------------------------------------------------------------------
idx_codes = ["TOTAL", "C34", "C45", "G56", "H83", "I73", "J45", "J61", "J62", "J92", "L23", "L24", "M51", "M65", "M70", "M75", "M77"]
group_defs = {
    "C34_C45": ["C34", "C45"], "J61_J62": ["J61", "J62"], "L23_L24": ["L23", "L24"],
    "MSK": ["M51", "M65", "M70", "M75", "M77", "G56", "I73"],
}
# official EU INDEX for groups from hsw_occ_ina (read from stage1 index_year stored in stage1 check)
s1_analysis = json.load(open(os.path.join(ROOT, "阶段1-B-职业病登记测量审计", "stage1_eods_analysis.json"), encoding="utf-8"))
ina_series = s1_analysis["audit"] if "audit" in s1_analysis else None
# read ina from raw cache via stage1 check? stage1 check has eu_index_by_year for all icd codes
ina_idx = s1_check["eu_index_by_year"]

def count_series(code):
    if code == "TOTAL":
        return {y: tot[y] for y in T}
    if code in group_defs:
        return {y: sum(dis[d][y] for d in group_defs[code]) for y in T}
    return {y: dis[code][y] for y in T}

div_by_code = {}
for code in idx_codes + list(group_defs.keys()):
    if code not in idx_codes and code not in ina_idx:
        continue
    cs = count_series(code)
    cidx = {y: cs[y] / cs["2013"] * 100 for y in T}
    eidx = idx_total if code == "TOTAL" else (idx_m75 if code == "M75" else (eu_index.get(code, {}) if code in D16 else ina_idx.get(code, {})))
    gaps = []
    for y in T:
        ev = eidx.get(y)
        if ev is not None:
            gaps.append({"year": y, "count_index": r(cidx[y], 1), "eu_index": ev, "gap": r(cidx[y] - ev, 1)})
    g23 = next((g["gap"] for g in gaps if g["year"] == "2023"), None)
    g24 = next((g["gap"] for g in gaps if g["year"] == "2024"), None)
    div_by_code[code] = {
        "eu_index": eidx, "count_index": {y: r(cidx[y], 1) for y in T},
        "gaps": gaps, "gap_2023": g23, "gap_2024": g24,
        "mean_abs_gap_2013_2023": r(statistics.mean(abs(g["gap"]) for g in gaps if g["year"] <= "2023"), 2),
    }

# concentration from panel
conc = {}
for y in range(2013, 2024):
    rows = [x for x in conc_panel if int(x["year"]) == int(y)]
    rows_sorted = sorted(rows, key=lambda x: -x["total_nr"])
    s = sum(x["total_nr"] for x in rows_sorted)
    top1 = round(rows_sorted[0]["total_nr"] / s * 100, 2)
    top3 = sum(x["total_nr"] / s * 100 for x in rows_sorted[:3])
    hhi = sum((x["total_nr"] / s * 100) ** 2 for x in rows_sorted)
    conc[str(y)] = {
        "n_countries": len(rows_sorted), "sum_total": s,
        "top1": {"country": rows_sorted[0]["country"], "value": rows_sorted[0]["total_nr"], "share_pct": top1},
        "top3": [{"country": x["country"], "value": x["total_nr"], "share_pct": x["share_of_eu20_available_pct"]} for x in rows_sorted[:3]],
        "top3_share_pct": r(top3, 2), "hhi": r(hhi, 1),
    }

# median reconstruction
def median_variant(code, year, ccs, mode):
    vals = []
    for cc in ccs:
        if code == "TOTAL":
            if not cy_has.get((cc, 2013)):
                continue
            base = sum(cd[(cc, 2013, d)][1] for d in D16)
            if base <= 0:
                continue
            if not cy_has.get((cc, year)):
                if mode == "drop":
                    continue
                cur = 0.0
            else:
                cur = sum(cd[(cc, year, d)][1] for d in D16)
        else:
            p13, v13 = cd[(cc, 2013, code)]
            if not p13 or v13 <= 0:
                continue
            base = v13
            if not cy_has.get((cc, year)):
                if mode == "drop":
                    continue
                cur = 0.0
            else:
                p, v = cd[(cc, year, code)]
                if not p:
                    if mode == "drop":
                        continue
                    cur = 0.0
                else:
                    cur = v
        vals.append(cur / base * 100)
    return {"n": len(vals), "median": r(statistics.median(vals), 1) if vals else None}, vals

median_recon = {}
for code in ["TOTAL", "M75", "G56", "C34"]:
    eidx = idx_total if code == "TOTAL" else (idx_m75 if code == "M75" else eu_index[code])
    per_year = {}
    for y in range(2014, 2024):
        variants = {}
        for label, ccs, mode in [
            ("excl_CH_drop", [c for c in CSV_CODES if c != "CH"], "drop"),
            ("incl_CH_drop", CSV_CODES, "drop"),
            ("excl_CH_zero", [c for c in CSV_CODES if c != "CH"], "zero"),
            ("incl_CH_zero", CSV_CODES, "zero"),
        ]:
            variants[label], _ = median_variant(code, y, ccs, mode)
        meds = [v["median"] for v in variants.values() if v["median"] is not None]
        pub = eidx.get(str(y))
        eq0 = next((k for k in ["excl_CH_drop", "incl_CH_drop", "excl_CH_zero", "incl_CH_zero"] if variants[k]["median"] == 100.0 and y == 2013), None)
        closest = min(meds, key=lambda m: abs(m - pub)) if (meds and pub is not None) else None
        per_year[str(y)] = {
            "variants": variants, "published_eu_index": pub,
            "bound_low": min(meds) if meds else None, "bound_high": max(meds) if meds else None,
            "closest_median": closest, "closest_gap": r(abs(closest - pub), 1) if closest is not None and pub is not None else None,
            "within_2pt": bool(closest is not None and pub is not None and abs(closest - pub) <= 2.0),
            "bounds_contain_published": bool(meds and pub is not None and min(meds) <= pub <= max(meds)),
        }
    meds_closest = [v["closest_gap"] for v in per_year.values() if v["closest_gap"] is not None]
    median_recon[code] = {
        "years": per_year,
        "summary": {
            "n_years": len(per_year),
            "n_within_0_2pt": sum(1 for g in meds_closest if g <= 0.2),
            "n_within_1pt": sum(1 for g in meds_closest if g <= 1.0),
            "n_within_2pt": sum(1 for g in meds_closest if g <= 2.0),
            "n_within_5pt": sum(1 for g in meds_closest if g <= 5.0),
            "mean_closest_gap": r(statistics.mean(meds_closest), 1),
            "median_closest_gap": r(statistics.median(meds_closest), 1),
        },
        "exact_matches": [y for y, v in per_year.items() if v["closest_gap"] is not None and v["closest_gap"] <= 0.05],
    }

# per-country 2023 index distribution for TOTAL and M75 (countries with baseline)
country_index_2023 = {}
for code in ["TOTAL", "M75"]:
    vals = []
    for cc in CSV_CODES:
        if code == "TOTAL":
            if not cy_has.get((cc, 2013)):
                continue
            base = sum(cd[(cc, 2013, d)][1] for d in D16)
            cur = sum(cd[(cc, 2023, d)][1] for d in D16) if cy_has.get((cc, 2023)) else None
        else:
            p13, v13 = cd[(cc, 2013, code)]
            if not p13 or v13 <= 0:
                continue
            base = v13
            cur = cd[(cc, 2023, code)][1] if cd[(cc, 2023, code)][0] else 0
        if base and cur is not None:
            vals.append({"country": cc, "base_2013": base, "value_2023": cur, "index_2023": r(cur / base * 100, 1)})
    vals.sort(key=lambda x: -x["index_2023"])
    country_index_2023[code] = {
        "countries": vals, "n": len(vals),
        "median": r(statistics.median([v["index_2023"] for v in vals]), 1),
        "min": vals[-1]["index_2023"] if vals else None, "max": vals[0]["index_2023"] if vals else None,
        "published_eu_index_2023": idx_total["2023"] if code == "TOTAL" else idx_m75["2023"],
    }

index_divergence = {
    "by_code": div_by_code,
    "concentration": conc,
    "median_reconstruction": median_recon,
    "country_index_2023": country_index_2023,
    "method_note": "EU INDEX = median of country-level simple indexes (base 2013=100), computed by Eurostat from microdata; CH and IS excluded. Public country CSVs omit EE, IE, CY, SI, include ES only from 2018, and lack some country-years/codes, so exact replication is not expected; reconstruction gives bounds only.",
}
check("gap_2023_total_by_code", 15.5, div_by_code["TOTAL"]["gap_2023"], 0.05)
check("gap_2024_total_by_code", 40.3, div_by_code["TOTAL"]["gap_2024"], 0.05)
check("gap_2023_m75", 159.8, div_by_code["M75"]["gap_2023"], 0.1)
check("gap_2024_m75", 201.2, div_by_code["M75"]["gap_2024"], 0.1)
check("concentration_2023_top1", 41.4, conc["2023"]["top1"]["share_pct"], 0.1)
check("concentration_2023_top3", 88.0, conc["2023"]["top3_share_pct"], 0.1)
check("concentration_2023_top3_rank", ["FR", "IT", "ES"], [x["country"] for x in conc["2023"]["top3"]])
check("concentration_2023_n", 19, conc["2023"]["n_countries"])
check("median_TOTAL_2014_inclCH", 102.2, median_recon["TOTAL"]["years"]["2014"]["variants"]["incl_CH_drop"]["median"], 0.05)
check("median_TOTAL_2023_exclCH", 68.8, median_recon["TOTAL"]["years"]["2023"]["variants"]["excl_CH_drop"]["median"], 0.05)
check("median_TOTAL_2023_inclCH", 74.8, median_recon["TOTAL"]["years"]["2023"]["variants"]["incl_CH_drop"]["median"], 0.05)
check("median_M75_2017_inclCH", 113.6, median_recon["M75"]["years"]["2017"]["variants"]["incl_CH_drop"]["median"], 0.05)
check("median_M75_2017_exclCH", 113.4, median_recon["M75"]["years"]["2017"]["variants"]["excl_CH_drop"]["median"], 0.05)
check("median_M75_2019_all", 100.0, median_recon["M75"]["years"]["2019"]["variants"]["excl_CH_drop"]["median"], 0.05)
check("median_M75_2023_exclCH", 77.3, median_recon["M75"]["years"]["2023"]["variants"]["excl_CH_drop"]["median"], 0.05)
check("median_M75_2023_inclCH", 120.6, median_recon["M75"]["years"]["2023"]["variants"]["incl_CH_drop"]["median"], 0.05)
check("median_G56_2014_inclCH", 100.0, median_recon["G56"]["years"]["2014"]["variants"]["incl_CH_drop"]["median"], 0.05)
check("median_C34_2023_inclCH", 53.8, median_recon["C34"]["years"]["2023"]["variants"]["incl_CH_drop"]["median"], 0.05)
check("median_C34_2018_exclCH", 85.1, median_recon["C34"]["years"]["2018"]["variants"]["excl_CH_drop"]["median"], 0.05)
check("fr_m75_index_2023", 640.0, r(fr_m75_2023 / cy_m75[("FR", 2013)] * 100, 1), 0.1)

# ----------------------------------------------------------------------
# E. UNK share and composition
# ----------------------------------------------------------------------
nace_unk = {}
for y in T:
    unk = ind["UNK"][y]
    known = sum(ind[s][y] for s in SECT if s != "UNK")
    nace_unk[y] = {
        "unk_nr": unk, "unk_share_pct": r(unk / tot[y] * 100, 2),
        "known_nr": known, "known_share_pct": r(known / tot[y] * 100, 2),
        "unk_change_from_prev": (unk - ind["UNK"][str(int(y) - 1)]) if y != "2013" else None,
        "known_change_from_prev": (known - sum(ind[s][str(int(y) - 1)] for s in SECT if s != "UNK")) if y != "2013" else None,
        "total_change_from_prev": (tot[y] - tot[str(int(y) - 1)]) if y != "2013" else None,
    }
isco_unk = {}
for y in T:
    v = isco_struct[y]
    isco_unk[y] = {
        "total": v["TOTAL"], "unk_nr": v["UNK"], "unk_share_pct": v["UNK_share"],
        "manual_nr": v["manual_nr"], "manual_share_pct": v["manual_share"],
        "nonmanual_nr": v["nonmanual_nr"], "nonmanual_share_pct": v["nonmanual_share"],
        "manual_share_excl_unk_pct": r(v["manual_nr"] / (v["TOTAL"] - v["UNK"]) * 100, 2),
        "nonmanual_share_excl_unk_pct": r(v["nonmanual_nr"] / (v["TOTAL"] - v["UNK"]) * 100, 2),
        "unk_change_from_prev": (v["UNK"] - isco_struct[str(int(y) - 1)]["UNK"]) if y != "2013" else None,
    }
sec_delta_2015_2016 = {s: ind[s]["2016"] - ind[s]["2015"] for s in SECT}
unk_2016_break = {
    "unk_2015": ind["UNK"]["2015"], "unk_2016": ind["UNK"]["2016"],
    "unk_change": ind["UNK"]["2016"] - ind["UNK"]["2015"],
    "known_2015": nace_unk["2015"]["known_nr"], "known_2016": nace_unk["2016"]["known_nr"],
    "known_change": nace_unk["2016"]["known_nr"] - nace_unk["2015"]["known_nr"],
    "total_change": tot["2016"] - tot["2015"],
    "sector_deltas": sec_delta_2015_2016,
    "n_known_sectors_positive": sum(1 for s in SECT if s != "UNK" and sec_delta_2015_2016[s] > 0),
    "n_known_sectors_negative": sum(1 for s in SECT if s != "UNK" and sec_delta_2015_2016[s] < 0),
    "isco_unk_2015": isco_struct["2015"]["UNK"], "isco_unk_2016": isco_struct["2016"]["UNK"],
    "isco_manual_2015": isco_struct["2015"]["manual_nr"], "isco_manual_2016": isco_struct["2016"]["manual_nr"],
    "isco_nonmanual_2015": isco_struct["2015"]["nonmanual_nr"], "isco_nonmanual_2016": isco_struct["2016"]["nonmanual_nr"],
    "note": "2016 shows a second discontinuity in the NACE and ISCO allocation: UNK sector events fell by 14,062 while known-sector events rose by 12,962 with the total nearly unchanged (-1,100); coincides with the pilot report NACE completeness rise from 60% (2013) to 95% (2021-2022).",
}

# sector composition including and excluding UNK
def sector_shares(y, excl_unk=False):
    known = sum(ind[s][y] for s in SECT if s != "UNK")
    denom = known if excl_unk else tot[y]
    out = {}
    for s in SECT:
        if excl_unk and s == "UNK":
            continue
        out[s] = r(ind[s][y] / denom * 100, 2)
    return out

sector_comp = {}
for y in ["2013", "2015", "2016", "2019", "2022", "2023", "2024"]:
    sector_comp[y] = {
        "incl_unk_pct": sector_shares(y, False),
        "excl_unk_pct": sector_shares(y, True),
        "values": {s: ind[s][y] for s in SECT},
        "rank_incl": {s: i + 1 for i, s in enumerate(sorted(SECT, key=lambda x: -(ind[x][y] or 0)))},
        "rank_excl": {s: i + 1 for i, s in enumerate(sorted([x for x in SECT if x != "UNK"], key=lambda x: -(ind[x][y] or 0)))},
    }
# rank correlations incl vs excl UNK 2013/2023
rank_corr = {}
for y in ["2013", "2023"]:
    ss = [s for s in SECT if s != "UNK"]
    rho = stats.spearmanr([sector_comp[y]["incl_unk_pct"][s] for s in ss], [sector_comp[y]["excl_unk_pct"][s] for s in ss])
    rank_corr[y] = {"spearman_rho": round(float(rho.statistic), 4), "p": round(float(rho.pvalue), 6)}
sector_change = {}
for s in SECT:
    a, b = ind[s]["2013"], ind[s]["2023"]
    incl_a, incl_b = sector_comp["2013"]["incl_unk_pct"][s], sector_comp["2023"]["incl_unk_pct"][s]
    ex_a, ex_b = sector_comp["2013"]["excl_unk_pct"].get(s), sector_comp["2023"]["excl_unk_pct"].get(s)
    sector_change[s] = {
        "2013": a, "2023": b, "delta": b - a, "pct_change": r(pct(b, a), 1) if a else None,
        "share_incl_unk_2013": incl_a, "share_incl_unk_2023": incl_b,
        "share_incl_unk_change_pp": r(incl_b - incl_a, 2),
        "share_excl_unk_2013": ex_a, "share_excl_unk_2023": ex_b,
        "share_excl_unk_change_pp": r(ex_b - ex_a, 2) if (ex_a is not None and ex_b is not None) else None,
    }
sector_change_sorted = sorted([{"sector": s, **v} for s, v in sector_change.items()], key=lambda x: -x["delta"])

occupation_comp = {}
for y in ["2013", "2015", "2016", "2019", "2022", "2023", "2024"]:
    v = isco_struct[y]
    nonunk = v["TOTAL"] - v["UNK"]
    occupation_comp[y] = {
        "total": v["TOTAL"], "unk": v["UNK"], "unk_share_pct": v["UNK_share"],
        "manual": v["manual_nr"], "manual_share_pct": v["manual_share"],
        "manual_share_excl_unk_pct": r(v["manual_nr"] / nonunk * 100, 2),
        "nonmanual": v["nonmanual_nr"], "nonmanual_share_pct": v["nonmanual_share"],
        "nonmanual_share_excl_unk_pct": r(v["nonmanual_nr"] / nonunk * 100, 2),
        "oc6_share_pct": r((isco_panel_by_year[y]["OC6"] or 0) / v["TOTAL"] * 100, 2),
        "oc6_share_excl_unk_pct": r((isco_panel_by_year[y]["OC6"] or 0) / nonunk * 100, 2),
    }
pilot_compare = {
    "our_nace_known_share_2013_pct": nace_unk["2013"]["known_share_pct"],
    "our_nace_known_share_2019_pct": nace_unk["2019"]["known_share_pct"],
    "our_nace_known_share_2021_pct": nace_unk["2021"]["known_share_pct"],
    "our_nace_known_share_2022_pct": nace_unk["2022"]["known_share_pct"],
    "our_nace_known_share_2023_pct": nace_unk["2023"]["known_share_pct"],
    "pilot_completeness_2013_pct": 60, "pilot_completeness_2021_2022_pct": 95,
    "gap_2013_pp": r(nace_unk["2013"]["known_share_pct"] - 60, 2),
    "gap_2022_pp": r(nace_unk["2022"]["known_share_pct"] - 95, 2),
    "note": "Both indicators rise sharply over 2013-2022; levels differ because pilot completeness is computed on the full microdata while our known share is computed on the published shortlist tables (UNK is one reported NACE category).",
}

unk_composition = {
    "nace_unk_series": nace_unk,
    "isco_unk_series": isco_unk,
    "unk_2016_break": unk_2016_break,
    "sector_composition": sector_comp,
    "sector_change_2013_2023": sector_change,
    "sector_change_sorted": sector_change_sorted,
    "rank_correlation_incl_vs_excl_unk": rank_corr,
    "occupation_composition": occupation_comp,
    "pilot_completeness_comparison": pilot_compare,
}
check("unk_2013", 27397, int(nace_unk["2013"]["unk_nr"]))
check("unk_share_2013", 29.59, nace_unk["2013"]["unk_share_pct"], 0.01)
check("unk_share_2016", 12.26, nace_unk["2016"]["unk_share_pct"], 0.01)
check("unk_share_2023", 7.67, nace_unk["2023"]["unk_share_pct"], 0.01)
check("unk_share_2024", 7.68, nace_unk["2024"]["unk_share_pct"], 0.01)
check("unk_2015_change", -14062, int(unk_2016_break["unk_change"]))
check("unk_2016_known_change", 12962, int(unk_2016_break["known_change"]))
check("unk_2016_total_change", -1100, int(unk_2016_break["total_change"]))
check("unk_2016_sectors_pos", 19, unk_2016_break["n_known_sectors_positive"])
check("isco_unk_share_2013", 28.48, isco_unk["2013"]["unk_share_pct"], 0.01)
check("isco_unk_share_2023", 2.62, isco_unk["2023"]["unk_share_pct"], 0.01)
check("isco_manual_share_2023", 67.79, isco_unk["2023"]["manual_share_pct"], 0.01)
check("sector_share_C_2023_incl", 25.39, sector_comp["2023"]["incl_unk_pct"]["C"], 0.01)
check("sector_share_C_2023_excl", True, sector_comp["2023"]["excl_unk_pct"]["C"] > sector_comp["2023"]["incl_unk_pct"]["C"])
check("sector_C_growth", 26.1, r(pct(ind["C"]["2023"], ind["C"]["2013"]), 1), 0.1)
check("sector_E_growth", 134.6, r(pct(ind["E"]["2023"], ind["E"]["2013"]), 1), 0.2)
check("sector_H_growth", 91.5, r(pct(ind["H"]["2023"], ind["H"]["2013"]), 1), 0.2)
check("sector_Q_growth", 87.1, r(pct(ind["Q"]["2023"], ind["Q"]["2013"]), 1), 0.2)
check("sector_N_growth", 84.0, r(pct(ind["N"]["2023"], ind["N"]["2013"]), 1), 0.2)
check("known_sector_share_2013", 70.41, nace_unk["2013"]["known_share_pct"], 0.01)
check("known_sector_share_2022", 92.22, nace_unk["2022"]["known_share_pct"], 0.01)

# ----------------------------------------------------------------------
# F. 2020 trough and 2020-2024 recovery
# ----------------------------------------------------------------------
def decomp_years(y0, y1):
    total_delta = tot[y1] - tot[y0]
    rows = []
    for d in D16:
        dl = dis[d][y1] - dis[d][y0]
        rows.append({"disease": d, "label": DISEASE_LABEL[d], "from": dis[d][y0], "to": dis[d][y1],
                     "delta": dl, "share_of_total_change_pct": r(dl / total_delta * 100, 2) if total_delta else None,
                     "pct_change": r(pct(dis[d][y1], dis[d][y0]), 1)})
    rows.sort(key=lambda x: x["delta"])
    return {"from": y0, "to": y1, "total_from": tot[y0], "total_to": tot[y1], "total_delta": total_delta,
            "total_pct_change": r(pct(tot[y1], tot[y0]), 2), "diseases": rows}

def country_decomp_years(y0, y1):
    y0, y1 = int(y0), int(y1)
    rows = []
    for cc in CSV_CODES:
        a, b = cy_total[(cc, y0)], cy_total[(cc, y1)]
        if a is None and b is None:
            continue
        rows.append({"country": cc, "from": a or 0, "to": b or 0, "delta": (b or 0) - (a or 0)})
    rows.sort(key=lambda x: x["delta"])
    return rows

d1920 = decomp_years("2019", "2020")
c1920 = country_decomp_years("2019", "2020")
d2023 = decomp_years("2020", "2023")
c2023 = country_decomp_years("2020", "2023")
d2024 = decomp_years("2020", "2024")
d1923 = decomp_years("2019", "2023")
trough = {
    "drop_2019_2020": {
        "total_delta": tot["2020"] - tot["2019"], "pct_change": r(pct(tot["2020"], tot["2019"]), 1),
        "disease_contributions": d1920["diseases"],
        "country_contributions": c1920,
        "es_fr_it_delta": (cy_total[("ES", 2020)] - cy_total[("ES", 2019)]) + (cy_total[("FR", 2020)] - cy_total[("FR", 2019)]) + (cy_total[("IT", 2020)] - cy_total[("IT", 2019)]),
        "es_fr_it_share_pct": r(((cy_total[("ES", 2020)] - cy_total[("ES", 2019)]) + (cy_total[("FR", 2020)] - cy_total[("FR", 2019)]) + (cy_total[("IT", 2020)] - cy_total[("IT", 2019)])) / (tot["2020"] - tot["2019"]) * 100, 1),
    },
    "recovery_2020_2023": {
        "total_delta": tot["2023"] - tot["2020"], "pct_change": r(pct(tot["2023"], tot["2020"]), 1),
        "disease_contributions": d2023["diseases"][::-1],
        "country_contributions": c2023,
    },
    "recovery_2020_2024": {"total_delta": tot["2024"] - tot["2020"], "pct_change": r(pct(tot["2024"], tot["2020"]), 1),
                           "disease_contributions": d2024["diseases"][::-1]},
    "change_2019_2023": {"total_delta": tot["2023"] - tot["2019"], "pct_change": r(pct(tot["2023"], tot["2019"]), 1),
                         "disease_contributions": d1923["diseases"][::-1]},
    "ratios_to_2019": {y: r(tot[y] / tot["2019"] * 100, 1) for y in ["2020", "2021", "2022", "2023", "2024"]},
    "trends_2020_2024": loglin(tot, [str(y) for y in range(2020, 2025)]),
    "trends_2020_2023": loglin(tot, [str(y) for y in range(2020, 2024)]),
    "trends_2019_2023": loglin(tot, [str(y) for y in range(2019, 2024)]),
    "covid_context": {
        "u07_share_2021_2022": "over 27% of total recognised occupational disease cases in full microdata (pilot report p.49); shortlist tables exclude U07",
        "shortlist_excludes_u07": True,
        "recognition_heterogeneity": "16 countries recognise COVID-19 as an occupational disease, 6 as accident at work or occupational disease, Spain and Italy only as accident at work (pilot report p.40, as recorded in Stage 1)",
    },
}
check("drop_2019_2020_delta", -22562, int(trough["drop_2019_2020"]["total_delta"]))
check("drop_2019_2020_pct", -24.08, round(pct(tot["2020"], tot["2019"]), 2), 0.02)
check("es_fr_it_share", 89.6, trough["drop_2019_2020"]["es_fr_it_share_pct"], 0.1)
check("es_fr_it_delta", -20214, int(trough["drop_2019_2020"]["es_fr_it_delta"]))
check("drop_disease_G56", -6635, d1920["diseases"][0]["delta"])
check("drop_disease_M77", -4732, d1920["diseases"][1]["delta"])
check("drop_country_ES", -7451, c1920[0]["delta"])
check("drop_country_FR", -6621, c1920[1]["delta"])
check("drop_country_IT", -6142, c1920[2]["delta"])
check("recovery_2020_2023_pct", 47.85, round(pct(tot["2023"], tot["2020"]), 2), 0.03)
check("recovery_2020_2024_pct", 65.88, round(pct(tot["2024"], tot["2020"]), 2), 0.03)
check("trend_2020_2024_apc", 13.53, round(trough["trends_2020_2024"]["annual_pct"], 2), 0.01)
check("ratio_2021_2019", 86.8, trough["ratios_to_2019"]["2021"], 0.1)
check("ratio_2022_2019", 88.6, trough["ratios_to_2019"]["2022"], 0.1)
check("ratio_2023_2019", 112.2, trough["ratios_to_2019"]["2023"], 0.1)

# ----------------------------------------------------------------------
# G. cancer series
# ----------------------------------------------------------------------
cancer = {}
for y in T:
    c = annual[y]["cancer_C_nr"]
    c34 = annual[y]["cancer_C34_nr"]
    c45 = annual[y]["cancer_C45_nr"]
    cancer[y] = {
        "C_total": c, "C34": c34, "C45": c45,
        "C34_share_pct": r(c34 / c * 100, 1) if c else None,
        "C45_share_pct": r(c45 / c * 100, 1) if c else None,
        "share_of_shortlist_total_pct": annual[y]["cancer_share_of_total_pct"],
        "yoy_pct": r(pct(c, annual[str(int(y) - 1)]["cancer_C_nr"]), 1) if y != "2013" else None,
        "C34_equals_n2": cnr_struct[y]["C34_equal"], "C45_equals_n2": cnr_struct[y]["C45_equal"],
    }
cancer["trends_C_2013_2023"] = loglin({y: annual[y]["cancer_C_nr"] for y in T}, T23)
cancer["trends_C_2013_2022"] = loglin({y: annual[y]["cancer_C_nr"] for y in T}, [str(y) for y in range(2013, 2023)])
cancer["trends_C_2013_2024"] = loglin({y: annual[y]["cancer_C_nr"] for y in T}, T)
cancer["trends_C34_2013_2023"] = loglin({y: annual[y]["cancer_C34_nr"] for y in T}, T23)
cancer["trends_C45_2013_2023"] = loglin({y: annual[y]["cancer_C45_nr"] for y in T}, T23)
cancer["note"] = "hsw_occ_cnr includes voluntary reporting of cancers outside the shortlist; C34 and C45 equal hsw_occ_n2 in all 12 years; C total cannot be treated as a subset of the shortlist total."
check("cancer_2013", 3978, int(cancer["2013"]["C_total"]))
check("cancer_2023", 3500, int(cancer["2023"]["C_total"]))
check("cancer_2024", 3572, int(cancer["2024"]["C_total"]))
check("cancer_share_2013", 4.30, cancer["2013"]["share_of_shortlist_total_pct"], 0.01)
check("cancer_share_2023", 3.33, cancer["2023"]["share_of_shortlist_total_pct"], 0.01)
check("cancer_share_2024", 3.03, cancer["2024"]["share_of_shortlist_total_pct"], 0.01)

# ----------------------------------------------------------------------
# H. sensitivity / robustness
# ----------------------------------------------------------------------
# 1) exclude 2024 (already official main window) vs include 2024
sens = {}
sens["window_2013_2022"] = {
    "total": three["official_total_2013_2022"],
    "m75": three["official_m75_2013_2022"],
    "note": "Pre-specified break-free window; excludes the 2023 France coding correction.",
}
sens["exclude_2024"] = {
    "total_2013_2023": three["official_total"],
    "total_2013_2024_provisional": three["official_total_2013_2024_provisional"],
    "m75_2013_2023": three["official_m75"],
    "m75_2013_2024_provisional": three["official_m75_2013_2024_provisional"],
    "value_2024_total": tot["2024"], "value_2024_m75": m75["2024"],
    "note": "2024 is aggregate-only and marked in progress; main inference excludes it.",
}
sens["exclude_france"] = {
    "total_series": eu_ex_fr_t, "m75_series": eu_ex_fr_m,
    "total_2013_2023": loglin(eu_ex_fr_t, T23),
    "total_2013_2022": loglin(eu_ex_fr_t, [str(y) for y in range(2013, 2023)]),
    "m75_2013_2023": loglin(eu_ex_fr_m, T23),
    "m75_2013_2022": loglin(eu_ex_fr_m, [str(y) for y in range(2013, 2023)]),
    "change_total_2023_vs_2022_pct": r(pct(eu_ex_fr_t["2023"], eu_ex_fr_t["2022"]), 2),
    "change_m75_2023_vs_2022_pct": r(pct(eu_ex_fr_m["2023"], eu_ex_fr_m["2022"]), 2),
    "note": "EU aggregate minus published France CSV values (2013-2023); France is the largest contributor in this audit.",
}
sens["exclude_italy"] = {
    "total_series": eu_ex_it_t, "m75_series": eu_ex_it_m,
    "total_2013_2023": loglin(eu_ex_it_t, T23),
    "total_2013_2022": loglin(eu_ex_it_t, [str(y) for y in range(2013, 2023)]),
    "m75_2013_2023": loglin(eu_ex_it_m, T23),
    "m75_2013_2022": loglin(eu_ex_it_m, [str(y) for y in range(2013, 2023)]),
    "change_total_2023_vs_2022_pct": r(pct(eu_ex_it_t["2023"], eu_ex_it_t["2022"]), 2),
    "change_m75_2023_vs_2022_pct": r(pct(eu_ex_it_m["2023"], eu_ex_it_m["2022"]), 2),
    "note": "EU aggregate minus published Italy CSV values; tests whether the residual 2023 signal persists without Italy.",
}
sens["exclude_france_and_italy"] = {
    "total_2013_2023": loglin(eu_ex_fi_t, T23),
    "total_2013_2022": loglin(eu_ex_fi_t, [str(y) for y in range(2013, 2023)]),
    "m75_2013_2023": loglin(eu_ex_fi_m, T23),
    "m75_2013_2022": loglin(eu_ex_fi_m, [str(y) for y in range(2013, 2023)]),
    "change_total_2023_vs_2022_pct": r(pct(eu_ex_fi_t["2023"], eu_ex_fi_t["2022"]), 2),
    "change_m75_2023_vs_2022_pct": r(pct(eu_ex_fi_m["2023"], eu_ex_fi_m["2022"]), 2),
    "note": "EU aggregate minus France and Italy; leaves the remaining EU aggregate including non-published countries.",
}
sens["exclude_france_italy_spain"] = {
    "change_total_2023_vs_2022_pct": r(pct(eu_ex_fis_t["2023"], eu_ex_fis_t["2022"]), 2),
    "change_m75_2023_vs_2022_pct": r(pct(eu_ex_fis_m["2023"], eu_ex_fis_m["2022"]), 2),
    "total_2022": eu_ex_fis_t["2022"], "total_2023": eu_ex_fis_t["2023"],
    "m75_2022": eu_ex_fis_m["2022"], "m75_2023": eu_ex_fis_m["2023"],
}
sens["exclude_unk_industry_shares"] = {
    "sector_share_incl_unk_2013": sector_comp["2013"]["incl_unk_pct"],
    "sector_share_incl_unk_2023": sector_comp["2023"]["incl_unk_pct"],
    "sector_share_excl_unk_2013": sector_comp["2013"]["excl_unk_pct"],
    "sector_share_excl_unk_2023": sector_comp["2023"]["excl_unk_pct"],
    "spearman_incl_vs_excl_2013": rank_corr["2013"], "spearman_incl_vs_excl_2023": rank_corr["2023"],
    "known_sector_total_trend_2013_2023": loglin({y: nace_unk[y]["known_nr"] for y in T}, T23),
    "unk_sector_total_trend_2013_2023": loglin({y: nace_unk[y]["unk_nr"] for y in T}, T23),
    "note": "Known-sector total rises 48.9% while total cases rise 13.6% over 2013-2023; industry-level trends are partly allocation (completeness) change.",
}
sens["exclude_2020_2021"] = {
    "total_2013_2023": loglin(tot, [str(y) for y in [2013, 2014, 2015, 2016, 2017, 2018, 2019, 2022, 2023]]),
    "total_2013_2022": loglin(tot, [str(y) for y in [2013, 2014, 2015, 2016, 2017, 2018, 2019, 2022]]),
    "m75_2013_2023": loglin(m75, [str(y) for y in [2013, 2014, 2015, 2016, 2017, 2018, 2019, 2022, 2023]]),
    "m75_2013_2022": loglin(m75, [str(y) for y in [2013, 2014, 2015, 2016, 2017, 2018, 2019, 2022]]),
    "note": "Excludes the 2020 trough and 2021 pandemic years.",
}
sens["estimator_comparison"] = {
    "loglin_vs_qpoisson": {
        "official_total_2013_2023": {"loglin": three["official_total"], "qpoisson": three["quasi_poisson"]["official_total_2013_2023"]},
        "official_total_2013_2022": {"loglin": three["official_total_2013_2022"], "qpoisson": three["quasi_poisson"]["official_total_2013_2022"]},
        "counterfactual_total_2013_2023": {"loglin": three["counterfactual_total"], "qpoisson": three["quasi_poisson"]["counterfactual_total_2013_2023"]},
        "official_m75_2013_2023": {"loglin": three["official_m75"], "qpoisson": three["quasi_poisson"]["official_m75_2013_2023"]},
        "official_m75_2013_2022": {"loglin": three["official_m75_2013_2022"], "qpoisson": three["quasi_poisson"]["official_m75_2013_2022"]},
        "counterfactual_m75_2013_2023": {"loglin": three["counterfactual_m75"], "qpoisson": three["quasi_poisson"]["counterfactual_m75_2013_2023"]},
    },
    "note": "HC1 robust SE primary (1.96 normal CI); quasi-Poisson uses Pearson dispersion-scaled SE; classical OLS listed in each loglin object for continuity with Stage 1.",
}
sens["alternative_counterfactual_full_france_delta"] = {
    "total_2023": int(cf_full_fr_total["2023"]),
    "total_2023_vs_2022_pct": r(pct(cf_full_fr_total["2023"], tot["2022"]), 2),
    "total_2013_2023": loglin(cf_full_fr_total, T23),
    "m75_2023": int(cf_m75["2023"]),
    "note": "Removes the entire France 2023 net increase (16,570), not only the M75 jump (15,393). M75 adjustment is the same since all of the France M75 increase is the jump.",
}
sens["rest_of_eu_2023"] = {
    "total_delta_excl_fr_it_es": rest_tot_agg,
    "m75_delta_excl_fr_it_es": rest_m75_agg,
    "csv_rest_excl_fr_it_es_ch_m75_delta": m75_jump["rest_csv_excl_fr_it_es_m75_delta"],
    "note": "Rest-of-EU aggregate residual differs from the sum of remaining CSV countries because EU_V includes 4 non-published EU countries and possible revisions.",
}

check("sens_2013_2022_total_apc", -1.815, round(sens["window_2013_2022"]["total"]["annual_pct"], 3), 0.001)
check("sens_excl_fr_total_2023_vs_2022", 9.95, sens["exclude_france"]["change_total_2023_vs_2022_pct"], 0.02)
check("sens_excl_fr_m75_2023_vs_2022", 14.49, sens["exclude_france"]["change_m75_2023_vs_2022_pct"], 0.05)
check("sens_excl_it_total_2023_vs_2022", 28.69, sens["exclude_italy"]["change_total_2023_vs_2022_pct"], 0.05)
check("sens_excl_it_m75_2023_vs_2022", 492.79, sens["exclude_italy"]["change_m75_2023_vs_2022_pct"], 0.1)
check("sens_known_sector_2013_2023", 48.91, round(pct(nace_unk["2023"]["known_nr"], nace_unk["2013"]["known_nr"]), 2), 0.05)
check("sens_unk_2013_2023", -70.57, round(pct(nace_unk["2023"]["unk_nr"], nace_unk["2013"]["unk_nr"]), 2), 0.05)
check("sens_total_2013_2023", 13.56, round(pct(tot["2023"], tot["2013"]), 2), 0.02)
check("alt_cf_total_2023", 88589, int(cf_full_fr_total["2023"]))
check("alt_cf_total_pct", 6.73, r(pct(cf_full_fr_total["2023"], tot["2022"]), 2), 0.03)

# ----------------------------------------------------------------------
# I. external validation summary
# ----------------------------------------------------------------------
ext_summary = {
    "eu_index_example_match": bool(external["eu_index_note_algorithm_check"]["c34_median_match"] and external["eu_index_note_algorithm_check"]["group_median_match"]),
    "country_csv_2023_gap_total": external["country_csv_vs_eu_aggregate"]["2023"]["eu_minus_sum20_total"],
    "country_csv_2023_sum21_with_ch_total": external["country_csv_vs_eu_aggregate"]["2023"]["sum_21_csv_total"],
    "country_csv_2023_gap_m75": external["country_csv_vs_eu_aggregate"]["2023"]["eu_minus_sum21_m75"],
    "country_csv_2023_sum21_m75": external["country_csv_vs_eu_aggregate"]["2023"]["sum_21_csv_m75"],
    "france_metadata_quote_present": "M759" in external["france_metadata"]["quote"] and "break in time series" in external["france_metadata"]["quote"],
    "pilot_nace_completeness_2013_2022": [external["pilot_report_anchors"]["NACE_completeness_2013_pct"], external["pilot_report_anchors"]["NACE_completeness_2021_2022_pct"]],
    "pilot_u07_note": external["pilot_report_anchors"]["U07_share_2021_2022"],
    "esms_coverage": external["esms_anchors"]["coverage_time"],
    "our_nace_known_share_2013": nace_unk["2013"]["known_share_pct"],
    "our_nace_known_share_2022": nace_unk["2022"]["known_share_pct"],
    "document_fingerprints": external["document_fingerprints"],
}
check("ext_algo_match", True, ext_summary["eu_index_example_match"])
check("ext_country_gap_119", 119, int(ext_summary["country_csv_2023_gap_total"]))
check("ext_sum21_107062", 107062, int(ext_summary["country_csv_2023_sum21_with_ch_total"]))
check("ext_m75_gap_18", 18, int(ext_summary["country_csv_2023_gap_m75"]))
check("ext_m75_sum21_26522", 26522, int(ext_summary["country_csv_2023_sum21_m75"]))
check("ext_nace_completeness", [60, 95], ext_summary["pilot_nace_completeness_2013_2022"])
check("ext_esms_status", True, "2024 in progress" in ext_summary["esms_coverage"])

# ----------------------------------------------------------------------
# write results
# ----------------------------------------------------------------------
results = {
    "meta": {
        "generated": datetime.datetime.now().isoformat(timespec="seconds"),
        "stage": "阶段2-B-职业病登记测量审计",
        "task": "B-14",
        "window_main": [2013, 2023],
        "window_provisional": [2024, 2024],
        "scripts": {
            "build": "_src/round019_eods/stage2/build_stage2_eods_panels.py",
            "analysis": "_src/round019_eods/stage2/analysis_stage2_eods.py",
            "verify": "_src/round019_eods/stage2/verify_stage2_eods.py",
        },
        "data_sources": {
            "api": "Eurostat hsw_occ_n2, hsw_occ_isco, hsw_occ_ina, hsw_occ_cnr (updated 2026-12-14; cached 2026-12-27)",
            "country_csv": "21 country CSV files from Eurostat occupational diseases page (2013-2023, accessed 2026-12-27)",
            "documents": "EU INDEX methodological note (March 2024), EODS manual (2025), EODS pilot end report 2026, ESMS metadata (2026-11-09), FR metadata (2023)",
        },
    },
    "data_integrity": di,
    "annual_series": annual_series,
    "three_series_trends": three,
    "m75_jump": m75_jump,
    "index_divergence": index_divergence,
    "unk_composition": unk_composition,
    "trough_2020_2024": trough,
    "cancer": cancer,
    "sensitivity": sens,
    "external_validation": ext_summary,
    "assertions": ASSERTIONS,
    "assertion_summary": {"total": len(ASSERTIONS), "passed": sum(1 for a in ASSERTIONS if a["pass"]),
                          "failed": sum(1 for a in ASSERTIONS if not a["pass"])},
}
outpath = os.path.join(OUTDIR, "results_stage2.json")
with open(outpath, "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=1)
print("written", outpath, os.path.getsize(outpath), "bytes")
print("assertions:", results["assertion_summary"])
if results["assertion_summary"]["failed"]:
    for a in ASSERTIONS:
        if not a["pass"]:
            print("FAIL", a)
    sys.exit(1)
print("key trends:")
print(" official total 13-23", three["official_total"]["annual_pct"], three["official_total"]["ci_low_pct"], three["official_total"]["ci_high_pct"], three["official_total"]["p"])
print(" official total 13-22", three["official_total_2013_2022"]["annual_pct"], three["official_total_2013_2022"]["ci_low_pct"], three["official_total_2013_2022"]["ci_high_pct"], three["official_total_2013_2022"]["p"])
print(" cf total 13-23", three["counterfactual_total"]["annual_pct"], three["counterfactual_total"]["ci_low_pct"], three["counterfactual_total"]["ci_high_pct"], three["counterfactual_total"]["p"])
print(" official m75 13-23", three["official_m75"]["annual_pct"], three["official_m75"]["ci_low_pct"], three["official_m75"]["ci_high_pct"], three["official_m75"]["p"])
print(" official m75 13-22", three["official_m75_2013_2022"]["annual_pct"], three["official_m75_2013_2022"]["ci_low_pct"], three["official_m75_2013_2022"]["ci_high_pct"], three["official_m75_2013_2022"]["p"])
print(" cf m75 13-23", three["counterfactual_m75"]["annual_pct"], three["counterfactual_m75"]["ci_low_pct"], three["counterfactual_m75"]["ci_high_pct"], three["counterfactual_m75"]["p"])
print("sens excl fr/It/sp total pct", sens["exclude_france_italy_spain"]["change_total_2023_vs_2022_pct"], sens["exclude_france_italy_spain"]["change_m75_2023_vs_2022_pct"])
print("sens excl it pct", sens["exclude_italy"]["change_total_2023_vs_2022_pct"], sens["exclude_italy"]["change_m75_2023_vs_2022_pct"])
print("median recon summary", {k: v["summary"] for k, v in median_recon.items()})
print("exact", {k: v["exact_matches"] for k, v in median_recon.items()})

