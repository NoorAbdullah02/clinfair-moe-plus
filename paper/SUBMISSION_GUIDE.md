# Elsevier Submission Guide & Archiving Checklist

## 1. Portal Settings
- **Target Journal:** *Computers in Biology and Medicine* (or *Artificial Intelligence in Medicine*)
- **Article Type:** Full Length Article (Original Research)
- **Publishing Model:** Subscription (`$0` APC — Non-Open-Access)
- **Corresponding Author:** Sheikh Noor Abdullah (`sheikhnoorabdullah02@gmail.com`, ORCID `0009-0002-7193-4284`)
- **Co-Author:** A.B.M. Kabir Hossain

## 2. Pre-Submission Checklist
- [x] `paper/main_review.pdf` compiled cleanly (3-pass `pdflatex + bibtex`, zero undefined references, zero `??`)
- [x] `paper/main.pdf` compiled cleanly (two-column final layout)
- [x] `paper/highlights.txt` verified (`5` bullets, each `<= 85` characters)
- [x] Abstract verified (`<= 250` words)
- [x] `paper/tripod_ai_checklist.md` complete (all 27 TRIPOD+AI items mapped)
- [x] `python3 scripts/verify_outputs.py` passes (all 24 figure files `.pdf`/`.png` + `data/processed/audit_plus_summary.json`)

## 3. Files to Upload to Editorial Manager
1. **Manuscript:** `paper/main_review.pdf` (single-column 12pt double-spaced review PDF) — or LaTeX source bundle (`paper/main_review.tex`, `paper/refs.bib`, `figures/*.pdf`).
2. **Cover Letter:** `paper/cover_letter.md`.
3. **Highlights:** `paper/highlights.txt`.
4. **Graphical Abstract (Separate Upload, Not Numbered in Manuscript):** `figures/graphical_abstract.png` (`4000 x 1600 px`, `607 KB`, `2.5:1` banner; exceeds Elsevier's `1328 x 531 px` minimum by `3.01x`, `>= 300 DPI` equivalent at print width) alongside vector `figures/graphical_abstract.pdf` (`1` page, `1152 x 460.8 pts`, `58 KB`).
5. **Reporting & Risk-of-Bias Checklists (Supporting Files):**
   - `paper/supplementary/tripod_ai_checklist.md` (updated 27-item TRIPOD+AI checklist; also mirrored in `paper/tripod_ai_checklist.md`)
   - `paper/supplementary/probast.md` (PROBAST 4-domain risk-of-bias and applicability table; also rendered as Supplementary Table S1 in the manuscript)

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
