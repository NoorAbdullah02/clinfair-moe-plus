# Dataset Sources, Licenses, and Accession Guide

All datasets analyzed in this repository are publicly available from the UCI Machine Learning Repository and PhysioNet. Raw and external files are excluded from Git tracking (`.gitignore`) and must be placed under `data/raw/` and `data/external/`.

## 1. Primary Cohort: Diabetes 130-US Hospitals (UCI 296)
- **Source:** UCI Machine Learning Repository, Dataset ID 296 (`Diabetes 130-US hospitals for years 1999-2008`).
- **License:** Creative Commons Attribution 4.0 International (CC BY 4.0).
- **Accession:**
  - Download `diabetes_130.zip` from https://archive.ics.uci.edu/dataset/296/diabetes+130-us+hospitals+for+years+1999-2008 (or fetch via `ucimlrepo` ID `296`).
  - Extract `diabetic_data.csv` and `IDS_mapping.csv` into `data/raw/`.
- **Used by Notebooks:** `01` through `17` (core 5-fold patient-disjoint training, calibration, fairness, ablations, DCA, XAI, and `ClinFair-MoE+` audit).

## 2. External Readmission / Next-Stay Cohorts (PhysioNet Open Demos)
- **eICU Collaborative Research Database Demo (`eicu_demo`):**
  - **Source:** PhysioNet (`eicu-crd-demo`, v2.0.1), open-access demo (`N = 2,280` stays, `has_next_stay` proxy).
  - **License:** PhysioNet Open Data / Open Database License (ODbL).
  - **Accession:** Download from https://physionet.org/content/eicu-crd-demo/ and extract to `data/external/eicu_demo/`.
  - **Used by Notebooks:** `10`, `11`.
- **MIMIC-IV Clinical Database Demo (`mimic_demo`):**
  - **Source:** PhysioNet (`mimic-iv-demo`, v2.2), open-access demo (`N = 260` valid diabetes/inpatient stays, `readmit_30d`).
  - **License:** PhysioNet Open Data / ODbL.
  - **Accession:** Download from https://physionet.org/content/mimic-iv-demo/ and extract to `data/external/mimic_demo/`.
  - **Used by Notebooks:** `07`, `13` (multi-table recovery with labs, pharmacy, and ICU transfers).
- **MIMIC-III Clinical Database Demo (`mimic3_demo`):**
  - **Source:** PhysioNet (`mimiciii-demo`, v1.4), open-access demo.
  - **License:** PhysioNet Open Data / ODbL.
  - **Accession:** Download from https://physionet.org/content/mimiciii-demo/ and extract to `data/external/mimic3_demo/`.
  - **Used by Notebooks:** `07`.

## 3. Cross-Task Generalizability Cohorts (Non-Readmission Outcomes)
- **CDC Diabetes Health Indicators (`cdc_diabetes`, UCI ID 891):**
  - **Target:** `Diabetes_binary` (diabetes status, cross-task check).
  - **License:** CC0 / Public Domain (CDC BRFSS 2015).
  - **Accession:** Download from https://archive.ics.uci.edu/dataset/891/cdc+diabetes+health+indicators and place under `data/external/cdc_diabetes/`.
  - **Used by Notebooks:** `07`.
- **UCI Heart Disease (`heart`, UCI ID 45):**
  - **Target:** `num > 0` (angiographic heart disease presence, cross-task check across Cleveland, Hungarian, Switzerland, and VA Long Beach).
  - **License:** CC BY 4.0.
  - **Accession:** Download from https://archive.ics.uci.edu/dataset/45/heart+disease and extract to `data/external/heart/`.
  - **Used by Notebooks:** `07`.
