#!/usr/bin/env bash
# Rebuilds the local submission/ bundle (gitignored build output) from the
# current paper/ and figures/ sources. Run this after any change to
# paper/main_review.tex, paper/cover_letter.md, paper/highlights.txt,
# paper/supplementary/*.md, or figures/.
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

command -v pandoc >/dev/null || { echo "pandoc not found; install it first" >&2; exit 1; }
command -v pdflatex >/dev/null || { echo "pdflatex not found; install a TeX distribution first" >&2; exit 1; }

echo "[build_submission_bundle] Recompiling paper/main_review.tex (3-pass pdflatex + bibtex)..."
(
  cd paper
  pdflatex -interaction=nonstopmode main_review >/dev/null
  bibtex main_review >/dev/null
  pdflatex -interaction=nonstopmode main_review >/dev/null
  pdflatex -interaction=nonstopmode main_review >/dev/null
)

echo "[build_submission_bundle] Regenerating cover letter, highlights, and supplementary docx/pdf..."
(
  cd paper
  pandoc cover_letter.md -o cover_letter.docx
  pandoc cover_letter.md -o cover_letter.pdf --pdf-engine=pdflatex -V geometry:margin=0.85in -V fontsize=11pt
  python3 - <<'PY'
lines = open('highlights.txt').read().splitlines()
title = lines[0]
bullets = [l[2:].strip() for l in lines[1:] if l.strip().startswith('-')]
md = f"# {title}\n\n" + "\n".join(f"- {b}" for b in bullets) + "\n"
open('/tmp/_highlights_build.md', 'w').write(md)
PY
  pandoc /tmp/_highlights_build.md -o highlights.docx
  rm -f /tmp/_highlights_build.md
  cd supplementary
  pandoc tripod_ai_checklist.md -o tripod_ai_checklist.docx
  pandoc tripod_ai_checklist.md -o tripod_ai_checklist.pdf --pdf-engine=pdflatex -V geometry:margin=0.8in
  pandoc probast.md -o probast.docx
  pandoc probast.md -o probast.pdf --pdf-engine=pdflatex -V geometry:margin=0.8in
)

echo "[build_submission_bundle] Rebuilding submission/ ..."
rm -rf submission
mkdir -p submission/figures submission/supplementary
cp paper/main_review.tex submission/main_review.tex
cp paper/main_review.bbl submission/main_review.bbl
cp paper/refs.bib submission/refs.bib
cp paper/main_review.pdf submission/manuscript.pdf
cp paper/cover_letter.pdf submission/cover_letter.pdf
cp paper/cover_letter.docx submission/cover_letter.docx
cp paper/highlights.docx submission/highlights.docx
cp paper/supplementary/tripod_ai_checklist.pdf submission/supplementary/tripod_ai_checklist.pdf
cp paper/supplementary/tripod_ai_checklist.docx submission/supplementary/tripod_ai_checklist.docx
cp paper/supplementary/probast.pdf submission/supplementary/probast.pdf
cp paper/supplementary/probast.docx submission/supplementary/probast.docx
cp figures/graphical_abstract.pdf submission/graphical_abstract.pdf
cp figures/graphical_abstract.png submission/graphical_abstract.png
cp figures/*.pdf figures/*.png submission/figures/

echo "[build_submission_bundle] Verifying guardrails..."
python3 scripts/verify_outputs.py
python3 scripts/check_manuscript.py

echo "[build_submission_bundle] Done. submission/ is ready for Editorial Manager upload."
