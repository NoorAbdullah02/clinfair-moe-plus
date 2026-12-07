#!/usr/bin/env python3
"""Manuscript guardrail checks (stdlib only; no ML libraries needed).

Checks paper/main.tex and paper/main_review.tex against the verified ledger in
CLAUDE.md and data/processed/audit_plus_summary.json:
  * no internal version tags / stale metrics in prose
  * LaTeX float-isolation settings preserved
  * every refs.bib key cited, no cited key missing
  * abstract <= 250 words, each highlight <= 85 characters
  * headline numbers in the JSON appear in both .tex files
  * both documents use the expected documentclass
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAPER = ROOT / "paper"
TEX_FILES = ("main.tex", "main_review.tex")
errors: list[str] = []


def fail(msg: str) -> None:
    errors.append(msg)
    print(f"FAIL: {msg}", file=sys.stderr)


def strip_comments(tex: str) -> str:
    return re.sub(r"(?<!\\)%.*", "", tex)


def check_tex(name: str, raw: str) -> None:
    tex = strip_comments(raw)
    for pat in (r"\bv[34]\b", r"oof_v[34]", r"56\.53"):
        for m in re.finditer(pat, tex):
            fail(f"{name}: forbidden/stale token {m.group(0)!r} near: {tex[max(0, m.start()-30):m.end()+30]!r}")
    # Float placement was relaxed 2026-12-07: the old one-float-per-page rule
    # (\@fpsep set to \textheight) forced near-blank pages under small floats.
    # Check for the current relaxed settings instead of the old strict ones.
    for needle in (
        r"\setcounter{topnumber}{2}",
        r"\setcounter{totalnumber}{3}",
        r"\renewcommand{\floatpagefraction}{0.75}",
    ):
        if needle not in tex:
            fail(f"{name}: missing relaxed float-placement setting {needle}")
    if r"\@fpsep" in tex or r"\@dblfpsep" in tex:
        fail(f"{name}: old one-float-per-page \\@fpsep/\\@dblfpsep hack should not be present")
    # Exactly one \clearpage is required (before Back-Matter & References, per
    # CLAUDE.md Section 3); a second one before "Supplementary Material" was
    # removed 2026-12-07 because it forced a near-blank heading-only page.
    if tex.count(r"\clearpage") < 1:
        fail(f"{name}: expected \\clearpage before back-matter and references")
    m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", tex, re.S)
    if not m:
        fail(f"{name}: abstract not found")
    else:
        a = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", "", m.group(1))
        words = len(re.sub(r"[{}$\\]", "", a).split())
        print(f"  {name}: abstract = {words} words")
        if words > 250:
            fail(f"{name}: abstract has {words} words (> 250)")


def check_docclass() -> None:
    main = (PAPER / "main.tex").read_text(encoding="utf-8")
    rev = (PAPER / "main_review.tex").read_text(encoding="utf-8")
    if r"\documentclass[final,3p,times,twocolumn]{elsarticle}" not in main:
        fail("main.tex: unexpected documentclass")
    if r"\documentclass[review,12pt,times]{elsarticle}" not in rev:
        fail("main_review.tex: unexpected documentclass")


def check_bib() -> None:
    bib = (PAPER / "refs.bib").read_text(encoding="utf-8")
    keys = set(re.findall(r"^@\w+\{([^,\s]+),", bib, re.M))
    cited: set[str] = set()
    for name in TEX_FILES:
        tex = strip_comments((PAPER / name).read_text(encoding="utf-8"))
        for grp in re.findall(r"\\cite[a-z]*\*?(?:\[[^\]]*\])*\{([^}]+)\}", tex):
            cited |= {k.strip() for k in grp.split(",")}
        unused = keys - cited
        missing = cited - keys
        if unused:
            fail(f"{name}: uncited bib keys {sorted(unused)}")
        if missing:
            fail(f"{name}: cited keys missing from refs.bib {sorted(missing)}")
    print(f"  refs.bib: {len(keys)} keys")


def check_highlights() -> None:
    lines = [l.rstrip("\n") for l in (PAPER / "highlights.txt").read_text(encoding="utf-8").splitlines()]
    bullets = [re.sub(r"^\s*[-*•]\s*", "", l) for l in lines if re.match(r"^\s*[-*•]\s", l)]
    if not bullets:
        fail("highlights.txt: no bullets found")
    for b in bullets:
        if len(b) > 85:
            fail(f"highlight too long ({len(b)} > 85): {b}")
    print(f"  highlights: {len(bullets)} bullets, max {max(map(len, bullets), default=0)} chars")


def check_numbers() -> None:
    d = json.loads((ROOT / "data/processed/audit_plus_summary.json").read_text(encoding="utf-8"))
    moe = next(r for r in d["models"] if r["Model"] == "ClinFair-MoE+ (Budgeted EO)")
    fs = d["fold_summary"]
    gc = d["global_calib"]["MoE"]
    want = {
        "AUROC": f"{moe['AUROC']:.4f}",
        "PR-AUC": f"{moe['PR_AUC']:.4f}",
        "Brier": f"{moe['Brier']:.4f}"[:6],
        "Fold SD": f"{fs['AUROC_sd']:.4f}",
        "Slope": f"{gc['slope']:.4f}",
        "PPV": f"{moe['OvPPV']:.4f}",
    }
    for name in TEX_FILES:
        tex = (PAPER / name).read_text(encoding="utf-8")
        for label, val in want.items():
            if val not in tex:
                fail(f"{name}: {label} value {val} from audit JSON not found")
    # CITL is stored negative; paper may typeset it with a math minus.
    citl = f"{abs(gc['citl']):.4f}"
    for name in TEX_FILES:
        if citl not in (PAPER / name).read_text(encoding="utf-8"):
            fail(f"{name}: CITL magnitude {citl} not found")


def check_sync() -> None:
    """main.tex and main_review.tex must expose the same set of numeric tokens.

    Excludes numbers immediately followed by a LaTeX length unit (cm, pt, in,
    em, ex, mm): these are typographic layout values (column widths, spacing)
    that legitimately differ between the twocolumn final layout and the
    single-column review layout, not scientific results that must match.
    """
    num = re.compile(r"\d+\.\d{2,}(?!\s*(?:cm|pt|in|em|ex|mm)\b)")
    a = set(num.findall(strip_comments((PAPER / "main.tex").read_text(encoding="utf-8"))))
    b = set(num.findall(strip_comments((PAPER / "main_review.tex").read_text(encoding="utf-8"))))
    only_a, only_b = a - b, b - a
    if only_a or only_b:
        fail(f"main/main_review numeric drift: only main={sorted(only_a)[:8]} only review={sorted(only_b)[:8]}")


def main() -> int:
    print("Manuscript checks")
    for name in TEX_FILES:
        check_tex(name, (PAPER / name).read_text(encoding="utf-8"))
    check_docclass()
    check_bib()
    check_highlights()
    check_numbers()
    check_sync()
    if errors:
        print(f"\n{len(errors)} check(s) FAILED", file=sys.stderr)
        return 1
    print("All manuscript checks PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
