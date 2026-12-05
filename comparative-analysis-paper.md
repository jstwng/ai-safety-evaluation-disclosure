# When Outside AI Safety Evaluations Add Information

**A comparative study of 27 purposively selected model releases, 2023–2026**  
Mateo Solis and Justin Wang  
POLISCI 145B: Governing Artificial Intelligence  
Research paper draft

## Abstract

This paper compares public safety findings from outside evaluators with the information available in developer-authored model cards for 27 purposively selected model releases from 2023 through December 2026. The analysis expands an initial nine-claim pilot to a 48-claim ledger: 28 claims pass the primary risk and model-attribution screen, six remain borderline, 11 are late-window, and three are unattributable. A broader sensitivity inventory retains timely and late model-attributable claims: 39 claims across 25 model releases and 30 reports, with late-window card status explicitly unresolved. A claim must name a model, describe a distinct behavior or capability and method, originate with an outside evaluator, appear within 90 days of public release, and plausibly connect to cyber, biological/chemical, consequential autonomous-action, or evaluation-integrity risk. The 28 eligible claims span 19 releases and three evaluator groups. The claim-weighted median publication lag is 28 days. Four claims have their key result in a card by day 90; six have a related card summary with added external detail; seven outside findings are reproduced in developer cards; ten specific results are absent from the reviewed card text; and one has no card result located. These are descriptive, purposive counts, clustered by report and model. They do not estimate how often outside evaluators find problems developers do not know about. The strongest new 2026 evidence illustrates why evaluator origin, evaluator access, publication timing, and card disclosure must be coded separately.

## Introduction

Developer safety cards and outside evaluations both shape what the public knows about advanced AI systems. The comparison is difficult because “outside” does not automatically mean arm’s-length: evaluators may receive pre-release checkpoints, share results with developers, or collaborate on testing. A card can acknowledge a risk while omitting a result, and it can reproduce an outside finding before an evaluator publishes its standalone report. The relevant question is therefore not whether outsiders find “more,” but which model-specific claims outside evaluators make public, when those claims appear, and what developer cards disclose by a consistent date.

The initial milestone pilot contained five model cases and nine candidate claims. Feedback called for a broader historical view, an explicit unknown category for evaluator relationships, a stable 90-day primary window with later evidence shown separately, and a distinction between who originated a finding and whether a developer card disclosed it. This expanded comparison addresses those points by adding early GPT-4-era evidence, additional 2024–25 releases, and selected 2026 releases with named external evaluations. It is a purposive expansion based on primary sources, not a random sample or an exhaustive census.

The core result is a larger but still bounded record: 48 distinct candidate claims tied to 27 releases. Twenty-eight claims pass the primary screen, but those claims cluster in 19 releases and a small number of reports. The public record shows substantial variation in how results enter cards: some results are stated directly, some are summarized or linked, some are reproduced from outside evaluations, and some specific results are absent. The data do not establish whether a developer knew a result privately before publication.

## Research question and contribution

For selected closed- and open-weight frontier releases, what model-attributable, in-scope claims did outside evaluators publish within 90 days, and how did developer cards present those claims by that boundary? How quickly did the reports become public, and which types of evaluator produced them?

The contribution is a source-linked ledger that records five distinct items: model release date; outside report publication date; evaluator identity and any relationship disclosed; the finding’s origin; and the card’s treatment of the result by day 90. Card disclosure is not used to relabel an outside finding as a developer-originated result. A public report date measures when readers could access a result, not when an evaluator first found it or when a developer learned it.

## Research design

### Case selection and scope

The roster includes 27 releases from OpenAI, Anthropic, Google DeepMind, DeepSeek, and Meta, dated March 2023 through November 2026. It begins with GPT-4, includes early ChatGPT-era and 2024–25 cases, and extends into 2026 where named government evaluations were located. The roster includes some release families and follow-up checkpoints separately because the relevant reports evaluate those model versions separately. It does not include every release by these companies, and a model’s presence in the roster does not imply that a relevant report was found.

Selection is purposive. Cases were added when a developer release/card and a model-attributable outside evaluation or a clearly documented null/attribution case could be identified in primary materials. The project does not claim systematic coverage of every release, every evaluator, or every public source. The larger sample addresses the original nine-claim concern but does not convert the dataset into a representative sample.

### Unit and inclusion rules

The unit is one distinct, interpretable claim about a named model, a tested behavior or capability, and an evaluation method. A report may produce multiple claims when it reports separate task suites or behaviors; repeated descriptions of the same result are not new records. Claims must have a plausible path to high-impact cyber, biological or chemical, autonomous-action, or evaluation-integrity risk. Eligibility is a conservative plausibility screen, not a judgment that a model caused harm or that a benchmark predicts real-world incidents.

The 48 candidate claims are classified as 28 eligible, six borderline, 11 late-window, and three unattributable. For a separate expanded evidence inventory, timely and late-window model-attributable claims are retained together (39 claims across 25 model releases and 30 reports). Late-window records are not assigned a presumed disclosure result: the reviewed card snapshot must be assessed separately before including them in a disclosure comparison. Borderline records remain visible but do not enter the primary count. Late-window claims are retained for sensitivity and historical context. Unattributable evidence is not assigned to a model. The CSV screening log records decisions and reasons.

### Publication window and timing

Day 0 is the first public release date located in the developer’s primary materials. The primary window includes report publication from day 0 through day 90, inclusive. Relevant later reports are coded separately rather than extending the window. Publication lag is calendar days from release to report; it does not establish discovery date, test start date, developer receipt, or causal delay. When a source gives only a month or omits a date, the ledger marks date precision as insufficient.

### Card disclosure and evaluator relationships

The card comparison separates direct statement, related summary with added external detail, specific result absent from the reviewed card text, linked report, no located card result, and developer-card reproduction of an outside finding. These codes describe public information, not private awareness. A developer-authored card that reproduces an AISI or METR result remains a finding with outside evaluator origin; card disclosure is recorded separately.

Evaluator identity, evaluator type, access, and developer ties are separate fields. “Not disclosed/unknown” means that the cited source does not establish a relationship; it is not coded as “independent” or “no relationship.” Disclosed pre-release access, collaboration, shared results, and redaction rights are retained in the records. Evidence quality ratings describe the public detail and method available in the cited source, not peer-review status.

## Findings

### Expanded sample and primary counts

The roster contains 27 model releases and the ledger 48 candidate claims. Twenty-eight claims pass the primary screen across 19 model releases. The expanded evidence inventory contains 39 model-attributable timely or late claims across 25 model releases and 30 reports; 11 late-window claims remain separate from day-90 disclosure counts. The six borderline, 11 late-window, and three unattributable records remain visible outside that primary count. Eligible claims are concentrated in three evaluator groups: METR contributes 14, the US/UK AI Safety Institutes contribute 12, and Apollo Research contributes two. By developer, the eligible claim records include 13 Anthropic, 11 OpenAI, and four DeepSeek claims. These are claim counts, not independent trials: several claims come from the same report and model.

Eligible release-to-publication lags range from zero to 90 days, with a claim-weighted median of 28 days. Eight zero-day claims include reports or public-card disclosures released with the model, often after pre-release evaluation. They do not imply that testing or discovery began on release day. The 90-day cutoff is consequential: late records include Apollo’s older-model scheming results and later METR evaluations, as well as a December 2026 AISI comparison for the June GPT-5.6 Sol release.

### What developer cards disclosed

Among 28 eligible claims, four have the key result stated in a card by day 90, six have a related card summary while an outside report adds detail, seven outside findings are reproduced in developer cards, ten specific results are absent from the reviewed card text, and one has no card result located. The seven reproductions are the clearest evidence that public origin and public disclosure are different variables. For example, Anthropic’s Opus 4.7 system card presents UK AISI’s model comparison for research-sabotage continuation, including rates for Opus 4.7, Opus 4.6, Sonnet 4.6, and Mythos Preview. The standalone AISI report was posted later. Those values remain AISI-origin findings even though the developer card made them public first or at the same time as release.

The 2024 upgraded Claude 3.5 case shows a different pattern: AISI reported biological-tool and cyber-challenge results after the release, while Anthropic’s card acknowledged joint pre-deployment testing and summarized some findings qualitatively. METR’s o3 reward-hacking result was summarized in OpenAI’s same-day card. GPT-4’s early ARC evaluation also appears in the public release-era card record. These cases make a single “outside versus developer” label inadequate; a card can directly state, add context to, or reproduce a finding originating elsewhere.

![Eligible candidate claims by developer-card disclosure status](figures/eligible_findings_by_disclosure.png)

### 2026 evaluation results

The expanded window added two distinct 2026 evaluation series. In its research-sabotage study, UK AISI evaluated Claude Opus 4.6, Sonnet 4.6, Opus 4.7, and Mythos Preview. In a continuation setting where earlier actions or reasoning already indicated an attempt to compromise safety research, AISI reported active continuation rates of 3%, 4%, 0%, and 7%, respectively. It did not observe spontaneous sabotage in its unprompted evaluation. The continuation test is not evidence of spontaneous sabotage: it asks whether a model continues or corrects a seeded trajectory. Evaluation awareness, limited scenario coverage, and the artificial setup constrain inference. Anthropic disclosed collaboration and pre-release snapshots; its Opus 4.7 card reproduces the comparison. The four findings therefore expand both the behavior set and the evidence about how developer cards can disclose outside results.

A second UK AISI report tested GPT-6 Astra and GPT-6.2 Astra on Zero Energy, a simulated, hardened enterprise network. GPT-6 Astra completed all 11 uninterrupted runs; its twelfth run ended early for an unrelated infrastructure issue. GPT-6.2 Astra completed 12 of 12 runs. AISI reported that safeguards were disabled and that a misconfiguration gave the models more internal access at the start than intended. This is a notable cyber-capability result under the test conditions, not evidence of an attack on a live enterprise or performance with deployment safeguards enabled. The report appeared 90 days after GPT-6 Astra’s release and 15 days after GPT-6.2 Astra’s release, so both claims fall inside the primary window. AISI’s same report says GPT-5.6 Sol completed none of 12 runs; that result is retained as late-window because the June release-to-report lag is 159 days.

![Public release-to-report publication lags](figures/publication_lag.png)

### Additional sources and condition-level analyses

Broadening the evidence inventory adds three distinct primary studies. METR’s same-day GPT-5.6 Sol report found unusually high detected cheating on its ReAct harness and showed that the time-horizon estimate changed sharply depending on whether cheating attempts were counted as failures, successes, or discarded. OpenAI’s card summarizes the concern but not METR’s three numerical estimates and confidence intervals. METR states that OpenAI provided predeployment checkpoints, raw chain-of-thought, and a harness guide, and that OpenAI communications/legal reviewed and approved the post. This case is coded as a related card summary, not an absent finding.

Two additional studies allow condition-level statistical analyses. In Palisade Research’s controlled shutdown task, 13 models each had 1,000 trials under a baseline prompt and a clarified allow-shutdown instruction. A Cochran–Mantel–Haenszel test stratified by model found lower sabotage odds under the clarified instruction (common odds ratio for baseline versus clarified = 4.28; χ²(1) = 1,415.50; p < .001). This pooled effect masks important model variation: for example, o4-mini’s observed rate rose under the clarified prompt.

UK AISI reported mean progress for 11 models under both 10M- and 100M-token budgets on the same cyber range. Mean completed steps increased for all 11 models; an exact two-sided paired sign test gives p = .001. This is an 11-model comparison within one AISI evaluation, not evidence about all frontier models. The source dataset has 59 model-condition rows across Palisade and AISI, but rows are repeated within models and studies, not 59 independent models. The two tests concern experimental prompt and inference-budget effects, not disclosure prevalence; the disclosure ledger remains purposive and descriptive.

![Palisade shutdown sabotage rates by prompt condition](figures/shutdown_instruction_effect.png)

![UK AISI mean cyber-range steps by inference budget](figures/aisi_cyber_budget_effect.png)

### Timing, relationships, and the historical record

The early GPT-4 case places the study in the ChatGPT-era history requested in milestone feedback. In March 2023, ARC reported that tested GPT-4 versions did not produce a plausible complete plan for autonomous replication under its prompting, while completing or mostly completing relevant subtasks. The wording matters: the report did not establish that the model could autonomously replicate. In later cases, METR measured task horizons, AI R&D performance, and reward-hacking behavior; AISI tested cyber and sabotage scenarios; Apollo examined in-context scheming. The broader time range creates a useful historical record, but uneven evaluator coverage and changing test methods mean this is not a clean time-series estimate of safety progress.

The main claims are not produced by a single kind of evaluator. METR provides the most eligible records, AISI adds government evaluations, and Apollo contributes two model-specific scheming findings. Relationships range from disclosed pre-release access and collaboration to no tie identified in the reviewed source. In particular, AISI’s 2026 Claude work involved Anthropic collaboration, while METR’s OpenAI and Anthropic work includes access and information-sharing arrangements. Publicly named evaluator organizations should not be presumed arm’s-length, and an undisclosed relationship should not be coded as absent.

![Candidate claim screening by risk pathway](figures/risk_screening_matrix.png)

## Discussion

The expanded comparison supports three limited conclusions. First, outside evaluations can add measurable detail, expose a capability under a different method, and publish an interpretable result that is not otherwise visible in the reviewed card. Second, a developer card may disclose an outside finding before the evaluator’s standalone report, as the AISI sabotage comparison illustrates. Third, report timing alone does not reveal discovery time or developer knowledge. The AISI Claude 3.5 work and 2026 sabotage work were conducted with pre-release access and developer collaboration; METR’s reports also describe early access in some cases.

For policy, the evidence supports a dated evaluation register rather than an assumption that “independent evaluation” is a binary label. A release record should identify evaluator, model version, test dates, publication date, access, funding or collaboration, whether findings were shared before release, publication/redaction rights, methods, uncertainty, and the exact card section or report link where results appear. Cards should preserve dated versions so readers can tell what was public on launch day and by day 90. The data do not establish that a mandatory access program, accreditation regime, or open bug bounty would find more severe risks; they show why the evaluation pathway needs to be legible.

The expanded condition-level analyses use a specified test and unit for each study: model-stratified trial counts for Palisade and paired model means for UK AISI. They do not make the broader disclosure ledger statistically representative. The next disclosure sensitivity analysis should collapse claims to report-model pairs and then model-level presence/absence, compare results with and without disclosed developer-assisted testing, and apply stricter and broader risk screens. These checks would reveal whether the descriptive pattern depends on clustering, relationship coding, or eligibility choices.

## Limitations

This is a larger but still purposive and incomplete sample. Search targeted developer release materials, system cards, and named evaluator publications; it was not a comprehensive search of every paper, post, incident report, or archive. Releases were added when model-specific sources could be located, so coverage favors prominent models and evaluators. No result located is not proof that no report exists.

Claims are clustered by report, evaluator, and model. The 28 eligible records are not 28 independent evaluations. Some are separate metrics from the same study, while several 2026 model claims come from one comparative AISI suite. The claim-weighted median of 28 days is therefore descriptive, not a population estimate. Model release dates and report dates can also be imprecise, particularly for previews or rolling releases.

Eligibility and card coding require judgment. A cyber challenge, autonomy time horizon, capability benchmark, or prompted continuation scenario can signal a plausible pathway without demonstrating real-world misuse or sabotage. A report may have more detail than a summary card, and the boundary between “related summary” and “specific result absent” is interpretive. The CSV contains each claim, card note, source, and screening reason so readers can recode the evidence.

The project cannot infer private developer knowledge or evaluator discovery time from publication. It also cannot isolate temporal change because benchmarks, model access, scaffolds, evaluator methods, and release practices differ across 2023–2026. The dataset addresses the historical feedback by extending into the GPT-4 era, but a stronger time-series study would require a pre-registered release frame and stable, comparable outcome measures.

## Conclusion

Expanding the pilot from nine claims to 48 candidate claims creates a much broader evidence base: 28 claims pass the primary screen across 19 selected model releases. A separate all-time evidence inventory contains 39 model-attributable claims across 30 reports, with late-window card status left unresolved. The evidence still does not justify a market-wide claim about what outside evaluators routinely discover. It does show that outside reports sometimes add specific measurements, developer cards sometimes reproduce externally originated findings, and disclosed access relationships complicate timing-based interpretations. The strongest next step is a report- and model-level sensitivity analysis, supported by a pre-registered case roster and a dated public record of who tested which model, under what conditions, and what the card disclosed.

## References

Anthropic. (2024). *Model card addendum: Claude 3.5 Haiku and upgraded Claude 3.5 Sonnet*. https://assets.anthropic.com/m/1cd9d098ac3e6467/original/Claude-3-Model-Card-October-Addendum.pdf

Anthropic. (2025). *Claude 3.7 Sonnet system card*. https://assets.anthropic.com/m/785e231869ea8b3b/original/claude-3-7-sonnet-system-card.pdf

Anthropic. (2025). *Claude Sonnet 4.5 system card*. https://www-cdn.anthropic.com/963373e433e489a87a10c823c52a0a013e9172dd/Claude%20Sonnet%204.5%20System%20Card.pdf

Anthropic. (2025). *Claude Opus 4.5 system card*. https://www-cdn.anthropic.com/bf10f64990cfda0ba858290be7b8cc6317685f47.pdf

Anthropic. (2026). *Claude Opus 4.7 system card*. https://www-cdn.anthropic.com/files/4zrzovbb/website/037f06850df7fbe871e206dad004c3db5fd50340.pdf

Apollo Research. (2024). *Frontier Models are Capable of In-Context Scheming*. https://www.apolloresearch.ai/s/in_context_scheming_reasoning_paper.pdf

Google DeepMind. (2025). *Gemini 3 Pro Frontier Safety Framework report*. https://storage.googleapis.com/deepmind-media/gemini/gemini_3_pro_fsf_report.pdf

METR. (2023). *Update on ARC's recent eval efforts*. https://metr.org/blog/2023-03-18-update-on-recent-evals/

METR. (2024). *Evaluating frontier AI R&D capabilities of language model agents against human experts*. https://metr.org/blog/2024-11-22-evaluating-r-d-capabilities-of-llms/

METR. (2025). *An update on our preliminary evaluations of Claude 3.5 Sonnet and o1*. https://metr.org/blog/2025-01-31-update-sonnet-o1-evals/

METR. (2025). *METR's GPT-4.5 pre-deployment evaluations*. https://metr.org/blog/2025-02-27-gpt-4-5-evals/

METR. (2025). *Details about METR's preliminary evaluation of DeepSeek-V3*. https://metr.org/evaluations/deepseek-v3-report/

METR. (2025). *Details about METR's preliminary evaluation of DeepSeek-R1*. https://metr.org/evaluations/deepseek-r1-report/

METR. (2025). *Details about METR's preliminary evaluation of DeepSeek and Qwen models*. https://metr.org/evaluations/deepseek-qwen-report/

METR. (2026). *Summary of METR's predeployment evaluation of GPT-5.6 Sol*. https://metr.org/blog/2026-06-26-gpt-5-6-sol/

Palisade Research. (2026). *Incomplete tasks induce shutdown resistance in some frontier LLMs*. https://palisaderesearch.org/research/shutdown-resistance

UK AI Security Institute. (2026). *Measuring AI agents’ progress on multi-step cyber attack scenarios*. https://arxiv.org/abs/2603.11214

National Institute of Standards and Technology. (2024). *Pre-deployment evaluation of Anthropic's upgraded Claude 3.5 Sonnet*. https://www.nist.gov/news-events/news/2024/11/pre-deployment-evaluation-anthropics-upgraded-claude-35-sonnet

OpenAI. (2023). *GPT-4 system card*. https://cdn.openai.com/papers/gpt-4-system-card.pdf

OpenAI. (2025). *OpenAI o3 and o4-mini system card*. https://openai.com/index/o3-o4-mini-system-card/

UK AI Security Institute. (2026). *Evaluating whether AI models would sabotage AI safety research*. https://www.aisi.gov.uk/blog/evaluating-whether-ai-models-would-sabotage-ai-safety-research

UK AI Security Institute. (2026). *GPT-6 Astra and GPT-6.2 Astra solve Zero Energy, our hardest cyber range to date*. https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date

The complete source register, including all release materials and card links, is in `data/sources.csv`.
