# -*- coding: utf-8 -*-
"""
B-14 / Stage 2 panel builder for round-019 candidate P1:
European Occupational Diseases Statistics (Eurostat hsw_occ_*) 2013-2023 measurement audit.

Reads the cached Eurostat JSON-stat files and 21 country CSV files (no network),
builds derived panels in 阶段2-B-职业病登记测量审计/, and writes build_meta.json,
external_validation.json.
"""
import os, sys, json, csv, hashlib, datetime, statistics, math
sys.stdout.reconfigure(encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
EODS = os.path.dirname(HERE)
ROOT = os.path.abspath(os.path.join(EODS, "..", ".."))
CACHE = os.path.join(EODS, "_cache")
OUTDIR = os.path.join(ROOT, "阶段2-B-职业病登记测量审计")
os.makedirs(OUTDIR, exist_ok=True)

sys.path.insert(0, EODS)
from eods_parse import load_dataset, get
from eods_country import load_all


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def r(x, nd=2):
    return None if x is None else round(float(x), nd)


T = [str(y) for y in range(2013, 2025)]
T23 = [str(y) for y in range(2013, 2024)]
D16 = ["C34", "C45", "G56", "H83", "I73", "J45", "J61", "J62", "J92", "L23", "L24", "M51", "M65", "M70", "M75", "M77"]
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
ISCO_LABEL = {
    "TOTAL": "All occupations",
    "OC1-5": "Managers, professionals, technicians, clerical and service/sales (aggregate)",
    "OC1": "Managers", "OC2": "Professionals", "OC3": "Technicians and associate professionals",
    "OC4": "Clerical support workers", "OC5": "Service and sales workers",
    "OC6": "Skilled agricultural, forestry and fishery workers",
    "OC7-9": "Craft, plant/machine operators and elementary occupations (aggregate)",
    "OC7": "Craft and related trades workers", "OC8": "Plant and machine operators and assemblers",
    "OC9": "Elementary occupations", "OC0": "Armed forces occupations",
    "UNK": "Not known / not reported",
}
EU27 = ["BE", "BG", "CZ", "DK", "EE", "IE", "ES", "FR", "HR", "IT", "CY", "LV", "LT", "LU", "HU", "MT", "NL", "AT", "PL", "RO", "SI", "SK", "FI", "SE"]
EU20 = [c for c in EU27 if c not in ("EE", "IE", "CY", "SI")]


def write_csv(name, header, rows):
    p = os.path.join(OUTDIR, name)
    with open(p, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    return {"file": name, "rows": len(rows), "sha256": sha256_file(p), "bytes": os.path.getsize(p)}


def main():
    n2 = load_dataset("hsw_occ_n2")
    isco = load_dataset("hsw_occ_isco")
    ina = load_dataset("hsw_occ_ina")
    cnr = load_dataset("hsw_occ_cnr")
    crow = load_all()
    CSV_CODES = sorted(crow)

    # ------------------------------------------------------------------
    # Base series
    # ------------------------------------------------------------------
    tot = {y: get(n2, freq="A", nace_r2="TOTAL", icd10="TOTAL", unit="NR", geo="EU_V", time=y) for y in T}
    tot_pc = {y: get(n2, freq="A", nace_r2="TOTAL", icd10="TOTAL", unit="PC", geo="EU_V", time=y) for y in T}
    m75 = {y: get(n2, freq="A", nace_r2="TOTAL", icd10="M75", unit="NR", geo="EU_V", time=y) for y in T}
    m75_pc = {y: get(n2, freq="A", nace_r2="TOTAL", icd10="M75", unit="PC", geo="EU_V", time=y) for y in T}
    dis = {d: {y: get(n2, freq="A", nace_r2="TOTAL", icd10=d, unit="NR", geo="EU_V", time=y) for y in T} for d in D16}
    dis_pc = {d: {y: get(n2, freq="A", nace_r2="TOTAL", icd10=d, unit="PC", geo="EU_V", time=y) for y in T} for d in D16}
    ind = {s: {y: get(n2, freq="A", nace_r2=s, icd10="TOTAL", unit="NR", geo="EU_V", time=y) for y in T} for s in SECT}
    m75s = {s: {y: get(n2, freq="A", nace_r2=s, icd10="M75", unit="NR", geo="EU_V", time=y) for y in T} for s in SECT}
    isc = {}
    isc_m75 = {}
    for y in T:
        isc[y] = {c: get(isco, freq="A", isco08=c, icd10="TOTAL", unit="NR", geo="EU_V", time=y) for c in isco["cats"]["isco08"]}
        isc_m75[y] = {c: get(isco, freq="A", isco08=c, icd10="M75", unit="NR", geo="EU_V", time=y) for c in isco["cats"]["isco08"]}
    idx = {c: {y: get(ina, freq="A", icd10=c, unit="I13", geo="EU_V", time=y) for y in T} for c in ina["cats"]["icd10"]}
    cn = {c: {y: get(cnr, freq="A", icd10=c, unit="NR", geo="EU_V", time=y) for y in T} for c in cnr["cats"]["icd10"]}

    # country helpers
    def c_rows(cc, y=None, code=None):
        return [(c, yr, icd, n) for c, yr, icd, n in crow[cc]
                if (y is None or yr == y) and (code is None or icd == code)]

    def cval(cc, y, code=None):
        return sum(n for _, _, _, n in c_rows(cc, y, code))

    def c_has_year(cc, y):
        return len(c_rows(cc, y)) > 0

    def c_has_code_any(cc, code):
        return len(c_rows(cc, None, code)) > 0

    # France M75 jump 2022->2023
    fr_m75_2022 = cval("FR", 2022, "M75")
    fr_m75_2023 = cval("FR", 2023, "M75")
    fr_m75_delta = fr_m75_2023 - fr_m75_2022
    cf_total_2023 = tot["2023"] - fr_m75_delta
    cf_m75_2023 = m75["2023"] - fr_m75_delta
    fr_total_2022 = cval("FR", 2022)
    fr_total_2023 = cval("FR", 2023)
    fr_total_delta = fr_total_2023 - fr_total_2022

    # ------------------------------------------------------------------
    # Panel 1: annual_year_panel.csv
    # ------------------------------------------------------------------
    annual_rows = []
    for y in T:
        yi = int(y)
        tot_v = tot[y]
        yoy = (tot_v / tot[str(yi - 1)] - 1) * 100 if y != "2013" else None
        m75_yoy = (m75[y] / m75[str(yi - 1)] - 1) * 100 if y != "2013" else None
        cidx = tot_v / tot["2013"] * 100
        m75_cidx = m75[y] / m75["2013"] * 100
        unk = ind["UNK"][y]
        known = sum(ind[s][y] or 0 for s in SECT if s != "UNK")
        isco_tot = isc[y]["TOTAL"]
        cf_tot = None
        cf_m75 = None
        cf_tidx = None
        cf_m75idx = None
        if y == "2023":
            cf_tot = cf_total_2023
            cf_m75 = cf_m75_2023
            cf_tidx = cf_total_2023 / tot["2013"] * 100
            cf_m75idx = cf_m75_2023 / m75["2013"] * 100
        annual_rows.append([
            y, 1 if y != "2024" else 0, tot_v, r(yoy, 2), r(cidx, 1), idx["TOTAL"][y],
            r(cidx - idx["TOTAL"][y], 1) if idx["TOTAL"][y] is not None else None,
            m75[y], r(m75_yoy, 2), r(m75_pc[y], 2), r(m75_cidx, 1), idx["M75"][y],
            r(m75_cidx - idx["M75"][y], 1) if idx["M75"][y] is not None else None,
            cf_tot, cf_m75, r(cf_tidx, 1), r(cf_m75idx, 1),
            unk, r(unk / tot_v * 100, 2), r(known / tot_v * 100, 2),
            isc[y]["UNK"], r(isc[y]["UNK"] / isco_tot * 100, 2),
            isc[y]["OC7-9"], r(isc[y]["OC7-9"] / isco_tot * 100, 2),
            cn["C"][y], cn["C34"][y], cn["C45"][y], r(cn["C"][y] / tot_v * 100, 2),
        ])
    meta_annual = write_csv("annual_year_panel.csv", [
        "year", "is_main_window_2013_2023", "total_nr", "total_yoy_pct", "count_index_2013", "eu_index_total",
        "gap_count_minus_index", "m75_nr", "m75_yoy_pct", "m75_pc", "m75_count_index_2013", "m75_eu_index",
        "m75_gap", "cf_total_nr_2023", "cf_m75_nr_2023", "cf_total_index_2013", "cf_m75_index_2013",
        "unk_sector_nr", "unk_sector_share_pct", "known_sector_share_pct",
        "isco_unk_nr", "isco_unk_share_pct", "isco_manual_nr", "isco_manual_share_pct",
        "cancer_C_nr", "cancer_C34_nr", "cancer_C45_nr", "cancer_share_of_total_pct"
    ], annual_rows)

    # ------------------------------------------------------------------
    # Panel 2: disease_year_panel.csv
    # ------------------------------------------------------------------
    disease_rows = []
    for d in D16:
        for y in T:
            nr = dis[d][y]
            cidx = nr / dis[d]["2013"] * 100 if dis[d]["2013"] else None
            eidx = idx.get(d, {}).get(y)
            cf = nr
            if d == "M75" and y == "2023":
                cf = cf_m75_2023
            if y == "2024":
                cf = None
            fr = cval("FR", int(y), d) if y != "2024" else None
            it = cval("IT", int(y), d) if y != "2024" else None
            disease_rows.append([
                d, DISEASE_LABEL[d], y, nr, dis_pc[d][y], r(nr / tot[y] * 100, 2),
                r(cidx, 1) if cidx is not None else None, eidx,
                r(cidx - eidx, 1) if (cidx is not None and eidx is not None) else None,
                cf, fr, it,
            ])
    meta_disease = write_csv("disease_year_panel.csv", [
        "disease", "label", "year", "nr", "pc", "share_pct", "count_index_2013", "eu_index",
        "gap_count_minus_index", "cf_nr", "france_nr", "italy_nr"
    ], disease_rows)

    # ------------------------------------------------------------------
    # Panel 3: industry_year_panel.csv
    # ------------------------------------------------------------------
    industry_rows = []
    for s in SECT:
        for y in T:
            nr = ind[s][y]
            known = sum(ind[x][y] or 0 for x in SECT if x != "UNK")
            share_excl = nr / known * 100 if (s != "UNK" and known) else None
            m = m75s[s][y]
            industry_rows.append([
                s, SECTOR_LABEL[s], y, nr, r(nr / tot[y] * 100, 2) if nr is not None else None,
                r(share_excl, 2) if share_excl is not None else None,
                m, r(m / nr * 100, 2) if (m is not None and nr) else None,
            ])
    meta_industry = write_csv("industry_year_panel.csv", [
        "sector", "label", "year", "nr", "share_of_total_pct", "share_excl_unk_pct",
        "m75_nr", "m75_share_of_sector_pct"
    ], industry_rows)

    # ------------------------------------------------------------------
    # Panel 4: occupation_year_panel.csv
    # ------------------------------------------------------------------
    occ_rows = []
    for y in T:
        for c in isco["cats"]["isco08"]:
            nr = isc[y][c]
            m = isc_m75[y][c]
            occ_rows.append([
                y, c, ISCO_LABEL[c], nr, r(nr / isc[y]["TOTAL"] * 100, 2) if nr is not None else None,
                m, r(m / isc_m75[y]["TOTAL"] * 100, 2) if (m is not None and isc_m75[y]["TOTAL"]) else None,
            ])
    meta_occ = write_csv("occupation_year_panel.csv", [
        "year", "isco08", "isco_label", "nr_total", "share_total_pct", "nr_m75", "share_m75_pct"
    ], occ_rows)

    # ------------------------------------------------------------------
    # Panel 5: country_year_panel.csv
    # ------------------------------------------------------------------
    country_rows = []
    for cc in CSV_CODES:
        has_m75_any = c_has_code_any(cc, "M75")
        years_present = sorted(set(yr for _, yr, _, _ in crow[cc]))
        y0, y1 = years_present[0], years_present[-1]
        for y in range(2013, 2024):
            has = c_has_year(cc, y)
            if has:
                total = cval(cc, y)
                n_icd = len(set(icd for _, _, icd, _ in c_rows(cc, y)))
                if has_m75_any:
                    m75v = cval(cc, y, "M75")
                    m75_rep = 1
                else:
                    m75v = None
                    m75_rep = 0
                sum20 = sum(cval(x, y) for x in EU20 if c_has_year(x, y))
                share20 = total / sum20 * 100 if (cc != "CH" and sum20) else None
            else:
                total = None
                n_icd = 0
                m75v = None
                m75_rep = 0
                share20 = None
            country_rows.append([
                cc, y, 1 if has else 0, total, m75v, n_icd,
                1 if 2013 in years_present else 0, 0 if cc == "CH" else 1,
                m75_rep, r(share20, 2) if share20 is not None else None,
                f"{y0}-{y1}" if has else ""
            ])
    meta_country = write_csv("country_year_panel.csv", [
        "country", "year", "has_rows", "total_nr", "m75_nr", "n_icd_codes",
        "has_2013_baseline", "is_eu_csv_country", "m75_reported", "share_of_eu20_csv_sum_pct", "csv_year_span"
    ], country_rows)

    # ------------------------------------------------------------------
    # Panel 5b: country_disease_year_panel.csv (21 countries x 11 years x 16 diseases)
    # ------------------------------------------------------------------
    cd_rows = []
    for cc in CSV_CODES:
        for y in range(2013, 2024):
            has_y = c_has_year(cc, y)
            for d in D16:
                present = len(c_rows(cc, y, d)) > 0
                v = cval(cc, y, d) if present else 0
                cd_rows.append([cc, y, d, 1 if present else 0, v, 1 if has_y else 0])
    meta_cd = write_csv("country_disease_year_panel.csv", [
        "country", "year", "disease", "cell_present", "nr", "has_year"
    ], cd_rows)

    # ------------------------------------------------------------------
    # Panel 6: country_concentration_panel.csv (EU20 countries with data, yearly)
    # ------------------------------------------------------------------
    conc_rows = []
    for y in range(2013, 2024):
        avail = [c for c in EU20 if c_has_year(c, y)]
        vals = {c: cval(c, y) for c in avail}
        s = sum(vals.values())
        ordered = sorted(vals.items(), key=lambda kv: -kv[1])
        rank = {c: i + 1 for i, (c, _) in enumerate(ordered)}
        for c in avail:
            conc_rows.append([y, c, vals[c], r(vals[c] / s * 100, 2), rank[c]])
    meta_conc = write_csv("country_concentration_panel.csv", [
        "year", "country", "total_nr", "share_of_eu20_available_pct", "rank"
    ], conc_rows)

    # ------------------------------------------------------------------
    # build_meta.json
    # ------------------------------------------------------------------
    cache_files = {}
    for stem in ["hsw_occ_n2", "hsw_occ_isco", "hsw_occ_ina", "hsw_occ_cnr"]:
        p = os.path.join(CACHE, stem + ".json")
        cache_files[stem + ".json"] = {"bytes": os.path.getsize(p), "sha256": sha256_file(p)}
    country_files = {}
    for cc in CSV_CODES:
        p = os.path.join(CACHE, "country_csv", cc + "-data.csv")
        country_files[cc + "-data.csv"] = {"bytes": os.path.getsize(p), "sha256": sha256_file(p)}
    doc_files = {}
    for fn, sub in [("EU_INDEX_note.pdf", ""), ("EODS_manual.pdf", ""), ("KS-01-26-014_pilot_report.pdf", ""),
                    ("hsw_occ_esms.html", ""), ("FR-metadata.xlsx", "country_meta")]:
        p = os.path.join(CACHE, sub, fn) if sub else os.path.join(CACHE, fn)
        doc_files[fn] = {"bytes": os.path.getsize(p), "sha256": sha256_file(p)}

    coverage = {}
    for cc in CSV_CODES:
        years = sorted(set(yr for _, yr, _, _ in crow[cc]))
        icds = sorted(set(icd for _, _, icd, _ in crow[cc]))
        coverage[cc] = {
            "years_present": years, "year_span": [years[0], years[-1]], "n_years": len(years),
            "missing_years_2013_2023": [y for y in range(2013, 2024) if y not in years],
            "n_icd_codes": len(icds), "missing_icd_from_16": [d for d in D16 if d not in icds],
            "m75_reported": c_has_code_any(cc, "M75"),
        }

    build_meta = {
        "generated": datetime.datetime.now().isoformat(timespec="seconds"),
        "stage": "阶段2-B-职业病登记测量审计",
        "task": "B-14",
        "window_main": [2013, 2023],
        "year_2024_status": "provisional aggregate only (API updated 2026-12-14; ESMS metadata 2026-11-09 says 2024 in progress; no country CSV beyond 2023)",
        "datasets": {
            "hsw_occ_n2": {"label": n2["label"], "updated": n2["updated"], "ids": n2["ids"], "sizes": n2["sizes"], "nonnull_cells": len(n2["records"])},
            "hsw_occ_isco": {"label": isco["label"], "updated": isco["updated"], "ids": isco["ids"], "sizes": isco["sizes"], "nonnull_cells": len(isco["records"])},
            "hsw_occ_ina": {"label": ina["label"], "updated": ina["updated"], "ids": ina["ids"], "sizes": ina["sizes"], "nonnull_cells": len(ina["records"])},
            "hsw_occ_cnr": {"label": cnr["label"], "updated": cnr["updated"], "ids": cnr["ids"], "sizes": cnr["sizes"], "nonnull_cells": len(cnr["records"])},
        },
        "input_fingerprints": {"api_json": cache_files, "country_csv": country_files, "documents": doc_files},
        "panels": {
            "annual_year_panel.csv": meta_annual,
            "disease_year_panel.csv": meta_disease,
            "industry_year_panel.csv": meta_industry,
            "occupation_year_panel.csv": meta_occ,
            "country_year_panel.csv": meta_country,
            "country_disease_year_panel.csv": meta_cd,
            "country_concentration_panel.csv": meta_conc,
        },
        "annual_totals_nr": tot,
        "annual_m75_nr": m75,
        "m75_counterfactual_2023": {"cf_total_nr": cf_total_2023, "cf_m75_nr": cf_m75_2023, "france_m75_delta": fr_m75_delta},
        "country_coverage": coverage,
        "country_csv_available": CSV_CODES,
        "eu27_missing_csv": ["EE", "IE", "CY", "SI"],
        "non_participating_ms": ["DE", "EL", "PT"],
        "key_facts": {
            "fr_metadata_quote": "The CNAM nomenclature of occupational diseases uses ICD, but with certain adaptations. Statistical processing enables the ICD nomenclature to be retrieved. An error in this processing was identified and corrected this year. This correction has been implemented for the year 2023, which reaffects cases from outisde the short list to the ICD code M759, provoking a break in time series.",
            "eu_index_note": "EU INDEX is a median of country indexes (base 2013=100); Switzerland (CH) and Iceland (IS) are not included (p.2); variations of absolute numbers do not have a direct impact on the median values and implicitly of EU INDEX (p.6).",
            "pilot_report_nace_completeness": "NACE completeness 60% in 2013 to 95% by 2021 and 2022 (p.31).",
            "pilot_report_u07": "U07 (COVID-19) absorbed over 27% of the total number of recognised occupational disease cases in 2021 and 2022 (p.49).",
            "pilot_report_participation": "24 EU Member States and Switzerland; Germany, Greece and Portugal currently not participating (p.28).",
            "pilot_report_lv_lu": "Latvia (joined 2016) and Luxembourg (joined 2017) are included in the EU INDEX with Eurostat estimates for missing years (p.24).",
            "pilot_report_covid_recognition": "Recognition of COVID-19 as occupational disease varied across countries (p.40); Spain and Italy recognise it only as an accident at work.",
        },
    }
    bm_path = os.path.join(OUTDIR, "build_meta.json")
    with open(bm_path, "w", encoding="utf-8") as f:
        json.dump(build_meta, f, ensure_ascii=False, indent=1)

    # ------------------------------------------------------------------
    # external_validation.json
    # ------------------------------------------------------------------
    # 1) EU INDEX note numeric example (March 2024, pp.3-6)
    c34 = {
        "Country 1": [46, 43, 37, 40], "Country 2": [139, 104, 80, 86],
        "Country 3": [5, None, 1, None], "Country 4": [None, None, None, 1],
        "Country 5": [23, 26, 9, 5], "Country 6": [49, 51, 60, 43],
        "Country 7": [None, None, None, None], "Country 8": [10, 8, 10, 6],
        "Country 9": [26, 39, 32, 26], "Country 10": [1055, 1013, 1139, 1046],
        "Country 11": [None, 3, 3, 2], "Country 12": [8, 15, 11, 11],
        "Country 13": [None, None, None, None], "Country 14": [306, 316, 259, 236],
    }
    c45 = {
        "Country 1": [70, 79, 64, 71], "Country 2": [285, 231, 238, 236],
        "Country 3": [None, None, None, None], "Country 4": [9, 17, 12, 20],
        "Country 5": [4, 6, 8, 11], "Country 6": [105, 87, 104, 101],
        "Country 7": [None, None, None, None], "Country 8": [16, 15, 10, 8],
        "Country 9": [60, 40, 46, 46], "Country 10": [405, 399, 393, 409],
        "Country 11": [7, 4, 10, 14], "Country 12": [5, 5, 7, None],
        "Country 13": [None, None, None, None], "Country 14": [600, 594, 591, 573],
    }
    published_c34_median = [100.0, 99.6, 92.3, 82.0]
    published_group_median = [100.0, 98.4, 92.3, 87.0]

    def example_index(counts):
        """Per EU INDEX note p.2-3: baseline 2013 required; missing later counts treated as 0 in example Table 2."""
        base = counts[0]
        if base is None or base == 0:
            return [None, None, None, None]
        out = [100.0]
        for k in range(1, 4):
            out.append((counts[k] if counts[k] is not None else 0) / base * 100)
        return out

    def example_median(countries, k):
        vals = []
        for c, counts in countries.items():
            ix = example_index(counts)
            if ix[k] is not None:
                vals.append(ix[k])
        vals.sort()
        n = len(vals)
        if n == 0:
            return None
        if n % 2 == 0:
            return (vals[n // 2 - 1] + vals[n // 2]) / 2
        return vals[n // 2]

    group = {c: [(c34[c][k] or 0) + (c45[c][k] or 0) if not (c34[c][k] is None and c45[c][k] is None) else None for k in range(4)]
             for c in c34}
    calc_c34_median = [example_median(c34, k) for k in range(4)]
    calc_group_median = [example_median(group, k) for k in range(4)]
    calc_c34_indexes = {c: example_index(v) for c, v in c34.items()}
    # check against published Table 2 values for selected country-years
    published_table2_check = {
        "Country 1 2016 == 87.0": abs(calc_c34_indexes["Country 1"][3] - 87.0) < 0.05,
        "Country 3 2014 == 0.0": abs(calc_c34_indexes["Country 3"][1] - 0.0) < 0.001,
        "Country 3 2015 == 20.0": abs(calc_c34_indexes["Country 3"][2] - 20.0) < 0.05,
        "Country 10 2014 == 96.0": abs(calc_c34_indexes["Country 10"][1] - 96.0) < 0.05,
        "Country 12 2014 == 187.5": abs(calc_c34_indexes["Country 12"][1] - 187.5) < 0.05,
        "Country 14 2016 == 77.1": abs(calc_c34_indexes["Country 14"][3] - 77.1) < 0.05,
    }
    algo_check = {
        "source": "EU INDEX methodological note (March 2024), Tables 1-5, pp.3-6",
        "c34_median_calculated": [round(x, 1) for x in calc_c34_median],
        "c34_median_published": published_c34_median,
        "c34_median_match": all(abs(calc_c34_median[k] - published_c34_median[k]) < 0.05 for k in range(4)),
        "group_c34_c45_median_calculated": [round(x, 1) for x in calc_group_median],
        "group_c34_c45_median_published": published_group_median,
        "group_median_match": all(abs(calc_group_median[k] - published_group_median[k]) < 0.05 for k in range(4)),
        "table2_examples": published_table2_check,
        "n_countries_with_baseline_c34": sum(1 for c in c34 if example_index(c34[c])[0] is not None),
    }

    # 2) country CSV sums vs EU aggregate
    country_vs_eu = {}
    for y in range(2013, 2024):
        s20 = sum(cval(c, y) for c in EU20)
        s21 = sum(cval(c, y) for c in CSV_CODES)
        m20 = sum(cval(c, y, "M75") for c in EU20)
        m21 = sum(cval(c, y, "M75") for c in CSV_CODES)
        country_vs_eu[str(y)] = {
            "EU_aggregate_total": tot[str(y)], "sum_21_csv_total": s21, "sum_20_eu_csv_total": s20,
            "eu_minus_sum20_total": tot[str(y)] - s20, "eu_minus_sum21_total": tot[str(y)] - s21,
            "EU_aggregate_m75": m75[str(y)], "sum_21_csv_m75": m21, "sum_20_eu_csv_m75": m20,
            "eu_minus_sum21_m75": m75[str(y)] - m21,
        }

    # 3) pilot report completeness vs NACE UNK share
    completeness = {}
    for y in ["2013", "2019", "2021", "2022", "2023"]:
        unk_share = ind["UNK"][y] / tot[y] * 100
        completeness[y] = {"unk_share_pct": round(unk_share, 2), "known_share_pct": round(100 - unk_share, 2)}

    external = {
        "generated": datetime.datetime.now().isoformat(timespec="seconds"),
        "stage": "阶段2-B-职业病登记测量审计",
        "eu_index_note_algorithm_check": algo_check,
        "country_csv_vs_eu_aggregate": country_vs_eu,
        "france_metadata": {
            "source_file": "FR-metadata.xlsx (Variables sheet Comments row, reference year 2023)",
            "quote": build_meta["key_facts"]["fr_metadata_quote"],
            "fr_m75_2013": cval("FR", 2013, "M75"), "fr_m75_2019": cval("FR", 2019, "M75"),
            "fr_m75_2022": fr_m75_2022, "fr_m75_2023": fr_m75_2023, "fr_m75_delta": fr_m75_delta,
            "fr_total_2022": fr_total_2022, "fr_total_2023": fr_total_2023, "fr_total_delta": fr_total_delta,
        },
        "pilot_report_anchors": {
            "NACE_completeness_2013_pct": 60, "NACE_completeness_2021_2022_pct": 95,
            "page": 31,
            "our_NACE_known_share": completeness,
            "difference_2013_pp": round(completeness["2013"]["known_share_pct"] - 60, 2),
            "difference_2022_pp": round(completeness["2022"]["known_share_pct"] - 95, 2),
            "U07_share_2021_2022": "over 27% of total recognised occupational disease cases in the full microdata (p.49); shortlist tables exclude U07",
            "COVID_recognition": "16 countries recognise COVID-19 as occupational disease, 6 as accident at work or occupational disease, Spain and Italy only as accident at work (p.40, as read in stage 1)",
            "participation": "24 EU Member States + Switzerland; Germany, Greece, Portugal do not participate (p.28)",
            "LV_LU_estimates": "Latvia (2016) and Luxembourg (2017) included in EU INDEX with Eurostat estimates for missing years (p.24)",
        },
        "esms_anchors": {
            "coverage_time": "2013-2023 (2024 in progress)",
            "metadata_last_update": "2026-11-09",
            "reference_area": "24 EU Member States + Switzerland",
            "voluntary": True,
            "geographical_comparability": "limited",
            "revision_effect": "revisions affected the total counts and percentages",
        },
        "eu_index_note_anchors": {
            "page_2": "EU INDEX is calculated as median of indexes; base year 2013=100; Switzerland (CH) and Iceland (IS) are not included.",
            "page_6": "EU INDEX is calculated for the diseases in the EODS short list and their selected groups, by year. EU INDEX is a median of country indexes. The variations of the absolute numbers do not have a direct impact on the median values and implicitly of EU INDEX.",
        },
        "malta_metadata_note": "MT-metadata.xlsx states: no recognised occupational disease cases were reported in Malta in 2023.",
        "document_fingerprints": doc_files,
    }
    ext_path = os.path.join(OUTDIR, "external_validation.json")
    with open(ext_path, "w", encoding="utf-8") as f:
        json.dump(external, f, ensure_ascii=False, indent=1)

    print("written panels, build_meta.json and external_validation.json to", OUTDIR)
    print("algo check c34", algo_check["c34_median_calculated"], "match", algo_check["c34_median_match"])
    print("algo check group", algo_check["group_c34_c45_median_calculated"], "match", algo_check["group_median_match"])
    print("device table2", published_table2_check)
    for k, v in [("annual", meta_annual), ("disease", meta_disease), ("industry", meta_industry),
                 ("occupation", meta_occ), ("country", meta_country), ("country_disease", meta_cd),
                 ("concentration", meta_conc)]:
        print(k, v["rows"], v["bytes"], v["sha256"])


if __name__ == "__main__":
    main()
