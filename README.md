# ClinFair-MoE+: Leakage-Free, Subgroup-Calibrated Mixture-of-Experts for Equitable 30-Day Diabetic Readmission Triage

**ClinFair-MoE+** is a reproducible clinical machine learning framework for 30-day diabetic hospital readmission risk prediction and capacity-constrained nurse-navigation triage (`15%` capacity cap). Built under strict patient-disjoint 5-fold `StratifiedGroupKFold` validation on the Diabetes 130-US Hospitals benchmark (`UCI 296`, `N = 99,343` non-expired encounters, `69,990` patients, `11.39%` prevalence), ClinFair-MoE+ fuses four heterogeneous experts (Global-LGBM, Pairwise Categorical-XGBoost, HighCard Equity-CatBoost, and Clinical-MLP) through an 8-dimensional clinical context router with $L_2$-shrunk additive subgroup calibration and capacity-budgeted Equalized Opportunity (EO) triage, alongside a single-threshold Smooth-EO deployment variant.

## Verified Headline Results (5-Fold Patient-Disjoint OOF)

| Model | AUROC (95% CI) | PR-AUC (95% CI) | Brier (95% CI) | Global ECE | Flag (%) | Min Age TPR | Age TPR Gap | Race TPR Gap | Miss-Race TPR |
|---|---|---|---|---|---|---|---|---|---|
| Modified LACE Index | 0.5626 | 0.1380 | 0.1004 | 0.0004 | 15.28 | 0.075 | 0.154 | — | 0.128 |
| PyTorch TabTransformer | 0.6764 | 0.2273 | 0.0960 | 0.0014 | 15.00 | 0.221 | 0.364 | — | 0.069 |
| Expert 1: Global-LGBM | 0.6851 (0.6789–0.6911) | 0.2403 (0.2300–0.2493) | 0.0952 (0.0936–0.0968) | 0.0022 | 15.00 | 0.150 | 0.477 | 0.302 | 0.122 |
| Base ClinFair-MoE (Pruned $P=84$) | 0.6852 | 0.2391 | 0.0953 | 0.0015 | 15.13 | 0.256 | 0.265 | — | 0.218 |
| **ClinFair-MoE+ (Budgeted EO, Ours)** | **0.6873 (0.6808–0.6931)** | **0.2446 (0.2343–0.2541)** | **0.0950 (0.0934–0.0965)** | **0.0015** | **14.92** | **0.244** | **0.256** | **0.094** | **0.319** |

- **5-fold mean $\pm$ SD:** `0.6873 ± 0.0050` AUROC, `0.2464 ± 0.0120` PR-AUC, `0.0950 ± 0.0006` Brier.
- **Paired AUROC gain vs. Global-LGBM:** `+0.0022` (95% patient-clustered bootstrap CI `0.0011–0.0033`; DeLong $Z = 3.74$, raw $p = 0.000185$, Holm-adjusted $p = 0.000370$).
- **Calibration & PPV:** Global CITL `-0.0007` (`-0.0209` to `+0.0194`), calibration slope `1.0336` (`1.0041` to `1.0632`), overall PPV `0.2525`.

## Repository Structure

```text
.
├── CITATION.cff              # Software citation metadata (Zenodo DOI placeholder)
├── LICENSE                   # MIT license for code; CC-BY-4.0 note for manuscript
├── README.md                 # Project overview, setup, and reproduction guide
├── environment.yml           # Conda + pip environment specification
├── requirements.txt          # Pinned Python package versions
├── run_all.sh                # End-to-end notebook execution script (01 -> 17)
├── docs/
│   └── DATA.md               # Dataset sources, licenses, and notebook mapping
├── scripts/
│   ├── verify_outputs.py     # Integrity check for figures, JSON, and headline metrics
│   ├── check_manuscript.py   # Manuscript guardrail and consistency checks
│   └── build_submission_bundle.sh  # Rebuilds submission/ (cover letter, highlights,
│                              # supplementary docx/pdf, manuscript.pdf) from paper/ sources
├── notebooks/                # 17 numbered Jupyter notebooks (01 -> 17)
├── data/
│   ├── raw/                  # UCI 296 raw files (ignored in git; see docs/DATA.md)
│   ├── external/             # External cohorts (ignored in git; see docs/DATA.md)
│   └── processed/            # Audited OOF summaries and CSV/JSON artifacts
├── figures/                  # Publication figures (fig1..fig11, graphical_abstract)
└── paper/                    # LaTeX manuscript, review draft, BibTeX, and checklists
```

## Installation

Tested with **Python 3.14.4** on Linux (CPU-only execution supported).

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

Alternatively, using Conda/Mamba:

```bash
conda env create -f environment.yml
conda activate clinfair-moe-plus
```

## Data Setup

Raw and external datasets are excluded from version control. Download instructions, licenses, and exact file mappings are documented in [docs/DATA.md](docs/DATA.md). Expected layout:

```text
data/
├── raw/
│   ├── diabetic_data.csv
│   └── IDS_mapping.csv
└── external/
    ├── cdc_diabetes/
    ├── eicu_demo/
    ├── heart/
    ├── mimic3_demo/
    └── mimic_demo/
```

## Reproduce All Results and Figures

Run notebooks `01` through `17` sequentially from the repository root:

```bash
bash run_all.sh
```

- **Run order:**
  - `01`–`03`: Cohort audit, patient-level baselines, and initial ClinFair-MoE prototype.
  - `04`–`06`: Base ClinFair-MoE (`0.6852`), DeLong/SHAP/leakage audits, and intersectional baselines.
  - `07`–`10`: External cohorts (`eICU-CRD`, `MIMIC-IV/III`, `CDC BRFSS`, `UCI Heart`), XAI, ablations, DCA, and TabTransformer.
  - `11`–`15`: Pareto/NRI analyses, limitation mitigations (Smooth-EO, rich MIMIC-IV recovery, longitudinal trajectories), TRIPOD+AI calibration slopes, and publication figures (`figures/fig1..fig11`, `figures/graphical_abstract`).
  - `16_clinfair_moe_plus_upgrade.ipynb`: Final **ClinFair-MoE+** 5-fold training, DeLong + Holm-Bonferroni tests, 1,000-resample patient-clustered bootstrap CIs, and `data/processed/audit_plus_summary.json`.
  - `17_seed_stability_moe_plus.ipynb`: Full 3-seed (`{42, 100, 2026}`, 15 outer folds) stability replication, writing `data/processed/seed_stability_moe_plus.json` and `Table 8` of the manuscript.
- **Expected runtime & hardware:** Full execution of `01`–`17` takes approximately **2.5–3.5 hours** on a modern multi-core CPU (`16+ GB` RAM recommended); notebooks `16` (~32 minutes for 5-fold training and ~2 minutes for the Cell 4 bootstrap audit) and `17` (~105 minutes for 15 outer folds) dominate. No GPU is required.
- **Regenerate figures only:** Execute notebooks `11`, `14`, and `15` (or `jupyter nbconvert --to notebook --execute --inplace notebooks/15_high_clarity_publication_figures.ipynb`).
- **Verify outputs:**

```bash
python3 scripts/verify_outputs.py      # figures, audit JSON, headline metrics pinned to the verified ledger
python3 scripts/check_manuscript.py    # LaTeX guardrails, bib/cite match, abstract/highlight limits, main vs review sync
```

Run a subset of notebooks with `FROM=14 TO=16 bash run_all.sh`.

- **Build the Editorial Manager submission bundle** (requires `pandoc`): `bash scripts/build_submission_bundle.sh` recompiles `paper/main_review.tex`, regenerates `cover_letter`/`highlights`/supplementary `.docx`/`.pdf` files from their `.md`/`.txt` sources, and rebuilds the gitignored `submission/` folder (manuscript PDF, cover letter, highlights, graphical abstract, TRIPOD+AI/PROBAST supplementary files, figures). See `paper/SUBMISSION_GUIDE.md` for the full checklist.

## Citation

If you use this code or benchmark audit, please cite:

```bibtex
@software{hossain2026clinfairmoeplus,
  author       = {Hossain, A.B.M. Kabir and Abdullah, Sheikh Noor},
  title        = {{ClinFair-MoE+: Leakage-Free, Subgroup-Calibrated Mixture-of-Experts for Equitable 30-Day Diabetic Readmission Triage}},
  year         = {2026},
  version      = {1.0.0},
  doi          = {[Zenodo DOI]},
  url          = {https://github.com/<USERNAME>/<REPO>}
}
```

## License and Contact

- **Code:** Released under the [MIT License](LICENSE).
- **Manuscript text & figures:** CC-BY-4.0 (see [LICENSE](LICENSE)).
- **First Author:** A.B.M. Kabir Hossain (ORCID `0000-0002-7069-7494`).
- **Corresponding Author:** Sheikh Noor Abdullah (`sheikhnoorabdullah02@gmail.com`, ORCID `0009-0002-7193-4284`).
