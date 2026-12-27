# -*- coding: utf-8 -*-
"""
B-13 / Stage 1 validation for round-019 candidate P1 (EODS measurement audit, hsw_occ_*).

Anchors the main data findings against official EODS documents and national metadata:
 - EU INDEX methodological note (March 2024)
 - EODS methodological manual (2025 edition, doi:10.2785/6569732)
 - EODS pilot project report 2017-2025 (2026 edition, doi:10.2785/4664744)
 - Eurostat ESMS metadata (last update 2026-11-09)
 - France EODS metadata 2023 (CNAM-to-ICD correction, M759)
 - Italy EODS metadata 2023
 - 21 published country CSV files vs EU aggregate
Writes stage1_eods_validation.json.
"""
import os, re, json, hashlib, datetime
import openpyxl
from eods_country import load_all

BASE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(BASE, "_cache")
OUTDIR = os.path.abspath(os.path.join(BASE, "..", "..", "阶段1-B-职业病登记测量审计"))
CHECK = json.load(open(os.path.join(OUTDIR, "stage1_eods_check.json"), encoding="utf-8"))
AN = json.load(open(os.path.join(OUTDIR, "stage1_eods_analysis.json"), encoding="utf-8"))

def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def pages(stem):
    t = open(os.path.join(CACHE, stem + ".txt"), encoding="utf-8").read()
    parts = re.split(r"===== PAGE (\d+) =====", t)
    return {int(parts[i]): parts[i + 1] for i in range(1, len(parts), 2)}

def find_pages(stem, phrase):
    norm = lambda s: re.sub(r"\s+", " ", s).strip().lower()
    pg = pages(stem)
    return [n for n, txt in pg.items() if norm(phrase) in norm(txt)]

def quote_on_page(stem, phrase):
    norm = lambda s: re.sub(r"\s+", " ", s).strip()
    pg = pages(stem)
    for n, txt in pg.items():
        i = norm(txt).lower().find(norm(phrase).lower())
        if i >= 0:
            s = norm(txt)
            return {"page": n, "snippet": s[max(0, i - 150):i + len(norm(phrase)) + 150]}
    return None

out = {"generated": datetime.datetime.now().isoformat(timespec="seconds"), "stage": "阶段1-B-职业病登记测量审计/Documents"}

# ---------- document inventory ----------
files = ["EU_INDEX_note.pdf", "EODS_manual.pdf", "COVID_note.pdf", "KS-01-26-014_pilot_report.pdf"]
out["documents"] = {}
for fn in files:
    p = os.path.join(CACHE, fn)
    out["documents"][fn] = {"bytes": os.path.getsize(p), "sha256": sha256_file(p)}

# ESMS html
p = os.path.join(CACHE, "hsw_occ_esms.html")
esms_text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", open(p, encoding="utf-8").read()))
out["documents"]["hsw_occ_esms.html"] = {"bytes": os.path.getsize(p), "sha256": sha256_file(p)}

# France metadata
frmeta = os.path.join(CACHE, "country_meta", "FR-metadata.xlsx")
fr_meta_quote = None
wb = openpyxl.load_workbook(frmeta, data_only=True)
for sn in wb.sheetnames:
    ws = wb[sn]
    for r in ws.iter_rows(min_row=1, max_row=ws.max_row, values_only=True):
        for cell in r:
            if cell is not None and "CNAM nomenclature" in str(cell):
                fr_meta_quote = str(cell)
out["documents"]["FR-metadata.xlsx"] = {"bytes": os.path.getsize(frmeta), "sha256": sha256_file(frmeta)}

# ---------- quotes ----------
quotes = {}
idx_q = [
    ("median of indexes", "EU INDEX is calculated as median of indexes"),
    ("median note absolute numbers", "The variations of the absolute numbers do not have a direct impact on the median values and implicitly of EU INDEX"),
    ("CH_IS excluded", "Switzerland (CH), Iceland (IS) are not included in the EU INDEX calculation"),
    ("base_year_2013", "considering that the base year is equivalent to 2013"),
]
quotes["EU_INDEX_note"] = {}
for k, ph in idx_q:
    q = quote_on_page("EU_INDEX_note", ph)
    if q:
        quotes["EU_INDEX_note"][k] = q

man_q = [
    ("EU_INDEX definition", "The EU INDEX shows the evolution of the diseases in the EODS shortlist"),
    ("2013=100", "reference year 2013=100"),
    ("Statistics Explained no absolute counts", "does not show the absolute number of people recognised"),
    ("reference year recognition", "The reference year is defined as the year in which the occupational disease was recognised at national level"),
]
quotes["EODS_manual"] = {}
for k, ph in man_q:
    q = quote_on_page("EODS_manual", ph)
    if q:
        quotes["EODS_manual"][k] = q

pil_q = [
    ("non-participating DE EL PT", "Germany, Greece and Portugal are currently not participating"),
    ("24 MS and CH", "covers 24 EU Member States"),
    ("U07 27 pct", "absorbed over 27 % of the total number of recognised occupational disease cases in 2021 and 2022"),
    ("COVID rise 2020-2022", "saw a notable rise in reported occupational diseases due to the recognition of COVID-19"),
    ("NACE completeness 60 to 95", "advancing from 60% in 2013 to 95% by 2021 and 2022"),
    ("pilot window 2013-2022", "covering reference years 2013-2022"),
    ("LV LU in EU INDEX", "Latvia and Luxembourg, are included in the EODS EU INDEX"),
]
quotes["pilot_report"] = {}
for k, ph in pil_q:
    q = quote_on_page("pilot_report", ph)
    if q:
        quotes["pilot_report"][k] = q
quotes["fr_metadata"] = {"CNAM_to_ICD_correction_2023_M759": fr_meta_quote}
quotes["ESMS"] = {
    "coverage_time": "2013–2023 (2024 in progress)" if "2013–2023 (2024 in progress)" in esms_text else None,
    "reference_area": "Twenty-four EU Member States (Belgium, Bulgaria, Czechia, Denmark, Estonia , Ireland, Spain, France, Croatia, Italy, Cyprus, Latvia, Lithuania, Luxembourg, Hungary, Malta, Netherlands, Austria, Poland, Romania, Slovenia, Slovakia, Finland, Sweden) and Switzerland." if "Twenty-four EU Member States" in esms_text else None,
    "geographical_comparability": "Geographical comparability is limited." if "Geographical comparability is limited" in esms_text else None,
    "revision_totals": "These revisions have affected the total counts and percentages." if "These revisions have affected the total counts" in esms_text else None,
    "voluntary": "The data collection is voluntary." if "The data collection is voluntary" in esms_text else None,
    "T_U_voluntary": "the transmission of data for the sectors T and U is on a voluntary basis only" if "T and U is on a voluntary basis only" in esms_text else None,
}
out["quotes"] = quotes

# ---------- external anchors / quantitative checks ----------
crow = load_all()
EU20 = [c for c in crow if c != "CH"]
def cval(cc, y, code=None):
    if code is None:
        return sum(n for c, yr, icd, n in crow[cc] if yr == y)
    return sum(n for c, yr, icd, n in crow[cc] if yr == y and icd == code)

anchors = {}
anchors["france_metadata_statement"] = fr_meta_quote
anchors["france_m75"] = {"2013": cval("FR", 2013, "M75"), "2019": cval("FR", 2019, "M75"),
                         "2022": cval("FR", 2022, "M75"), "2023": cval("FR", 2023, "M75"),
                         "delta_2022_2023": cval("FR", 2023, "M75") - cval("FR", 2022, "M75")}
anchors["eu_m75_2022_2023"] = {"2022": AN["m75_jump"]["eu_m75_2022"], "2023": AN["m75_jump"]["eu_m75_2023"],
                                "delta": AN["m75_jump"]["eu_m75_delta_2022_2023"]}
anchors["share_of_eu_m75_delta_explained_by_france_pct"] = AN["m75_jump"]["france_share_of_eu_m75_delta_pct"]
anchors["france_m75_share_of_eu_m75_2023_pct"] = AN["m75_jump"]["france_m75_share_of_eu_m75_2023_pct"]
anchors["counterfactual_without_france_m75_jump"] = {
    "eu_total_2023": AN["m75_jump"]["counterfactual_eu_total_2023_excl_fr_m75_jump"],
    "eu_total_2023_vs_2022_pct": AN["m75_jump"]["counterfactual_eu_total_2023_pct_vs_2022"],
    "eu_m75_2023": AN["m75_jump"]["counterfactual_eu_m75_2023_excl_fr_jump"],
    "eu_m75_2023_vs_2022_pct": AN["m75_jump"]["counterfactual_eu_m75_2023_pct_vs_2022"],
}
anchors["italy_m75_2022_2023"] = {"2022": cval("IT", 2022, "M75"), "2023": cval("IT", 2023, "M75"),
                                   "delta": cval("IT", 2023, "M75") - cval("IT", 2022, "M75")}
anchors["country_sum_vs_eu_aggregate_2023"] = CHECK["country_files"]["country_vs_eu_aggregate"]["2023"]
anchors["sum21_m75_2023_vs_eu_m75_2023"] = {
    "sum_21_csv_m75_2023": sum(cval(c, 2023, "M75") for c in crow),
    "eu_m75_2023": AN["m75_jump"]["eu_m75_2023"],
    "gap": AN["m75_jump"]["eu_m75_2023"] - sum(cval(c, 2023, "M75") for c in crow),
}
anchors["nace_unk_share_vs_pilot_completeness"] = {
    "unk_share_2013_pct": AN["annual_series"]["2013"]["unk_sector_share"],
    "unk_share_2019_pct": AN["annual_series"]["2019"]["unk_sector_share"],
    "unk_share_2022_pct": AN["annual_series"]["2022"]["unk_sector_share"],
    "unk_share_2023_pct": AN["annual_series"]["2023"]["unk_sector_share"],
    "pilot_report_NACE_completeness_2013_pct": 60,
    "pilot_report_NACE_completeness_2022_pct": 95,
}
anchors["count_index_vs_eu_index"] = {
    "2023": {"count_index": AN["annual_series"]["2023"]["count_index"], "eu_index": AN["annual_series"]["2023"]["eu_index"],
             "gap": AN["annual_series"]["2023"]["gap_count_minus_index"]},
    "2024": {"count_index": AN["annual_series"]["2024"]["count_index"], "eu_index": AN["annual_series"]["2024"]["eu_index"],
             "gap": AN["annual_series"]["2024"]["gap_count_minus_index"]},
    "2019": {"count_index": AN["annual_series"]["2019"]["count_index"], "eu_index": AN["annual_series"]["2019"]["eu_index"],
             "gap": AN["annual_series"]["2019"]["gap_count_minus_index"]},
}
anchors["median_reconstruction_M75"] = {
    y: AN["median_reconstruction"]["M75"][y] for y in ["2014", "2016", "2017", "2019", "2021", "2022", "2023"]
}
anchors["median_reconstruction_TOTAL"] = {
    y: AN["median_reconstruction"]["TOTAL"][y] for y in ["2014", "2016", "2017", "2019", "2021", "2022", "2023"]
}
anchors["top3_country_share_2023_pct"] = AN["concentration"]["2023"]["top3_share_pct"]
anchors["eu_2024_status"] = {
    "api_has_2024": True,
    "country_csv_max_year": 2023,
    "esms_metadata_date": "2026-11-09",
    "esms_coverage_text": "2013–2023 (2024 in progress)",
    "api_updated": CHECK["datasets"]["hsw_occ_n2"]["updated"],
    "note": "2024 aggregate values exist in all four API datasets; no country-level 2024 data are published in the country CSV files (through 2023).",
}
out["anchors"] = anchors

out["validation_conclusions"] = [
    "Official documents confirm the measurement mechanics behind the divergence: the EU INDEX is the median of country-level indexes with base 2013=100 (EU INDEX note, p.2, p.6); the EODS manual states the index tracks the shortlist trend jointly for participating countries (p.18) and that the Statistics Explained article reports no absolute counts (p.19).",
    "French EODS metadata for reference year 2023 explicitly states a CNAM-to-ICD processing error was corrected for 2023 and reassigned cases from outside the shortlist to M759, provoking a break in time series. France M75 = 107 (2022) -> 15,500 (2023), +15,393, which accounts for 91.7% of the EU M75 increase (+16,790) and 74.8% of the EU total increase (+22,153, France total +16,570).",
    "Excluding the France M75 jump, the EU 2023 total would be ~89,766 (+8.1% vs 2022) and M75 ~11,147 (+14.3% vs 2022). Italy contributed +1,346 M75 cases (7,962 in 2023) and +4,952 total; excluding France entirely, EU M75 still rose 14.5%.",
    "The 2026 pilot report provides the COVID-19 context: U07 (COVID-19) absorbed over 27% of all recognised occupational disease cases in 2021-2022 in the full microdata (p.49), and recognition of occupational COVID-19 varied across countries (p.40); the published shortlist tables exclude U07.",
    "The 2026 pilot report documents NACE completeness rising from 60% (2013) to 95% (2021-2022) (p.31), consistent with the UNK sector share falling from 29.59% (2013) to 7.67% (2023).",
    "Exact replication of the published EU INDEX from public country CSVs is not possible: four of the 24 EU countries (EE, IE, CY, SI) have no public CSV by national agreement; Spain's CSV starts in 2018 and Denmark's lacks 2021; LV/LU missing years are estimated by Eurostat for the index. Partial medians match some years within 0.2-1.0 points (e.g. M75 2017 113.6 vs 113.4; 2019-2022 100 vs 100) but not 2023 (120.6 vs 138.2 including CH, 77.3 excluding CH).",
    "Statistics Explained pages were temporarily unavailable on 2026-12-27; the EODS manual, EU INDEX note, ESMS metadata, pilot report and country profiles/metadata/CSVs were retrieved and cached.",
]
out["validation_limits"] = [
    "The EU INDEX is computed by Eurostat from confidential microdata; the public country CSVs omit some countries/years and may reflect different revision vintages than the EU aggregate (gap -241 in 2020 to +2,458 in 2021).",
    "The exact size of the France 2023 reassignment is inferred from the observed M75 jump (15,500 vs 107 in 2022); the metadata does not publish the number of reassigned cases.",
    "2024 values are aggregate-only and marked 'in progress' in the ESMS metadata; no 2024 country files exist.",
    "The EODS shortlist excludes U07 COVID-19; U07 volumes are only described in the pilot report (over 27% of all cases in 2021-2022), not available in hsw_occ_* tables.",
]

with open(os.path.join(OUTDIR, "stage1_eods_validation.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print("written", os.path.join(OUTDIR, "stage1_eods_validation.json"), os.path.getsize(os.path.join(OUTDIR, "stage1_eods_validation.json")), "bytes")
print("sha256", sha256_file(os.path.join(OUTDIR, "stage1_eods_validation.json")))
print("quotes found:", {k: len(v) if isinstance(v, dict) else v for k, v in quotes.items()})
print(json.dumps({"fr_m75": anchors["france_m75"], "share": anchors["share_of_eu_m75_delta_explained_by_france_pct"],
                  "counterfactual": anchors["counterfactual_without_france_m75_jump"],
                  "sum21_m75": anchors["sum21_m75_2023_vs_eu_m75_2023"]}, ensure_ascii=False, indent=1))
