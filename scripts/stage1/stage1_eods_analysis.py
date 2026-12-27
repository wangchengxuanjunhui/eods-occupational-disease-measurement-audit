# -*- coding: utf-8 -*-
"""
B-13 / Stage 1 analysis for round-019 candidate P1 (EODS 2013-2024 measurement audit).

Reads the check JSON output plus cached data and computes:
 - annual series, count index vs published EU INDEX divergence
 - log-linear trends (2013-2023, 2013-2019, 2019-2023, 2013-2024) with 95% CI
 - disease decomposition of annual changes (2022->2023, 2023->2024, 2019->2020, 2013->2023)
 - M75 shoulder-lesion jump attribution (France metadata correction; Italy; rest)
 - NACE sector and ISCO occupation composition and UNK share
 - country concentration and median-of-country-index reconstruction
 - cancer series
Writes stage1_eods_analysis.json and three CSV tables.
"""
import os, json, math, csv, statistics, datetime
import numpy as np
from scipy import stats

BASE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.path.abspath(os.path.join(BASE, "..", "..", "阶段1-B-职业病登记测量审计"))
CHECK = json.load(open(os.path.join(OUTDIR, "stage1_eods_check.json"), encoding="utf-8"))
from eods_country import load_all

T = [str(y) for y in range(2013, 2025)]
T23 = [str(y) for y in range(2013, 2024)]
D16 = ["C34", "C45", "G56", "H83", "I73", "J45", "J61", "J62", "J92", "L23", "24", "M51", "M65", "M70", "M75", "M77"]
D16 = ["C34", "C45", "G56", "H83", "I73", "J45", "J61", "J62", "J92", "L23", "L24", "M51", "M65", "M70", "M75", "M77"]
SECT = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "UNK"]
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

tot = {y: CHECK["totals_by_year_NR"][y] for y in T}
dis = CHECK["disease_year_nr"]
ind = CHECK["industry_year_nr"]
idx = CHECK["eu_index_by_year"]
m75s = CHECK["m75_by_sector"]
isco = CHECK["isco_series"]
cnr = CHECK["cnr_series"]
D = CHECK["datasets"]["hsw_occ_n2"]["categories"]["icd10"]

def pct(a, b):
    return (a / b - 1.0) * 100.0 if b else None

def r(x, nd=2):
    return None if x is None else round(float(x), nd)

# ---------- 1. annual series + count index vs EU index ----------
count_index = {y: tot[y] / tot["2013"] * 100.0 for y in T}
m75 = dis["M75"]
m75_count_index = {y: m75[y] / m75["2013"] * 100.0 for y in T}
annual_series = {}
for y in T:
    eu_idx = idx["TOTAL"][y]
    annual_series[y] = {
        "total": tot[y], "count_index": r(count_index[y], 1), "eu_index": eu_idx,
        "gap_count_minus_index": r(count_index[y] - eu_idx, 1) if eu_idx is not None else None,
        "yoy_pct": r(pct(tot[y], tot[str(int(y) - 1)]), 1) if y != "2013" else None,
        "m75": m75[y], "m75_share_pct": r(m75[y] / tot[y] * 100, 2),
        "m75_count_index": r(m75_count_index[y], 1), "m75_eu_index": idx["M75"][y],
        "m75_gap": r(m75_count_index[y] - idx["M75"][y], 1) if idx["M75"][y] is not None else None,
        "unk_sector": ind["UNK"][y], "unk_sector_share": r(ind["UNK"][y] / tot[y] * 100, 2),
        "cancer_C": cnr[y]["C"], "cancer_share_of_shortlist_pct": r(cnr[y]["C"] / tot[y] * 100, 2),
        "isco_manual_share": r(isco[y]["OC7-9"] / isco[y]["TOTAL"] * 100, 2),
        "isco_unk_share": r(isco[y]["UNK"] / isco[y]["TOTAL"] * 100, 2),
    }

# ---------- 2. log-linear trends ----------
def loglin(years, series):
    ys = np.array([int(y) for y in years], dtype=float)
    vals = np.array([series[y] for y in years], dtype=float)
    x = ys - ys[0]
    lv = np.log(vals)
    n = len(ys)
    slope, intercept, rval, pval, se = stats.linregress(x, lv)
    tcrit = stats.t.ppf(0.975, n - 2)
    lo = slope - tcrit * se
    hi = slope + tcrit * se
    return {
        "start": years[0], "end": years[-1], "n_years": n,
        "annual_pct_change": r((math.exp(slope) - 1) * 100, 2),
        "ci95_low_pct": r((math.exp(lo) - 1) * 100, 2),
        "ci95_high_pct": r((math.exp(hi) - 1) * 100, 2),
        "p_value": float(pval), "r_squared": r(rval ** 2, 3),
    }

trends = {
    "total_2013_2023": loglin(T23, tot),
    "total_2013_2019": loglin([str(y) for y in range(2013, 2020)], tot),
    "total_2019_2023": loglin([str(y) for y in range(2019, 2024)], tot),
    "total_2020_2023": loglin([str(y) for y in range(2020, 2024)], tot),
    "total_2013_2024": loglin(T, tot),
    "total_2013_2022": loglin([str(y) for y in range(2013, 2023)], tot),
    "total_2020_2024": loglin([str(y) for y in range(2020, 2025)], tot),
    "m75_2013_2022": loglin([str(y) for y in range(2013, 2023)], m75),
    "m75_2013_2023": loglin(T23, m75),
    "m75_2013_2024": loglin(T, m75),
    "m75_2013_2019": loglin([str(y) for y in range(2013, 2020)], m75),
}
# disease trends 2013-2023 and 2013-2022
disease_trends = {}
for d in D16:
    disease_trends[d] = {
        "2013_2023": loglin(T23, dis[d]),
        "2013_2022": loglin([str(y) for y in range(2013, 2023)], dis[d]),
        "n_2013": dis[d]["2013"], "n_2023": dis[d]["2023"], "n_2024": dis[d]["2024"],
        "pct_change_2013_2023": r(pct(dis[d]["2023"], dis[d]["2013"]), 1),
        "pct_change_2013_2024": r(pct(dis[d]["2024"], dis[d]["2013"]), 1),
    }

# ---------- 3. decompositions ----------
def decompose(y0, y1):
    total_delta = tot[y1] - tot[y0]
    rows = []
    for d in D16:
        dl = dis[d][y1] - dis[d][y0]
        rows.append({"disease": d, "label": DISEASE_LABEL[d], "from": dis[d][y0], "to": dis[d][y1],
                     "delta": dl, "share_of_total_change_pct": r(dl / total_delta * 100, 2) if total_delta else None,
                     "pct_change": r(pct(dis[d][y1], dis[d][y0]), 1)})
    rows.sort(key=lambda r: -r["delta"])
    return {"from": y0, "to": y1, "total_from": tot[y0], "total_to": tot[y1], "total_delta": total_delta,
            "total_pct_change": r(pct(tot[y1], tot[y0]), 1), "diseases": rows}

decomps = {
    "2022_2023": decompose("2022", "2023"),
    "2023_2024": decompose("2023", "2024"),
    "2019_2020": decompose("2019", "2020"),
    "2013_2023": decompose("2013", "2023"),
    "2013_2024": decompose("2013", "2024"),
}

# composition shares
composition = {}
for y in T:
    composition[y] = {d: r(dis[d][y] / tot[y] * 100, 2) for d in D16}

# ---------- 4. M75 jump attribution ----------
crow = load_all()
EU20 = [c for c in crow if c != "CH"]

def cval(cc, y, code=None):
    if code is None:
        return sum(n for c, yr, icd, n in crow[cc] if yr == y)
    return sum(n for c, yr, icd, n in crow[cc] if yr == y and icd == code)

# country contributions to EU total and M75 change 2022->2023
contrib = []
for cc in sorted(crow):
    d_total = cval(cc, 2023) - cval(cc, 2022)
    d_m75 = cval(cc, 2023, "M75") - cval(cc, 2022, "M75")
    contrib.append({"country": cc, "total_2022": cval(cc, 2022), "total_2023": cval(cc, 2023),
                    "delta_total": d_total, "delta_m75": d_m75,
                    "m75_2022": cval(cc, 2022, "M75"), "m75_2023": cval(cc, 2023, "M75")})
contrib.sort(key=lambda r: -r["delta_total"])
eu_delta_total = tot["2023"] - tot["2022"]
eu_delta_m75 = m75["2023"] - m75["2022"]
fr_delta_total = cval("FR", 2023) - cval("FR", 2022)
fr_delta_m75 = cval("FR", 2023, "M75") - cval("FR", 2022, "M75")
it_delta_total = cval("IT", 2023) - cval("IT", 2022)
it_delta_m75 = cval("IT", 2023, "M75") - cval("IT", 2022, "M75")
rest_delta_total = sum(c["delta_total"] for c in contrib if c["country"] not in ("FR", "IT"))
rest_delta_m75 = sum(c["delta_m75"] for c in contrib if c["country"] not in ("FR", "IT"))

# counterfactual excluding France's observed jump in M75 (all of the 2023 level above 2022 = break)
cf_total_2023 = tot["2023"] - fr_delta_m75
cf_m75_2023 = m75["2023"] - fr_delta_m75
cf_m75_excl_fr = m75["2023"] - cval("FR", 2023, "M75")
m75_excl_fr_2022 = m75["2022"] - cval("FR", 2022, "M75")

# M75 by sector 2022->2023
m75_sector_change = {}
for s in SECT:
    v22 = m75s[s]["2022"]; v23 = m75s[s]["2023"]
    if v22 is None and v23 is None:
        continue
    v22 = v22 or 0; v23 = v23 or 0
    m75_sector_change[s] = {"label": SECTOR_LABEL[s], "2022": v22, "2023": v23, "delta": v23 - v22,
                            "share_of_m75_delta_pct": r((v23 - v22) / eu_delta_m75 * 100, 2) if eu_delta_m75 else None,
                            "pct_change": r(pct(v23, v22), 1) if v22 else None}

# M75 by ISCO 2022/2023
m75_isco = {}
for y in ["2022", "2023", "2024"]:
    m75_isco[y] = {}
    for c in ["TOTAL", "OC1-5", "OC1", "OC2", "OC3", "OC4", "OC5", "OC6", "OC7-9", "OC7", "OC8", "OC9", "OC0", "UNK"]:
        # read from cached dataset via check unavailable; re-load
        pass

from eods_parse import load_dataset, get
iscods = load_dataset("hsw_occ_isco")
for y in ["2022", "2023", "2024"]:
    for c in iscods["cats"]["isco08"]:
        m75_isco[y][c] = get(iscods, freq="A", isco08=c, icd10="M75", unit="NR", geo="EU_V", time=y)

# ---------- 5. EU index vs count index mechanics ----------
divergence = {}
for code in ["TOTAL", "M75", "G56", "C34", "MSK", "M77", "M51", "H83"]:
    if code == "TOTAL":
        cidx = {y: tot[y] / tot["2013"] * 100 for y in T}
    elif code in dis:
        cidx = {y: dis[code][y] / dis[code]["2013"] * 100 for y in T}
    else:
        cidx = None
    divergence[code] = {
        "eu_index": idx[code],
        "count_index": {y: r(cidx[y], 1) for y in T} if cidx else None,
        "gap_2023": r(cidx["2023"] - idx[code]["2023"], 1) if cidx and idx[code]["2023"] is not None else None,
        "gap_2024": r(cidx["2024"] - idx[code]["2024"], 1) if cidx and idx[code]["2024"] is not None else None,
    }

# concentration of EU totals among countries (using 20 EU countries with CSV; plus EU aggregate denominator)
concentration = {}
for y in ["2013", "2018", "2019", "2022", "2023"]:
    vals = {cc: cval(cc, int(y)) for cc in EU20 if cval(cc, int(y)) > 0}
    s = sum(vals.values())
    ordered = sorted(vals.items(), key=lambda kv: -kv[1])
    concentration[y] = {
        "sum_20_EU": s,
        "top3": [{"country": k, "value": v, "share_of_sum20_pct": r(v / s * 100, 1)} for k, v in ordered[:3]],
        "top3_share_pct": r(sum(v for _, v in ordered[:3]) / s * 100, 1),
        "n_countries_with_value": len(vals),
    }

# partial median-of-country-indices reconstruction (with and without CH; drop missing vs zero for missing current year)
def has_val(cc, y, code):
    if code == "TOTAL":
        return any(yr == y for c, yr, icd, n in crow[cc])
    return any(yr == y and icd == code for c, yr, icd, n in crow[cc])

def country_index(cc, code, y, missing_mode="drop"):
    if not has_val(cc, 2013, code):
        return None
    if code == "TOTAL":
        b = cval(cc, 2013); cur = cval(cc, int(y))
    else:
        b = cval(cc, 2013, code); cur = cval(cc, int(y), code)
    if not b:
        return None
    if not has_val(cc, int(y), code):
        if missing_mode == "drop":
            return None
        cur = 0.0
    return cur / b * 100.0

median_recon = {}
for code in ["TOTAL", "M75", "G56", "C34"]:
    median_recon[code] = {}
    for y in T23[1:]:
        out = {}
        for label, ccs, mode in [
            ("excl_CH_drop_missing", [c for c in crow if c != "CH"], "drop"),
            ("incl_CH_drop_missing", list(crow), "drop"),
            ("excl_CH_zero_missing", [c for c in crow if c != "CH"], "zero"),
            ("incl_CH_zero_missing", list(crow), "zero"),
        ]:
            ix = [country_index(cc, code, y, mode) for cc in ccs]
            ix = [v for v in ix if v is not None]
            out[label] = {"n": len(ix), "median": r(statistics.median(ix), 1) if ix else None}
        out["published_eu_index"] = idx[code][y]
        median_recon[code][y] = out

# ---------- 6. sector / occupation composition ----------
sector_share = {}
for y in ["2013", "2019", "2022", "2023", "2024"]:
    sector_share[y] = {s: {"value": ind[s][y], "share_pct": r(ind[s][y] / tot[y] * 100, 2)} for s in SECT}
sector_change_2013_2023 = {}
for s in SECT:
    a, b = ind[s]["2013"], ind[s]["2023"]
    sector_change_2013_2023[s] = {"2013": a, "2023": b, "delta": b - a, "pct_change": r(pct(b, a), 1) if a else None}

occupation_2023 = {c: {"value": isco["2023"][c], "share_pct": r(isco["2023"][c] / isco["2023"]["TOTAL"] * 100, 2)} for c in iscods["cats"]["isco08"]}
occupation_change_2013_2023 = {c: {"2013": isco["2013"][c], "2023": isco["2023"][c], "delta": isco["2023"][c] - isco["2013"][c],
                                     "pct_change": r(pct(isco["2023"][c], isco["2013"][c]), 1) if isco["2013"][c] else None}
                                 for c in iscods["cats"]["isco08"]}

# ---------- 7. cancer series ----------
cancer = {}
for y in T:
    c = cnr[y]["C"]
    cancer[y] = {
        "C_total": c, "C34": cnr[y]["C34"], "C45": cnr[y]["C45"],
        "share_C34_pct": r(cnr[y]["C34"] / c * 100, 1) if c else None,
        "share_C45_pct": r(cnr[y]["C45"] / c * 100, 1) if c else None,
        "share_of_shortlist_pct": r(c / tot[y] * 100, 2),
        "msd_sum_C34_C45": cnr[y]["C34"] + cnr[y]["C45"],
        "yoy_pct": r(pct(c, cnr[str(int(y) - 1)]["C"]), 1) if y != "2013" else None,
    }

out = {
    "generated": datetime.datetime.now().isoformat(timespec="seconds"),
    "stage": "阶段1-B-职业病登记测量审计",
    "annual_series": annual_series,
    "trends": trends,
    "disease_trends": disease_trends,
    "decompositions": decomps,
    "composition_pct": composition,
    "m75_jump": {
        "eu_m75_2022": m75["2022"], "eu_m75_2023": m75["2023"], "eu_m75_2024": m75["2024"],
        "eu_m75_delta_2022_2023": eu_delta_m75, "eu_m75_pct_change": r(pct(m75["2023"], m75["2022"]), 1),
        "eu_total_delta_2022_2023": eu_delta_total,
        "france_m75_2022": cval("FR", 2022, "M75"), "france_m75_2023": cval("FR", 2023, "M75"),
        "france_m75_delta": fr_delta_m75,
        "france_share_of_eu_m75_delta_pct": r(fr_delta_m75 / eu_delta_m75 * 100, 1),
        "france_total_delta": fr_delta_total,
        "france_share_of_eu_total_delta_pct": r(fr_delta_total / eu_delta_total * 100, 1),
        "italy_m75_delta": it_delta_m75, "italy_share_of_eu_m75_delta_pct": r(it_delta_m75 / eu_delta_m75 * 100, 1),
        "italy_total_delta": it_delta_total, "italy_share_of_eu_total_delta_pct": r(it_delta_total / eu_delta_total * 100, 1),
        "rest_m75_delta": rest_delta_m75, "rest_total_delta": rest_delta_total,
        "counterfactual_eu_total_2023_excl_fr_m75_jump": cf_total_2023,
        "counterfactual_eu_total_2023_pct_vs_2022": r(pct(cf_total_2023, tot["2022"]), 1),
        "counterfactual_eu_m75_2023_excl_fr_jump": cf_m75_2023,
        "counterfactual_eu_m75_2023_pct_vs_2022": r(pct(cf_m75_2023, m75["2022"]), 1),
        "eu_m75_excl_france_2023": cf_m75_excl_fr, "eu_m75_excl_france_2022": m75_excl_fr_2022,
        "eu_m75_excl_france_pct_change": r(pct(cf_m75_excl_fr, m75_excl_fr_2022), 1),
        "france_m75_share_of_eu_m75_2023_pct": r(cval("FR", 2023, "M75") / m75["2023"] * 100, 1),
        "france_total_share_of_eu_total_2023_pct": r(cval("FR", 2023) / tot["2023"] * 100, 1),
        "country_contributions": contrib,
        "m75_by_sector_change": m75_sector_change,
        "m75_by_isco": m75_isco,
    },
    "divergence": divergence,
    "concentration": concentration,
    "median_reconstruction": median_recon,
    "sector_share": sector_share,
    "sector_change_2013_2023": sector_change_2013_2023,
    "occupation_2023": occupation_2023,
    "occupation_change_2013_2023": occupation_change_2013_2023,
    "cancer": cancer,
    "notes": [
        "EU aggregate 2023 = 105,159; France metadata 2023 says a CNAM-to-ICD processing error was corrected for reference year 2023 and reassigned cases from outside the short list to ICD code M759, provoking a break in time series. France M75 2022=107, 2023=15,500.",
        "EU INDEX is a median of country indexes (base 2013=100), not a ratio of EU aggregate counts (EU INDEX methodological note, March 2024), so aggregate count changes driven by a few large countries do not map one-to-one onto the index.",
        "Country CSV files end at 2023; 2024 is aggregate-only at the time of extraction (API updated 2026-12-14; ESMS metadata says 2024 in progress).",
    ],
}

with open(os.path.join(OUTDIR, "stage1_eods_analysis.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)

# ---------- CSV tables ----------
def write_csv(name, header, rows):
    p = os.path.join(OUTDIR, name)
    with open(p, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)

write_csv("eods_annual_series.csv",
          ["year", "total_nr", "count_index_2013", "eu_index_total", "gap_count_minus_index", "yoy_pct",
           "m75_nr", "m75_share_pct", "m75_count_index", "m75_eu_index", "unk_sector_nr", "unk_sector_share_pct",
           "cancer_C_nr", "isco_manual_share_pct", "isco_unk_share_pct"],
          [[y, annual_series[y]["total"], annual_series[y]["count_index"], annual_series[y]["eu_index"],
            annual_series[y]["gap_count_minus_index"], annual_series[y]["yoy_pct"], annual_series[y]["m75"],
            annual_series[y]["m75_share_pct"], annual_series[y]["m75_count_index"], annual_series[y]["m75_eu_index"],
            annual_series[y]["unk_sector"], annual_series[y]["unk_sector_share"], annual_series[y]["cancer_C"],
            annual_series[y]["isco_manual_share"], annual_series[y]["isco_unk_share"]] for y in T])

_n2 = load_dataset("hsw_occ_n2")
write_csv("eods_disease_year.csv",
          ["disease", "label", "year", "nr", "pc", "eu_index"],
          [[d, DISEASE_LABEL[d], y, dis[d][y],
            get(_n2, freq="A", nace_r2="TOTAL", icd10=d, unit="PC", geo="EU_V", time=y),
            idx.get(d, {}).get(y)]
           for d in D16 for y in T])

write_csv("eods_industry_year.csv",
          ["sector", "label", "year", "nr", "share_of_total_pct", "m75_nr"],
          [[s, SECTOR_LABEL[s], y, ind[s][y], round(ind[s][y] / tot[y] * 100, 2) if tot[y] else None, m75s[s][y]]
           for s in SECT for y in T])

write_csv("eods_country_year.csv",
          ["country", "year", "total_nr", "m75_nr"],
          [[cc, y, cval(cc, y), cval(cc, y, "M75")] for cc in sorted(crow) for y in range(2013, 2024)])

print("written analysis json and 4 CSV tables to", OUTDIR)
print(json.dumps({
    "trends_total_2013_2023": trends["total_2013_2023"],
    "trends_total_2013_2019": trends["total_2013_2019"],
    "trends_total_2019_2023": trends["total_2019_2023"],
    "decomp_2022_2023_top5": decomps["2022_2023"]["diseases"][:5],
    "decomp_2023_2024_top5": decomps["2023_2024"]["diseases"][:5],
    "m75_jump_key": {k: out["m75_jump"][k] for k in ["france_m75_delta", "france_share_of_eu_m75_delta_pct",
                                                       "france_total_delta", "france_share_of_eu_total_delta_pct",
                                                       "italy_m75_delta", "italy_share_of_eu_m75_delta_pct",
                                                       "counterfactual_eu_total_2023_excl_fr_m75_jump",
                                                       "counterfactual_eu_total_2023_pct_vs_2022",
                                                       "counterfactual_eu_m75_2023_excl_fr_jump",
                                                       "counterfactual_eu_m75_2023_pct_vs_2022",
                                                       "eu_m75_excl_france_pct_change"]},
    "divergence_TOTAL": out["divergence"]["TOTAL"],
    "concentration_2023": out["concentration"]["2023"],
    "median_recon_M75_2023": median_recon["M75"]["2023"],
    "median_recon_TOTAL_2023": median_recon["TOTAL"]["2023"],
}, ensure_ascii=False, indent=1))
