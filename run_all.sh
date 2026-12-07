#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT_DIR"

NOTEBOOKS=(
  "notebooks/01_dataset_audit_and_clinical_eda.ipynb"
  "notebooks/02_patient_level_baselines_calibration_fairness.ipynb"
  "notebooks/03_clinfair_moe_new_model.ipynb"
  "notebooks/04_clinfair_moe_v3_sota.ipynb"
  "notebooks/05_journal_rigor_shap_delong_sensitivity.ipynb"
  "notebooks/06_journal_baselines_intersectional_leakage.ipynb"
  "notebooks/07_cross_dataset_and_ood_generalization.ipynb"
  "notebooks/08_complete_xai_and_sensitivity_suite.ipynb"
  "notebooks/09_component_ablations_multiseed_and_figures.ipynb"
  "notebooks/10_clinfair_moe_v4_final_dca_fttransformer_eicu.ipynb"
  "notebooks/11_unified_paper_figures_and_final_stability.ipynb"
  "notebooks/12_budget_pareto_nri_and_rich_3d_pie_bar_visuals.ipynb"
  "notebooks/13_limitation_mitigations_inproc_eo_mimic_longitudinal.ipynb"
  "notebooks/14_q1_tripod_ai_calibration_slope_epv_and_graphical_abstract.ipynb"
  "notebooks/15_high_clarity_publication_figures.ipynb"
  "notebooks/16_clinfair_moe_plus_upgrade.ipynb"
  "notebooks/17_seed_stability_moe_plus.ipynb"
)

# Optional range: FROM=14 TO=16 bash run_all.sh  (default: 1..17)
FROM="${FROM:-1}"
TO="${TO:-${#NOTEBOOKS[@]}}"

# Preflight: fail early instead of after an hour of compute.
command -v jupyter >/dev/null || { echo "[run_all.sh] jupyter not found; install requirements.txt first" >&2; exit 1; }
python3 - <<'PY' || { echo "[run_all.sh] missing Python packages; run: pip install -r requirements.txt" >&2; exit 1; }
import importlib
for m in ("numpy", "pandas", "scipy", "sklearn", "lightgbm", "xgboost", "catboost", "torch", "shap", "fairlearn", "imblearn", "matplotlib"):
    importlib.import_module(m)
PY
[ -f data/raw/diabetic_data.csv ] || { echo "[run_all.sh] data/raw/diabetic_data.csv missing; see docs/DATA.md" >&2; exit 1; }

for i in "${!NOTEBOOKS[@]}"; do
  n=$((i + 1))
  if [ "$n" -lt "$FROM" ] || [ "$n" -gt "$TO" ]; then continue; fi
  nb="${NOTEBOOKS[$i]}"
  start=$SECONDS
  echo "[run_all.sh] (${n}/${#NOTEBOOKS[@]}) Executing ${nb}..."
  jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=3600 "${nb}"
  echo "[run_all.sh] ${nb} finished in $((SECONDS - start))s"
done

echo "[run_all.sh] Verifying outputs..."
python3 scripts/verify_outputs.py
python3 scripts/check_manuscript.py
echo "[run_all.sh] All 17 notebooks and output checks completed."
