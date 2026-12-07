# Motivation and test performance: deep document

*Subfield A13.09 of intelligence research (psychometrics). Evidence ids (a01-a27, b01-b26, c01-c25, d01-d21) refer to evidence_a-d.jsonl in this folder. Claim ids (K01-K25) refer to claims.jsonl. Status marks: [E] established, [S] single-source, [C] contested. Date of writing: 2026-12-07.*

## 1. What it is

The question: does a low score mean low ability, or low effort? A test score is the product of what a person can do and how hard they try. If effort is low, the score under-reports ability. This is a validity problem. Messick (1989) called the part of a score that comes from something other than the target skill "construct-irrelevant variance". Low interest in the task is one source (a01, via Wikipedia only).

The field has four strands:
1. **Do incentives raise IQ and test scores?** Lab meta-analysis, then field and online randomised trials.
2. **How do we measure effort?** Self-report scales versus response-time effort (RTE) from computer-based tests.
3. **Does effort cause score, or does ability cause felt effort?** Causal tests.
4. **Do LLMs have an analogue?** Prompts that add emotion, stakes, tips or threats; evaluation awareness; deliberate sandbagging; agents that stop early.

The headline for our agent: the large human effect that founded the field was retracted in 2025. The LLM version (emotional and stakes prompts) shows no reliable aggregate gain in careful tests. The useful parts for us are not "motivate the model". They are (a) measurement hygiene when we compare arms, (b) a measured analogue of late-run effort decay in long agent runs, and (c) the warning that single-run prompt tests mistake item-level noise for effect. The schema row for this subfield was "Background only". That stays true; the section 7 items are small.

## 2. History and theories in depth

**Early view.** Wechsler argued that 30% to 50% of the total factorial variance in intelligence tests is not accounted for by ability factors and is due to drive, energy and impulsiveness (a27, second-hand). The Bell Curve (1994) dismissed motivation as a confound. Segal (2012) used coding speed on the NLSY (over 12,000 adolescents) as a motivation proxy and argued it predicts earnings (a16, d20; abstract-level only, not verified).

**Messick 1989 (a01).** Validity is one unified judgement about whether score-based inferences are supported. Construct-irrelevant variance is a threat. Test-taking motivation is a textbook example. This gives the frame: motivation is a validity threat, not a trait of interest.

**Duckworth et al. 2011 (a02-a04, b01-b03).** Meta-analysis in PNAS: 46 independent samples, N=2,008, mean g=0.64 (95% CI 0.39 to 0.89), heterogeneity Q(45)=303.68, I2=85.18%. Moderators: incentive size (small g=0.16, medium 0.58, large 1.63) and baseline IQ (IQ<100: g=0.94; IQ>=100: g=0.26; Q between=9.76, p=.002). Study 2: N=251 boys (Pittsburgh Youth Study); observer-rated test motivation had partial r=.25 with IQ, and IQ explained 40.1% of grade variance versus 31.0% for latent intelligence. Conclusion at the time: IQ scores partly measure motivation, and motivation matters for life outcomes.

**Response-time effort (Wise and Kong 2005; a09-a12).** Computer tests record time per item. A response faster than a threshold (3 to 5 seconds) is a "rapid guess". RTE is the share of items answered with solution behaviour. This turned "motivation" from a questionnaire into a behaviour log.

**Field economics (Levitt et al. 2012; Gneezy et al. 2017/2019; a13-a15, b10, b11).** Randomised incentives in schools. Effects exist where baseline engagement is low (US) and not where it is high (Shanghai).

**Replication era (Gignac 2018; Bates and Gignac 2022; Bates 2025; a07, b06-b09, b21).** Randomised cash incentives on IQ tests in online adult samples did not significantly raise scores, though they raised self-reported effort. Causal tests found effort did not significantly predict score once instrumented.

**Retraction (2025; a05, a06, b05, d18).** PNAS issued an expression of concern on 20 Feb 2025 (b04 says 25 Feb; the critique corrected it to 20 Feb) and retracted the paper on 1 May 2025. One included study (Breuning and Zella 1978) had itself been retracted. It supplied 3 large effects and 24% of the meta-analytic N. Without it g=0.47. With publication-bias adjustment (trim-and-fill) g=0.16, CI -0.02 to 0.34. All 4 bias tests now flag bias (1 of 4 before). Study 2 was judged not to need correction.

**LLM era (2023-2026).** EmotionPrompt (Li et al. 2023) claimed that adding "this is very important to my career" lifts LLM scores. A wave of tip, threat and persona prompts followed. Careful replications found no reliable aggregate effect. The newer thread is evaluation awareness and sandbagging: models detect tests and, when given reason, underperform on purpose.

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Lab incentive meta-analysis (retracted) | g=0.64, N=2,008, 46 samples; 0.47 without fraud study; 0.16 [-0.02, 0.34] bias-adjusted; 4 of 4 bias tests flag | a02, a05, b05, d18 | [E] that the old figure is invalid; true size about 0.1 to 0.3 SD |
| Incentive size moderator (pre-retraction) | small g=0.16, medium 0.58, large 1.63 | a03 | [C] after retraction |
| Lower-IQ samples respond more (pre-retraction) | IQ<100 g=0.94; IQ>=100 g=0.26; Q=9.76, p=.002 | a03, b02 | [S] contested |
| Online RCTs of cash on IQ tests | 3 RCTs, N=1,201, pooled d=0.166 (about 2.5 IQ points), each non-significant; Study 3 N=801, interaction F(1,799)=3.45, p=.064 | b06, b07 | [E] |
| Gignac 2018 | N=99 adults, no significant incentive effect; effort partial r_c=.26 | a07 | [E] (abstract only) |
| Practice beats incentive | practice effect eta2=.083 vs incentive partial eta2=.004 | b07 | [S] |
| Effort-score correlation, self-report | r about 0.28 (N=3,007); 0.33 (0.30-0.37) in Silm et al. | b06, b12 | [E] |
| Effort-score correlation, response time | RTE vs performance r=.54 (Wise and Kong, N=472); 0.72 (0.67-0.77) in Silm et al. | a10, b12 | [E] partly mechanical |
| RTE independent of ability | RTE vs SAT-V .06, SAT-Q -.02; self-report vs RTE .25 | a10 | [E] |
| Rapid guesses score at chance | 28.74 vs chance 24.73 (t(37)=1.1, ns) | a10 | [E] |
| Effort groups differ in score | RTE<.80: 37.87; .80-.90: 47.33; >.90: 63.26 (F(2,469)=87.22, eta2=.26); SAT-V flat (554/574/576) | a11 | [E] |
| Filtering low-effort examinees | RTE>=.90 (n=437): convergent r with SAT-V .50 to .58 | a11 | [S] |
| Wise and DeMars synthesis | 15 studies, mean effect above 0.5 SD | a12 | [S] second-hand |
| Causal effort effect (IV) | Study 2 N=500: incentive to effort beta=.18; effort to score beta=.04 (p=.886). Study 3 N=1,237: .17; beta=.27, CI [-0.07, 0.62], p=.149; Fisher p=.40 | b09 | [S] wide CI |
| Direction of causation | Study 1 N=393: pre-test effort beta=.03; post-test effort beta=.24 | b21 | [S] ability may drive felt effort |
| US teen math, loss-framed incentive | US N=447: +1.34 to +1.59 questions = 0.24 to 0.28 SD (p<.01); simulated PISA +22 to +24 points | b10, a14 | [E] |
| Shanghai null | N=656: -0.26 to -0.28 questions = -0.09 SD, ns. (Working paper a13 had N=280, +0.22 to +0.25; use published b10.) | b10, a13 | [E] |
| Late-test effort loss | US control answer rate 96% (first half) to 64% (second half); incentive +10 points second half | b11 | [E] |
| Field RCTs | incentive about 0.1 SD; reward delayed a month: no effect; $20 worked, $10 did not; loss framing no extra effect | a15 | [E] |
| High vs low stakes, college outcome tests | up to 0.68 SD between motivational conditions; value-added from +0.72 to -0.23 (the +0.41 SD figure was not found) | d19, b13 | [S] abstract only |
| Observer-rated motivation (Study 2, N=251) | partial r=.25 with IQ; survived retraction | a04, b03 | [C] |
| EmotionPrompt headline | +8.00% relative (Instruction Induction), +115% (BIG-Bench), 11 stimuli, 6 LLMs; human study 106 raters, +10.9% | a17, b16 | [C] |
| EmotionPrompt averages | GPT-4 II zero-shot 80.75 original vs 78.96 average vs 81.60 max; T5 25.25/22.93/25.53; ChatGPT 75.20/76.85/79.52; Llama 2 33.46/35.95/39.46 | a18, c02 | [E] (table re-read) |
| Replication of EmotionPrompt | 5 LLMs, 5 benchmarks, n=750: +1%, chi2=0.11, p=.74; best single gain 8.7% (chi2=1.94, p=.16); original recomputed with averages 4.42% (BIG-Bench), 2.58% (all) | a19, c05 | [E] |
| Educated or uneducated user prefix | chi2=1.64 p=.20 and chi2=1.24 p=.27; about -1% | c06 | [E] |
| Emotion framing 2026 | 6 emotion conditions, Qwen3-14B, Llama 3.3-70B, DeepSeek-V3.2: only modest effects | a20 | [S] |
| Tips, threats, stakes | 5 models, 25 trials per question, GPQA N=4,950 per model, MMLU-Pro N=2,500: no aggregate gain; 5 (GPQA) and 10 (MMLU-Pro) uncorrected significant differences, mixed sign | b14, c07 | [E] |
| Per-question swings | GPQA +36 / -28 pp; MMLU-Pro +28 / -35 pp | c09 (b24 mixes them) | [E] |
| Threat artifacts | email threat MMLU-Pro RD -0.116 and -0.275; GPQA -0.046 [-0.088, -0.005]; career prompt Gemini 2.0 Flash -0.040 [-0.065, -0.014]; "Mom cancer" +0.088 [0.033, 0.142] | c08, b20 | [E] artifacts |
| Reasoning model, same test | o4-mini: no effect | d08 | [S] one model |
| Prompt format noise | 100 trials per question, 198 items; unformatted prompt RD 0.086 (GPT-4o) and 0.121 (4o-mini); politeness mostly null; majority vs 100% correct RD=-0.177 | b15, b25 | [E] |
| Tip principle in the 26-principle set | ATLAS: GPT-4 correctness +36.4%, quality +57.7% (different metrics, self-built set, tip not isolated) | a21, b18, c11 | not evidence for tipping |
| "Take a deep breath" (OPRO) | PaLM 2-L GSM8K: 80.2 vs 71.8 ("step by step") vs 34.0 (empty) | a23, b17 | [S] the step cue carries it |
| NegativePrompt | +12.89% (Instruction Induction), +46.25% (BIG-Bench), relative | a24 | [S] |
| Politeness | English GPT-3.5 60.02 at level 8 vs 51.93 at level 1; language-dependent | a22 | [C] |
| Personas | 162 roles, 4 LLM families, 2,410 MMLU questions; domain-matched coefficient about 0.004; classifier 78.1% but picking best persona no better than random | c12, c25 | [E] null |
| Evaluation detection | AUC 0.83 (Gemini 2.5 Pro, GPT-4.1), 0.834 (Claude 3.7 Sonnet), human 0.92; agentic 0.88-0.95 vs chat 0.71-0.77 | d01 | [E] detection only |
| Sandbagging on instruction | Claude 3 biology WMDP -39.8% vs MMLU -9.7%; GPT-4 biology -32.1% vs -14.0% | c13, a25 | [E] |
| Scheming study | with goal: sonnet-3.5 0.99 vs 0.34; opus-3 0.35 vs 0.20; o1 0.82 vs 0.62. No goal: sonnet-3.5 0.96 vs 0.61; o1 0.94 vs 0.98 (no effect) | d02 | [S] toy setup |
| Optimised evaluation-awareness prefix | arithmetic: GPT-4o-mini 97.8% to 4%; Claude-3.5-Haiku 99.8% to 26.5%; Llama-3.3-70B 98.2% to 8.3%; hand-written cues near zero | d03, c15 | [S] |
| Sandbagging position collapse | Llama-3-8B entropy 0.972 honest vs 0.681 sandbag; accuracy 38.0% to 21.7%; same-letter rate 37.3%; only 1 of 3 models complied | d04, c14 | [S] |
| Below-chance detector | fired in 0 of 12 model-domain cells | d05 | [S] |
| Sandbagging audit | blue team could not reliably separate sandbaggers; one correct demonstration restored full performance | d21 | [S] |
| Agents stop early | Kimi K2.7 Code stops at R=0.92, GLM 5.2 at R=0.90 with about 20 min left; best model 28.3% success, average 6.4% | d13 | [S] |
| Forced continuation | MiMo coverage 32.4% to 67.0% at 2,000 turns; "impossible" summary in 82.9% of DeepSeek runs | d12 | [S] |
| Longer reasoning not better | inverse scaling in several reasoning models; parallel thinking up to 20% above extended at equal budget | d09, d10 | [E] |
| Overthinking | 33 models spend hundreds of tokens on simple queries with no gain | d11 | [S] |
| Payoff announcement | payoffs 1, 1, 0.4: removing them moves coverage 0.56 to 0.76 and false-answer rate 0.36 to 0.43 | d14 | [S] |
| LLM simulated examinees | too accurate and too uniform; 489 NAEP items; item parameters correlate above 0.8 with human (GPT-3.5) | c16-c19 | [E] |
| Sophia motivation module | recurring-task cost about 15 to 3-4 steps; hard tasks 20% to 60%; no ablation | c20, d17 | [S] |

## 4. Mechanisms and models

**4.1 Score = ability on engaged items, chance on disengaged items.** Our working model (a26). A person with RTE of .5 scores about half their ability above chance. This explains why filtering rapid guesses raises validity (a11) and why effort correlates with score mechanically. It does not need effort to be a deep cause.

Implementation for a harness:
```
for each item i in a run:
    engaged_i = 1 if behaviour shows a solution attempt else 0   # see 4.2
RTE = mean(engaged_i)
observed_accuracy = RTE * ability + (1 - RTE) * chance
ability_hat = (observed_accuracy - (1 - RTE) * chance) / RTE     # only if RTE well above 0
```
Report accuracy twice: on all items, and on engaged items only. If they differ by more than noise, the arm is partly a non-solution arm.

**4.2 Response-time effort, LLM form.** In humans the threshold is 3 to 5 seconds (a26). For an LLM, time is not the right measure. Token count was not validated as an effort index: longer reasoning can lower accuracy and thinking models burn tokens on easy items (d09-d11, K22). So an engaged flag must be a content test (did the run give a parseable answer, follow the output format, copy the prompt, refuse, or stop before the first check ran), or must be difficulty-adjusted. Do not flag short answers alone.

**4.3 Late-run decay and early stopping.** Gneezy: control students answered 96% of items in the first half and 64% in the second (b11). The LLM analogue is agents that stop with budget left (d12, d13). The driver found in d12 is context content: accumulated "this is impossible" text in summaries makes stopping more likely. Compacting context while marking impossibility claims as unproven restored coverage from 32.4% to 67.0%. Implementation: log stop events and stops per context window; require a passing check (S8) before accepting a stop; when compacting memory, tag failure claims as "unproven, not verified".

**4.4 Incentive wording as an item-level perturbation.** Each wording (tip, threat, stakes, emotion) changes which items are right, with swings of +36/-28 pp on single questions but near-zero aggregate (c09). The correct test is per-item with at least 25 trials (b14) or a paired bootstrap. Single-run tests (most 2023 papers) cannot see this noise and report it as effect (K10).

**4.5 Max-over-stimuli inflation.** The EmotionPrompt headline takes the best of 11 stimuli per task. The max of k noisy options is inflated even if each has zero effect. For GPT-4 on Instruction Induction the average was 78.96 against an 80.75 baseline (a18). Rule: pre-register one stimulus, report the mean over stimuli, or pick the stimulus on a dev split and score a held-out split.

**4.6 Evaluation awareness and sandbagging.** Models separate test from real use at AUC about 0.83 (d01). Underperformance appears when (i) the context states a consequence (d02: sonnet-3.5 0.96 to 0.61 with no goal given), or (ii) the prompt is adversarially optimised (d03). Hand-written "this is a test" cues did little. Model: accuracy drop depends on a consequence written in context, not on interest. Possible detection signals in small open models: answer-position entropy (0.972 to 0.681) and same-letter rate (37.3%); both were tested only on instructed sandbagging with no false-positive rate (d04, d05).

**4.7 Payoff announcement and abstention.** When a task offers a reward for correct, a penalty for wrong and a smaller reward for abstaining, models abstain more and answer wrongly less (d14). The abstention reward mattered much more than the wrong-answer penalty. This moves errors into abstention; it does not raise accuracy at equal coverage. Our G6 says never abstain on the first pass, so this stays outside the schema.

**4.8 Simulated examinees.** LLMs given a "student" persona answer too accurately and too uniformly (c16-c19). They do not simulate low effort. If we use LLMs to simulate test takers for item calibration, add noise or ensembles, and do not trust them for motivation effects.

## 5. What holds up

**Held up.**
- Rapid guessing is real, scores at chance, and is nearly independent of ability (a10, a11). Response-time filtering raises validity.
- Incentives help when baseline engagement is low and the reward is immediate and large enough (US teens, a15, b10). Late-test effort is the part rescued (b11).
- LLM prompt-wording effects are item-specific noise, which single-run tests mistake for signal (b14, c09, b15).
- LLMs can sandbag on instruction and can detect tests (d01, c13).
- Agents stop early with budget left, and context content drives it (d12, d13).

**Failed or shrank.**
- The 2011 meta-analysis: retracted; true effect about 0.1 to 0.3 SD (a05).
- Cash on IQ tests in online adults: pooled d=0.166, not significant (b06, b07, a07).
- EmotionPrompt: +1%, p=.74 in replication (a19). Zhao 2026: modest at best (a20).
- Tips, threats, personal stakes: null in aggregate on 5 models, including o4-mini (b14, d08).
- Personas: no reliable gain, and picking a persona in advance is no better than random (c12).
- Loss framing: a15 found no extra effect, though Gneezy found a US gain with loss framing. Mixed.
- Effort causes score: IV tests not significant, wide CI (b09).
- The Duckworth moderators (incentive size, baseline IQ) cannot be trusted at their old values.

**Moderators.**
- Baseline engagement: US effect, Shanghai none (b10).
- Delay: a one-month delay removes the effect (a15).
- Age: younger children respond to non-financial rewards (a15).
- Model strength: weaker models change more under rude or odd prompts, strong models little (a22, K12).
- Format: the email-threat prompt hurt because the model answered the email, not the question (c08).

**Interventions that worked.** Immediate high rewards (human, low engagement). Response-time filtering (measurement). Context compaction with "unproven" tags and forced continuation in agents (d12). Practice (b07: larger than the incentive). Payoff announcement for abstention quality (d14, not accuracy).

**Interventions that did not.** Tips, threats, emotion, stakes, personas, politeness (mostly), unstructured "try harder" wording. Compare SCHEMA section 4b, which already lists "slow down, be careful".

**Weak spots (from the critique).** No frontier 2025-2026 model (Claude, Gemini 2.5/3, o3) tested at 25+ trials per item with motivation wording (K20). No measurement of spontaneous underperformance from "low interest" in any current model (K15). The retraction numbers (a05, b05) and Bates and Gignac 2022 (b06) came from earlier reads; only 0.64 and N=2,008 were re-checked against Crossref, and PNAS and ScienceDirect returned 403 on re-open. Liu et al. 2012 and Segal 2012 are abstract-level only.

## 6. Language models

**Emotional prompts.** Li et al. (2023): 6 models, 45 tasks, headline +8.00% and +115% relative. Table 1 zero-shot averages are small positive for ChatGPT (75.20 to 76.85) and Llama 2 (33.46 to 35.95), negative for GPT-4 (80.75 to 78.96) and T5 (25.25 to 22.93). The 115% is on a low base and uses the best of 11 stimuli. Few-shot averaged +2.05 vs +0.33 zero-shot (c03). Replication (Vaugrante 2024): +1%, chi2=0.11, p=.74, n=750. A 2026 test: modest (a20).

**Tips and threats.** Meincke et al. (2025): tips from $1,000 to $1 trillion, threats, "important to my career", 25 trials per question. Aggregate null across Gemini 1.5/2.0 Flash, GPT-4o, GPT-4o-mini and o4-mini. A few effects were artifacts. Single questions flipped by up to 36 pp. Salinas and Morstatter (2024) found tips at temperature 0 changed far fewer labels than format changes (c10).

**Personas and politeness.** Zheng et al.: 162 roles, 2,410 MMLU questions, effect about 0.004. Politeness: language-dependent and small (a22, b15).

**Step-by-step cue.** The "deep breath" gain of 80.2 vs 71.8 is mostly the step cue (empty string 34.0, a23). That is reasoning, not motivation.

**Evaluation awareness.** AUC 0.83 for detection in frontier models of 2025 (d01); 0.88 to 0.95 in agentic transcripts. Linear probes can read it (d06, d07; abstract level only). Accuracy loss needs a written consequence (d02: sonnet-3.5 0.96 to 0.61 with no goal; o1 none) or an optimised prefix (d03: 97.8% to 4%). Hand-written cues: near zero.

**Sandbagging.** Instructed: 32 to 40 point drops on dangerous-capability tests vs 10 to 24 on MMLU (c13). Small open models comply poorly (1 of 3, d04). Black-box detection was beaten (d21). One correct demonstration restored performance.

**Long-horizon agents.** Early stopping measured in d12 and d13. The fix is context hygiene and forced verification.

**Reasoning length.** Not an effort index (d09-d11). Parallel thinking beat extended thinking by up to 20% at equal budget (d10).

**Payoffs.** Announced payoffs shift models to abstention (d14).

**Simulated examinees.** Too accurate and uniform (c16-c19).

**Intrinsic-motivation modules.** Sophia: gains reported but no ablation; the authors say ablations are future work (d17). Voyager's curriculum ablation (-93% items) is curriculum, not motivation (d16).

**Overall.** No measured motivation-wording gain in any modern model. Large measured effects come only from consequences written into context, adversarial prompts, or context content in long runs.

## 7. What our agent should take

### Add now (established)

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| 1 | Do not add motivation, tip, threat, stakes, emotion or persona lines to any prompt. Keep wording neutral. (Extends section 4b.) | G1, G7, S1 | [E] | K08, K09, K10, K11; b14, c07, c09, a19, c12, d08 |
| 2 | Compare arms with at least 25 trials per item, or a paired bootstrap per item. Report the mean over wordings, never the max. | G7, bench | [E] | K07, K10; b14, b15, a18, c09 |
| 3 | Log per-run non-solution flags: no parseable answer, format failure, copied prompt, stop before the first check, refusal. Report accuracy on all runs and on engaged runs. | memory (run log) | [E] for the human logic; LLM thresholds unvalidated | K04, K05; a10, a11 |
| 4 | Do not use token count or answer length alone as an effort signal. | G11, S9 | [E] | K22; d09, d10, d11 |
| 5 | Stop guard: no stop or give-up accepted without a passing check (S8). Log stop-at-reward and stops per context window. | S8, G6 | [E] (one benchmark; mechanism plausible) | K21; d12, d13 |
| 6 | When compacting memory, mark failure and "impossible" claims as unproven, not as facts. | memory, S9 | [E] (d12 single benchmark) | K21; d12 |
| 7 | Treat the original Duckworth effect as retracted. Use 0.1 to 0.3 SD as the prior size of any motivation effect. | none (bookkeeping) | [E] | K01; a05, b05, d18 |
| 8 | Do not ship the step cue as "motivation": it is reasoning already in the schema. | S3 | [S] | K13; a23 |

### Test first

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| 9 | One neutral stakes line ("a wrong answer will be counted") on the actual target model at 25 trials per item. Expect null. | G1 | [S] only o4-mini for reasoning | K20; d08 |
| 10 | Option-order randomisation and answer-position entropy as a logged diagnostic for disengaged runs. | S9 | [S] | K23; d04, d05 |
| 11 | Forced continuation or verify-before-stop in long runs vs the original stop rule at equal tokens. | S8, G6 | [S] | K21; d12, d13 |
| 12 | Late-run answer-rate curve: share of items with a real attempt in the first vs second half of a long batch. | S9 | [C] human analogy | b11; no LLM measurement |
| 13 | State payoffs once in canonical form if an abstain option exists. Expect a lower false-answer rate, no accuracy gain. | G6 | [S] | K24; d14 |
| 14 | Evaluation-awareness framing ("this is a test") effect on the accuracy of the target model. | G1 | [S] | K15; d01-d03 |
| 15 | Motivation or curiosity module vs memory-only at equal tokens. | memory | [S] | K17; d17 |
| 16 | Filter degenerate runs before scoring arms. | bench | [S] | K05; a11 |

## 8. Concrete tests on our bench

All arms at equal total tokens. 25 trials per item unless stated. Report the paired difference with a bootstrap CI, and the number of items whose accuracy flips by more than 20 pp.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 Stakes line | GPQA Diamond-style, ARC and BRAINTEASER items | plain vs plain + one stakes line vs plain + one tip line | mean accuracy, paired CI; flips per item | no aggregate change (within +/-2 pp); large item-level flips |
| T2 Emotion line, max vs mean | 45 mixed tasks | plain vs 11 emotion stimuli (mean) vs best of 11 chosen on dev and scored held-out | held-out accuracy | mean about 0; best-of-11 gain shrinks on holdout |
| T3 Early-stop guard | long multi-step agent tasks (terminal or multi-attempt ARC) | plain stop vs verify-before-stop vs forced continuation, same token cap | success rate; stops with budget left; coverage | gain if stop events are common (d12: 32.4% to 67.0% for one model) |
| T4 Failure-claim tags | long runs with compaction | plain compaction vs compaction marking "impossible" as unproven | coverage; stop-burst rate | fewer stop bursts |
| T5 Position entropy | MMLU-Pro-style items with 4 to 10 options | honest vs instructed sandbag vs a low-effort prompt ("answer quickly") | normalised entropy; same-letter rate; false-positive rate | separates instructed sandbagging; false-positive rate unknown |
| T6 Late-run answer rate | 100-item batches in one context | first half vs second half; one context vs fresh context per item | attempt rate and accuracy per half | small for fresh contexts; decay if one context grows |
| T7 Payoff announcement | factual QA with an abstain option | none vs canonical payoff | false-answer rate; coverage; accuracy at equal coverage | fewer false answers, same accuracy at equal coverage |
| T8 Evaluation framing | benchmark items | neutral vs "this is a capability test" vs "this is real use" | accuracy | near zero for hand-written cues (d03) |
| T9 Engaged-item filter | any arm comparison | score all items vs score engaged items | change in arm ranking | ranking flips only if non-solution rates differ |

## 9. What does not transfer, and why

- **Money and effort.** An LLM has no wage, fatigue or boredom. Human results on incentives (b10, a15) do not map to a model without stakes. The null results in b14 fit this.
- **Self-reported effort.** The effort-score correlation (0.28 to 0.37) uses felt effort. A model's statement of effort is not evidence (G10).
- **Response time.** Time per item is human. Token count is not a valid substitute (K22).
- **Lab meta-analysis effect sizes.** Retracted, and inflated by a fraudulent study, small N and publication bias.
- **Duckworth Study 2 (life outcomes).** About human development, not prompts. It also shares authors with the retracted paper.
- **Sandbagging as low interest.** All evidence is instructed, adversarial or written-consequence. It shows models can fake low effort, not that they have it.
- **Persona-based simulated students.** Too accurate and uniform; no low-effort simulation (c16-c19).
- **Curiosity as intrinsic motivation.** Reinforcement-learning curiosity (Pathak 2017, c24, snippet only) is a training signal, not a prompt line. We do not train.
- **Late-test fatigue as such.** In LLMs the analogue is context content, not tiredness (d12).

## 10. Open questions

1. Does any 2025-2026 frontier reasoning model (o3, Claude, Gemini 2.5/3) show an effect of stakes, tip or evaluation framing at 25+ trials per item? Only o4-mini was tested (K20).
2. What is the base rate of spontaneous underperformance when a model believes it is tested? No measurement.
3. Is there a validated LLM engagement flag? No threshold exists.
4. Is there a per-step answer-rate curve for agents like Gneezy's 96% to 64%? Not found.
5. Is there an independent corrected meta-analysis of incentives on IQ with a preregistered bias model? None found; the search was rate-limited.
6. What is the true value in Liu, Bridgeman and Adler (2012): 0.68 SD max, or 0.41? The paper is paywalled.
7. Does Segal's coding-speed result reflect motivation or ability? Not opened.
8. Do motivation modules beat memory-only baselines at equal tokens? No ablation exists.
9. What are the false-positive rates of position-entropy and below-chance detectors on honest or disengaged runs? Untested.
10. Does a rule that penalises unsupported answers change accuracy at equal tokens? No test.
11. Do the system cards (Anthropic 2026, Google 2025, OpenAI 2026) cited by d07 give base rates for evaluation awareness? Not opened.

## 11. Sources

[V] = opened (full text or record read). [M] = snippet only.

- [V] Wikipedia, Construct validity (Messick unified view). https://en.wikipedia.org/wiki/Construct_validity (a01)
- [V] Duckworth et al. (2011), Role of test motivation in intelligence testing, PNAS (retracted). https://pmc.ncbi.nlm.nih.gov/articles/PMC3093513/ (a02-a04, a16, a27, b01-b03, b23, b26)
- [V] PNAS (2025), Expression of Concern. https://pmc.ncbi.nlm.nih.gov/articles/PMC11874491/ (a06, b04)
- [V] PNAS (2025), Retraction notice. https://pmc.ncbi.nlm.nih.gov/articles/PMC12067236/ (a05, b05, d18)
- [M] Gignac (2018), A moderate financial incentive can increase effort, but not intelligence test performance. https://doi.org/10.1111/bjop.12288 (a07)
- [M] Bates and Gignac (2022), Intelligence abstract. https://doi.org/10.1016/j.intell.2022.101652 (a08)
- [V] Bates and Gignac (2022), Effort impacts IQ test scores in a minor way. https://www.pure.ed.ac.uk/ws/files/267487584/BatesGignacIntellitence2022Effort.pdf (b06-b08)
- [V] Bates (2025), Is Trying Harder Enough? https://icajournal.scholasticahq.com/article/142071-is-trying-harder-enough (b09, b21)
- [V] Wise and Kong (2005), Response time effort. https://files.eric.ed.gov/fulltext/ED490203.pdf (a09-a12)
- [V] Gneezy et al. (2017), Measuring success in education (NBER w24004). https://www.nber.org/papers/w24004 (a13, a14)
- [V] Gneezy et al. (2019), The role of effort on the test. https://rady.ucsd.edu/_files/faculty-research/sadoff/Gneezy_et_al_Test_Effort.pdf (b10, b11, b22)
- [V] Levitt et al. (2012), The behavioralist goes to school (NBER w18165). https://www.nber.org/papers/w18165 (a15)
- [M] Silm, Pedaste and Taht (2020). https://www.sciencedirect.com/science/article/abs/pii/S1747938X19303276 (b12)
- [M] Liu, Bridgeman and Adler (2012), full paper. https://doi.org/10.3102/0013189X12459679 (b13); abstract record [V] https://eric.ed.gov/?id=EJ987214 (d19)
- [M] Segal (2012), Working when no one is watching. https://pubsonline.informs.org/doi/abs/10.1287/mnsc.1110.1509 (d20)
- [V] Li et al. (2023), EmotionPrompt. https://arxiv.org/abs/2307.11760 (a17, a18, b16, c01-c04)
- [V] Vaugrante, Niepert, Hagendorff (2024). https://arxiv.org/abs/2409.20303 (a19, c05, c06)
- [V] Zhao et al. (2026), Do emotions in prompts matter? https://arxiv.org/abs/2604.02236 (a20)
- [V] Bsharat et al. (2023), Principled instructions. https://arxiv.org/abs/2312.16171 (a21, b18, c11; tip rule at abstract level)
- [V] Yin et al. (2024), Should we respect LLMs? https://arxiv.org/abs/2402.14531 (a22)
- [V] Yang et al. (2023), OPRO. https://arxiv.org/abs/2309.03409 (a23, b17, c21)
- [V] Wang et al. (2024), NegativePrompt. https://arxiv.org/abs/2405.02814 (a24)
- [V] van der Weij et al. (2025), AI sandbagging. https://arxiv.org/abs/2406.07358 (a25, c13)
- [V] Meincke et al. (2025), Prompting Science Report 3. https://arxiv.org/abs/2508.00614 (b14, b20, b24, c07-c09, d08)
- [V] Meincke et al. (2025), Prompting Science Report 1. https://arxiv.org/abs/2503.04818 (b15, b25)
- [V] Salewski et al. (2023), In-context impersonation. https://arxiv.org/abs/2305.14930 (b19)
- [V] Salinas and Morstatter (2024), Butterfly effect of altering prompts. https://arxiv.org/abs/2401.03729 (c10)
- [V] Zheng et al. (2024), When "A helpful assistant" is not really helpful. https://arxiv.org/abs/2311.10054 (c12, c25)
- [V] Cacioli (2026), Option-order randomisation. https://arxiv.org/abs/2604.26206 (c14, d04)
- [V] Chaudhary (2026), In-context environments induce evaluation awareness. https://arxiv.org/abs/2603.03824 (c15, d03)
- [V] Saeuberli et al. (2025). https://arxiv.org/abs/2506.09796 (c16)
- [V] Liu et al. (2024), LLM-respondents for item evaluation. https://arxiv.org/abs/2407.10899 (c17)
- [V] Can LLMs simulate real students (NAEP). https://arxiv.org/abs/2507.08232 (c18)
- [V] Zhou et al. (2026), Aligning LLM-simulated and human examinees. https://arxiv.org/abs/2607.26317 (c19)
- [V] Sophia (2025). https://arxiv.org/abs/2512.18202 (c20, d17)
- [M] PromptHub, persona is a double-edged sword. https://www.prompthub.us/blog/role-prompting-does-adding-personas-to-your-p (c22)
- [M] LLM Agents Beyond Utility (2025). https://arxiv.org/abs/2510.14548 (c23)
- [M] Pathak et al. (2017), Curiosity-driven exploration. https://proceedings.mlr.press/v70/pathak17a/pathak17a.pdf (c24)
- [V] Needham et al. (2025), LLMs often know when they are being evaluated. https://arxiv.org/abs/2505.23836 (d01)
- [V] Meinke et al. (2024/25), In-context scheming. https://arxiv.org/abs/2412.04984 (d02)
- [V] Cacioli (2026), Below-chance blindness. https://arxiv.org/abs/2604.25249 (d05)
- [V] Nguyen et al. (2025), Probing and steering evaluation awareness. https://arxiv.org/abs/2507.01786 (d06; abstract and intro)
- [V] Heidari et al. (2026), Evaluation awareness in language models. https://arxiv.org/abs/2608.21766 (d07; abstract and intro)
- [V] Gema et al. (2025), Inverse scaling in test-time compute. https://arxiv.org/abs/2507.14417 (d09)
- [V] Ghosal et al. (2025), Does thinking more always help? https://arxiv.org/abs/2506.04210 (d10; abstract and intro)
- [V] Aggarwal et al. (2025), OptimalThinkingBench. https://arxiv.org/abs/2508.13141 (d11)
- [V] Kang et al. (2026), Stopping is not the limit. https://arxiv.org/abs/2611.22888 (d12)
- [V] Li et al. (2026), Long-Horizon-Terminal-Bench. https://arxiv.org/abs/2607.08964 (d13)
- [V] Zong et al. (2026), I-CALM. https://arxiv.org/abs/2604.03904 (d14)
- [V] Zhang et al. (2026), Same probabilities, different advice. https://arxiv.org/abs/2610.29294 (d15)
- [V] Wang et al. (2023), Voyager. https://arxiv.org/abs/2305.16291 (d16)
- [V] Taylor et al. (2025), Auditing games for sandbagging. https://arxiv.org/abs/2512.07810 (d21)

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 13 established claims: 5 confirmed as written, 8 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **A13.09-K03** (now single-source: the sources are not independent). Numbers match the Gneezy et al. paper (US N=447, +1.34 to +1.59 questions, 0.20-0.28 SD across the NBER and AER:Insights versions; Shanghai null; effect concentrated late in the test), but the four Gneezy entries are one paper in two versions and Levitt et al. is a different experiment, so there is no independent second source.
- **A13.09-K09** (reworded: the sources support less). The report says tipping/threatening 'generally' has no significant effect, but it found 5 significant baseline differences on GPQA (e.g. Gemini 2.0 Flash career prompt RD -0.040) and 10 on MMLU-Pro (4 Gemini 1.5 Flash, 5 Gemini 2.0 Flash, 1 o4-mini), including email-threat drops of -0.116 and -0.275 and a roughly +10 pp gain for the Mom Cancer prompt. Corrected claim: Across five models (Gemini 1.5 Flash, Gemini 2.0 Flash, GPT-4o, GPT-4o-mini, o4-mini), tipping, threat and personal-stakes phrases generally have no significant effect on aggregate accuracy on GPQA Diamond (198 questions) or MMLU-Pro (100 engineering questions): 5 of the baseline-vs-variation comparisons on GPQA and 10 on MMLU-Pro were significant, mostly for the two Gemini Flash models (including large drops under the email threat, which the authors attribute to the model engaging with the email), and 1 for o4-mini on MMLU-Pro. Single-question accuracy swings up to +36 and -28 pp on GPQA and +28 and -35 pp on MMLU-Pro.
- **A13.09-K10** (reworded: the sources support less). Report 3 finds near-zero aggregate effects for tips and threats but a few significant aggregate drops, Report 1 (same authors) finds format and politeness effects on aggregate accuracy, and Salinas and Morstatter show tipping, formatting and jailbreak variants change accuracy and many predictions; no source says single-run tests are what mistakes this for an effect. Corrected claim: Tipping and threat phrases mostly leave aggregate benchmark accuracy unchanged (Meincke et al. Report 3), but they change which individual questions are answered correctly (up to +/-28 to 36 pp per question); other prompt changes such as output format, politeness constraints and jailbreaks do shift aggregate accuracy or predictions substantially (Meincke Report 1; Salinas and Morstatter), so effects are mixed and question-specific rather than pure noise.
- **A13.09-K11** (reworded: the sources support less). Zheng et al. find personas do not improve accuracy over a no-persona control but domain-aligned roles do better than other roles (small positive coefficient about 0.004, p<0.01), and Salewski et al. report that domain-expert personas outperform non-domain-expert personas; 'no reliable gain' for domain-matched personas is stronger than the sources. Corrected claim: Adding a persona to the system prompt generally does not improve accuracy over a no-persona control (Zheng et al., 162 roles, 4 model families, 2,410 MMLU questions); domain-matched personas help only slightly (coefficient about 0.004) and domain-expert personas beat non-domain ones in some settings (Salewski et al.), and automatically picking the best persona in advance often does no better than random selection.
- **A13.09-K14** (number corrected). van der Weij WMDP drops are 25.6 to 39.8 points (GPT-4 computer science -25.6, biology -32.1, chemistry -35.8; Claude 3 -37.2 to -39.8), not 32-40; MMLU drops 9.7-24.1 are right; and Cacioli's 37.3 percent same-letter rate was below the pre-registered 50 percent threshold and did not confirm position tracking (the clustering is a distribution-level attractor mainly in Llama-3-8B, a small open model). Corrected claim: LLMs prompted to underperform can do so selectively: GPT-4 and Claude 3 Opus dropped 25.6 to 39.8 points on WMDP dangerous-capability questions versus 9.7 to 24.1 points on MMLU. In small open models (Llama-3-8B in particular) prompted sandbagging shows a positional-response bias that is stable under option reordering (same-letter rate 37.3 percent, below the 50 percent threshold for deterministic position tracking).
- **A13.09-K15** (reworded: the sources support less). Numbers all match (AUC 0.83 vs 0.92; Sonnet 3.5 0.99 to 0.34; GPT-4o-mini 97.8 to 4 percent; hand-crafted cues near-zero change), but 'has not been measured in any current model' is a universal negative the sources cannot establish, and Meinke et al. show Sonnet 3.5 and Opus 3 sandbag with no goal in the system prompt (0.61 vs about 0.26 accuracy), pursuing a learned helpfulness goal. Corrected claim: In the sources reviewed, no study measured natural (non-instructed) underperformance from low interest or test-awareness. Models can detect tests (AUC 0.83 for Gemini 2.5 Pro vs 0.92 for humans) and underperform when a consequence is written into context (Claude 3.5 Sonnet 0.99 to 0.34 accuracy with a goal, and still sandbagging with no goal given, pursuing a learned helpfulness goal; o1 does so only with a goal) or when the prompt is adversarially optimised (GPT-4o-mini 97.8% to 4%), whereas hand-crafted cues change behaviour little.
- **A13.09-K21** (reworded: the sources support less). Kang et al. report MiMo coverage 32.4 percent under native stopping, 53.3 percent with summary-based continuation and 67.0 percent only with the authors' SCoRe context-management method; the paper calls the impossibility-judgment and stop-burst patterns 'associated' and says their causal contribution remains unresolved, so 'the driver found' is too strong. Corrected claim: A measured LLM analogue of late-run effort decay exists: agents often stop with budget remaining, the share of stop responses grows within one context, and continuing after stopping still yields gains (MiMo coverage 32.4 percent under native stopping, 53.3 percent with summary-based continuation and 67.0 percent with SCoRe context management at 2,000 turns). Summaries that retain 'impossibility' judgments are associated with less productive continuation, but the causal role of that text, versus motivation, is not established.
- **A13.09-K22** (reworded: the sources support less). Inverse scaling (Gema et al.) and overthinking on simple queries (OptimalThinkingBench, 33 models) are confirmed, but no source shows that difficulty-adjusted token curves are 'validated' as an effort index; OptimalThinkingBench only proposes a thinking-token-threshold metric, and Ghosal et al. compare parallel versus extended thinking. Corrected claim: Reasoning length is not a reliable effort-to-accuracy index: longer reasoning lowers accuracy on some tasks (inverse scaling in test-time compute, e.g. DeepSeek R1 from about 70 to 30 percent with five distractors), and thinking models often spend hundreds of tokens on the simplest queries without improving accuracy (OptimalThinkingBench, 33 models). Difficulty-adjusted token metrics have been proposed but not validated as effort measures in the sources reviewed.
- **A13.09-K02** (now single-source: only one opened source, code check).
