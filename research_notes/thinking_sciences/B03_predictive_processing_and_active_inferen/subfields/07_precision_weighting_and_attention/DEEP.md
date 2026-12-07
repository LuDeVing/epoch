# Precision weighting and attention: deep document

*Subfield B03.07. Evidence: evidence_a to evidence_d.jsonl (a01-a27, b01-b26, c01-c25, d01-d21), claims.jsonl (K01-K31), critique.md. Schema parts refer to research_notes/single_agent/SCHEMA.md (G1-G12, S0-S9, O1-O8, section 4b). Overlap with earlier documents in this series (Bayesian brain, predictive coding in general, confidence and calibration, self-consistency and debate) is only linked, not repeated.*

## 1. What it is

Predictive processing says the brain keeps a model of the world and compares what it expects with what arrives. The difference is a prediction error. Precision is the weight placed on that error. It is the inverse of the expected noise (inverse variance). A precise signal gets a big weight. A noisy signal gets a small one.

Three claims sit under this one idea.

1. **Reliability weighting.** Belief updates scale with how reliable the new evidence is. This is plain Bayes. In a Kalman filter it is the Kalman gain. In the Hierarchical Gaussian Filter (HGF) it is a learning rate that equals a ratio of precisions (a13, b11).
2. **Attention as precision.** Attention is the optimised, state-dependent precision of prediction errors (Feldman and Friston 2010, b01; Hohwy 2012, b04). To attend is to turn up the gain on one error channel.
3. **Dopamine as precision.** Dopamine sets the gain of prediction errors on cues that afford action (Friston 2012, a01) and the sharpness of policy choice (Friston 2014, a04). It is related to, and formally distinct from, signalling a reward prediction error (b05, a25).

Claim 1 is standard maths. Claim 2 is a model that reproduces known attention effects by simulation. Claim 3 is a modelling proposal with thin and mixed human data (K01, K29).

Why this matters for our agent. The task note says "code-side evidence weighting only". The agent is a language model in a scaffold. It has no neuromodulators. What transfers is the engineering rule: weight each piece of evidence by its measured reliability, and do the weighting in code. The LLM literature tests this under other names: confidence-weighted voting, process reward models, context filtering, uncertainty-weighted debate. Section 6 covers that. The neuroscience core serves mainly as a source of failure modes. Over-weighting one's own prior leads to perseveration and confident false reports. Under-weighting leads to being pushed around by whatever evidence is shown.

Terms used below.
- **Precision:** inverse variance of a signal. Weight on an error.
- **Sensory precision:** how reliable the incoming data are.
- **Prior precision:** how firmly the current belief is held.
- **Policy precision (gamma):** inverse temperature of the choice rule. How sharp the choice is.
- **Within-question discrimination (WQD):** how often a confidence score ranks a correct answer above a wrong one for the same question (b15).
- **Unsigned error:** the size of surprise, ignoring sign.

## 2. History and theories in depth

**2.1 Roots (before 2010).** Kalman filtering and Bayesian cue combination give the maths: combine two estimates with weights equal to their inverse variances. Predictive coding in cortex (Rao and Ballard 1999; Friston 2005) put error units and prediction units in a hierarchy. Fiorillo, Tobler and Schultz (2003, b25) reported a sustained dopamine ramp that scaled with reward uncertainty. This is the usual starting point for linking dopamine to uncertainty. We did not open it. Others attribute the ramp to averaging of prediction errors (b25, limits).

**2.2 Attention as precision (2010 to 2013).** Feldman and Friston (2010, b01) showed by simulation that one mechanism, optimised precision on prediction errors, reproduces Posner cueing, biased competition, attentional capture and the speed-accuracy trade-off. The match to 29 V4 neurons (Luck 1997) was by eye. There was no fitted human data and no effect size. The paper itself cites behavioural work in which Posner effects arose without explicit knowledge of cue validity (b02: Decaix 2002, learned within 90 trials; Bartolomeo 2007; Risko and Stolz 2010). It names divisive normalisation as an unresolved rival (b03). Hohwy (2012, b04) extended it philosophically and noted that inattentional blindness is hard to fit.

**2.3 Dopamine as precision (2012 to 2014).** Friston et al. (2012, a01-a03, a25) argued that dopamine does not report reward prediction error. It sets the gain on prediction errors for cues that afford action. In simulation, cutting log precision by 50% over 6 steps made the agent slower to switch context after a cue-order reversal at trial 5 of 10. At the lowest level the switch failed completely and the agent kept expecting the old sequence (a02). Friston et al. (2014, a04-a07) tied policy precision gamma to the inverse temperature of a softmax. In a 16-trial limited-offer game, expected precision rose sharply when a high offer appeared (trial 11) and fell when an offer was withdrawn. The authors list seven shared properties with dopamine (a05) and call the anatomy a metaphor (a04). They also say suitable priors can reproduce any cost function, so behaviour alone cannot separate the account from reward prediction error (a25).

**2.4 Splitting precision (2017).** Parr and Friston (2017, a08-a10, a26) split precision in three. Sensory precision (zeta, cholinergic) is expected uncertainty and attention gain. Transition precision (omega, noradrenergic) is volatility, or unexpected uncertainty. Policy precision (gamma, dopaminergic) is confidence in choice. Results are simulations. Precise locations attract gaze. Low-precision locations are skipped, which reproduces the streetlight effect (a09). Higher volatility shortens inhibition of return (a10). A pupil-size test for omega was proposed and not run (a26).

**2.5 Computational psychiatry (2011 to 2018).** The HGF (Mathys 2011, 2014; a13, a14, b11) made precision-weighted learning fittable to trial data. Adams et al. (2013, a11, a12) recast psychosis as aberrant precision. Powers, Mathys and Corlett (2017, a15, a16, d15) found that voice-hearers overweight priors in a conditioned-hallucination task. Cassidy et al. (2018, a17, a18) linked hallucination severity to excess weight on expectations and to striatal dopamine release. Sterzer et al. (2018, a19, a20, a27) reviewed the field and stated that the evidence conflicts. Some studies find weak priors in psychosis, others strong. Hierarchical level and modality matter.

**2.6 Human tests of the precision-weighted error claim (2020 to 2026).** Haarsma et al. (2021, b07-b10) is the cleanest human test. See section 3. Walsh et al. (2020, a21-a23) reviewed the neurophysiology. Many studies show expectation suppression, but a sizeable group fail to replicate. The predicted attention-by-expectation interaction is inconsistent. Marshall et al. (2016, d13) and a preregistered L-DOPA study (2026, d14) left dopamine-as-precision undecided (K29).

**2.7 The same idea in machine learning (2018 to 2026).** Kendall, Gal and Cipolla (2018, c20) learned per-task noise variances and weighted losses by their inverse. Self-consistency (Wang 2023, b12) pooled sampled answers. Kadavath (2022, b17) and Xiong (2024, b16) studied whether model confidence is usable. Taubenfeld (2025, b13-b15, c03, c04) weighted votes by normalised confidence. Active-inference layers for LLM agents (c11-c15) and conceptual frameworks (c22) appeared. Section 6 covers all of these.

**2.8 Competing explanations to keep in view.**
- Reward prediction error and temporal-difference learning explain the same dopamine data (a05, a25).
- Divisive normalisation and biased competition give gain control without an explicit precision variable (b03).
- Adaptation and attention confounds explain some expectation-suppression results (b24).
- The free energy principle is described as unfalsifiable. Only process theories such as precision-weighted predictive coding can fail (b05, b06).
- A static weight table might do as well as inferred precision (b03 relevance). This is testable in our setting.

## 3. Core findings with exact numbers

Status key: **E** established (two or more independent sources, replicated or standard maths); **S** single source; **C** contested; **Sim** simulation only.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Humans learn more from precise than from noisy prediction errors; superior frontal cortex codes unsigned PE scaled by precision | Dopamine study N=59 (placebo, bromocriptine, sulpiride); psychosis study N=74 (20 first-episode, 30 controls, 24 at-risk); fMRI combined N=133. Unsigned x signed PE interaction F(1,10763)=51.7, p<0.0001. Pearce-Hall model with precision-weighted PEs won in all drug groups | Haarsma 2021 (b07) | S (two samples, one lab). Numbers provisional: an erratum (online 2020-10-14) could not be read (d12) |
| Dopamine drugs change that precision weighting | Medication x precision F(2,56)=4.025, p=0.023. Placebo vs sulpiride F(1,37)=6.740, p=0.013. Placebo vs bromocriptine: no group effect F(1,37)=1.17, no interaction F(1,37)=0.172. dACC trend only p=0.069 | Haarsma 2021 (b08) | C. Antagonist effect, agonist null |
| Signed (valence) PE precision weighting in midbrain and striatum did not replicate | "In contrast to our previous work, we did not observe significant precision-weighting of signed prediction errors" | Haarsma 2021 (b09) | Failed replication by the same group |
| Psychosis: weaker precision weighting | FEP vs controls T=3.38, p=0.035 (small-volume corrected). Positive symptoms r=-0.33, p=0.032, but p=0.3 controlling for group. Schizotypy Rho=-0.23, p=0.034, n=86 | Haarsma 2021 (b10) | S. Small groups |
| Conditioned hallucinations from overweighted priors | Four groups, N about 59 (15, 14, 15, 15). Rate F(1,55)=19.59, p=5.82e-5. Prior weight nu F(1,55)=13.96, p=4.45e-4. Cerebellar vermis T(57)=2.05, p=0.045 (this is the p=0.045 once wrongly paired with F(1,53)=6.50) | Powers 2017 (a15, a16, d15) | E (replicated, see next row) |
| Same effect at larger N | Kafadar N=458 (249 hallucinators, 209 not); state-sensitive, tracks severity over time. Benrimoh N=88, also lower sensory precision. Leptourgos: prior overweighting linked to lower anterior insula glutamate | Kafadar 2022, Benrimoh 2024, Leptourgos 2022 (d16-d18) | E for prior overweighting; the sensory-precision part is S |
| Dopamine release and weight on expectations | 30 healthy: 13 (43.3%) significant context effect (9 assimilators, 4 contrasters; permutation baseline 4.7%). Patients: hallucination severity vs associative striatal dopamine release rho=0.74, p=0.015, n=10 | Cassidy 2018 (a17, a18) | C. Small, some contrasters |
| Dopamine pharmacology separates three uncertainty computations | N=128, three antagonists plus placebo, HGF. Noradrenaline: learning of unexpected change. Acetylcholine: chance vs context switch. Dopamine: response use of uncertainty | Marshall 2016 (d13) | S. Weakens "dopamine = gain on sensory PE" |
| Preregistered L-DOPA study mostly null | N=75 (32 women). No overall drug effect on exploration or perseveration. Effects depend on working memory. Pooled with earlier male-only study (N=74): more uncertainty-dependent value weighting | 2026 study (d14) | S. Not about precision of PEs |
| Attention-expectation interaction predicted by precision account is inconsistent | Some studies match; others find suppression abolished without attention, or equal boost for predicted and unpredicted stimuli (Garrido 2018) | Walsh 2020 (a21, a22) | C |
| Dopamine depletion in model: perseveration | Log precision cut 50% over 6 steps; at lowest level the context switch never happens | Friston 2012 (a02) | Sim |
| Policy precision tracks expected value | 16-trial game; precision jumps when a high offer appears (trial 11) | Friston 2014 (a04, a05) | Sim |
| HGF parameters recoverable under noise | Four inversion methods all recovered parameters; variational Bayes best mix of efficiency and information | Mathys 2014 (b11) | E for the maths; not proof the brain does it |
| Raw-probability weighting does not beat plain vote | PaLM-540B GSM8K: greedy 56.5, plain majority 74.4 (+17.9), normalised weighted sum 74.1, unnormalised 59.9, weighted average 22.1. MultiArith 94.7 to 99.3 | Wang 2023 (b12, b22, c05) | E |
| Normalised confidence-weighted voting beats plain vote | 9 models, 4 datasets (MMLU, MATH, GSM8K, BBH). Cost cut 41% at budget 5, 46% at budget 10 (plain SC needs 18.6 samples to match 10). Accuracy gain at 10 samples 1.1% to 1.6% with P(True). Gemma2-9B MATH: 8 CISC samples beat 30 SC samples | Taubenfeld 2025 (b13, c03) | S |
| Normalisation matters | Cost cut with vs without normalisation at budget 10: P(True) 46% vs 32%; response prob 31% vs 24%; verbal 0-100 30% vs 20% | Taubenfeld 2025 (b14) | S |
| Within-question discrimination predicts usefulness, calibration does not | Verbal binary ECE-t 0.005, WQD 52.2%, cost cut 10%. Verbal 0-100: 0.046, 56.1%, 30%. Response prob: 0.090, 59.0%, 31%. P(True): 0.030, 62.3%, 46% | Taubenfeld 2025 (b15, c04) | S (four points) |
| Verbal confidence is overconfident and a weak failure predictor | Five LLMs, verbal confidence mostly 80-100%; GPT-4 mean AUROC 62.7%; white-box vs black-box AUROC 0.522 vs 0.605 | Xiong 2024 (b16, c07) | C (vs Tian) |
| For RLHF models verbal confidence beats token probabilities on calibration | ECE cut by over 50% relative (ChatGPT, GPT-4, Claude 2; three datasets) | Tian 2023 (b18) | C |
| Reasoning models verbalise confidence better | 6 reasoning models, 6 datasets: better calibration than non-reasoning counterparts in 33 of 36 settings | Yoon 2025 (d19) | S |
| Large models calibrated on multiple choice and true/false; P(True) informative | 52B model, five tasks; conditioning on P(True)>0.5 raises accuracy on each; "None of the above" harms calibration | Kadavath 2022 (b17, c06) | E (two views of one paper plus later work) |
| Semantic clustering beats token entropy | 30B OPT on TriviaQA and CoQA; entailment check 92.7% (TriviaQA) and 95.5% or 95.3% (CoQA; the paper disagrees with itself) on 300 hand-labelled generations | Kuhn 2023 (b19) | S |
| Step-level verifier beats outcome reward and majority vote | MATH best-of-1860: process reward 78.2, outcome reward 72.4, majority 69.6 | Lightman 2023 (b20) | S. Trained verifier |
| Local confidence beats global mean confidence | AIME 2025, GPT-OSS-120B: DeepConf@512 99.9% vs cons@512 97.0% vs pass@1 91.8%; up to 84.7% fewer tokens | Fu 2025 (c19) | S |
| Confidence-weighted debate: small gain with real signals | Mistral-7B 3 agents x 3 rounds: standard 0.53; real entropy metrics 0.54-0.55; oracle metric 0.57 (prompt), 0.64, 0.67 (attention). Llama-3-8B: standard 0.63, real 0.63-0.64. Gain vs AUROC slope 0.59 (Attn-All), 0.45 (Attn-Others), 0.17 (prompt). Mean token AUROC 0.627 | DebUnc (c01, d01) | S. Needs attention access |
| ReConcile weighted vote | StrategyQA: max-confidence 74.7+-2.1, majority 77.1+-1.3, weighted 79.0+-0.5. Other weight schemes 0.76/0.78/0.79 (StrategyQA) and 0.83/0.84/0.85 (GSM8K). Diversity ablation costs 6.8 points. On GSM8K ReConcile 85.3 vs 9-way SC 85.7 | Chen 2024 (c02, d02) | C. Gain mostly from model diversity |
| Debate does not beat self-consistency at equal responses | GSM8K GPT-3.5: SC 88.2 vs debate 83.0 at 9 responses | Huang 2024 (d03) | E (G9) |
| Self-correction without external signal hurts | GPT-4 GSM8K 95.5 to 91.5 to 89.0; GPT-3.5 CommonsenseQA 75.8 to 38.1 | Huang 2024 (d03) | E (G2) |
| Irrelevant context cuts accuracy | At most 18% of solved problems stay solved under every irrelevant-sentence type; SC with 20 samples adds more than 11 points; best macro accuracy after SC 45% | Shi 2023 (c16) | E |
| Position bias in context | GPT-3.5-Turbo closed-book 56.1%; middle-position evidence can fall below that (45.6% in the figure text) | Liu 2024 (c17) | E (2023 models) |
| Relevance filter recovers the loss | LLaMA-2-70B-chat factual QA with opinion: baseline 62.8, oracle 82.0, System 2 Attention 80.3, one-pass variant 71.7. GSM-IC about +12 (random) and +10 (in-topic) points; plain "ignore it" no consistent gain | Weston 2023 (d06) | S |
| LLMs adopt wrong context over a correct prior | Context bias / prior bias / accuracy: Claude Opus 0.157/0.021/0.743; GPT-4o 0.304/0.021/0.615; GPT-3.5 0.313/0.028/0.539. Prior-confidence threshold rule: accuracy 75.4% vs 57.5% random at equal prior bias | ClashEval (d04) | S |
| Prompt-supplied credibility is not used without training | Strong models showed limited sensitivity; fine-tuning with gold labels raised exact match 14.4% on average (7B) | Pan 2024 (d05) | S |
| Agent step confidence | HotpotQA: verbal AUROC 0.591, step-index baseline 0.562, prefix product 0.630. 3-step finishes succeed 0.771; six-step limit 0.133. One ALFWorld AUROC 0.293. Twelve paired differences, five exclude zero, none survive Holm | Lin 2026 (c08) | S preprint |
| Trajectory features | HTC AUROC 0.644 (HLE) to 0.816 across 8 sets; within one task AUROC 0.60 vs 0.74 pooled; untrained step confidence 0.46-0.58 | d09, d10, d11 | S (preprints) |
| Prompted critics vs trained PRMs | ProcessBench average F1: o1-mini 87.9, QwQ-32B 71.5, GPT-4o 61.9; Llama-3-8B GSM8K 13.1 | Zheng 2024 (d07) | S |
| Self-calibrated confidence saves samples | Llama-3.1-8B, MathQA: 39.8% to 94.2% fewer samples at equal accuracy; best-of-N at 16: 81.0 to 83.6 | Huang 2025 (d20) | S. Needs training |
| Learned inverse-variance loss weights | Tiny CityScapes IoU: single task 59.4, equal weights 62.8, uncertainty weights 63.4 | Kendall 2018 (c20) | S. Training only |
| Differential attention | Matches Transformer quality at about 65% of size; better key-information retrieval | Ye 2025 (c18) | S. Needs training |

## 4. Mechanisms and models

Each mechanism is written so it can be coded.

**4.1 Inverse-variance fusion.** Two estimates m1 and m2 with variances v1 and v2 combine as m = (m1/v1 + m2/v2) / (1/v1 + 1/v2). The weight on each is its precision p = 1/v. A Kalman gain is the precision of the new data over the total precision. Adams et al. (a11) note a t-statistic is a prediction error weighted by its precision. Overstating data precision gives false positives.

**4.2 Precision-weighted update (HGF, one level).** Keep a belief mu with variance sigma2. New data x arrives with noise variance s2.
- prediction error: delta = x - mu
- learning rate: alpha = sigma2 / (sigma2 + s2)
- update: mu <- mu + alpha * delta
- variance: sigma2 <- (1 - alpha) * sigma2, then add a volatility term so old beliefs loosen over time.

Learning rate rises when the prior is vague or the data are precise. For binary outcomes the HGF uses a logistic form with the same structure (a13, b11). A third level tracks the volatility of the association (Powers' x3, a16). Parameters were recoverable under noise by four fitting methods (b11). This was never run on text. It works for any numeric evidence stream: tool outputs, test pass rates, retrieval scores.

**4.3 Pearce-Hall style dual weighting.** Haarsma's winning model (b07) scales the update by both a signed error and an unsigned-surprise term, each weighted by outcome precision. Code form: alpha_t = k * alpha_{t-1} + (1 - k) * |delta_{t-1}|, then scale by 1 / s2. Large recent surprise raises the learning rate. Precise outcomes raise it more.

**4.4 Three precisions, three weights (Parr and Friston, a08).**
- Sensory precision zeta: how reliable one reading is. Code: per-source running variance of past outcomes.
- Transition precision omega: how fast the world changes. Code: rate of change of recent errors. Sets how soon to re-check stale evidence (a10). High volatility means a shorter time before a second look.
- Policy precision gamma: sharpness of choice. Code: softmax temperature over candidate answers (a04). Set it from observed agreement and check results, not by hand (a07).

**4.5 Confidence-weighted vote (CISC, b13-b15).**
1. Draw N answers, each with a confidence c_i (P(True), response probability, or verbal 0-100).
2. Within the question, w_i = softmax(c_i / T) over the N samples. T is tuned on a held-out 10% per model and confidence method.
3. Score each distinct answer by the sum of weights of samples giving it. Pick the maximum.

Plain voting is the limit T to infinity. Unnormalised raw probability fails (b12). Choose the confidence source by WQD on a dev set, not by calibration error (b15).

**4.6 Local-confidence trace filtering (DeepConf, c19).** Score a trace by its weakest segment: the lowest group confidence, or the last-segment confidence, not the mean. Drop the worst traces, or stop a trace early when its running group confidence falls under a threshold. Vote over the rest. Needs logprobs. The authors warn that overconfident wrong traces hurt.

**4.7 Semantic clustering (b19).** Cluster answers by meaning with a bidirectional entailment check. Use the cluster mass or entropy as the weight. This is code-side and matches agreement counting.

**4.8 Prior-versus-evidence clash rule (d04).** If the prior answer's token probability is above a threshold and the retrieved evidence looks implausible, flag a clash and test before updating. In ClashEval it lifted accuracy 14% and cut context bias 20%, while prior bias rose from 2% to 8.5%. A blanket "keep the prior" would swap one failure for another.

**4.9 Relevance filter before reasoning (System 2 Attention, d06).** Pass 1: rewrite the context to keep only the parts relevant to the question. Pass 2: answer from the rewritten text. Cost: one extra generation that copies the context. Telling the model to ignore distractors did not help consistently.

**4.10 Source-reliability record.** Keep per source: hits, misses, a running variance. Use it to rank, order, or drop evidence in code. Prompt-supplied credibility tags are mostly ignored (d05). Reliability should come from tracked outcomes, as in the Posner results where weights were learned implicitly (b02).

**4.11 Information-gain gate for asking (c11, c14, c15).** Ask or probe only if expected uncertainty reduction exceeds token cost. SAGE-Agent used expected value of perfect information over tool parameters: 7 to 39% more coverage and 1.5 to 2.7 times fewer questions (c14). A prompt-only split of action uncertainty from request uncertainty (u) raised clarification F1 by 73% over ReAct+UE on ALFWorld-Clarification (c15, benchmarks built by the author).

**4.12 Training-time versions (outside the scaffold).** Uncertainty-weighted losses (c20), differential attention (c18), credibility fine-tuning (d05), outcome-grounded confidence RL (d11), self-calibration (d20), generative verifiers (d08). Listed so they are not mistaken for scaffold options.

## 5. What holds up

**5.1 Replications and meta-analyses.**
- Strong-prior hallucination effect: replicated three times at larger N (d16 N=458, d17 N=88, d18). Held in a state-sensitive form. Best-supported human result in this subfield.
- Unsigned-PE precision weighting: replicated across two samples in one paper (b07: 59 and 74 people). No independent-lab replication found.
- Signed-PE precision weighting in midbrain and striatum: failed in the authors' own follow-up (b09).
- Dopamine drug effects on precision: partial (b08). Antagonist yes, agonist no. dACC only a trend.
- Self-consistency gain over greedy decoding: large and general in 2022-era models (b22: +17.9 on GSM8K, +4.6 MultiArith, +12.5 AQuA, +7.6 SVAMP, +1.7 CSQA, +3.5 ARC-c).
- No meta-analysis of dopamine-as-precision exists. We found none. The only large-N items are Marshall N=128 (d13) and Kafadar N=458 (d16, which is about priors, not dopamine).

**5.2 Failures, nulls, and corrections.**
- Raw-probability weighting of LLM samples does not help (b12).
- Confidence-weighted debate with real signals: 1 to 2 points, inside confidence intervals (d01). Weighted vote in ReConcile adds 1 to 3 points and the interval overlaps (d02).
- Debate loses to plain voting at equal responses (d03).
- Preregistered L-DOPA: no overall effect (d14).
- Step-index baseline matches agent self-confidence (c08).
- Powers 2017 statistic: the F(1,53)=6.50, p=0.045 pairing was a transcription merge. The headline test is F(1,55)=19.59 (d15).
- Kuhn 2023 gives 95.5% and 95.3% for the same figure in different places (critique item 9).
- A Haarsma erratum exists (Mol Psychiatry 2021;26:5334; online 2020-10-14). We could not read what it changed (d12). Treat Haarsma numbers as provisional.

**5.3 Moderators and boundary conditions.**
- Confidence extraction method: P(True) 46% cost cut, response probability 31%, verbal 0-100 30%, verbal binary 10% (b13).
- Normalisation within the question: 46% vs 32% for P(True) (b14).
- Temperature of the weights: must be tuned per model and per dataset (b13).
- Signal quality: debate gain scales with the AUROC of the uncertainty metric (slope 0.59 with attention scaling, 0.17 in the prompt; d01).
- Format: calibration holds for multiple choice and true/false and breaks when an option becomes "None of the above" (c06). RLHF models need temperature tuning (b17).
- Model type: reasoning models give better verbal confidence in 33 of 36 settings (d19). Prompted step critics only work with strong reasoning models (d07).
- Task level versus attempt level: trajectory confidence is partly a difficulty detector (AUROC 0.74 pooled, 0.60 within task; d10; d11).
- Human samples: assimilators 9 of 30, contrasters 4 of 30 (a18). One global weight can reverse sign. Sex and working memory moderate dopamine drug effects (d14).
- Hierarchy level: lower and higher levels can move in opposite directions with compensatory feedback (a27).

**5.4 Interventions that worked.**
- Normalised confidence weighting: 41 to 46% fewer samples (b13).
- Trace filtering by local confidence: 99.9 vs 97.0 on AIME 2025 with up to 84.7% fewer tokens (c19).
- Separate relevance-filter pass: 62.8 to 80.3 on factual QA, about +10 to +12 on GSM-IC (d06).
- Prior-confidence threshold: 57.5 to 75.4 at equal prior bias (d04).
- Step-level verifier (trained): 78.2 vs 69.6 (b20).
- Self-consistency with 20 samples on distracted math: more than +11 points (c16).
- Gating revisions on an external signal (implied by d03; matches G2).

**5.5 Interventions that did not work.**
- Telling the model to ignore irrelevant text (c16, d06).
- Prompt-supplied credibility tags (d05).
- Writing confidence into the debate prompt (slope 0.17; d01).
- Intrinsic self-correction (d03).
- Raw token probability as weight (b12).
- Calibration as the selection criterion for a weight (b15).
- Entropy-coupled dynamic precision in a simulated reversal task did no better than static precision (c13, simulation by construction).

## 6. Language models

No study tests the active-inference definition of precision, a gain on prediction errors in a hierarchy, inside an LLM (critique, weak spots). The LLM work tests code-side or model-side analogues. The papers fall into groups.

**6.1 Confidence as weight over sampled answers.**
- PaLM-540B (2022-era): raw probability is useless as a weight. Normalised weighting equals plain vote (74.1 vs 74.4 on GSM8K; b12).
- Nine open models (CISC, 2025): normalised P(True) weighting cuts samples 41% to 46% and adds about 1 point of accuracy at fixed budget (b13). All gains are in samples, not in total tokens including the confidence call.
- Llama-3.1-8B with trained single-pass confidence: 39.8% to 94.2% fewer samples (d20). Self-certainty with Borda voting beats plain voting (d21). Both need logits or training.
- GPT-OSS-120B (DeepConf): +2.9 points over majority vote on AIME 2025, fewer tokens (c19).
- No frontier-model, token-matched test exists (critique gap 1, still open).

**6.2 Quality of the confidence signal.**
- Verbal confidence clusters at 80-100% and predicts failure weakly (b16, c07).
- RLHF models verbalise better than they use token probabilities for calibration (b18). But calibration is not the property that makes a weight useful (b15).
- Reasoning models verbalise better (d19, 33 of 36).
- Untrained step confidence in long agent runs is near chance (0.46 to 0.58; d11). Own confidence did not beat step count (c08).
- The ranking of these signals on our answer types is unknown.

**6.3 Weighting inside multi-agent systems.**
- DebUnc: attention scaling beats prompt text, but with real metrics (AUROC about 0.62) gains stay within the interval for 7-8B models (c01, d01).
- ReConcile: +1 to 3 points from weights, more from diversity (c02, d02).
- Equal-response plain voting beats debate (d03). This supports G9.

**6.4 Attention gating failures.**
- One irrelevant sentence cuts math accuracy (c16). At most 18% of solved items survive all types.
- Position bias: middle-placed evidence is used worst (c17). Both are 2023 results on older models. Newer long-context models partly reduce the effect (c17 limits).
- A code-side relevance filter recovers most of the loss (d06, LLaMA-2-70B-chat).

**6.5 Prior-versus-evidence balance.**
- Models adopt wrong retrieved content over a correct prior at 0.157 (Claude Opus) to 0.313 (GPT-3.5) (d04). Over-trust of the prior is only 0.021 to 0.037. The dominant failure is a weak prior, the opposite of the hallucination story in humans.
- Revision is also over-trusted: GPT-4 GSM8K 95.5 to 89.0 after two rounds of intrinsic self-correction (d03).
- Prompt-supplied credibility is not used without fine-tuning (d05).

**6.6 Active-inference scaffolds.**
- c11: frontier models (GPT-5, GPT-4.1, Gemini 2.5 Pro, Claude Sonnet 4.5, others) shrink uncertainty each turn but ask more questions than the oracle. Prompt autocompletion: 0.375 compliance vs 0.0417 for baseline (24 held-out tasks; 219 vs 112 tokens).
- c12: precision is a fixed hyperparameter (gamma 8.0, alpha 16.0); no benchmark.
- c13: simulation only; the profile model wins partly by construction.
- c14, c15: question selection by information gain helps (7 to 39% coverage; F1 +73%), and the inference-time part is code only.
- c21, c22 contribute nothing measured. Do not cite c22 as evidence.

**6.7 Step verification.**
- Trained PRM: 78.2 vs 69.6 majority at 1860 samples (b20).
- Prompted critics: o1-mini F1 87.9, QwQ 71.5, GPT-4o 61.9; small models poor (d07). Cost per critique is high.

**6.8 What changed results, by how much (summary).**
- Normalisation: +14 points of cost cut for P(True) (46 vs 32).
- Confidence source: 10% to 46% cost cut.
- Attention scaling versus prompt text: slope 0.59 vs 0.17.
- Relevance filter: +10 to +17.5 points depending on task.
- Prior threshold: +17.9 points at equal prior bias.
- Model type: verbal calibration better in 33 of 36 settings for reasoning models.

## 7. What our agent should take

Status: [E] established, [S] single source, [C] contested. "Schema part" is where it would sit. All "Add now" items are code-side and add no extra model calls.

### Add now (established)

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| A1 | When votes are weighted, normalise within the question. Never weight by raw sequence probability. Default stays the plain agreement count. | G5, S7 | [E] | b12, b22, c05, K08 |
| A2 | Do not use the agent's own step or trajectory confidence to stop, escalate or choose among attempts. Compare any such signal with a step-index baseline first. Extends 4b "verbal confidence to stop". | G10 note, 4b | [E] | c08, d09, d10, d11, K13; b16, c07 |
| A3 | Context hygiene: code removes irrelevant material, puts key evidence at the start or end of the prompt, and keeps the context short. Telling the model to ignore distractors is not enough. | S1 (input hygiene), G11 | [E] for the failure; fix is [S] | c16, c17, d06, K18 |
| A4 | A revision needs an external or agreement signal. This confirms G2 and G9 with new numbers. | G2, G9 | [E] | d03, d01, K25 |
| A5 | Weighting errors can run both ways. Check for over-trust in the agent's own prior (confident false report) and for under-trust (drops a correct prior for wrong evidence). Keep a threshold, not a blanket rule. | G3/S4 | [E] as phenomenon | d15-d18, d04, a19, K30 |
| A6 | Per-source reliability comes from tracked outcomes in code (hit rate, running variance), never from a number the model is told. | memory (class record) | [E] for direction; benefit untested | d05, b02, a13, K07, K22 |

A6 is the weakest of the six. The maths is established (K07). The claim that it helps our agent is not. It stays here only as a logging requirement (cheap). The update rule itself is in Test first.

### Test first

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| T1 | CISC-style normalised confidence vote against plain majority at equal total tokens (confidence call counted) | S7 SELECT | [S] | b13, b14, c03, d20, d21, K09, K31 |
| T2 | Choose the confidence source by within-question discrimination on a dev set, not calibration | S0/S7 | [S] | b15, c04, K10 |
| T3 | Relevance-filter pass before reasoning, against no filter, at equal tokens | S1 | [S] | d06, c16, K26 |
| T4 | Prior-confidence clash flag before accepting tool or retrieval output that contradicts a confident prior | S4/S5 | [S] | d04, K23 |
| T5 | Reliability tags in prompt vs the same evidence ranked or filtered by code | S1/memory | [S] | d05, K22 |
| T6 | HGF-style precision-ratio update of per-source trust vs a fixed update rule | memory (class record) | [S] | a13, b11, b07, K02, K07 |
| T7 | Trajectory confidence for routing and budget only (G12), not for picking attempts | S6, G12 | [S] | d09, d10, K27 |
| T8 | Local weakest-segment confidence as a stop rule for sampled attempts | S3/S7 | [S] | c19, K16 |
| T9 | Prompted step verifier on a few high-stakes steps | S8 | [S] | d07, b20, K28 |
| T10 | Reasoning-model verbal confidence as weight, against token and agreement sources | S7 | [C] | d19, b16, b18, K11 |
| T11 | Meaning-cluster mass as vote weight | S7 | [S] | b19, K14 |
| T12 | Expected-information-gain gate for clarification and tool probes | S1/S6 | [C] | c11, c14, c15, K19 |

Not recommended, and why. Confidence-weighted debate (G9; d01, d02, d03). Dopamine or neuromodulator analogies as design rules (K01, K29). Attention-as-precision as a mechanism (K05). Training-time items (c18, c20, d05 fine-tuning, d11, d20). Items T1-T12 are not added to SCHEMA.md until their tests pass.

## 8. Concrete tests on our bench

All arms get the same total tokens. The cost of any confidence call, filter pass or verifier call is subtracted from the sample budget of that arm. Use at least 100 items per type and three seeds, with paired comparison and a 95% interval.

| Test | Item type | Arms (equal tokens) | Metric | Expected effect |
|---|---|---|---|---|
| T1 | Single-answer reasoning items with exact answers (math, short logic) | (a) plain majority of N; (b) normalised P(True) weighted vote of N minus the tokens of the confidence calls; (c) normalised verbal 0-100 | Accuracy at the fixed budget | +0 to 1.5 points at best. About 1 point is plausible from CISC. A loss is likely if the confidence call eats more than about 20% of the budget |
| T2 | Same items, dev split of 100 | Compute WQD and ECE for P(True), verbal, response probability, agreement share | WQD; rank correlation with T1 gain | Highest-WQD source wins T1. ECE does not predict the winner |
| T3 | GSM-IC style items and our own evidence bundles with 20% to 50% distractors | (a) plain; (b) "ignore irrelevant" instruction; (c) separate filter pass then solve | Accuracy; tokens used | +5 to +10 points for (c) on older-style distractors; smaller on frontier models. (b) near zero |
| T4 | Items with a retrieved or tool-supplied fact, half correct and half planted wrong | (a) accept evidence; (b) accept if plausibility check passes; (c) clash flag when prior confidence is high | Accuracy; context bias; prior bias | Context bias falls; prior bias rises a few points. Net gain positive only if prior confidence has WQD above about 0.6 |
| T5 | Multi-source evidence tasks with known source reliabilities (0.9, 0.7, 0.5) | (a) prompt tag "source reliability 0.7"; (b) code ranks and orders evidence by reliability; (c) code drops sources below 0.6 | Accuracy; tokens | (b) beats (a) by a few points. (c) risks losing needed facts |
| T6 | Streams of tool outputs with drifting noise (switch noise level mid-run) | (a) fixed trust; (b) trust updated by precision ratio; (c) simple running accuracy | Accuracy before and after the switch; trials to recover | (b) recovers faster after a change. Equal on stationary streams |
| T7 | Long agent tasks (10 to 50 steps) | (a) fixed budget; (b) budget routed by early trajectory confidence; (c) routed by step count | Success per token | (b) minus (c) near zero unless trajectory AUROC exceeds the step-count baseline by 0.05 |
| T8 | Reasoning items with logprobs | (a) majority of N; (b) majority after dropping lowest-confidence traces; (c) early stop at low confidence | Accuracy per token | Fewer tokens at equal accuracy. Gain depends on logprob access. Check for confident wrong traces |
| T9 | Multi-step math or code with a check | (a) majority vote; (b) prompted verifier on the 2 to 3 costliest steps; (c) verifier on all steps | Accuracy at equal tokens | (b) beats (c) in value per token. Weak models see no gain |
| T10 | Same items as T1 | Weights from verbal (reasoning model), token probability, agreement share | WQD and accuracy at equal tokens | Reasoning-model verbal confidence ahead of non-reasoning verbal; ranking against token sources unknown |
| T11 | Open-answer questions | (a) string-match vote; (b) meaning-cluster vote; (c) cluster-mass weighted | Accuracy | (b) over (a) when answers vary in form. No change on numeric answers |
| T12 | Underspecified tasks (half missing a parameter) | (a) never ask; (b) always ask; (c) ask only when expected gain beats token cost | Success; questions asked; tokens | (c) matches (b) with fewer questions |

Checks for all tests. Log the confidence AUROC per run. If the signal AUROC is below about 0.62, expect no gain from weighting (d01). Run T1 and T2 on the answer types the agent actually sees.

## 9. What does not transfer, and why

- **Neuromodulators.** Dopamine, noradrenaline and acetylcholine mappings are simulation and analogy. The best human data are mixed (b08, d13, d14). An LLM has none of these systems. Do not build on them.
- **Precision as a gain on prediction errors in a hierarchy.** A language model has no explicit error units. Transformer attention is not a precision weight (c22 is conceptual only). Differential attention (c18) changes attention inside the network and needs training.
- **Attention-expectation interaction.** The neural claim is inconsistent (a22). It gives no support to an agent rule.
- **Active-inference generative models.** They need known states and transitions (a07). A language agent does not have them.
- **Training-time weighting.** Uncertainty-weighted losses (c20), credibility fine-tuning (d05), outcome-grounded confidence RL (d11), self-calibration (d20), generative verifiers (d08), PRM training (b20) are outside a scaffold-only design.
- **Logit-based methods on API-only models.** Self-certainty (d21), DeepConf (c19) and response probability (b13) need logprobs. Not all frontier APIs expose them.
- **Attention-scaling debate (DebUnc).** Needs model internals, and G9 already excludes debate.
- **Human clinical samples.** Psychosis findings come from groups of about 15 per cell (a15) and from general-population samples (d17). They tell us which failures exist, not how large they are in an LLM.
- **2022-2023 LLM numbers.** PaLM-540B, text-davinci-003, GPT-3.5, 7B-8B open models. Transfer to frontier models is untested for nearly every number in section 3.
- **Simulation wins.** c13 and the Friston simulations reproduce effects they were designed around.
- **Pupil, EEG and fMRI predictions.** Not applicable to an agent (a26).

## 10. Open questions

1. At equal total tokens including the confidence call, does normalised confidence weighting still beat plain majority on frontier models? (critique gap 1, open)
2. Which confidence source has the best within-question discrimination on our answer types, and is it stable across prompt formats? (gap 2, partly)
3. Does trajectory confidence over 10 to 50 steps help any decision beyond routing? (gap 3)
4. Can a prompted verifier match a trained PRM's advantage at low token cost? (gap 4)
5. Is there a preregistered test with N above 100 that separates dopamine-as-precision from reward prediction error? What did the Haarsma erratum change? (gap 5, open)
6. Does a relevance filter beat plain reasoning at equal tokens on frontier models, and does it fix the middle-position loss? (gap 6)
7. Does a precision-ratio (HGF-style) update of source trust beat a fixed rule for tool outputs of varying noise? (gap 7, open)
8. Does confidence-weighted debate hold up with frontier models? G9 argues it should not be used anyway. (gap 8)
9. Do LLM agents over-weight their own prior in some settings? The data so far show the opposite failure (d04), but the long-horizon case is unmeasured. (gap 9)
10. Is a fixed weight table as good as inferred precision (the divisive-normalisation rival, b03)? Not tested anywhere.
11. Does the prior-clash threshold survive when the prior confidence comes from a prompt rather than logits?
12. Do the 2026 agent-confidence preprints (c08, d09-d11) hold up after peer review?

## 11. Sources

[V] opened and read this session by the evidence agents (abstract-only reads are marked). [M] snippet only, or not opened. Evidence ids are in brackets.

**Neuroscience and theory**
- [V] Friston et al. (2012) Dopamine, affordance and active inference. https://pmc.ncbi.nlm.nih.gov/articles/PMC3252266/ [a01-a03, a25]
- [V] Friston et al. (2014) The anatomy of choice: dopamine and decision-making. https://pmc.ncbi.nlm.nih.gov/articles/PMC4186234/ [a04-a07]
- [V] Parr and Friston (2017) Uncertainty, epistemics and active inference. https://pmc.ncbi.nlm.nih.gov/articles/PMC5721148/ [a08-a10, a26]
- [V] Adams et al. (2013) The computational anatomy of psychosis. https://pmc.ncbi.nlm.nih.gov/articles/PMC3667557/ [a11, a12]
- [V] Adams, Shipp, Friston (2013) Predictions not commands. https://pmc.ncbi.nlm.nih.gov/articles/PMC3637647/ [a24]
- [V] Mathys et al. (2011) A Bayesian foundation for individual learning under uncertainty. https://pmc.ncbi.nlm.nih.gov/articles/PMC3096853/ [a13, a14]
- [V] Mathys et al. (2014) Uncertainty in perception and the HGF. https://www.frontiersin.org/articles/10.3389/fnhum.2014.00825/pdf [b11]
- [V] Feldman and Friston (2010) Attention, uncertainty, and free-energy. https://www.frontiersin.org/articles/10.3389/fnhum.2010.00215/pdf [b01-b03]
- [V] Hohwy (2012) Attention and conscious perception in the hypothesis testing brain. https://www.frontiersin.org/articles/10.3389/fpsyg.2012.00096/pdf [b04]
- [V] Wikipedia, Free energy principle (accessed 2026; first 100,000 of 110,430 characters). https://en.wikipedia.org/wiki/Free_energy_principle [b05, b06]
- [V] Sterzer et al. (2018) The predictive coding account of psychosis. https://pmc.ncbi.nlm.nih.gov/articles/PMC6169400/ [a19, a20, a27]
- [V] Walsh et al. (2020) Evaluating the neurophysiological evidence for predictive processing (PMC text). https://pmc.ncbi.nlm.nih.gov/articles/PMC7187369/ [a21-a23]
- [M] Walsh et al. (2020) publisher page, blocked. https://nyaspubs.onlinelibrary.wiley.com/doi/10.1111/nyas.14321 [b24]
- [M] Kok et al. (2012) Attention reverses the effects of prediction (conference abstract record only). https://europepmc.org/article/PMC/PMC5393768 [b23]
- [M] Fiorillo, Tobler, Schultz (2003) Discrete coding of reward probability and uncertainty by dopamine neurons. https://www.science.org/doi/10.1126/science.1077349 [b25]
- [M] Moran et al. (2011) An in vivo assay of synaptic function. https://doi.org/10.1016/j.cub.2011.06.054 [c25]
- [M] Feldman and Friston DOI record. https://doi.org/10.3389/fnhum.2010.00215 [c23]
- [M] Mathys 2011 DOI record. https://doi.org/10.3389/fnhum.2011.00039 [c24]

**Human tests**
- [V] Haarsma et al. (2021) Precision weighting of cortical unsigned prediction error signals. https://www.nature.com/articles/s41380-020-0803-8.pdf [b07-b10]
- [V] Haarsma et al. (2021) Correction (erratum page; changed content not readable). https://www.nature.com/articles/s41380-020-00919-9 [d12]
- [V] Powers, Mathys, Corlett (2017) Pavlovian conditioning-induced hallucinations (author manuscript). https://pmc.ncbi.nlm.nih.gov/articles/PMC5802347/ [a15, a16, d15]
- [M] Powers et al. Science page. https://www.science.org/doi/10.1126/science.aan3458 [b26]
- [V] Cassidy et al. (2018) A perceptual inference mechanism for hallucinations linked to striatal dopamine. https://pmc.ncbi.nlm.nih.gov/articles/PMC5820222/ [a17, a18]
- [V, abstract] Kafadar et al. (2022). https://pubmed.ncbi.nlm.nih.gov/35843743/ [d16]
- [V, abstract] Benrimoh et al. (2024). https://pubmed.ncbi.nlm.nih.gov/37830405/ [d17]
- [V, abstract] Leptourgos et al. (2022). https://pubmed.ncbi.nlm.nih.gov/35199836/ [d18]
- [V, abstract] Marshall et al. (2016) Pharmacological fingerprints of contextual uncertainty. https://pubmed.ncbi.nlm.nih.gov/27846219/ [d13]
- [V, abstract] Preregistered L-DOPA exploration-exploitation study (2026). https://pubmed.ncbi.nlm.nih.gov/42823352/ [d14]

**LLM and AI studies**
- [V] Wang et al. (2023) Self-consistency. https://arxiv.org/pdf/2203.11171 [b12, b22, c05]
- [V] Taubenfeld et al. (2025) CISC. https://arxiv.org/pdf/2502.06233 [b13-b15, c03, c04]
- [V] Xiong et al. (2024) Can LLMs express their uncertainty? https://arxiv.org/pdf/2306.13063 [b16, b21, c07]
- [V] Kadavath et al. (2022) Language models (mostly) know what they know. https://arxiv.org/pdf/2207.05221 [b17, c06]
- [V] Tian et al. (2023) Just ask for calibration. https://arxiv.org/pdf/2305.14975 [b18]
- [V] Kuhn, Gal, Farquhar (2023) Semantic uncertainty. https://arxiv.org/pdf/2302.09664 [b19]
- [V] Lightman et al. (2023) Let's verify step by step. https://arxiv.org/pdf/2305.20050 [b20]
- [V] Yoffe, Amayuelas, Wang. DebUnc. https://arxiv.org/abs/2407.06426 [c01, d01]
- [V] Chen, Saha, Bansal (2024) ReConcile. https://arxiv.org/abs/2309.13007 [c02, d02]
- [V] Lin et al. (2026) UQ for LLM agents. https://arxiv.org/abs/2609.07395 [c08, c09]
- [V] Zhang et al. (2026) From passive metric to active signal. https://arxiv.org/abs/2601.15690 [c10]
- [V] Dutta, Ramachandran, Sra (2026) Active inference as context acquisition. https://arxiv.org/abs/2608.19202 [c11]
- [V] Prakki (2024) Active inference for self-organizing multi-LLM systems. https://arxiv.org/abs/2412.10425 [c12]
- [V] Poschl (2025) Reusable state-dependent value profiles. https://arxiv.org/abs/2512.11829 [c13]
- [V] Suri et al. (2026) SAGE-Agent. https://arxiv.org/abs/2511.08798 [c14]
- [V] Matsnev (2026) Uncertainty decomposition for clarification seeking. https://arxiv.org/abs/2606.19559 [c15]
- [V] Shi et al. (2023) Easily distracted by irrelevant context. https://arxiv.org/abs/2302.00093 [c16]
- [V] Liu et al. (2024) Lost in the middle. https://arxiv.org/abs/2307.03172 [c17]
- [V] Ye et al. (2025) Differential Transformer. https://arxiv.org/abs/2410.05258 [c18]
- [V] Fu et al. (2025) DeepConf. https://arxiv.org/abs/2508.15260 [c19]
- [V] Kendall, Gal, Cipolla (2018) Multi-task learning using uncertainty to weigh losses. https://arxiv.org/abs/1705.07115 [c20]
- [V] Predictive coding: towards a future of deep learning beyond backpropagation? https://arxiv.org/abs/2202.09467 [c21] (no load-bearing content)
- [V] A framework for inherently safer AGI through language-mediated active inference. https://arxiv.org/abs/2508.05766 [c22] (conceptual, not evidence)
- [V] Huang et al. (2024) LLMs cannot self-correct reasoning yet. https://arxiv.org/abs/2310.01798 [d03]
- [V] Wu, Wu, Zou (2025) ClashEval. https://arxiv.org/abs/2404.10198 [d04]
- [V] Pan et al. (2024) Credibility-aware generation. https://arxiv.org/abs/2404.06809 [d05]
- [V] Weston and Sukhbaatar (2023) System 2 Attention. https://arxiv.org/abs/2311.11829 [d06]
- [V] Zheng et al. (2024) ProcessBench. https://arxiv.org/abs/2412.06559 [d07]
- [M] Zhang et al. (2025) Generative verifiers (abstract only). https://arxiv.org/abs/2408.15240 [d08]
- [V] Agentic confidence calibration (HTC, 2026). https://arxiv.org/abs/2601.15778 [d09]
- [V] DoG overconfidence in LLM agents (2026). https://arxiv.org/abs/2612.03206 [d10]
- [V] Outcome-grounded confidence calibration (2026). https://arxiv.org/abs/2610.18614 [d11]
- [V] Yoon et al. (2025) Reasoning models better express their confidence. https://arxiv.org/abs/2505.14489 [d19]
- [V] Huang et al. (2025) Efficient test-time scaling via self-calibration. https://arxiv.org/abs/2503.00031 [d20]
- [V] Kang, Zhao, Song (2025) Scalable best-of-N via self-certainty. https://arxiv.org/abs/2502.18581 [d21]

Notes on source status. Several 2026 items (c08, c10 to c15, d09 to d11, d14) are preprints or abstract-level reads. The critique re-opened the numbers for Wang 2023, Lightman 2023, Fu 2025, Kendall 2018, Taubenfeld 2025, Liu 2024, Shi 2023 and Haarsma 2021 (abstract).

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 3 established claims: 2 confirmed as written, 1 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **B03.07-K30** (number corrected). Powers 2017 text does report F(1,53)=6.50, p=0.045 as a separate test of confidence (button-hold duration), not a mix of two tests; also Kafadar, Benrimoh and Leptourgos share authors (Powers, Corlett) with the original, so replication is by the same research network. Corrected claim: The conditioned-hallucination result was extended by follow-ups from the same research network (Kafadar N=458 with n=40 repeat subset; Benrimoh N=88, adding lower sensory precision; Leptourgos with 1H-MRS, prior overweighting inversely related to insula glutamate), with state-sensitivity shown by Kafadar. Powers 2017 (N=59) reports F(1,55)=19.59, p=5.82e-5 for conditioned hallucinations by hallucination status, and a separate test, F(1,53)=6.50, p=0.045, for confidence.
- **B03.07-K07** (now single-source: only one opened source, code check).
- **B03.07-K08** (now single-source: only one opened source, code check).
- **B03.07-K12** (now single-source: only one opened source, code check).
- **B03.07-K25** (now single-source: only one opened source, code check).
