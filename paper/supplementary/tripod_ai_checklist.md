# TRIPOD+AI (BMJ 2024) Compliance Checklist — ClinFair-MoE+

Reference: Collins GS, Moons KGM, Dhiman P, et al. *TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods.* BMJ 2024;385:e078378. doi:10.1136/bmj-2023-078378.

## A. Main 27-Item Checklist Mapping (Development & Multi-Cohort Evaluation)

| Item | Domain | Requirement Summary | Reported Location in Manuscript & Code | Status |
|---|---|---|---|---|
| **1** | Title | Identify study as development and/or evaluation of a prediction model, naming target population & outcome | Title (`paper/main.tex`): *"Development and Multi-Cohort Evaluation of ClinFair-MoE+: Patient-Disjoint, Leakage-Audited, Subgroup-Calibrated Mixture-of-Experts for Equitable 30-Day Diabetic Readmission Triage"* | Complete |
| **2** | Abstract | Follow 13-item TRIPOD+AI for Abstracts checklist (<=250 words for CIBM) | Abstract (`paper/main.tex`; 220 words, LaTeX-stripped; see Section B) | Complete |
| **3a–c** | Background | Healthcare context, rationale, existing models, health inequalities, intended users | Section 1 (`Introduction`), Section 2 (`Literature Review`), Table 1 | Complete |
| **4** | Objectives | State whether study develops, validates, or updates a prediction model | Section 1 (end of Intro) & Sections 3–4 | Complete |
| **5a–b** | Data sources | Study design, sources, collection dates, representativeness, multi-site centers | Section 3 (`UCI 296`, 1999–2008, 130 US centers), Section 6.1 (`eICU-CRD`, `MIMIC-IV/III`, `UCI Heart`, `CDC BRFSS`), `docs/DATA.md` | Complete |
| **6a–c** | Participants | Eligibility criteria, expired/hospice exclusions, care settings, treatments | Section 3 (Cohort 1–3 definitions), Table 2, Fig. 8(a), PROBAST Table S1 | Complete |
| **7** | Data preparation | Cleaning, sentinel ID handling, ICD-9 hierarchy, zero-variance drops, strict in-fold leakage control | Section 3 (`IDS_mapping.csv` audit), Section 4.1 (`FoldClinicalTransformerPlus`), `notebooks/01–04, 10, 16` | Complete |
| **8a–c** | Outcome | Clear `<30`-day unplanned hospital readmission endpoint, assessment window, blinded predictors at discharge | Section 3 & Section 6.4 (`1st`, `2nd`, `3rd+` repeat visits; discharge-time covariates) | Complete |
| **9a–c** | Predictors | Definitions, clinical hierarchy, medication net escalation, missingness indicators, dual views (`P_base=84`, `P_pair=98`, `P_eff=102`) | Section 4.1 (`Weighted ICD-9 Hierarchy`, 21 medications, 2-way pairwise interactions, `m=30/40` group-safe TE) | Complete |
| **10** | Sample size | Quantitative sample size adequacy (EPV & Riley et al. 2020) | Section 3.1 (`Riley Criteria & Imbalance Policy`): `EPV = 110.9`, `n_min = 18,449` (`5.38x` adequately powered); `CDC BRFSS` `EPV = 1,683.1`; `notebooks/14, 16` | Complete |
| **11** | Missing data | Sentinel `?` coding in `race`/`weight`/`payer`/`specialty` + explicit missingness indicators (`is_race_missing`, etc.) + Known-Race sensitivity (`N=97,109`) | Section 3, Section 4.1, Table 3, Section 5.2 (`known_race_sensitivity.json`), Section 7.3 | Complete |
| **12a–g** | Analytical methods | Patient-grouped CV (`StratifiedGroupKFold`), 4 experts, fixed a priori hyperparameters, context router, subgroup calibration, Holm-DeLong, 1,000-resample patient bootstrap, DCA, Smooth-EO, NRI | Sections 4.2–4.5, Eq. (1)–(4), Sections 5–6, `notebooks/05–17` | Complete |
| **13** | Class imbalance | Rationale for preserving natural `11.39%` incidence vs. SMOTE distortion (`van den Goorbergh et al., 2022`) + calibration method | Section 3.1 (`Natural Prevalence Preservation`) & Section 5.1 (`0.9589 -> 0.6060` SMOTE leakage test) | Complete |
| **14** | Fairness | Pre-specified fairness metrics (`Age TPR Gap`, `Min Age TPR`, `Missing-Race TPR`, `Gender`, `Age x Race` >=40 events, `Equalized Odds`, subgroup ECE & slope) + `Budgeted EO` & `Smooth-EO` | Sections 4.4, 5.2, 5.3, 6.4, 7.2, Tables 3, 5, 10, `intersectional_fairness.csv` | Complete |
| **15** | Model output | Continuous calibrated probabilities `[0, 1]` and capacity-constrained (`K=5%..30%`, primary `K=15%`) triage flags | Sections 4.3–4.4, Section 5.4, Table 10 | Complete |
| **16** | Train vs evaluation differences | Zero patient overlap verified via assertion; 4 OOD shifts + external readmission/proxy cohorts + cross-task public cohorts | Section 4.1, Section 6.1, Table 6 (`eICU-CRD`, `MIMIC-IV/III`, `CDC BRFSS`, `UCI Heart`), Section 6.4 | Complete |
| **17** | Ethics approval | De-identified public secondary datasets; IRB waiver / exemption statement | `Ethics Approval and Informed Consent` section (`paper/main.tex`) | Complete |
| **18a–f** | Open science | Funding (18a), competing interests (18b), protocol/registration status (18c–d: unregistered retrospective study), data availability (18e), full reproducible code & env (18f) | Back-matter in `paper/main.tex`, `notebooks/01–17`, `requirements.txt`, `environment.yml`, `README.md`, `run_all.sh`, `scripts/verify_outputs.py` | Complete |
| **19** | Patient & public involvement | Explicit statement on absence of direct PPI in retrospective secondary study | `TRIPOD+AI Reporting Compliance and Patient Involvement` section (`paper/main.tex`) | Complete |
| **20a–c** | Participants (Results) | Encounter/patient breakdown, excluded groups, baseline event rates across cohorts & subgroups | Table 2, Fig. 8(a)–(b), `notebooks/01, 12, 14, 16` | Complete |
| **21** | Model development | Dual feature dimensionality (`P_base=84`, `P_pair=98`, `P_eff=102`), fixed a priori hyperparameter spec, runtime latency (`139.23 ms / 1k`), 3-seed stability | Sections 4.2, 4.5, 6.3 (`Table 7` & `Table 8`), `notebooks/09–11, 16, 17` | Complete |
| **22** | Model specification | Exact routing Eq. (1), subgroup logit-temperature Eq. (2), loss Eq. (3), EO bisection Eq. (4), open Python classes | Sections 4.3–4.4, `FoldClinicalTransformerPlus` & `ClinFairMoEPlus` in `notebooks/10–17` | Complete |
| **23a–b** | Model performance | Discrimination (AUROC, PR-AUC, 1,000-resample patient CIs, Holm-adjusted DeLong p-values, 5-fold SD), Calibration (ECE, Brier, CITL & Slope with 95% CIs across 15 strata), Utility (DCA, NRI), External Evaluation | Tables 3–8, Figs. 2, 3, 6, 7, 9, 10, 11, `audit_plus_summary.json`, `ablation_stats_moe_plus.json` | Complete |
| **24** | Model updating | Domain adaptation evaluated on `eICU-CRD` (`0.7209` diabetes next-stay proxy) & rich multi-table `MIMIC-IV` (`0.6928` CatBoost; `0.6613` 3-expert MoE) vs. naive zero-shot schema loss | Section 6.1, Table 6, Section 6.4, Fig. 10(b) | Complete |
| **25** | Interpretation | Reconciles leakage inflation (`0.9589 -> 0.6060`) vs. honest `0.6873` ceiling; equity gains without PPV erosion; honest non-significant ablation qualification (`p > 0.05`) | Section 6.3 (`Interpretation`) & Section 7 (`Discussion`) | Complete |
| **26** | Limitations | Single-threshold vs. group-threshold legal/policy constraint (`Smooth-EO` fallback), historical 1999–2008 scope & Demo sizes, non-exhaustive tuning, Missing-Race documentation ambiguity | Sections 6.4, 7.2, 7.3, PROBAST Table S1 | Complete |
| **27a–c** | Usability in care | Handling missing race/payer documentation (`is_race_missing` + calibration), clinical decision curves (`p_t=0.05..0.25`), deployment decision matrix, lightweight CPU latency (`139.2 ms/1k`) | Sections 5.2, 5.4, 6.2, 7.2 (`Table 10`), Fig. 4, Fig. 6 | Complete |

## B. Separate 13-Item TRIPOD+AI for Abstracts Verification (`220` words <= 250 limit)
1. **Title/Study Type:** Identified as development and multi-cohort evaluation.
2. **Background/Context:** Patient-identity leakage (>0.90) & subgroup disparities in EHR readmission.
3. **Objectives:** Patient-disjoint, leakage-audited, calibrated, capacity-budgeted equitable readmission triage.
4. **Data Sources & Setting:** UCI 296 (130 US hospitals), 4 UCI OOD shifts, eICU-CRD, MIMIC-IV/III, cross-task checks (CDC BRFSS, UCI Heart).
5. **Participants & Eligibility:** `N = 99,343` non-expired encounters (`69,990` patients).
6. **Outcome & Time Horizon:** 30-day (`<30`) unplanned hospital readmission (`11,314` events; `11.39%`).
7. **Predictors & Sample Size:** `P_pair = 98` predictors plus `4` native CatBoost columns (`P_eff = 102`, `EPV = 110.9`).
8. **Model Type & Analysis:** Patient-disjoint 5-fold `StratifiedGroupKFold`, ClinFair-MoE+ with Budgeted EO / Smooth-EO.
9. **Discrimination Estimates & Tests:** `0.6873` AUROC (5-fold `0.6873 +/- 0.0050`; 95% CI `0.6808–0.6931`; Holm `p <= 0.00037` vs. Global-LGBM/base MoE/XGB/CatBoost/MLP), `0.2446` PR-AUC.
10. **Calibration Estimates & CIs:** `0.0015` ECE, `0.0950` Brier, CITL `-0.0007 (-0.0209 to +0.0194)`, Slope `1.0336 (1.0041 to 1.0632)`.
11. **Subgroup Equity & Clinical Utility:** Age TPR Gap `0.477 -> 0.256`, Missing-Race TPR `+160.9%`, improved DCA net benefit `p_t in [0.05, 0.25]`.
12. **Interpretation:** Auditable, calibrated, equitable readmission triage at `139.2 ms / 1,000` patients.
13. **Registration:** Retrospective secondary analysis (disclosed in back-matter as unregistered).
