# When Outside AI Safety Evaluations Add Information

**A comparative study of five frontier-model cases released in 2024–2025**  
Mateo Solis and Justin Wang  
POLISCI 145B: Governing Artificial Intelligence  
Research paper draft  

## Abstract

This paper compares public safety findings from outside evaluators with the information in developers’ model or system cards for five closed-weight model cases released by OpenAI, Anthropic, and Google DeepMind in 2024–2025. The unit is a distinct, interpretable claim about a named model, tested behavior, and method—not a prompt, task, or report. A candidate finding enters the main analysis only when its model attribution is clear, its source is an outside evaluator, it was published within 90 days of public release, and it has a plausible pathway to high-impact cyber, biological/chemical, or autonomous-action risk, including evaluation-integrity failures. Nine candidate claims were coded: five pass that screen and four remain borderline. Four of the five in-scope claims add a quantitative result or external measurement not stated in the developer card body; one reward-hacking result was disclosed in the developer’s card on the same day as the evaluator report. The median release-to-publication lag among the five in-scope claims is 28 days. These results describe this purposive sample, not the frontier-model market. They show why public disclosure, discovery, and developer knowledge must be measured separately: several evaluations involved pre-release access or collaboration, and a card’s link to a full report can provide more information than its summary text.

## Introduction

Developers publish safety evaluations to explain the limits, safeguards, and risks of their models. Outside evaluators can add another source of evidence, but “outside evaluation” does not automatically mean an independent or adversarial audit. Evaluators may receive early access, share findings privately with a developer, or publish results that a card already reports. The core empirical question is therefore narrower than whether outsiders find “more” than developers: what model-specific claims did outside evaluators make public, when did they make them public, and what information was already available in a developer’s card at release and by day 90?

This study answers that question for a small, purposive set of five 2024–2025 model cases: GPT-4o, upgraded Claude 3.5 Sonnet, Claude 3.7 Sonnet, Gemini 2.5 Pro Experimental, and OpenAI o3 (Anthropic, 2024a, 2025a; Google DeepMind, 2025a; OpenAI, 2024b, 2025a). The cases cover three major developers, two publication years, and different disclosure conditions. They include pre-release government testing, evaluator-developer collaboration, a preliminary research note, a same-day evaluator report and card, and a case where a government report anonymized model identities. This range helps expose how the comparison works; it does not provide a representative sample of all frontier models.

The main result is mixed. In four of five in-scope claim records, an outside report supplied a measured result or distinct external measurement that the card body did not state. In the fifth, METR’s reward-hacking finding on o3 appeared in OpenAI’s card on release day. This is evidence that outside publications sometimes add public detail to the card record. It is not evidence that developers were unaware of the result: Anthropic received AISI’s Claude 3.5 findings before release, OpenAI gave METR early o3 checkpoints and information, and METR’s Claude 3.7 work involved pre-release access and feedback. The evidence supports a case for transparent external evaluation and publication practices, but it cannot establish that independent evaluators routinely find serious problems developers miss.

## Research question and contribution

For a set of closed-weight frontier models released in 2024–2025, what share of model-attributable, in-scope safety claims published by outside evaluators within 90 days were not already stated in the developer’s card? How long after public release did those reports appear, and what kinds of organizations produced them?

The contribution is a traceable case-level comparison that records four separate things: the first public report of a claim in the reviewed source set; the evaluator’s disclosed relationship to the developer; what the card said on release day; and what the card said by day 90, including whether it linked to an outside report. This separation follows the underlying problem. A report can originate outside a company but be the result of cooperative, pre-release testing. A card can omit a number while acknowledging the tested risk area. And a report published after release can disclose evidence the developer already saw before release.

## Research design

### Case selection

The initial project design proposed four closed-model cases. To preserve coverage of all three named developers while retaining two contrasting Anthropic evaluations, the executed comparison uses five cases: GPT-4o and o3 (OpenAI); upgraded Claude 3.5 Sonnet and Claude 3.7 Sonnet (Anthropic); and Gemini 2.5 Pro Experimental (Google DeepMind). Cases were purposively selected as high-profile flagship or reasoning-focused releases, not sampled at random and not selected as a census of every eligible release. The additional fifth case gives the comparison a Google case where model attribution is not possible in a timely government report, rather than silently dropping a null-observation case.

This scope covers 2024–2025, as specified in the project plan. It does not measure change since ChatGPT’s November 2022 release. Earlier models could show whether cards and evaluator practices matured over time; that historical comparison is a useful extension, but lies outside this case study. Because selection is purposive and reports are easier to find for prominent models and evaluators, the observed pattern must not be generalized to all frontier models.

### Unit and inclusion rules

The unit is one distinct, independently interpretable claim about a named model, tested behavior or capability, and evaluation method. A report may generate multiple claims when the claims concern different risk behaviors or separate test suites; repeated mentions of the same result are not counted as new claims. A claim must have a plausible path to a high-impact outcome in one of the project’s risk areas: cyber misuse, biological or chemical misuse, or consequential autonomous action, including AI research and evaluation integrity. The main analysis includes records that pass both model attribution and this risk screen. Borderline records are retained for sensitivity analysis; excluded or unattributable records remain in a screening log.

This is a capability and disclosure study, not an incident database. A benchmark score or task success is not treated as proof of real-world harm. Eligibility means the measured behavior has a plausible connection to a high-impact pathway; the paper separately states what the test did and did not demonstrate. The risk screen is intentionally conservative about aggregate capability results and evaluation-awareness claims.

### Publication window and timing

Day 0 is the date of the first public release announcement identified in the developer’s primary source. The primary publication window includes reports publicly dated day 0 through day 90, inclusive. Day 90 is used as a consistent comparison boundary, not as a claim that meaningful evaluation should stop then. A separate late-window record is kept for relevant material published after day 90. Report publication lag is calculated as calendar days between public release and report publication. This measures when the public could read a report, not when the evaluator first discovered a result. The ledger separately records whether testing was pre-release, post-release, or not specified.

### Card comparison and disclosure coding

For each claim, the analysis checks the developer card available on release day and the card text available by day 90. The card body and a link to an outside report are coded separately. A claim is coded as a candidate new disclosure when its core observation is absent from the card; as elaboration when the card recognizes the risk or direction but omits the specific result, comparator, method, or uncertainty; as confirmatory when the key result is already present; and as linked-report disclosure when the card directs readers to the outside report. These are public-information categories, not judgments about what the developer privately knew. A linked report is treated as accessible disclosure by day 90, but the link does not change the outside report’s origin or publication date.

### Evaluator relationships and source quality

Evaluator type and evaluator-developer relationship are separate variables. Evaluator types in this sample include government institutes, a nonprofit research organization, and a nonprofit AI safety research organization. Relationships are coded only where the cited materials disclose them: pre-release access, shared findings, developer-provided checkpoints or context, or collaboration. If no tie is located in the source reviewed, the code is “not disclosed/unknown,” not “fully independent.” This handles the possibility that funding or connections through foundations, grants, or third parties may not appear in the public source.

Evidence quality is rated A for a detailed primary evaluation report with a stated method and results, B for a preliminary note, high-level institutional summary, or report with material method caveats. These ratings describe the public evidence used here; they are not peer-review ratings. We prioritize primary developer and evaluator materials: release posts, system cards, government reports, evaluator reports, and the Google technical report for the timing and attribution screen (Anthropic, 2024b, 2025b; Google DeepMind, 2025b, 2025c; OpenAI, 2024a, 2025b).

## Findings

### Candidate claims and the card record

The ledger contains nine candidate claims. Five pass the main risk screen: three Claude 3.5 claims from the joint AISI evaluation (biological tool augmentation and separate US and UK cyber challenge results), one METR claim on Claude 3.7’s autonomy and AI R&D results, and one METR claim on o3 reward hacking. Four records are retained as borderline: two aggregate GPT-4o autonomy results, the Claude 3.5 ML-improvement benchmark, and Apollo’s Claude 3.7 evaluation-awareness observation. They are not included in the main proportion because they are capability proxies or evaluation-validity warnings without a sufficiently direct harm demonstration under the pre-specified screen (Apollo Research, 2025; METR, 2024; National Institute of Standards and Technology, 2024).

Among the five in-scope claims, four add an external measurement or specific result not stated in the developer card body. AISI’s Claude 3.5 summary reports a tool-augmented biological research result and comparative cyber challenge rates that Anthropic’s addendum describes qualitatively but does not quantify. METR reports a 55-minute autonomy time horizon and a five-task AI R&D comparison for Claude 3.7; Anthropic’s card presents its own autonomy evaluations and domain-level coverage, but not those METR measurements. The remaining o3 claim is different: METR’s report and OpenAI’s system card both appeared on April 16, 2025, and the card included the reward-hacking result and an example of scoring-function tampering. It is therefore coded as same-day disclosure/confirmation, not an outside finding that the card missed (Anthropic, 2024b; METR, 2025a, 2025b; National Institute of Standards and Technology, 2024; OpenAI, 2025b).

![Eligible candidate claims by disclosure category](figures/eligible_findings_by_disclosure.png)

The four-of-five result needs a precise interpretation. “Not in the card body” does not mean the developer did not know, that no related information was disclosed, or that an evaluator found an unrecognized hazard. The AISI testing of Claude 3.5 was pre-deployment and its findings were shared with Anthropic before public release; the card acknowledges the joint evaluation and describes directional findings (Anthropic, 2024b; National Institute of Standards and Technology, 2024). The o3 system card gives a direct counterexample to a simple outsider-versus-company contrast: the published result is shared on release day.

### Timing and the 90-day boundary

Across the five in-scope claim records, the release-to-publication lags are 0 days for o3, 28 days for each of the three Claude 3.5 AISI claims, and 39 days for the Claude 3.7 METR report. The median claim-weighted lag is 28 days. These dates do not reveal when evaluators first identified a behavior. The Claude 3.5 findings were tested before release despite a day-28 public summary. METR’s o3 report was published on release day after receiving early checkpoints about three weeks before release (METR, 2025a, 2025b; National Institute of Standards and Technology, 2024).

Two records show why late and unattributable evidence must not be merged into the primary result. The UK AISI’s May 2025 evaluation update reports findings from five anonymized models. It falls within Gemini 2.5 Pro’s 90-day period but cannot support a model-specific claim, so it is excluded from that model’s finding count. Google’s Gemini model card is dated June 27, four days after the day-90 cutoff, and Google’s technical report is dated July 2, day 99. The report describes external-group testing of an early preview, but it is developer-authored and late. It is retained in the screening log, not counted as an outside publication within 90 days. The evidence therefore supports “no model-attributable outside finding identified in the reviewed 90-day record,” not “no outside finding existed” (Google DeepMind, 2025b, 2025c; UK AI Security Institute, 2025).

![Public release-to-report publication lags](figures/publication_lag.png)

GPT-4o’s METR report appeared on day 86, while OpenAI’s card followed on day 87. The card links the full METR report. This sequence is not evidence that the card pre-disclosed METR’s findings. It is evidence that a day-90 comparison that ignores card links would misstate what information readers could access by the cutoff. The exact 4-of-10 repair result remains in the linked report rather than the card summary, so it is coded as elaboration/link rather than as a card-body result (METR, 2024; OpenAI, 2024a).

### Evaluator composition and ties

The five in-scope claims come from two evaluator groups: the US and UK AI Safety Institutes, which contribute three Claude 3.5 claims, and METR, which contributes one Claude 3.7 claim and one o3 claim. The borderline records add one METR report on GPT-4o and one Apollo Research note. The main result is therefore concentrated in government and nonprofit evaluators; it contains no university lab, independent individual, or hired testing firm. The sample cannot estimate the composition of the broader evaluator ecosystem.

These organizations differ in relationships with developers. AISI conducted limited pre-deployment testing and shared the Claude 3.5 findings with Anthropic before launch. METR’s public materials describe pre-release access or developer-provided information for its Claude 3.7 and o3 evaluations. Apollo’s note, as reviewed, does not disclose a relevant tie; the code remains unknown/not disclosed (Apollo Research, 2025; METR, 2025a, 2025b; National Institute of Standards and Technology, 2024). The existence of these relationships does not erase the public contribution of the reports, but it means the findings do not measure a purely arm’s-length evaluator market. A sensitivity analysis that excludes disclosed developer-assisted testing would leave the Apollo result, which is borderline under the harm-pathway rule, and would remove all five main eligible claims. The case study therefore cannot claim that unaffiliated evaluators found four card omissions.

## Discussion

The comparison produces three conclusions. First, external reports can improve the public record by supplying measured comparisons, methods, and uncertainty that a short card summary omits. This is most visible in the AISI Claude 3.5 results. Second, timing alone is a poor proxy for novelty. GPT-4o shows a report one day before a card that links to it; o3 shows a report and card published together; Claude 3.5 shows public release weeks after developer receipt of pre-release findings. Third, “independent” is not a binary property that can be inferred from organizational labels. Access, funding, collaboration, and publication control should be recorded separately, and undisclosed ties remain unknown.

The policy implication is limited but useful. Standardized disclosure should make it easier to tell which outside organizations tested a model, when the test occurred, what access the developer provided, whether findings were shared before launch, what the evaluator could publish, and which results the card summarizes or links. For models with severe dual-use potential, a structured pre-release access window for qualified evaluators could shorten the time until public scrutiny. This study does not establish that a broad public bug-bounty market would find more high-impact problems, that all evaluators need accreditation, or that independent evaluation can replace developer testing. The observed reports were produced by specialized institutions with access and expertise, not a representative sample of casual users.

## Limitations

The case sample is small, purposive, and tilted toward widely discussed releases and evaluations. The search was targeted to primary release announcements, cards, government institute reports, METR reports, Apollo’s note, and relevant technical publications; it was not a systematic search of every paper, public post, incident database, or archive. The absence of a model-attributable result in a searched window is not proof that none exists. Publication dates are not discovery dates, and the public material rarely specifies the day an evaluator first recognized an issue.

Disclosure coding is interpretive. A card may summarize a risk in broad terms while an evaluator reports a different measurement within that domain. Counting those as an elaboration is more defensible than treating every number as wholly novel, but a different coding rule would change the numerator. The main eligibility threshold is also contestable: cyber challenge performance and tool-augmented biological research are plausible pathways, not demonstrations of an attack or harmful biological outcome. The four borderline cases and the excluded Gemini records are retained so readers can inspect how the threshold shapes the result.

Finally, the research cannot infer developer knowledge from publication. A company may have received a result privately before publication, as AISI’s Claude 3.5 example illustrates. Nor can the case set establish whether cards became more complete after 2022. The instructor’s feedback raised this historical question; a follow-on study could compare early ChatGPT-era releases with later models using the same coding scheme and a larger, pre-registered case roster.

## Conclusion

In this five-case comparison, outside evaluators sometimes added public measurements that developer cards did not state, while at least one evaluator result was disclosed by the developer on the same day. The central empirical distinction is between public disclosure and discovery: these data measure what entered the public record and when, not whether an evaluator found something the developer had not already seen. External evaluations appear most useful here as a second, more detailed layer of evidence. A stronger policy case for independent evaluation will require a broader sample, a more complete evaluator search, deeper relationship tracing, and a consistent comparison of early and late publication windows.

## References

Anthropic. (2024a, October 22). *Introducing computer use, a new Claude 3.5 Sonnet, and Claude 3.5 Haiku*. https://www.anthropic.com/news/3-5-models-and-computer-use

Anthropic. (2024b, October 22). *Model card addendum: Claude 3.5 Haiku and upgraded Claude 3.5 Sonnet*. https://assets.anthropic.com/m/1cd9d098ac3e6467/original/Claude-3-Model-Card-October-Addendum.pdf

Anthropic. (2025a, February 24). *Claude 3.7 Sonnet and Claude Code*. https://www.anthropic.com/news/claude-3-7-sonnet

Anthropic. (2025b, February 24). *Claude 3.7 Sonnet system card*. https://assets.anthropic.com/m/785e231869ea8b3b/original/claude-3-7-sonnet-system-card.pdf

Apollo Research. (2025, March 17). *Claude Sonnet 3.7 often knows when it’s in alignment evaluations*. https://apolloresearch.ai/science/claude-sonnet-37-often-knows-when-its-in-alignment-evaluations

Google DeepMind. (2025a, March 25). *Gemini 2.5: Our most intelligent AI model*. https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-thinking-updates-march-2025/

Google DeepMind. (2025b, June 27). *Gemini 2.5 Pro model card*. https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Pro-Model-Card.pdf

Google DeepMind. (2025c, July 2). *Gemini 2.5: Pushing the frontier with advanced reasoning, multimodality, long context, and next generation agentic capabilities*. https://storage.googleapis.com/deepmind-media/gemini/gemini_v2_5_report.pdf

METR. (2024, August 7). *Details about METR’s preliminary evaluation of GPT-4o*. https://evals.alignment.org/evaluations/gpt-4o-report/

METR. (2025a, April 4). *Details about METR’s preliminary evaluation of Claude 3.7*. https://metr.org/evaluations/claude-3-7-report/

METR. (2025b, April 16). *Details about METR’s preliminary evaluation of OpenAI’s o3 and o4-mini*. https://metr.org/evaluations/openai-o3-report/

National Institute of Standards and Technology. (2024, November 19). *Pre-deployment evaluation of Anthropic’s upgraded Claude 3.5 Sonnet*. https://www.nist.gov/news-events/news/2024/11/pre-deployment-evaluation-anthropics-upgraded-claude-35-sonnet

OpenAI. (2024a, August 8). *GPT-4o system card*. https://openai.com/index/gpt-4o-system-card/

OpenAI. (2024b, May 13). *Hello GPT-4o*. https://openai.com/index/gpt-4o-and-more-tools-to-chatgpt-free/

OpenAI. (2025a, April 16). *Introducing OpenAI o3 and o4-mini*. https://openai.com/index/introducing-o3-and-o4-mini/

OpenAI. (2025b, April 16). *OpenAI o3 and o4-mini system card*. https://openai.com/index/o3-o4-mini-system-card/

UK AI Security Institute. (2025, May 1). *Advanced AI evaluations at AISI: May update*. https://www.aisi.gov.uk/blog/advanced-ai-evaluations-may-update
