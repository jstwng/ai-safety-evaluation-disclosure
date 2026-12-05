# AI Safety Evaluation Disclosure Comparative Analysis

This repository contains a source-linked comparative case study of outside safety evaluations for five selected closed-weight model cases released in 2024–2025.

## Deliverables

- `comparative-analysis-paper.md` and `.pdf` — 12-page research paper with methods, findings, limitations, references, and matplotlib figures.
- `stakeholder-decision-memo.md` and `.pdf` — decision memo for policymakers and AI safety regulators.
- `ai-prompt-appendix.md` and `.pdf` — separate AI-use disclosure and prompt record.
- `data/` — case roster, evaluator roster, candidate-claim ledger, report timeline, screening log, sources, and computed summary counts.
- `notebooks/comparative_analysis.ipynb` — reproducible descriptive analysis and matplotlib figures.
- `figures/` — PNG outputs generated from the notebook.

## Reproduce the analysis

Install Python with `pandas` and `matplotlib`, then open the notebook and run all cells. Run the notebook with its folder as the working directory: `outputs/notebooks/` in the local deliverables folder or `notebooks/` in this repository. It reads CSV files from `../data/` and saves figures to `../figures/`.

## Scope and interpretation

The five model cases are purposive, not a random or exhaustive sample. The nine candidate claims include five that pass the main risk screen and four that remain borderline. The data measures what public reports disclosed and when they were published; it does not establish when an evaluator discovered a result or what a developer privately knew. A missing model-attributable report in the reviewed sources does not prove that no such report exists. Evaluator ties are recorded when cited sources disclose them; “not disclosed/unknown” does not mean “no relationship.”

The project prioritizes primary release posts, system cards, government evaluation reports, and evaluator reports. It separates the 0–90-day primary window from late or unattributable evidence and keeps card-body text distinct from report links.
