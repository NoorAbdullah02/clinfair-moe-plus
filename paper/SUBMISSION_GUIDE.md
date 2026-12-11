# Elsevier Submission Guide & Archiving Checklist

## 1. Portal Settings
- **Target Journal:** *Artificial Intelligence in Medicine* (Elsevier, Q1)
- **Article Type:** Full Length Article (Original Research)
- **Publishing Model:** Subscription (`$0` APC — Non-Open-Access)
- **First Author:** A.B.M. Kabir Hossain (ORCID `0000-0002-7069-7494`)
- **Second Author / Corresponding Author:** Sheikh Noor Abdullah (`sheikhnoorabdullah02@gmail.com`, ORCID `0009-0002-7193-4284`)

## 2. Pre-Submission Checklist
- [x] `paper/main_review.pdf` compiled cleanly (3-pass `pdflatex + bibtex`, zero undefined references, zero `??`, zero `Underfull`/`Overfull \vbox` warnings) — 38 pages
- [x] `paper/main.pdf` compiled cleanly (two-column final layout) — 23 pages, zero near-blank pages (verified by a per-page pixel-density scan)
- [x] `main.tex` and `main_review.tex` use the identical `times` (`txfonts`) font engine — no font-shape mismatch between the two PDFs
- [x] `paper/highlights.txt` verified (`5` bullets, each `<= 85` characters)
- [x] Abstract verified (`220` words, `<= 250` limit)
- [x] `paper/tripod_ai_checklist.md` complete (all 27 TRIPOD+AI items mapped) and its abstract word count matches (`220`, not stale `249`)
- [x] `refs.bib`: `54` entries, `54/54` cited in both `.tex` files
- [x] All tables use a consistent, readable font (`\footnotesize`/`\small`) with abbreviations explained in a `tablenotes` legend where used (Table 1)
- [x] Target journal is *Artificial Intelligence in Medicine* everywhere (`\journal{}` in both `.tex` files, `cover_letter.md`, this file, `CLAUDE.md`) — not the earlier *Computers in Biology and Medicine*
- [x] Author list includes both A.B.M. Kabir Hossain (first author, ORCID `0000-0002-7069-7494`) and Sheikh Noor Abdullah (second/corresponding author, ORCID `0009-0002-7193-4284`), with matching CRediT statement
- [x] `python3 scripts/verify_outputs.py` passes (all 24 figure files `.pdf`/`.png` + `data/processed/audit_plus_summary.json`)
- [x] `python3 scripts/check_manuscript.py` passes (guardrail checks: no stale tags/metrics, bib cite/key match, abstract/highlight limits, main vs main_review numeric sync)

## 3. Files to Upload to Editorial Manager
Pre-built and ready in `submission/` (rebuilt from the current `paper/` sources on 2026-12-07; this folder is `.gitignore`d — it is a local build output, not a git-tracked copy):
1. **Manuscript:** `submission/manuscript.pdf` (= current `paper/main_review.pdf`, single-column 12pt double-spaced review PDF) — or the LaTeX source bundle (`submission/main_review.tex`, `submission/main_review.bbl`, `submission/refs.bib`, `submission/figures/*.pdf`).
2. **Cover Letter:** `submission/cover_letter.pdf` or `submission/cover_letter.docx` (source: `paper/cover_letter.md`).
3. **Highlights:** `submission/highlights.docx` (editable file, filename contains "highlights" per AIM's Guide for Authors; source: `paper/highlights.txt`).
4. **Graphical Abstract (Separate Upload, Not Numbered in Manuscript):** `submission/graphical_abstract.png` (`4000 x 1600 px`, `2.5:1` banner; exceeds Elsevier's `1328 x 531 px` minimum by `3.01x`, `>= 300 DPI` equivalent at print width) alongside vector `submission/graphical_abstract.pdf`.
5. **Reporting & Risk-of-Bias Checklists (Supporting Files):**
   - `submission/supplementary/tripod_ai_checklist.docx` / `.pdf` (27-item TRIPOD+AI checklist; source: `paper/supplementary/tripod_ai_checklist.md`, mirrored in `paper/tripod_ai_checklist.md`)
   - `submission/supplementary/probast.docx` / `.pdf` (PROBAST 4-domain risk-of-bias and applicability table; source: `paper/supplementary/probast.md`; also rendered as Supplementary Table S1 inside the manuscript itself)

Re-run `bash scripts/build_submission_bundle.sh` (or redo the manual copy/pandoc steps) any time a source file under `paper/` or `figures/` changes, since `submission/` is a generated snapshot, not kept in sync automatically.

## 4. Zenodo Archiving & DOI Steps (After Creating Public GitHub Repo)
1. Create a public GitHub repository and push the clean tree (raw/external data excluded by `.gitignore`).
2. Tag the release:
   ```bash
   git tag -a v1.0.0 -m "ClinFair-MoE+ v1.0.0 submission release"
   git push origin v1.0.0
   ```
3. Log in to [Zenodo](https://zenodo.org) with your GitHub account, enable the repository under **GitHub** settings, and publish a GitHub Release for `v1.0.0`.
4. Copy the minted Zenodo DOI and replace `[Zenodo DOI]` (and `https://github.com/<USERNAME>/<REPO>`) in:
   - `README.md`
   - `CITATION.cff`
   - Data/Code Availability in `paper/main.tex` and `paper/main_review.tex`
5. Corresponding-author ORCID (`0009-0002-7193-4284`) is already set in `CITATION.cff`, `paper/main.tex`, and `paper/main_review.tex`; add it to the journal portal profile as well.
