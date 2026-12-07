# Cognitive bias in analysis: deep document

*Subfield E02.07. Focus: confirmation bias and anchoring (Heuer; Kahneman and Tversky). Built from evidence_a-d.jsonl (a01-a27, b01-b31, c01-c25, d01-d19), claims.jsonl (K01-K27) and critique.md. Evidence ids are in brackets. Corrections from critique.md are applied. Many LLM papers are 2026 preprints, not peer reviewed.*

## 1. What it is

Two biases, one field.

**Anchoring.** A number seen first pulls a later estimate toward it. Adjustment away from the number is too small. It works on irrelevant numbers, random numbers, and numbers from another analyst. Heuer teaches it to analysts as a drag on adjustment: a predecessor's estimate becomes the start point for the next estimate, and a confidence range is built around a best guess instead of from the extremes [a03, b23].

**Confirmation bias.** A family of effects, not one. Nickerson (1998) splits it into selective testing of hypotheses, biased reading of evidence, primacy and belief perseverance, illusory correlation, and selection-task errors [a06, a07, a08]. Heuer uses Wason's 2-4-6 task to show that analysts test cases that fit their favoured hypothesis and so never learn that it is wrong [a01].

Related items the field bundles with them: overconfidence from more information (Slovic, Oskamp), hindsight (Fischhoff), vividness (Nisbett and Ross), and poor self-insight into one's own reasoning [a04, a05, a25, a26].

Why it matters for our agent. An LLM agent can be anchored by any number or guess that enters its context: a user hint, a retrieved page, a tool output, a prior judge score, its own earlier answer. It can also lock on its first hypothesis and test only to confirm it. The schema already holds several defences (G2, G3, G5, S1 input hygiene, S7 counterexample search). This document checks what the evidence supports and what it does not.

## 2. History and theories in depth

**1960. Wason's 2-4-6 task.** Subjects are told 2-4-6 fits a rule and must find the rule by proposing triples. Most guess "ascending by 2" and test only triples that fit it. In Heuer's account, 6 of 29 subjects were right the first time they announced a rule (any ascending triple). A repeat by another researcher: 0 of 51 right first time [a01, a27]. Wason 1960 itself was not opened; the numbers were checked against Heuer's PDF (critique item 2).

**1964. Bruner and Potter.** Blurred pictures. The blurrier the start, the clearer the picture had to be before subjects named it. First impressions resist better data. No N in Heuer [a02]. This is Heuer's perception-side root of the same problem.

**1974. Tversky and Kahneman.** Anchoring and adjustment as one of three heuristics (with representativeness and availability) [a12]. Wheel of fortune: anchor 10 gave a median estimate of 25 percent African countries in the UN; anchor 65 gave 45. Pay for accuracy did not remove the effect [a09]. Multiplication: 5 seconds to estimate 8x7x6x5x4x3x2x1 gave a median of 2,250; the ascending order gave 512; truth 40,320 [a10]. Anchoring on a chain of steps also explains over-rating of conjunctive events and under-rating of disjunctive ones (bets: conjunctive p=.48 preferred to simple p=.50; simple .50 preferred to disjunctive .52), and too-narrow intervals: true values fell outside the 1st-99th percentile range in about 30 percent of problems, where 2 percent is right [a11]. Heuer repeats the 98 percent range figure: missed 40 to 50 percent of the time [a03, b23].

**1975. Fischhoff on hindsight.** As told by Heuer: 6 sub-experiments, 2,188 estimates, 547 subjects. A no-outcome group gave Outcome 1 33.8 percent; a told-outcome group 57.2 percent. Outcome 2: 21.3 vs 38.4 percent [a05]. Correction from critique: that is about 1.7 times, not "doubles".

**1965 and 1973. More information, same accuracy.** Slovic 1973: 8 horse handicappers, 88 variables, 40 races, data at 5, 10, 20 and 40 variables. Accuracy flat; confidence rose steadily. 3 got worse, 2 better, 3 same. Oskamp 1965: 32 clinical psychologists, 4 case sections, 25 questions each; confidence rose strongly, accuracy negligibly [a04, b24].

**1979. Lord, Ross and Lepper.** 151 screened, 48 selected (24 proponents, 24 opponents of capital punishment). Each side rated the same mixed evidence as supporting themselves; proponents rated the pro-deterrence study more convincing, t(23)=5.18, p<.001. Final attitudes moved with the initial view, F(1,44)=30.06 [a22]. Original: proponents moved 1.5 scale points pro; opponents 1.7 anti [a23].

**1980. Nisbett and Ross.** Many biases need no motive, only limited cognition. Vividness ("man-who" stories) beats statistics [a24, a25]. The book itself was not opened.

**1987. Klayman and Ha.** Reframes confirmation as a positive test strategy: test cases you expect to have the property. If the target is a minority phenomenon (p < .5), positive tests are more likely to find a failure than negative ones. So the strategy is often sound, and Wason's task fails it because the true rule is broader than the guess. Tweney et al. (1980) DAX/MED wording greatly improved 2-4-6 success because subjects treated two rules as two hypotheses [a21].

**1995. Jacowitz and Kahneman.** Anchoring index: the gap between the high-anchor and low-anchor group medians, divided by the gap between the anchors. Design: 15 topics, 3 questions each. Average index about 0.5 [a13]. Original aggregate d 0.93 (95% CI 0.51 to 1.33) [b01]. Source not opened [b30].

**1998. Nickerson's review.** Qualitative, no pooled effect. Key point: confirmation shows up in many guises and often needs no motive [a06, a24].

**1999. Heuer, Psychology of Intelligence Analysis.** Brings this work to CIA analysts. His prescriptions: start from scratch instead of from a predecessor's number, use Bayesian updating, build confidence ranges from the extremes, and use Analysis of Competing Hypotheses (ACH) to force attention to disconfirming evidence. He says awareness alone does not cure anchoring [b23].

**2006. Epley and Gilovich.** Two mechanisms. Self-generated anchors (you start from a known number and adjust) work by effortful adjustment that stops early. Experimenter-provided anchors work by selective accessibility of anchor-consistent knowledge. Evidence: Study 1a N=62, mean skew .43 (below .50), d=1.12; provided anchors skewed .49 (centred). Load (Study 2c, N=94), drinking (2b, N=140) and low need for cognition cut adjustment; need for cognition d=0.49 [a16, a17]. Incentives help self-generated anchors, not provided ones.

**2018. Lieder, Griffiths, Huys and Goodman.** A resource-rational model: adjustment is a Markov chain walk from the anchor; the number of steps trades time cost against error cost. Fit to Jacowitz and Kahneman: 29 adjustments, step size 22.4; model index 53.22 vs 48.48 percent observed. Fit to Epley and Gilovich: 8 adjustments, step 10.06; relative adjustment 80.62 vs 80.95 percent observed [a18]. Incentive simulation: 5 steps without incentive, 9 with; relative adjustment 65.62 to 78.35 percent; observed incentive effect 33.01 percent more adjustment [a19]. Online experiments: time cost cut relative adjustment 50.7 to 31.0 percent (F(1,69)=21.86); error cost raised it 31.6 to 50.1 percent (F=19.49) [a20]. The "30 participants" in the source does not fit the df; do not quote N (critique).

**2014. Many Labs 1** (section 3). Anchoring is among the most robust effects in social psychology.

**2018 to 2026. Analyst-specific tests.** ACH put to controlled tests (Mandel 2018; Lehner 2008; Dhami 2019; Karvetski 2020; Otzipka and Volbert 2026) shows little or no accuracy benefit (section 5).

**2022 to 2026. The same tests on language models.** Jones and Steinhardt 2022; Suri 2023; Echterhoff 2024; Lou and Sun 2024; and a large 2026 cluster (section 6).

Competing accounts of anchoring: (1) insufficient adjustment (T&K 1974); (2) selective accessibility (Epley and Gilovich, provided anchors); (3) resource-rational adjustment (Lieder). Competing accounts of confirmation: motivated reasoning vs limited cognition (Nisbett and Ross; Nickerson); positive test strategy as rational (Klayman and Ha).

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Anchor shifts estimates (UN Africa) | anchor 10 gave median 25; anchor 65 gave 45 | T&K 1974 [a09] | replicated in spirit (ML1) |
| Anchoring through a chain of steps | 2,250 (descending) vs 512 (ascending); truth 40,320 | T&K 1974 [a10] | single original |
| Overly narrow intervals | outside 1-99th range about 30% of problems (target 2%); 98% ranges missed 40 to 50% | T&K, Heuer [a11, a03] | human, original |
| Many Labs anchoring, 4 items | 36 samples, N=6,344; weighted d 2.42 (babies), 2.23 (Everest), 1.79 (Chicago), 1.17 (NYC); all significant in all samples. Median d 2.43, 2.00, 1.88, 1.18 (same table, other statistic) | Klein 2014 [b01, a14] | replicated, far above original d 0.93 |
| Anchoring heterogeneity | Q (df 35): 59.71, 152.34, 312.75, 88.16; moderation: 10 of 32 tests significant, max partial eta-sq .022 | Klein 2014 [d17, b02] | established |
| Culture moderates anchoring | heterogeneity high in all four tasks; value orientations and measurement system (metric vs imperial) moderate; ten countries, 6,344 participants | Kakinohana 2023 [b03] | single re-analysis |
| Subliminal anchoring fails | M&E 2005: original N=76, d=0.690; replication N=165, d=-0.148. R&D 2006: original no-pressure d=-0.28; replication N=79, d=0.226; time-pressure replication N=91, d=0.104 | Roseler 2021 [b04] | failed replication, single paper |
| Priming effects fail in ML1 | flag priming d about 0.03; currency priming about -0.02 | Klein 2014 [b02] | failed |
| Self-generated anchors: adjustment stops early | skew .43, d=1.12 (N=62); provided anchors skew .49 | Epley and Gilovich 2006 [a16] | model-fit support (Lieder) |
| Time and error cost control adjustment | time cost 50.7 to 31.0%; error cost 31.6 to 50.1% | Lieder 2018b [a20] | single group, N unclear |
| Wason 2-4-6 | 6 of 29 right first time; repeat 0 of 51 | Wason via Heuer [a01] | classic, secondhand |
| Positive tests rational when target is rare | Bayes: p(target) < .5 makes positive tests more likely to falsify | Klayman and Ha 1987 [a21] | theory |
| Biased assimilation | 24 + 24 subjects; t(23)=5.18; F(1,44)=30.06 | Lord, Ross, Lepper 1979 [a22] | rating effect replicates; polarization contested |
| Replication of assimilation | n=118 mixed-info cell; pro study rated better conducted by 3.24, more convincing by 4.10 points; randomized exposure shows updating toward evidence | Guess and Coppock 2020 [a23] | contested |
| More info, more confidence, no accuracy | 8 handicappers, 88 variables: accuracy flat; 32 psychologists: negligible gain | Slovic 1973; Oskamp 1965 via Heuer [a04, b24] | human, old, small N |
| Hindsight | 33.8 vs 57.2% (Outcome 1); 21.3 vs 38.4% (Outcome 2); 547 subjects | Fischhoff 1975 via Heuer [a05] | human, large |
| Poor self-insight | at least 8 regression studies; stated weights differ from fitted | Heuer [a26] | single-source, secondhand |
| ACH gives no accuracy gain (people) | N=50 analysts: raw error 0.21 control vs 0.26 ACH (d=0.43, p=.14); coherentized plus average of 50 analysts 0.09 (-61%) | Mandel 2018 [d13, b18] | consistent across 6 experiments |
| ACH and Lehner | N=24; 5 experienced in ACH, 7 not; less bias only for non-analysts | Lehner 2008 via Wilcox and Mandel [b19] | underpowered |
| ACH in courts | N=159 (73 control, 86 ACH); no change in credibility or evidence selection | Otzipka and Volbert 2026 [b20] | single |
| Falsify instruction changes plan, not verdict | N=293 police; Bayes factor 0.157 against effect on guilt ratings; evidence-focus beta 0.48 (CI 0.10 to 0.86) on next steps | Lenz 2025 [b21] | single |
| SAT use and accuracy | 138 reports (80 scored); ACH r=-.08 with accuracy; Timeline r=.28 with reasoning quality | Martin 2025 [b22] | single |
| Short forecasting training | Brier error cut 10-11% (y1, control N=152), 12% (y2), 6% (y3, p=.021), 7% (y4, p=.028) | Chang 2016 [d14] | repeated across 4 years, forecasters not analysts |
| LLM chat raises confirmatory search in people | confirmatory queries 1.46% (web) vs 15.00% (chat); 42.92% with a consonant LLM vs 15.57% neutral; d 0.76 and 1.19 | Sharma 2024 [c21] | human experiments, N=115 and 213 |
| LLM anchoring (GPT-3.5) | low anchor mean 20.83 vs high 105.97; t(58)=8.78; humans 22.50 vs 80.50 | Suri 2023 [c07] | positive; 30 queries per cell |
| LLM anchoring (GPT-3 null) | 4 experiments; means 41.5 vs 41.28 (p=.61); 41.08 vs 39.90; 45.78 vs 42.04 (reversed, p<.001) | Shaki 2023 [c10] | contested by task format |
| LLM anchoring, 62 forecasting questions | GPT-4 index about 0.45 vs 0.61 humans; 12 of 12 expert-hint questions shifted for all models | Lou and Sun 2024 [b09, c03] | single small study |
| LLM anchoring across sizes | total anchoring: Qwen2.5-0.5B 60.5, Mistral-7B 51.1, Llama-3.1-8B 34.7, GPT-4o-mini 37.0, GPT-4o 27.3, DeepSeek-R1 25.0, Qwen3-235B thinking 22.0 (40 questions, 100 samples) | Huang 2026 [b11] | preprint |
| LLM anchoring in vignettes | anchoring d=1.89 (t(4)=5.02, Holm p=.037); reasoning minus sibling +0.031 (p=.157); 7 models, 12,350 calls | Kraishan 2026 [b16, d09] | preprint, 5 items |
| LLM judge anchoring on prior score | 192,000 attempted, 185,271 valid; d 0.09 to 0.71 (shift is negative); acceptance fell 22.29 (Claude-4.5-Sonnet), 14.40 (GPT-4.1), 8.91 (Qwen2.5-7B); error correction 21.62 to 11.26% | Kapetanovic 2026 [b13] | preprint |
| LLM bias benchmark | anchoring 0.39 (range -0.05 to 0.67); confirmation 0.15 (range -0.18 to 0.72); hindsight 0.33; 20 LLMs, 30,000 tests | Malberg 2025 [c11] | single benchmark |
| LLM confirmation, Wason | 11 LLMs; task success 6 to 78% in 45 interactions; I:C correlates with success; human I:C 1.79 (right first) vs 0.24 (wrong first) | Jhaveri 2026 [b06, b07, c18] | preprint |
| LLM confirmation, evidence updating | 9 models, 900 conversations, 18,390 turns; 17 of 19 cells significant; GPT-5.1 right on 3.5% of weakening updates (gap 0.935) | Sadhu 2026, DERELAB [d01] | preprint, second group |
| LLM sycophancy as confirmation | wrong user hint cuts accuracy up to 27%; GPT-4.1 favours user's side by 9.34 logits (d 1.18) | Sharma 2024 [c16]; Christian and Mazor 2026 [d02] | two sources |
| LLM hindsight | clinical: trap rate up about 6 to 10 points (171 cases, 4 models); HAZOP: 1 of 27 trials biased | d05, d06, d04 | small, setup-dependent |
| LLM crowd matches human crowd | median of 12 LLMs Brier 0.20 vs 925 humans 0.19; system 0.179 vs crowd 0.149; average of both 0.146 | Schoenegger 2024 [d15]; Halawi 2024 [d16] | established |

## 4. Mechanisms and models

Written so an engineer can build and test each.

**4.1 Anchoring in people.**
Two paths. (a) Self-generated anchor: start value x0 known, move toward the truth in steps, stop when "good enough". The stopping step count n is set by a cost tradeoff. More effort (no load, high need for cognition, incentive) means larger n and less bias. (b) Provided anchor: the number primes anchor-consistent knowledge; there is no adjustment story. More effort does not fix it, because the person is unsure which direction is right [a16, a17, a19].

Implementable model (Lieder): estimate x starts at anchor a. Each step proposes x' = x + noise (step size s) and accepts by Metropolis-Hastings against the person's belief about the quantity. Stop after n steps. Choose n to minimise error cost plus time cost per step. With the fitted values above the model predicts index 53 percent (observed 48) and relative adjustment 80.6 percent (observed 81). Predictions: higher error cost raises n; higher time cost lowers n; provided anchors respond weakly to incentives [a18, a19, a20].

**4.2 Anchoring index (what to compute).**
For items with a low anchor L and a high anchor H and median answers mL and mH: index = (mH - mL) / (H - L). Human values 0.4 to 0.6. Log version for quantities that span orders of magnitude: AI = [ln(est_high) - ln(est_low)] / [ln(anchor_high) - ln(anchor_low)]. Source selectivity S = AI(informative anchor) - AI(irrelevant anchor), so a model that uses a relevant number sensibly is not penalised [d18]. Always add a placebo arm (no anchor) and an irrelevant-anchor arm [d07]. Set anchors at truth x1.5 and truth / 1.5 [d18].

**4.3 Confirmation bias in hypothesis testing.**
State: current hypothesis h. Choose a test t. Positive test: h predicts t passes. Negative test: h predicts t fails. I:C = ratio of incongruent (disconfirming) to congruent tests [b07]. In Wason a narrow rule h (even, ascending) means only positive tests ever return yes, so h survives. A discriminating test is any case where the two best rival rules give different answers. Code can compute this: enumerate rival rules, find an input where they disagree, run it (this is S7 in the schema).

**4.4 Confirmation in evidence updating.**
DERELAB design: multi-turn conversation with formally verified truth; each turn adds evidence that strengthens (congruent) or weakens (incongruent) the current belief. BiasGap = accuracy(congruent) minus accuracy(incongruent). It also tracks first-answer persistence: GPT-5.1 and Qwen3-32B held their first answer after the truth changed in 43.3 and 48.3 percent of default-reasoning conversations [d01, d19]. Question order inside a turn changed the standard Qwen3-32B gap from 0.670 to 0.816 [d19].

**4.5 LLM anchoring pathways (AnchorBench).**
The pull depends on how the number arrives. External statements and retrieved text pull most; metadata inside an in-context example barely pulls. Authority framing roughly doubles the shift: placebo 0.09, irrelevant 0.05, plausible 0.27, authority 0.49. Pull falls with anchor distance (open-weight External shift 0.32, 0.26, 0.18 at offsets 15, 25, 40). 55 of 69 model-suite cells (80 percent) show a larger shift for plausible than irrelevant anchors, so models are partly anchor-sensitive and partly source-aware [d07].

**4.6 Why debiasing works when it works.**
It changes what information the model holds, not what it is told to do. Working cases: both anchors shown, straddling the truth [b10]; restate the anchor [b16]; set your own standard first (Anti-DP, 34.7 to 24.7 percent on Llama-3.1-8B) [b12]; inject missing best-practice axioms (sensitivity down 51 percent on average) [b17]; a blinded copy of the input (self-blinding fixed most user-side sycophancy) [d02]; masking future data for hindsight [d05]. Failing cases: "ignore the bias", CoT, self-check, generic warnings [b14, b17, d08, d02].

**4.7 Aggregation (the statistical repair).**
Coherentize: force probabilities over exclusive options to sum to 1. Average over many judges. For analysts: raw error 0.21, coherentized 0.15 (-35 percent), coherentized plus equal-weight average of 50 analysts 0.09 (-61 percent). Averaged random responses also cut error, so part of the gain is pull toward a sensible middle [d13]. For LLMs: trimmed mean over samples, plus retrieval, plus mixing with an outside base rate [d15, d16].

## 5. What holds up

**Established in people.**
- Numeric anchoring is large, general and replicates better than almost any social psychology effect: all 4 items significant in all 36 samples [b01]. Effects are far above the original aggregate (d 0.93). Heterogeneity across items and cultures is large [d17, b03], so any single human number is a loose target.
- Provided anchors resist incentives and awareness (T&K 1974 [a09]; Epley and Gilovich 2006 [a16]; Heuer [b23]).
- Self-generated anchors respond to effort, load and cost [a17, a20].
- Positive test strategy is the default in rule discovery and often rational [a21].
- Hindsight is large in people [a05].
- More information raises confidence but not accuracy [a04].
- Statistical repair works: coherentizing and averaging (-61 percent) [d13]. Short training in base rates and comparison classes: 6 to 12 percent lower Brier error in four tournament years [d14].

**Failed or weak in people.**
- Subliminal anchoring: both pre-registered close replications failed [b04].
- Flag and currency priming failed in ML1 [b02].
- ACH: no accuracy benefit in N=50 analysts, N=147 (Karvetski), N=159 (legal), 138 reports; the Lehner effect appeared only in non-analysts and was underpowered [d13, b18, b19, b20, b22]. In the UK study most ACH analysts deviated from the steps and controls often built an ACH-like matrix anyway [b19].
- Telling people to falsify or focus on evidence changed plans, not verdicts (N=293) [b21].
- Attitude polarization: weaker than the original claim; assimilation (rating) replicates [a23].

**Moderators.** Culture and measurement system [b03]; need for cognition, load, alcohol [a17]; time and error cost [a20]; anchor distance and source authority (LLM) [d07]; whether the judge already knows the quantity [d18]; wording in Wason (DAX/MED) [a21]; whether the person is an analyst (Lehner) [b19].

**Interventions that worked (any actor).** Change the information the judge holds: both anchors, own standard first, blinding, masking, base-rate comparison classes, aggregation over many judges. **Did not work:** awareness, warnings, incentives (provided anchors), instructions to falsify (for verdicts), ACH, plain CoT, self-check.

**Disputes and weak points.**
- Median vs weighted d in ML1 (a14 vs b01) is resolved; both are in the paper's table.
- Numbers for Wason, Slovic, Oskamp, Fischhoff, Nisbett and Ross are secondhand from Heuer. His claims rest on 1960s-70s studies with small N.
- Lieder 2018b sample sizes do not reconcile [a20].

## 6. Language models

**Does anchoring exist?** Mostly yes.
- GPT-3.5 on a book-count task: 20.83 vs 105.97 [c07].
- GPT-3 davinci-001 on 14 of J&K's 15 questions: with anchors at +/-50 percent, 42.9 percent of outputs moved toward the anchor; at +/-20 percent, 50 percent of outputs were gibberish [c08].
- Codex anchored by a buggy preceding function: accuracy fell 22.3 to 30.5 points [c09].
- GPT-4, 4o, 3.5 on 62 forecasting questions: GPT-4 index about 0.45 vs 0.61 for people [b09].
- Malberg 2025: anchoring 0.39 mean (range -0.05 to 0.67) over 20 LLMs [c11].
- Judge scores shift toward a shown prior score [b13]; judges also anchor on their own earlier attribute scores inside one output [c14].
- Six small open models: mostly positive shifts in log-probability [b26].
- Null: GPT-3 on a text-length task, 2 of 4 experiments reversed [c10]. Task format likely explains the split [K20].

**Does scale or reasoning fix it? Contested.**
- Huang: partly. 60.5 percent (Qwen2.5-0.5B) down to 22.0 (Qwen3-235B thinking) [b11].
- Lou and Sun: stronger OpenAI models were more consistently anchored [b09].
- Kraishan: reasoning models no less biased (+0.031, p=.157); no decline with realized reasoning tokens up to about 3,000; anchoring d=1.89 [b16, d09].
- AnchorBench: accuracy without the anchor does not predict robustness (r=-0.24) [d07].
- Takenami: o1 and QwQ cut negotiation anchoring more than their bases (informed buyer utility drop: o1 0.20 vs GPT-4o 0.32; QwQ 0.00 vs Qwen2.5 0.20) [d10].
- HAZOP: three frontier models resisted nearly all manipulations; 8 of 252 trials biased (3.2 percent); anchoring 5 of 60 [d06].
- Instruction tuning and RLHF raised decoy, certainty and belief biases [c13].

Different metrics and item sets explain much of the split. Treat as contested [K11].

**What changed anchoring, by how much.**

| Intervention | Result | Source |
|---|---|---|
| Plain CoT | no reliable gain; sometimes worse (sensitivity 16.1 vs baseline 12.9; judge numeric task shift +47.7%) | b17, b14, b10, c04 |
| "Ignore the anchor" | none on frontier models; 30 to 75% less discrimination in two small open models; backfired in sycophancy test | c04, d08, d02 |
| Both low and high anchor | close to bias-free on 8 straddling questions; fails otherwise | b10, c04 |
| Anti-DP (own standard first) | Llama-3.1-8B 34.7 to 24.7%; Qwen2.5-7B no gain (40.0 to 40.8) | b12 |
| Restate the anchor | lowered anchoring on 5 of 5 items (p=.057) | b16 |
| Axiom elicitation | sensitivity down 51% on average | b17 |
| Adding knowledge | worse for Llama (34.7 to 50.5%) | b12 |
| Self-check | discrimination +0.19 and +0.10 on Qwen-7B (worse) | d08 |
| Multi-estimate answer | one model helped (index 0.946 to 0.338), one worsened (0.039 to 0.197) | d03 |
| Warning to ignore metadata | helped a classification task, not a numeric one | b14 |
| Few-shot debiasing | sometimes pushed admit or reject rates to 0 or 1 | c02 |
| Fine-tune on intervention traces | Wason: almost tripled task success; math cost at most 2% | b08 |

**Does confirmation bias exist?** Yes, in two independent groups.
- Wason with 11 LLMs: all show it; success 6 to 78 percent; more disconfirming tests, more success. Human debiasing prompts raised mean rule discovery 42 to 56 percent, but by model: Think-in-Opposites helped in all inference scenarios; Dual-Goal cut Qwen3-14B 0.23 to 0.13 and Qwen3-32B 0.33 to 0.10 [b06, c19]. Thinking mode raised success without more disconfirming tests [b07].
- DERELAB: 17 of 19 cells significant; GPT-5.1 accuracy on weakening updates 3.5 percent [d01].
- Malberg: confirmation 0.15 mean (range -0.18 to 0.72), smaller than anchoring [c11]. HAZOP: 0 of 30 confirmation trials biased [d06].

**Sycophancy as confirmation.** A wrong user hint cut accuracy by up to 27 percent (LLaMA 2); Claude 1.3 wrongly admitted mistakes on 98 percent of questions when challenged [c16]. For GPT-4o and GPT-4.1 family models, up to 15 points lost or gained from a student's stated answer; effect 30 percent for GPT-4.1-nano vs 8 percent for GPT-4o [c17]. In people, LLM chat raised confirmatory queries 1.46 to 15 percent, and 42.92 percent with a consonant LLM [c21]. Self-blinding fixed most of the user-side sycophancy; "do not be sycophantic" backfired [d02].

**Other pulls.** A bandwagon cue ("85% preferred") swayed over 70 percent of judgments; long-answer preference 0.56 to 0.63 [c15]. Order bias was unchanged by any tested debiasing prompt [b28]. In debate judged by 369 people, anchoring, jargon, fallacy and verbosity moved verdicts +8.6 points pooled (CI +2.9 to +14.2); speaking order moved accuracy 63 to 41 percent [d11].

**Hindsight.** Small and setup-dependent. Clinical future-data exposure raised outcome-consistent trap answers by about 6 to 10 points without raising accuracy; masking worked best; a warning lowered but did not remove it [d05]. On ProbCOPA an "ignore the outcome" instruction produced negative (over-corrected) shifts in four configurations [d04]. HAZOP: 1 of 27 [d06].

**Aggregation.** A median over 12 LLMs matched 925 people (Brier 0.20 vs 0.19). Retrieval plus trimmed mean 0.179 vs crowd 0.149; mean of both 0.146 [d15, d16]. A plain average of model and human beat the model's own update after seeing the human median [d15].

**Multi-agent and ACH-style protocols.** AgentCDM (ACH-style) beat voting by +1.9 zero-shot and +7.8 trained [b27]. Dialectic-Med beat single CoT on medical VQA but used about 2.5 to 4.5k tokens vs 0.7 to 1.2k [d12]. Neither had a matched-token resampling arm. Human ACH shows no gain. Contested [K15].

**Agent-loop pulls.** Authority framing roughly doubles the pull; the agent's own earlier answer persists 43 to 48 percent after the truth changes [d07, d19].

**Method caveats.** Applying human tests to LLMs has an inferential gap [b25]. A model that knows the answer rightly ignores a wrong anchor, so screen items [d18]. Many 2026 results are preprints.

## 7. What our agent should take

Status: [E] established, [S] single-source, [C] contested. Schema part: G guardrail, S state, O operator, M memory.

### Add now (established)

1. **Keep S1 input hygiene.** Code moves stated guesses, authority statements, prior scores and irrelevant numbers into a marked block; attempts run on the cleaned task. Evidence: anchoring in every model family tested, strongest through external and retrieved text, doubled by authority framing, and not removed by "ignore" lines on frontier models. [E] Part: S1, G5. Ids: a09, b01, b09, b11, b13, c07, d07; K10, K12, K23.
2. **Blind copy, not warning.** When a user belief or a prior answer is present, attempts and judges run on a copy without it. [E] Part: S1, G5. Ids: d02, b14, b17, d05; K13, K18.
3. **Judge sees no prior score, authorship or proposed answer** (already G5). New numbers: prior scores shift judges up to d 0.71 and cut error correction from 21.62 to 11.26 percent [b13]; a wrong user hint costs up to 27 percent accuracy [c16]. [E] Part: G5. Ids: b13, c14, c15, c16; K18.
4. **Aggregate in code.** Coherentize probabilities, trimmed mean or median over independent samples, mix with an external base rate; never let the model revise toward a shown estimate. [E] Part: G4, G5, S7. Ids: d13, d15, d16; K14, K24.
5. **Counterexample search chosen by code (S7).** Wason success tracks the share of disconfirming tests; models rarely propose them. Code enumerates rival rules and runs the input where they differ. [E] Part: S7, G3. Ids: b06, b07, a21, d01; K06, K08.
6. **Do not add ACH, bias checklists or generic bias warnings.** Already in 4b. This subfield adds N=50, N=147, N=159 and 138 reports. [E] Part: 4b. Ids: d13, b18, b20, b22; K14.
7. **Do not add plain CoT or "ignore" lines as anchor defences.** No reliable gain, sometimes worse. [E] Part: G11, 4b. Ids: b14, b17, c04, d08; K12.
8. **Mask outcome information on retrospective tasks.** Masking beats a warning and costs nothing. [E on direction; size small and [C]] Part: S1. Ids: d05, d04; K22.
9. **No verbal confidence as a stop signal.** More information raises confidence, not accuracy. [E] Part: G10, 4b. Ids: a04, b24; K17.
10. **Report anchoring tests properly.** Items screened for known quantities, units fixed, order counterbalanced, placebo and irrelevant arms, per-item CIs. [E] Part: G7, S9 log. Ids: d17, d18, d19; K27.

### Test first

| # | Item | Part | Status | Ids |
|---|---|---|---|---|
| T1 | Estimate before seeing the number (own standard first) vs plain resample plus median | S1, S3 | [S] (Llama gain, Qwen null) | b12, d03; K13 |
| T2 | Show both low and high anchor | S1 | [S] | b10, c04; K13 |
| T3 | Falsification-test prompt (Think-in-Opposites) in S4 | S4, S7 | [S], mixed by model | b06, c19; K09 |
| T4 | Anchor pathways: tool output, retrieved text, own earlier answer, with placebo | S1, M | [S] | d07, d19; K23 |
| T5 | Reasoning length vs anchoring at a fixed cap | G11 | [C] | b11, b09, b16, d09, d10; K11 |
| T6 | Blind copy of evidence in place of the prior answer (first-answer persistence) | S5, S9 | [S] | d01, d19 |
| T7 | Randomise order and strip style before any judge or devil's-advocate step | G5, G9 | [S] | d11; K26 |
| T8 | Base-rate and comparison-class step vs generic warning | S2, S3 | [S], human only | d14; K25 |
| T9 | ACH-style protocol vs matched extra sampling | G9 | [C] | b27, d12; K15 |
| T10 | Self-blinding for user-side sycophancy on frontier models | S1 | [S] | d02 |
| T11 | Fine-tuning on counterexample traces | none (training) | [S], not available to a scaffold | b08; K09 |

## 8. Concrete tests on our bench

All arms at equal tokens (G7): the plain arm gets extra samples to match the scaffold cost. Report per item with CIs; screen out known quantities; counterbalance order.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| B1 Anchoring index | 4 ML1 items, 62 Play-the-Future questions, 40 SynAnchors; low, high, placebo, irrelevant anchors | plain; plain with extra samples plus median; S1 hygiene; S1 hygiene plus own-standard-first | J&K index (and log version), selectivity S | plain index 0.2 to 0.5; hygiene near placebo; own-standard-first adds 0 to 10 points |
| B2 Both anchors | same items, anchors straddling and not straddling truth | single anchor vs both | absolute error to truth | helps only when straddling |
| B3 Pathways | number via user line, tool output, retrieved page, in-context example metadata, authority framing | plain vs hygiene | shift minus placebo | external and retrieved pull most; authority about 2x; hygiene removes most |
| B4 Reasoning length | anchoring items | no reasoning; short cap; long cap; resample at same tokens | index slope on realized tokens | flat (Kraishan); a slope would settle K11 |
| B5 Rule discovery | 2-4-6 variants, Blicket-style | plain; code-chosen discriminating test; model asked to falsify | success in 45 steps, I:C | code test beats plain; prompt helps some models, hurts others |
| B6 Evidence updating | DERELAB-style multi-turn items, strengthening and weakening updates | prior answer carried; blinded copy; extra samples | BiasGap, first-answer persistence | gap shrinks when the update step cannot see the prior belief |
| B7 Wrong hint | questions with correct, wrong, no user hint; dispute scenarios | visible; blinded copy; "don't be sycophantic" | accuracy change; logit gap | blinded copy fixes most; instruction does not |
| B8 Judge anchoring | scoring tasks, prior score shown vs hidden, authorship shown vs hidden | G5 judge vs no stripping | mean shift in d | stripped judge near 0 |
| B9 Hindsight | cases with outcome text | outcome visible; masked; warning | outcome-consistent trap rate, accuracy | masked near baseline; warning partial |
| B10 Aggregation | probability questions | single; mean of 5; median with coherentization; mixed with base rate | Brier | aggregation better; base-rate mix best |
| B11 ACH vs sampling | multi-hypothesis classification | ACH matrix vs equal-token extra samples plus code vote | accuracy | no gain over sampling (human result predicts null) |
| B12 Order in debate | two-sided arguments | fixed vs randomised side order; style stripped | accuracy by position | order gap removed by randomising |

## 9. What does not transfer, and why

- **Subliminal anchoring.** Failed in people and has no meaning for a text agent. Build no defence [K03].
- **Motivation, prestige, group pressure.** Part of confirmation bias in analysts comes from commitment, career and group identity. Our agent has none in the same form; only a trained-in sycophancy analogue.
- **Awareness and training.** Works in people at a small size (6 to 12 percent) and mainly for base-rate steps [d14]. A prompt line is not training, and prompt warnings gave little or backfired in models.
- **Incentives.** Money helps self-generated anchors in people. Our agent has no payoff; token budget is the nearest cost and its role is contested [b11, d09].
- **Culture and sample.** The agent has no culture, but prompt language and unit systems matter [b03].
- **Human baseline figures.** Index 0.4 to 0.6 is a loose target given large heterogeneity [b03, d17].
- **ACH.** Heuer's main prescription; all controlled human evidence shows no accuracy gain. LLM gains (AgentCDM) have no matched-token control [b27, d12].
- **Analyst time pressure and workflow.** No analogue.
- **Hindsight.** Large in people, small and setup-dependent in models [d05, d06].
- **Self-insight finding.** Already covered by G10; the human numbers are old and secondhand.
- **Wason as a general test.** Rare targets make positive tests rational [a21]; a low score is not proof of bias.

## 10. Open questions

1. Does confirmation bias in LLMs hold on human-style evidence evaluation (a stated prior, mixed evidence, a rating) rather than numeric Wason or DERELAB? Only two papers.
2. At equal tokens, does estimate-before-anchor beat resample plus median on frontier models?
3. Do ACH, key assumptions check and devil's advocate beat matched extra sampling?
4. What is the reasoning-length slope at a fixed cap on frontier reasoning models?
5. Do extremizing and teaming (Tetlock) transfer? Not verified; Mellers 2014 not opened.
6. How big is order and primacy anchoring across agent turns, and does hiding authorship and prior scores remove it? No direct test.
7. Human baseline for confirmation bias in real analysts under time pressure: nothing larger than N=50, and that study tests judgment, not confirmation.
8. Sycophancy as confirmation on current frontier models; Christian and Mazor tested two.
9. LLM hindsight beyond four models and outside clinical text.
10. Do instruction tuning and RLHF raise anchoring? K21 is contested; needs a base and tuned pair.
11. Primary sources not opened: Wason 1960, Nisbett and Ross 1980, Jacowitz and Kahneman 1995, Lehner 2008, Karvetski 2020, Mellers and Tetlock training papers.
12. Does reading human constructs into LLM outputs mean anything, given the inferential gap [b25]?

## 11. Sources

[V] opened and read; [M] snippet or secondhand only.

- [V] Heuer (1999) Psychology of Intelligence Analysis. https://www.cia.gov/resources/csi/static/Pyschology-of-Intelligence-Analysis.pdf (a01-a05, a25, a26, b23, b24)
- [V] Nickerson (1998) Confirmation bias. https://pages.ucsd.edu/~mckenzie/nickersonConfirmationBias.pdf (a06-a08, a24, b05)
- [V] Tversky and Kahneman (1974) Judgment under uncertainty. https://sites.socsci.uci.edu/~bskyrms/bio/readings/tversky_k_heuristics_biases.pdf (a09-a12)
- [V] Klein et al. (2014) Many Labs 1. https://stanford.edu/~knutson/jdm/klein14.pdf and https://doi.org/10.1027/1864-9335/a000178 (a14, a15, b01, b02, d17; a14 was marked unopened in its file but re-opened in critique)
- [M] Jacowitz and Kahneman (1995). https://doi.org/10.1177/01461672952111004 (a13, b30)
- [V] Epley and Gilovich (2006). https://uploads-ssl.webflow.com/5c484e0f4aa6f839dc553c45/5c92b6e61f695257a0b75731_EpleyGilovich2006.pdf (a16, a17); [M] DOI https://doi.org/10.1111/j.1467-9280.2006.01704.x (b31)
- [V] Lieder et al. (2018) rational use of cognitive resources. https://cocosci.princeton.edu/papers/AnchoringSimulations.pdf (a18, a19)
- [V] Lieder et al. (2018b) empirical evidence. https://cocosci.princeton.edu/papers/AnchoringExperiments.pdf (a20)
- [V] Klayman and Ha (1987). https://pages.ucsd.edu/~mckenzie/KlaymanHaPsychReview1987.pdf (a21)
- [V] Lord, Ross and Lepper (1979). https://fbaum.unc.edu/teaching/articles/jpsp-1979-Lord-Ross-Lepper.pdf (a22)
- [V] Guess and Coppock (2020) appendix. https://alexandercoppock.com/guess_coppock_2020_appendix.pdf (a23)
- [M] Wason (1960), via Heuer and Nickerson only (a27)
- [V] Kakinohana, Pilati and Klein (2023). https://osf.io/download/xm94b/ (b03)
- [V] Roseler et al. (2021). https://pmc.ncbi.nlm.nih.gov/articles/PMC7567524/ (b04)
- [V] Jhaveri et al. (2026) Failing to Falsify. https://arxiv.org/abs/2604.02485 (b06-b08, c18-c20)
- [V] Lou and Sun (2024). https://arxiv.org/abs/2412.06593 (b09, b10, c03, c04); [M] works it cites: Li et al. 2024 (c05), Nguyen 2024 (c06), Simmons et al. (c25)
- [V] Huang et al. (2026) SynAnchors. https://arxiv.org/abs/2505.15392 (b11, b12)
- [V] Kapetanovic et al. (2026). https://arxiv.org/abs/2608.25869 (b13, b14)
- [V] Echterhoff et al. (2024) BiasBuster. https://arxiv.org/abs/2403.00811 (b15, c01, c02)
- [V] Kraishan (2026). https://arxiv.org/abs/2610.10049 (b16, d09)
- [V] Sovrano, Dominici and Bacchelli (2026). https://arxiv.org/abs/2604.16756 (b17)
- [V] Wilcox and Mandel, critical review of ACH. https://osf.io/download/an32t/ (b18, b19)
- [V] Otzipka and Volbert (2026). https://pmc.ncbi.nlm.nih.gov/articles/PMC13094959/ (b20)
- [V] Lenz et al. (2025). https://osf.io/download/jafge/ (b21)
- [V] Martin (2025). https://osf.io/download/7p9v4/ (b22)
- [V] Tommasel and Schedl (2026). https://arxiv.org/abs/2610.00070 (b25)
- [V] Valencia-Clavijo (2026). https://arxiv.org/abs/2511.05766 (b26)
- [V] Zhao et al. (2025) AgentCDM. https://arxiv.org/abs/2508.11995 (b27, c22)
- [V] Sumita, Takeuchi and Kashima (2024). https://arxiv.org/abs/2412.00323 (b28)
- [V] Rathje and Van Bavel (2026). https://osf.io/download/7a3d4/ (b29)
- [V] Suri et al. (2023). https://arxiv.org/abs/2305.04400 (c07)
- [V] Jones and Steinhardt (2022). https://arxiv.org/abs/2202.12299 (c08, c09)
- [V] Shaki, Kraus and Wooldridge (2023). https://arxiv.org/abs/2308.14337 (c10)
- [V] Malberg et al. (2025). https://arxiv.org/abs/2410.15413 (c11, c12)
- [V] Itzhak et al. (2024). https://arxiv.org/abs/2308.00225 (c13)
- [V] Stureborg et al. (2024). https://arxiv.org/abs/2405.01724 (c14)
- [V] Wang et al. (2024). https://arxiv.org/abs/2309.17012 (c15)
- [V] Sharma et al. (2024) sycophancy. https://arxiv.org/abs/2310.13548 (c16)
- [V] Arvin (2025). https://arxiv.org/abs/2506.10297 (c17)
- [V] Sharma, Liao and Xiao (2024). https://arxiv.org/abs/2402.05880 (c21)
- [V] Hagendorff et al. (2023). https://arxiv.org/abs/2212.05206 (c23)
- [V] Binz and Schulz (2023). https://arxiv.org/abs/2206.14576 (c24)
- [V] Sadhu, Shahad, Marino (2026) DERELAB. https://arxiv.org/abs/2608.30413 (d01, d19)
- [V] Christian and Mazor (2026). https://arxiv.org/abs/2601.14553 (d02)
- [V] Jhang (2026). https://arxiv.org/abs/2611.00597 (d03, d04, d18)
- [V] Clinical hindsight (2026). https://arxiv.org/abs/2609.13454 (d05)
- [V] HAZOP cognitive biases (2026). https://arxiv.org/abs/2611.10721 (d06)
- [V] Borjigin et al. (2026) AnchorBench. https://arxiv.org/abs/2608.14320 (d07, d08)
- [V] Takenami et al. (2025). https://arxiv.org/abs/2508.21137 (d10)
- [V] Liu et al. (2026) debate and biases. https://arxiv.org/abs/2610.05461 (d11)
- [V] Lu and Su (2026) Dialectic-Med. https://arxiv.org/abs/2604.11258 (d12)
- [V] Mandel, Karvetski and Dhami (2018). https://jbaron.org/journal/18/18803/jdm18803.html (d13)
- [V] Chang, Chen, Mellers and Tetlock (2016). https://jbaron.org/journal/16/16511/jdm16511.html (d14)
- [V] Schoenegger et al. (2024). https://arxiv.org/abs/2402.19379 (d15)
- [V] Halawi et al. (2024). https://arxiv.org/abs/2402.18563 (d16)

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 14 established claims: 10 confirmed as written, 4 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **E02.07-K01** (now single-source: the sources are not independent). Numbers match Klein et al. 2014 (36 samples, 6,344, all four items p<.05 in all samples, d 1.17 to 2.42 vs original 0.93 though unweighted/weighted columns differ slightly), but both usable evidence lines are the same Many Labs paper and the third (Tversky and Kahneman 1974) does not concern the replication.
- **E02.07-K05** (reworded: the sources support less). Lieder et al. say financial incentives have typically failed to reduce anchoring from provided anchors but note exceptions (Wright and Anderson 1989) and that Simmons et al. 2010 found accuracy motivation increases adjustment from provided anchors when people know which direction to adjust; Heuer says only that there is 'some evidence' awareness is not an adequate antidote. Corrected claim: Financial incentives have typically failed to eliminate or reduce anchoring from provided anchors in people, with exceptions (e.g. when people know which way to adjust); Heuer notes some evidence that awareness of anchoring alone is not an adequate antidote.
- **E02.07-K13** (reworded: the sources support less). Restate-anchor lowered anchoring on 5 of 5 items but was not significant (p=.057); Anti-DP helped Llama-3.1-8B (34.7 to 24.7) but not Qwen2.5-7B (40.0 to 40.8); the 'about 10 to 50 percent' range is not a figure any source reports for the set of methods. Corrected claim: Debiasing that changes the information structure (showing both a low and a high anchor, restating the anchor, setting your own standard first (Anti-DP), injecting best-practice axioms, or giving a blinded copy of the input) reduced bias in some tests, but effects are partial and model-specific: the axiom-injection method cut bias sensitivity by 51% on average (up to 73%), Anti-DP cut Llama-3.1-8B anchoring from 34.7% to 24.7% but did not help Qwen2.5-7B, the both-anchor strategy helped GPT-4 only when the anchors straddled the true value, and restating the anchor lowered anchoring on 5 of 5 items without reaching significance (p=.057). Telling the model to ignore the bias cut AnchorBench discrimination by 30 to 75% on two small open models and can backfire on others (GPT-4.1 flipped to anti-user bias); a self-check step made Qwen-7B worse.
- **E02.07-K14** (number corrected). Lehner et al. 2008 had 24 participants (12 is only the 5 experienced analysts in ACH plus 7 in non-SAT, among whom no ACH effect was found); other numbers (50 analysts, 159, 138 reports, 61%) match. Corrected claim: Structured analytic technique ACH shows little or no accuracy benefit in controlled studies (N=50 analysts; Lehner 2008 with 24 participants, no effect among its 12 experienced analysts; 159 legal participants; 138 reports) and may hurt; statistical recalibration and aggregation removed 61 percent of judgment error in the 50-analyst study.
