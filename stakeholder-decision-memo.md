# Independent AI Safety Evaluation Decision Memo

**To:** Policymakers and AI safety regulators

**From:** Mateo Solis and Justin Wang

**Subject:** What five model cases show about outside safety evaluations


## Decision

Require developers to publish a clear record of outside safety testing alongside each major model release. The record should identify who tested the model, when testing occurred, what access the evaluator received, whether the developer saw the findings before release, and where the full results can be read. Keep developer cards and outside reports linked, with dated revisions so readers can tell what was public on launch day and what was added later.

This is a transparency recommendation. The study does not show that an outside evaluator found a serious risk the developer had never seen. In several cases, evaluators tested a pre-release model or shared results with the developer before launch.

## What the evidence says

We reviewed five selected releases from OpenAI, Anthropic, and Google DeepMind. Nine distinct candidate claims were coded; five met the study’s main risk screen and four were kept as borderline. Four of the five in-scope claims contained an outside measurement or specific result that the developer’s card body did not state. One result about o3’s reward-hacking attempts was summarized in OpenAI’s card on the same day as the outside report.

The reports became public from release day to 39 days afterward for the five in-scope claims; the middle value was 28 days. That is the time until publication, not the time until the evaluator discovered the issue. The government evaluation of upgraded Claude 3.5 Sonnet happened before release, and results were shared with Anthropic. METR received early o3 checkpoints and information from OpenAI. These relationships matter when interpreting the public timeline.

The Google case also shows a measurement problem. The UK AI Safety Institute published an in-window report about five models but did not name them. Google later published a model card after day 90 and a technical report on day 99. We cannot attribute the anonymous results to Gemini 2.5 Pro, so the case is “no attributable outside result identified,” not proof that no result existed.

## Recommended disclosure rule

For each major release, require a dated, public evaluation register containing:

1. **Evaluator identity and type:** government institute, university, nonprofit, testing company, or individual researcher.
2. **Testing timeline:** model version, start/end dates, whether the model was publicly available, and report publication date.
3. **Access and relationship:** early access, developer funding, shared data, checkpoints, technical context, and whether findings were sent to the developer before release.
4. **Findings and limits:** tested behavior, method, comparator, uncertainty, and what the test does not establish.
5. **Card mapping:** which claims are stated in the card body, which are only linked to full reports, and the date each item became public.
6. **Revision history:** preserve prior card versions and identify additions after launch.

This would improve accountability without pretending that a card is a complete safety audit or that an outside organization is automatically independent. An evaluator should be credited for the public report it authored, even if testing was collaborative; the developer’s prior knowledge should be recorded separately.

## What to do about evaluation access

Offer a protected pre-release access channel for qualified government and research evaluators when the model has plausible high-impact cyber, biological, or autonomous capabilities. Set written rules for confidentiality, publication rights, responsible disclosure, and how developers must respond. The case study supports the value of documenting this channel, but it does not establish which organizations should qualify or whether a large open bug-bounty market would work.

## What to measure next

Keep the 90-day window as the primary comparison, then report days 91–180 separately. Do not extend the primary window just because few reports appear: the later interval answers a different question about how long publication takes. Expand the model roster and evaluator search, include earlier releases to test whether disclosure practices changed over time, and conduct a sensitivity analysis that excludes evaluations with disclosed developer support.

## Plain-language takeaway

Outside evaluations sometimes publish useful numbers and testing details that are missing from a company’s safety summary. But a missing number does not prove the company was unaware of it. The best immediate policy is to make the testing relationship, timeline, results, and card revisions visible so the public can see who tested what and when.
