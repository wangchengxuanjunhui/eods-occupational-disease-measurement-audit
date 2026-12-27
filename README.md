# Eurostat EODS recognised occupational disease measurement audit (EU, 2013-2023)

Data, derived panels, analysis scripts, figures, manuscript, gate records and reproducibility checks for the study:

**Measurement audit of recognised occupational diseases in the European Union, 2013-2023: coding discontinuities, the EU INDEX, and reporting completeness in Eurostat EODS**

Author: Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. ORCID: 0009-0002-9609-2968. Corresponding e-mail: 16263597@cumt.edu.cn.

Target journal: Journal of Occupational Medicine and Toxicology (JOMT, BMC / Springer Nature, eISSN 1745-6673). Status: final v4 stage 3 package (not submitted by the B lane; handed to the A lane for submission).

## Data sources

- Eurostat European Occupational Diseases Statistics (EODS), datasets `hsw_occ_n2`, `hsw_occ_isco`, `hsw_occ_ina`, `hsw_occ_cnr`, updated 14 December 2026, retrieved 27 December 2026 from the Eurostat API.
- 21 national CSV files published on the Eurostat occupational disease page, 2013-2023.
- Eurostat EODS methodological manual (2025), EODS pilot project final report (2026), EU INDEX methodological note (March 2024), EODS ESMS metadata (2026) and French 2023 EODS metadata.

All source data are public aggregate statistics; no individual-level or identifiable data are included in this repository. The raw cached source files are available from Eurostat and are not redistributed beyond the derived panels, which contain only published aggregate counts.

## Repository layout

- `manuscript/`: final manuscript v4 (`Manuscript_en_v4_JOMT.md`, main text 6,999 words, abstract 349 words, 26 references including 5 JOMT articles), Appendix v2 (`Appendix_en_v2_JOMT.md`, 5 pages, Tables A1-A6), STROBE checklist v4 (33/33 applicable sub-items reported), number traceability document, JOMT self-citation record, target-journal assessment, innovation self-assessment, gate A/C/B/writing-gate records, pre-submission checklist and handoff list, number verifier v4 and its result, Gate A proof PDFs.
- `data/`: seven derived panels (annual, disease-year, industry-year, occupation-year, country-year, country-disease-year, country concentration), `results_stage2.json` (524 assertions), `verify_stage2_result.json` (1,315 independent assertions), `build_meta.json`, `external_validation.json`, `stage2_numbers_reconciliation.json`, analysis plan, data dictionary and stage 2 results document.
- `figures/`: Figure 1-3 (600 dpi PNG and TIFF), source CSVs, `make_figures.py`, `verify_figures.py`, `verify_figures.json` (179/179 checks) and `figure_sources.json`.
- `scripts/stage1/` and `scripts/stage2/`: analysis and independent verification scripts for stage 1 and stage 2.
- `gates/gateB/`: prompts, raw model replies and text extracts for the multi-vendor Gate B review (DeepSeek, Zhipu, local Qwen; SiliconFlow timeouts documented).
- `gates/`: writing-gate JSON records.

## Verification summary

- Stage 2: 524 main-analysis assertions and 1,315 independent verification assertions, all passed.
- Stage 3 number reconciliation (`manuscript/verify_numbers_en_v4.py`): 372/372 checks passed, 0 failures, 0 uncovered numeric tokens.
- Figure verification: 179/179 checks passed; 3 figures at 600 dpi PNG and TIFF with source CSVs.
- Gate A: 18-page main proof and 5-page appendix proof visually inspected page by page; PASS.
- Gate B: 3 vendors completed reviews (DeepSeek deepseek-v4-pro adversarial; Zhipu glm-4-flash verification; local Ollama qwen2.5:7b independent). v1 identified one P0 (missing-cell denominator) and P1 fixes were implemented in v2-v4; final v4 confirmed by DeepSeek and Zhipu with No P0 remains and No P1 remains (Accept). SiliconFlow chat endpoint timed out during the review window and was documented, not used.
- Gate C: `gate_text.py` FAIL 0 / WARN 0 on all final documents. Writing-gate: PASS_WITH_WARN, AI score 32.9 (low, threshold 40); 3 warnings for the statistical term "robust".
- `paper_quality_gate.py`: 100/100 PASS. JOMT self-citations: 5 articles, reference_verify 5/5 VERIFIED, retraction_check 5/5 clear.

## Key results

- Recorded cases rose from 92,601 (2013) to 105,159 (2023). The 2023 increase of 22,153 (26.69%) was concentrated in France and in shoulder lesions (M75): France contributed 15,393 of the 16,790 M75 increase (91.7%) and 16,570 of the 22,153 total increase (74.8%). French metadata attribute this to a corrected mapping reclassifying cases to M759.
- Removing the 2023 French M75 increment gives a counterfactual 2023 total of 89,766 (+8.14%) and M75 of 11,147 (+14.33%); the 2013-2023 total trend is then -1.235% per year (95% CI -2.38 to -0.077; p=0.037) rather than -0.522% (p=0.640).
- The median-based EU INDEX (98.1 in 2023) diverges from the count index (113.6 in 2023; gap 15.5 points) and from 87.1 vs 127.4 in 2024 (gap 40.3 points).
- The NACE unknown-industry share fell from 29.59% (2013) to 7.67% (2023), with a 2016 redistribution (UNK -14,062; known sectors +12,962; total -1,100).

## Reproduction

All analyses are deterministic and use Python 3.14 with NumPy, pandas, SciPy, statsmodels, matplotlib and Pillow.

1. Stage 1 data check and analysis: `python scripts/stage1/stage1_eods_check.py`, `python scripts/stage1/stage1_eods_analysis.py`, `python scripts/stage1/stage1_eods_validation.py` (requires cached Eurostat source files described in `data/数据字典.md`).
2. Stage 2 panels and analysis: `python scripts/stage2/build_stage2_eods_panels.py`, `python scripts/stage2/analysis_stage2_eods.py`, `python scripts/stage2/verify_stage2_eods.py`, `python scripts/stage2/verify_stage2_doc_numbers_eods.py`.
3. Figures: `python figures/make_figures.py` followed by `python figures/verify_figures.py`.
4. Number reconciliation: `python manuscript/verify_numbers_en_v4.py`.

## License

MIT License for code and documentation (see LICENSE). Eurostat data remain subject to the Eurostat reuse policy.
