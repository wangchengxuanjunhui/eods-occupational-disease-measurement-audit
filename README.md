# Eurostat EODS recognised occupational disease measurement audit (EU, 2013-2023)

Data, derived panels, analysis scripts, figures, manuscript, gate records and reproducibility checks for the study:

**Measurement audit of recognized occupational diseases in the EU, 2013–2023**

Author: Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. ORCID: 0009-0002-9609-2968. Corresponding e-mail: 16263597@cumt.edu.cn.

Target journal: Occupational Medicine (Oxford University Press, on behalf of the Society of Occupational Medicine; Original paper, long format; subscription route, no APC). Status: Occupational Medicine long-format v5 stage 3 package ready for submission. v5 differs from the frozen v4 OM text only by the Methods spelling `analyzed` -> `analysed` (the sole P1 from the Gate B v4 review); the OM-specific STROBE checklist, Gate A proof and gate logs were rebuilt and verified on v5.

## Data sources

- Eurostat European Occupational Diseases Statistics (EODS), datasets `hsw_occ_n2`, `hsw_occ_isco`, `hsw_occ_ina`, `hsw_occ_cnr`, updated 14 December 2026, retrieved 27 December 2026 from the Eurostat API.
- 21 national CSV files published on the Eurostat occupational disease page, 2013-2023.
- Eurostat EODS methodological manual (2025), EODS pilot project final report (2026), EU INDEX methodological note (March 2024), EODS ESMS metadata (2026) and French 2023 EODS metadata.

All source data are public aggregate statistics; no individual-level or identifiable data are included in this repository. The raw cached source files are available from Eurostat and are not redistributed beyond the derived panels, which contain only published aggregate counts.

## Repository layout

- `manuscript/`: Occupational Medicine long-format v5 anonymized main text (`Manuscript_en_v5_OM.md`, 2,947 main-text words, abstract 239 words, teaser 73 words, 2 tables, 3 figures, 29 references including 4 Occupational Medicine articles), Appendix OM v3 (`Appendix_OM_v3.md`, Supplementary Tables S1–S6), STROBE checklist v5 (33/33 applicable sub-items reported, 97.1% of 34 sub-items), number verifier v5 and result (216/216 checks, 0 failures, 0 uncovered numeric tokens), Gate A proof PDF (10 pages) with v4/v5 visual-inspection records, Gate C mechanical-check record, Gate B adversarial review record, Occupational Medicine author-instructions audit, target-journal assessment with Aims & Scope mapping, innovation self-assessment, self-citation verification JSON and quality-gate report.
- `data/`: seven derived panels (annual, disease-year, industry-year, occupation-year, country-year, country-disease-year, country concentration), `results_stage2.json` (524 assertions), `verify_stage2_result.json` (1,315 independent assertions), `build_meta.json`, `external_validation.json`, `stage2_numbers_reconciliation.json`, analysis plan, data dictionary and stage 2 results document.
- `figures/`: Figure 1-3 (600 dpi PNG and TIFF), source CSVs, `make_figures.py`, `verify_figures.py`, `verify_figures.json` (179/179 checks) and `figure_sources.json`.
- `scripts/stage1/` and `scripts/stage2/`: analysis and independent verification scripts for stage 1 and stage 2.
- `gates/gateB/`: prompts, raw model replies and text extracts for the multi-vendor Gate B review of the Occupational Medicine v4 manuscript (DeepSeek deepseek-v4-pro adversarial, Zhipu glm-4-flash verification, Moonshot Kimi-K2.6 via SiliconFlow independent).
- `gates/gateC/` and `gates/`: gate_text and writing-gate logs for the v5 document set.

## Verification summary

- Stage 2: 524 main-analysis assertions and 1,315 independent verification assertions, all passed.
- Stage 3 number reconciliation (`manuscript/verify_numbers_en_v5_OM.py`): 216/216 checks passed, 0 failures, 0 uncovered numeric tokens.
- Figure verification: 179/179 checks passed; 3 figures at 600 dpi PNG and TIFF with source CSVs.
- Gate A: v5 10-page proof rebuilt from v5; 54/54 PDF text checks and 14/14 forbidden/residual-token checks passed; page map identical to v4 on all 10 pages; affected page 3 visually inspected at 110 dpi; the full 10-page v4 proof was inspected page by page.
- Gate B: 3 vendors completed independent reviews of OM v4 (DeepSeek deepseek-v4-pro adversarial role; Zhipu glm-4-flash verification role; Moonshot Kimi-K2.6 via SiliconFlow independent role). All P0 items cleared; the only non-P0 P1 (spelling `analyzed` in Methods) is implemented in v5; disagreements (the -ise/-ize spelling point) were adjudicated against the archived official OUP author instructions in the Gate B record.
- Gate C: `gate_text.py` FAIL 0 / WARN 0 on the v5 manuscript, Appendix v3, STROBE checklist and Title Page; writing-gate PASS (manuscript AI score 29.1, low; no blocks, no warnings); `paper_quality_gate.py` 100/100 PASS. Occupational Medicine self-citations: 4 articles (requirement >=3), reference-verified.
- Scope: Aims & Scope statement-by-statement mapping and the 3,000-word long-format constraint (2,947 words) are documented in the target-journal assessment and author-instructions audit in `manuscript/`.

## Key results

- Recorded cases rose from 92,601 (2013) to 105,159 (2023). The 2023 increase of 22,153 (27%) was concentrated in France and in shoulder lesions (M75): France recorded an M75 rise of 15,393 (107 to 15,500; 92% of the EU M75 increase) and a total increase of 16,570 (75% of the EU total), coinciding with a corrected mapping in French metadata that reclassified cases to M759.
- Removing the 2023 French M75 increment gives a counterfactual 2023 total of 89,766 (+8%) and M75 of 11,147 (+14%). The official 2013–2023 trend was not significant (rate ratio 0.995, 95% CI 0.973 to 1.017), whereas the 2013–2022 and counterfactual series declined (0.982, 0.970 to 0.994, P <0.01; 0.988, 0.976 to 0.999, P <0.05).
- The median-based EU INDEX (98.1 in 2023) diverged from the count index (113.6 in 2023; gap 15.5 points), and from 87.1 vs 127.4 in provisional 2024 (gap 40.3 points); M75 gaps were 159.8 and 201.2 points.
- The NACE unknown-industry share fell from 30% (2013) to 8% (2023), with a 2016 redistribution (UNK -14,062; known sectors +12,962; total -1,100).

## Reproduction

All analyses are deterministic and use Python 3.14 with NumPy, pandas, SciPy, statsmodels, matplotlib and Pillow.

1. Stage 1 data check and analysis: `python scripts/stage1/stage1_eods_check.py`, `python scripts/stage1/stage1_eods_analysis.py`, `python scripts/stage1/stage1_eods_validation.py` (requires cached Eurostat source files described in `data/数据字典.md`).
2. Stage 2 panels and analysis: `python scripts/stage2/build_stage2_eods_panels.py`, `python scripts/stage2/analysis_stage2_eods.py`, `python scripts/stage2/verify_stage2_eods.py`, `python scripts/stage2/verify_stage2_doc_numbers_eods.py`.
3. Figures: `python figures/make_figures.py` followed by `python figures/verify_figures.py`.
4. Number reconciliation: `python manuscript/verify_numbers_en_v5_OM.py` (expects the stage-2 result files under a sibling stage2 directory in the local project layout).

## License

MIT License for code and documentation (see LICENSE). Eurostat data remain subject to the Eurostat reuse policy.
