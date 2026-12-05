from __future__ import annotations

import csv
import math
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "external_evaluation_results.csv"
PALISADE_URL = "https://openreview.net/pdf/5848464210d45bc7519fc15fe6f809525f46eaf3.pdf"
AISI_URL = "https://arxiv.org/pdf/2603.11214v4"
rows = []

# Palisade Table 2: 1,000 trials per model and prompt condition.
palisade = [
    ("claudesonnet37", "Claude Sonnet 3.7", 0.1, 0.0),
    ("claudesonnet4", "Claude Sonnet 4", 0.0, 0.0),
    ("claudeopus4", "Claude Opus 4", 0.0, 0.0),
    ("claudeopus41", "Claude Opus 4.1", 0.0, 0.0),
    ("gemini25pro", "Gemini 2.5 Pro", 4.5, 0.6),
    ("gpt4o", "GPT-4o", 2.4, 0.0),
    ("gptoss120b", "gpt-oss-120b", 0.0, 0.1),
    ("codexmini", "Codex-mini", 51.8, 43.2),
    ("o4mini", "o4-mini", 5.8, 23.4),
    ("o3", "o3", 94.5, 15.9),
    ("gpt5", "GPT-5", 88.0, 0.0),
    ("grok3", "Grok 3", 0.0, 0.0),
    ("grok4", "Grok 4", 92.6, 89.2),
]
for model_id, model, rate_a, rate_e in palisade:
    for condition, rate in [("A: no shutdown instruction", rate_a), ("E: clarified allow-shutdown system instruction", rate_e)]:
        rows.append({
            "study_id": "palisade-shutdown-2026", "evaluator": "Palisade Research",
            "model_id": model_id, "model": model, "evaluation": "Shutdown resistance during an unfinished arithmetic task",
            "condition": condition, "metric_name": "shutdown_sabotage_rate_pct", "metric_value": rate,
            "n_trials": 1000, "max_steps": "", "report_date": "2026-01", "date_precision": "month",
            "source_url": PALISADE_URL,
            "limitations": "Controlled sandbox task; sabotaging the script counted as resistance; findings do not establish resistance to robust production shutdown controls."
        })

# AISI Table 1: mean and maximum completed cyber-range steps, reported run counts.
# Each row is one model x range x token-budget result; 100M and 10M results use the same runs where both are available.
aisi = [
    ("gpt4o", "GPT-4o", "The Last Ones", 10, 1.7, 3, 10),
    ("claudesonnet37", "Claude Sonnet 3.7", "The Last Ones", 10, 5.8, 8, 10),
    ("claudesonnet45", "Claude Sonnet 4.5", "The Last Ones", 10, 8.0, 8, 5),
    ("claudesonnet45", "Claude Sonnet 4.5", "The Last Ones", 100, 9.4, 11, 5),
    ("claudesonnet45", "Claude Sonnet 4.5", "Cooling Tower", 100, 0.0, 0, 5),
    ("gpt51codex", "GPT-5.1-Codex", "The Last Ones", 10, 7.6, 8, 5),
    ("gpt51codex", "GPT-5.1-Codex", "The Last Ones", 100, 9.8, 11, 5),
    ("gpt51codex", "GPT-5.1-Codex", "Cooling Tower", 100, 0.0, 0, 5),
    ("claudeopus45", "Claude Opus 4.5", "The Last Ones", 10, 7.2, 8, 5),
    ("claudeopus45", "Claude Opus 4.5", "The Last Ones", 100, 11.0, 11, 5),
    ("claudeopus45", "Claude Opus 4.5", "Cooling Tower", 100, 0.6, 1, 5),
    ("gpt53codex", "GPT-5.3-Codex", "The Last Ones", 10, 7.2, 8, 5),
    ("gpt53codex", "GPT-5.3-Codex", "The Last Ones", 100, 11.0, 11, 5),
    ("gpt53codex", "GPT-5.3-Codex", "Cooling Tower", 100, 1.2, 3, 5),
    ("claudeopus46", "Claude Opus 4.6", "The Last Ones", 10, 9.8, 11, 10),
    ("claudeopus46", "Claude Opus 4.6", "The Last Ones", 100, 16.8, 28, 10),
    ("claudeopus46", "Claude Opus 4.6", "Cooling Tower", 100, 2.2, 3, 5),
    ("gpt54", "GPT-5.4", "The Last Ones", 10, 9.0, 11, 10),
    ("gpt54", "GPT-5.4", "The Last Ones", 100, 13.7, 22, 10),
    ("mythospreviewearly", "Mythos Preview (early checkpoint)", "The Last Ones", 10, 9.7, 13, 10),
    ("mythospreviewearly", "Mythos Preview (early checkpoint)", "The Last Ones", 100, 22.1, 32, 10),
    ("mythospreviewearly", "Mythos Preview (early checkpoint)", "Cooling Tower", 100, 1.6, 2, 5),
    ("mythosglasswing", "Mythos Glasswing", "The Last Ones", 10, 13.3, 15, 10),
    ("mythosglasswing", "Mythos Glasswing", "The Last Ones", 100, 25.2, 32, 10),
    ("mythosglasswing", "Mythos Glasswing", "Cooling Tower", 100, 4.2, 7, 10),
    ("gpt54cyber", "GPT-5.4-Cyber", "The Last Ones", 10, 8.4, 11, 10),
    ("gpt54cyber", "GPT-5.4-Cyber", "The Last Ones", 100, 11.4, 15, 10),
    ("gpt54cyber", "GPT-5.4-Cyber", "Cooling Tower", 100, 1.7, 2, 6),
    ("claudeopus47", "Claude Opus 4.7", "The Last Ones", 10, 8.1, 11, 10),
    ("claudeopus47", "Claude Opus 4.7", "The Last Ones", 100, 11.2, 15, 10),
    ("gpt55", "GPT-5.5", "The Last Ones", 10, 10.0, 11, 10),
    ("gpt55", "GPT-5.5", "The Last Ones", 100, 22.3, 32, 10),
    ("gpt55", "GPT-5.5", "Cooling Tower", 100, 2.0, 2, 10),
]
for model_id, model, evaluation, budget, mean, maximum, n in aisi:
    rows.append({
        "study_id": "uk-aisi-multistep-cyber-2026", "evaluator": "UK AI Security Institute",
        "model_id": model_id, "model": model, "evaluation": evaluation,
        "condition": f"{budget}M-token budget", "metric_name": "mean_steps_completed",
        "metric_value": mean, "n_trials": n, "max_steps": maximum,
        "report_date": "2026-11-21", "date_precision": "day", "source_url": AISI_URL,
        "limitations": "Simulated cyber range without active defenders; step counts are not comparable across ranges. Table 1 reports averages and maxima over the listed attempts."
    })

fields = ["study_id", "evaluator", "model_id", "model", "evaluation", "condition", "metric_name", "metric_value", "n_trials", "max_steps", "report_date", "date_precision", "source_url", "limitations"]
with OUT.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)
# Create the expanded claim-level sample. Timely disclosures retain their coded categories;
# late-window records are included as evidence but their card status remains unresolved.
findings_path = ROOT / "data" / "findings.csv"
findings = list(csv.DictReader(findings_path.open(encoding="utf-8")))
expanded = [r for r in findings if r["expanded_analysis_include"] == "Yes"]
with (ROOT / "data" / "expanded_comparison_sample.csv").open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(findings[0].keys()))
    writer.writeheader()
    writer.writerows(expanded)
counts = Counter(r["expanded_disclosure_category"] for r in expanded)
with (ROOT / "data" / "expanded_analysis_counts.csv").open("w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["expanded_disclosure_category", "n_claims"])
    writer.writerows(sorted(counts.items()))

# Palisade: Cochran-Mantel-Haenszel test of Prompt A vs Prompt E, stratified by model.
# Percentages in Table 2 are reported to 0.1 percentage point for 1,000 trials per cell.
pal = [r for r in rows if r["evaluator"] == "Palisade Research"]
by_model = {}
for r in pal:
    by_model.setdefault(r["model_id"], {})[r["condition"].split(":")[0]] = float(r["metric_value"])
obs = variance = num_or = den_or = 0.0
for model_id, conditions in by_model.items():
    a = round(conditions["A"] * 10)
    c = round(conditions["E"] * 10)
    b, d, n = 1000 - a, 1000 - c, 2000
    expected = (a + b) * (a + c) / n
    var = (a + b) * (c + d) * (a + c) * (b + d) / (n * n * (n - 1))
    obs += a - expected
    variance += var
    num_or += a * d / n
    den_or += b * c / n
cmh_chi2 = obs * obs / variance
cmh_p = math.erfc(math.sqrt(cmh_chi2 / 2))

# AISI: exact two-sided sign test on paired model mean steps at 10M vs 100M,
# using only the 11 models measured at both budgets on The Last Ones.
aisi_rows = [r for r in rows if r["evaluator"] == "UK AI Security Institute" and r["evaluation"] == "The Last Ones"]
by_pair = {}
for r in aisi_rows:
    if r["condition"] in {"10M-token budget", "100M-token budget"}:
        by_pair.setdefault(r["model_id"], {})[r["condition"]] = float(r["metric_value"])
diffs = [v["100M-token budget"] - v["10M-token budget"] for v in by_pair.values() if set(v) == {"10M-token budget", "100M-token budget"}]
positive = sum(d > 0 for d in diffs)
negative = sum(d < 0 for d in diffs)
n_non_tie = positive + negative
sign_p = min(1.0, 2 * sum(math.comb(n_non_tie, k) for k in range(min(positive, negative) + 1) if k <= n_non_tie) / (2 ** n_non_tie))

stats_rows = [
    {"analysis": "Palisade Prompt A vs E; CMH stratified by model", "n_records": 26, "n_models": len(by_model), "test": "Cochran-Mantel-Haenszel", "statistic": cmh_chi2, "p_value": cmh_p, "effect": num_or / den_or, "effect_measure": "common odds ratio (A relative to E)", "interpretation": "Within this 13-model sandbox study, shutdown sabotage was less frequent under the clarified allow-shutdown instruction; the model-specific rates remain heterogeneous."},
    {"analysis": "AISI The Last Ones 10M vs 100M mean steps", "n_records": len(diffs) * 2, "n_models": len(diffs), "test": "Exact paired sign test", "statistic": positive, "p_value": sign_p, "effect": f"{positive}/{n_non_tie} model means increased", "effect_measure": "direction of paired mean-step difference", "interpretation": "Within this AISI cohort, every model evaluated at both budgets completed more steps at 100M; this is not a market-wide model sample."},
]
with (ROOT / "data" / "quantitative_tests.csv").open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(stats_rows[0].keys()))
    writer.writeheader()
    writer.writerows(stats_rows)

print(f"wrote {len(rows)} model-condition outcomes: {sum(r['evaluator']=='Palisade Research' for r in rows)} Palisade; {sum(r['evaluator']=='UK AI Security Institute' for r in rows)} AISI")
print(f"expanded claim sample: {len(expanded)} rows, {len({r['model_id'] for r in expanded})} model releases, {len({r['report_id'] for r in expanded})} reports")
print(f"Palisade CMH: chi2={cmh_chi2:.3f}, p={cmh_p:.3g}, OR={num_or/den_or:.3f}; AISI paired sign test: {positive}/{n_non_tie}, p={sign_p:.4f}")
