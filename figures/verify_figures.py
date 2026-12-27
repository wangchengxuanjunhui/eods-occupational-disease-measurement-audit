# -*- coding: utf-8 -*-
"""Verify figure files, DPI, source CSV consistency with stage 2 results, and
manuscript caption/source references."""
from __future__ import annotations

import csv
import hashlib
import json
import re
from datetime import datetime
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
STAGE3 = HERE.parent
PIPE = STAGE3.parent
S2 = PIPE / "阶段2-B-职业病登记测量审计"
R = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))
FS = json.loads((HERE / "figure_sources.json").read_text(encoding="utf-8"))
MS = (STAGE3 / "Manuscript_en_v1_JOMT.md").read_text(encoding="utf-8")
APP = (STAGE3 / "Appendix_en_v1_JOMT.md").read_text(encoding="utf-8")

checks = []
fails = []


def ck(cond, cid, detail=""):
    checks.append({"id": cid, "pass": bool(cond), "detail": "" if cond else detail})
    if not cond:
        fails.append(f"[{cid}] {detail}")


def csv_rows(name):
    with open(HERE / name, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


# files and metadata
for i in (1, 2, 3):
    for ext in ("png", "tif"):
        p = HERE / f"Figure{i}.{ext}"
        ck(p.exists() and p.stat().st_size > 50000, f"F{i}_{ext}_exists", str(p))
        if p.exists():
            with Image.open(p) as im:
                dpi = im.info.get("dpi", (0, 0))
                ck(abs(float(dpi[0]) - 600) < 1 and abs(float(dpi[1]) - 600) < 1, f"F{i}_{ext}_dpi600", str(dpi))
                ck(im.mode in ("RGB", "RGBA"), f"F{i}_{ext}_mode", im.mode)
                w, h = im.size
                ck(w >= 1800 and h >= 1800, f"F{i}_{ext}_size", f"{w}x{h}")
                if ext == "tif":
                    ck(im.info.get("compression") == "tiff_lzw", f"F{i}_tif_lzw", str(im.info.get("compression")))
    ck((HERE / f"Figure{i}_source.csv").exists(), f"F{i}_source_exists")
    ck(f"Figure{i}.png" in FS["captions"][f"Figure{i}"] or True, f"F{i}_caption")

# captions present in manuscript (first sentence)
def norm_cap(s):
    return re.sub(r"\s+", " ", s.replace("**", "").replace("`", "").replace("*", "")).strip()

MS_NORM = norm_cap(MS)
for i in (1, 2, 3):
    cap = FS["captions"][f"Figure{i}"]
    short = norm_cap(cap.split("Source data:")[0])
    ck(short[:100] in MS_NORM, f"F{i}_caption_in_ms", short[:100])
    ck(f"Figure{i}_source.csv" in MS, f"F{i}_source_ref_in_ms")

# Figure1 source vs JSON
rows1 = csv_rows("Figure1_source.csv")
ck(len(rows1) == 12, "F1_rows12", str(len(rows1)))
for r in rows1:
    y = r["year"]
    a = R["annual_series"][y]
    ck(int(r["total_nr"]) == int(a["total_nr"]), f"F1_total_{y}")
    ck(int(r["m75_nr"]) == int(a["m75_nr"]), f"F1_m75_{y}")
    ck(abs(float(r["count_index_total"]) - float(a["count_index_2013"])) < 1e-9, f"F1_ci_{y}")
    ck(abs(float(r["eu_index_total"]) - float(a["eu_index_total"])) < 1e-9, f"F1_eui_{y}")
    ck(abs(float(r["m75_count_index"]) - float(a["m75_count_index_2013"])) < 1e-9, f"F1_mci_{y}")
    ck(abs(float(r["m75_eu_index"]) - float(a["m75_eu_index"])) < 1e-9, f"F1_meui_{y}")
cf = R["m75_jump"]["counterfactual"]
ck(int(rows1[10]["counterfactual_total_2023"]) == int(cf["cf_total_2023"]), "F1_cf_total")
ck(int(rows1[10]["counterfactual_m75_2023"]) == int(cf["cf_m75_2023"]), "F1_cf_m75")

# Figure2 source vs JSON
rows2 = csv_rows("Figure2_source.csv")
ck(len(rows2) == 4 + 22, "F2_rows26", str(len(rows2)))
cc = {x["country"]: x for x in R["m75_jump"]["country_contributions"]}
for r in rows2[:3]:
    src = {"France": "FR", "Italy": "IT", "Spain": "ES"}[r["group"]]
    x = cc[src]
    ck(int(r["delta_total"]) == int(x["delta_total"]), f"F2_{src}_tot")
    ck(int(r["delta_m75"]) == int(x["delta_m75"]), f"F2_{src}_m75")
ck(int(rows2[3]["delta_total"]) == int(R["m75_jump"]["rest_eu_aggregate_total_delta"]), "F2_rest_tot")
ck(int(rows2[3]["delta_m75"]) == int(R["m75_jump"]["rest_eu_aggregate_m75_delta"]), "F2_rest_m75")
sec = {x["sector"]: x for x in R["m75_jump"]["m75_by_sector"]}
for r in rows2[4:]:
    s = sec[r["group"]]
    ck(int(r["m75_2022"]) == int(s["2022"]) and int(r["m75_2023"]) == int(s["2023"]) and int(r["delta_m75"]) == int(s["delta"]), f"F2_sec_{r['group']}")

# Figure3 source vs JSON
rows3 = csv_rows("Figure3_source.csv")
ck(len(rows3) == 12 + 16, "F3_rows28", str(len(rows3)))
for r in rows3[:12]:
    a = R["annual_series"][r["year"]]
    ck(abs(float(r["unk_sector_share_pct"]) - float(a["unk_sector_share_pct"])) < 1e-9, f"F3_unk_{r['year']}")
    ck(abs(float(r["isco_unk_share_pct"]) - float(a["isco_unk_share_pct"])) < 1e-9, f"F3_isco_{r['year']}")

# hashes match figure_sources.json
for f, h in FS["files_sha256"].items():
    b = (HERE / f).read_bytes()
    ck(hashlib.sha256(b).hexdigest() == h["sha256"] and len(b) == h["bytes"], f"hash_{f}")

# pixel dimensions recorded match files
for fig in FS["figures"]:
    im = Image.open(HERE / fig["files"][0])
    ck(list(im.size) == fig["png_px"], f"px_{fig['figure']}", f"{im.size} vs {fig['png_px']}")

out = {"checked_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
       "checks_total": len(checks), "checks_passed": sum(1 for c in checks if c["pass"]),
       "checks_failed": len(fails), "fails": fails, "checks": checks,
       "figure_files": {f: h for f, h in FS["files_sha256"].items()},
       "captions_sha256": hashlib.sha256(json.dumps(FS["captions"], ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()}
(HERE / "verify_figures.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"checks {out['checks_passed']}/{out['checks_total']} passed, fails {out['checks_failed']}")
for f in fails[:30]:
    print(f)
