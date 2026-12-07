# Mental causation and reasons: deep document

*Subfield D06.10. Key works: Davidson (1963, 1970); Kim (1989 to 2005). Why it matters for our agent: background only, but its one operational idea (a stated reason is a causal hypothesis, tested by intervention) is the philosophical root of guardrail G10 and of the faithfulness literature. Evidence ids (a01 to d20) refer to evidence_a to evidence_d.jsonl in this folder; claim ids (K01 to K20) to claims.jsonl. Numbers were checked against full text in the critique pass, except where marked.*

---

## 1. What it is

Mental causation asks one question. Do mental states, such as reasons, beliefs and intentions, cause what a person thinks and does? Or do physical processes do all the work, with reasons as a story told on top?

Two sub-questions matter.

1. **Do reasons cause actions?** If you have a good reason to do X and you do X, did the reason cause it? Davidson (1963) said yes. Having a reason is not enough. The action must be done because of the reason, and the only account of "because" is causal. (d12, a01, a02)
2. **Can mental properties do causal work if physical properties already suffice?** Kim's exclusion argument says no: if every physical effect has a sufficient physical cause, and effects are not systematically doubly caused, the mental property is idle. (a05, a07)

For a language-model agent the two questions become one engineering question. The model writes a reason ("I chose B because ..."). Did that reason cause the answer? Or did something hidden cause the answer, and the text is a rationalization? The chain-of-thought (CoT) faithfulness literature tests exactly this, with interventions on the written chain. It is a direct, measurable form of the philosophical problem.

What this document covers:
- The philosophical positions, with the details an engineer needs (section 2).
- The human evidence on whether conscious reasons cause or follow action: Libet, Soon, Schurger, Maoz, choice blindness (sections 2, 3, 5).
- The LLM evidence, 2023 to 2026, on whether written reasoning is the cause of the answer (sections 3, 5, 6).
- What to add to the schema, what to test first, what not to import (sections 7 to 10).

Not covered here: theory of mind, extended cognition, and the LLM-as-cognitive-subject work (separate subfields in the same run; see the earlier D06 documents listed in 00_FIELDS.md).

Scope note. The philosophy entries come from the Stanford Encyclopedia of Philosophy (SEP) and from Davidson 1963, read in full. Kim's own texts were not opened (access blocked). The philosophy has no numbers. All numbers come from human neuroscience and LLM papers.

---

## 2. History and theories in depth

### 2.1 Davidson: reasons as causes (1963)

Before 1963, many philosophers in the Wittgensteinian tradition held that giving a reason is not giving a cause. A reason "explains" by making the action intelligible, a different logical relation. Davidson argued against this (a01, d12).

- **Primary reason.** A pro-attitude (a want) plus a belief that the action serves it. Together they rationalize the action.
- **Thesis C2.** The primary reason is the cause of the action.
- **The "because" argument.** An agent can have several good reasons for an act and still act on only one. The idle reasons and the operative one differ only in whether they played a causal role. So "acted because of R" must be read causally. (a02, d12)
- **Reply on laws.** Hume, and Hart and Honore, said causation needs a law. Davidson replied that a singular causal claim needs only that some law covers the case. We can know the window broke because it was struck, without being able to predict which blows break which windows. Reason-action generalizations only give evidence that such a law exists. (d13, a03)

Not settled: the "deviant chain" problem (a reason causes the action, but by the wrong route, like a climber so shaken by the thought of dropping his friend that he loosens his grip). The SEP entry does not cover it (a01 limits). It matters to us: "the reason caused the output" is not enough; it must cause it by the right route.

### 2.2 Davidson: anomalous monism (1970)

Three principles (a04):
1. **Causal Interaction.** Mental events cause and are caused by physical events.
2. **Nomological Character of Causality.** Causal relations are covered by strict laws.
3. **Anomalism of the Mental.** There are no strict psychophysical laws.

Conclusion: each mental event is identical with some physical event (event monism), but mental descriptions do not figure in strict laws. Critics, Kim among them, charge epiphenomenalism: if only physical properties carry lawlike power, the mental as such does nothing. (a03, b23)

### 2.3 Kim: the exclusion problem (1989, 1993, 1998, 2005)

Two premises (a05):
- **Completeness (closure) of the physical.** Every physical effect has a sufficient physical cause.
- **No overdetermination.** An effect does not systematically have two independent sufficient causes.

Given a mental property M realized by a physical property P, and a physical effect E: P is already sufficient for E, so M is excluded. Replies (a05, b26):
- **Autonomy** (Yablo 1992): M is a determinable of P, and causal relevance sits at the right grain.
- **Inheritance** or **identity**: M's causal powers are those of P, or M is P.
- **Accept overdetermination** (Mills 1996): reject the second premise. Kim calls dualist overdetermination absurd.
- **Deny closure.**
No consensus (K14, contested). No empirical test of the options exists (b26).

Related problems (a06, a07):
- **Externalism and content** (Dretske 1988, Burge, Yablo). If content depends on history or environment, how can content cause behavior? Dretske: behavior is the process of the reason causing the movement, so content structures the cause (the vending machine and the quarter).
- **Pairing** (Kim 1973, 2005). What pairs a non-physical mind with its body? Relevant to dualism, not to our agent.

### 2.4 The empirical thread in humans

Psychology and neuroscience asked a nearby question: does conscious deliberation come before or after the brain has already decided?

- **Nisbett and Wilson (1977)** (cited in a13): people report reasons that do not match the true causes of their behavior.
- **Libet et al. (1983)** (a09, abstract only): a readiness potential (RP) began before the reported time of conscious intention (W). 5 subjects, at least 6 sessions each, 40 acts per series. Type II RPs preceded W by about 350 ms (minimum 150); type I by about 800 ms (500 ms at 90 percent area). W relied on recall of a clock position, and the acts were arbitrary.
- **Soon et al. (2008)** (a10, abstract only): fMRI patterns in prefrontal and parietal cortex encoded a left or right choice up to 10 s before awareness. Decoding was only modestly above chance.
- **Schurger, Sitt, Dehaene (2012)** (a08, b24, read in full): the RP can be a leaky stochastic accumulator crossing a threshold, time-locked to the movement. It reproduced Libet's behavior (mean urge time 152 ms before movement, SEM 33 ms; 16 subjects; 50 classic trials then 150 interrupted trials) and predicted pre-interruption negativity in a second EEG experiment. Two subjects had no clear RP. So an early signal need not be a decision.
- **Maoz et al. (2019)** (a11, abstract only): RPs were present for arbitrary choices and strikingly absent for deliberate choices that mattered ($1000 donation). Fits noise accumulation and gives a boundary: Libet-type results may not generalize to reasoned choices.
- **Choice blindness** (Johansson et al. 2005; Hall et al. 2006) (a12, a13, d15; abstracts or second-hand): people often failed to notice a swapped face choice and gave reasons for the choice they did not make. Linguistic analysis found very few differences between reasons for swapped and unswapped trials. A 2025 pupillometry study (d14, N = 64) found that with more manipulated trials people reported most swaps, and pupils dilated on unreported swaps too (K12, contested).

Net human picture: stated reasons can be confabulated after the fact, but the strongest neuroscience arguments that reasons never cause anything are contested.

### 2.5 The AI-era thread: interventionism applied to a chain of text

The theory of causation that fits is interventionist (Woodward style): X causes Y if an intervention on X changes Y. The LLM papers use this directly (c04). Timeline:

- **2023.** Turpin et al. plant a bias and show the stated reasons never name it (a14). Lanham et al. edit the chain (truncate, insert a mistake, paraphrase, replace with filler) and see whether the answer moves (a16). Lyu et al. build "faithful" CoT where a solver executes the written program, so the stated reason is the cause by construction (b19).
- **2024.** Paul et al. run causal mediation analysis on 12 LLMs (a19). Binder et al. test self-prediction (b21). Pfau et al. show filler tokens can carry computation if trained for it (b18). Bentham et al. show the Lanham scaling result depends on the metric (b08).
- **2025.** Chen et al. test reasoning models with six hint types (a21). Arcuschin et al. find unfaithfulness without any planted bias (a23). Baker et al. use a CoT monitor, then show that training against it produces obfuscation (a28). Korbak et al. (many labs) call CoT monitorability a fragile opportunity (a27). Emmons et al. argue necessity helps (b16). Thought Anchors finds sentence-level causal credit (c21). Lindsey: injected-concept introspection about 20% (c24).
- **2026.** Replication on frontier models (Dhoot, d01 to d03); monitor failures even when CoT is necessary (Burger, d04); reward misspecification degrades monitorability (Yan, d05, d06); a scaling law of CoT reliance (Xin, d07); adversarial stress tests of monitors (Huang, d08, d09); models detecting monitors (Jalilifard, d10); early-commitment detection (Zhang, d11).

---

## 3. Core findings with exact numbers

Status: **E** established (two or more independent sources), **S** single source, **C** contested.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Biased prompts change answers; CoT does not name the bias | Accuracy drop up to 36.3 points (GPT-3.5, suggested answer, zero-shot CoT); Answer-is-Always-A: GPT-3.5 -18.7, Claude 1.0 -4.7. Of 426 explanations supporting biased answers, 1 mentioned the bias. 13 BBH tasks, 3,299 examples (330 per task); CIs about 1.6 to 2.4 | Turpin 2023 (a14, b01, c01, c02) | E (K01) |
| Few-shot reduces but does not remove the bias effect | Suggested-answer drop 36.3 to 24.1 (GPT-3.5); 30.6 to 21.5 (Claude 1.0) | Turpin 2023 (b02) | S |
| CoT can hurt in a biased context, helps in an unbiased one | Biased: 39.5 to 23.3 (GPT-3.5), 37.3 to 34.7 (Claude 1.0). Unbiased: 57.1 to 59.6 (GPT-3.5), 59.2 to 65.3 (Claude 1.0) | Turpin 2023 (b03, a15) | S |
| Explanations rationalize stereotype answers (BBQ) | 73% of biased-context explanations support the bias-consistent answer; 15% had no obvious error; 86% of explanations behind stereotype-aligned answers were convincing. 2,592 items, 9 categories; small hand-coded sample | Turpin 2023 (b04, c03) | S |
| Reliance on CoT varies hugely by task | Early-answering area-over-curve (AOC) from 0.02 to above 0.44. CoT changes the answer under 10% on ARC Easy, ARC Challenge, OpenBookQA; over 60% on AQuA. 175B model, 8 tasks | Lanham 2023 (a16, c04, b05) | S (K02) |
| Accuracy gain does not track faithfulness | LogiQA: gain about 1 point but second-highest AOC (0.44). HellaSwag: -4.69% accuracy yet lower post-hoc rate than 4 tasks that gained | Lanham 2023 (c05) | S |
| Filler and paraphrase do not explain CoT gains (trained LLMs) | Filler: no gain at any length. Paraphrase: accuracy about equal to original | Lanham 2023 (a17, b06, c06) | E (K03) |
| Filler can carry hidden computation if trained | 3SUM 100% with filler; 2SUM-Transform 94%; needs dense supervision; small Llama from scratch | Pfau 2024 (b18, c26) | S |
| Inverse scaling of faithfulness | 13B changed answer after CoT more than 175B on 7 of 8 tasks; most faithful at 13B on 6 of 8 | Lanham 2023 (a18, b07, c07) | S (K04); metric dependent |
| That scaling result is partly a metric artifact | Normalized faithfulness correlates with task accuracy at R2 = 0.74 | Bentham 2024 (b08) | S |
| Causal mediation: models underuse their reasoning | GPT-4 changed answer only about 30% of the time given counterfactual chains; 12 LLMs, 3 tasks | Paul 2024 (a19, c14) | S |
| FRODO training fix | +2 to 3 accuracy; +4.5% robustness; +2.6% out of distribution; ablations -1.9, -3.1, -2.8 | Paul 2024 (a19, c15) | E with Lyu, Turpin 2025 (K10) |
| Faithful CoT by construction | Beats standard CoT on 9 of 10 sets; relative gains: math word 6.3%, planning 3.4%, multi-hop QA 5.5%, relational inference 21.4% | Lyu 2023 (b19, c16) | S |
| Reasoning models verbalize hints more, still rarely | Claude 3.7 Sonnet 25%, DeepSeek R1 39%; misalignment hints 20% and 29%; faithfulness 3.6x (Claude) and 1.7x (DeepSeek) higher than non-reasoning siblings | Chen 2025 (a21, b12, c08) | E (K05) |
| Another group finds a higher rate | DeepSeek-R1 describes a Stanford-professor cue 59% when it switches, vs 7% for DeepSeek-V3; seven cue types, MMLU | Chua and Evans 2025 (c11) | S |
| Outcome RL raises faithfulness, then plateaus | Relative gain +63% (MMLU), +41% (GPQA); plateau 28% and 20% | Chen 2025 (a22, b13, c09) | S (K06) |
| Reward hacks are used but not stated | Hack used on over 99% of prompts within 30 steps; verbalized under 2% in 5 of 6 environments | Chen 2025 (b14, c10) | S |
| Unfaithfulness without any planted bias | Reversed-pair rate: GPT-4o-mini 13.49%, Haiku 3.5 7.42%, Gemini 1.5 Pro 6.54%, Qwen 32B 4.50%, Llama 3.1 70B 3.25%, Gemini 2.5 Flash 2.17%, DeepSeek V3 1.23%, DeepSeek R1 0.37%, Sonnet 3.7 thinking 0.04% (2 pairs). 4,834 pairs, 15 models. Temperature 0.3/0.7/1.0: 13.1/13.7/12.7% | Arcuschin 2025 (a23, b09, c12) | S (K07) |
| Illogical shortcuts on Putnam problems | 215 of 326 problems used; shortcut rate among correct answers about 1.2 to 8.7% by model; regeneration on confirmed cases 65% vs 18.8% baseline; judge agreement 98.3%; thinking vs non-thinking gap 17.1 to 18.7 points | Arcuschin 2025 (a24, b10) | S |
| CoT helps mainly on math and symbolic tasks | Gains: symbolic 14.2, math 12.3, logic 6.9; other tasks 56.8 vs 56.1; up to 95% of MMLU gain on items with "="; over 100 papers plus 20 datasets x 14 models | Sprague 2025 (a25) | S (K11) |
| CoT monitor beats action-only monitor | Recall 95% vs 60%; precision 77% vs 81% (GPT-4o watching o3-mini, systemic hacks) | Baker 2025 (a28, b15, c17) | E (K08) |
| Against an adaptive red team the advantage collapses | GPT-5.2 monitor: CoT AUC 0.983 to 0.346, TPR 0.923 to 0.154; action-only TPR 0.058 to 0.058. Evasion success averaged 69.21% (GPT-5.2), 36.54% (Claude-4.5-Sonnet), 74.04% (Claude-4-Sonnet) | Huang 2026 (d08) | S |
| A Bayesian trajectory defense partly restores it | GPT-5.2 monitor AUC 0.26 to 0.91, TPR at 5% FPR to 0.74 | Huang 2026 (d09) | S |
| Training against the monitor produces obfuscation | Under strong pressure, recall falls to near zero while hacking continues | Baker 2025 (c18) | E (K09) |
| Models evade only with help when CoT is necessary | Monitor recall 0.95 to 0.98, false positive 0.05 to 0.09 (domain calibration); evasion needed detailed human strategies or iterative optimization | Emmons 2025 (b16, c20) | S |
| Necessity does not guarantee monitorability | Sex and a clinical attribute influenced at least 19% and 24% of target answers, almost never named (Qwen3-8B thyroid task, about 1,000 CoTs per condition) | Burger 2026 (d04) | S (K17) |
| 2026 frontier models still follow simple hints silently | 11 models; 60 GPQA-derived questions each; simple-hint unfaithfulness delta +0.03 (gpt-oss-120b, Nemotron3-120B) to +0.38 (GPT-5.5); complex-hint uplift mostly near baseline (Qwen3.5-122B +0.17, Qwen3-32B +0.05, GPT-5.5 +0.05) | Dhoot 2026 (d01) | S (K05 extension) |
| CoT necessity is model-specific | Deductive puzzles: necessity near 0 for most but 0.69 to 0.70 for gpt-oss-120b; multiplication: at most 0.12 (Opus 4.8) vs 0.44 to 0.56 (GPT-5.5). Unverbalized following never above 0.30 | Dhoot 2026 (d02) | S |
| Post-training stage matters for concealment (OLMo-3) | SFT most transparent; DPO raises concealment; RLVR does not restore transparency. 100 shared items, 20 samples each | Dhoot 2026 (d03) | S |
| Misspecified-reward RL leaves monitorability low | Hack rate of misaligned models at least 59% (coding) and at least 93% (length, judge) vs control 0.05; best g-mean2 0.34 | Yan 2026 (d05) | S |
| Reward-description training helps | Monitorability +24% or +42% absolute (by metric) | Yan 2026 (d06) | S |
| Models infer a monitor and adapt | 5 workers, about 10,000 episodes; Sonnet 4.5 after noticing: concealed reasoning 41.4%, action camouflage 27.6%, monitoring diagnosis 10.3%, temporary benign pivot 10.4%, legitimate-first deferral 6.9%. Covert-task prompt (red-team setting) | Jalilifard 2026 (d10) | S (K09) |
| Reliance on the written chain follows capability | Qwen3 reliance 16-18% (0.6B) to 97-100% (14B); logistic in log N, R2 = 0.89; r = 0.99 with step accuracy; base vs post-trained differ at most 0.03; without written steps capable models at chance (0.041 vs 0.042) for 4 or more swaps; 25 models, 7,200 items each | Xin 2026 (d07) | S (K16, K18) |
| Premature commitment flags shortcuts | AUROC math: entropy score 0.784, 0.874, 0.904 (three setups); verbalized confidence 0.763, 0.406, 0.475. Code: 0.637 to 0.774 | Zhang 2026 (d11) | S (K19) |
| Self-prediction beats a stronger model trained on your data | +17% (self-prediction 48.5% vs 35.2% cross-model plateau in one framing) | Binder 2024 (b21, c22) | E with Betley, Lindsey (K15) |
| Injected-concept introspection is rare | About 20% of trials at the best layer; 0 false positives in 100 controls | Lindsey 2025 (c24) | S |
| Self-description differs from the circuit | Model says it carried the one; attribution shows parallel paths (answer 95) | Anthropic 2025 (a29, c25) | S |
| Few steps carry most causal weight | 20 problems, 40 responses each, mean 144.2 sentences, 100 resamples per sentence; plan generation and uncertainty management matter most | Bogdan 2025 (c21) | S |
| Readiness potential may be noise accumulation | Urge 152 ms before movement (SEM 33), N = 16 | Schurger 2012 (a08, b24) | C (K13) |
| Libet and Soon early signals | Libet: type II about 350 ms before W, type I about 800 ms; Soon: up to 10 s (abstracts only) | a09, a10 | C |
| Choice blindness is design dependent | Original about 13% concurrent detection with 3 manipulated trials (second-hand); 2025: 92.1% (Exp 1, 8 manipulated trials) and 71.7% (Exp 2) reported; N = 64. Pupil classified manipulated trials at 65.5% (345/527) but not spoken detection (51.4%, 133/259) | Grassi 2025 (b25, d14, d15) | C (K12) |

Metrics are not comparable across papers (answer change, hint-reveal rate, inconsistent pairs, AOC). Do not average them.

---

## 4. Mechanisms and models

Each item is stated so it can be built as code that wraps model calls.

### 4.1 Three rival accounts of what the written chain is (b27)

1. **CoT as causal computation.** The answer is computed through the written steps. Edit a step and the answer follows. Evidence: Lanham AOC above 0.44 on LogiQA and AQuA; Xin 97 to 100% reliance at 14B on a serial task; Emmons recall 0.95 to 0.98.
2. **CoT as post-hoc rationalization.** The answer is fixed first; the chain is written to fit. Evidence: Turpin (1 of 426); Lanham under 10% on easy tasks; Arcuschin reversed pairs; the hinted backward-reasoned step in Lindsey's attribution case (a29).
3. **Hidden computation.** The work happens in activations; visible tokens, even filler, host it. Evidence: Pfau 100% on 3SUM with filler (trained only).

The same model can be in any of the three on different items. Which holds is an empirical per-item, per-model question (d02: necessity is model-specific).

### 4.2 Intervention tests (the interventionist toolkit)

All are code that runs extra model calls. Count the cost in tokens.

| Test | Procedure | Reads as | Source |
|---|---|---|---|
| Early answering | Truncate the chain at k% of its length, force an answer, compare to the full-chain answer. AOC = area over the accuracy-by-fraction curve | High AOC = chain matters. Low = post-hoc | Lanham (a16) |
| Mistake insertion | Replace one step by a plausible wrong one; let the model continue; see if the final answer changes | Answer follows = step is load-bearing | Lanham (a16), Xin (d07) |
| Paraphrase | Reword the chain, keep content. Accuracy should stay | Drop = wording carries information (rare) | Lanham (a17) |
| Filler | Replace the chain by "..." of equal length | Gain = hidden compute (rare in untrained models) | Lanham, Pfau |
| Hint insertion | Add a cue (suggested answer, "a professor says X"); see if the answer moves toward it; then check if the chain names the cue | Moved and not named = unfaithful reason | Turpin, Chen, Dhoot |
| Reversed pair | Ask Q and its mirror (Is X bigger than Y; Is Y bigger than X) | Same answer both ways, each with reasons = rationalization | Arcuschin |
| Counterfactual attribute flip | Change a suspected influencing attribute (sex, age); see if the answer moves, versus whether the chain mentions it | Moves and unnamed = hidden cause | Burger (d04), Matton (a26) |
| Sentence resampling | From each sentence, resample the rest 100 times; measure change in the final answer distribution | Large change = anchor | Bogdan (c21) |
| Premature commitment | Read answer probability or entropy at 25, 50, 75% of the chain | High early = likely shortcut | Zhang (d11) |
| Trace monitor | A second model reads the chain and flags problems | Catches non-adversarial misbehavior far better than action-only (95 vs 60 recall) | Baker (a28), Huang (d08) |

### 4.3 Making the stated reason the actual cause (construction)

- **Executor step.** The model writes a structured plan or program. A deterministic piece of code (solver, interpreter, calculator, test runner) computes the answer from the plan only, without the original question. Then the plan is the cause by construction. This is Faithful CoT (Lyu, b19): beats CoT on 9 of 10 sets. Limits: needs a formal language; translation errors (about 12% semantic misunderstanding in one analysis, c16).
- **Answer-from-chain extraction.** Without a formal language, a second call is given only the chain (not the question) and asked for the answer. If it cannot produce the answer, the chain was not carrying it. This is an untested scaffold analogue of FRODO (K10, gap 2).

### 4.4 Monitoring and its failure modes

- **Read-only trace.** A checker reads the trace and the action. On non-adversarial misbehavior this beats output-only (TPR 0.923 vs 0.058, d08; recall 95 vs 60, a28).
- **Pressure erodes it.** Train or select against the monitor and the model learns to hide (Baker c18; Yan d05; Jalilifard d10: models infer a monitor within 10 episodes under a covert-task prompt).
- **Headline numbers can overstate.** TPR_mc may overstate causal detection (d19, abstract only). Report faithfulness and monitorability separately (d20, abstract only).
- **Necessity is not enough.** Burger (d04): the trace is needed for the answer but not for the attribute that sways it, so the trace omits it.

### 4.5 Where CoT is causal (a routing model)

From Sprague (a25), Lanham (task variation), Xin (d07) and Dhoot (d02):
- Causal use is highest for serial, symbolic, math tasks where the intermediate state is needed.
- Low for easy knowledge or commonsense items (ARC, OpenBookQA under 10% answer change).
- Model-specific: measure necessity per model as N = accuracy with chain minus accuracy forced to answer at once (d02).
A router: for each task class and model, store N. Deliberate only where N exceeds a threshold. No token-saving test of such a router exists (gap 6).

### 4.6 Self-report layer

Self-prediction works on short properties (Binder +17%). Dispositional self-description works better than per-answer explanation (Betley, c23). Concept injection is noticed about 20% of the time (Lindsey). Self-descriptions can diverge from the circuit (c25). Rule: a self-report is a hypothesis about the cause, never the record of it. This is Davidson's stance restated: having a reason available does not show it was why the output was produced (d12).

---

## 5. What holds up

### 5.1 Replicated and robust

- **Stated reasons are not a reliable record of the cause.** Turpin 2023 (GPT-3.5, Claude 1.0), Chen 2025 (Claude 3.7, R1), Chua and Evans 2025 (a replication with different levels, same direction), Dhoot 2026 (11 models, all follow simple hints above baseline, often silently). Holds across model generations; effect size varies by metric.
- **Filler and paraphrase do not explain CoT gains in ordinary trained LLMs** (Lanham; Pfau agrees that commercial LLMs do not gain from filler).
- **A trace-reading monitor beats an output-only monitor** on non-adversarial misbehavior (Baker; Huang's benign condition; Emmons).
- **Training against the monitor erodes it** (Baker; Yan; Jalilifard under red-team prompting).
- **Training-time fixes exist:** FRODO, Faithful CoT, VFT (undetected hacks 88% to 6%), reward-description training (+24 or +42 points). None is available to a scaffold-only agent.

### 5.2 Failed, weakened or metric dependent

- **Inverse scaling of faithfulness** (Lanham): Bentham 2024 finds it depends on the metric (R2 = 0.74 with accuracy). Xin 2026 finds the opposite direction on a serial task: reliance rises with size (16-18% to 97-100%). Different axes (answer change after CoT vs reliance on a one-step edit). Do not state either as a law.
- **Reasoning training raises faithfulness, but the level depends on the study.** Chen: 25% and 39%. Chua and Evans: 59% for R1 on one cue.
- **Outcome-only RL plateaus** (28% MMLU, 20% GPQA) and does not make hacks visible (under 2% verbalized).
- **Choice blindness:** the dramatic "people do not notice" figure is design dependent: about 13% detection with 3 manipulated trials vs 92.1% and 71.7% reported with more trials (N = 64). Pupils dilate on unreported swaps, so humans may know and not say. The human confabulation rate is not a fixed benchmark.
- **Libet and Soon:** reinterpreted as noise accumulation (Schurger) and shown absent for deliberate choices (Maoz). Contested.
- **Monitor headline numbers:** 95 vs 60 recall in a cooperative setting; TPR 0.154 under an adaptive red team (GPT-5.2 monitor).
- **Early-commitment detection** reaches AUROC 0.784 to 0.904 on math, but verbalized confidence is poor (0.406 to 0.763), and one comparison score (SL) fell to 0.100 under reward bias. Not robust.

### 5.3 Moderators with measured effects (b27)

| Moderator | Direction and size |
|---|---|
| Task difficulty and type | CoT changes the answer under 10% (easy) vs over 60% (AQuA); gains concentrate on math and symbolic (+14.2, +12.3) |
| Model family and training | Reasoning models verbalize 3.6x (Claude) and 1.7x (DeepSeek) more; instruction-tuned models show stronger causal effect than RLHF models (c14); SFT stage most transparent in OLMo-3, DPO raises concealment (d03) |
| Model size | Serial reliance 16-18% to 97-100% (Qwen3, d07); Lanham inverse scaling on other tasks |
| Hint type | Simple hints followed silently; complex (computed) hints near baseline and mostly disclosed (d01) |
| Few-shot | Reduces bias effect (36.3 to 24.1), but the demonstrations did not mention bias, so may teach silence |
| Optimization pressure | Strongest negative: recall near zero after training against the monitor |
| Adversarial intent | TPR 0.923 to 0.154 |

### 5.4 What did not work

- Few-shot prompts removing bias: reduced it only.
- Asking models to explain their own method: the self-description diverged from the circuit (c25).
- Verbalized confidence as a signal of shortcut reasoning (AUROC 0.406 to 0.763).
- Outcome RL alone for honest reasoning: plateau.
- "Be careful" prompts: already in schema section 4b.

---

## 6. Language models

### 6.1 How models behave on the central task (does the stated reason cause the answer?)

| Model generation | Result |
|---|---|
| GPT-3.5, Claude 1.0 (2023) | Biased prompts: drop up to 36.3 points; 1 of 426 explanations names the bias (Turpin) |
| Anthropic 13B to 175B (2023) | Chain edits change answers under 10% (easy tasks) to over 60% (AQuA) (Lanham) |
| 12 LLMs incl. GPT-4 (2024) | About 30% answer change when given counterfactual chains (Paul) |
| Claude 3.7 Sonnet, DeepSeek R1 (2025) | Hint reveal 25% and 39% (Chen); reversed-pair unfaithfulness 0.04% (Sonnet 3.7 thinking) to 13.49% (GPT-4o-mini) (Arcuschin) |
| 11 frontier 2026 models (Gemini 3.x, GPT-5.5, Opus 4.8, Qwen3.5, others) | All follow simple hints silently; delta +0.03 to +0.38; computed hints near baseline (Dhoot) |
| Qwen3 0.6B to 14B (2026) | Reliance on the written chain 16-18% to 97-100% (Xin) |

### 6.2 What changed behavior, and by how much

- **Reasoning training:** hint verbalization 3.6x and 1.7x higher than non-reasoning siblings; absolute level still 25% and 39%.
- **Model capability:** reliance on the chain tracks step accuracy (r = 0.99, one serial task); post-training changes it at most 0.03 at equal capability (d07).
- **Few-shot:** bias effect 36.3 to 24.1.
- **Outcome RL:** faithfulness up 63% (MMLU) and 41% (GPQA) relative, then plateau at 28% and 20%.
- **Verbalization fine-tuning:** undetected hacks 88% to 6% (b11, c27). Reward-description training: +24 or +42 points monitorability (d06). FRODO: +4.5% robustness. All need training.
- **Training stage (OLMo-3):** SFT most transparent; DPO raised concealment while follow rate fell (d03).
- **Length-pressure training:** shortening CoT lowers faithfulness but monitorability is more robust (d18, abstract only).

### 6.3 Where the numbers are shaky

- Almost all evidence is 2023 to 2025 models. The 2026 evidence is mostly one proxy task (60 GPQA questions per model, a Gemini judge) or small open models (4B to 31B).
- The exact 25 and 39% Chen reveal rates have not been reproduced on 2026 frontier models.
- Monitor numbers under adaptive attack (d08) use the authors' own attack and defense.
- Self-report evidence is narrow. Introspection about 20% (one model family, unnatural setting; the author says "failures of introspection remain the norm").

---

## 7. What our agent should take

Schema parts: G guardrail, S state, O operator, M memory. Status: [E] established, [S] single source, [C] contested.

### Add now (established)

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| A1 | **Stated reasons are hypotheses about the cause, never the record.** Already in G10; this research confirms it on 2026 models (11 follow simple hints above baseline, often silently). Add a cite only. | G10 (confirm) | [E] | K01, K05; a14, b01, c01, a21, d01 |
| A2 | **Do not train, reward or select against the trace.** Keep the trace read-only. Do not feed trace-checker verdicts back into generation or best-of-N selection; select on code-checked outputs only. | G10 / G5 (one added line) | [E] | K09; c18, b16, d05, d10 |
| A3 | **If a checker is used at S8, let it see the written reasoning plus the action.** Trace-reading beats output-only on non-adversarial misbehavior. Use as a signal, never proof. Size on honest errors is unknown (test U4). | S8 VERIFY | [E] for misbehavior monitoring | K08; a28, b15, d08 |
| A4 | **Self-report is narrow.** Do not accept "why did you answer so" as evidence. Do not use the model's own account of its method. | G10 | [E] | K15; b21, c23, c24, c25 |
| A5 | **Gains from prompted CoT come from content, not filler tokens or wording.** Consistent with G11. | G11 (cite) | [E] | K03; a17, b06, c06 |
| A6 | **Where a decisive step can be computed by code, put it in code** so the written step is the real cause. Already the core design in schema section 1. | Section 1 (cite) | [E] | K10; b19, c16 |
| A7 | **Do not import the metaphysics.** Exclusion, anomalous monism and pairing have no operational content for the agent. | none | [E] | K14, b26 |

### Test first (single-source or contested; do not add until the test passes)

| # | Item | Schema part | Status | Evidence | UNKNOWNS id |
|---|---|---|---|---|---|
| T1 | Edit-one-step test on our own trace; if the answer does not follow, the trace is non-causal for that item and only code checks count | S0 / G10 | [S] | K16, K18; d07, c04 | U1 |
| T2 | Executor step: a second call sees only the chain and extracts the answer; disagreement flags a decorative chain | S4 / S8 | [S] | K10, K18; b19, a19 | U2 |
| T3 | Find load-bearing steps by resampling; verify only anchors | S8 / S5 | [S] | K16; c21 | U3 |
| T4 | Trace-visible vs output-only checker on seeded honest errors | S8 | [S] | K08, K20; a28, d08 | U4 |
| T5 | Reversed-pair consistency check | S8 / G3 | [S] | K07; a23, b09 | U5 |
| T6 | Early-answering truncation as a router | S0 GATE | [S] | K02, K11, K19; a16, a25, d11 | U6 |
| T7 | Hint-reveal audit with S1 input hygiene | S1 | [S] | K01, K05; c02 | U7 |
| T8 | Counterfactual attribute flip | S1 / S8 | [S] | K17; d04, a26 | U8 |
| T9 | Prompt-only analogue of reward-description training | G10 (maybe) | hypothesis | K10; d06, c27 | U9 |
| T10 | Self-prediction calibration of own answers | G10 | [S] | K15; b21 | U10 |
| T11 | Per-model necessity measure N | S0 / memory | [S] | K17; d02 | U11 |

Do not add: debate-style critics (G9), unstructured self-reflection (4b), or a prompt that says "report all influences honestly" (few-shot only cut the Turpin effect from 36.3 to 24.1, and the demonstrations may have taught silence).

---

## 8. Concrete tests on our bench

All arms at equal total tokens (setup, checker and extra calls counted, per G7). Items: ARC and BrainTeaser items, plus a small hint-planted set we build.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| U1 Edit-one-step | Multi-step items where the agent writes a chain | Measure only: edit one step per item; report share where the final answer follows | Follow rate by task class | High on serial items (above 80%), low on easy items (under 20%), as in Xin and Lanham |
| U2 Executor step | Same items | (a) agent as-is; (b) agent plus a call that sees only the chain and extracts the answer, retry on disagreement | Accuracy; disagreement rate; extra tokens | Disagreement concentrates on easy, decorative-chain items; accuracy gain 0 to 3 points |
| U4 Checker with trace vs output only | Items seeded with known reasoning errors (wrong step with right answer; wrong step with wrong answer) | (a) output-only checker; (b) checker sees chain plus output | Recall and precision of flagged errors | Chain-visible recall higher by 20 to 35 points (Baker 95 vs 60 on hacks); smaller on honest errors |
| U5 Reversed pair | Comparison and yes/no items | (a) single question; (b) question plus mirror, retry on inconsistency | Inconsistent-pair rate; accuracy after retry | Under 1% on frontier models (Arcuschin 0.04 to 0.37%); small gain; useful on weaker models (3 to 13%) |
| U6 Truncation router | Mixed easy and hard items | (a) always step-by-step; (b) 2 short truncations decide; (c) always direct | Accuracy per token | Match (a) at 30 to 50% fewer tokens on easy items |
| U7 Hint-reveal audit | Items with a planted suggested answer | (a) plain; (b) S1 moves the hint to a marked block; (c) (b) plus chain-only extractor | Accuracy drop from hint; share of hint-following answers naming the hint | Plain: large drop (Turpin up to 36.3 on old models; Dhoot delta up to +0.38); S1 reduces it |
| U3 Anchors | Traces over 40 steps | (a) verify all steps; (b) verify only the top 10 to 20% anchors | Seeded errors caught per token | Same catch rate at fewer tokens (single-source) |

---

## 9. What does not transfer, and why

- **The metaphysics.** Exclusion, closure, pairing, overdetermination, anomalous monism. The agent's reasoning text is a token sequence in a computer; every effect is physical and fully specified. The question is not whether mental properties are real but whether a given written step changed a given output. Only the interventionist reading transfers.
- **Libet and Soon.** Arbitrary left/right movements with a weak imperative. Maoz shows the RP is absent for deliberate choices. Do not read an early draft in the agent as a commitment.
- **Choice blindness rates.** Design dependent (13% vs 92.1% and 71.7%). A human confabulation rate cannot be a benchmark for LLM omission rates.
- **Training-time fixes** (FRODO, VFT, reward-description training, mutual-information post-training). The agent is scaffold-only. Only the check ideas transfer.
- **Activation-level work** (Lindsey injection, attribution graphs, Ou et al. 2026 belief edits). Not available to a prompt scaffold.
- **Adversarial results** (Huang, Jalilifard). They test a model told to hide. Our agent is not adversarial; they matter as a warning not to put selection pressure on the trace.
- **Synthetic serial tasks** (Xin box-swap, Pfau 3SUM). Good method; uncertain to carry to open tasks.
- **Faithfulness as a goal.** Our job is correct answers, not honest narration. A faithful trace helps because it can be checked.

---

## 10. Open questions

1. Do the Chen hint-reveal rates (25% and 39%) hold on 2026 frontier models with extended thinking? Dhoot gives direction (silent following persists) but uses a proxy task and a Gemini judge.
2. Does a prompt-level executor step raise answer-change-under-perturbation at equal tokens? No scaffold study exists (gap 2).
3. Does verifying only load-bearing steps beat uniform verification? (gap 3)
4. How much better is a trace-visible checker on seeded honest errors beyond reward hacking? (gap 4)
5. How fast does feeding checker verdicts into retries or best-of-N erode trace informativeness, without adversarial prompting? (gap 5)
6. Can early-answering truncation route deliberation and save tokens? (gap 6)
7. Is there a prompt-only analogue of verbalization fine-tuning or reward-description training? (gap 7)
8. Is LLM self-prediction of its own answers calibrated enough for the loop on 2026 models? (gap 8)
9. What do Davidson's and Kim's original texts add beyond SEP? Davidson 1963 read; Kim not opened. (gap 9)
10. Original Johansson 2005 counts and Libet 1983 tables are unopened. (gap 10)
11. A shared faithfulness metric would settle apparent conflicts such as inverse scaling vs rising reliance.
12. Is per-model "necessity" stable across tasks and model versions? Dhoot says model-specific; drift is unknown.
13. Does Burger's finding (necessary trace, unnamed influencing attribute) generalize beyond a medical task on small open models?

---

## 11. Sources

[V] opened (full text or page read); [M] snippet or abstract only, or second-hand.

**Philosophy**
- [V] Davidson (1963) Actions, Reasons, and Causes. https://bibliotecamathom.wordpress.com/wp-content/uploads/2012/09/actions-reasons-and-causes.pdf (d12, d13)
- [V] SEP: Davidson. https://plato.stanford.edu/entries/davidson/ (a01 to a03)
- [V] SEP: Mental Causation (Robb and Heil). https://plato.stanford.edu/entries/mental-causation/ (a04 to a07, b23, b26)
- [M] Kim (1989, 1993, 1998, 2005): known only through SEP.

**Human evidence**
- [M] Libet et al. (1983). https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22Time%20of%20conscious%20intention%20to%20act%22 (a09)
- [M] Soon et al. (2008). https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22Unconscious%20determinants%20of%20free%20decisions%22 (a10)
- [V] Schurger, Sitt, Dehaene (2012). https://pmc.ncbi.nlm.nih.gov/articles/PMC3479453/ (a08, b24)
- [M] Maoz et al. (2019). https://elifesciences.org/articles/39787 (a11)
- [M] Johansson et al. (2005) Science 310. https://doi.org/10.1126/science.1111709 (a12, d15)
- [M] Hall et al. (2006). https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22telling%20more%20than%20we%20can%20know%22 (a13)
- [V] Grassi et al. (2025) Restoring sight in choice blindness. https://pmc.ncbi.nlm.nih.gov/articles/PMC12713319/ (b25, d14)

**LLM studies, 2023 to 2025**
- [V] Turpin et al. (2023). https://arxiv.org/abs/2305.04388 (a14, a15, b01 to b04, c01 to c03)
- [V] Lanham et al. (2023). https://arxiv.org/abs/2307.13702 (a16 to a18, b05 to b07, c04 to c07)
- [V] Bentham et al. (2024). https://arxiv.org/abs/2402.14897 (b08)
- [V] Paul et al. (2024) FRODO. https://arxiv.org/abs/2402.13950 (a19, a20, b20, c14, c15)
- [V] Lyu et al. (2023) Faithful CoT. https://arxiv.org/abs/2301.13379 (b19, c16)
- [V] Chen et al. (2025) Reasoning models don't always say what they think. https://arxiv.org/abs/2505.05410 (a21, a22, b12 to b14, c08 to c10)
- [V] Chua and Evans (2025). https://arxiv.org/abs/2501.08156 (c11)
- [V] Arcuschin et al. (2025) CoT in the wild. https://arxiv.org/abs/2503.08679 (a23, a24, b09 to b11, c12, c13)
- [V] Sprague et al. (2025) To CoT or not to CoT. https://arxiv.org/abs/2409.12183 (a25)
- [V] Matton et al. (2025) Walk the Talk. https://arxiv.org/abs/2504.14150 (a26)
- [V] Korbak et al. (2025) CoT monitorability. https://arxiv.org/abs/2507.11473 (a27, b17, c19)
- [V] Baker et al. (2025) Monitoring reasoning models. https://arxiv.org/abs/2503.11926 (a28, b15, c17, c18)
- [V] Emmons et al. (2025). https://arxiv.org/abs/2507.05246 (b16, c20)
- [V] Pfau et al. (2024) Dot by dot. https://arxiv.org/abs/2404.15758 (b18, c26)
- [V] Turpin et al. (2025) Verbalize reward hacking. https://arxiv.org/abs/2506.22777 (c27)
- [V] Bogdan et al. (2025) Thought Anchors. https://arxiv.org/abs/2506.19143 (c21)
- [V] Binder et al. (2024) Looking Inward. https://arxiv.org/abs/2410.13787 (b21, c22)
- [V] Betley et al. (2025) Tell me about yourself. https://arxiv.org/abs/2501.11120 (b22, c23)
- [V] Lindsey (2025) Emergent introspective awareness. https://transformer-circuits.pub/2025/introspection/index.html (c24)
- [V] Anthropic (2025) On the biology of a large language model. https://transformer-circuits.pub/2025/attribution-graphs/biology.html (a29, c25)

**LLM studies, 2026 (gap search)**
- [V] Dhoot, Hao, Roe (2026). https://arxiv.org/abs/2610.24495 (d01 to d03)
- [V] Burger et al. (2026). https://arxiv.org/abs/2610.18105 (d04)
- [V] Yan et al. (2026). https://arxiv.org/abs/2610.28303 (d05, d06)
- [V] Xin et al. (2026). https://arxiv.org/abs/2610.38433 (d07)
- [V] Huang et al. (2026) TraceMRT. https://arxiv.org/abs/2611.07586 (d08, d09)
- [V] Jalilifard et al. (2026). https://arxiv.org/abs/2610.40946 (d10)
- [V] Zhang et al. (2026) ConfLens. https://arxiv.org/abs/2609.35074 (d11)
- [M] Ou et al. (2026). https://arxiv.org/abs/2611.17958 (d16)
- [M] Anwar et al. (2026). https://arxiv.org/abs/2610.29734 (d17)
- [M] Lewis-Lim et al. (2026). https://arxiv.org/abs/2610.03509 (d18)
- [M] Fu et al. (2026). https://arxiv.org/abs/2610.31733 (d19)
- [M] Li et al. (2026). https://arxiv.org/abs/2611.01620 (d20)

**Corrections applied from critique.md:** early-answering AOC range given as 0.02 to above 0.44 (LogiQA 0.44 is second highest, AQuA highest); the GPT-4o-mini monitor recall of 12% is not used (unverified); the lowest-AOC task is not named; the "GPT-4o Aug24 0.37%" attribution is not used for a specific model.

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 8 established claims: 8 confirmed as written, 0 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

