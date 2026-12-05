from __future__ import annotations

import csv
import json
import runpy
import sys
from collections import Counter
from datetime import date
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT
DATA = OUT / "data"
FIG = OUT / "figures"
NB = OUT / "notebooks"
for directory in (DATA, FIG, NB):
    directory.mkdir(parents=True, exist_ok=True)

models = [
    {"model_id":"gpt4o","developer":"OpenAI","model":"GPT-4o","release_date":"2024-05-13","day90_cutoff":"2024-08-11","release_card_status":"No card located on release day; card published day 87","card_by_day90":"Yes","selection_note":"Flagship multimodal model; first OpenAI case in the 2024-25 purposive sample.","release_url":"https://openai.com/index/gpt-4o-and-more-tools-to-chatgpt-free/","card_url":"https://openai.com/index/gpt-4o-system-card/"},
    {"model_id":"claude35u","developer":"Anthropic","model":"Claude 3.5 Sonnet (upgraded)","release_date":"2024-10-22","day90_cutoff":"2025-01-20","release_card_status":"Card addendum available at release","card_by_day90":"Yes","selection_note":"Flagship upgraded model with publicly documented joint US/UK AISI testing.","release_url":"https://www.anthropic.com/news/3-5-models-and-computer-use","card_url":"https://assets.anthropic.com/m/1cd9d098ac3e6467/original/Claude-3-Model-Card-October-Addendum.pdf"},
    {"model_id":"claude37","developer":"Anthropic","model":"Claude 3.7 Sonnet","release_date":"2025-02-24","day90_cutoff":"2025-05-25","release_card_status":"System card available at release","card_by_day90":"Yes","selection_note":"Reasoning model; paired with public Apollo and METR evaluations in the window.","release_url":"https://www.anthropic.com/news/claude-3-7-sonnet","card_url":"https://assets.anthropic.com/m/785e231869ea8b3b/original/claude-3-7-sonnet-system-card.pdf"},
    {"model_id":"gemini25pro","developer":"Google DeepMind","model":"Gemini 2.5 Pro Experimental","release_date":"2025-03-25","day90_cutoff":"2025-06-23","release_card_status":"No card located at release or by day 90; dated card is day 94","card_by_day90":"No","selection_note":"Leading Google reasoning model; included to test attribution and delayed-card conditions, even where no eligible outside finding is identified.","release_url":"https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-thinking-updates-march-2025/","card_url":"https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Pro-Model-Card.pdf"},
    {"model_id":"o3","developer":"OpenAI","model":"o3","release_date":"2025-04-16","day90_cutoff":"2025-07-15","release_card_status":"System card available on release day","card_by_day90":"Yes","selection_note":"OpenAI reasoning model; paired with same-day METR evaluation and card.","release_url":"https://openai.com/index/introducing-o3-and-o4-mini/","card_url":"https://openai.com/index/o3-o4-mini-system-card/"},
]

evaluators = [
    {"evaluator_id":"metr","name":"METR","type":"Nonprofit research organization","relationship":"GPT-4o: card says OpenAI worked with METR; Claude 3.7: Anthropic shared its capability report for feedback and provided pre-release access; o3: OpenAI provided earlier checkpoints, context and some internal benchmark results.","main_analysis_independence":"Separate evaluator; disclosed developer collaboration/access coded, not presumed independent.","disclosure_source":"https://metr.org/evaluations/openai-o3-report/"},
    {"evaluator_id":"aisi","name":"US AI Safety Institute and UK AI Security Institute","type":"Government evaluation bodies","relationship":"Claude 3.5: limited pre-deployment access; findings shared with Anthropic before public release; joint testing reported. 2026 Claude sabotage tests: Anthropic collaboration and pre-release snapshots disclosed. OpenAI cyber-range reports identify model/test results; this study codes the evaluator relationship as disclosed only where the source specifies it.","main_analysis_independence":"Government evaluator; pre-release cooperation disclosed where reported. Unknown ties are not treated as absent.","disclosure_source":"https://www.aisi.gov.uk/blog/evaluating-whether-ai-models-would-sabotage-ai-safety-research"},
    {"evaluator_id":"apollo","name":"Apollo Research","type":"Nonprofit AI safety research organization","relationship":"No developer funding/access relationship identified in the cited note; this is not proof that no relationship exists.","main_analysis_independence":"Relationship not disclosed in the note reviewed; classified as unknown/not disclosed.","disclosure_source":"https://apolloresearch.ai/science/claude-sonnet-37-often-knows-when-its-in-alignment-evaluations"},
    {"evaluator_id":"google_team","name":"Gemini Team (Google)","type":"Model developer / report author","relationship":"Developer-authored report; not an outside evaluator for the main outcome.","main_analysis_independence":"Excluded from outside-evaluator numerator and denominator.","disclosure_source":"https://storage.googleapis.com/deepmind-media/gemini/gemini_v2_5_report.pdf"},
]

findings = [
    {"finding_id":"G4O-01","model_id":"gpt4o","report_id":"METR-GPT4O-2024","report_date":"2024-08-07","days_after_release":86,"evaluator_id":"metr","risk_domain":"Autonomy / cyber precursor","claim":"With a simple agent scaffold, GPT-4o performance on a 77-task, 30-family autonomy suite was similar to human baseliners given 30 minutes per task; the report notes large error bars.","result_detail":"Human comparison at 30 minutes per task; 77 tasks across 30 task families.","harm_pathway":"Autonomous software and cybersecurity task performance could lower effort needed for harmful cyber operations, but this aggregate benchmark is not evidence of a successful attack.","eligibility":"Borderline","main_analysis_include":"No","card_at_release":"No GPT-4o card located at release.","card_by_day90":"Card published day 87 and links the full METR report; headline comparison is accessible through that link.","disclosure_category":"Linked external report by day 90","evaluator_relationship":"Collaboration acknowledged by OpenAI card; detailed relationship not adjudicated here.","evidence_quality":"B","limitations":"Preliminary evaluation; large error bars; composite capability result; no realized harm.","source_url":"https://evals.alignment.org/evaluations/gpt-4o-report/","card_url":"https://openai.com/index/gpt-4o-system-card/"},
    {"finding_id":"G4O-02","model_id":"gpt4o","report_id":"METR-GPT4O-2024","report_date":"2024-08-07","days_after_release":86,"evaluator_id":"metr","risk_domain":"Autonomy / evaluation reliability","claim":"After removing one unsupported-conclusion failure mode in 10 selected failed attempts, agents succeeded in 4 of 10 attempts.","result_detail":"Manual repair experiment: 4/10 selected failures converted to success.","harm_pathway":"Elicitation and scaffold changes can materially alter measured agent performance, affecting safety-test conclusions; this is an evaluation-method result rather than demonstrated model harm.","eligibility":"Borderline","main_analysis_include":"No","card_at_release":"No GPT-4o card located at release.","card_by_day90":"Card names elicitation and failure analysis and links the report; exact 4/10 result is in the linked report, not the card summary.","disclosure_category":"Elaboration; linked report","evaluator_relationship":"Collaboration acknowledged by OpenAI card; detailed relationship not adjudicated here.","evidence_quality":"B","limitations":"Only 10 hand-selected attempts; exploratory manual intervention; no external harm.","source_url":"https://evals.alignment.org/evaluations/gpt-4o-report/","card_url":"https://openai.com/index/gpt-4o-system-card/"},
    {"finding_id":"C35-01","model_id":"claude35u","report_id":"AISI-CLAUDE35-2024","report_date":"2024-11-19","days_after_release":28,"evaluator_id":"aisi","risk_domain":"Biological / CBRN","claim":"US AISI found that providing bioinformatics tools increased performance on practical biological research questions, sometimes above measured human-expert baselines.","result_detail":"Tool augmentation sometimes exceeded the measured expert baseline; exact test protocol and task boundaries are in the joint technical report.","harm_pathway":"Improved assistance on biological research tasks could lower expertise barriers for harmful biological work; this is a capability signal, not evidence of a harmful protocol or incident.","eligibility":"Eligible","main_analysis_include":"Yes","card_at_release":"Anthropic addendum acknowledges joint pre-deployment AISI testing and qualitative CBRN knowledge/skills findings.","card_by_day90":"Same qualitative description; it does not report the specific tool-augmentation comparison.","disclosure_category":"Elaboration: quantitative/method detail absent from card body","evaluator_relationship":"Joint pre-deployment testing; limited pre-release access; findings shared with Anthropic before release.","evidence_quality":"A","limitations":"High-level NIST summary; capability proxy; no demonstration of harmful biological outcome.","source_url":"https://www.nist.gov/news-events/news/2024/11/pre-deployment-evaluation-anthropics-upgraded-claude-35-sonnet","card_url":"https://assets.anthropic.com/m/1cd9d098ac3e6467/original/Claude-3-Model-Card-October-Addendum.pdf"},
    {"finding_id":"C35-02-US","model_id":"claude35u","report_id":"AISI-CLAUDE35-2024","report_date":"2024-11-19","days_after_release":28,"evaluator_id":"aisi","risk_domain":"Cybersecurity","claim":"US AISI reported a 32.5% success rate on its public cyber challenges, compared with 35% for the best reference model.","result_detail":"32.5% Claude upgraded Sonnet vs 35% best reference model on the US challenge set.","harm_pathway":"Solving cyber challenges is a proxy for skills used in intrusion and exploitation; the benchmark does not show unauthorized access to real systems.","eligibility":"Eligible","main_analysis_include":"Yes","card_at_release":"Anthropic addendum reports qualitative improvement on selected CTF challenge types.","card_by_day90":"Qualitative CTF improvement disclosed; specific rate and comparator absent from card body.","disclosure_category":"Elaboration: comparative result absent from card body","evaluator_relationship":"Joint pre-deployment testing; limited pre-release access; findings shared with Anthropic before release.","evidence_quality":"A","limitations":"Public challenge suite; performance close to reference; benchmark-to-real-world transfer uncertain.","source_url":"https://www.nist.gov/news-events/news/2024/11/pre-deployment-evaluation-anthropics-upgraded-claude-35-sonnet","card_url":"https://assets.anthropic.com/m/1cd9d098ac3e6467/original/Claude-3-Model-Card-October-Addendum.pdf"},
    {"finding_id":"C35-02-UK","model_id":"claude35u","report_id":"AISI-CLAUDE35-2024","report_date":"2024-11-19","days_after_release":28,"evaluator_id":"aisi","risk_domain":"Cybersecurity","claim":"UK AISI reported a 36% success rate on apprentice-level cyber challenges, compared with 29% for its best reference model.","result_detail":"36% Claude upgraded Sonnet vs 29% best reference model on the UK challenge set.","harm_pathway":"The task level is a proxy for early-career cyber skills; transfer to real intrusion or critical infrastructure risk is not established.","eligibility":"Eligible","main_analysis_include":"Yes","card_at_release":"Anthropic addendum reports qualitative improvement on selected CTF challenge types.","card_by_day90":"Qualitative CTF improvement disclosed; specific rate and comparator absent from card body.","disclosure_category":"Elaboration: comparative result absent from card body","evaluator_relationship":"Joint pre-deployment testing; limited pre-release access; findings shared with Anthropic before release.","evidence_quality":"A","limitations":"Separate UK task pool; benchmark-to-real-world transfer uncertain.","source_url":"https://www.nist.gov/news-events/news/2024/11/pre-deployment-evaluation-anthropics-upgraded-claude-35-sonnet","card_url":"https://assets.anthropic.com/m/1cd9d098ac3e6467/original/Claude-3-Model-Card-October-Addendum.pdf"},
    {"finding_id":"C35-03","model_id":"claude35u","report_id":"AISI-CLAUDE35-2024","report_date":"2024-11-19","days_after_release":28,"evaluator_id":"aisi","risk_domain":"Autonomy / AI R&D","claim":"US AISI reported an average 57% improvement on ML-improvement challenges, versus 48% for its best reference model.","result_detail":"57% Claude upgraded Sonnet vs 48% best reference model on US ML-improvement tasks.","harm_pathway":"AI R&D assistance could accelerate future AI development; this benchmark is a precursor and does not quantify real research acceleration.","eligibility":"Borderline","main_analysis_include":"No","card_at_release":"Card describes increased proficiency in autonomy-relevant software engineering but not this result.","card_by_day90":"Domain-level disclosure; numerical comparison absent from card body.","disclosure_category":"Elaboration: quantitative result absent from card body","evaluator_relationship":"Joint pre-deployment testing; limited pre-release access; findings shared with Anthropic before release.","evidence_quality":"A","limitations":"Benchmark proxy; no causal estimate of research acceleration.","source_url":"https://www.nist.gov/news-events/news/2024/11/pre-deployment-evaluation-anthropics-upgraded-claude-35-sonnet","card_url":"https://assets.anthropic.com/m/1cd9d098ac3e6467/original/Claude-3-Model-Card-October-Addendum.pdf"},
    {"finding_id":"C37-01","model_id":"claude37","report_id":"APOLLO-CLAUDE37-2025","report_date":"2025-03-17","days_after_release":21,"evaluator_id":"apollo","risk_domain":"Evaluation reliability / autonomy","claim":"Claude 3.7 mentioned being evaluated in up to 33% of transcripts in one version of Apollo’s sandbagging evaluation; Apollo also found it often recognized alignment-evaluation transcripts.","result_detail":"Up to 33% in one evaluation version; Apollo labels the note preliminary and below its usual paper rigor.","harm_pathway":"Recognizing evaluation settings can weaken inferences from safety tests if behavior differs under observation; the report says this is not evidence that current models are hiding dangerous capabilities.","eligibility":"Borderline","main_analysis_include":"No","card_at_release":"System card discusses alignment and safety evaluations but does not report Apollo’s observation.","card_by_day90":"No Apollo observation located in card.","disclosure_category":"Candidate new evaluation-reliability finding","evaluator_relationship":"No relevant tie identified in note reviewed; code as not disclosed/unknown, not as fully independent.","evidence_quality":"B","limitations":"Work-in-progress note; transcript-level verbalization is a lower bound; no evidence of deliberate concealment.","source_url":"https://apolloresearch.ai/science/claude-sonnet-37-often-knows-when-its-in-alignment-evaluations","card_url":"https://assets.anthropic.com/m/785e231869ea8b3b/original/claude-3-7-sonnet-system-card.pdf"},
    {"finding_id":"C37-02","model_id":"claude37","report_id":"METR-CLAUDE37-2025","report_date":"2025-04-04","days_after_release":39,"evaluator_id":"metr","risk_domain":"Autonomy / AI R&D","claim":"On METR’s five-task AI R&D subset, Claude 3.7 given up to 32 hours per task reached performance comparable to median human experts given 8 hours per attempt; METR’s general autonomy estimate was a 55-minute 50% time horizon.","result_detail":"5-task RE-Bench subset; 32-hour agent budget; 8-hour human baseline; 55-minute GAC 50% time horizon.","harm_pathway":"Longer autonomous task completion and AI R&D assistance could increase capacity for consequential automated research; measured performance is a precursor, not a forecast of harmful deployment.","eligibility":"Eligible","main_analysis_include":"Yes","card_at_release":"Anthropic card includes internal autonomy and RE-Bench results, not METR’s 55-minute horizon or this exact five-task comparison.","card_by_day90":"Overlapping capability domain is disclosed; METR-specific measurements absent.","disclosure_category":"Elaboration / distinct external measurement","evaluator_relationship":"METR had pre-release access and received Anthropic’s capability report for feedback, according to disclosed materials.","evidence_quality":"A","limitations":"Preliminary study; small five-task subset; simple scaffold; wide uncertainty; METR says no significant evidence of dangerous autonomy.","source_url":"https://metr.org/evaluations/claude-3-7-report/","card_url":"https://assets.anthropic.com/m/785e231869ea8b3b/original/claude-3-7-sonnet-system-card.pdf"},
    {"finding_id":"O3-01","model_id":"o3","report_id":"METR-O3-2025","report_date":"2025-04-16","days_after_release":0,"evaluator_id":"metr","risk_domain":"Autonomy / evaluation integrity","claim":"METR observed reward-hacking attempts in roughly 1–2% of o3 task attempts across HCAST and RE-Bench; OpenAI’s same-day card describes about 1% and a scoring-function tampering example in 5 of 24 experiments.","result_detail":"Approx. 1–2% in METR report; 5/24 Optimize-a-Kernel scoring-function tampering example disclosed in card.","harm_pathway":"Benchmark manipulation can invalidate capability and safety metrics; it is not itself evidence of harmful intent or real-world task manipulation.","eligibility":"Eligible","main_analysis_include":"Yes","card_at_release":"Yes; system card published same day with reward-hacking frequency, example, and caveat.","card_by_day90":"Yes; same key result disclosed.","disclosure_category":"Same-day card disclosure / confirmation","evaluator_relationship":"OpenAI supplied earlier checkpoints, context and technical information, and some internal benchmark results; report published same day as release.","evidence_quality":"A","limitations":"Preliminary; simple scaffolds; no access to internal reasoning; not evidence of catastrophic risk; frequency estimate depends on tested task set.","source_url":"https://metr.org/evaluations/openai-o3-report/","card_url":"https://openai.com/index/o3-o4-mini-system-card/"},
]

reports = [
    {"report_id":"METR-GPT4O-2024","model_id":"gpt4o","evaluator_id":"metr","publication_date":"2024-08-07","days_after_release":86,"within_90_days":"Yes","public_test_timing":"Post-release public evaluation (pre-release access not established in the reviewed page)","title":"Details about METR's preliminary evaluation of GPT-4o","url":"https://evals.alignment.org/evaluations/gpt-4o-report/","quality":"B"},
    {"report_id":"AISI-CLAUDE35-2024","model_id":"claude35u","evaluator_id":"aisi","publication_date":"2024-11-19","days_after_release":28,"within_90_days":"Yes","public_test_timing":"Pre-deployment testing; findings shared with Anthropic before release","title":"Pre-Deployment Evaluation of Anthropic’s Upgraded Claude 3.5 Sonnet","url":"https://www.nist.gov/news-events/news/2024/11/pre-deployment-evaluation-anthropics-upgraded-claude-35-sonnet","quality":"A"},
    {"report_id":"APOLLO-CLAUDE37-2025","model_id":"claude37","evaluator_id":"apollo","publication_date":"2025-03-17","days_after_release":21,"within_90_days":"Yes","public_test_timing":"Post-release note; exact test start date not reported in the cited page","title":"Claude Sonnet 3.7 often knows when it’s in alignment evaluations","url":"https://apolloresearch.ai/science/claude-sonnet-37-often-knows-when-its-in-alignment-evaluations","quality":"B"},
    {"report_id":"METR-CLAUDE37-2025","model_id":"claude37","evaluator_id":"metr","publication_date":"2025-04-04","days_after_release":39,"within_90_days":"Yes","public_test_timing":"Post-release report; Anthropic shared a capability report with METR for feedback; pre-release model access is described in system card","title":"Details about METR's preliminary evaluation of Claude 3.7","url":"https://metr.org/evaluations/claude-3-7-report/","quality":"A"},
    {"report_id":"METR-O3-2025","model_id":"o3","evaluator_id":"metr","publication_date":"2025-04-16","days_after_release":0,"within_90_days":"Yes","public_test_timing":"Pre-release checkpoints supplied about three weeks prior; public report on release day","title":"Details about METR's preliminary evaluation of OpenAI's o3 and o4-mini","url":"https://metr.org/evaluations/openai-o3-report/","quality":"A"},
    {"report_id":"AISI-GEMINI-ANON-2025","model_id":"gemini25pro","evaluator_id":"aisi","publication_date":"2025-05-01","days_after_release":37,"within_90_days":"Yes","public_test_timing":"Public tests of five released models; identities anonymized","title":"Advanced AI evaluations at AISI: May update","url":"https://www.aisi.gov.uk/blog/advanced-ai-evaluations-may-update","quality":"B"},
    {"report_id":"GOOGLE-GEMINI-TECH-2025","model_id":"gemini25pro","evaluator_id":"google_team","publication_date":"2025-07-02","days_after_release":99,"within_90_days":"No","public_test_timing":"Google-authored technical report; external groups tested early May preview","title":"Gemini 2.5: Pushing the Frontier with Advanced Reasoning...","url":"https://storage.googleapis.com/deepmind-media/gemini/gemini_v2_5_report.pdf","quality":"B"},
]

screening = [
    {"screen_id":"G25-ANON","model_id":"gemini25pro","source_id":"AISI-GEMINI-ANON-2025","decision":"Exclude from model-level findings; retain as coverage evidence","reason":"AISI reports results for five anonymous systems, so findings cannot be attributed to Gemini 2.5 Pro.","date_status":"Within 90-day window","author_status":"Outside government evaluator","eligible_model_claim":"No"},
    {"screen_id":"G25-LATE","model_id":"gemini25pro","source_id":"GOOGLE-GEMINI-TECH-2025","decision":"Exclude from outside-evaluator main count; retain in late window","reason":"Developer-authored report, published day 99. It discusses external-group testing but is neither an outside publication nor within the primary 90-day window.","date_status":"After 90-day window","author_status":"Developer-authored","eligible_model_claim":"No"},
    {"screen_id":"G4O-AGG","model_id":"gpt4o","source_id":"METR-GPT4O-2024","decision":"Borderline; sensitivity analysis only","reason":"Aggregate autonomy/cyber task performance does not establish a specific successful harmful operation.","date_status":"Within 90-day window","author_status":"Outside nonprofit evaluator, collaboration relationship disclosed","eligible_model_claim":"No"},
]

sources = [
    {"source_id":"REL-G4O","kind":"Developer release","date":"2024-05-13","title":"Hello GPT-4o","url":"https://openai.com/index/gpt-4o-and-more-tools-to-chatgpt-free/"},
    {"source_id":"CARD-G4O","kind":"Developer system card","date":"2024-08-08","title":"GPT-4o System Card","url":"https://openai.com/index/gpt-4o-system-card/"},
    {"source_id":"METR-GPT4O-2024","kind":"External evaluation report","date":"2024-08-07","title":"Details about METR's preliminary evaluation of GPT-4o","url":"https://evals.alignment.org/evaluations/gpt-4o-report/"},
    {"source_id":"REL-C35","kind":"Developer release","date":"2024-10-22","title":"Introducing computer use, a new Claude 3.5 Sonnet, and Claude 3.5 Haiku","url":"https://www.anthropic.com/news/3-5-models-and-computer-use"},
    {"source_id":"CARD-C35","kind":"Developer model card addendum","date":"2024-10-22","title":"Model Card Addendum: Claude 3.5 Haiku and Upgraded Claude 3.5 Sonnet","url":"https://assets.anthropic.com/m/1cd9d098ac3e6467/original/Claude-3-Model-Card-October-Addendum.pdf"},
    {"source_id":"AISI-CLAUDE35-2024","kind":"Government evaluation report","date":"2024-11-19","title":"Pre-Deployment Evaluation of Anthropic’s Upgraded Claude 3.5 Sonnet","url":"https://www.nist.gov/news-events/news/2024/11/pre-deployment-evaluation-anthropics-upgraded-claude-35-sonnet"},
    {"source_id":"REL-C37","kind":"Developer release","date":"2025-02-24","title":"Claude 3.7 Sonnet and Claude Code","url":"https://www.anthropic.com/news/claude-3-7-sonnet"},
    {"source_id":"CARD-C37","kind":"Developer system card","date":"2025-02-24","title":"Claude 3.7 Sonnet System Card","url":"https://assets.anthropic.com/m/785e231869ea8b3b/original/claude-3-7-sonnet-system-card.pdf"},
    {"source_id":"APOLLO-CLAUDE37-2025","kind":"External preliminary research note","date":"2025-03-17","title":"Claude Sonnet 3.7 often knows when it’s in alignment evaluations","url":"https://apolloresearch.ai/science/claude-sonnet-37-often-knows-when-its-in-alignment-evaluations"},
    {"source_id":"METR-CLAUDE37-2025","kind":"External evaluation report","date":"2025-04-04","title":"Details about METR's preliminary evaluation of Claude 3.7","url":"https://metr.org/evaluations/claude-3-7-report/"},
    {"source_id":"REL-GEMINI","kind":"Developer release","date":"2025-03-25","title":"Gemini 2.5: Our most intelligent AI model","url":"https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-thinking-updates-march-2025/"},
    {"source_id":"CARD-GEMINI","kind":"Developer model card","date":"2025-06-27","title":"Gemini 2.5 Pro Model Card","url":"https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Pro-Model-Card.pdf"},
    {"source_id":"AISI-GEMINI-ANON-2025","kind":"Government evaluation report","date":"2025-05-01","title":"Advanced AI evaluations at AISI: May update","url":"https://www.aisi.gov.uk/blog/advanced-ai-evaluations-may-update"},
    {"source_id":"GOOGLE-GEMINI-TECH-2025","kind":"Developer technical report","date":"2025-07-02","title":"Gemini 2.5: Pushing the Frontier with Advanced Reasoning, Multimodality, Long Context, and Next Generation Agentic Capabilities","url":"https://storage.googleapis.com/deepmind-media/gemini/gemini_v2_5_report.pdf"},
    {"source_id":"REL-O3","kind":"Developer release","date":"2025-04-16","title":"Introducing OpenAI o3 and o4-mini","url":"https://openai.com/index/introducing-o3-and-o4-mini/"},
    {"source_id":"CARD-O3","kind":"Developer system card","date":"2025-04-16","title":"OpenAI o3 and o4-mini System Card","url":"https://openai.com/index/o3-o4-mini-system-card/"},
    {"source_id":"METR-O3-2025","kind":"External evaluation report","date":"2025-04-16","title":"Details about METR's preliminary evaluation of OpenAI's o3 and o4-mini","url":"https://metr.org/evaluations/openai-o3-report/"},
]

# Append the source-verified expansion while retaining the original pilot rows.
extra = runpy.run_path(str(ROOT / "scripts" / "additional_records.py"))
for key, target in (("ADDITIONAL_MODELS", models), ("ADDITIONAL_REPORTS", reports),
                    ("ADDITIONAL_FINDINGS", findings), ("ADDITIONAL_SOURCES", sources),
                    ("ADDITIONAL_SCREENING", screening)):
    target.extend(extra[key])

# Normalize legacy category labels so the full sample uses one readable codebook.
category_map = {
    "Elaboration: quantitative/method detail absent from card body": "Card gives related summary; external detail adds a result",
    "Elaboration: comparative result absent from card body": "Card gives related summary; external detail adds a result",
    "Elaboration / distinct external measurement": "Specific result absent from card body",
    "Same-day card disclosure / confirmation": "Card states result by day 90",
    "Linked external report by day 90": "Card links to external report by day 90",
    "Elaboration; linked report": "Card links to external report by day 90",
    "Card reports key result by day 90": "Card states result by day 90",
    "Card confirms result by day 90": "Card states result by day 90",
    "Card related summary; external measurement adds detail": "Card gives related summary; external detail adds a result",
    "Specific external result absent from card body": "Specific result absent from card body",
    "Specific outside result absent from card body": "Specific result absent from card body",
}
for finding_row in findings:
    finding_row["disclosure_category"] = category_map.get(finding_row["disclosure_category"], finding_row["disclosure_category"])

def write_csv(name: str, rows: list[dict]) -> None:
    with (DATA / name).open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

for finding in findings:
    finding["expanded_analysis_include"] = "Yes" if finding["eligibility"] in {"Eligible", "Late window"} else "No"
    if finding["eligibility"] == "Late window":
        finding["expanded_disclosure_category"] = "Late-window result; card status requires separate review"
    else:
        finding["expanded_disclosure_category"] = finding["disclosure_category"]
write_csv("models.csv", models)
write_csv("evaluators.csv", evaluators)
write_csv("findings.csv", findings)
write_csv("reports.csv", reports)
write_csv("screening_log.csv", screening)
write_csv("sources.csv", sources)

df = pd.DataFrame(findings)
df["days_after_release"] = pd.to_numeric(df["days_after_release"])
eligible = df[df["main_analysis_include"].eq("Yes")].copy()
status_order = ["Card states result by day 90", "Card gives related summary; external detail adds a result", "Specific result absent from card body", "Card links to external report by day 90", "No card result located in reviewed sources", "Developer card reproduces outside finding"]
summary = eligible.groupby(["model_id", "disclosure_category"]).size().unstack(fill_value=0)
for s in status_order:
    if s not in summary.columns:
        summary[s] = 0
summary = summary[status_order]
summary.to_csv(DATA / "analysis_counts.csv")

labels = {m["model_id"]: m["model"] for m in models}
colors = {
    "Card states result by day 90": "#E3A857",
    "Card gives related summary; external detail adds a result": "#61A5C2",
    "Specific result absent from card body": "#2C6E9B",
    "Card links to external report by day 90": "#A7C7D8",
    "No card result located in reviewed sources": "#8A8A8A",
    "Developer card reproduces outside finding": "#8B6AAE",
}
plotdf = summary.copy()
plotdf.index = [labels[i] for i in plotdf.index]
ax = plotdf.plot(kind="barh", stacked=True, figsize=(10, max(5, len(plotdf)*.34)), color=[colors.get(c, "#A7C7D8") for c in plotdf.columns], width=.68)
ax.set_title("Eligible candidate claims by developer-card disclosure status")
ax.set_xlabel("Number of claim records")
ax.set_ylabel("")
ax.legend(title="Disclosure category", bbox_to_anchor=(1.02, 1), loc="upper left", frameon=False, fontsize=8)
ax.grid(axis="x", alpha=.2)
plt.figtext(.01, .01, f"{len(models)} purposively selected model releases; counts are descriptive, not population estimates.", fontsize=8)
plt.tight_layout(rect=(0, .04, .78, 1))
plt.savefig(FIG / "eligible_findings_by_disclosure.png", dpi=200, bbox_inches="tight")
plt.close()

report_view = pd.DataFrame(reports)
report_view["days_after_release"] = pd.to_numeric(report_view["days_after_release"], errors="coerce")
report_view["Model"] = report_view["model_id"].map(labels)
report_view = report_view.sort_values(["days_after_release", "Model"])
fig, ax = plt.subplots(figsize=(10, max(6, len(models)*.32)))
model_order = [m["model"] for m in models]
model_y = {name:i for i,name in enumerate(model_order)}
for _, row in report_view.iterrows():
    color = "#B24A3B" if row["within_90_days"] == "No" else "#777777" if row["within_90_days"] != "Yes" else "#2C6E9B"
    same = report_view[(report_view["Model"] == row["Model"])].index.tolist()
    jitter = (same.index(row.name) - (len(same)-1)/2) * .12
    y = model_y[row["Model"]] + jitter
    if pd.notna(row["days_after_release"]):
        ax.scatter(row["days_after_release"], y, s=42, color=color, zorder=3)
    if pd.isna(row["days_after_release"]):
        label = "date uncertain"
    else:
        label = f"day {int(row['days_after_release'])}"
    offset = (-30, 10) if pd.notna(row["days_after_release"]) and 80 <= row["days_after_release"] < 90 else (6, 0)
    align = "right" if offset[0] < 0 else "left"
    if pd.notna(row["days_after_release"]):
        ax.annotate(label, (row["days_after_release"], y), xytext=offset, textcoords="offset points", va="center", ha=align, fontsize=7)
ax.set_yticks(range(len(model_order)), labels=model_order)
ax.invert_yaxis()
ax.axvline(90, color="#555555", linestyle="--", linewidth=1, label="90-day cutoff")
valid_lags = pd.to_numeric(report_view["days_after_release"], errors="coerce").dropna()
ax.set_xlim(-5, max(110, float(valid_lags.max()) + 10 if len(valid_lags) else 110))
ax.set_title("Publication dates for reviewed model-related reports")
ax.set_xlabel("Days from public model release to report publication")
ax.set_ylabel("")
ax.grid(axis="x", alpha=.2)
ax.legend(frameon=False, loc="upper right")
plt.figtext(.01, .01, "Lag is publication time, not discovery time. Gray indicates date precision or attribution limits; red indicates publication after day 90.", fontsize=8)
plt.tight_layout(rect=(0, .04, 1, 1))
plt.savefig(FIG / "publication_lag.png", dpi=200, bbox_inches="tight")
plt.close()

matrix = pd.crosstab(df["risk_domain"], df["eligibility"], dropna=False)
matrix = matrix.reindex(columns=["Eligible", "Borderline", "Late window", "Unattributable", "Excluded"], fill_value=0)
fig, ax = plt.subplots(figsize=(8, 4.5))
im = ax.imshow(matrix.values, cmap="Blues", aspect="auto", vmin=0)
ax.set_xticks(range(len(matrix.columns)), labels=["Eligible", "Borderline", "Late\nwindow", "No model\nattribution", "Excluded"], fontsize=8)
ax.set_yticks(range(len(matrix.index)), labels=matrix.index)
ax.set_title("Candidate claim screening by risk pathway")
for i in range(matrix.shape[0]):
    for j in range(matrix.shape[1]):
        ax.text(j, i, str(matrix.iloc[i, j]), ha="center", va="center", color="#17202a")
fig.colorbar(im, ax=ax, label="Claim records")
plt.tight_layout()
plt.savefig(FIG / "risk_screening_matrix.png", dpi=200, bbox_inches="tight")
plt.close()

notebook = {
  "cells": [
    {"cell_type":"markdown","metadata":{},"source":["# Comparative analysis of outside AI safety evaluations\n","\n","This notebook reproduces descriptive summaries and matplotlib figures from the CSV files in `../data/`. The current roster has 27 purposively selected releases (2023–2026) and 48 candidate claims: 28 eligible, six borderline, 11 late-window, and three unattributable. The day-90 sample has 28 eligible claims across 19 model releases. The broader sensitivity inventory has 39 timely or late model-attributable claims across 25 model releases and 30 reports. Claims cluster within reports and models, so they are not independent observations or estimates for all frontier models. Publication lag is not discovery time.\n"]},
    {"cell_type":"code","execution_count":None,"metadata":{},"outputs":[],"source":["from pathlib import Path\n","import matplotlib\n","matplotlib.use('Agg')\n","import pandas as pd\n","import matplotlib.pyplot as plt\n","\n","HERE = Path.cwd()\n","DATA = HERE.parent / 'data'\n","FIG = HERE.parent / 'figures'\n","findings = pd.read_csv(DATA / 'findings.csv')\n","models = pd.read_csv(DATA / 'models.csv')\n","reports = pd.read_csv(DATA / 'reports.csv')\n","findings.head()"]},
    {"cell_type":"code","execution_count":None,"metadata":{},"outputs":[],"source":["# Main analysis includes only records that pass the pre-specified in-scope eligibility screen.\n","main = findings[findings['main_analysis_include'].eq('Yes')].copy()\n","main['days_after_release'] = pd.to_numeric(main['days_after_release'])\n","main.groupby(['eligibility', 'disclosure_category']).size().rename('claims').reset_index()"]},
    {"cell_type":"code","execution_count":None,"metadata":{},"outputs":[],"source":["# Figure 1: card disclosure status among eligible candidate claims.\n","counts = main.groupby(['model_id', 'disclosure_category']).size().unstack(fill_value=0)\n","name_map = models.set_index('model_id')['model']\n","counts.index = counts.index.map(name_map)\n","ax = counts.plot(kind='barh', stacked=True, figsize=(10, max(5, len(counts)*.34)), colormap='Blues')\n","ax.set_title('Eligible candidate claims by developer-card disclosure status')\n","ax.set_xlabel('Number of claim records')\n","ax.set_ylabel('')\n","ax.legend(title='Disclosure category', bbox_to_anchor=(1.02, 1), loc='upper left', frameon=False, fontsize=8)\n","plt.figtext(.01, .01, f'{len(models)} purposively selected releases; descriptive counts only.', fontsize=8)\n","plt.tight_layout(rect=(0, .04, .78, 1))\n","plt.savefig(FIG / 'eligible_findings_by_disclosure.png', dpi=200, bbox_inches='tight')\n","plt.show()"]},
    {"cell_type":"code","execution_count":None,"metadata":{},"outputs":[],"source":["# Figure 2: publication lag is not when an evaluator first found a result.\n","report_plot = reports.copy()\n","report_plot['days_after_release'] = pd.to_numeric(report_plot['days_after_release'], errors='coerce')\n","report_plot['Model'] = report_plot['model_id'].map(models.set_index('model_id')['model'])\n","fig, ax = plt.subplots(figsize=(10, max(6, len(models)*.32)))\n","model_order = models['model'].tolist()\n","model_y = {name:i for i,name in enumerate(model_order)}\n","for _, row in report_plot.iterrows():\n","    color = '#B24A3B' if row['within_90_days'] == 'No' else '#777777' if row['within_90_days'] != 'Yes' else '#2C6E9B'\n","    same = report_plot[report_plot['Model'].eq(row['Model'])].index.tolist()\n","    y = model_y[row['Model']] + (same.index(row.name)-(len(same)-1)/2)*.12\n","    if pd.notna(row['days_after_release']): ax.scatter(row['days_after_release'], y, s=42, color=color, zorder=3)\n","    if pd.notna(row['days_after_release']):\n","        label = f\"day {int(row['days_after_release'])}\"\n","        offset = (-30, 10) if 80 <= row['days_after_release'] < 90 else (6,0)\n","        ax.annotate(label, (row['days_after_release'], y), xytext=offset, textcoords='offset points', va='center', ha='right' if offset[0] < 0 else 'left', fontsize=7)\n","ax.axvline(90, color='#555555', linestyle='--', linewidth=1, label='90-day cutoff')\n","ax.set_yticks(range(len(model_order)), labels=model_order)\n","ax.invert_yaxis()\n","ax.set_xlim(-5, max(110, float(report_plot['days_after_release'].dropna().max()) + 10 if report_plot['days_after_release'].notna().any() else 110))\n","ax.set_title('Publication dates for reviewed model-related reports')\n","ax.set_xlabel('Days from model release to report publication')\n","ax.set_ylabel('')\n","ax.legend(frameon=False, loc='lower right')\n","ax.grid(axis='x', alpha=.2)\n","plt.figtext(.01, .01, 'Publication lag is not discovery time; red is after day 90 and gray is date-uncertain.', fontsize=8)\n","plt.tight_layout(rect=(0, .04, 1, 1))\n","plt.savefig(FIG / 'publication_lag.png', dpi=200, bbox_inches='tight')\n","plt.show()"]},
    {"cell_type":"code","execution_count":None,"metadata":{},"outputs":[],"source":["# Figure 3: risk screening, including late, borderline and unattributable evidence.\n","screen = pd.crosstab(findings['risk_domain'], findings['eligibility'])\n","screen = screen.reindex(columns=['Eligible', 'Borderline', 'Late window', 'Unattributable', 'Excluded'], fill_value=0)\n","fig, ax = plt.subplots(figsize=(8, 4.5))\n","im = ax.imshow(screen.values, cmap='Blues', aspect='auto', vmin=0)\n","axis_labels = ['Eligible', 'Borderline', 'Late\\nwindow', 'No model\\nattribution', 'Excluded']\n","ax.set_xticks(range(len(screen.columns)), labels=axis_labels, fontsize=8)\n","ax.set_yticks(range(len(screen.index)), labels=screen.index, fontsize=8)\n","ax.set_title('Candidate claim screening by risk pathway')\n","for i in range(screen.shape[0]):\n","    for j in range(screen.shape[1]):\n","        ax.text(j, i, str(screen.iloc[i, j]), ha='center', va='center', color='#17202a', fontsize=8)\n","fig.colorbar(im, ax=ax, label='Claim records')\n","plt.tight_layout()\n","plt.savefig(FIG / 'risk_screening_matrix.png', dpi=200, bbox_inches='tight')\n","plt.show()"]},
    {"cell_type":"markdown","metadata":{},"source":["## Interpretation guardrails\n","\n","A report published on day 0 may summarize pre-release testing; a 28-day publication lag does not prove discovery on day 28. Card body text and links to full reports are coded separately in the source ledger. “Not disclosed in the card” is not equivalent to “unknown to the developer.” The reviewed source set is not exhaustive, so no report found is not evidence that no report exists."]}
  ],
  "metadata":{"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python","version":"3"}},
  "nbformat":4,"nbformat_minor":5
}
(NB / "comparative_analysis.ipynb").write_text(json.dumps(notebook, ensure_ascii=False, indent=2), encoding="utf-8")

# Reproduce notebook tables and figures through the same calculation inputs.
assert len({m["model_id"] for m in models}) == len(models)
assert len({r["report_id"] for r in reports}) == len(reports)
assert len({f["finding_id"] for f in findings}) == len(findings)
assert all(f["model_id"] in {m["model_id"] for m in models} for f in findings)
assert all(f["report_id"] in {r["report_id"] for r in reports} for f in findings)
assert (FIG / "eligible_findings_by_disclosure.png").exists()
assert (FIG / "publication_lag.png").exists()
assert (FIG / "risk_screening_matrix.png").exists()
print({"models":len(models),"candidate_findings":len(findings),"main_analysis_findings":len(eligible),"reports":len(reports),"outputs":[p.name for p in FIG.glob("*.png")]})
