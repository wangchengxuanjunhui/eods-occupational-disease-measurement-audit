# Numbers traceability · Manuscript_en_v4_JOMT.md

> Date: 2026-12-27 ｜ Stage: 阶段3-B-职业病登记测量审计 ｜ Target journal: Journal of Occupational Medicine and Toxicology (BMC / Springer Nature)
> Manuscript: `Manuscript_en_v4_JOMT.md` (259 lines, 6,999 main-text words, structured abstract 349 words, 6 keywords, 2 main tables, 3 figure captions, 26 references including 5 JOMT articles) with `Appendix_en_v2_JOMT.md` (Tables A1–A6).
> Primary sources: `阶段2-B-职业病登记测量审计/results_stage2.json` (524 assertions, 0 failed), `verify_stage2_result.json` (1,315 assertions, 0 failed), the seven derived panels, `external_validation.json`, `build_meta.json`, `figures/figure_sources.json`, `figures/verify_figures.json` (179/179 checks), and `本刊自引核验.json`.
> Machine verifier: `verify_numbers_en_v4.py` ran on 2026-12-27 and returned **372/372 checks passed, 0 failures, 0 uncovered numeric tokens** (`verify_numbers_en_v4_result.json`); v1 to v3 verifiers are retained as history. The verifier has two layers: explicit claim-to-JSON checks and a token-coverage pass over every numeric token in the manuscript (excluding references and document identifiers) and appendix.

## 1. Data integrity and sample reconciliation

| Claim in manuscript | Value | JSON path | Location |
|---|---:|---|---|
| Non-empty cells in `hsw_occ_n2` / `hsw_occ_isco` / `hsw_occ_ina` / `hsw_occ_cnr` | 8,512 / 5,420 / 252 / 312 | `data_integrity.datasets.*.nonnull_cells` | Results 1 |
| Sum of 16 diseases minus TOTAL | −5 (2013–2015), −2 (2016), +2 (2019), 0 elsewhere | `data_integrity.sum16_diseases_vs_total` | Results 1 |
| Sum of 22 industries minus TOTAL | 0 all 12 years | `data_integrity.sum22_sectors_vs_total` | Results 1 |
| NACE × ICD missing cross cells | 29–42 out of 352 cells per year (8.2%–11.9%): 29 in 2022, 42 in 2014, 41 in 2023 | `data_integrity.missing_cross_cells` | Results 1 |
| ISCO 2013 TOTAL excess over `hsw_occ_n2` | 11 (92,612 vs 92,601) | `data_integrity.isco_structure.2013.diff_vs_n2` | Results 1 |
| Derived panel row counts | 12 / 192 / 264 / 168 / 231 / 3,696 / 202 | panel CSVs; `build_meta.json` | Methods 2, Results 1 |
| 21-country CSV 2023 sum including Switzerland | 107,062 (Switzerland 2,022) | `external_validation.country_csv_2023_sum21_with_ch_total` | Results 1 |
| 20 EU countries with CSV vs EU aggregate, 2023 | 105,040 vs 105,159 (difference 119) | `external_validation.country_csv_2023_gap_total` | Results 1, Discussion |
| 21-country M75 vs EU aggregate, 2023 | 26,522 vs 26,540 (difference 18) | `external_validation.country_csv_2023_gap_m75` | Results 1 |
| 2013–2024 annual totals | 92,601; 91,616; 92,426; 91,326; 87,644; 90,192; 93,686; 71,124; 81,330; 83,006; 105,159; 117,979 | `annual_series.*.total_nr` | Abstract, Results 2, Table 1 |
| 2023–2024 change | 12,820 (12.19%) | derived: 117,979 − 105,159; `annual_series.2024.total_yoy_pct` | Results 2 |

## 2. Annual series and index (Table 1, Figure 1)

All cells of Table 1 are generated directly from `annual_series.*`:

| Column | JSON field |
|---|---|
| Total cases | `annual_series.<year>.total_nr` |
| Count index | `annual_series.<year>.count_index_2013` |
| EU INDEX | `annual_series.<year>.eu_index_total` |
| Gap (points) | `annual_series.<year>.gap_count_minus_index` |
| M75 cases | `annual_series.<year>.m75_nr` |
| M75 share | `annual_series.<year>.m75_share_pct` |
| M75 count index | `annual_series.<year>.m75_count_index_2013` |
| M75 EU INDEX | `annual_series.<year>.m75_eu_index` |
| UNK industry share | `annual_series.<year>.unk_sector_share_pct` |
| Cancer C cases | `annual_series.<year>.cancer_C_nr` |

Key narrative values: 2023 total 105,159 and increase 22,153 (26.69%) in `annual_series.2023`; M75 26,540 and increase 16,790 (172.21%) in `m75_jump`; 2013–2023 change +13.56% and M75 +197.97% in `three_series_trends.changes`.

## 3. Three-series trends (Table 2, abstract, Results 2, Discussion)

| Series | Window | JSON path |
|---|---|---|
| Official total | 2013–2023 | `three_series_trends.official_total` |
| Official total | 2013–2022 | `three_series_trends.official_total_2013_2022` |
| Counterfactual total | 2013–2023 | `three_series_trends.counterfactual_total` |
| Alternative counterfactual (France full net increase) | 2013–2023 | `three_series_trends.alternative_full_france_delta_total` |
| Official total, 2024 included | 2013–2024 | `three_series_trends.official_total_2013_2024_provisional` |
| Official M75 | 2013–2023 | `three_series_trends.official_m75` |
| Official M75 | 2013–2022 | `three_series_trends.official_m75_2013_2022` |
| Counterfactual M75 | 2013–2023 | `three_series_trends.counterfactual_m75` |
| Official M75, 2024 included | 2013–2024 | `three_series_trends.official_m75_2013_2024_provisional` |

Quasi-Poisson IRRs, CIs, p values and Pearson dispersions come from `three_series_trends.quasi_poisson.*`. Slope-difference estimates come from `three_series_trends.slope_difference_official_vs_counterfactual`. Counterfactual values 89,766 / 11,147 / indices 96.9 / 125.1 / gaps −1.2 / −13.1 and alternative total 88,589 come from `m75_jump.counterfactual` and `m75_jump.alternative_full_france_delta`.

## 4. Decomposition of the 2023 increase (Figure 2, Results 3)

| Claim | Value | JSON path |
|---|---:|---|
| France total 2022→2023 | 26,910 → 43,480 (+16,570; 74.8%) | `m75_jump.france_total_2022`, `france_total_2023`, `france_total_delta`, `france_share_of_eu_total_delta_pct` |
| France M75 2022→2023 | 107 → 15,500 (+15,393; 91.7%) | `m75_jump.france_m75_2022/2023/delta`, `france_share_of_eu_m75_delta_pct` |
| France M75 share of EU 2023 M75 | 58.4% | `m75_jump.france_m75_share_of_eu_m75_2023_pct` |
| France M75 share of French increase | 92.9% | `m75_jump.france_m75_share_of_france_total_delta_pct` |
| France disease deltas | M75 +15,393; M77 +843; G56 +275; M51 +266; M65 +173 | `m75_jump.france_disease_deltas` |
| Italy total / M75 2022→2023 | 23,056 → 28,008 (+4,952; 22.4%); 6,616 → 7,962 (+1,346; 8.0%) | `m75_jump.italy_*` |
| Italy disease deltas | M51 +1,613; M75 +1,346; G56 +716; M77 +660; M65 +266; H83 +200 | `m75_jump.italy_disease_deltas` |
| Spain total / M75 delta | +938 / +90 | `m75_jump.spain_total_delta`, `spain_m75_delta` |
| Rest-of-EU aggregate total / M75 delta | −307 / +51 | `m75_jump.rest_eu_aggregate_total_delta`, `rest_eu_aggregate_m75_delta` |
| Other CSV countries (excl. FR, IT, ES, CH) M75 delta | −33 | `m75_jump.rest_csv_excl_fr_it_es_m75_delta` |
| Top-6 country contribution to net EU increase | 101.4% (derived) | derived: (16,570 + 4,952 + 938) / 22,153 × 100 |
| Sector M75 deltas | C +3,771; G +2,691; F +2,546; Q +2,140; N +1,313; H +884; I +711; UNK +928 | `m75_jump.m75_by_sector` |
| Sector shares of M75 delta | C 22.46%; G 16.03%; F 15.16%; Q 12.75%; N 7.82%; H 5.27%; I 4.23%; UNK 5.53% | `m75_jump.m75_by_sector[].share_of_eu_m75_delta_pct` |
| Positive known sectors | 20 of 21 (only U fell 1→0) | `m75_jump.m75_by_sector_summary` |
| Spearman correlations | ρ 0.905 (2022 level vs delta), ρ 0.957 (2022 total vs M75 delta) | `m75_jump.m75_by_sector_summary.spearman_*` |
| Occupation M75 changes | OC7-9 6,070→17,976 (+11,906; 70.91%); OC1-5 1,809→6,459 (+4,650; 27.7%); OC5 +3,344; combined 98.6% | `m75_jump.m75_by_occupation_summary` |

## 5. EU INDEX divergence and median reconstruction (Results 4, Figure 1C)

| Claim | Value | JSON path |
|---|---:|---|
| Total count index vs EU INDEX 2023 / 2024 | 113.6 vs 98.1 (gap 15.5) / 127.4 vs 87.1 (gap 40.3) | `index_divergence.by_code.TOTAL` |
| M75 count index vs EU INDEX 2023 / 2024 | 298.0 vs 138.2 (gap 159.8) / 334.5 vs 133.3 (gap 201.2) | `index_divergence.by_code.M75` |
| Mean absolute gap 2013–2023 | TOTAL 6.68; M75 23.53; M51 24.03 | `index_divergence.by_code.*.mean_abs_gap` (verified) |
| 2023 concentration | FR 41.39%; IT 26.66%; ES 19.97%; top3 88.03%; HHI 2,846.5; 19 countries | `index_divergence.concentration.2023` |
| 2018 concentration | FR 35.85%; IT 24.37%; ES 23.29%; top3 83.5%; HHI 2,459.1 | `index_divergence.concentration.2018` |
| 2013 concentration | FR 51.93%; top3 83.23% | `index_divergence.concentration.2013` |
| 2023 EU CSV sum vs EU aggregate | 105,040 / 105,159; share 99.9% (derived) | derived: 105,040 / 105,159 × 100 |
| Median reconstruction TOTAL | 1 year within 0.2 pt (2014: 102.2); 3 within 2; 5 within 5; mean closest gap 6.1 | `index_divergence.median_reconstruction.TOTAL.summary` |
| Median reconstruction M75 | 5 exact years (2016, 2017, 2019, 2021, 2022); 7 within 5; mean gap 4.9 | `index_divergence.median_reconstruction.M75.summary` |
| 2023 M75 variants vs published | 72.2–120.6 vs 138.2; closest gap 17.6 | `index_divergence.median_reconstruction.M75.years.2023` |
| 2023 TOTAL variants vs published | 68.8–74.8 vs 98.1; closest gap 23.3 | `index_divergence.median_reconstruction.TOTAL.years.2023` |
| 2023 country index distribution | TOTAL 17 countries median 74.8 (14.0–143.5); M75 14 countries median 74.8 (max 640.0) | `index_divergence.country_index_2023` |

## 6. Reporting completeness and the 2016 redistribution (Results 5, Figure 3)

| Claim | Value | JSON path |
|---|---:|---|
| NACE UNK share | 29.59% (2013) → 12.26% (2016) → 7.94% (2019) → 7.67% (2023) → 7.68% (2024) | `unk_composition.nace_unk_series` |
| ISCO UNK share | 28.48% (2013) → 9.26% (2016) → 2.62% (2023) → 2.33% (2024) | `unk_composition.isco_unk_series` |
| 2016 redistribution | UNK −14,062; known +12,962; total −1,100; 19 sectors positive, 2 negative (B −59, U −172) | `unk_composition.unk_2016_break` |
| 2016 ISCO | UNK 21,276→8,457 (−12,819); manual 52,743→57,992; non-manual 12,812→18,913 | `unk_composition.unk_2016_break` |
| Pilot NACE completeness | 60% (2013) to 95% (2021–2022); our known share 70.41% (2013), 92.22% (2022); gaps +10.41 / −2.78 pp | `unk_composition.pilot_completeness_comparison` |
| Sector changes 2013–2023 | G +5,615 (+71.1%); C +5,530 (+26.1%); F +4,314 (+39.8%); Q +4,052 (+87.1%); N +2,953 (+84.0%); H +2,207 (+91.5%) | `unk_composition.sector_change_2013_2023` |
| Share changes with / without UNK | C 22.86→25.39% (+2.53) vs 32.47→27.50% (−4.97); F +2.71 vs −1.02 | `unk_composition.sector_change_2013_2023` |
| Manual occupation share with / without UNK | 51.08→67.79% vs 71.41→69.62%; non-manual excl. 21.23→25.01% | `unk_composition.occupation_composition` |
| Known vs UNK sector trends | +2.413%/yr (95% CI 0.53–4.33) vs −14.57%/yr (−19.97 to −8.81) | `unk_composition.trends` (verified) |

## 7. 2020 trough and recovery (Results 6)

| Claim | Value | JSON path |
|---|---:|---|
| 2019→2020 fall | −22,562 (−24.1%); ES −7,451, FR −6,621, IT −6,142; sum −20,214 (89.6%) | `trough_2020_2024.drop_2019_2020` |
| Decline by disease | G56 −6,635; M77 −4,732; M51 −2,737; M75 −2,231; M65 −1,715; H83 −1,418; L23 −707; J92 −576 | `trough_2020_2024.drop_2019_2020.disease_contributions` |
| 2020→2023 / 2020→2024 | +34,035 (+47.9%) / +46,855 (+65.9%) | `trough_2020_2024.recovery_2020_2023`, `recovery_2020_2024` |
| Ratios to 2019 | 75.9%, 86.8%, 88.6%, 112.2%, 125.9% | `trough_2020_2024.ratios_to_2019` |
| Trends | 2020–2024 +13.532% (11.887–15.2, p<0.001); 2019–2023 +3.931% (−7.024 to 16.176, p=0.498) | `trough_2020_2024.trends_2020_2024`, `trends_2019_2023` |
| U07 context | >27% of all recognised cases in 2021–2022 (pilot report p.49); 16 countries recognised COVID-19 as OD, 6 as accident or OD, ES/IT only accident at work (p.40) | `trough_2020_2024.covid_context`; stage 1 pilot report text |

## 8. Cancer series (Results 7, Table A6)

`cancer.<year>` fields `C_total`, `C34`, `C45`, `C34_share_pct`, `C45_share_pct`, `share_of_shortlist_total_pct`; trends in `cancer.trends_C_2013_2023`, `trends_C_2013_2022`, `trends_C_2013_2024`, `trends_C34_2013_2023`, `trends_C45_2013_2023`. C34 and C45 equal `hsw_occ_n2` in all 12 years (`data_integrity.cnr_structure.*.C34_equal`).

## 9. Sensitivity analyses (Table 2, Results 8)

Each row of Table 2 maps to `sensitivity.*`: `window_2013_2022`, `exclude_france`, `exclude_italy`, `exclude_france_and_italy`, `exclude_france_italy_spain`, `exclude_2020_2021`, `alternative_counterfactual_full_france_delta`, `exclude_2024`, `exclude_unk_industry_shares`, `estimator_comparison`.

## 10. External validation and documented context values

| Check | Value | Source |
|---|---|---|
| EU INDEX worked examples reproduced | all match (`True`) | `external_validation.eu_index_example_match` |
| 2023 CSV gap | total 119; M75 18 | `external_validation.country_csv_2023_gap_*` |
| French metadata quote | M759 and break in time series present | `external_validation.france_metadata_quote_present` |
| Pilot NACE completeness | [60, 95] | `external_validation.pilot_nace_completeness_2013_2022` |
| ESMS coverage | 2013–2023 (2024 in progress) | `external_validation.esms_coverage` |
| NODIS probable proportion | 2,901/4,651 = 62.37% | Chen et al. 2025 abstract (reference 12) |
| Underreporting range | 50%–95% | Khoe et al. 2026 abstract (reference 9) |
| Screening/legislation, recognition change, capacity | narrative only | references 5–7, 13, 14, 15–23 |

## 11. Values derived in text and their definitions

- 12,820 = 117,979 − 105,159 (2024 minus 2023 total); 12.19% from `annual_series.2024.total_yoy_pct`.
- 101.4% = (16,570 + 4,952 + 938) / 22,153 × 100 (France, Italy and Spain total increase over EU net increase).
- 99.9% = 105,040 / 105,159 × 100.
- 1.2% = 1,100 / 92,426 × 100 (2015–2016 total change).
- 2.36% = (12,999 − 12,692) / 12,999 × 100; 3.22% = (1,210 − 1,171) / 1,210 × 100.
- 62.37% = 2,901 / 4,651 × 100 (external, NODIS abstract).
- Appendix A1 changes are (2023 − 2013) / 2013 × 100 for each disease; Appendix A2 changes and M75 changes are from `industry_year_panel.csv` and `m75_by_sector`.

## 12. Verifier result

`verify_numbers_en_v4.py` on 2026-12-27:

- Explicit checks: 372 total, 372 passed, 0 failed (structure, annual series, three-series trends, quasi-Poisson, decomposition, EU INDEX, UNK, trough, cancer, sensitivity, external validation, references and 5 JOMT self-citations in text, appendix tables, abstract ≤350 words, body 6,999 words).
- Token coverage: 0 uncovered numeric tokens across the manuscript (references excluded) and appendix.
- One arithmetic error was caught and corrected during verification: the 2023–2024 increase was corrected from 12,779 to **12,820** cases (12.19%); the manuscript and this traceability file reflect the corrected value.
