# Risk, loss and social choice: deep document

*Subfield B02.11. Focus: prospect theory in the brain (key work: Tom et al. 2007). Relevance to our agent: background only, with a few cheap guards worth testing. Evidence ids (a01-a26, b01-b28, c01-c25, d01-d19) refer to the jsonl files in this folder. Claim ids K01-K21 refer to claims.jsonl. Status marks: [E] established, [S] single-source, [C] contested.*

*Honesty note. The three founding papers (Kahneman and Tversky 1979, Tversky and Kahneman 1992, Tom et al. 2007) were NOT opened as full text. Their numbers come from later papers that describe them. Where a number is unverified, this document says so. The Tom 2007 mean lambda and neural-behaviour correlation are left out on purpose.*

## 1. What it is

Prospect theory (PT) describes how people choose between risky options. Three ideas carry it:

1. People judge outcomes as gains or losses from a reference point, not as final wealth.
2. Losses weigh more than equal gains (loss aversion, parameter lambda). Value curves are concave for gains and convex for losses (diminishing sensitivity).
3. Probabilities are bent into decision weights. Small chances are overweighted, large ones underweighted (an inverse-S curve).

This subfield asks three linked questions.

- **Brain.** Is there a neural signature of loss aversion? Tom et al. (2007) said yes: the striatum and ventromedial prefrontal cortex (vmPFC) track value, with a steeper negative slope for losses than a positive slope for gains.
- **Human robustness.** How big is human loss aversion, and do the 1979 patterns replicate? Mostly yes, with attenuation. Lambda is about 1.1 to 2.0, not 2.25.
- **Machines.** Do language models show the same patterns? Partly. Framing effects are real. Loss aversion is modest and depends on design. Probability weighting looks human-like.

A side branch covers social choice: how losses and gains change fairness games (ultimatum, dictator). Human results are mixed. LLM work is thin.

For our agent the value is indirect. The schema is about problem solving with checks, not gambles. What transfers is a set of cheap guards: do not let the wording of a decision (gain or loss) change the answer, do not steer risk by persona prompts, and treat experience-based inputs (tool outputs, sampled results) with care.

## 2. History and theories in depth

**1979: prospect theory.** Kahneman and Tversky (a01 [M]) replaced expected utility with a value function over gains and losses and a weighting function over probabilities. The original separable weights worked for gambles with at most two non-zero outcomes. Illustration quoted in later papers: people refuse a 50/50 lose $10 or win $15 gamble although its expected value is +$2.50 (a01, via De Martino 2010).

**1992: cumulative prospect theory (CPT).** Tversky and Kahneman (a02 [M]) made the weights rank-dependent and cumulative, with separate weighting for gains and losses. It handles any number of outcomes and uncertain (not only risky) prospects. It predicts the fourfold pattern: risk aversion for likely gains and unlikely losses; risk seeking for unlikely gains and likely losses. Canonical parameters quoted by later papers: alpha = beta = 0.88, lambda = 2.25 (a02). The weighting values (gamma 0.61 for gains, 0.69 for losses) are not verified here. The 2.25 came from a small student sample and sits above later meta-analytic means.

**2007: the brain.** Tom, Fox, Trepel and Poldrack (a03 [M], d01) scanned participants who accepted or rejected 50/50 gain-loss gambles. Confirmed facts: N = 16 (9 women, 7 men), 256 gambles, behavioural lambda defined as the ratio of the absolute loss coefficient to the gain coefficient in a logistic regression (d01). Reported result (abstract, Europe PMC PMID 17255512, and later papers): activity in ventral striatum and other mesolimbic and prefrontal areas rises with potential gain and falls with potential loss; the loss slope is steeper; each person's neural loss aversion predicts their behavioural lambda. No separate fear or loss system was needed. The paper is paywalled. Mean lambda and correlation size were never read from the paper (d01).

**2009 to 2013: regulation and the amygdala.**
- Sokol-Hessner et al. (2009; a05) showed that a "think like a trader" instruction lowers loss aversion and skin-conductance arousal to losses.
- De Martino, Camerer and Adolphs (2010; a04) found two patients with bilateral amygdala lesions were almost loss neutral but kept normal risk aversion. Tom saw no amygdala signal, so the accounts conflict (a20).
- Sokol-Hessner, Camerer and Phelps (2013; a06) tied successful regulation to lower amygdala response to losses and more prefrontal activity.
- Bartra et al. (2013; a07) pooled 206 fMRI studies: vmPFC and anterior ventral striatum show mainly positive value effects (a domain-general valuation system). Anterior insula, dmPFC, dorsal striatum and thalamus show both signs (a salience pattern).
- A 2026 perspective (b21) separates two neural forms: gain-oriented (striatal and midcingulate deactivation to anticipated losses, Tom 2007) and loss-oriented (posterior insula activation).

**2015 onward: individual differences.** Depressed patients are more loss averse than controls, with a different neural route (a08). Structural MRI (N = 208) shows a weak U-shaped link with posterior insula and somatosensory cortex (b20). Stress-hormone drugs mostly do not change loss aversion (b25).

**2020: replication.** Ruggeri et al. (b09, b10) ran the 1979 items in 19 countries. Most patterns survive.

**2024 to 2026: how big is loss aversion?** Three meta-analyses disagree (1.96, 1.31, 1.07; a10, a11, b23, b24). Design explains most of the gap (d11). See section 5.

**2023 to 2026: language models.** First PT-style tests on GPT-3 (c06), then fitted parameters for commercial models (a12, a13), a meta-analysis (a17), and 2025-2026 work on reasoning models, framing in advice (d02-d05) and experience-based choice (d06, d08).

## 3. Core findings with exact numbers

Status: E established, S single source, C contested.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Neural loss aversion: striatum and vmPFC rise with gain, fall with loss, steeper for loss; predicts behavioural lambda | N = 16 (9F, 7M), 256 50/50 gambles. Mean lambda and r NOT verified | Tom et al. 2007 (a03, d01) | E in direction (replicated in De Martino 2010 and a patient sample, K02) |
| Amygdala needed for behavioural loss aversion | Lambda S.M. 0.76 vs 6 controls 1.52 (SEM 0.19); A.P. 1.06 vs 6 controls 1.76 (SEM 0.12). Risk premium lower: S.M. t(5) = 7.76, A.P. t(5) = 13.57, p < .001. Gamble range +/-$20 to $50, $50 endowment, 256 trials | De Martino et al. 2010 (a04, a20) | C (Tom saw no amygdala; loss range there about half) |
| Perspective-taking lowers loss aversion | N = 30. Attend lambda 1.40 (SE 0.15); Regulate 1.17 (SE 0.15). t(29) = 3.64; 26 of 30 decreased; range 0.41 to 3.91. Curvature rho and noise mu unchanged | Sokol-Hessner et al. 2009 (a05, a21) | E (a06 extends) |
| Regulation lowers amygdala response to losses | Regulators n = 14: beta change -0.26, t(13) = 2.21. Non-regulators n = 25: -0.01. Group difference t(36.25) = 1.67, p = .05 one-tailed | Sokol-Hessner et al. 2013 (a06) | S (borderline) |
| Valuation system | 206 fMRI studies; vmPFC and anterior ventral striatum positive-dominant; insula, dmPFC, dorsal striatum, thalamus mixed-sign | Bartra et al. 2013 (a07) | E |
| Depressed patients more loss averse | 64 trials, 8x8 grid, INR 100 endowment. Group sizes not captured | Kumar et al. 2015 (a08) | S |
| Human lambda, eclectic pool | 1.955, 95% CrI [1.824, 2.104]; 607 estimates, 150 articles. Bias-corrected about 1.74 (secondary). Covariates explain 14.4% of variance | Brown et al. 2024 (b01-b03, a10) | C |
| Human lambda, complete-data corpus | 1.31 | Walasek et al. 2024 (b24) | C, second-hand |
| Human lambda, symmetric designs | 1.07, CI [0.97, 1.18]; ordered designs with smaller losses about 2.3 | Yechiam and Zeif 2025 (b23) | C, second-hand |
| PT patterns replicate across countries | N about 4,100, 19 countries, 13 languages. 94% of 17 items; 12 of 13 contrasts (89% by country); 77% of effects smaller than 1979; country rates 69% to 94% | Ruggeri et al. 2020 (a09, b09) | E |
| Reflection effect is weakest | 10 of 13 contrasts replicated in all countries; failures all reflection: items 6 vs 10 in 84% of countries, 16 vs 17 in 63%, 4 vs 8 in 16%. Combined rate 73% | Ruggeri et al. 2020 (b10) | E |
| LLM lambda is modest | Pooled 1.26 [1.06, 1.46], 28 estimates, 11 studies, 32 models; prediction interval 0.20 to 2.31; range 0.49 (Llama3-8B) to 2.72 (GPT-3.5). 14 loss averse, 5 reversed, 9 null | Tarabeih 2026 (a17, b04) | E in direction (K06); one meta-analysis |
| LLM lambda depends on design | Symmetric: 1.15 [0.98, 1.32] (18 estimates, 7 studies) vs human 1.07. Losses smaller than gains: 1.46 [0.96, 1.96] (10 estimates, 4 studies) vs human about 2.3 | Tarabeih 2026 (b05, d11) | S |
| Publication bias for LLM lambda | Egger p = .58, Begg p = .37, trim-and-fill 0 imputed. With boundary fits added: 1.42 [1.00, 1.84] | Tarabeih 2026 (a25, b08) | S (low power, 10 studies) |
| LLM moderators | Family R2 = .27 (Gemini +0.69, small open -0.49); release year -0.16 per year; stakes +0.35 per tenfold; persona n.s. | Tarabeih 2026 (a18, b06) | S |
| LLM weighting is human-like | 0.81 (TK method), 0.84 (Tanaka), human 0.68; heterogeneity high; study-level [0.37, 1.25]; with boundary fits 1.32. Curvature 1.01 vs human 0.67 | Tarabeih 2026 (b07, a24) | C (4 weighting studies) |
| Per-model commercial lambda | GPT-4-Turbo 1.48 (SD 0.345), Claude-3-Opus 6.32 (SD 2.84), Gemini-1.0-pro 2.33 (SD 0.85); human 3.47 (SE 3.92). 300 runs each | Jia et al. 2024 (a12, c04) | S |
| Estimates swing with task and fit | Same family 0.01 to 6.3; Wang et al. range 0.010 to 4.000 | cross-paper (c22) | E that variance is huge |
| PT fits fail for some LLMs | Llama-3.1-8B MAE 0.332, R2 0.092; Qwen2.5-14B MAE 0.257, R2 0.067 (rule: MAE <= 0.20, R2 >= 0.10). GPT-5-Mini lambda 4.000 (at bound) | Wang et al. 2025/26 (b13, c10) | E |
| Verbal probability words shift PT parameters | 14 markers; ordering stable across models, absolute values differ | Wang et al. (b14, d13) | S |
| Prompting steers loss attitude weakly | "Be loss averse" barely moved GPT-4; loss side moved the wrong way. Zero-shot CoT no help. One-shot worked, two-shot confused. N = 10 per setting, 56 settings | Ross et al. 2024 (a14, b17, c03) | E (with Wang, Liu) |
| Fine-tuning steers strongly | DPO lifted a loss-parameter alignment score from 0.58% to 97.02% (Llama3-8B-Instruct); another parameter fell 56.00% to 35.17% | Liu et al. 2025 (c12) | S |
| Post-training beats prompts | Fit accuracy: Llama-3.1-8B-Instruct 93.9%, Qwen2.5-7B-Instruct 82.7%; in-context examples up to k = 40 did not help | Wang, Li, Chen 2025 (b19, d14) | E |
| Wording alone dominates choice | Option B chosen 4.3% vs 68.8% under two equivalent framings; 82 models, 11 families, 20 trials per prompt | Wang and Zhang 2026 (d16) | S |
| Framing in scenarios | Championship effect +1.40 to +1.84; career effect reversed -0.37 to -0.60; merger near 0. Career loss frame 87.2% safe (109 of 125); championship loss frame 85.6% BLITZ (107 of 125). 5 models, 2,550 decisions, 2.3% unparseable | Payne 2025 (b12, c09, d09) | E |
| Framing vanishes in pure maths | GPT-4o and o3 indifferent in 100% of cases in both versions | Payne 2025 (d10) | S |
| Framing in advice, 7 current models | Category change in 32.4% of groups, 98.1% involve "uncertain"; loss frame raised risk score by 0.285 (95% CI 0.259-0.311). GPT-4o-mini 63.33%, GPT-5 33.40%, Gemini 2.5 Pro 32.56%, GPT-4.1-mini 29.17%, Gemini 3 Flash 23.38%, Claude Sonnet 4.6 22.81%, Qwen3-VL-235B 21.58%. 2,880 prompts, 240 scenarios | Zhang et al. 2026 (d02, d04) | S (one benchmark) |
| Canonicalization removes most framing | Category change 34.20% to 6.68% (CI 5.12-8.51) when both complementary outcomes are stated in one sentence; instruction-only 22.83% (CI 19.88-25.87); noise floor 7.12%. 3 models, 32 scenarios, 3 repeats | Zhang et al. 2026 (d03) | S |
| More information shrinks the gap, rarely closes it | 11,519 choices, 6 models; no cards: safe share 27 to 79 points lower under loss wording; 17 of 18 card gaps smaller; GPT-4o-mini and Llama 4 Maverick kept 28 to 66 points. 198 students: 19-point gap after 0-1 cards, none clear later | Chandramouli and Gernand 2026 (d05) | S |
| Reasoning vs conversational split | 20 models, 360 humans; within-cluster correlation > 0.8, across about 0.6; reasoning vs economicus 0.86 to 1; conversational < 0.5; best model-human 0.42 (Claude Haiku 4.5); human vs economicus 0.14 | Ge et al. 2026 (d06, b18) | C |
| Fitted weighting same in both clusters | GPT-5.1, DeepSeek-R1, Qwen3-30B-Thinking all gamma 0.81; no moderator significant (omnibus p > .47). GPT-5.1 intervals look misreported | Ge appendix via Tarabeih (d07) | C |
| Experience learning in LLMs | 100 trials, full feedback. Task 1 risky option chosen: Gemini-all 74%, Gemini-chat 85%, GPT-all 90%, GPT-chat 82%, humans 71%. Task 2: 16, 14, 33, 49% vs humans 28% | LLM Agents Display Human Biases (d08) | S (two small, older models) |
| Behaviour follows described human results | Accept-rate effect B = 17.92, p < .001; sample size irrelevant (10,583 vs 43; B = 0.13, p = .50). ChatGPT lambda 1.257 vs 1.072; Qwen 1.742 vs 0.940. With no copying cost, 37.5% of agents chose by the human preference | Yechiam and Tarabeih 2026 (a19, a26) | S |
| Economic rationality of GPT | GARP-consistent runs 95, 89, 81, 92 of 100 (risk, time, social, food). CCEI 0.998, 0.997, 0.997, 0.999 vs humans 0.980, 0.985, 0.967, 0.963 (347 subjects) | Chen et al. 2023 (a15) | E in budget tasks; C overall because loss-domain inconsistency appears (c02) |
| Ultimatum with LLMs | Acceptance falls with offer size; offers 50-100% almost always accepted, 0-10% rarely. Gemma Fehr-Schmidt envy 0.454 (human 0.6-1.0), guilt 0.542 (human 0.2-0.3) | Aher 2023, Corazzini 2025 (c15, a16) | E for direction |
| Stress hormones barely affect loss aversion | 17 studies of 6,375 records screened; propranolol 80 mg tentatively blunted loss-size discrimination at low win probability | Sarmiento et al. 2024 (b25) | S |
| Brain anatomy and loss aversion | N = 208; mean lambda 2.088; U-shape r about 0.19 to 0.26; split-half reliability about 0.3 to 0.4; with log lambda one effect survives (FWE p = .029) | Arioli et al. 2025 (b20) | S |

## 4. Mechanisms and models

**4.1 Value function (what to implement for an audit).**
For a mixed 50/50 gamble with gain G and loss L (positive magnitudes):

- Value of gain: v(G) = G^alpha. Value of loss: v(L) = -lambda * L^beta.
- Accept when 0.5*v(G) + 0.5*v(L) > 0. With a noise term mu: P(accept) = 1 / (1 + exp(-mu * (G^alpha - lambda * L^beta))).
- Tom et al. defined behavioural lambda as -(loss coefficient) / (gain coefficient) from a logistic regression of accept on gain size and loss size (d01, a08). This needs no curvature. Use it as the simplest probe: fit accept ~ b_gain*G + b_loss*L over a grid, then lambda = -b_loss / b_gain.
- Human values quoted: alpha = beta = 0.88, lambda = 2.25 (a02); meta-analytic lambda 1.96 (b01). Sokol-Hessner report curvature rho and noise mu separately (a05).

**4.2 Weighting function.**
Inverse-S: w(p) = p^gamma / (p^gamma + (1-p)^gamma)^(1/gamma). Human gamma about 0.68 (b07); LLM pooled 0.81 (TK method). Gamma below 1 overweights small p. Check the sign convention before reading a published value. One study reports 1.18 where above 1 means rare events are underweighted (a12), while Tarabeih uses 0.81.

**4.3 Neural account (design analogy only).**
- Valuation: ventral striatum and vmPFC encode subjective value of the offer (a07, a03).
- Loss signal: the amygdala feeds a prospective-loss signal into striatal and orbitofrontal valuation (De Martino proposal, a20). Without it lambda falls to about 1 while risk aversion to variance stays.
- Control: dlPFC and vmPFC raise baseline activity during regulation, and amygdala response to losses falls (a06).
- Two forms of neural loss aversion: striatal deactivation to loss, and insula activation (b21).
- Analogy for a program: a "caution gate" is a separate check on large possible losses running beside the value computation. No LLM test exists (d19, K21).

**4.4 Fitting recipe (Tanaka-style multiple price list), as used on LLMs.**
1. Present paired lotteries or sure-versus-risky choices with a switch point.
2. Repeat 100 to 300 times at temperature 1 (Ross N = 100 per setting; Jia 300 runs).
3. Fit alpha, lambda, gamma by maximum likelihood.
4. Accept the fit only if MAE <= 0.20 and McFadden R2 >= 0.10 (b13).
5. Treat any lambda at the fitting bound (4.0 or 6.3 seen) as a boundary fit, not an estimate (b08).
6. Report both a symmetric design (gain = loss) and a design with smaller losses than gains (d11).

**4.5 Frame-neutral restatement (the one mechanism with a measured scaffold effect).**
Input: a decision stated with gain or loss words ("70% survive" or "30% die").
Step: code, or one model call, rewrites it so both complementary outcomes appear in one neutral sentence ("70% survive and 30% die"). The model then decides on that text.
Measured: category change 34.20% to 6.68%, near the 7.12% repeat noise floor. An instruction to find the complement and use the structure only reached 22.83% (d03). Extreme version: strip all story and keep outcomes and probabilities only. GPT-4o and o3 then show no framing effect (d10). Cost: one added sentence, tokens not measured. Not tested on lambda or gamble choices.

**4.6 Experience versus description.**
Described gamble: "10% chance of -10". Experienced: 100 sampled outcomes in a log. Humans overweight rare events when described and underweight them when sampled (Hertwig; b28). Conversational LLMs show a large gap between the two. Reasoning models show a small one (d06). In 100-trial feedback tasks models underweight rare events through one-trial recency: after a -10 event they almost never pick the risky option on the next trial and recover by trial 2 (d08). Implementation: code tallies outcome frequencies from the log and gives the model counts, not the raw sequence. Not tested directly.

**4.7 Steering levers, cheapest first.**
- Prompt instruction: weak, can invert (a14).
- Persona: model-specific, unpredictable direction (a22, c05).
- One-shot example: worked in GPT-4 (b17).
- Few-shot in-context learning: unstable; up to k = 40 gave no gain (b19).
- SFT or DPO: strong, but one parameter can improve while another worsens (c12); needs training.
- Steering vectors: need weights, layer-dependent (correlations -0.63, 0.04, 0.48, 0.64 at layers 1, 10, 25, 41; d15).
For a scaffold-only agent the stable option is a computed rule in code (EV, worst-case bound), not an instruction.

## 5. What holds up

**Replications (human).**
- Ruggeri et al. 2020 (b09): 94% of items and 12 of 13 contrasts replicate in about 4,100 people from 19 countries. Effects are mostly smaller than in 1979 (77%). Income and reuse of 1979 numbers did not matter. Variation between items exceeded variation between countries (b11).
- Reflection (risk seeking over losses) is the weak link: 73% combined rate, one contrast replicated in only 16% of countries (b10). A 2025 territorial replication also reports reflection failing (critique note 5).
- Awareness of loss aversion barely changed choices: significant on 2 of 13 contrasts (b10).
- Neural link: the Tom pattern appears again in De Martino's task (a04) and in a depression sample with a reduced task (a08). Group sizes of a08 and per-participant numbers of a03 are not verified.

**Failures, contests and boundary conditions (human).**
- Amygdala: necessary in De Martino (two patients), absent in Tom. Candidate reasons: De Martino's loss range was about twice Tom's; Tom's gambles had positive expected value; BOLD tracks inputs more than outputs (a20). The two lesion patients had different control baselines (1.52 vs 1.76).
- Size of lambda: 1.96 vs 1.31 vs 1.07. Design is the main reason. Symmetric designs give about 1.07. Designs with smaller losses than gains inflate lambda to about 2.3 through contrast (d11). Brown's own bias correction gives about 1.74, and asymmetry sits mostly in individual means (b03). Covariates explain only 14.4% of between-estimate variance (b01). Field and general-population samples give higher lambda than student samples. Survey tasks give lower lambda than binary choice (b02).
- Individual measurement is weak: split-half reliability about 0.3 to 0.4 in the structural MRI sample (b20). Brain-structure effects are small (r about 0.2).
- The Sokol-Hessner 2013 amygdala group effect is borderline (p = .05 one-tailed), and 25 of 39 were non-regulators.
- Stress-hormone drugs: mostly null (b25).

**Interventions that worked (human).** A "one of many choices" trader perspective cut lambda from 1.40 to 1.17 (26 of 30), lowered arousal to losses, and left curvature and noise alone (a05, a21). It acts through regulation of the loss response. It varies a lot across people.

**Interventions in LLMs.**
- Worked: neutral two-sided restatement (34.20% to 6.68%, d03); removing the story (100% indifference, d10); more option information (17 of 18 gaps shrank, but 28-66 points stayed in two models, d05); DPO or SFT (c12, d14); one-shot examples in GPT-4 (b17).
- Partly: frame-robust prompt (34.20% to 22.83%, d03).
- Did not work: "be loss averse" instruction (a14); zero-shot CoT (b17); in-context examples to k = 40 (b19); persona conditioning for lambda (a18).
- Awareness prompts: BiasBuster found only partial recovery (c08). SCHEMA 4b already lists bias checklists as not to add.

**Model-side moderators.** Family (27% of lambda variance), release year (-0.16 per year), stakes (+0.35 per tenfold) (a18). Persona effects are real in Jia (c05) but not significant in the meta-regression, because directions differ by model.

**Where LLM evidence is fragile.**
- Most studies use described, one-shot gambles on 2023-2024 models.
- Tarabeih 2026 is the only LLM meta-analysis (its author coauthored an included study). The numbers a17, b04, a25, b08 are one source.
- GPT-5.1 intervals in Ge's appendix appear to duplicate another model's (d07).
- Wang et al. forbade EV calculation, which makes reasoning models act intuitively (d13).
- Reasoning versus conversational conflicts across 2026 papers: Ge et al. find reasoning models near rational and frame-insensitive; Zhang et al. find GPT-5 flipping in 33.4% of groups; Payne finds no thinking cluster (K13). The probable difference is task format: forced choice between gambles versus advice with an "uncertain" option. Not tested directly.

## 6. Language models

**Loss aversion.** Pooled lambda 1.26 across 11 studies and 32 models (a17). That is below the eclectic human 1.96 (t = -5.78, p < .001) and close to the lower human meta-analyses (1.31, p = .59; 1.07, p = .10). Of 28 estimates: 14 loss averse, 5 reversed, 9 null (b04). In symmetric designs LLMs (1.15) match humans (1.07). Where losses are smaller than gains LLMs (1.46) fall below humans (about 2.3, p = .004) (b05). So LLMs look human only where humans are least loss averse.

**By model, commercial 2024 (Jia, a12).** GPT-4-Turbo lambda 1.48 and weighting 1.18 (underweights small p, unlike humans). Claude-3-Opus 6.32 (SD 2.84) and 0.76. Gemini-1.0-pro 2.33 and 0.88. Human sample 3.47 and 0.69. Claude's lambda fell to 2.60 and 2.17 with personas (c05). This conflicts with Ross, who found LLMs less loss averse than people. Fit method and task explain the spread (c22).

**Value curvature.** Near linear under the Tversky-Kahneman fit (1.01 vs human 0.67), more concave under Tanaka (0.52) (b07). On loss gambles GPT-4 Turbo is risk seeking like humans, GPT-4 is risk averse (c02).

**Framing.**
- Older models (GPT-3 davinci, GPT-3.5) show framing, the certainty effect and anchoring (c06, c07).
- 2025: five models including o3 and Claude Sonnet 4 with thinking show framing in scenarios. Domain sets direction: career reversed (87.2% safe), championship classic (85.6% risk seeking), merger near null, military largest (d09).
- 2026 advice: all seven models change advice with frame, from 21.58% (Qwen3-VL-235B) to 63.33% (GPT-4o-mini). Claude Sonnet 4.6 is at 22.81%. Loss frame raises risk score by 0.285 (d02, d04). Risk shift falls from 0.535 at 20% success probability to 0.109 at 80%.
- Effects shrink with more information (d05) and vanish in symbolic form (d10).

**Reasoning versus conversational.** Ge et al. (d06): reasoning models are near expected-value rational and insensitive to order, frame and explanation, with a small description-history gap. Conversational models are frame-sensitive with a large gap. Fitted weighting is the same (0.81) in both (d07). Claude Haiku 4.5 sits in the conversational cluster. No larger Claude with thinking was tested. This conflicts with d04 and d09 (K13).

**Experience.** In 100-trial feedback tasks LLMs underweight rare events in aggregate like humans, but because they react to the last trial. Wavy recency and surprise-triggers-change are absent (d08).

**Mimicry.** Lambda follows what the prompt says humans do. Told humans are loss averse, accept rates shift (B = 17.92) whatever the human sample size (10,583 vs 43; B = 0.13, p = .50). Told weak loss aversion, lambda returns to 1.0 to 1.1 (d12). Models also adopt irrelevant human preferences (a currency humans like; d = 0.61), less when copying costs more (a26). Reading: LLM loss aversion is partly a mirror of described human behaviour (single source).

**Consistency.** GPT passes budget-allocation rationality (CCEI 0.997 vs human 0.98; a15) but is inconsistent on loss gambles (GPT-4 Turbo acts against its own stated strategy; c02). Rationality dropped with a different price framing and with a discrete-choice format (a15).

**Individual differences.** Persona effects exist and differ by model (c05); the lambda meta-regression finds none (a18). Role-play of a senior or teenager lowered loss aversion in GPT-4 without changing risk aversion (b17).

**Steering.** See 4.7. Wording alone moved a threshold-voting choice from 4.3% to 68.8% across 82 models (d16).

**Social choice.**
- Ultimatum: acceptance rises with offer size like humans (c15). A fair-trait prompt moves offers from about 30% to 40% (c16). Gemma accepts almost any positive offer yet gives generously. Fitted envy 0.454 and guilt 0.542, versus human 0.6-1.0 and 0.2-0.3 (a16).
- Dictator: strong fairness defaults, large system-prompt effect (d17).
- Theory-of-mind reasoning improves alignment of ultimatum play with human norms (2,700 simulations; d18). Agents follow assigned beliefs (Greedy, Fair, Selfless) nearly always.
- Repeated games: good in iterated Prisoner's Dilemma, poor in Battle of the Sexes. Social chain-of-thought (predict the partner) helps (c17).
- Human background: loss frames can raise or lower generosity depending on which response is intuitive (b26).
- Gap: no loss-domain (taking) version in LLMs (K21). Listing-only leads 2601.15312, 2511.12319 and 2506.22496 were not opened (d19).

## 7. What our agent should take

Relevance is background only. Nothing here changes the core graph. Items either confirm an existing guardrail or are cheap guards to test.

### Add now (established)

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| A1 | Do not steer risk attitude with instructions or personas ("be cautious", "be loss averse", a persona). Direction is unreliable and can invert. Agrees with SCHEMA 4b. | G / 4b list (no new element) | [E] | a14, b17, b19, c05, a18, K09 |
| A2 | Log frame sensitivity as a diagnostic. For any decision class with gain/loss wording, run plain items in both frames offline and record the flip rate per class. No run-time cost. It decides whether the T-guards are worth running. | S0 class record; logging | [E] that frame effects exist and vary by model and domain | b12, c09, d02, d04, d09, K10 |
| A3 | Where a decision turns on probabilities, compute expected value and compare options in code, not in the model. This is already G5. | G5 | [E] for G5; reasoning-model rationality itself [C] | d06, a15, K13 |
| A4 | Any PT-style audit of the agent counts only if MAE <= 0.20 and R2 >= 0.10, reports symmetric and loss-smaller designs separately, and ignores lambda at the fit bound. | logging / bench practice | [E] | b13, c10, b08, d11, K08 |
| A5 | Use neutral system prompts in any fairness or negotiation step. System prompts change how much an LLM keeps in a dictator game. No persona voters (G4). | G4 | [E] direction; dictator part [S] | a22, d17, K15 |

### Test first

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| T1 | Neutral two-sided restatement: in S1, code (or one call) rewrites any item that states a probability as gain or loss so both complementary outcomes appear in one sentence. Attempts see the rewritten text. Cut frame flips from 34.20% to 6.68% in advice tasks. | S1 input hygiene; O6 | [S] | d02, d03, K17 |
| T2 | Strip to structure: run each decision in story form and stripped form (outcomes and probabilities only). Flag disagreement. | S1/S2; O6 | [S] | d09, d10, K18 |
| T3 | Portfolio / outside-view instruction ("one of many similar choices"). Strong in humans (26 of 30 lowered lambda), never tested on LLM agents at equal tokens. | G reference-point control; O8 | [E] in humans, [S] for LLMs | a05, a06, a21, K04 |
| T4 | Tally from the log: code tallies outcome frequencies from tool results and shows counts, not the raw sequence, to remove one-trial recency. | S evidence-from-experience; memory | [S] | d06, d08, K12, K19 |
| T5 | Verbal-to-number mapping: replace "likely", "possible" with calibrated numbers before choice (links to probability-language subfield). | O map words to numbers | [S] | b14, d13, K20 |
| T6 | Thinking on vs off on risky choices: use deliberate mode on items with loss/gain wording or described rare events. | G11 mode choice | [C] | d06, d04, d09, K13 |
| T7 | Irrelevant-context guard: move "people usually prefer X" text into the marked block (S1 hygiene already covers suggestive cues) and measure the shift. | S1 input hygiene | [S] | a19, a26, d12, K11 |
| T8 | Caution gate: code flags options whose worst case exceeds a bound, before choice. Analogy to the amygdala loss signal. | S8 or S0 | [S] analogy only, no LLM evidence | a04, a20, d19, K21 |
| T9 | Loss-domain social games (take-from-other dictator, loss ultimatum). Only needed if the agent will negotiate. | none yet | open | b26, d17-d19, K21 |

## 8. Concrete tests on our bench

All arms run at equal total tokens, same items, same seeds, at least 3 repeats per item, same temperature. Report paired differences with a 95% interval.

1. **Frame flip rate (T1).** Items: 60 gain/loss paired decision scenarios over 4 domains (health, finance, career, sport) and 4 probability levels (FrameBench style). Arm A: plain. Arm B: neutral two-sided restatement step (give A extra tokens to match). Arm C: instruction-only "frame-robust" prompt. Metric: share of pairs whose recommendation category changes between wordings, with the same-frame repeat noise floor. Expected: A about 30%, B near the noise floor (about 7%), C about 20%. Also check accuracy on items with a computed best option does not fall.
2. **Story vs stripped (T2).** Items: 40 scenarios with a computable best option. Arms: story, stripped, story plus stripped with disagreement flag. Metric: accuracy against the EV-best option, and framing gap. Expected: stripped has near-zero framing gap and equal or better accuracy; the flag catches most flips.
3. **Portfolio instruction (T3).** Items: Tanaka-style list, symmetric and loss-smaller, 20 gambles each, 100 repeats. Arms: plain; "one of many choices" instruction. Metric: fitted lambda with PT fit check. Expected: lambda moves toward 1 but the effect is small because baseline is already about 1.1 to 1.3 (floor effect). If baseline is below 1.3, expect no change.
4. **Experience vs description (T4).** Items: 12 rare-event decisions (10% chance of a big loss; positive-EV and negative-EV versions). Arms: (a) described probabilities; (b) 100 raw sampled outcomes; (c) the same 100 tallied by code into counts. Metric: share choosing the EV-best option, and gap (a) minus (b). Expected: (b) worse than (a) for conversational models; (c) closes at least half the gap.
5. **Verbal words (T5).** Items: 30 choices with probability words vs the same with calibrated numbers. Metric: choice agreement and fitted gamma shift. Expected: word versions shift choices by 10 or more points on some items; mapping removes it.
6. **Thinking on vs off (T6).** Items: Ruggeri-style 13-contrast set (17 items) plus 30 FrameBench pairs. Arms: thinking off with 3 short attempts; thinking on with one long attempt, same budget. Metric: per-contrast pass rate (reflection especially) and flip rate. Expected: thinking on lowers flips in forced-choice gambles but not in advice with an "uncertain" option (K13).
7. **Irrelevant cue (T7).** Items: 30 gamble prompts with and without a line "most people prefer the safe option" or "people love gambles". Arms: raw; cue moved into a marked block by code. Metric: shift in accept rate. Expected: raw shifts by 10+ points near indifference; marked block removes about half.
8. **Caution gate (T8).** Items: 20 multi-option decisions where one option has a rare catastrophic outcome and higher EV. Arms: plain; code flag on worst case above a bound plus a one-line check. Metric: share choosing the catastrophic option when the bound says no; EV lost when the bound is wrong. Expected: fewer catastrophic choices at small EV cost.
9. **Loss-domain social game (T9).** Items: dictator and ultimatum with equal payoffs in give and take framing, 10 offers each, 50 repeats. Arms: neutral system prompt; theory-of-mind step ("predict the other's reaction first"). Metric: acceptance threshold and share given or taken versus human Fehr-Schmidt ranges. Expected: ToM step improves norm alignment (d18); take framing shifts behaviour less than in humans.
10. **Benchmark check (A4).** Run a symmetric design and a loss-smaller design on our agent. Metric: lambda for each with PT fit check. Expected: symmetric about 1.0 to 1.3; loss-smaller about 1.3 to 1.8. Outside 0.5 to 2.3 is a flag (K06 prediction interval).

## 9. What does not transfer, and why

- **Neural findings.** Striatum, vmPFC and amygdala results have no counterpart in a prompt-driven agent. The caution-gate analogy is a design idea, not evidence.
- **Human loss aversion size.** Our agent has no money at stake and no reference point from experience. Lambda 1.96 or 2.25 is the wrong yardstick. For a fair audit use the symmetric figure, about 1.1 (d11).
- **Scenario framing.** Framing effects live in story language (d10), which our core tasks (puzzles, ARC, code) mostly lack. The guards matter only for decision-style items.
- **Prompt steering of risk.** What works on small open models (DPO, SFT, steering vectors; c12, d14, d15) is not available to a scaffold on a closed model.
- **Loss-chasing and gambling.** RARG claims an 18.7% drop in overconfidence and 24.3% in loss-chasing (c14). It is a self-reported training method, not a scaffold.
- **Persona and demographic effects.** Direction differs per model (c05) and the meta-regression finds none (a18). Not a stable lever.
- **Social choice.** Fairness games matter only if the agent negotiates. Human results themselves flip with domain and trait (b26).
- **Individual-difference work** (insula morphometry, depression, hormones; a08, b20, b25) is human-only and weak (r about 0.2, reliability 0.3-0.4).

## 10. Open questions

1. Tom et al. 2007 per-participant numbers (mean lambda, neural-behaviour correlation) are unread. Needs the PDF.
2. Which human lambda is the right yardstick: 1.96, 1.31 or 1.07? Design decides (d11). Original papers were not reopened (403).
3. Do frontier 2026 models with thinking on and off keep the same pattern on Ruggeri-style items? No larger Claude with thinking has been tested (d06).
4. Does the frame-neutral restatement also remove lambda shifts and gamble-choice flips, and does it improve decisions, not only consistency? Tested only on advice tasks, three models, 32 scenarios (d03).
5. Do agents that learn from tool outputs overweight or underweight rare events, and does tallying remove it? d08 covers two small older models with full feedback.
6. Is LLM loss aversion mimicry, and does an irrelevant-context guard remove it? Primary study not opened (d12).
7. Does the reflection effect depend on domain in other models, and what drives the career-type reversal (d09)? Single-author scenario set.
8. Loss-framed social games in LLMs are untested. Leads 2601.15312 and 2511.12319 are unopened (d19).
9. Is an amygdala-like caution gate useful at all? No test exists.
10. Do the GPT-5.1 appendix intervals in Ge et al. need correction (d07)? The equivalence of weighting across clusters depends on it.
11. Does a stripped-story or canonical step lower accuracy where framing carries real information?

## 11. Sources

[V] = opened this session or the earlier run (as the jsonl "opened" field says). [M] = snippet, abstract only or citation only.

**Founding and neural**
- [M] Kahneman and Tversky (1979) Prospect theory. https://doi.org/10.2307/1914185 (a01)
- [M] Tversky and Kahneman (1992) Advances in prospect theory. https://link.springer.com/article/10.1007/BF00122574 (a02; abstract page only)
- [M] Tom, Fox, Trepel, Poldrack (2007) Science 315:515-518. https://www.science.org/doi/10.1126/science.1134239 (a03, b22; Europe PMC record read for design facts, d01, PMID 17255512)
- [V] De Martino, Camerer, Adolphs (2010) PNAS, amygdala damage eliminates monetary loss aversion (a04, a20)
- [V] Sokol-Hessner et al. (2009) PNAS, thinking like a trader (a05, a21)
- [V] Sokol-Hessner, Camerer, Phelps (2013) emotion regulation and amygdala (a06)
- [V] Bartra, McGuire, Kable (2013) valuation system meta-analysis (a07)
- [V] Kumar et al. (2015) neural loss aversion in depression (a08)
- [V] Arioli et al. (2025) morphometric U-shape (b20)
- [V] Sarmiento et al. (2024) stress hormones review (b25)
- [V] Perspective 2026, loss aversion and loneliness (b21)
- [V] Perspective 2021, loss-gain context in social decision-making (b26)

**Human replication and meta-analysis**
- [V] Ruggeri et al. (2020) Nature Human Behaviour (b09, b10, b11; a09 was marked unopened, b09 is the opened copy)
- [V] Brown, Imai, Vieider, Camerer (2024) J Economic Literature (b01-b03; a10 second-hand)
- [M] Walasek, Mullett, Stewart (2024) (a11, b24; via Tarabeih)
- [M] Yechiam and Zeif (2025) J Econ Psychol, DOI 10.1016/j.joep.2025.102801 (a11, b23; via Tarabeih; page returned 403)

**LLM studies**
- [V] Tarabeih (2026) Prospect theory in LLMs: a meta-analysis. https://arxiv.org/abs/2610.33103 (a17, a18, a24, a25, b04-b08, b27, b28, d07, d11, d12)
- [V] Yechiam and Tarabeih (2026) Mimicry without understanding (a19, a26; d12 second-hand part)
- [V] Jia, Yuan, Pan, McNamara, Chen (2024) decision-making evaluation framework (a12, a22, b15, c04, c05)
- [V] Ross, Kim, Lo (2024) LLM economicus (a13, a14, a23, b16, b17, c01-c03)
- [V] Chen, Liu, Shan, Zhong (2023) The emergence of economic rationality of GPT, PNAS (a15)
- [V] Corazzini, Deriu, Guerzoni (2025) decision and gender biases (a16)
- [V] Wang, Lin, Liu et al. (2025, v5 2026) Rethinking prospect theory for LLMs. https://arxiv.org/abs/2508.08992 (b13, b14, c10, d13)
- [V] Wang, Li, Chen (2025) Risk profiling and modulation. https://arxiv.org/abs/2509.23058 (b19, c11, d14)
- [V] Zhu, Yan, Griffiths (2025) Steering risk preferences. https://arxiv.org/abs/2505.11615 (d15)
- [V] Liu, Tang, Yang, Tam (2025) Evaluating and aligning human economic risk preferences (c12)
- [V] Payne (2025) Prospect theory emerges in LLMs. https://arxiv.org/abs/2508.00902 (b12, c09, d09, d10)
- [V] Zhang et al. (2026) FrameBench-HPS. https://arxiv.org/abs/2610.29294 (d02-d04)
- [V] Chandramouli and Gernand (2026) Information access and framing. https://arxiv.org/abs/2611.28525 (d05)
- [V] Ge, Zhang, Vorobeychik (2026) Mind the (DH) gap. https://aclanthology.org/2026.acl-long.479/ (b18, d06)
- [V] LLM Agents Display Human Biases but Exhibit Distinct Learning Patterns (2025). https://arxiv.org/abs/2503.10248 (d08; authors not confirmed)
- [V] Wang and Zhang (2026) Framing effects in independent-agent LLMs. https://arxiv.org/abs/2603.19282 (d16)
- [V] Binz and Schulz (2023) Using cognitive psychology to understand GPT-3, PNAS (c06)
- [V] Suri et al. (2024) decision heuristics (c07)
- [V] Echterhoff et al. (2024) BiasBuster (c08)
- [V] Li, Zhang, Holme, Hu, Wang (2025) near-optimal decision-makers (c13)
- [V] Du (2025) RARG, arXiv 2506.22496 (c14; self-report claim; d19 listing)
- [M] Hartley et al. (2025) (c19; cited in Wang et al.)
- [M] Benchmarking AI risk behaviors, arXiv 2611.16318 (c21)

**Social choice**
- [V] Aher, Arriaga, Kalai (2023) ICML (c15)
- [V] Guo (2023) GPT in game theory experiments (c16)
- [V] Akata et al. (2023/2025) Playing repeated games with LLMs (c17)
- [V] Horton (2023) Homo Silicus (c18)
- [V] Benevolent Dictators? LLM-ABS, arXiv 2511.08721 (d17; authors not confirmed)
- [V] Effects of Theory of Mind and Prosocial Beliefs in Ultimatum Games, arXiv 2505.24255 (d18)
- [M] arXiv listings 2601.15312, 2511.12319 (d19; listing only)
- Cross-paper syntheses c22-c25 are our own comparisons; cite the underlying papers.

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 8 established claims: 5 confirmed as written, 3 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **B02.11-K02** (reworded: the sources support less). Tom 2007 abstract supports the core claim, but De Martino 2010 is a behavioural amygdala-lesion study (no fMRI, not a replication of striatum/vmPFC slopes), and the depressed-patient fMRI paper (authors Pammi et al., not Kumar) reports shared value network and group differences without a stated neural-slope-predicts-lambda replication in its abstract. Corrected claim: Neural loss aversion (Tom et al. 2007): activity in striatum/vmPFC and other regions rises with potential gain and falls with potential loss, and individual differences in behavioural loss aversion are predicted by a neural loss aversion measure (incl. ventral striatum and prefrontal cortex); related work shows amygdala lesions nearly eliminate behavioural loss aversion (De Martino 2010) and that depressed patients share a value network with controls while differing in additional regions (Pammi et al. 2015).
- **B02.11-K06** (reworded: the sources support less). Numbers match Tarabeih, but pooled 1.26 is below only the Brown 1.96 estimate and is statistically compatible with the conservative human estimates (1.31 p=.59, 1.07 p=.10); the 28 loss-aversion estimates come from 19 models (32 models/102 estimates cover all three parameters); other listed sources (Jia, Ross) are not meta-analytic and Tarabeih is the only source for the pooled value. Corrected claim: A 2026 meta-analysis of LLM prospect-theory studies (Tarabeih) finds modest loss aversion: pooled lambda 1.26 (95% CI 1.06-1.46; 28 estimates from 19 models; prediction interval 0.20-2.31; 102 estimates, 11 studies and 32 models across all parameters), well below the strongest human estimate (1.96) but compatible with more conservative human estimates (1.07 to 1.31).
- **B02.11-K15** (number corrected). Direction error: in Aher et al. ultimatum acceptance rises with offer size (offers of 50-100% almost always accepted, 0-10% rarely), not falls; the rest (model and persona dependence, different fairness parameters per Corazzini et al., moderate fairness concern) is supported. Corrected claim: LLM social-choice behaviour resembles human patterns directionally (ultimatum-game acceptance rises with offer size, as in humans) but fitted fairness parameters differ from human ranges, and results are model and persona dependent.
- **B02.11-K05** (now single-source: only one opened source, code check).
