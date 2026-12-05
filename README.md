# AI Safety Evaluation Disclosure Comparative Analysis

This repository contains a source-linked, purposive comparison of public outside safety evaluations for 27 named model releases from 2023 through December 2026. The analysis distinguishes evaluator authorship, developer relationships, publication dates, model-card disclosure, and whether a result falls inside the 90-day window.

## Deliverables

- `comparative-analysis-paper.md` and `.pdf` — research paper with methods, findings, limitations, references, and matplotlib figures.
- `stakeholder-decision-memo.md` and `.pdf` — policy recommendations grounded in the expanded record.
- `ai-prompt-appendix.md` and `.pdf` — separate AI-use and prompt record.
- `data/` — model roster, evaluator roster, candidate-finding ledger, report timeline, screening log, source register, and computed summary counts.
- `notebooks/comparative_analysis.ipynb` — reproducible descriptive analysis and matplotlib figures.
- `figures/` — PNG outputs generated from the CSV files.
- `milestone-2-comparative-analysis-pilot.md` — preserved original pilot.

## Reproduce the analysis

Use Python with `pandas` and `matplotlib`. Open `notebooks/comparative_analysis.ipynb` and run all cells with the notebook folder as the working directory. It reads CSV files from `../data/` and saves figures to `../figures/`. Run it from `outputs/notebooks/` in the local deliverables folder or `notebooks/` in this repository.

The scripts in `scripts/` regenerate the CSVs, notebook, matplotlib figures, and PDFs. From the repository root, run `python scripts/build_analysis.py` and then `python scripts/render_project_pdfs.py`. Dependencies are Python, pandas, matplotlib, and reportlab.

## Scope and interpretation

The roster has 27 purposively selected model releases, not a random sample or census. It includes historical GPT-4 and early ChatGPT-era cases, 2024–25 releases, and selected 2026 cases with named outside evaluations. The ledger has 47 candidate claims: 27 pass the primary risk and model-attribution screen, six are borderline, 11 are published after day 90, and three cannot be attributed to a named model. The primary 27 claims are clustered within 18 model releases and a small number of reports, so claim counts are not independent observations and should not be treated as a market-wide rate.

Publication lag is not discovery time, and public results do not establish what developers privately knew. “Not disclosed/unknown” is not the same as no relationship. The analysis separates report author/origin from card disclosure: seven eligible outside findings are reproduced in developer cards, including the UK AISI sabotage comparison published in Anthropic’s Opus 4.7 card before the standalone AISI post. The 90-day window remains the primary comparison; later findings are visible in the ledger but do not enter the primary count.
