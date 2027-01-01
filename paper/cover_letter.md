To the Editor-in-Chief  
*Journal of Biomedical Informatics* (Elsevier)  

**Subject:** Manuscript Submission — *"Development and Multi-Cohort Evaluation of ClinFair-MoE+: Patient-Disjoint, Leakage-Audited, Subgroup-Calibrated Mixture-of-Experts for Equitable 30-Day Diabetic Readmission Triage"*

Dear Editor-in-Chief,

We respectfully submit our original research manuscript, **"Development and Multi-Cohort Evaluation of ClinFair-MoE+,"** for consideration as a Full Paper in *Journal of Biomedical Informatics*.

Predicting 30-day diabetic readmission remains a foundational clinical informatics problem, but published benchmarks on *Diabetes 130-US Hospitals* (UCI 296) commonly suffer from two translational failures we address directly: (1) patient-identity leakage from pre-split oversampling and row-level cross-validation, which inflates reported AUROC above 0.90 and which we show drops to a true `0.6060` under strict patient-grouped validation; and (2) severe demographic triage disparities under realistic hospital capacity budgets (e.g., `Age TPR Gap = 0.477`, `Missing-Race TPR = 0.122` at a 15% nurse-navigation cap).

**ClinFair-MoE+** is a patient-disjoint, leakage-audited Mixture-of-Experts that fuses four heterogeneous experts (Global-LGBM, Pairwise Categorical-XGBoost, HighCard Equity-CatBoost, Clinical-MLP) through a context-gated router and L2-shrunk subgroup calibration, with capacity-budgeted Equalized Opportunity triage. The methodological contribution is not any single base learner, each a well-established architecture, but the informatics pipeline that couples leakage-safe nested encoding, heterogeneous expert routing, subgroup calibration, and budget-constrained equalized-opportunity triage into one jointly evaluated, patient-disjoint framework — a combination we could not find reported together elsewhere in the diabetic-readmission or broader EHR-triage literature. Across `N = 99,343` patient-disjoint encounters, it achieves `0.6873` AUROC (Holm-adjusted DeLong p <= 0.00037 vs. all baselines), `0.2446` PR-AUC, and well-centered calibration (CITL `-0.0007`, slope `1.0336`), while cutting the age TPR gap by 46.2% and raising Missing-Race TPR by +160.9% at unchanged overall precision. We report this transparently: the discrimination gain over Global-LGBM is small in absolute terms (`+0.0022` AUROC), and equalizing opportunity at fixed capacity widens the intersectional FPR gap, a cost we discuss alongside the equity gains rather than omit. We further validate single-cutoff deployment (Smooth-EO), four internal UCI domain shifts, and external cohorts (`eICU-CRD`, `MIMIC-IV/III`, `CDC BRFSS`, `UCI Heart`), and provide full TRIPOD+AI and PROBAST compliance documentation alongside 17 reproducible Jupyter notebooks.

This manuscript represents original, unpublished work not under consideration elsewhere. Both authors have reviewed and approved the final version and consent to its submission.

Sincerely,

**A.B.M. Kabir Hossain**, First Author (ORCID: 0000-0002-7069-7494)  
**Sheikh Noor Abdullah**, Corresponding Author (ORCID: 0009-0002-7193-4284)  
Department of Information and Communication Engineering, Bangladesh Army University of Engineering & Technology (BAUET), Qadirabad, Natore, Bangladesh  
Email: `sheikhnoorabdullah02@gmail.com`
