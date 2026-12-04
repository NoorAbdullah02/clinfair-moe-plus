# Supplementary Table S1: PROBAST Risk-of-Bias and Applicability Assessment

Reference: Wolff RF, Moons KGM, Riley RD, Whiting PF, Westwood M, Collins GS, et al. *PROBAST: A Tool to Assess the Risk of Bias and Applicability of Prediction Model Studies.* Annals of Internal Medicine. 2019;170(1):51–58. doi:10.7326/M18-1376.

| PROBAST Domain | Primary Cohort (UCI 296) Risk of Bias | External / Cross-Task Risk & Applicability | One-Line Justification |
|---|---|---|---|
| **1. Participants** | **Low Risk** | **Unclear Applicability** | Primary cohort includes consecutive non-expired inpatient diabetes stays across 130 US hospitals (`N = 99,343`, excluding expired/hospice IDs); applicability is unclear for contemporary EHRs due to 1999–2008 coding and small PhysioNet Demo releases (`MIMIC-IV N = 260`, `eICU-CRD N = 2,280`). |
| **2. Predictors** | **Low Risk** | **Low Risk** | All predictors (demographics, admission/discharge codes, ICD-9 hierarchy, medication escalation, utilization, missingness flags) are defined at or before discharge, and target/frequency encodings are fitted strictly inside outer training folds. |
| **3. Outcome** | **Low Risk** | **Unclear / Indirect** | Primary UCI 296 (`<30`-day unplanned readmission) and `MIMIC-IV` (`readmit_30d`) use explicit 30-day endpoints; `eICU-CRD` uses a `has_next_stay` next-stay proxy, and `CDC BRFSS`/`UCI Heart` evaluate non-readmission outcomes (cross-task checks only). |
| **4. Analysis** | **Low Risk** | **Low Risk** | `EPV = 110.9` (`5.38x` Riley minimum), strict patient-disjoint 5-fold `StratifiedGroupKFold`, no SMOTE leakage, full calibration hierarchy (`CITL`, `Slope`), Holm-adjusted DeLong tests, 1,000 patient-clustered bootstrap CIs, and 3-seed stability (`svd_dim=16` sensitivity reported). |
| **Overall Assessment** | **Low Risk** | **Unclear Applicability / Proxy Caveat** | Primary development/internal evaluation is low risk across all four domains; external generalizability requires larger contemporary multi-center cohorts beyond open Demo datasets. |
