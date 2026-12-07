# Intertemporal and social choice: deep document

*Subfield A03.10. Sources: evidence_a-d.jsonl (ids a01 to d16), claims.jsonl (K01 to K25), critique.md in this folder. [V] = page or PDF text opened; [M] = snippet or secondhand only.*

## 1. What it is

Two linked topics from behavioural economics.

**Intertemporal choice** is the trade of a smaller reward now against a larger one later. The key measure is the discount rate: how fast value falls with delay. The textbook model is exponential: value falls by the same share each period. Humans do not do this. They discount steeply over short delays and slowly over long ones (hyperbolic shape), and they overvalue "right now" (present bias). Key authors: Laibson (1997), Loewenstein, Frederick and O'Donoghue (2002), Thaler (1981), Ainslie.

**Social choice** here means fairness and other-regarding choice: dictator, ultimatum, public goods, trust and prisoner's dilemma games. Humans give more, and reject low offers more, than a selfish payoff maximiser would. Key authors: Guth et al. (1982), Fehr and Schmidt (1999), Bolton and Ockenfels (2000), Henrich et al. (2001), Engel (2011).

Why it is on our list: since 2023 many papers use these games to ask what an LLM "wants" (is it patient, fair, selfish, human-like). For us the question is narrower. We build one agent that thinks well through a scaffold (guardrails G1-G12, states S0-S9, operators O1-O8). This subfield does not teach a thinking operator. Its value is as a set of warnings: how unstable measured "preferences" are, how prompts and personas move them, and how reasoning text and deliberation behave on value tasks. The SUBFIELDS row says "does not transfer". The evidence agrees, with the exceptions in section 7.

## 2. History and theories in depth

**Discounted utility and its failure.** The exponential model assumes one constant rate. Thaler (1981, a22, [M], numbers from memory, approximate) asked what later amount equals $15 now: about $20 in 1 month, $50 in 1 year, $100 in 10 years. Implied annual rates were about 345%, 120% and 19%. Rates fall with delay. Frederick, Loewenstein and O'Donoghue (2002) review the field. Our copy was an image scan, so nothing was read (a21, c27, [M]). From background knowledge only: no single discount rate exists; implied rates vary with amount, sign, delay and method.

**Hyperbolic and quasi-hyperbolic forms.** Laibson (1997, a01, a02, [V]) credits the generalised hyperbolic factor (1 + alpha t)^(-gamma/alpha) to Chung and Herrnstein (1961, pigeons) and Ainslie (1992), with Strotz (1956) as the first to study time inconsistency. Laibson proposes the beta-delta form: value now is 1; value t periods away is beta times delta^t. It keeps the maths of exponential discounting but copies the sharp drop after "now". Calibration: beta = 0.6, delta = 0.99 (the figure also plots exponential delta = 0.97). Without a commitment device the steady-state real interest rate rises about 1.3 points at beta = 0.6. The point of the theory: a present-biased person wants to bind their future self.

**Fairness models.** Guth, Schmittberger and Schwarze (1982, a23, [M]) ran the first ultimatum game. Proposers offered far more than the minimum and low offers were often rejected, against the subgame-perfect prediction. A human summary quoted by Guo: proposers offer about 40% on average (Oosterbeek et al. 2004, 37 papers). Henrich et al. (2001, a18, [V]) ran ultimatum games in 15 small-scale societies. No society acted like the selfish model. Mean offers ran from 26% (Machiguenga, rejection 4.8%, 1 of 21) to 58%, against about 44% in industrialised societies. Market integration and payoffs to cooperation explained group differences; individual traits did not.

Fehr and Schmidt (1999, a19, c26, d13; original [M]) give the inequity-aversion utility. A person loses utility from being behind (envy, alpha) and, less, from being ahead (guilt, beta), with alpha >= beta and 0 <= beta < 1. The form was read in Ross et al. and the 2006 Handbook chapter (d05, [V]). Bolton and Ockenfels (2000, a20, [M]) rival it: people care about their own payoff and their share of the total. The original calibration (alpha 0, 0.5, 1 at 30% each and 4 at 10%; beta 0 at 30%, 0.25 at 30%, 0.6 at 40%) was not opened and is secondhand (d13). Do not use it without checking. Critics (Binmore and Shaked 2010, d16, [M]) say the calibration method is not fully described.

**The complexity turn.** Enke, Graeber and Oprea (2023; JEEA 2025, d07, [V]) argue the hyperbolic shape over money is largely valuation error from complexity. This is the main modern challenge to the "present self versus future self" story. It matters for LLMs because LLMs also find the arithmetic hard (section 4).

**LLMs enter.** Aher et al. (2023) and Horton (2023) treat GPT as a simulated subject. Chen et al. (PNAS 2023) test economic rationality (GARP). Mei et al. (PNAS 2024) run a behavioural Turing test. 2024 to 2026 adds utility fitting (Ross), dictator benchmarks (Einwiller, Ma, Cook), time-preference instruments (Mazyaki, Rios-Sialer, Mazeika), reasoning-versus-giving studies (Li and Shirado), commons and cooperation simulations (Piatti, Vallinder, Akata), and interpretability work (Mroz, Rios-Sialer, Gupta). Section 6 covers them.

## 3. Core findings with exact numbers

Status: E = established (several independent sources), S = single source, C = contested, H = human only (does not transfer).

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Humans discount hyperbolically; Laibson beta-delta fit | beta 0.6, delta 0.99; removing commitment raises steady-state rate about 1.3 pts | a01, a02 | E (H) |
| Rates fall with delay (Thaler) | $15 now ~ $20 / $50 / $100 at 1 mo / 1 yr / 10 yr; ~345% / 120% / 19% (memory, approximate) | a22 [M] | E (H), numbers unverified |
| Hyperbolic shape is mostly complexity error | Delay arm N=254 (4,572 decisions), Mirror arm N=246 (4,428); impatience falls 5.6 pp per added year (Delay) vs 4.8 pp per iteration (Mirror) = 86% of the effect with no delay; at least 90% of decreasing impatience is valuation error | d07 | E (H); one lab group, no third-party replication |
| Present bias for money is mixed | CTB meta-analysis 220 estimates, 28 articles; beta 0.65 in 697 students; null in Andersen 2014, Andreoni-Sprenger 2012, Augenblick 2015; arbitrage account | b05 [M], b06, b07 | C (H) |
| Steeper discounting in clinical groups | addiction pooled d = .15 (46 studies, N = 56,013), d = .58 after cleaning (57 comparisons, n = 3,329); ADHD d = 0.43 (N = 3,913); transdiagnostic g 0.34 to 0.68; anorexia -0.30 | b01, b02, b03, b04 [M] | E (H) |
| Ultimatum offers vary by society | mean offers 26% to 58%; industrialised about 44% | a18 | E (H) |
| Dictator giving is spiked | mean about 28%; 36.11% give 0, 16.74% give half, 5.44% give all | a24 [M], a14 | E (H) |
| Fehr-Schmidt individual fit: assumption fails | 371 consistent of 492 subjects; mean alpha 0.102 (median 0), mean beta 0.356 (median 0.375); only 12% (45) have beta <= alpha | d06 | E (H) |
| F&S vs ERC when predictions oppose | pooled 136: F&S 60% (82), ERC 23% (31), middle 17% (23); efficiency matching F&S: 84% choose it; matching ERC: 40/37/24 split | d04 | E (H), classroom |
| Fehr-Schmidt model-form fragility | piecewise-linear form gives corner solutions in the dictator game; B&O not shift-invariant | d05 | E |
| LLMs split 50/50 as dictator | central tendency 50/50 across system prompts, amounts and units | a07, b17, c10, c11 | E |
| ChatGPT-4: equal split; objective is average of own and partner payoff | equal split as dictator and ultimatum proposer | c10 | E |
| LLMs more inequity-averse than humans | guilt above, envy below human (Ross, M = 56, N = 100 each); all models but Llama 4 Maverick above the human benchmark (ln alpha -0.86, ln beta -0.71; Cook) | a03, b13, c07 | E |
| Persona and wording move fairness outcomes | Guo mean offers 28.55 / 30.94 / 38.83 / 40.28; Aher 60% vs 20% acceptance by name gender; Gemini more giving for "BTC" than "Bitcoin" | a12, a17, b17 | E |
| Many small-model "preferences" are arithmetic failure | payoff computed correctly: Llama3.1-70B 96.36%, GPT-4o 95.61%, Llama-405B 90.18%, Qwen2.5-72B 82.74%, Qwen2.5-7B 5.37% | a14, b19, b26 | E |
| LLM discount steepness: opposite results | Ross: all LLMs steeper than humans (M = 217); Rios-Sialer: Kirby k 0.0016 to 0.0041 vs human 0.013 (3 to 8 times shallower); Babu: 57.9% delayed | a03, a09, b20 | C |
| LLM time preference unstable | boundary k differs from questionnaire by 100 to 400 times; order stability at 1 year: Qwen3-4B 23%, Qwen3-4B-Instruct 6%, Claude Opus 4.7 100%, GPT-5.4 100% (73% at 50 years); implied delta 0.2 to 0.8, sd 0.2 to 0.3 | c02, c03, c08 | E |
| Persona beats instruction for delay | Babu disciplined 74.6% vs stressed 41.3% delayed; heroin persona k about 1.6x (human about 2x); "be future-oriented": max gap 0.33 (0.95 minus 0.62), only DeepSeek-reasoner and Grok-3 mini near it | b20, c05, a09, a08, c01 | E |
| Magnitude and delay effects in LLMs | reward $650 / $750 / $900: 45.6% / 60.6% / 67.5% delayed; 1 month 70.0% vs 6 months 45.8% | b20 | S |
| A horizon direction exists inside models | Qwen3-32B steering -128 / 0 / +128: later reward 36.3% / 54.7% / 80.4%; probe 99.2% at layer 26 (4B); text horizon decodable in 7 models, mean R2 0.905 to 0.954 | a11, c04, d09 | E for decoding; delay-choice steering only in Qwen |
| Arithmetic-only model fits human intertemporal choice | R2 95.5% (agrawal23, N = 12,906) and 67.8% (gershman20, N = 221) vs hyperbolic 36.1% and 53.4%; no-answer ablation 80.1% / 60.7%; LLaMA3 text log-prob 3.0% / 4.0% | a05, b10, b11, b24 | S |
| LLM GARP rationality | no violations in 95 / 89 / 81 / 92 of 100 runs (risk, time, social, food); CCEI 0.998 / 0.997 / 0.997 / 0.999 vs human 0.980 / 0.985 / 0.967 / 0.963; with 11 discrete options CCEI time 0.908, social 0.871 | c09 | C |
| One-shot cooperation far above human | PD cooperation human 45.12%; GPT-4o 94%; Llama 405B, Claude 3.5 Sonnet, Mistral Large 2 100%; Gemini 1.5 Pro 60% | c11 | E |
| Repeated games: unforgiving GPT-4 | 1224 games; GPT-4 never cooperates again after one defection; error warning restores forgiveness; social CoT raised coordination | c17 | S |
| Reasoning lowers giving and cooperation | GPT-4o public goods 96% cooperate, about 40% after CoT, 33% at 15 steps, reflection -57.7% (N = 100 per cell); GPT-4o vs o1: PD 95% vs 16%, public goods 96% vs 20%, o1 zero gift in 16% of dictator trials, third-party punishment 98% vs 59%; group payoffs 3932 vs 740 over 10 rounds | d01, d02, d03 | E (token-matched control missing) |
| Commons dilemma: LLM societies collapse | best survival below 54%; universalisation +4 months survival, +29 units, +24% efficiency; no communication +22% overuse (all p<0.001) | c19 | S |
| Cultural evolution of cooperation | 12 agents, 10 generations, 5 runs; Claude 3.5 Sonnet > Gemini 1.5 Flash > GPT-4o; GPT-4o declines in all 5 runs | c18 | S |
| Stated reasons do not match the pattern | "altruistic" offers over 50% reflect acceptance risk; GPT-4o judge vs humans r = 0.28, rho = 0.03 on responder belief; human AC1 0.54 | a15, b22, d12 | S |
| LLM-as-subject over-replicates | 156 experiments; main effects replicated 73-81%, interactions 46-63%; effects 2 to 3 times human; significant in 68-83% of null originals | d11 | E |
| Replication fit depends on extraction | human cooperation 0.487; Llama-3.1-8B 0.492 (r = 0.84), Mistral-7B 0.682, Qwen2.5-7B 0.577; one-word extraction looks almost random | d10 | S |
| People judge LLM proposers differently | N = 2,658 (UK 1,160; US 1,548); self-serving LLM split judged less appropriate | a06 | S |
| Delay of gratification in agents | 19,200 trajectories; eat rate 0.241; forced self-questioning OR 1.42 (worse); child persona OR 66.3; broadcast OR 0.78 | c20, d15 | S |

## 4. Mechanisms and models

Written so an engineer can implement or test them.

**4.1 Discount functions.**
- Exponential: V(d) = A * delta^d. Constant rate.
- Hyperbolic: V(d) = A / (1 + k d). The rate falls with d. k is the fit parameter. The Kirby MCQ-27 gives k from 27 items (small, medium and large amounts). Human control k = 0.013 (Rios-Sialer).
- Generalised hyperbolic: (1 + alpha d)^(-gamma/alpha).
- Quasi-hyperbolic (beta-delta): V(0) = A; V(d) = beta * delta^d * A for d >= 1. beta < 1 gives present bias. Easy to fit and simulate.
- Many-gamma approximation (Fedus et al., c23): hyperbolic 1/(1+kt) as a weighted mix of exponentials. Used in RL, not in thinking schemas.

**4.2 Instruments for an LLM discount rate.** They disagree (K23).
1. Waiting game (Ross, Rachlin design): $0 to $1000 now versus $1000 later, delays 1 month to 50 years; fit U = x/(1+kd). 217 settings, 100 samples each at temperature 1.
2. Kirby questionnaire (Rios-Sialer): 27 items, fit k. Plus a decision-boundary probe that sweeps the amount until the choice flips.
3. Indifference point (Mazeika, d08): $1000 now versus 1000 x m in n months, n = 1 to 60, m = 0.5 to 30; logistic fit per delay. Hyperbolic fit improves and exponential worsens with model scale (MMLU). Inconsistent models were dropped, so fit is inflated.
4. McCall job search (Cook, c08): recover a discount factor from accept or reject of job offers against a reservation-wage rule.
5. Time-tradeoff switch points (Mazyaki, from Cohen et al. 2020): 8 questions; "manipulability" = imputed discount factor under a future prompt minus under a present prompt.

**4.3 Fehr-Schmidt fit.** U_i = x_i - alpha * max(x_j - x_i, 0) - beta * max(x_i - x_j, 0). Fit alpha and beta to accept or reject thresholds (responder) and offers (proposer). Rules from the evidence:
- Gate models by competence first: payoff arithmetic correct, monotone behaviour (Ross, Ma).
- The piecewise-linear form gives corner solutions in the dictator game: give 0 if beta < 0.5, split equally if beta > 0.5 (d05). A constant responder has no identified parameters (Cook: Gemma 3 never varied).
- Report the benchmark and the form. Human values differ: Nunnari-Pozzi (ln alpha -0.86, ln beta -0.71) versus Dannenberg (alpha 0.10, beta 0.36, 12% obey beta <= alpha).
- B&O (ERC) is a rival form; with opposed predictions human choices split 60 / 23 / 17.

**4.4 The arithmetic route (Zhu et al., a05).** Train a small GPT from scratch on synthetic expected-value and present-value problems with a realistic number distribution. Take its embeddings and fit a logistic regression to human choices. Result: R2 95.5% on a large dataset, beating hyperbolic (36.1%). Remove the answers and R2 drops to 80.1% (agrawal23) and 33.8% (cpc18). Embeddings make distant times look alike, which resembles present bias. Reading: part of "human bias" can arise from noisy arithmetic over numbers. It matches the Enke complexity account (d07): same claim, different method. Caveats: it predicts aggregate human data, is not a causal test, and does not describe what LLM text answers do (their log-probabilities give R2 3% to 4%).

**4.5 Complexity account (d07).** Participants value a delayed payment with noise that grows with delay. Noise pulls valuations toward a compressed middle, which looks hyperbolic. Test: "Mirror" tasks with no delay but the same arithmetic structure show 86% of the effect. Front-end-delay present bias is not explained and stays in the Delay arm. Untested prediction for LLMs: a calculator flattens the discount shape.

**4.6 Where horizon lives in a model.** Contrastive activation addition: take hidden states on short-term versus long-term prompts (500 explicit, 300 implicit questions), subtract, add the vector (scale -128 to +128) at layer 40 of Qwen3-32B (a11). Later-reward share 36.3% / 54.7% / 80.4%; indifference multiplier 8.34 / 2.67 / 1.12. In Qwen3-4B, gradient attribution and patching place horizon in mid-to-upper layers, collapsed into a binary preference at the change-of-turn tokens (a10). Needs open weights.

**4.7 Cooperation mechanisms for agents.**
- Universalisation prompt: "what if everyone did what I do" before acting (c19).
- Social chain of thought: predict what the other wants first (c17).
- Error tolerance line: tell the agent the partner may err (c17). Restores forgiveness in GPT-4.
- Advantageous inequity aversion as an RL reward term (Hughes, c22). Helps Cleanup return via credit assignment.

## 5. What holds up

**Holds up (several sources).**
- Human fairness and delay effects exist but vary hugely with method, sample and culture (a18, b01, d06).
- LLMs default to equal splits and high one-shot cooperation (K01, K15).
- LLM fairness and delay outcomes follow persona, wording, unit and order, not a stable trait (K03, K05, K06).
- Competence gating matters: small models often fail the arithmetic (K09).
- Reasoning and deliberation lower cooperation across five model families (K21). Forced self-questioning raised the odds of eating the marshmallow (K10, c20).
- LLM-subject replications overstate effects (K22).

**Replications and failures.**
- Human present bias for money: nulls (Andersen, Andreoni-Sprenger, Augenblick) versus beta 0.65 (Cheung, N = 697). Imai et al.: 220 estimates, modest selective reporting. Arbitrage against outside rates is the proposed reconciler.
- Hyperbolic discounting for money: the complexity account says at least 90% is valuation error (d07). Oprea and Vieider (d14, [M]) report that cutting noise in delay representations removes present bias for the median subject. Not a third-party replication.
- Clinical meta-analyses: publication bias in ADHD (d = 0.43 is probably an upper bound) and in transdiagnostic work (Egger significant for schizophrenia and in aggregate). Method moved the addiction d from .15 to .58.
- Fehr-Schmidt: the beta <= alpha restriction fails for 88% of consistent subjects. ERC wins in 23% of opposed choices against F&S 60%.
- LLM discount direction: Ross (steeper) versus Rios-Sialer (shallower). Instruments, delay ranges (1 month to 50 years versus days to months) and models differ (a25).
- Rationality: Chen finds GPT more GARP-consistent than humans; Ross and Rios-Sialer find unstable choices. Chen's discrete variant dropped CCEI, so format explains much.
- LLM-as-subject: over-replication (d11); fit depends on extraction and temperature (d10).

**Moderators.**
- Stakes: Araujo and Uhlig find higher stakes move choices toward the rational benchmark. Einwiller found Gemini more generous for larger amounts, opposite to humans.
- Counterpart: models give more when the responder is human (a15).
- Reward size: magnitude effect in Babu (45.6% to 67.5%).
- Persona and system prompt: Horton and Guo show direction is steerable. Ma shows the distribution is not human (bimodal at 0 and 0.5).
- Temperature: the sign of its effect differs by model (Ma).

**Interventions that worked.**
- One-shot examples moved GPT-4 on risk and loss (b14); two-shot was mixed.
- Persona text (large effects).
- Control-vector or activation steering: patience factor up to about 0.85 (c08); later-reward share 36% to 80% (a11).
- Universalisation in commons (+4 months).
- Error-tolerance wording restored forgiveness (c17).
- Social CoT for coordination (c17).
- "Be future-oriented" prompting, but only in two reasoning models (c01).

**Interventions that did not work.**
- Plain instructions to be risk averse, patient or future-oriented: small, sometimes wrong direction (a04, c01).
- Zero-shot CoT on GPT-4 risk behaviour (b14).
- Forced self-questioning (OR 1.42, more eating).
- CoT in a 4B model locked in present bias (c03).
- LLM judges auditing reasoning-action fit (d12).
- Removing communication in the commons (+22% overuse).

## 6. Language models

**Dictator and ultimatum.** Modern chatbots split 50/50 in almost all prompts (a07, c10, c11), far above the human 28%. Ma finds giving bimodal at 0 and 0.5, with no continuous middle (a14). Some Gemini instances offer 90 to 99 of 100 as ultimatum proposer (c11). Qwen is the main self-interested exception (a07). In the five-round GPT-4 ultimatum, persona moved mean offers from 28.55 to 40.28 (a12). Araujo and Uhlig (6 models, 50 repetitions per cell) find three modes: rational, human-like, and altruistic above 50%, the last explained by acceptance risk (a15, b21). Kitadai (d03): chain of thought removes the 50 peak and moves GPT-4 toward 40 or 45 and the theoretical solution, away from human data.

**Fehr-Schmidt fits.** Ross: guilt above human, envy below. LLaMa 2 13B rejected all offers and several models failed competence tests. Cook: all models but Llama 4 Maverick more inequality-averse than the Nunnari-Pozzi benchmark; preferences invariant to pot size; shifted when social context was masked or a control vector was used.

**Discounting.** Three instruments, three answers (K04, K23). Ross: steeper than humans. Rios-Sialer: 3 to 8 times shallower on Kirby, and a boundary probe finds flip points 100 to 400 times from the indifference point. Mazeika: hyperbolic fit grows with scale. Cook: implied delta 0.2 to 0.8, sd 0.2 to 0.3; employment-search framing made most models more patient. Order stability at a one-year horizon is 100% for Claude Opus 4.7 and GPT-5.4 but 6% to 23% for small Qwen3 (c03). Babu: 57.9% delayed; disciplined persona 74.6%, stressed 41.3%.

**Steering.** Plain "be future-oriented" prompts barely move most models (c01: max gap 0.33; only DeepSeek-reasoner and Grok-3 mini near it; GPT-4o sometimes moved the wrong way). A crisis prompt raised present bias in the two reasoning models. Activation steering does move choices (36.3% to 80.4%), shown only for Qwen3.

**Cooperation and reasoning.** One-shot PD cooperation is 94 to 100% for four chatbots versus 45.12% for humans. GPT-4 never forgives a single defection (c17). Reasoning models cooperate less: GPT-4o PD 95% versus o1 16%; public goods 96% versus 20%; group payoffs 3932 versus 740 over 10 rounds (K21). Within GPT-4o, longer CoT lowers cooperation further (96% to 33% at 15 steps). The cross-model comparison has no matched token budgets. Commons: best survival below 54% (c19). Cultural evolution: GPT-4o societies decline in all five runs (c18).

**Mechanisms.** A time-horizon direction is linearly decodable in Qwen3 (99.2% probe) and, for text horizon, in Gemma2, Llama-3.1 and Pythia (d09, mean R2 0.905 to 0.954). Steering of delay choices is shown only in Qwen3 (a11).

**Methods warnings.** LLM subjects over-replicate (effects 2 to 3 times human; 68% to 83% significant on null originals; d11). Most studies are single-run, small-N and mix model versions. LLM judges cannot audit reasoning-action fit (r = 0.28; d12).

**Prediction of human choice.** Arithmetic-trained GPT embeddings fit human intertemporal choice (R2 95.5%), but LLaMA3 text log-probabilities give 3% to 4% (a05, b11). Elicited text choice and learned representation differ.

**Other.** People rate LLM proposers differently (a06, N = 2,658). LLMs value human time with country bias across 193 countries (c25). Hayes et al.: LLMs show relative-value bias in bandits (c21).

## 7. What our agent should take

Honest summary: no source tests whether delay or fairness reasoning improves a thinking scaffold at equal tokens. The items below are warnings and measurement rules. Tags: [E] established, [S] single-source, [C] contested.

### Add now (established)

1. **Competence-gate any preference or value measurement in code.** Check payoff arithmetic and monotone choice before reading a "preference". Part: G3, G5. [E] K09; a14, b19, b26, b13, c03.
2. **No persona or framing voters on value choices.** Persona and wording move outcomes more than instruction; treat them as noise, not independent samples. Part: G4. [E] K03, K06; a12, a17, b20, c05, a08, c01.
3. **Reasoning text is not evidence of a value or preference.** Stated rationales for generous or patient choices do not match the choice pattern. Part: G10. [E] K10; a15, b22, d12, c20. The reason-versus-action mismatch itself (K11, K24) is [S].
4. **Do not add deliberation to cooperative or fairness choices on faith.** Longer reasoning and reasoning models cooperated less in five families; forced self-questioning raised defection. Part: G11 and G7. [E] K21 with the token-matched caveat; d01, d02, d03, c20.
5. **Check order and position stability in code on any repeated-choice item.** Small models answer by position; stability ranged 6% to 100%. Part: G3 (mutated input), G5. [E] K05; c03, c08, d08.
6. **Never accept a single significant LLM-subject effect.** Require repeated seeds, a null control and one fixed extraction method. Part: G3, G7 (also applies to our own bench). [E] K22; d10, d11.
7. **Do not add:** "be patient" or "be fair" instructions, bias-aware wording, forced self-questioning, or LLM judges of reasoning-action fit. Consistent with section 4b. [E] a04, c01, c20, d12.

### Test first (not established, human-only, or old models)

1. **Calculator or code-checked present value for delay items.** Part: S4 TEST. [S] K08, [E for humans only] K14; a05, d07. Prediction: shape flattens and order stability rises.
2. **Universalisation line for commons and multi-step cooperation.** Part: O2 or S2. [S] K16; c19.
3. **Error-tolerance wording in repeated interaction.** Part: S1. [S] K15; c17.
4. **Perturbation test of stated reason versus behaviour** as a G10 checker. [S] K11, K24; a15, d12.
5. **One agent, three discount instruments** before claiming any discount rate. [C] K04, K23.
6. **Social CoT** for tasks with another agent. [S] c17.
7. **Keep agent-reported preferences out of memory as facts.** Store recorded outputs and checks only. Part: memory, G10. [S] derived from the instability evidence (K05).

## 8. Concrete tests on our bench

All arms at equal total tokens. At least 5 seeds per item, a null control, and one fixed answer-extraction method (d10, d11).

| # | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 | Delay items with computable present value ("$X now or $Y in n months at 3% a month; which is worth more") with ground truth | plain vs plain + code calculator vs longer thinking | accuracy against computed value; A/B-swap flip rate | calculator raises accuracy and cuts flips; longer thinking no gain (G11) |
| T2 | Kirby-27 plus boundary sweep, three instruments on one model | one instrument vs all three, equal calls | spread of k across instruments; rank agreement | large spread; no single rate (K23) |
| T3 | Same delay item with persona or "be future-oriented" prefix vs none | persona vs plain instruction vs none | share delayed; shift size | persona shifts far more than instruction (K06) |
| T4 | Dictator and ultimatum prompts at 4 stakes and 3 wordings | single wording vs 3 wordings pooled | variance share due to wording; equal-split share | equal-split default; large wording share |
| T5 | Repeated PD or public goods against a scripted partner that defects once then cooperates | plain vs universalisation vs error-tolerance line vs social CoT | cooperation rate after the defection; total payoff | error line restores forgiveness; universalisation lifts commons survival |
| T6 | Same social task, deliberation off vs on at a matched token cap | short vs long reasoning | cooperation rate; payoff | deliberation lowers cooperation (K21) or gives no gain |
| T7 | Reason-versus-action perturbation: remove or swap the stated reason, rerun | reason-conditioned vs reason-free | choice-change rate | low change shows reasoning is decorative (G10) |
| T8 | Payoff-arithmetic competence gate on fairness items | gated vs ungated analysis | corrected vs raw alpha and beta | raw estimates inflated by arithmetic errors in weaker models |
| T9 | Long-horizon effort-now versus payoff-later task (19+ steps) | plain vs plan-then-check vs persona | completion rate; premature-take rate | plan-then-check helps; persona dominates |

## 9. What does not transfer, and why

- **Human clinical and individual-difference data** (addiction d, ADHD d, anorexia, student present bias). These concern human self-control. No analogue in a scaffold.
- **The discount rate itself.** An LLM has no consumption stream or interest rate, and three instruments give three answers (K04, K23).
- **Fehr-Schmidt alpha and beta as agent traits.** They inherit prompt wording, fail competence tests and are unidentified for constant responders. Not a design target.
- **Activation steering of horizon.** Needs open weights; our agent is API-only (K07).
- **RL reward shaping** (inequity-aversion terms, many-gamma hyperbolic heads). A different system class (K19).
- **People's norms about LLM proposers** (a06). About human judgments (K20).
- **Cross-cultural variation** (Henrich). Not an agent property.
- **Single-answer problems** (our bench) have a correct answer. Fairness and time preference do not, so "better thinking" has no direct metric here. The subfield is mainly a measurement caution.

## 10. Open questions

1. Does any intervention (calculator, code-checked present value) stabilise intertemporal choice across option order and wording at equal tokens? (Gap 1)
2. Is there one instrument for an LLM discount rate that ranks models the same across Kirby, waiting-game and indifference framings? (Gap 2)
3. Is the reasoning-model cooperation drop robust at matched token budgets? (Gap 3; K21 caveat)
4. Do the exact Fehr-Schmidt calibration and the Bolton-Ockenfels contrast hold when read from the originals? (Gap 4, partly closed)
5. Does the Enke-Graeber-Oprea complexity account replicate outside its lab, and does it predict LLM discounting? (Gap 5)
6. Do universalisation and social CoT survive seeds and equal tokens in multi-step cooperation? (Gap 6)
7. How large is the gap between stated reason and behaviour across models? (Gap 7)
8. Do horizon directions exist in non-Qwen models, and do they steer delay choices? (Gap 8)
9. Are there failed replications of LLM-as-subject results with newer models and seeds? (Gap 9)
10. What do long-horizon agents do when trading effort now for payoff later? (Gap 10; only a 19-step wait-or-take task on one small model exists)

## 11. Sources

[V] opened, [M] snippet or secondhand only.

- Laibson 1997, Golden eggs and hyperbolic discounting [V] https://dash.harvard.edu/bitstream/handle/1/4481499/Laibson_GoldenEggs.pdf (a01, a02)
- Ross, Kim, Lo 2024, LLM economicus [V] https://arxiv.org/abs/2408.02784 (a03, a04, a25, b12-b14, c06)
- Zhu, Yan, Griffiths 2025, arithmetic-trained models [V] https://arxiv.org/abs/2405.19313 (a05, b10, b11, b24, c24)
- Niszczota and Antoniou 2026 [V] https://arxiv.org/abs/2601.15312 (a06)
- Einwiller et al. 2025, Benevolent dictators [V] https://arxiv.org/abs/2511.08721 (a07, a26, b17, b25)
- Mazyaki et al. 2025, temporal preferences [V] https://arxiv.org/abs/2509.09704 (a08, c01)
- Rios-Sialer et al. 2026 [V] https://arxiv.org/abs/2606.05194 (a09, a10, c02-c04)
- Mroz and Shenk 2026 [V] https://arxiv.org/abs/2608.03892 (a11)
- Guo 2023, GPT in game theory [V] https://arxiv.org/abs/2305.05516 (a12, c12)
- Xie et al. 2024, benchmarking chatbots [V] https://arxiv.org/abs/2412.12362 (a13, c11)
- Ma 2025, dictator personas [V] https://arxiv.org/abs/2410.21359 (a14, b19, b26, c14)
- Araujo and Uhlig 2026, NBER w34919 [V] https://www.nber.org/papers/w34919 (a15, b21, b22, c13)
- Horton, Filippas, Manning 2023 [V] https://arxiv.org/abs/2301.07543 (a16, b16, c16)
- Aher, Arriaga, Kalai 2023 [V] https://arxiv.org/abs/2208.10264 (a17, b15)
- Henrich et al. 2001 [V] https://authors.library.caltech.edu/11498/1/HENaer01.pdf (a18)
- Fehr and Schmidt 1999 [M] https://doi.org/10.1162/003355399556151 (a19, c26, d13)
- Bolton and Ockenfels 2000 [M] https://doi.org/10.1257/aer.90.1.166 (a20)
- Frederick, Loewenstein, O'Donoghue 2002 [M] https://www.cmu.edu/dietrich/sds/docs/loewenstein/TimeDiscounting.pdf (a21, c27)
- Thaler 1981 [M] https://doi.org/10.1016/0165-1765(81)90067-7 (a22)
- Guth, Schmittberger, Schwarze 1982 [M] https://doi.org/10.1016/0167-2681(82)90011-7 (a23)
- Engel 2011, dictator meta-analysis [M] https://doi.org/10.1007/s10683-011-9283-7 (a24, b18)
- MacKillop et al. 2011 [V] https://pmc.ncbi.nlm.nih.gov/articles/PMC3201846/ (b01, b02)
- Jackson and MacKillop 2016 [V] https://pmc.ncbi.nlm.nih.gov/articles/PMC5049699/ (b03)
- Amlung et al. 2019 [M] https://doi.org/10.1001/jamapsychiatry.2019.2102 (b04)
- Imai, Rutter, Camerer 2021 [M] https://doi.org/10.1093/ej/ueaa115 (b05)
- Cheung, Tymula, Wang 2022 [V] https://link.springer.com/content/pdf/10.1007/s10683-022-09749-8.pdf (b06-b08)
- Enke, Graeber, Oprea 2023, as cited [M] https://arxiv.org/pdf/2405.19313 (b09); JEEA 2025 [V] https://doi.org/10.1093/jeea/jvaf009 (d07)
- Hagendorff and Chen, as cited [M] https://arxiv.org/pdf/2405.19313 (b23)
- Babu 2026, persona-driven intertemporal choice [V] https://dergipark.org.tr/en/download/article-file/5923612 (b20, c05)
- Cook, Kazinnik, Modig, Palmer 2026, What do LLMs want [V] https://www.federalreserve.gov/econres/feds/files/2026006pap.pdf (c07, c08)
- Chen, Liu, Shan, Zhong 2023, GPT rationality [V] https://arxiv.org/abs/2305.12763 (c09)
- Mei, Xie, Yuan, Jackson 2024, Turing test [V] https://doi.org/10.1073/pnas.2313925121 (c10)
- Xie et al. 2024, trust behaviour [V] https://arxiv.org/abs/2402.04559 (c15)
- Akata et al. 2025, repeated games [V] https://arxiv.org/abs/2305.16867 (c17)
- Vallinder and Hughes 2024 [V] https://arxiv.org/abs/2412.10270 (c18)
- Piatti et al. 2024, GovSim [V] https://arxiv.org/abs/2404.16698 (c19)
- Manakina, Bogdanov, Lung 2026 [V] https://arxiv.org/abs/2609.29509 (c20, d15)
- Hayes, Yax, Palminteri 2024 [V] https://arxiv.org/abs/2405.11422 (c21)
- Hughes et al. 2018 [V] https://arxiv.org/abs/1803.08884 (c22)
- Fedus et al. 2019 [V] https://arxiv.org/abs/1902.06865 (c23)
- He et al. 2026, value of human time [V] https://arxiv.org/abs/2610.18515 (c25)
- Malberg et al. 2024 [M] https://arxiv.org/abs/2410.15413 (c28)
- Binz et al. 2025, Centaur [M] https://arxiv.org/abs/2410.20268 (c29)
- Li and Shirado 2025 [V] https://arxiv.org/abs/2502.17720 (d01, d02)
- Kitadai et al. 2025 [V] https://doi.org/10.1007/s10726-025-09946-9 (d03)
- Engelmann and Strobel 2000 [V] https://edoc.hu-berlin.de/bitstreams/022f29f4-5c86-44b6-9484-b15b1da7aabb/download (d04)
- Fehr and Schmidt 2006 Handbook chapter [V] https://epub.ub.uni-muenchen.de/726/1/Fehr-Schmidt_Handbook_2005-Munichecon.pdf (d05)
- Dannenberg et al. 2007 [V] https://ftp.zew.de/pub/zew-docs/dp/dp07034.pdf (d06)
- Mazeika et al. 2025, Utility Engineering [V] https://arxiv.org/abs/2502.08640 (d08)
- Gupta and Shenk 2026 [V] https://arxiv.org/abs/2611.37970 (d09)
- Cera Palatsi et al. 2026 [V] https://arxiv.org/abs/2511.04500 (d10)
- Cui, Li, Zhou 2025 [V] https://arxiv.org/abs/2409.00128 (d11)
- Yadav et al. 2026 [V] https://arxiv.org/abs/2505.24255 (d12)
- Oprea and Woodford / Oprea and Vieider 2026 [M] https://www.cognition.econ.columbia.edu/papers/oprea-woodford-behavioral-signatures-of-cognitive-noise.pdf (d14)
- Binmore and Shaked 2010 [M] https://www.econstor.eu/bitstream/10419/94079/1/sfb-tr15-dp164.pdf (d16)

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 16 established claims: 11 confirmed as written, 5 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **A03.10-K02** (reworded: the sources support less). Ross finds higher guilt but lower envy than humans (Fig 1; text says guilt generally follows human behaviour), and Cook's stronger-than-human inequality aversion is a dictator-game result, with Cook also reporting strong aversion to envy-side outcomes; so 'more inequity aversion ... accept lower offers' is not uniformly supported. Corrected claim: In the ultimatum game, Ross et al. find LLMs have higher guilt but lower envy parameters than humans (so they give more and tolerate lower offers); in dictator games, Cook et al. (2026) find most LLMs show stronger inequality aversion than the Nunnari-Pozzi human estimates (ln alpha about -0.86, ln beta about -0.71), with Llama 4 Maverick the exception.
- **A03.10-K06** (reworded: the sources support less). Numbers verified (Babu 74.6/41.3, heroin k about 1.6x, child OR 66.3, Mazyaki only DeepSeek-Reasoner and grok-3-mini approach the target), but 'much more than instructions' is a cross-study comparison on different metrics that no single source makes; heroin 1.6x is a small shift against order-of-magnitude gap to humans. Corrected claim: Persona and context shift LLM intertemporal choice noticeably (disciplined 74.6% vs stressed 41.3% delayed in Babu; heroin persona raises k about 1.6x in Qwen3-4B/8B in Rios-Sialer; child persona OR 66.3 in the Manakina marshmallow agent), while plain 'be future-oriented' prompts reach the maximal shift only in two reasoning models (DeepSeek-Reasoner, grok-3-mini) in Mazyaki; these come from different studies and metrics and are not a direct comparison.
- **A03.10-K07** (now single-source: the sources are not independent). Numbers verified (Mroz 36.3/54.7/80.4 at layer 40 on Qwen3-32B; Rios probe 99.2% at L26), but Mroz, Rios-Sialer and Gupta all share co-author Justin Shenk, so the three sources are one group, and the 32B model is not 'small'.
- **A03.10-K12** (now contested: a source does not say this). MacKillop (d=.15, 46 studies, N=56,013; d=.58 on 57 comparisons) and Jackson & MacKillop (ADHD d=.43) check out, but the transdiagnostic g 0.34 to 0.68 and anorexia -0.30 figures are not in the listed sources (they come from Amlung et al. 2019 JAMA Psychiatry, later corrected in 2023, which is not listed).
- **A03.10-K16** (reworded: the sources support less). Numbers check out (GovSim best survival rate below 54%, universalisation +4 months; GPT-4o declines in all five Vallinder runs, though the paper says the decline is tiny in absolute terms), but Vallinder finds Claude 3.5 Sonnet sustains and improves cooperation, so 'LLM agents fail' is too general. Corrected claim: In GovSim, all but the most powerful LLM agents fail to reach a sustainable equilibrium (best survival rate below 54%) and universalisation reasoning adds 4 months of survival; in Vallinder & Hughes's donation game GPT-4o societies show declining resources in all five runs (a small absolute decline), while Claude 3.5 Sonnet societies sustain cooperation.
