#!/usr/bin/env python3
"""Verify expected publication figures, audit JSON integrity, and key metrics."""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIG_DIR = ROOT / "figures"
AUDIT_JSON = ROOT / "data" / "processed" / "audit_plus_summary.json"

EXPECTED_FIG_STEMS = [
    "fig1_clinfair_moe_architecture",
    "fig2_roc_pr_calibration",
    "fig3_subgroup_fairness_and_calibration",
    "fig4_gating_and_calibration_params",
    "fig5_ablation_summary",
    "fig6_dca_and_tradeoff",
    "fig7_master_baselines_and_eicu",
    "fig8_cohort_pie_shap_and_pareto_bars",
    "fig9_3d_pareto_and_model_landscape",
    "fig10_limitation_mitigations",
    "fig11_subgroup_calibration_slopes",
    "graphical_abstract",
]


def check_figures() -> list[str]:
    missing_or_empty: list[str] = []
    for stem in EXPECTED_FIG_STEMS:
        for ext in (".pdf", ".png"):
            p = FIG_DIR / f"{stem}{ext}"
            if not p.exists() or p.stat().st_size == 0:
                missing_or_empty.append(str(p.relative_to(ROOT)))
    return missing_or_empty


def check_audit_json() -> dict:
    if not AUDIT_JSON.exists():
        raise FileNotFoundError(f"Missing {AUDIT_JSON.relative_to(ROOT)}")
    data = json.loads(AUDIT_JSON.read_text(encoding="utf-8"))

    required_top = ("fold_stats", "fold_summary", "models", "delongs", "delongs_holm", "global_calib", "bootstrap")
    for key in required_top:
        if key not in data:
            raise KeyError(f"Missing top-level key in audit_plus_summary.json: {key}")

    moe_rows = [r for r in data["models"] if r.get("Model") == "ClinFair-MoE+ (Budgeted EO)"]
    if not moe_rows:
        raise ValueError("ClinFair-MoE+ (Budgeted EO) row not found in models")
    moe = moe_rows[0]

    for metric in ("AUROC", "PR_AUC", "Brier", "ECE", "Flag%", "MinAgeTPR", "AgeGap", "RaceGap", "MissRaceTPR", "OvPPV"):
        val = moe.get(metric)
        if val is None or math.isnan(float(val)):
            raise ValueError(f"Invalid metric {metric}={val} in ClinFair-MoE+ row")

    boot = data["bootstrap"]
    if boot.get("bootstrap_unit") != "patient" or boot.get("bootstrap_n") != 1000:
        raise ValueError(f"Unexpected bootstrap metadata: {boot.get('bootstrap_unit')}, n={boot.get('bootstrap_n')}")

    for k, v in boot.items():
        if isinstance(v, list):
            if len(v) != 3 or any(math.isnan(float(x)) for x in v):
                raise ValueError(f"Invalid bootstrap CI for {k}: {v}")
            if not (v[1] <= v[0] <= v[2]):
                raise ValueError(f"Point estimate outside CI bounds for {k}: {v}")

    # Pin headline values to the verified ledger (CLAUDE.md Section 2).
    pinned = {"AUROC": 0.6873, "PR_AUC": 0.2446, "Brier": 0.0950, "ECE": 0.0015,
              "Flag%": 14.92, "MinAgeTPR": 0.244, "AgeGap": 0.256, "RaceGap": 0.094, "MissRaceTPR": 0.319}
    tol = {"Flag%": 0.005, "MinAgeTPR": 0.0005, "AgeGap": 0.0005, "RaceGap": 0.0005, "MissRaceTPR": 0.0005}
    for metric, want in pinned.items():
        got = float(moe[metric])
        if abs(got - want) > tol.get(metric, 5e-5):
            raise ValueError(f"{metric}={got:.6f} deviates from verified {want}; re-run notebook 16 or update the ledger deliberately")

    return {"moe": moe, "fold_summary": data["fold_summary"], "n_delong": len(data["delongs_holm"])}


def main() -> int:
    fig_errors = check_figures()
    if fig_errors:
        print("ERROR: Missing or empty figures:", fig_errors, file=sys.stderr)
        return 1

    summary = check_audit_json()
    moe = summary["moe"]
    fs = summary["fold_summary"]
    print(f"Figures verified: {len(EXPECTED_FIG_STEMS) * 2} files present and non-empty.")
    print(
        "ClinFair-MoE+ (Budgeted EO): "
        f"AUROC={moe['AUROC']:.4f} (5-fold {fs['AUROC_mean']:.4f}+/-{fs['AUROC_sd']:.4f}), "
        f"PR_AUC={moe['PR_AUC']:.4f}, Brier={moe['Brier']:.4f}, ECE={moe['ECE']:.4f}, "
        f"Flag%={moe['Flag%']:.2f}%, AgeGap={moe['AgeGap']:.3f}, "
        f"RaceGap={moe['RaceGap']:.3f}, MissRaceTPR={moe['MissRaceTPR']:.3f}"
    )
    print(f"DeLong + Holm comparisons verified: {summary['n_delong']} pairs.")
    print("All output checks PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
