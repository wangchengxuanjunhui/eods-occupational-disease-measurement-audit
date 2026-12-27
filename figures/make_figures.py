# -*- coding: utf-8 -*-
"""Build the three main-text figures (600 dpi PNG + TIFF), their source CSVs and
figure_sources.json for the EODS measurement audit stage 3 manuscript."""
from __future__ import annotations

import csv
import hashlib
import json
from datetime import datetime
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
STAGE3 = HERE.parent
PIPE = STAGE3.parent
S2 = PIPE / "阶段2-B-职业病登记测量审计"

R = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.5,
    "axes.titlesize": 9.0,
    "axes.labelsize": 8.5,
    "xtick.labelsize": 7.5,
    "ytick.labelsize": 7.5,
    "legend.fontsize": 7.0,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "savefig.dpi": 600,
})

BLUE = "#1f4e79"
ORANGE = "#c55a11"
GREEN = "#2e7d32"
GREY = "#6b6b6b"


def read_csv(name):
    with open(S2 / name, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


annual = read_csv("annual_year_panel.csv")
by_year = {int(r["year"]): r for r in annual}
years = list(range(2013, 2025))
main_years = list(range(2013, 2024))

meta = {"generated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "manuscript": "Manuscript_en_v1_JOMT.md",
        "stage2_results": str(S2 / "results_stage2.json"),
        "dpi": 600, "figures": []}

# ---------------------------------------------------------------- Figure 1
tot = np.array([float(by_year[y]["total_nr"]) for y in years])
m75 = np.array([float(by_year[y]["m75_nr"]) for y in years])
ci = np.array([float(by_year[y]["count_index_2013"]) for y in years])
eui = np.array([float(by_year[y]["eu_index_total"]) for y in years])
mci = np.array([float(by_year[y]["m75_count_index_2013"]) for y in years])
meui = np.array([float(by_year[y]["m75_eu_index"]) for y in years])
cf_total_2023 = float(R["m75_jump"]["counterfactual"]["cf_total_2023"])
cf_m75_2023 = float(R["m75_jump"]["counterfactual"]["cf_m75_2023"])

fig, axes = plt.subplots(3, 1, figsize=(7.1, 8.2), sharex=True,
                         gridspec_kw={"height_ratios": [1.05, 0.95, 1.05], "hspace": 0.34})
ax = axes[0]
ax.plot(main_years, tot[:11], marker="o", ms=3.2, lw=1.4, color=BLUE, label="Official EU total")
ax.plot([2024], [tot[11]], marker="o", ms=4.2, mfc="white", mec=BLUE, color=BLUE, lw=0)
ax.plot([2023], [cf_total_2023], marker="D", ms=5.0, mfc="white", mec=ORANGE,
        label="Counterfactual 2023 (France M75 increment removed)")
ax.annotate("", xy=(2023, cf_total_2023), xytext=(2023, tot[10]),
            arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.0))
ax.text(2022.8, (cf_total_2023 + tot[10]) / 2, "−15,393", ha="right", va="center", fontsize=7, color=ORANGE)
ax.set_ylabel("All shortlisted cases")
ax.set_title("A  Total recognised occupational disease cases, EU aggregate", loc="left")
ax.set_ylim(60000, 125000)
ax.grid(axis="y", alpha=0.25, lw=0.5)
ax.legend(loc="upper left", frameon=False)

ax = axes[1]
ax.plot(main_years, m75[:11], marker="o", ms=3.2, lw=1.4, color=GREEN, label="Official EU M75")
ax.plot([2024], [m75[11]], marker="o", ms=4.2, mfc="white", mec=GREEN, color=GREEN, lw=0)
ax.plot([2023], [cf_m75_2023], marker="D", ms=5.0, mfc="white", mec=ORANGE,
        label="Counterfactual 2023 (M75 = 11,147)")
ax.annotate("", xy=(2023, cf_m75_2023), xytext=(2023, m75[10]),
            arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.0))
ax.set_ylabel("M75 cases")
ax.set_title("B  Shoulder lesions (M75), EU aggregate", loc="left")
ax.set_ylim(0, 32000)
ax.grid(axis="y", alpha=0.25, lw=0.5)
ax.legend(loc="upper left", frameon=False)

ax = axes[2]
ax.plot(years, ci, marker="o", ms=2.8, lw=1.3, color=BLUE, label="Count index, total")
ax.plot(years, eui, marker="s", ms=2.6, lw=1.2, ls="--", color=BLUE, alpha=0.75, label="EU INDEX, total")
ax.plot(years, mci, marker="o", ms=2.8, lw=1.3, color=GREEN, label="Count index, M75")
ax.plot(years, meui, marker="s", ms=2.6, lw=1.2, ls="--", color=GREEN, alpha=0.75, label="EU INDEX, M75")
ax.axhline(100, color=GREY, lw=0.6, ls=":")
ax.set_ylabel("Index (2013 = 100)")
ax.set_xlabel("Year")
ax.set_title("C  Count index versus published EU INDEX", loc="left")
ax.set_xticks(years)
ax.set_xticklabels([str(y) for y in years], rotation=0)
ax.grid(axis="y", alpha=0.25, lw=0.5)
ax.legend(loc="upper left", ncol=2, frameon=False)
for i, y in enumerate(years):
    if y in (2023, 2024):
        ax.axvspan(y - 0.4, y + 0.4, color="#f2c48d", alpha=0.18, lw=0)
fig.tight_layout()
fig.savefig(HERE / "Figure1.png", dpi=600)
fig.savefig(HERE / "Figure1.tif", dpi=600, pil_kwargs={"compression": "tiff_lzw"})
plt.close(fig)

src1 = ["year,total_nr,m75_nr,count_index_total,eu_index_total,m75_count_index,m75_eu_index,is_provisional_2024,counterfactual_total_2023,counterfactual_m75_2023"]
for y in years:
    r = by_year[y]
    cft = str(int(cf_total_2023)) if y == 2023 else ""
    cfm = str(int(cf_m75_2023)) if y == 2023 else ""
    src1.append(f"{y},{int(float(r['total_nr']))},{int(float(r['m75_nr']))},{r['count_index_2013']},{r['eu_index_total']},{r['m75_count_index_2013']},{r['m75_eu_index']},{1 if y == 2024 else 0},{cft},{cfm}")
(HERE / "Figure1_source.csv").write_text("\n".join(src1) + "\n", encoding="utf-8")
meta["figures"].append({
    "figure": "Figure1", "title": "Annual recognised occupational diseases and index comparison, EU 2013–2024",
    "files": ["Figure1.png", "Figure1.tif", "Figure1_source.csv"],
    "png_px": [int(plt.imread(HERE / "Figure1.png").shape[1]), int(plt.imread(HERE / "Figure1.png").shape[0])],
    "panels": {
        "A": {"series": ["official total 2013-2023", "provisional 2024", "counterfactual 2023"], "y": "cases",
              "json_paths": ["annual_series.*.total_nr", "m75_jump.counterfactual.cf_total_2023"]},
        "B": {"series": ["official M75 2013-2023", "provisional 2024", "counterfactual 2023"], "y": "cases",
              "json_paths": ["annual_series.*.m75_nr", "m75_jump.counterfactual.cf_m75_2023"]},
        "C": {"series": ["count_index_2013", "eu_index_total", "m75_count_index_2013", "m75_eu_index"], "y": "index 2013=100",
              "json_paths": ["annual_series.*.count_index_2013", "annual_series.*.eu_index_total",
                             "annual_series.*.m75_count_index_2013", "annual_series.*.m75_eu_index"]}}})

# ---------------------------------------------------------------- Figure 2
cc = R["m75_jump"]["country_contributions"]
d = {x["country"]: x for x in cc}
fr, it, es = d["FR"], d["IT"], d["ES"]
rest_total = R["m75_jump"]["rest_eu_aggregate_total_delta"]
rest_m75 = R["m75_jump"]["rest_eu_aggregate_m75_delta"]
labels = ["France", "Italy", "Spain", "Rest of EU"]
tot_ch = [fr["delta_total"], it["delta_total"], es["delta_total"], rest_total]
m75_ch = [fr["delta_m75"], it["delta_m75"], es["delta_m75"], rest_m75]

sectors = R["m75_jump"]["m75_by_sector"]
sec_rows = [(s["sector"], s["label"], float(s["2022"]), float(s["2023"]), float(s["delta"]),
             float(s["share_of_eu_m75_delta_pct"])) for s in sectors]

fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.3), gridspec_kw={"width_ratios": [1.0, 1.3], "wspace": 0.42})
ax = axes[0]
ypos = np.arange(len(labels))[::-1]
h = 0.36
ax.barh(ypos + h / 2, tot_ch, height=h, color=BLUE, label="Total change")
ax.barh(ypos - h / 2, m75_ch, height=h, color=GREEN, label="M75 change")
ax.axvline(0, color="black", lw=0.6)
ax.set_yticks(ypos)
ax.set_yticklabels(labels)
ax.set_xlim(-3500, 20000)
ax.set_xlabel("2022–2023 change in cases")
ax.set_title("A  Country contribution", loc="left")
ax.grid(axis="x", alpha=0.25, lw=0.5)
ax.legend(frameon=False, loc="lower right")
for yp, v1, v2 in zip(ypos, tot_ch, m75_ch):
    ax.text(v1 + (350 if v1 >= 0 else -350), yp + h / 2, f"{int(round(v1)):,}", va="center",
            ha="left" if v1 >= 0 else "right", fontsize=6.4)
    ax.text(v2 + (350 if v2 >= 0 else -350), yp - h / 2, f"{int(round(v2)):,}", va="center",
            ha="left" if v2 >= 0 else "right", fontsize=6.4)

ax = axes[1]
levels = np.array([r[2] for r in sec_rows]); deltas = np.array([r[4] for r in sec_rows])
ratio = (float(R["m75_jump"]["eu_m75_2023"]) / float(R["m75_jump"]["eu_m75_2022"]) - 1.0)
xs = np.linspace(max(1, levels.min() * 0.7), levels.max() * 1.3, 100)
ax.plot(xs, ratio * xs, ls="--", color=GREY, lw=0.9, label=f"Proportional increase (×{1+ratio:.2f})")
ax.scatter(levels, deltas, s=20, color=ORANGE, alpha=0.85, zorder=3)
lab = {"C": (4, -9), "G": (4, 4), "F": (4, 4), "Q": (4, 4), "N": (4, 4), "H": (4, 4),
       "I": (4, 4), "A": (4, 4), "UNK": (4, -10), "O": (4, -8), "P": (4, 4), "S": (4, -9),
       "J": (4, 2)}
for sec, _, lvl, _, dl, _ in sec_rows:
    if dl >= 150 or sec in ("A", "O", "P", "S", "UNK"):
        ax.annotate(sec, (lvl, dl), textcoords="offset points", xytext=lab.get(sec, (4, 3)), fontsize=6.4)
ax.set_xscale("log")
ax.set_xlabel("M75 cases in 2022 (log scale)")
ax.set_ylabel("M75 change, 2022–2023")
ax.set_title("B  Industry M75 change vs 2022 level", loc="left")
ax.grid(alpha=0.25, lw=0.5)
ax.legend(frameon=False, loc="upper left", fontsize=6.4)
fig.tight_layout()
fig.savefig(HERE / "Figure2.png", dpi=600)
fig.savefig(HERE / "Figure2.tif", dpi=600, pil_kwargs={"compression": "tiff_lzw"})
plt.close(fig)

src2 = ["panel,group,total_2022,total_2023,delta_total,m75_2022,m75_2023,delta_m75,share_of_eu_m75_delta_pct,level_2022_m75,change_m75_2022_2023"]
for lab_name, dd in zip(labels[:3], [fr, it, es]):
    src2.append(f"A,{lab_name},{int(dd['total_2022'])},{int(dd['total_2023'])},{int(dd['delta_total'])},{int(dd['m75_2022'])},{int(dd['m75_2023'])},{int(dd['delta_m75'])},,,")
src2.append(f"A,Rest of EU,,,{int(rest_total)},,,{int(rest_m75)},,,")
for sec, labn, l22, l23, dl, sh in sec_rows:
    src2.append(f"B,{sec},{''},{''},{''},{int(l22)},{int(l23)},{int(dl)},{sh:.2f},{int(l22)},{int(dl)}")
(HERE / "Figure2_source.csv").write_text("\n".join(src2) + "\n", encoding="utf-8")
meta["figures"].append({
    "figure": "Figure2", "title": "Decomposition of the 2023 increase by country and industry",
    "files": ["Figure2.png", "Figure2.tif", "Figure2_source.csv"],
    "png_px": [int(plt.imread(HERE / "Figure2.png").shape[1]), int(plt.imread(HERE / "Figure2.png").shape[0])],
    "panels": {
        "A": {"series": ["delta_total", "delta_m75"], "json_paths": ["m75_jump.country_contributions", "m75_jump.rest_eu_aggregate_total_delta", "m75_jump.rest_eu_aggregate_m75_delta"]},
        "B": {"series": ["m75_by_sector 2022 level", "2022-2023 delta"], "json_paths": ["m75_jump.m75_by_sector"],
              "proportional_ratio": ratio}}})

# ---------------------------------------------------------------- Figure 3
nace_unk = [float(by_year[y]["unk_sector_share_pct"]) for y in years]
isco_unk = [float(by_year[y]["isco_unk_share_pct"]) for y in years]

ind = read_csv("industry_year_panel.csv")
sel = ["C", "F", "G", "Q", "N", "H", "I", "A"]
def ind_get(sec, yr, col):
    return float(next(r for r in ind if r["sector"] == sec and r["year"] == str(yr))[col])

fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.3), gridspec_kw={"width_ratios": [1.0, 1.3], "wspace": 0.42})
ax = axes[0]
ax.plot(years, nace_unk, marker="o", ms=3, lw=1.3, color=BLUE, label="NACE unknown industry")
ax.plot(years, isco_unk, marker="s", ms=2.8, lw=1.3, color=GREEN, label="ISCO unknown occupation")
ax.set_ylabel("Share of cases (%)")
ax.set_xlabel("Year")
ax.set_title("A  Unknown industry and occupation", loc="left")
ax.set_xticks(years); ax.set_xticklabels([str(y)[2:] for y in years])
ax.set_ylim(0, 35)
ax.grid(axis="y", alpha=0.25, lw=0.5)
ax.legend(frameon=False, loc="upper right")
for yy in (2015, 2016):
    ax.axvline(yy, color=GREY, lw=0.5, ls=":")
ax.annotate("2016 redistribution", xy=(2016, 12.26), xytext=(2016.4, 18),
            fontsize=6.4, color=GREY)

ax = axes[1]
x = np.arange(len(sel)); w = 0.2
v13i = [ind_get(s, 2013, "share_of_total_pct") for s in sel]
v23i = [ind_get(s, 2023, "share_of_total_pct") for s in sel]
v13e = [ind_get(s, 2013, "share_excl_unk_pct") for s in sel]
v23e = [ind_get(s, 2023, "share_excl_unk_pct") for s in sel]
ax.bar(x - 1.5 * w, v13i, w, color="#9dc3e6", label="2013 incl. UNK")
ax.bar(x - 0.5 * w, v23i, w, color=BLUE, label="2023 incl. UNK")
ax.bar(x + 0.5 * w, v13e, w, color="#c8e6c9", label="2013 excl. UNK")
ax.bar(x + 1.5 * w, v23e, w, color=GREEN, label="2023 excl. UNK")
ax.set_xticks(x); ax.set_xticklabels(sel)
ax.set_ylabel("Share of cases (%)")
ax.set_title("B  Industry shares incl. and excl. UNK", loc="left")
ax.grid(axis="y", alpha=0.25, lw=0.5)
ax.legend(frameon=False, ncol=2, fontsize=6.2, loc="upper right")
fig.tight_layout()
fig.savefig(HERE / "Figure3.png", dpi=600)
fig.savefig(HERE / "Figure3.tif", dpi=600, pil_kwargs={"compression": "tiff_lzw"})
plt.close(fig)

src3 = ["panel,year,unk_sector_share_pct,isco_unk_share_pct,sector,share_incl_unk_pct,share_excl_unk_pct"]
for y in years:
    src3.append(f"A,{y},{by_year[y]['unk_sector_share_pct']},{by_year[y]['isco_unk_share_pct']},,,")
for s in sel:
    for yr in (2013, 2023):
        src3.append(f"B,{yr},,,{s},{ind_get(s, yr, 'share_of_total_pct'):.2f},{ind_get(s, yr, 'share_excl_unk_pct'):.2f}")
(HERE / "Figure3_source.csv").write_text("\n".join(src3) + "\n", encoding="utf-8")
meta["figures"].append({
    "figure": "Figure3", "title": "Reporting completeness and classification discontinuities",
    "files": ["Figure3.png", "Figure3.tif", "Figure3_source.csv"],
    "png_px": [int(plt.imread(HERE / "Figure3.png").shape[1]), int(plt.imread(HERE / "Figure3.png").shape[0])],
    "panels": {
        "A": {"series": ["unk_sector_share_pct", "isco_unk_share_pct"], "json_paths": ["annual_series.*.unk_sector_share_pct", "annual_series.*.isco_unk_share_pct"]},
        "B": {"sectors": sel, "years": [2013, 2023], "json_paths": ["industry_year_panel.csv"]}}})

meta["captions"] = {
    "Figure1": "Figure 1. Annual recognised occupational diseases in the European Union, 2013–2024. (A) EU aggregate counts from `hsw_occ_n2` for all 16 shortlisted diseases (official series, solid line) and shoulder lesions M75 (dashed line); the 2023 counterfactual points remove the French M75 increment of 15,393, and 2024 values are aggregate-only provisional figures shown as open markers. (B) Count index (2013 = 100) and published EU INDEX for the total and for M75. The count index is the ratio of the EU aggregate count to its 2013 value; the EU INDEX is the published median of country-level indices. Source data: `figures/Figure1_source.csv`.",
    "Figure2": "Figure 2. Decomposition of the 2023 increase. (A) Change in total cases and M75 cases between 2022 and 2023 by country: France, Italy, Spain and the rest of the EU aggregate. (B) M75 change between 2022 and 2023 for the ten largest contributing NACE industries and the remaining industries, with the 2022 M75 level on the horizontal axis and the 2022–2023 change on the vertical axis (log scale for the 2022 level); the diagonal guide shows a proportional increase. Source data: `figures/Figure2_source.csv`.",
    "Figure3": "Figure 3. Reporting completeness and classification discontinuities. (A) Share of cases with unknown industry (NACE UNK) and unknown occupation (ISCO UNK), 2013–2024. (B) NACE industry shares in 2013 and 2023 for selected sectors with unknown industry included and excluded from the denominator; sectors shown are those whose share change reverses direction or changes materially between the two denominators. Source data: `figures/Figure3_source.csv`.",
}
for f in ["Figure1.png", "Figure1.tif", "Figure2.png", "Figure2.tif", "Figure3.png", "Figure3.tif"]:
    b = (HERE / f).read_bytes()
    meta.setdefault("files_sha256", {})[f] = {"bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}
(HERE / "figure_sources.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
print("figures written")
for fig in meta["figures"]:
    print(fig["figure"], fig["png_px"])
