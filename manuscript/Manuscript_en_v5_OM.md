# Measurement audit of recognized occupational diseases in the EU, 2013–2023

**Word count:** 2,947 words (Introduction through Discussion, excluding abstract, teaser text, key learning points, references, tables and figure legends)

**Tables and figures:** 2 tables and 3 figures; Supplementary Tables S1–S6 and STROBE checklist

## Teaser text

Eurostat's European Occupational Diseases Statistics count recognized occupational diseases, whereas its EU INDEX is a median of country indices; the two can diverge. In 2013–2023 the largest single-year rise coincided with a documented French coding correction, and the 2023 count index exceeded the EU INDEX by 15.5 points (159.8 for shoulder lesions). A 2016 redistribution shifted cases between known and unknown categories. Analysts should report parallel series and category shares.

## Abstract

**Background:** The European Occupational Diseases Statistics (EODS) report recognized occupational diseases from 24 EU member states and Switzerland; counts depend on recognition, coding and reporting practice.

**Aims:** To audit the 2013–2023 EODS series, EU INDEX and classification discontinuities.

**Methods:** We analysed four Eurostat EODS tables and 21 national CSV files, compared counts with a counterfactual removing the 2023 French shoulder-lesion (M75) increment and with 2013–2022, estimated log-linear and quasi-Poisson trends, decomposed the 2023 increase, reconstructed the median-based EU INDEX and examined the unknown-industry share.

**Results:** Recorded cases rose from 92,601 (2013) to 105,159 (2023), a 2023 increase of 22,153 (27%) including 16,790 M75 cases (172%). France recorded an M75 rise of 15,393 (107 to 15,500; 92% of the EU M75 increase) and a total increase of 16,570 (75% of the EU total), coinciding with a corrected mapping in French metadata. Counterfactual 2023: total 89,766 (+8%) and M75 11,147 (+14%). The official 2013–2023 trend was not significant, whereas the 2013–2022 and counterfactual series declined. The EU INDEX was 98.1 against a count index of 113.6 in 2023 (gap 15.5 points). The unknown-industry share fell from 30% to 8%, with a 2016 redistribution (UNK −14,062, known +12,962, total −1,100).

**Conclusions:** EODS counts and their divergence from the median-based EU INDEX reflect coding, reporting and recognition practice. Trend analyses should report parallel series, unknown-category shares and index construction.

**Keywords:** occupational diseases; health statistics; measurement; European Union; surveillance; musculoskeletal diseases

## Key learning points

- **What is already known about this subject:** Recorded occupational disease counts depend on national recognition, coding and reporting practice, and underreporting is common across surveillance systems.
- **What this study adds:** In Eurostat EODS, the largest single-year rise in recognized occupational disease coincided with a documented French coding correction, and the median-based EU INDEX diverged sharply from the count index.
- **What impact this may have on practice or policy:** Occupational health professionals and policy makers should read EODS alongside parallel series, unknown-category shares and index construction, and data producers should document classification changes before counts are used to prioritize prevention.

## Introduction

Eurostat publishes the European Occupational Diseases Statistics (EODS) as experimental statistics on recognized occupational diseases in the European Union [1,2]. Countries voluntarily submit cases recognized under national law for 16 disease codes and common industry and occupation categories; the collection covers 24 EU member states and Switzerland and reports the year of first recognition [1,3,4]. It is the only harmonized source for comparing recorded cases across Europe.

Comparability depends on measurement. National recognition systems differ in compensable diseases, evidence required, the role of occupational physicians and the route of recording [5,6], and underreporting is common: reported cases may capture 50% to 95% less than true occurrence [7]. Claims and notification records [8,9], diagnostic error [10], insurance design [11], referral criteria [12] and physician capacity [13] further shape recorded cases. Single-country studies show that screening and changes in legislation or recognition criteria produce jumps in counts [14,15], with similar reports from four countries [16-19]; register analyses describe single systems [20], reporting interventions have limited effects [21], and survey exposure trends do not map onto recognized counts [22].

The EODS aggregate series has not itself been studied. Counts are read as reflecting disease burden, yet the aggregate is a sum of national counts, whereas the EU INDEX is the median of country indices with 2013 as base [3]: a sum is dominated by large countries, a median resists one country's outlier. We therefore audited the EODS tables for 2013–2023: what the series shows once the 2023 French coding correction is handled, which country and disease produced the 2023 increase, how far count index and EU INDEX diverge, and how unknown industry and occupation shares changed.

## Methods

We retrieved four Eurostat EODS datasets through its application programming interface (API) on 27 December 2026 [23] — hsw_occ_n2 (industry by disease), hsw_occ_isco (occupation by disease), hsw_occ_ina (EU INDEX) and hsw_occ_cnr (occupational cancer) — plus 21 national comma-separated value (CSV) files and metadata, all updated 14 December 2026. Diseases follow the 16-code shortlist (M75, shoulder lesions) [1]; industries followed the Statistical Classification of Economic Activities in the European Community (NACE; A–U and UNK, unknown or not reported) and occupations followed the International Standard Classification of Occupations 2008 (ISCO-08; manual OC7-9, non-manual OC1-5). Missing cells were never treated as zero. EE, IE, CY and SI had no public CSV; DE, EL and PT did not participate; Spain's file began 2018, Denmark missed 2021, Luxembourg 2017, Latvia 2016, Malta 2014–2018 and 2020; Austria omitted M51, M65 and M75.

The main window was 2013–2023. The API returned 2024 values, but metadata stated 2013–2023 with 2024 in progress [4] and national files ended in 2023, so 2024 was aggregate-only provisional and excluded from main analyses. The count index is the EU count relative to 2013 (2013 = 100). The EU INDEX is Eurostat's published median of country indices with 2013 as base, excluding Switzerland and Iceland [3]; the gap is the count index minus EU INDEX. Three series were built: official; counterfactual removing France's 2023 M75 increment (15,500 minus 107, equal to 15,393), giving 89,766 total and 11,147 M75; and break-free 2013–2022. The 15,393 value is the observed jump, not an official count. The UNK share is UNK divided by the total; shares excluding UNK use the 21 known sectors, likewise for occupations. Country concentration used the Herfindahl–Hirschman index (HHI).

We fitted log-linear ordinary least-squares (OLS) regression of the log annual count on year with HC1 heteroskedasticity-consistent standard errors, reporting the annual rate ratio (exponentiated slope) with 95% confidence interval (CI) from slope ± 1.96 × SE. A Poisson generalized linear model (GLM) with year only gave a quasi-Poisson incidence rate ratio (IRR) when Pearson dispersion exceeded 1, scaled by the dispersion; a count ratio per year without person-time. Disagreement in significance is described. The 2023 increase was decomposed by country, disease, industry and occupation, and Spearman correlations compared 2022 levels with 2022–2023 increments. EU INDEX divergence was examined by country concentration and median reconstruction for TOTAL, M75, G56 and C34 under four variants, verifying the mechanism and giving bounds. NACE and ISCO UNK changes were analysed annually and the 2015–2016 step compared with the pilot report [2]. Ten sensitivity analyses were prespecified (Table 2). External checks used the EU INDEX worked examples [3], the 2023 CSV reconciliation, French 2023 metadata [24], the pilot report [2] and Eurostat metadata [4]. Analyses used Python 3.14; the main script contained 524 assertions, an independent script re-parsed the original files (1,315 assertions), and a third reconciled 178 of 178 report numbers. Reporting follows the Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement [25] (checklist in Supplementary Material). No ethics approval was required for aggregate public data. An artificial intelligence (AI)-based writing assistant was used for language editing; the author reviewed and verified all content and analyses.

## Results

The API datasets were internally consistent: 22 industries summed to TOTAL in all 12 years and C34/C45 equalled hsw_occ_n2 yearly. In 2023 the 19 EU countries with public rows summed to 105,040 against the EU total of 105,159 (difference 119); the 21-country M75 total was 26,522 against 26,540 (difference 18).

Recorded cases fell from 92,601 in 2013 to 87,644 in 2017, reached 93,686 in 2019, dropped to 71,124 in 2020, recovered to 83,006 in 2022 and rose to 105,159 in 2023; the provisional 2024 value was 117,979 (Table 1, Figure 1A). The 2023 increase was 22,153 (27%) and the 2024 value 12,820 (12%); over 2013–2023 the total rose by 14% and M75 from 8,907 to 26,540 (198%).

The official total showed no clear trend over 2013–2023 (rate ratio 0.995, 95% CI 0.973 to 1.017, NS), whereas the break-free 2013–2022 window and counterfactual series declined (0.982, 0.970 to 0.994; P <0.01; and 0.988, 0.976 to 0.999; P <0.05) (Table 2); quasi-Poisson IRRs were 0.996, 0.983 and 0.988 (P <0.05 only for 2013–2022). For M75, the official rate ratio was 1.064 (0.980 to 1.156, NS) while the quasi-Poisson IRR was 1.097 (1.016 to 1.185; P <0.05; dispersion 1,598.5); the 2013–2022 rate ratio was 1.013 (0.989 to 1.037, NS) and the counterfactual 1.023 (0.999 to 1.048, NS).

The 2023 total increase of 22,153 was concentrated in France (26,910 to 43,480; +16,570, 75% of the EU increase), Italy (23,056 to 28,008; +4,952, 22%) and Spain (+938, 4%), which together accounted for 101% of the net EU increase because the rest fell by 307 (Figure 2A). For M75, France rose from 107 to 15,500 (+15,393; 92% of the EU M75 increase) and Italy from 6,616 to 7,962 (+1,346; 8%). French 2023 metadata reported a corrected error converting Caisse nationale de l'assurance maladie (CNAM) nomenclature to International Classification of Diseases (ICD) codes that reclassified cases to M759 and provoked a break in time series [24]. Italy's increase was spread across diseases (M51 +1,613; 33% of its increase; M75 +1,346; 27%; G56 +716; 14%) and grew by 21% without a metadata explanation.

The M75 increase was spread across industries and occupations in proportion to their size. Manufacturing contributed 3,771 (22% of the M75 increase), wholesale and retail trade 2,691 (16%), construction 2,546 (15%), health and social work 2,140 (13%) and administrative and support services 1,313 (8%) (Supplementary Table S2); 20 of 21 known industries rose. A sector's 2022 M75 level correlated with its increment (rho 0.905; P <0.001). Manual occupations OC7-9 rose from 6,070 to 17,976 (+11,906; 71%) and non-manual OC1-5 from 1,809 to 6,459 (+4,650; 28%), together 99%. This pattern is consistent with a national coding correction rather than a single-sector exposure change.

Count index and EU INDEX tracked each other from 2013 to 2019 within 12 points (Table 1, Figure 1B); from 2021 the count index was above the EU INDEX, with gaps of 15.5 points in 2023 (113.6 against 98.1) and 40.3 points in provisional 2024 (127.4 against 87.1), and M75 gaps of 159.8 (298.0 against 138.2) and 201.2 (334.5 against 133.3). The methodological note states that the EU INDEX is the median of country indices and absolute count changes do not influence it [3]. In 2023 France, Italy and Spain accounted for 41%, 27% and 20% of the 19-country sum (88%; HHI 2,846.5): a sum is dominated by large countries, while the median is set by the middle of the distribution. With the French increment removed, the counterfactual count index was 96.9 for the total and 125.1 for M75, within 1.2 and 13.1 points of the published EU INDEX (official gaps 15.5 and 159.8).

Reconstructing medians from public files reproduced the mechanism but not exact values: 5 of 10 M75 years matched to one decimal place, and in 2023 the four M75 variants ranged from 72.2 to 120.6 against a published 138.2 (TOTAL 68.8 to 74.8 against 98.1), because public files omit EE, IE, CY and SI and differ in estimated cells.

The NACE UNK share fell from 30% (27,397 cases) in 2013 to 27% in 2015, 12% (11,193) in 2016 and 8% (8,062) in 2023; the known-industry share rose from 70% to 92%. The pilot report recorded NACE completeness of 60% in 2013 and 95% in 2021–2022 [2]; our known-sector share differed by 10 percentage points in 2013 and 3 in 2022 because shortlist tables report UNK as a category.

Between 2015 and 2016 (Figure 3A) the NACE UNK count fell by 14,062 (25,255 to 11,193) while known-sector cases rose by 12,962 (67,171 to 80,133), with the total falling by only 1,100 (92,426 to 91,326); 19 of 21 known industries gained cases. ISCO UNK fell alongside, with the total almost unchanged, a pattern consistent with a completeness discontinuity.

ISCO UNK fell from 28% (26,376) in 2013 to 3% (2,760) in 2023. The manual share rose from 51% to 68% with UNK in the denominator but fell from 71% to 70% excluding UNK, while the non-manual share rose from 21% to 25% excluding UNK. With UNK included, manufacturing's share rose from 23% to 25% and construction's from 12% to 14%; with UNK excluded, manufacturing fell from 32% to 28% and construction from 17% to 16%. Sector rankings were identical (Spearman rho 1.0). Over 2013–2023 known-sector cases rose (rate ratio 1.024, 1.005 to 1.043; P <0.05) while UNK cases fell (0.854, 0.800 to 0.912; P <0.001).

Between 2019 and 2020 the total fell by 22,562 cases (−24%), from 93,686 to 71,124; Spain (−7,451), France (−6,621) and Italy (−6,142) contributed 90% of the decline. From 2020 to 2023 the total rose by 34,035 (+48%); relative to 2019, totals were 76%, 87%, 89%, 112% and 126% in 2020–2024. The 2020–2024 rate ratio was 1.135 (1.119 to 1.152; P <0.001), whereas the 2019–2023 rate ratio was 1.039 (0.930 to 1.162, NS). The pilot report noted that U07 absorbed more than 27% of recognized cases in 2021–2022 and that recognition varied across countries [2]; shortlist tables exclude U07, so the trough and recovery cannot be read as pure change in disease occurrence.

The cancer table's C total fell from 3,978 in 2013 to 3,500 in 2023 and was 3,572 in 2024 (4%, 3% and 3% of the shortlist total); the 2020 value was 3,094, 20% below 2019. C34 (1,226 in 2023; 35% of C) and C45 (1,553; 44%) equalled hsw_occ_n2 in all 12 years. The C total declined over 2013–2023 (rate ratio 0.979, 0.970 to 0.988; P <0.001), as did C34 (0.965, 0.959 to 0.972; P <0.001), whereas C45 did not (0.988, 0.977 to 1.000, NS). The cancer table includes voluntary reports outside the shortlist.

Sensitivity analyses (Table 2) showed that excluding France removed the 2023 discontinuity: the total rate ratio was 1.002 (0.988 to 1.015, NS) over 2013–2023 and 0.995 (0.980 to 1.011, NS) over 2013–2022, while M75 rose (1.046, 1.032 to 1.061; P <0.001). Excluding France, Italy and Spain, the 2023 total fell by 2% and M75 by 3%; excluding both France and Italy gave an M75 rate ratio of 1.039 (1.032 to 1.047; P <0.001), and excluding 2020–2021 a 2013–2022 total rate ratio of 0.991 (0.982 to 1.000; P <0.05).

## Discussion

Three features change how the EODS series can be read. First, the largest relative annual increase, the 2023 rise of 27% in total recognized occupational diseases and 172% in M75, coincided with a documented French coding correction: France contributed 92% of the EU M75 increase and 75% of the EU total increase, and its 2023 metadata report a corrected processing error reclassifying cases to M759, a break in time series [24]. Removing the French M75 increment lowers the 2023 rise from 27% to 8% and yields a declining counterfactual series (rate ratio 0.988, 95% CI 0.976 to 0.999; P <0.05) where the official series shows no trend (0.995, 0.973 to 1.017, NS). Second, the EU INDEX and count index can diverge sharply: the EU INDEX is a median of country indices not affected by absolute count changes [3], so an increase in one large country can move the count index without moving the median; in 2023 the divergence was 15.5 points for the total and 159.8 for M75. Third, industry and occupation classifications contain discontinuities: between 2015 and 2016 the NACE UNK share fell from 27% to 12% and the ISCO UNK share from 23% to 9% while the total fell by only 1%.

The audit uses all published EODS tables and public national files, repeats every number through independent parsers and assertions, and reports three parallel series and both trend estimators. It is limited by aggregate administrative data: we lacked the microdata used for the EU INDEX, and public files lack four EU countries and some country-years, so the median reconstruction cannot reproduce the official index exactly. The French increment is an observed jump, not an official count; the Italian increase has no metadata explanation; 2024 values are provisional; and U07 lies outside the shortlist. The analysis is descriptive: trend intervals describe time-series variation, not sampling uncertainty, and HC1 standard errors ignore positive serial correlation.

These findings define what EODS can support: an administrative record of recognized cases under national rules, not a measure of incidence or burden. Khoe et al. estimated that reported cases capture 50% to 95% less than true occurrence [7]; our results add that even reported cases change with coding into the shortlist, industry and occupation categories. This matches false-negative predominance [10], the NODIS analysis in which only 62% of reported musculoskeletal cases were judged probable [12], claims reflecting exposure, smoking, occupation and compensation design [11], the role of notification and compensation routes [8,9], and differences in occupational health service capacity [13]. Stocks et al. pooled trends from ten national systems [5]; Oksa et al. and Larese Filon et al. documented screening, legislative and recognition-criteria jumps in Finland and Italy [14,15]. Single-country reports from Turkey, the Czech Republic, Spain and France [16-19], German survey data [22], global burden indicators [26] and sector studies [27-29] likewise rely on national data comparability.

Recognition counts are used to prioritize prevention. If a country streamlines coding or recognition criteria, the count can rise without a change in exposure; if reporting completeness improves, the apparent trend can fall for categories whose UNK share shrinks. A measurement audit cannot replace exposure evidence, but it can prevent a miscoding correction being reported as a rise in occupational disease. Simple safeguards are to compare the count index with the EU INDEX, decompose large changes by country and disease, check sector proportionality, inspect the UNK share, and read national metadata for break statements. Aggregate trends should be reported with parallel series and compositions with a second denominator excluding UNK, because the 2016 redistribution shows that falling UNK can reverse share trends for manufacturing and construction. Data producers should document breaks in machine-readable form, as the French metadata do; the Italian increase remains a signal requiring confirmation.

Several questions remain: the size of the French reclassification, the Italian increase and the drivers of the 2016 UNK redistribution cannot be determined from public files; microdata or national records would allow these to be quantified and the EU INDEX reconstructed exactly. Linking EODS with exposure surveys, claims and cohort data would separate recognition and coding changes from disease occurrence, and applying the audit approach elsewhere would test its generalizability.

The EODS counts, the EU INDEX and the industry and occupation tables are three distinct measurements. They should be read as an administrative record of recognition, with parallel series, unknown-category shares and documented classification breaks reported before aggregate trends are interpreted as burden.

## Declarations

**Ethics approval and consent to participate:** Not applicable. The study used publicly available aggregate data from Eurostat and national statistical authorities; no individual-level or identifiable data were accessed.

**Consent for publication:** Not applicable.

**Availability of data and materials:** The EODS datasets are publicly available from Eurostat (https://ec.europa.eu/eurostat/web/health/data/database). The derived panels, analysis scripts, figure sources and a reproducible archive are available in a public repository; the repository URL is provided in the Title Page and is withheld from this anonymized main file for double-anonymized review.

**Competing interests:** The author declares no competing interests.

**Funding:** This research received no specific grant from any funding agency in the public, commercial or not-for-profit sectors.

**Authors' contributions:** The author designed the study, collected the data, performed the analysis, interpreted the results and wrote the manuscript.

**Acknowledgements:** Not applicable.

**Generative AI disclosure:** The author used an AI-based writing assistant during language preparation and editing of this manuscript and reviewed and verified all content and analyses (see also Supplementary Material, STROBE checklist).

## Abbreviations

CI: confidence interval; CNAM: Caisse nationale de l'assurance maladie; EODS: European Occupational Diseases Statistics; EU: European Union; HHI: Herfindahl–Hirschman index; ICD: International Classification of Diseases; IRR: incidence rate ratio; ISCO: International Standard Classification of Occupations; M75: ICD-10 code for shoulder lesions; NACE: Statistical classification of economic activities in the European Community; UNK: unknown or not reported.

## References

1. Eurostat. European Occupational Diseases Statistics (EODS): methodological manual. 2025 edition. Luxembourg: Publications Office of the European Union; 2025. doi:10.2785/6569732.
2. Eurostat. European Occupational Diseases Statistics (EODS): pilot project final report. Luxembourg: Publications Office of the European Union; 2026. doi:10.2785/4664744.
3. Eurostat. Methodological note on the EU INDEX. Luxembourg: Eurostat; 2024.
4. Eurostat. European Occupational Diseases Statistics (EODS): ESMS metadata (hsw_occ). Luxembourg: Eurostat; 2026. https://ec.europa.eu/eurostat/cache/metadata/en/hsw_occ_esms.htm.
5. Stocks SJ, McNamee R, van der Molen HF, Paris C, Urban P, Campo G, et al. Trends in incidence of occupational asthma, contact dermatitis, noise-induced hearing loss, carpal tunnel syndrome and upper limb musculoskeletal disorders in European countries from 2000 to 2012. Occup Environ Med. 2015;72(4):294–303. doi:10.1136/oemed-2014-102534.
6. Carder M, Bensefa-Colas L, Mattioli S, Noone P, Stikova E, Valenty M, et al. A review of occupational disease surveillance systems in Modernet countries. Occup Med (Lond). 2015;65(8):615–625. doi:10.1093/occmed/kqv081.
7. Khoe LC, Fitriana Saldi SR, Isbayuputra M, Mansyur M, Wiseman V, Asante A. Global reporting and underreporting of occupational diseases: a systematic review. PLoS One. 2026;21(3):e0345318. doi:10.1371/journal.pone.0345318.
8. Puyat JH, Banal MA, Vigo D, McLeod CB. Impact of COVID-19 on mental disorder claims among healthcare workers. Occup Med (Lond). 2026;76(2):150–153. doi:10.1093/occmed/kqag002.
9. Ladegaard Y, Dalgaard VL, Conway PM, Eller NH, Skakon J, Maltesen T, et al. Notified occupational mental disorders: associations with health and income. Occup Med (Lond). 2023;73(2):66–72. doi:10.1093/occmed/kqad007.
10. Moon J, Yoo H. Misdiagnosis in occupational and environmental medicine: a scoping review. J Occup Med Toxicol. 2021;16:33. doi:10.1186/s12995-021-00325-z.
11. Syurin S, Vinnikov D. Occupational disease predictors in the nickel pyrometallurgical production: a prospective cohort observation. J Occup Med Toxicol. 2022;17:21. doi:10.1186/s12995-022-00362-2.
12. Chen PH, Chu PC, Huang CC, Chen CH, Guo YL, Su TC, et al. Referral criteria for occupational musculo-skeletal diseases: analysis of 7-year (2012–2018) NODIS data. J Occup Med Toxicol. 2025;20:33. doi:10.1186/s12995-025-00481-6.
13. Krakov Ayala O, Zack O, Sagiv OY, Slodownik D, Raanan R, Alperovitch-Najenson D, et al. Disparities in occupational health services: an international comparative study. J Occup Med Toxicol. 2023;18:21. doi:10.1186/s12995-023-00386-2.
14. Oksa P, Sauni R, Talola N, Virtanen S, Nevalainen J, Saalo A, et al. Trends in occupational diseases in Finland, 1975–2013: a register study. BMJ Open. 2019;9(4):e024040. doi:10.1136/bmjopen-2018-024040.
15. Larese Filon F, Spadola O, Colosio C, van der Molen HF. Trends in occupational diseases in Italian industry and services from 2006 to 2019. Med Lav. 2023;114(4):e2023035. doi:10.23749/mdl.v114i4.14637.
16. Şahin ER, Gümüşçubuk YK. Official incidence and trends of occupational musculoskeletal disorders in Turkey in 2014–2024: implications for occupational health. Arh Hig Rada Toksikol. 2026;77(3):228–234. doi:10.2478/aiht-2026-77-4133.
17. Tuček M, Vaněček V. Musculoskeletal disorders and working risk factors. Cent Eur J Public Health. 2020;28(Suppl):S06–S11. doi:10.21101/cejph.a6183.
18. Gehanno JF, Letalon S, Gislard A, Rollin L. Inequities in occupational diseases recognition in France. Rev Epidemiol Sante Publique. 2019;67(4):247–252. doi:10.1016/j.respe.2019.04.054.
19. Benavides FG, Ramada JM, Ubalde-López M, Delclos GL, Serra C. A hospital occupational diseases unit: an experience to increase the recognition of occupational disease. Med Lav. 2019;110(4):278–284. doi:10.23749/mdl.v110i4.8138.
20. Nowak-Pasternak J, Lipińska-Ojrzanowska A, Świątkowska B. Silicosis after short-term exposure. Occup Med (Lond). 2023;73(1):33–35. doi:10.1093/occmed/kqac113.
21. Curti S, Sauni R, Spreeuwers D, De Schryver A, Valenty M, Rivière S, et al. Interventions to increase the reporting of occupational diseases by physicians. Cochrane Database Syst Rev. 2015;(3):CD010305. doi:10.1002/14651858.CD010305.pub2.
22. Beller J, Graßhoff J, Safieddine B. Physical working conditions over time: a repeated cross-sectional study in German employees. J Occup Med Toxicol. 2024;19:24. doi:10.1186/s12995-024-00423-8.
23. Eurostat. European Occupational Diseases Statistics: datasets hsw_occ_n2, hsw_occ_isco, hsw_occ_ina and hsw_occ_cnr (updated 14 December 2026). Luxembourg: Eurostat; 2026. https://ec.europa.eu/eurostat/web/health/data/database.
24. France. EODS 2023 country metadata (France). Paris: Caisse nationale de l'assurance maladie; 2023 (submitted to Eurostat; metadata file FR-metadata.xlsx).
25. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. PLoS Med. 2007;4(10):e296. doi:10.1371/journal.pmed.0040296.
26. Pega F, Al-Emam R, Cao B, Davis C, Edwards S, Gagliardi D, et al. New global indicator for workers' health: mortality rate from diseases attributable to selected occupational risk factors. Bull World Health Organ. 2023;101(6):418–430. doi:10.2471/BLT.23.289703.
27. van der Molen HF, Marsili C, Vitali A, Colosio C. Trends in occupational diseases in the Italian agricultural sector, 2004–2017. Occup Environ Med. 2020;77(5):340–343. doi:10.1136/oemed-2019-106168.
28. Jarolímek J, Urban P. Twenty year development of occupational diseases in the Czech Republic: medical and geographical aspects. Cent Eur J Public Health. 2014;22(4):251–256. doi:10.21101/cejph.a4063.
29. Moar JMR, Alvarez-Campana JM, Míguez JL, González LML, Ramos D. Comparative study of the relevance of musculoskeletal disorders between the Spanish and the European working population. Work. 2015;51(4):645–656. doi:10.3233/WOR-152027.

## Tables

### Table 1. Annual EU aggregate series for recognized occupational diseases, 2013–2024

| Year | Total cases | Count index | EU INDEX | Gap (index points) | M75 cases | M75 share (%) | M75 count index | M75 EU INDEX | UNK industry share (%) | Cancer C cases |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2013 | 92,601 | 100.0 | 100.0 | 0.0 | 8,907 | 10 | 100.0 | 100.0 | 30 | 3,978 |
| 2014 | 91,616 | 98.9 | 102.2 | −3.3 | 7,759 | 8 | 87.1 | 94.3 | 28 | 3,890 |
| 2015 | 92,426 | 99.8 | 100.0 | −0.2 | 7,623 | 8 | 85.6 | 97.4 | 27 | 3,888 |
| 2016 | 91,326 | 98.6 | 100.0 | −1.4 | 7,510 | 8 | 84.3 | 100.0 | 12 | 3,894 |
| 2017 | 87,644 | 94.6 | 98.5 | −3.9 | 7,772 | 9 | 87.3 | 113.4 | 10 | 3,971 |
| 2018 | 90,192 | 97.4 | 86.2 | 11.2 | 8,876 | 10 | 99.7 | 87.5 | 9 | 3,908 |
| 2019 | 93,686 | 101.2 | 93.3 | 7.9 | 9,422 | 10 | 105.8 | 100.0 | 8 | 3,848 |
| 2020 | 71,124 | 76.8 | 75.4 | 1.4 | 7,191 | 10 | 80.7 | 88.9 | 8 | 3,094 |
| 2021 | 81,330 | 87.8 | 73.7 | 14.1 | 8,685 | 11 | 97.5 | 100.0 | 8 | 3,258 |
| 2022 | 83,006 | 89.6 | 75.0 | 14.6 | 9,750 | 12 | 109.5 | 100.0 | 8 | 3,309 |
| 2023 | 105,159 | 113.6 | 98.1 | 15.5 | 26,540 | 25 | 298.0 | 138.2 | 8 | 3,500 |
| 2024a | 117,979 | 127.4 | 87.1 | 40.3 | 29,798 | 25 | 334.5 | 133.3 | 8 | 3,572 |

Count index, EU aggregate count relative to 2013 (2013 = 100). EU INDEX, published median of country indices (2013 = 100). Gap, count index minus EU INDEX in index points. M75, ICD-10 code for shoulder lesions. UNK, unknown industry (NACE). Cancer C, total from hsw_occ_cnr, which includes voluntary reports outside the shortlist. Percentages are rounded to the nearest whole number. a2024 values are aggregate-only provisional figures (Eurostat metadata state 2024 in progress) and were excluded from the main trend estimation and country comparisons. Removing the French M75 increment of 15,393 from the 2023 values gives the counterfactual 2023 total of 89,766 and M75 of 11,147.

### Table 2. Trends in recognized occupational disease counts across series and sensitivity analyses

| Series or specification | Window | n | Annual rate ratio (95% CI) | P (HC1) | Quasi-Poisson IRR (95% CI) | P (QP) | Pearson dispersion |
|---|---|---:|---:|---|---:|---|---:|
| Official total | 2013–2023 | 11 | 0.995 (0.973 to 1.017) | NS | 0.996 (0.977 to 1.015) | NS | 913.7 |
| Official total | 2013–2022 | 10 | 0.982 (0.970 to 0.994) | <0.01 | 0.983 (0.969 to 0.997) | <0.05 | 382.4 |
| Counterfactual total | 2013–2023 | 11 | 0.988 (0.976 to 0.999) | <0.05 | 0.988 (0.975 to 1.001) | NS | 435.6 |
| Alternative counterfactual total | 2013–2023 | 11 | 0.987 (0.976 to 0.998) | <0.05 | — | — | — |
| Official total, provisional 2024 included | 2013–2024 | 12 | 1.007 (0.984 to 1.030) | NS | — | — | — |
| Official M75 | 2013–2023 | 11 | 1.064 (0.980 to 1.156) | NS | 1.097 (1.016 to 1.185) | <0.05 | 1,598.5 |
| Official M75 | 2013–2022 | 10 | 1.013 (0.989 to 1.037) | NS | 1.014 (0.991 to 1.037) | NS | 88.7 |
| Counterfactual M75 | 2013–2023 | 11 | 1.023 (0.999 to 1.048) | NS | 1.025 (1.003 to 1.047) | <0.05 | 113.4 |
| Official M75, provisional 2024 included | 2013–2024 | 12 | 1.098 (1.021 to 1.180) | <0.05 | — | — | — |
| Total excluding France | 2013–2023 | 11 | 1.002 (0.988 to 1.015) | NS | — | — | — |
| Total excluding France | 2013–2022 | 10 | 0.995 (0.980 to 1.011) | NS | — | — | — |
| M75 excluding France | 2013–2023 | 11 | 1.046 (1.032 to 1.061) | <0.001 | — | — | — |
| M75 excluding France | 2013–2022 | 10 | 1.039 (1.024 to 1.055) | <0.001 | — | — | — |
| Total excluding Italy | 2013–2023 | 11 | 0.987 (0.966 to 1.009) | NS | — | — | — |
| Total excluding Italy | 2013–2022 | 10 | 0.974 (0.964 to 0.985) | <0.001 | — | — | — |
| M75 excluding Italy | 2013–2023 | 11 | 1.066 (0.921 to 1.234) | NS | — | — | — |
| M75 excluding Italy | 2013–2022 | 10 | 0.978 (0.941 to 1.016) | NS | — | — | — |
| Total excluding France and Italy | 2013–2023 | 11 | 0.990 (0.980 to 1.001) | NS | — | — | — |
| M75 excluding France and Italy | 2013–2023 | 11 | 1.039 (1.032 to 1.047) | <0.001 | — | — | — |
| Total excluding 2020–2021 | 2013–2023 | 9 | 1.003 (0.983 to 1.023) | NS | — | — | — |
| Total excluding 2020–2021 | 2013–2022 | 8 | 0.991 (0.982 to 1.000) | <0.05 | — | — | — |
| M75 excluding 2020–2021 | 2013–2023 | 9 | 1.085 (0.993 to 1.187) | NS | — | — | — |
| M75 excluding 2020–2021 | 2013–2022 | 8 | 1.023 (1.000 to 1.046) | <0.05 | — | — | — |

Annual rate ratio from log-linear OLS with HC1 heteroskedasticity-consistent standard errors (exponentiated slope); 95% CI from beta ± 1.96 × SE transformed as exp(beta ± 1.96 × SE). Quasi-Poisson IRR from a Poisson GLM with year as the only covariate and Pearson-dispersion-scaled standard errors (shown only for prespecified main comparisons). Counterfactual series remove the 2023 French M75 increment (15,393) from the 2023 total and M75 counts; the alternative counterfactual also removes France's full 2013–2023 net total increase (16,570). P values: NS, not significant; <0.05, <0.01, <0.001. Dash, not estimated.

## Figure captions

**Figure 1.** Annual recognized occupational diseases in the European Union, 2013–2024. (A) EU aggregate counts from hsw_occ_n2 for all 16 shortlisted diseases (official series, solid line) and shoulder lesions M75 (dashed line); the 2023 counterfactual points remove the French M75 increment of 15,393, and 2024 values are aggregate-only provisional figures shown as open markers. (B) Count index (2013 = 100) and published EU INDEX for the total and for M75. The count index is the ratio of the EU aggregate count to its 2013 value; the EU INDEX is the published median of country-level indices. Source data: figures/Figure1_source.csv.

Alt text: Two-panel line chart. Panel A shows EU aggregate counts of recognized occupational diseases from 2013 to 2024, with shoulder lesions (M75) plotted separately; 2024 points are open markers and 2023 counterfactual points remove the French M75 increment. Panel B compares the count index with the published EU INDEX for the total and for M75 from 2013 to 2024.

**Figure 2.** Decomposition of the 2023 increase. (A) Change in total cases and M75 cases between 2022 and 2023 by country: France, Italy, Spain and the rest of the EU aggregate. (B) M75 change between 2022 and 2023 for the ten largest contributing NACE industries and the remaining industries, with the 2022 M75 level on the horizontal axis and the 2022–2023 change on the vertical axis (log scale for the 2022 level); the diagonal guide shows a proportional increase. Source data: figures/Figure2_source.csv.

Alt text: Two-panel chart. Panel A shows the 2022–2023 change in total and M75 cases for France, Italy, Spain and the rest of the EU. Panel B plots the 2022 M75 level against the 2022–2023 M75 change for the ten largest contributing industries, with a diagonal guide showing a proportional increase.

**Figure 3.** Reporting completeness and classification discontinuities. (A) Share of cases with unknown industry (NACE UNK) and unknown occupation (ISCO UNK), 2013–2024. (B) NACE industry shares in 2013 and 2023 for selected sectors with unknown industry included and excluded from the denominator; sectors shown are those whose share change reverses direction or changes materially between the two denominators. Source data: figures/Figure3_source.csv.

Alt text: Two-panel chart. Panel A shows the share of cases with unknown industry (NACE UNK) and unknown occupation (ISCO UNK) from 2013 to 2024. Panel B compares 2013 and 2023 industry shares for selected sectors with unknown industry included and excluded from the denominator.
