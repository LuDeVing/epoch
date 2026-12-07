# Critique: B02.11 Risk, loss and social choice (prospect theory in the brain)

Note: the earlier critique.md and claims.jsonl were missing on disk when this run started; both were written fresh now. No evidence_d.jsonl existed. APIs (OpenAlex, Semantic Scholar) were rate limited; checks used Europe PMC abstracts.

## Corrections and checks made
1. Tom et al. 2007 (a03, b22): abstract re-read in Europe PMC (PMID 17255512). Confirmed in words: striatum/midbrain targets rise with gains, fall with losses, neural loss aversion predicts behavioural loss aversion in ventral striatum and prefrontal cortex. N=16 is still from a snippet and the paper's own numbers are unopened. Keep N=16 as "unverified".
2. Brown et al. 2024 (a10, b01): published abstract says mean 1.955, interval [1.820, 2.105], 607 estimates, 150 articles. a10 and b01 write [1.82, 2.11] / [1.824, 2.104]. Same within rounding; use the abstract values. The bias-corrected 1.74 in b03 stays secondary.
3. De Martino 2010 (a04): abstract confirms two lesion patients and a dramatic reduction in loss aversion. Lambda 0.76 (S.M.) is from the opened full text, not re-checked here.
4. Sokol-Hessner 2009 (a05, a21): abstract confirms perspective-taking reduced behavioural loss aversion and arousal to losses. Figures (lambda 1.40, 26 of 30) not re-checked.
5. Ruggeri 2020 sample size conflicts: a09 says n=4,098, b09 says N=4,099. Use "about 4,100". a09 is marked opened:false and b09 opened:true; trust b09 for the 94% and 12 of 13 figures. A 2025 territorial replication (Europe PMC) reports its own reflection-effect failure, consistent with b10.
6. Tarabeih 2026 numbers (a17, b04, a25, b08) agree with each other across four lines (1.26 [1.06, 1.46], k=28, Egger p=.58). These all come from one paper, so they count as ONE source. I could not find an independent copy to recheck.
7. Not rechecked (rate limits): Payne 87.2%, Jia lambda 1.48/6.32/2.33, Ross prompting results, Wang MAE/R2 values.

## Contradictions between sources
- Human lambda: 1.96 (Brown), 1.31 (Walasek), 1.07 (Yechiam and Zeif). Gap is design (symmetric vs losses smaller than gains) and coding choices. Not settled.
- Amygdala: De Martino found it necessary; Tom found none. Loss range (De Martino about twice Tom's) and positive-EV gambles are candidate reasons. Even the two lesion patients had different matched-control lambdas (1.52 vs another value).
- Reasoning vs framing: Ge et al. say reasoning models ignore framing; Payne finds framing in o3 and Claude with thinking. Scenario and format differ (K12 left contested).
- Ross 2024 says LLMs are less loss averse than people; Jia 2024 gives Claude 6.32, above the human 3.47 in the same paper. Per-model, per-design variation is huge (0.01 to 6.3).
- Evidence line a12 gives ChatGPT weighting 1.18 "above 1 underweights rare events"; check sign convention before use (Tarabeih uses 0.81).

## Weak spots
- Founding papers a01, a02, a03 were not opened as full text; their numbers come via later papers.
- Almost all LLM studies are described gambles, one-shot, small model lists; many are 2024 models. Frontier 2026 models are barely covered.
- Claims on LLM lambda lean on one meta-analysis (Tarabeih 2026, 11 studies); publication bias test has low power.
- c19, c20, c21 were only seen in snippets or citations (Hartley 2025, benchmark arXiv 2611.16318). Treated as unopened.
- c14 (Du 2025: 18.7% and 24.3% drops) is a self-reported training claim, no independent check.
- Social choice side (ultimatum, dictator) is thin on loss-framed social games and on LLMs in loss domain.
- Link to our schema is background only: no claim tests a scaffold effect on risk behaviour directly, except trader-perspective prompt (human) and framing (LLM).

## GAPS
1. Does a scaffold step (portfolio/outside view, neutral restatement of frame) reduce framing flips and lambda in an LLM agent at equal tokens, as the trader instruction does in humans?
2. What are the actual per-participant numbers in Tom et al. 2007 (N, lambda mean, neural-behaviour correlation) from the full text?
3. Which human lambda should be the benchmark for agents: 1.96, 1.31 or 1.07? Which design (symmetric or loss-smaller) fits our use cases?
4. Do 2025-2026 frontier and reasoning models (with thinking on and off) show the same framing and lambda patterns on Ruggeri-style items, not just 2024 models?
5. Does the description-experience gap hold for agents that learn from tool outputs or sampled results (the case our agent faces), and does sampling remove rare-event overweighting?
6. Is LLM loss aversion mimicry of described human behaviour (Yechiam and Tarabeih)? Can an irrelevant-context guard remove it?
7. Does the reflection effect (weakest in humans) appear in LLMs, and does it vary by scenario domain (career vs military vs sports)?
8. Which steering method (instruction, persona, few-shot, fine-tuning) is cheapest and most stable for risk attitude at equal tokens, and does it survive paraphrase?
9. How do LLMs behave in loss-framed social games (ultimatum, dictator, trust in loss domain), given mixed human findings?
10. Is amygdala-like loss braking a useful design analogy (a caution check on possible large losses), and is there any LLM test of a "caution gate"?

## Gap search results
Evidence is in evidence_d.jsonl (d01-d19). Full texts opened via arXiv PDFs, ACL Anthology and Europe PMC. WebSearch budget ran out after one call; arXiv and Crossref API calls were rate limited later. Publisher pages (Science, ScienceDirect) were not accessible.

1. Scaffold step lowering frame effects at equal tokens: PARTLY CLOSED for advice tasks (d02, d03). Probability canonicalization (both complementary outcomes in one sentence) cut matched-repeat category change from 34.20% to 6.68% (noise floor 7.12%); an instruction-only frame-robust prompt cut it only to 22.83%. Tested on 3 models, 32 scenarios; token cost not measured; not tested on gamble choices or lambda. Information cards (d05) shrink the gap but rarely below 10 points. Still open: effect on lambda and a portfolio/outside-view step.
2. Tom 2007 per-participant numbers: STAYS OPEN (d01). Paper paywalled, copies unreachable. Only N=16 (9F, 7M), 256 gambles, and the lambda definition are confirmed. Memory values (median lambda about 1.93, r about 0.85) are not verified; do not cite.
3. Which human lambda to use: CLOSED in principle (d11). The three values come from different inclusion rules; symmetric designs give about 1.07, eclectic 150-study pool 1.96, smaller-loss designs about 2.3. For fair agent tests use symmetric design (about 1.1); use higher only when real losses are small against gains. Original human papers were not reopened (403).
4. 2025-2026 frontier and reasoning models: PARTLY CLOSED, and the picture is contested (d02, d04, d06, d07, d09). Ge et al. (20 models, 360 humans): reasoning models near EV rational, frame insensitive. Zhang et al.: GPT-5 changes category in 33.4% of groups, Claude Sonnet 4.6 22.8%. Payne: o3 and Claude thinking show framing, no thinking cluster. Fitted gamma 0.81 for GPT-5.1, DeepSeek-R1 and Qwen3-Thinking alike. Likely difference: forced-choice gambles versus advice with an 'uncertain' option. No larger Claude model with thinking toggled on Ruggeri items found.
5. Description-experience gap in agents: PARTLY CLOSED (d06, d08). Conversational models show a large description-history gap, reasoning models a small one. In 100-trial feedback tasks (GPT-4o mini, Gemini 1.5 Flash) rare events are underweighted but via strong one-trial recency, not the human pattern. Tool-output learning with real agents and sampling to remove overweighting are untested.
6. Mimicry and irrelevant-context guard: PARTLY CLOSED (d12, d10). Lambda follows the literature given in the prompt (1.0-1.1 under weak-loss-aversion text, near baselines 1.05 and 1.09), second-hand from a coauthored study. Stripping the scenario to symbols removed framing entirely in two models (100% indifference). No direct test of an irrelevant-context guard.
7. Reflection effect in LLMs by domain: CLOSED for 5 models (d09). Career reverses (87.2% safe in loss frame), championship follows prospect theory (85.6% risk seeking), merger near null, military largest. Single-author scenario set.
8. Cheapest stable steering: PARTLY CLOSED (d14, d15, d16). Post-training most stable; prompting qualitative; in-context learning unstable; steering vectors need weights; wording alone moves choices 4.3% vs 68.8% across 82 models. Equal-token comparison and paraphrase survival of persona or instruction steering remain untested for frontier closed models. For our scaffold-only agent the best candidate is a computed rule or canonical restatement (d03).
9. Loss-framed social games: STAYS OPEN (d17, d18, d19). Only gain-domain dictator and ultimatum work found; fairness defaults strong and system-prompt dependent; ToM reasoning improves alignment. No take-from-other or loss-domain test; two listing-only leads (2601.15312, 2511.12319) not opened.
10. Amygdala-like caution gate: STAYS OPEN. No LLM test of a caution check on large possible losses found. RARG (c14) is a self-reported training claim.

New cautions: Ge et al. appendix intervals for GPT-5.1 look misreported (d07); several 2026 papers have only v1 and no replication; paper authors for d08, d17, d18 not confirmed from text. Consider claims K17 to K21 added.
