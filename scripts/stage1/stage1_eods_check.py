# -*- coding: utf-8 -*-
"""
B-13 / Stage 1 data check for round-019 candidate P1:
European Occupational Diseases Statistics (EODS, Eurostat hsw_occ_*) 2013-2024 measurement audit.

Reads cached Eurostat API JSON-stat files (hsw_occ_n2, hsw_occ_isco, hsw_occ_ina, hsw_occ_cnr)
and 21 published country CSV files, verifies totals, cross-breaks, percentages and unit consistency,
and writes stage1_eods_check.json to 阶段1-B-职业病登记测量审计/.
"""
import os, json, hashlib, datetime
from collections import defaultdict
from eods_parse import load_dataset, get
from eods_country import load_all

BASE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(BASE, "_cache")
OUTDIR = os.path.abspath(os.path.join(BASE, "..", "..", "阶段1-B-职业病登记测量审计"))
os.makedirs(OUTDIR, exist_ok=True)

def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def r2(x, nd=2):
    return None if x is None else round(x, nd)

def main():
    n2 = load_dataset("hsw_occ_n2")
    isco = load_dataset("hsw_occ_isco")
    ina = load_dataset("hsw_occ_ina")
    cnr = load_dataset("hsw_occ_cnr")
    T = n2["cats"]["time"]
    D = [c for c in n2["cats"]["icd10"] if c != "TOTAL"]
    S = [c for c in n2["cats"]["nace_r2"] if c != "TOTAL"]
    NACE_TOTAL = "TOTAL"
    GEO = "EU_V"

    issues = []
    # ---------- dataset structure ----------
    datasets = {}
    for stem, ds in [("hsw_occ_n2", n2), ("hsw_occ_isco", isco), ("hsw_occ_ina", ina), ("hsw_occ_cnr", cnr)]:
        exp = 1
        for s in ds["sizes"]:
            exp *= s
        datasets[stem] = {
            "label": ds["label"], "updated": ds["updated"], "id": ds["ids"], "sizes": ds["sizes"],
            "expected_cells": exp, "nonnull_cells": len(ds["records"]), "missing_cells": exp - len(ds["records"]),
            "categories": {k: ds["cats"][k] for k in ds["ids"]},
            "sha256_cache": sha256_file(os.path.join(CACHE, stem + ".json")),
        }

    # ---------- annual totals ----------
    annual_nr = {}
    annual_pc = {}
    for y in T:
        annual_nr[y] = get(n2, freq="A", nace_r2=NACE_TOTAL, icd10="TOTAL", unit="NR", geo=GEO, time=y)
        annual_pc[y] = get(n2, freq="A", nace_r2=NACE_TOTAL, icd10="TOTAL", unit="PC", geo=GEO, time=y)

    # ---------- cross-break consistency ----------
    sum_disease = {}      # sum of 16 diseases at nace TOTAL vs total
    sum_nace = {}         # sum of 22 sectors (excl TOTAL) at icd TOTAL vs total
    n_missing_cross = {}
    for y in T:
        s_d = sum(get(n2, freq="A", nace_r2=NACE_TOTAL, icd10=c, unit="NR", geo=GEO, time=y) or 0 for c in D)
        tot = annual_nr[y]
        sum_disease[y] = {"sum16": s_d, "total": tot, "diff": (s_d - tot) if (s_d is not None and tot is not None) else None}
        s_s = sum(get(n2, freq="A", nace_r2=s, icd10="TOTAL", unit="NR", geo=GEO, time=y) or 0 for s in S)
        sum_nace[y] = {"sum22": s_s, "total": tot, "diff": (s_s - tot) if (s_s is not None and tot is not None) else None}
        miss = []
        for s in S:
            for c in D:
                if get(n2, freq="A", nace_r2=s, icd10=c, unit="NR", geo=GEO, time=y) is None:
                    miss.append([s, c])
        n_missing_cross[y] = {"n_missing": len(miss), "cells_sample": miss[:10]}

    # ---------- percentage checks ----------
    pc_checks = {}
    for y in ["2013", "2019", "2023", "2024"]:
        sd = sum(get(n2, freq="A", nace_r2=NACE_TOTAL, icd10=c, unit="PC", geo=GEO, time=y) or 0 for c in D)
        ss = sum(get(n2, freq="A", nace_r2=s, icd10="TOTAL", unit="PC", geo=GEO, time=y) or 0 for s in S)
        # compare one PC cell to NR-derived share
        unk_nr = get(n2, freq="A", nace_r2="UNK", icd10="TOTAL", unit="NR", geo=GEO, time=y)
        unk_pc = get(n2, freq="A", nace_r2="UNK", icd10="TOTAL", unit="PC", geo=GEO, time=y)
        tot = annual_nr[y]
        pc_checks[y] = {
            "sum_PC_over_diseases": r2(sd, 1), "sum_PC_over_sectors": r2(ss, 1),
            "UNK_NR": unk_nr, "UNK_PC": unk_pc, "UNK_share_from_NR": r2(unk_nr / tot * 100, 2) if tot else None,
        }

    # ---------- ISCO checks ----------
    isco_series = {}
    isco_structure = {}
    for y in T:
        vals = {c: get(isco, freq="A", isco08=c, icd10="TOTAL", unit="NR", geo=GEO, time=y) for c in isco["cats"]["isco08"]}
        isco_series[y] = vals
        sub15 = sum(vals[c] or 0 for c in ["OC1", "OC2", "OC3", "OC4", "OC5"])
        sub79 = sum(vals[c] or 0 for c in ["OC7", "OC8", "OC9"])
        parts = (vals["OC1-5"] or 0) + (vals["OC6"] or 0) + (vals["OC7-9"] or 0) + (vals["OC0"] or 0) + (vals["UNK"] or 0)
        isco_structure[y] = {
            "TOTAL": vals["TOTAL"], "n2_total": annual_nr[y],
            "diff_vs_n2": (vals["TOTAL"] - annual_nr[y]) if vals["TOTAL"] is not None else None,
            "OC1-5_equals_sum": abs(sub15 - (vals["OC1-5"] or 0)),
            "OC7-9_equals_sum": abs(sub79 - (vals["OC7-9"] or 0)),
            "parts_sum": parts, "TOTAL_minus_parts": (vals["TOTAL"] - parts) if vals["TOTAL"] is not None else None,
            "UNK": vals["UNK"], "UNK_share": r2(vals["UNK"] / vals["TOTAL"] * 100, 2) if vals["TOTAL"] else None,
        }

    # ---------- CNR checks ----------
    cnr_series = {}
    cnr_comp_sum = {}
    cnr_vs_n2 = {}
    for y in T:
        vals = {c: get(cnr, freq="A", icd10=c, unit="NR", geo=GEO, time=y) for c in cnr["cats"]["icd10"]}
        cnr_series[y] = vals
        parts = sum(v for c, v in vals.items() if c != "C" and v is not None)
        cnr_comp_sum[y] = {"C": vals["C"], "sum_components": parts, "diff": (vals["C"] - parts) if vals["C"] is not None else None}
        cnr_vs_n2[y] = {
            "CNR_C34": vals.get("C34"), "N2_C34": get(n2, freq="A", nace_r2=NACE_TOTAL, icd10="C34", unit="NR", geo=GEO, time=y),
            "CNR_C45": vals.get("C45"), "N2_C45": get(n2, freq="A", nace_r2=NACE_TOTAL, icd10="C45", unit="NR", geo=GEO, time=y),
        }
        pc = sum(get(cnr, freq="A", icd10=c, unit="PC", geo=GEO, time=y) or 0 for c in cnr["cats"]["icd10"])
        cnr_comp_sum[y]["PC_sum"] = r2(pc, 1)

    # ---------- full series tables ----------
    disease_year = {d: {y: get(n2, freq="A", nace_r2=NACE_TOTAL, icd10=d, unit="NR", geo=GEO, time=y) for y in T} for d in D}
    industry_year = {s: {y: get(n2, freq="A", nace_r2=s, icd10="TOTAL", unit="NR", geo=GEO, time=y) for y in T} for s in S}
    index_year = {d: {y: get(ina, freq="A", icd10=d, unit="I13", geo=GEO, time=y) for y in T} for d in ina["cats"]["icd10"]}

    # M75 by sector
    m75_sector = {s: {y: get(n2, freq="A", nace_r2=s, icd10="M75", unit="NR", geo=GEO, time=y) for y in T} for s in S}

    # ---------- country files ----------
    crow = load_all()
    CSV_CODES = sorted(crow)
    expected_codes = ["AT", "BE", "BG", "CH", "CZ", "DK", "ES", "FI", "FR", "HR", "HU", "IT", "LT", "LU", "LV", "MT", "NL", "PL", "RO", "SE", "SK"]
    all_eu = ["BE", "BG", "CZ", "DK", "EE", "IE", "ES", "FR", "HR", "IT", "CY", "LV", "LT", "LU", "HU", "MT", "NL", "AT", "PL", "RO", "SI", "SK", "FI", "SE"]
    missing_csv_eu = [c for c in all_eu if c not in crow]
    D16 = ["C34", "C45", "G56", "H83", "I73", "J45", "J61", "J62", "J92", "L23", "L24", "M51", "M65", "M70", "M75", "M77"]

    country_meta = {}
    for cc in CSV_CODES:
        rows = crow[cc]
        years = sorted(set(x[1] for x in rows))
        icds = sorted(set(x[2] for x in rows))
        tot = {y: sum(n for c, yr, icd, n in rows if yr == y) for y in years}
        m75 = {y: sum(n for c, yr, icd, n in rows if yr == y and icd == "M75") for y in years}
        country_meta[cc] = {
            "rows": len(rows), "years": [years[0], years[-1]] if years else None,
            "n_years": len(years), "missing_years": [y for y in range(2013, 2024) if y not in years],
            "n_icd": len(icds), "missing_icd": [c for c in D16 if c not in icds],
            "total_2013": tot.get(2013), "total_2019": tot.get(2019), "total_2022": tot.get(2022), "total_2023": tot.get(2023),
            "m75_2019": m75.get(2019), "m75_2022": m75.get(2022), "m75_2023": m75.get(2023),
        }

    EU20 = [c for c in CSV_CODES if c != "CH"]
    country_vs_eu = {}
    for y in range(2013, 2024):
        s20 = sum(sum(n for c, yr, icd, n in crow[c] if yr == y) for c in EU20)
        s21 = sum(sum(n for c, yr, icd, n in crow[c] if yr == y) for c in CSV_CODES)
        eu = annual_nr[str(y)]
        country_vs_eu[str(y)] = {"EU_aggregate": eu, "sum_20_EU_csv": s20, "sum_21_with_CH": s21, "eu_minus_sum20": eu - s20}

    # France and Italy 2022->2023 disease decomposition
    def dget(cc, y, code):
        for c, yr, icd, n in crow[cc]:
            if yr == y and icd == code:
                return n
        return 0
    d23 = {}
    for cc in ["FR", "IT"]:
        d23[cc] = {code: {"2022": dget(cc, 2022, code), "2023": dget(cc, 2023, code),
                          "delta": dget(cc, 2023, code) - dget(cc, 2022, code)} for code in D16}

    # ---------- anomalies / issues ----------
    anomalies = []
    for y in T:
        if sum_disease[y]["diff"] not in (0, None):
            anomalies.append({"year": y, "kind": "sum_16_diseases_minus_total", "value": sum_disease[y]["diff"]})
        if sum_nace[y]["diff"] not in (0, None):
            anomalies.append({"year": y, "kind": "sum_22_sectors_minus_total", "value": sum_nace[y]["diff"]})
        if isco_structure[y]["diff_vs_n2"] not in (0, None):
            anomalies.append({"year": y, "kind": "isco_total_minus_n2_total", "value": isco_structure[y]["diff_vs_n2"]})
        if cnr_comp_sum[y]["diff"] not in (0, None):
            anomalies.append({"year": y, "kind": "cnr_C_minus_components", "value": cnr_comp_sum[y]["diff"]})
        for code in ["C34", "C45"]:
            if cnr_vs_n2[y]["CNR_" + code] != cnr_vs_n2[y]["N2_" + code]:
                anomalies.append({"year": y, "kind": "cnr_vs_n2_" + code,
                                  "cnr": cnr_vs_n2[y]["CNR_" + code], "n2": cnr_vs_n2[y]["N2_" + code]})

    issues.extend([
        "Eurostat ESMS metadata (last updated 2026-11-09) states coverage 2013-2023 with 2024 in progress, while the API JSON-stat files (updated 2026-12-14) return values for 2024; country CSV files and country profiles end at 2023. Main window is therefore 2013-2023, with 2024 treated as provisional aggregate-only.",
        "The API returns only geo=EU_V (no country dimension). Country-level detail is available only through 21 published country CSV files (2013-2023); EE, IE, CY and SI have no public CSV by national agreement (overview table), DE, EL and PT do not participate in EODS.",
        "Country CSV files omit some country-years/diseases (e.g. Spain CSV starts 2018, Denmark lacks 2021, Malta only 2014-2020; AT lacks M51/M65/M75; several countries omit individual ICD codes).",
        "Small cell suppression/confidentiality in the NACE x ICD cross-break leaves 29-42 missing cells per year.",
        "Sum of the 16 short-list diseases and sum of 22 NACE sectors equal the published TOTAL in most years but differ by 2-5 cases in 2013-2016 and +2 in 2019; consistent with disclosure rounding or small-cell suppression.",
        "The EU aggregate is not exactly the sum of the 20 EU countries with published CSV; residual gap ranges from -241 (2020) to +2,458 (2021) and +17,735 in 2013 (Spain CSV starts 2018), consistent with 4 non-published countries and/or estimates (LV, LU missing years).",
        "Statistics Explained pages (occupational diseases statistics, occupational cancers) returned a temporary unavailability notice on 2026-12-27; the EODS manual, EU INDEX methodological note, ESMS page, 2026 pilot report and country profiles were retrieved instead.",
    ])

    out = {
        "generated": datetime.datetime.now().isoformat(timespec="seconds"),
        "stage": "阶段1-B-职业病登记测量审计",
        "sources": {
            "ESMS": "https://ec.europa.eu/eurostat/cache/metadata/en/hsw_occ_esms.htm (metadata last update 2026-11-09)",
            "EU_INDEX_note": "https://ec.europa.eu/eurostat/cache/metadata/Annexes/hsw_occ_esms_an_EU_INDEX_methodological_note.pdf (March 2024)",
            "EODS_manual": "https://ec.europa.eu/eurostat/cache/metadata/Annexes/hsw_occ_esms_an_EODS_methodological_manual.pdf (2025 edition, doi:10.2785/6569732)",
            "pilot_report": "https://ec.europa.eu/eurostat/web/products-statistical-reports/w/ks-01-26-014 (2026 edition, doi:10.2785/4664744)",
            "country_profiles": "https://ec.europa.eu/eurostat/web/health/occupational-diseases (country profile PDFs and 21 country CSV files, accessed 2026-12-27)",
            "api": "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/hsw_occ_{n2,isco,ina,cnr}?format=JSON&lang=EN (accessed 2026-12-27; updated 2026-12-14)",
        },
        "datasets": datasets,
        "totals_by_year_NR": annual_nr,
        "totals_by_year_PC": annual_pc,
        "sum16_diseases_vs_total": sum_disease,
        "sum22_sectors_vs_total": sum_nace,
        "missing_cross_cells": n_missing_cross,
        "pc_checks": pc_checks,
        "disease_year_nr": disease_year,
        "industry_year_nr": industry_year,
        "m75_by_sector": m75_sector,
        "eu_index_by_year": index_year,
        "isco_series": isco_series,
        "isco_structure": isco_structure,
        "cnr_series": cnr_series,
        "cnr_components_sum": cnr_comp_sum,
        "cnr_vs_n2": cnr_vs_n2,
        "country_files": {
            "available": CSV_CODES, "missing_eu_csv": missing_csv_eu,
            "per_country": country_meta,
            "country_vs_eu_aggregate": country_vs_eu,
            "france_italy_2022_2023_by_disease": d23,
        },
        "anomalies": anomalies,
        "issues": issues,
    }
    outpath = os.path.join(OUTDIR, "stage1_eods_check.json")
    with open(outpath, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print("written", outpath, os.path.getsize(outpath), "bytes; anomalies", len(anomalies), "issues", len(issues))
    print("sha256", sha256_file(outpath))
    # console summary
    print("annual totals:", annual_nr)
    print("anomalies sample:", anomalies[:10])
    print("country gap:", {y: v["eu_minus_sum20"] for y, v in country_vs_eu.items()})

if __name__ == "__main__":
    main()
