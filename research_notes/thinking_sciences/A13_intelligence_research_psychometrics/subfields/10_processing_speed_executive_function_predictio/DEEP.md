# Processing speed, executive function, prediction, genetics: deep document

*Subfield A13.10 of intelligence research (psychometrics). Background only for the agent: few findings connect to schema parts. Evidence ids (a01 to d19) refer to evidence_a-d.jsonl; claim ids (K01 to K22) to claims.jsonl, both in this folder. Schema parts refer to research_notes/single_agent/SCHEMA.md (G1-G12, S0-S9, O1-O8, memory). Status marks: [E] established, [S] single-source, [C] contested.*

## 1. What it is

This subfield covers four linked questions from the psychology of individual differences.

1. **Processing speed (PS).** How fast a person does simple, easy cognitive work: reaction time (RT), symbol matching, inspection time. It is one of the oldest correlates of intelligence.
2. **Executive function (EF).** The control processes that steer other processing: inhibiting a prepotent response, shifting between rules, updating working memory. Classic tasks are Stroop, flanker, stop-signal, Wisconsin Card Sorting Test (WCST) and n-back.
3. **Later-life outcomes.** Speed and control decline with age. The question is whether speed explains the decline in other abilities (the speed theory of aging).
4. **Heritability and genetics.** How much of speed and EF differences is genetic, and whether the genes are the same as for general intelligence (g).

Why this is "background only" for our agent. A language model has no reaction time in the human sense, no aging and no genes. What carries over is narrow and mostly about how to test an agent:

- Control tasks (flanker, Stroop, WCST, n-back) have been run on LLMs in 2024-2026. They show where plain models fail: interference from a lure, losing a rule after feedback, stale values in context (a13-a18, c01-c02, c18).
- The psychometric lesson that difference scores are unreliable (b01-b03) tells us how to build our own bench: many trials, several tasks, repeat runs.
- The human finding that reasoning time tracks item difficulty (c15) bears on the stop rule (G11, G12).

Sections 3 to 5 are mostly human data. Section 6 is the LLM data. Section 7 says what we may take.

## 2. History and theories in depth

### 2.1 Speed and intelligence

Galton and later Jensen used simple RT as a window on g. The finding that faster people score higher on reasoning tests is robust. In the Schubert sample (N=223, ages 18-61) RT correlated with fluid intelligence (Gf) at r=-.54 (a08). The open question was always cause: does speed give rise to reasoning, or do both reflect something else?

### 2.2 Speed theory of aging

Salthouse (1996) proposed that general slowing drives most age-related decline in cognition: slower processing leaves less work done in the time available, and earlier steps are lost before later ones finish. The Verhaeghen and Salthouse (1997) meta-analysis of 91 studies found 71-79% of age-related variance in cognitive abilities is shared with speed (a10; second-hand through Schubert 2020). Critics (Deary 2009) found no mediation in some data sets. Shared variance is not cause.

Schubert and colleagues (2020) re-tested it with a diffusion model (a08, a09). Their result splits "speed" into parts:

- RT speed mediated the age to Gf link: indirect beta=-.24, direct beta=-.09 (p=.26), about 72% accounted for.
- Reverse mediation (age explains the speed to Gf link) was null, beta=-.05 (p=.257).
- Diffusion parameters: age correlated with non-decision time r=.62, boundary separation r=.28, ERP latency r=.35, but drift rate r=-.07 (n.s.). Intelligence correlated with drift rate r=.39.

So the aging path runs through non-decision time (encoding and motor stages), while the intelligence path runs through drift rate (quality of evidence accumulation). "Speed" is not one construct. Status [C] (K03).

### 2.3 Executive function: unity and diversity

Miyake et al. (2000) tested 137 young adults and reported three correlated but separable latent functions: inhibition, shifting, updating (a05; snippet-level). This model shaped twenty years of work. Later work revised it:

- Friedman and Miyake (2017) moved to a bi-factor form: one common EF factor plus an updating-specific and a shifting-specific factor. Inhibition-specific variance vanishes: the inhibition factor correlates almost perfectly with the common factor (a07, b08, b09; read at snippet level).
- Friedman et al. (2008) twin study: the common EF factor was about 99% heritable in that sample (b08, abstract only).
- Replications are weak. Loffler et al. (2024, N=148): classic model fit well (CFI=.98) but latent inhibition variance with RT difference scores was 0.09, p=.431 (b04). Demeyer et al. (2026, N=247, nine tasks): three-factor chi2(24)=34.65, CFI=.88; the bi-factor model fit better (CFI=.93) but produced a Heywood case (a06). Karr et al. (2018) re-analysis: no model clearly best (b05, snippet).

### 2.4 The inhibition measurement crisis

Hedge, Powell and Sumner (2018) named the "reliability paradox": tasks that give robust group effects (everyone is slower on incongruent trials) are poor at ranking individuals, because between-person variance is small. They tested seven tasks twice, three weeks apart (N=50, 62, 42). ICCs ran 0 to .82; difference scores were worst (b01, b02). Rouder, Kumar and Haaf (2023) re-analysed 24 data sets and found trial noise about 8 times larger than true individual variance (b03). Rey-Mermet, Gade and Oberauer (2018) ran 11 inhibition tasks; reliabilities were fine but cross-task correlations weak, and the SEM found two factors, not one (b06, snippet).

### 2.5 Behavioural genetics of speed and EF

Twin studies give high heritability for g in adulthood (Plomin and Deary 2015: about 20% in infancy rising to perhaps 80% later; twin h2 for intelligence .47 versus GCTA .35, b10). Genome-wide studies on common SNPs give lower numbers. Davies et al. (2016, N about 111,000 per trait): SNP h2 of reaction time 11%, memory 5%, verbal-numerical reasoning 31%, education 21% (b11). The gap between twin and SNP estimates is the "missing heritability" problem.

The most recent twin study here, Karhadkar et al. (2026, N=797 twins, 428 MZ and 369 DZ), covers speed and EF from 16 to 29 (a01-a04):

- PS is stable: latent PS16 to PS29 r=.90 (CI .83-.96).
- PS heritability a2=.88 (age 16) and .85 (age 29); no shared environment; cross-age genetic correlation rA=.94.
- PS and common EF overlap genetically: rA=.70 (age 17) and .73 (age 29). PS with updating-specific rA=.21 then .44. PS with shifting-specific about -.1.
- Cross-lagged: cEF at 17 predicts PS at 29 (beta=.16, CI .06-.32). PS at 16 does not predict later EF (beta -.02 to .05).

Limits: two waves, US sample, PS from three paper-and-pencil tasks, twin heritability tends to run high.

### 2.6 Control theory of aging

Manard et al. (2014, N=160: 80 young, 80 older) used a probe-recency task under Braver's Dual Mechanisms framework. Older adults lost proactive control under high interference but kept reactive control; fluid intelligence and PS explained part of the effect (a11, a12). This is the human analogue of "stale content in context hurts", which Wang and Sun (2025) measured in LLMs (section 6.6).

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| PS is very heritable and its genes are stable 16 to 29 | a2=.88 (16), .85 (29); rA=.94; no shared env; N=797 twins | a01, a03 (Karhadkar 2026) | [S] for this 2-wave result; direction [E] |
| PS and common EF share most genes | rA=.70 (17), .73 (29); PS-updating .21/.44; PS-shifting about -.1 | a04 | [S] |
| EF predicts later PS, not the reverse | cEF17 to PS29 beta=.16; PS16 to EF beta -.02 to .05; CFI=.957 | a02 | [S] |
| Common-SNP heritability of RT is low | RT 11%, reasoning 31%, memory 5%, education 21%; N about 111,000 | b11 (Davies 2016) | [E] direction |
| Intelligence heritability rises with age | about 20% infancy to about 80% late adulthood; twin .47 vs GCTA .35 | b10 | [E] |
| RT speed mediates age to Gf | indirect beta=-.24, direct -.09 (p=.26); 72%; reverse -.05; N=223 | a08 (Schubert 2020) | [C] |
| Diffusion: non-decision time, not drift rate, carries the age effect | age-NDT r=.62, age-drift r=-.07; IQ-drift r=.39 | a09 | [C] |
| Speed theory of aging, meta-analytic | 71-79% shared variance, 91 studies | a10 (second-hand) | [C] |
| Inhibition difference scores are unreliable | flanker RT cost ICC .40/.57; Stroop RT cost .60/.66; ICC range 0-.82; N=50/62/42 | b01, b02 | [E] |
| Trial noise swamps individual variance | about 8x in 24 data sets; Stroop-flanker r .03 to .22 across studies | b03 | [E] |
| Inhibition is not a separate EF factor | Loffler inhibition variance 0.09, p=.43 (N=148); Demeyer Heywood case (N=247) | b04, a06 | [C] |
| Common EF is largely heritable | about 99% (Friedman 2008, abstract only) | b08 | [S] |
| Older adults lose proactive control under interference | N=160 (80/80) | a11 | [S] |
| Plain LLMs: storage far above humans | forward digit span 0.99-1.00 at 50 digits (human about 7); backward span at 15 digits 0.00-0.83 | a13, b12 | [E] |
| Frontier models on WAIS-IV working memory | WMI at or above the 99.5th percentile; Digit Span 19; perceptual reasoning 0.1-10th percentile (multimodal) | c07 | [S] |
| Plain LLMs: flanker interference | incongruent 0.471 (Llama-8B), 0.638 (Qwen2-32B) vs human 93-96% | a14, b14 | [E] |
| Reasoning repairs flanker | 0.471 to 0.910; 0.638 to 0.985; cost hundreds to thousands of tokens | a15, b14 | [E] |
| Stroop interference in 54 open models | .926 to .555 (human .976 to .925); word captures answer .376 vs human .042 | a18, c12 | [E] |
| VLM conflict across 47 models | non-squared tasks congruent .852 vs incongruent .567; word overlay .977 vs .813 | a23, c13 | [E] |
| Conflict adaptation in VLMs | 12 of 13 models; ablating a feature cluster raises errors 3.38x / 8.33x | a24, c14 | [S] |
| Text WCST, open models | .29 (Llama-8B), .49, .53, .50 vs human .77; reasoning does not fix | a16, b13 | [C] |
| WCST, frontier VLMs with CoT text | categories 4.6-5.0 of 5 vs human 4.73; straight-to-answer 0.3-0.5 | b16, c03, d13 | [C] |
| WCST, 2025-26 frontier on text | 7 of 10 models at .76-.85 vs human .782; image splits (Grok 4.1 Fast .107 easy) | d05, d06 | [S] |
| LLMs beat humans on WCST with human-style prompts | all but DeepSeek beat 120 humans on total correct | b15, c10 | [S] |
| Role-played EF impairment changes WCST | Gemini 4.80 to 1.70 categories; non-persev. errors 3.50 to 20.10 | b17, c04 | [S] |
| n-back falls with n, but partly task-set error | curriculum prompting n=8: task accuracy 83.3% to 90.08%; 2-back retrieval Qwen1.5-14B 0.09 | b18, b19, c09 | [E] |
| n-back relates to benchmarks | r .69-.88 with MMLU-Pro, GPQA, IFEval (10 models) | b20, c25 | [S] |
| Readout bottleneck in n-back | 15 models 70M-14B: heads find target, models still false-alarm on lures | b21 | [S] |
| CoT length tracks human RT | within-task r .34-.89, mean .57; partial .43; across tasks .97 (DeepSeek-R1) | c15 | [C] |
| Humans disengage, models persist | trace length vs human time rho .16-.30; effort level does not change alignment | c16, c17 | [C] |
| Proactive interference in LLMs | latest-value retrieval falls log-linearly, 3-400 updates, 46 keys | c18, d01 | [S] |
| Forget instructions do not fix it | under 10 points gain at 100 updates; CoT no help; mock-turn reset partly | d02-d04 | [S] |
| Harness set-shifting | single-routine lock-in 9% (gpt-5.5) to 66% (deepseek, gemini); n=16 each | c19 | [S] |
| LLM benchmark scores: one general factor | 65.6% (591 LLMs); 75% (156 LLMs); PC1 90% to 77% (39 models) | a25, d09, b22 | [E] |
| CogBattery structure | PC1 39.2%; 27.0% after size removed; second factor unstable; 3 of 54 models thinking | d10, d11 | [S] |
| Fine-tuning on human data does not give control | Centaur: more WCST perseveration than humans | b23, c20 | [E] |
| Larger LMs fit human reading times worse | strongest on rare words; also fMRI (17 LMs) | c21, c22 | [E] |
| LLM run-to-run instability | sd .24-.38 on spatial WM; model eta2 .88 vs human .47 | d08 | [E] |
| Adaptive stopping saves tokens | trained: -30 to -63% length, accuracy equal or up; training-free: -19 to -80%, accuracy -0.7 to +5 | d14-d18 | [E] |

## 4. Mechanisms and models

Each model below is written so it can be built as code.

### 4.1 Diffusion decision model (speed decomposition)

A two-choice decision is a noisy accumulator. Evidence x starts at z (between 0 and boundary a). At each small step dt it changes by drift v*dt plus Gaussian noise s*sqrt(dt). The decision is made when x reaches 0 or a. Total RT = decision time + non-decision time t0 (encoding + motor). Parameters: v (drift, evidence quality), a (boundary separation, caution), t0.

Implementation: simulate with dt about 1 ms; fit by maximum likelihood or EZ-diffusion closed forms from mean RT, RT variance and accuracy. Finding from a09: intelligence maps to v; age maps to t0 and a.

Agent analogue (a design guess, not evidence): a stop rule behaves like the boundary a. A fixed token budget is a fixed boundary; an adaptive stop rule (4.6) moves the boundary with estimated difficulty. No evidence shows this analogy predicts anything beyond what d14-d18 already show.

### 4.2 Speed mediation model

Three variables: age (A), RT speed (S), fluid ability (G). Regress S on A, then G on A and S. Indirect effect = a*b. Percent mediated = indirect / total. With a08: indirect -.24, direct -.09. Use a bootstrap for the interval. Cross-sectional data cannot show cause. Karhadkar uses a cross-lagged panel instead: variables at two waves, a path from each wave-1 variable to each wave-2 variable. Predictive paths test "which comes first".

### 4.3 Bi-factor EF model

Each EF task score = loading on the common EF factor + loading on one specific factor (updating or shifting) + task error. Factors are orthogonal. Fit by structural equation modelling. Inhibition tasks load on common EF only, so no inhibition-specific factor exists. Practical check for our bench: if two probe tasks that claim to measure "control" correlate near zero, suspect trial noise (b03) before suspecting two abilities.

### 4.4 Reliability of difference scores

Difference score D = RT_incongruent - RT_congruent. Reliability of D = (var_c*r_c + var_i*r_i - 2*r_ci*sd_c*sd_i) / (var_c + var_i - 2*r_ci*sd_c*sd_i). When the two conditions correlate highly (r_ci near 1), D reliability collapses even if each RT is reliable. Rouder's hierarchical fix: model each person's effect theta_p as drawn from a population normal, estimate trial noise sigma separately, and compare var(theta) with sigma^2/n. For our bench: use accuracy over 100+ trials per condition, run 3 or more seeds, and report the intraclass correlation of the effect, not only the mean.

### 4.5 Cognitive-control accounts used for LLMs

- **Conflict monitoring and adaptation.** After a conflict trial, control rises, so the next conflict trial is easier (the Gratton effect). a24 found this in 12 of 13 VLMs and located a feature cluster whose ablation raises errors.
- **Rule versus default competition.** In text Stroop-like prompts a default completion (copy the word colour) competes with an explicit rule. Ablating the rule-prefix pathway raised incongruent error probability by .88 versus .10 on congruent (c11, six of seven small models).
- **Readout bottleneck.** In n-back the model finds the right position (heads and probes work) but cannot turn the match into a clean decision; lures raise false alarms (b21).
- **Proactive interference.** Old values for a key compete with the newest. Retrieval accuracy falls about linearly in log(number of updates) (c18, d01).

Implementation hint for a probe: generate items from a template with a controllable lure (word-colour, flanker distance, number of stale updates) so the interference level is a parameter.

### 4.6 Stop rules (difficulty-following)

Three families (d14-d18). (1) Trained difficulty-aware length control (AdaptThink: length -53%, accuracy +2.4% on average, 1.5B model). (2) Token-budget reward shaping (DAST: tokens down over 30%). (3) Training-free stop on answer convergence or confidence (Answer Consistency; DEER: length -19.1% to -80.1%, accuracy +0.3 to +5.0 over 11 models).

Implementation of (3): every k tokens, force a trial answer and compare it to the last one; stop after m agreeing trial answers or when the trial-answer probability passes a threshold. Agrees with G11 and G12; agreement stays a hint (G4).

## 5. What holds up

### 5.1 Replicated and robust

- **Speed correlates with intelligence.** RT with Gf r=-.54 (a08). Robust in the human literature.
- **Inhibition difference scores are unreliable.** Three independent lines: Hedge (b01, b02), Rouder (b03), Rey-Mermet and Loffler (b04, b06). [E] (K04).
- **Genes for speed and EF overlap with g.** Twin work (a03, a04, b08, b09) and Plomin and Deary (b10). Direction agrees across studies; exact figures differ.
- **LLM storage is superhuman, control is not.** de Langis (a13), Galatzer-Levy (c07). Three sources, different models.
- **Interference is much larger in plain LLMs than in humans.** de Langis flanker (a14), CogBattery Stroop (a18), VLM congruency (a23). Three sources.
- **Reasoning repairs flanker conflict.** a15; larger VLMs also resolve conflict better (a23).
- **LLM scores form one general factor.** Ilic and Gignac (a25), NeuroCognition (d09), Krakauer (b22), CogBattery (d10). Four sources.

### 5.2 Failures and contested results

- **Three-factor EF model.** Replicates weakly; no inhibition-specific factor in bi-factor fits (b04, a06). A separate "inhibition module" has no psychometric support [C].
- **Speed theory.** RT mediates age and Gf, but drift rate does not, so "speed" splits into parts (a09). Deary 2009 found no mediation (a10, second-hand).
- **WCST for LLMs.** Open text models are far below humans (a16: .29-.53 vs .77). Frontier models with CoT reach human level (b16: 4.6-5.0 categories vs 4.73), and seven of ten 2025-26 models do on text (d05). Li et al. (b15) say LLMs beat humans. The difference is model size, CoT, modality and prompt style, not a true contradiction [C].
- **Human WCST norm.** de Langis lists three healthy-adult rows (.52/.51/.77, Table 2). The .77 value is Barcelo (1997; 58.9 errors over 252 trials, d12). The group identity of the other two rows was not recovered.
- **n-back as working memory.** Gong (2024) read the fall at n=3 as a human-like capacity limit. Hu and Lewis (2025) show much of it is the model doing a different m-back task (task-set error); curriculum prompting raised n=8 task accuracy from 83.3% to 90.08% (b19, c09). So the decline measures instruction handling plus interference, not capacity.
- **Human-RT alignment of reasoning length.** Holds across items (c15, mean r=.57), but within an item models persist where humans disengage (c16), and the effort setting does not change alignment (c17; Bayes factors 0.41-0.43, lean null).
- **Reddy 2025** says CHC cannot transfer to LLMs; its own number is judge-binary r=.175, so we do not use it (a27).
- **Centaur.** Fine-tuning on 160 human experiments gave worse-than-human WCST control: more perseveration and set loss (b23, c20).
- **Notes and hints.** Per-turn state notes in WCST: image-hard p=.052, image-easy p=.14, spatial WM not significant (d07). Pattern hints: no effect (d19). Reasoning off helped text multiple-choice matrices only (p=.021, 4 models; d19).

### 5.3 Moderators

- Reasoning mode and chain of thought: large for flanker and for WCST with CoT text; none for backward span or proactive interference (a15, a17, d04).
- Modality: models do worse on images than on text in RAPM (p=.010), SWM (p=.001) and WCST (p=.037) (a21, c05).
- Model size: bigger models resolve conflict better (a23); Stroop excess is smaller from 27B up (c12). n-back accuracy tracks benchmark scores, not log parameter count (c25).
- Prompt wording: Stroop ink-colour accuracy varied from 24% to 97% across nine prompt variants (c26, snippet only).
- Sampling noise: identical runs differ widely (d08).

### 5.4 Interventions that worked and did not

| Intervention | Task | Effect | Source |
|---|---|---|---|
| Turn reasoning on | flanker incongruent | 0.471 to 0.910; 0.638 to 0.985 | a15 |
| Chain of thought with text input | WCST categories | 0.3-0.5 to 4.6-5.0 | b16, d13 |
| Curriculum prompting (demos 1-back to n-back) | n-back n=8 | 83.3% to 90.08% | b19 |
| Mock completed-turn reset | proactive interference | Gemini 2.0 Flash at 150 updates matches its no-reset score at 30-45; still declines | d03 |
| Training-free early stop | math, QA | length -19 to -80%, accuracy -0.7 to +5 | d17, d18 |
| Trained difficulty-aware length | math | length -30 to -63%, accuracy equal or higher | d14, d16 |
| Per-turn state note | WCST image | hard p=.052, easy p=.14 (weak) | d07 |
| Reasoning off | RAPM text multiple choice | gain p=.021 | d19 |
| "Forget" or "outdated" instructions | proactive interference | under 10 points; negative for gpt-4.1-mini | d02 |
| Relevance meta-prompt | proactive interference | no help | d02 |
| Chain of thought | proactive interference | no repair | d04 |
| Reasoning on | backward span, reading span | no consistent gain; thoughts loop | a17 |
| Pattern hints | RAPM | none | d19 |
| Fine-tune on human behaviour | WCST | worse control | c20 |

## 6. Language models

### 6.1 What the tests are

Human clinical and lab tasks adapted to text or images: digit span, reading span, n-back, flanker, Stroop, WCST, Raven, spatial working memory. Most papers use small open models (Gemma2 9B/27B, Llama3.1 8B/70B, Qwen2 7B/72B) or batteries of open models (CogBattery: 54). Only NeuroCognition, Hao, Li and Galatzer-Levy tested frontier or near-frontier models. Prompts, trial counts and token caps differ by paper, so numbers are not directly comparable. No paper holds tokens equal across arms.

### 6.2 Working-memory storage and manipulation

- de Langis (a13, b12): forward digit span 0.99-1.00 at 50 digits (human about 7). Backward span at 15 digits: Qwen2-7B 0.00, Llama-8B 0.18, Gemma-9B 0.21, Llama-70B 0.83. The gap between forward and backward is manipulation.
- Galatzer-Levy (c07): WAIS-IV Working Memory Index at or above the 99.5th percentile for most frontier models; Digit Span 19; Gemini Nano 11 (63rd percentile). Backward weaker than forward. Perceptual reasoning 0.1-10th percentile for multimodal models.
- Reasoning mode did not reliably help backward span or reading span (a17).

### 6.3 n-back

Gong 2024 (b18): ChatGPT d' falls from 1-back to 3-back, about 1 at n=3; added noise lowers it further. Hu and Lewis (b19, c09), retrieval accuracy at 1/2/3-back: Qwen1.5-14B 1.00/0.09/0.08; Llama3.1-8B 1.00/0.14/0.17; Gemma2-27B 1.00/0.57/0.36; GPT-3.5 1.00/0.51/0.43; Qwen2-72B 1.00/0.81/0.84; Llama3.1-70B 1.00/0.99/0.93. Weaker models drift to the easier task. Xiong 2026 (b20, c25, 10 models): n-back mean correlates with MMLU-Pro (.78), GPQA-Diamond (.88) and IFEval (.69) in the autoregressive setting, and not with log parameter count; suppressing competing content improves accuracy. Gong 2026 (b21): across 15 models (70M-14B) attention heads find the target and probes read the match, yet lure false alarms persist; a second layer in small trained transformers removes the precision limit. Hou 2026 (a19): n-back false-alarm excess over humans .257; of 32 models passing the gate, 19 had balanced accuracy below .60 and only 3 (native thinking) reached .80.

### 6.4 Interference: Stroop and flanker

- Flanker (a14, b14): incongruent accuracy 40-60% vs human 93-96%. Llama-3.1-8B congruent .944, incongruent .471; Qwen2-32B .917 vs .638. With reasoning: .977/.910 and .994/.985. Cost: hundreds to thousands of tokens for a task humans do in 300-500 ms.
- Stroop (a18, c12, CogBattery, 54 models): .926 to .555 (human .976 to .925). The word itself is given .376 of the time (human .042). Seen in 27 of 28 labels. Excess is smaller at 27B and above.
- VLMs (a23, c13; 47 models, 4,410 tasks): non-squared tasks congruent .852, incongruent .567 (gap .285); word-overlay objects .977 vs .813. Large models fall below chance on high-conflict incongruent trials; 35 of 47 are biased toward text. Parameter count is a proxy for control.
- Conflict adaptation (a24, c14): 12 of 13 VLMs; ablating an InternVL 3.5 4B cluster at layers 24-25 raises errors 3.38x after congruent trials and 8.33x after incongruent trials.
- Text rule-versus-default (c11): six of seven small models show strong congruency effects.
- Prompt sensitivity (c26, snippet only): ink-colour accuracy 24% to 97% across nine prompt variants.

### 6.5 Set shifting and agents

| Class | Result | Source |
|---|---|---|
| Open text, 8-72B | accuracy .29-.53 vs human .77; forget the rule after seeing it right; reasoning does not help | a16, b13 |
| Frontier VLMs (2024) with CoT text | 4.60-5.00 categories of 5 (human 4.73); straight-to-answer 0.3-0.5 text, 0.1-0.2 image | b16, d13 |
| 5 LLMs vs 120 humans | all but DeepSeek beat humans on total correct; LLMs more perseverative errors, humans more non-perseverative | b15, c10 |
| 10 frontier models, text easy | GPT-5 .848, Gemini 3 Pro .804, Gemini 2.5 Pro .825, Sonnet 4 .764, Grok 4.1 Fast .841; human .782 (N=11) | d05 |
| Same, image easy | Gemini 3 Pro .861, GPT-5 .824; Grok 4.1 Fast .107, o4-mini .347 | d06 |
| Centaur (fine-tuned) | more perseveration and set loss than humans | c20 |

Role play (b17, c04): told to act as a patient with impaired inhibition, Gemini fell from 4.80 to 1.70 categories (non-perseverative errors 3.50 to 20.10). Claude CoT-text normal 5.00 categories, perseverative errors 6.3; under inhibition role play 1.50. This shows prompts can imitate a pattern, not that models have the deficit.

Agents in harnesses (c19, n=16 each): after a silent shift in which tool group is reliable, single-routine lock-in was 66% for deepseek and gemini, 50% mimo, 9% gpt-5.5. gpt-5.5 completion 0.87 on a novel target, 0.69 after reversal.

### 6.6 Proactive interference

Wang and Sun (c18, d01-d04): 46 keys, 3 to 400 updates each, many open and frontier models. Latest-value accuracy falls roughly log-linearly; mid-size models reach 0% at 400 updates, large ones stay higher. A fixed-input-length control still shows the decline, so it is not length. Interventions: per-key forget prompt under 10 points at 100 updates; relevance meta-prompt no help; CoT variants stay similar and keep declining; a fake finished turn before the last updates helps (Gemini 2.0 Flash at 150 updates matches its own 30-45 level), but accuracy still declines with more updates after it. Deleting stale values was not tested. One paper, 2025 models.

### 6.7 Reasoning time as processing speed

de Varda et al. (c15, PNAS 2025): DeepSeek-R1 chain-of-thought token count predicts human RT. Across seven tasks r .34-.89, mean .57 (all p<.001), partial mean r .43 after controlling for length; across tasks r=.97; pooled item level .92. Wang (c16): on H-ARC, thinking-model trace length vs human time Spearman .16-.30 (five models); within an item humans stop sooner when failing (matched human d=-0.10 vs LRM d 1.47-3.13). Hu and Wang (c17): low, medium, high effort in GPT-OSS-20B and 120B did not change alignment (Bayes factors 0.41-0.43). Meaning: token count is a usable proxy for item difficulty, not a dial for effort.

### 6.8 Adaptive stopping

Section 4.6 and d14-d18. Gains: -19% to -80% tokens with equal or slightly higher accuracy. All difficulty signals are model confidence, answer agreement or sampled length; none uses human RT. Models settle on the final answer after about 60% of the reasoning on average (d17).

### 6.9 Factor structure and measurement

- Ilic and Gignac (a25): 591 LLMs, 12 tests; second-order g mean loading .81, 65.6% of variance; RMSEA .089, SRMR .025.
- NeuroCognition (a21, a22, d09): 156 LLMs, one factor 75%, loadings above .76. Mean NeuroCognition vs 11-benchmark average r=.86 (N=10). RAPM image MC vs ARC-AGI-2 r=.87 (N=6) but r=.09 with the general average. Human pilot N=11.
- Krakauer (b22, c24): 39 models (2019-2025), 14 benchmarks; all 28 pairwise correlations positive across 8 benchmarks; PC1 90% on a 5-benchmark core (n=19), 77% by 2024; the general factor weakens as reasoning models arrive.
- CogBattery (a20, d10, d11): 54 models, PC1 39.2% (r=.797 with log parameters), 27.0% after removing size; second dimension unstable; predefined cognitive groupings no better than random ones. Only 3 of 54 used native thinking; context 4,096 tokens (12,288 with 8,192 output for thinking models).
- M3GIA (a26): keeps five CHC factors and drops processing speed and some memory factors for LLMs; the authors say speed and memory depend on external technology such as retrieval.
- Reliability (d08, d10): identical runs of one top model give sd .24-.38 on spatial WM; model eta2 .88 vs human .47; CogBattery split-form reliability .87-.999 at temperature 0. No cross-seed or cross-prompt coefficient was found.

### 6.10 Inverse scaling of surprisal fit

Larger LMs predict human reading times worse (c21: 181 self-paced-reading subjects plus three eye-tracking corpora), driven by the rarest words and appearing late in training. Also in fMRI, 17 LMs, two data sets (c22). Memorisation of open-class words is the proposed cause (c23, snippet). Relevance to us: a better language model is not a better model of a human reader. Background only.

## 7. What our agent should take

A background subfield. Items are few and small. Nothing here changes a guardrail. Statuses: [E] established, [S] single-source, [C] contested.

### Add now (established)

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| N1 | Report every bench result from at least 3 runs with its sd, and use 100+ trials for any conflict-style probe. Never trust one run or one difference score. This is an evaluation rule. | G7 (evaluation) | [E] | d08, d10, b01-b03, K04, K20 |
| N2 | Report mixed-task suites, not one probe. Scores share one general factor, so a single-task win is weak evidence and gains probably transfer. | G7 | [E] | a25, d09, b22, K14 |
| N3 | Do not build a separate "inhibition" or "speed" module on psychometric grounds. Human inhibition is not a separable ability and model-level data show one factor. This matches the current schema (no such module). | none (guard against adding) | [E] for one factor; [C] for human EF model | b04, a06, a25, K05, K14 |
| N4 | Keep reasoning on (or an explicit check pass) for items with a lure, conflict or distractor, and keep it short. Plain models score 40-60% on incongruent flanker items; reasoning lifts them to 0.91-0.985. Consistent with G11; no new element. | G11 / O check pass | [E] | a14, a15, a18, a23, K07 |
| N5 | Keep external storage for manipulated state. Plain models hold a 50-digit list but fail backward recall at 15; the schema's memory should be written by code for anything beyond short, unmodified storage. | memory | [E] | a13, b12, c07, K06 |
| N6 | Stops tied to item difficulty (answer agreement or confidence on repeated trial answers) save tokens at equal accuracy. Supports G12. Agreement stays a hint (G4). | G11, G12 | [E] | d14-d18, K21 |
| N7 | Do not fine-tune on human behaviour to get control; the scaffold is the route. Supports the project premise. | none | [E] | b23, c20, K15 |

Note, not an addition: plain "forget this" or "this is outdated" text gives under 10 points against stale values (d02, K18, [S]). Do not rely on it. Add it to section 4b only after a second independent source.

### Test first

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| T1 | A one-line "state the rule, then name the lure" step before answering conflict items, versus plain CoT at equal tokens. | G (check) / O | [S] (nearest data is reasoning on/off) | a15, d19, K07 |
| T2 | A code-held running log of the last feedback and the active rule in WCST-like and tool-switching tasks. | O (switch) / S update | [C] | d07, K08, K13, K19 |
| T3 | Overwrite-aware memory: delete or replace stale values instead of appending; compare with tag-only. | memory | [S] | c18, d01-d04, K12, K18 |
| T4 | Curriculum demonstrations of load (small to large) before a long chain of steps. | memory / S3 prompt | [E] on n-back; untested on long chains | b19, K10 |
| T5 | Stop rule that follows an estimated difficulty (including past class pass rate) versus a fixed budget. | G11, G12 | [C] for the human-RT version; [E] for the confidence version | c15-c17, d14-d18, K11, K21 |
| T6 | Forced re-check when tool feedback changes pattern, to reduce lock-in on one routine. | O (switch) | [S] | c19, K13 |
| T7 | A mock completed-turn reset (close the old context segment) as context hygiene. | memory | [S] | d03 |

## 8. Concrete tests on our bench

All arms get the same token cap per item, setup counted. Each arm runs at least 3 seeds. Items are generated from templates so lure strength is a parameter.

| Test | Item type | Arms (equal tokens) | Metric | Expected effect |
|---|---|---|---|---|
| B1 Rule-then-lure (T1) | Text Stroop and flanker analogues plus word-puzzle items with a misleading surface cue; 200 items, half incongruent | (a) plain CoT; (b) CoT with first line "rule: ...; lure: ..."; (c) no reasoning | incongruent accuracy, congruent accuracy, interference cost, tokens | frontier backbone near ceiling (0-3 points); weak backbone 5-15 points (guess) |
| B2 Rule log (T2) | WCST text, 128 cards, 5 hidden rule switches; plus a tool task where the reliable tool group changes silently | (a) no log; (b) code-held log of last 5 feedback items; (c) model-written log | categories, perseverative error rate, lock-in rate | weak backbone: fewer perseverative errors; frontier: no change (already .76-.86) |
| B3 Stale values (T3) | Key-value update stream, 3 to 400 updates per key, query the latest | (a) append only; (b) tag old values "outdated"; (c) delete stale values by code; (d) mock-turn reset | latest-value accuracy by update count | (b) under 10 points; (c) near perfect by construction; the point is whether agent tasks with stale state behave the same |
| B4 Manipulated working memory (N5) | Backward recall at 5-25 items; operation span; multi-step state edit | (a) in-context only; (b) external scratch store by code | accuracy by length | (b) large gain at 15+ items |
| B5 Load curriculum (T4) | Long chain tasks that keep k intermediate results; m-back confusions | (a) direct prompt; (b) demos from small to large k | carry-over errors, task-set errors | few points; larger in weak models |
| B6 Difficulty-following stop (T5) | Mixed math and logic with known difficulty | (a) fixed budget; (b) stop on 2 agreeing trial answers; (c) budget from class pass rate | accuracy per 1k tokens | 20% or more fewer tokens at equal accuracy |
| B7 Re-check on change (T6) | Tool tasks with a silent shift | (a) none; (b) code fires re-check when outcome pattern changes | lock-in rate, completion after shift | less lock-in in weak backbones |
| B8 Reliability audit (N1) | All bench items, 3 seeds, 2 prompt wordings | one arm | ICC of per-item correctness across seeds; sd of arm score | gives the smallest effect we can detect |
| B9 Manifold check (N2) | Arms across 6+ task types | all arms | first principal component share, with and without token matching | one factor 40-75%; if efficiency separates as a second factor, report it |

## 9. What does not transfer, and why

- **Heritability and genetics.** Models have no genes; weights are trained. Numbers like a2=.88 describe human twins. Fine-tuning (Centaur) is the closest analogue and did not give control (c20).
- **Aging and the speed theory.** No age axis. What carries over is "stale content in context hurts" (c18), a different mechanism from slowing.
- **Reaction time.** An LLM has no per-item RT. Token count is a proxy (c15), but within an item it does not behave like human time (c16), and effort settings are a ceiling, not a dial (c17).
- **Individual-difference psychometrics.** Human tests rank people; we compare arms. The reliability problems (b01-b03) still apply to our measurements, which is why N1 is in "Add now".
- **Separable inhibition, shifting and updating modules.** Not supported in humans (b04, a06) and not seen as separate factors in models (a25, d09). Do not design modules to match them.
- **Role-played impairments** (b17, c04). Show that prompts imitate a pattern; not a measurement of a deficit.
- **Human norms.** WCST human data are a pilot of N=11 or an older norm (Barcelo 1997). Do not set thresholds on "human level".
- **Small open models.** Many LLM results (a13-a18) use 6-72B text models. Frontier behaviour differs on WCST (d05) and on flanker with reasoning (a15). Treat small-model findings as upper bounds on failure.
- **Surprisal fit** (c21, c22). About human reading, not agent quality.
- **Reddy 2025** (a27). Weak numbers; not used.

## 10. Open questions

1. Does a short rule-then-lure step beat plain CoT at equal tokens for a frontier model on conflict items? (No paper found; nearest is d19.)
2. Does a running rule log lower perseveration in tool-using agents at equal tokens, including frontier backbones that already pass? (d07 is borderline, image only.)
3. Does deleting stale values restore accuracy, and does Wang and Sun replicate on 2026 models? (One paper; deletion untested.)
4. Does a stop rule that follows human-RT-like difficulty beat confidence-based stopping? (All current rules use model signals.)
5. Does the LLM positive manifold survive token matching? Does "efficiency" split off as a factor? (CogBattery did not match tokens; 3 of 54 used thinking.)
6. What is the cross-prompt, cross-seed reliability of LLM cognitive batteries? (Only split-form .87-.999 and single-run sd found.)
7. Do the WCST results of Hao and Li reproduce on other vendors with token cost reported? (Accuracy mostly closed; cost open.)
8. Is there an agent analogue of "EF predicts later speed", for example does scaffolded control raise later efficiency? (Nothing found.)
9. Is the diffusion split (drift versus non-decision time) mirrored in agents, with evidence quality separate from fixed overhead such as setup tokens?
10. Which human WCST comparison group is right? (.77 chosen; the other rows are unlabelled.)
11. Karhadkar 2026 needs replication with more waves and non-US samples.

## 11. Sources

[V] = opened and read; [M] = snippet only. Miyake 2000, Salthouse 1996, Rey-Mermet 2018, Karr 2018 and Friedman 2008/2017 are known only through citing papers or snippets, so their numbers are second-hand.

- [V] Karhadkar, Friedman, Reynolds, Corley, Gustavson (2026) Genetic and environmental associations between process - https://pmc.ncbi.nlm.nih.gov/articles/PMC13333102/ (ids a01, a02, a03, a04)
- [V] Miyake et al. (2000) The unity and diversity of executive functions and their contributions to complex frontal - https://pmc.ncbi.nlm.nih.gov/articles/PMC12785704/ (ids a05, a06, a07)
- [V] Schubert, Hagemann, Loeffler, Frischkorn (2019/20) Disentangling the effects of processing speed on the associ - https://pmc.ncbi.nlm.nih.gov/articles/PMC7151009/ (ids a08, a09, a10)
- [V] Manard, Carabin, Jaspar, Collette (2014) Age-related decline in cognitive control: the role of fluid intellige - https://pmc.ncbi.nlm.nih.gov/articles/PMC3890570/ (ids a11, a12)
- [V] de Langis et al. (2025) Strong Memory, Weak Control: an empirical study of executive functioning in LLMs - https://arxiv.org/abs/2504.02789 (ids a13, a14, a15, a16, a17, b12, b13, b14, c01, c02, d12)
- [V] Hou, Jiang, Lin, Yamada (2026) CogBattery: human-referenced evaluation of cognitive task behavior and structur - https://arxiv.org/abs/2607.24999 (ids a18, a19, a20, c12, d10, d11)
- [V] Haznitrama, Ardi, Oh (2026) A neuropsychologically grounded evaluation of LLM cognitive abilities (NeuroCognit - https://arxiv.org/abs/2603.02540 (ids a21, a22, c05, c06, d05, d06, d07, d08, d09, d19)
- [V] Wang, Li, ..., Luo (2025/26) Increasing computation resolves conflicts in vision language models (Machine Psyc - https://arxiv.org/abs/2505.18969 (ids a23, c13)
- [V] Hu (2025) Conflict adaptation in vision-language models - https://arxiv.org/abs/2510.24804 (ids a24, c14)
- [V] Ilic and Gignac (2023/24) Evidence of interrelated cognitive-like capabilities in large language models - https://arxiv.org/abs/2310.11616 (ids a25)
- [V] M3GIA (2024) A cognition inspired multilingual and multimodal general intelligence ability benchmark - https://arxiv.org/abs/2406.05343 (ids a26)
- [V] Reddy (2025) The catastrophic paradox of human cognitive frameworks in LLM evaluation: the CHC-LLM incompatibi - https://arxiv.org/abs/2511.18302 (ids a27)
- [V] Hedge, Powell, Sumner (2018) The reliability paradox: Why robust cognitive tasks do not produce reliable indiv - https://pmc.ncbi.nlm.nih.gov/articles/PMC5990556/ (ids b01, b02)
- [V] Rouder, Kumar, Haaf (2023) Why many studies of individual differences with inhibition tasks may not localize c - https://pmc.ncbi.nlm.nih.gov/articles/PMC10728261/ (ids b03)
- [V] Loffler, Frischkorn, Hagemann, Sadus, Schubert (2024) The common factor of executive functions measures nothin - https://pmc.ncbi.nlm.nih.gov/articles/PMC11143038/ (ids b04, b05)
- [M] Rey-Mermet, Gade, Oberauer (2018) Should we stop thinking about inhibition? Searching for individual and age d - https://pubmed.ncbi.nlm.nih.gov/?term=Should+we+stop+thinking+about+inhibition (ids b06)
- [M] Rey-Mermet et al. (2018) Inhibition in aging: What is preserved? What declines? A meta-analysis - https://pubmed.ncbi.nlm.nih.gov/?term=Inhibition+in+aging+What+is+preserved+meta-analysis (ids b07)
- [M] Friedman, Miyake et al. (2008) Individual differences in executive functions are almost entirely genetic in or - https://pmc.ncbi.nlm.nih.gov/articles/PMC2762790/ (ids b08)
- [M] Friedman & Miyake (2017) Unity and diversity of executive functions: individual differences as a window on cog - https://pmc.ncbi.nlm.nih.gov/articles/PMC5104682/ (ids b09)
- [V] Plomin & Deary (2015) Genetics and intelligence differences: five special findings - https://pmc.ncbi.nlm.nih.gov/articles/PMC4270739/ (ids b10)
- [V] Davies et al. (2016) Genome-wide association study of cognitive functions and educational attainment in UK Bio - https://pmc.ncbi.nlm.nih.gov/articles/PMC4879186/ (ids b11)
- [V] Li, Zhang, Holme, Hu, Wang (2025) Large Language Models are Near-Optimal Decision-Makers with a Non-Human Lear - https://arxiv.org/abs/2506.16163 (ids b15, c10)
- [V] Hao, Alexandre, Yu (2025) Visual Large Language Models Exhibit Human-Level Cognitive Flexibility in the Wiscon - https://arxiv.org/abs/2505.22112 (ids b16, b17, c03, c04, d13)
- [V] Gong, Wan, Wang (2024) Working Memory Capacity of ChatGPT: An Empirical Study - https://arxiv.org/abs/2305.03731 (ids b18, c08)
- [V] Hu & Lewis (2025) Do Language Models Understand the Cognitive Tasks Given to Them? Investigations with the N-B - https://arxiv.org/abs/2412.18120 (ids b19, c09)
- [V] Xiong et al. (2026) In-context superposition: human-like working memory interference in large language models - https://arxiv.org/abs/2604.09670 (ids b20, c25)
- [V] Gong (2026) Language Models Share a Readout Bottleneck in Working Memory - https://arxiv.org/abs/2610.21176 (ids b21)
- [V] Krakauer (2026) The Rise and Fall of G in AGI - https://arxiv.org/abs/2604.09911 (ids b22, c24)
- [V] Namazova et al. (2025) Not Yet AlphaFold for the Mind: Evaluating Centaur as a Synthetic Participant - https://arxiv.org/abs/2508.07887 (ids b23, c20)
- [V] Galatzer-Levy et al. (2024) Cognitive capabilities of generative AI vs WAIS-IV human norms - https://arxiv.org/abs/2410.07391 (ids c07)
- [V] Hu, Angstadt, et al. (2026) Conflict and congruency effects in LLMs: verbal conflict task - https://arxiv.org/abs/2608.11510 (ids c11)
- [V] de Varda, D'Elia, Fedorenko, Lampinen (2025) The cost of thinking is similar between large reasoning models an - https://www.pnas.org/doi/10.1073/pnas.2520077122 (ids c15)
- [V] Wang (2026) Humans disengage, reasoning models persist - https://arxiv.org/abs/2606.26502 (ids c16)
- [V] Hu and Wang (2026) Effort as ceiling, not dial: reasoning budget and cognitive cost alignment - https://arxiv.org/abs/2605.16938 (ids c17)
- [V] Wang and Sun (2025) Unable to forget: proactive interference in LLMs (PI-LLM) - https://arxiv.org/abs/2506.08184 (ids c18, d01, d02, d03, d04)
- [V] Ye (2026) Set-shifting behavioral test for harnessed agents - https://arxiv.org/abs/2607.13396 (ids c19)
- [V] Oh, Yue, Schuler (2024) Frequency explains inverse scaling of LM size and fit to reading times - https://arxiv.org/abs/2402.02255 (ids c21)
- [V] Lin and Schuler (2026) Surprisal from larger Transformers predicts fMRI data more poorly - https://arxiv.org/abs/2506.11338 (ids c22)
- [M] Oh and Schuler (2023) Why does surprisal from larger Transformers provide a poorer fit to reading times? (TACL - https://arxiv.org/abs/2304.11389 (ids c23)
- [M] Feature competition in vision-language models: the Stroop paradigm - https://arxiv.org/abs/2610.12650 (ids c26)
- [V] Zhang et al. (2025) AdaptThink: Reasoning models can learn when to think - https://arxiv.org/abs/2505.13417 (ids d14)
- [V] Aggarwal and Welleck (2025) L1: Controlling how long a reasoning model thinks - https://arxiv.org/abs/2503.04697 (ids d15)
- [V] Shen et al. (2025) DAST: Difficulty-adaptive slow thinking - https://arxiv.org/abs/2503.04472 (ids d16)
- [V] Liu and Wang (2025) Answer convergence as a signal for early stopping in reasoning - https://arxiv.org/abs/2506.02536 (ids d17)
- [V] Yang et al. (2025) Dynamic Early Exit in Reasoning Models (DEER) - https://arxiv.org/abs/2504.15895 (ids d18)

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 9 established claims: 5 confirmed as written, 4 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **A13.10-K04** (number corrected). Hedge et al. (2018) report difference-score ICCs of .40/.57 (flanker RT cost), .60/.66 (Stroop RT cost) and .44-.48 (Stroop error cost), with 0 for Navon; the .22 lower bound is the SNARC effect (not an inhibition task). The Stroop-flanker r range (-.05 to .23, about 0 to .23) and trial noise about 8 times individual variability (Rouder et al.) are correct. Corrected claim: Inhibition tasks have modest reliability of difference scores (Hedge et al. 2018: flanker RT cost ICC .40 and .57, Stroop RT cost .60 and .66, Stroop error cost .44-.48, some effects near 0) and near-zero cross-task correlations (Stroop-flanker r about 0 to .23); trial noise is about 8 times true individual variability across 24 data sets (Rouder et al. 2023).
- **A13.10-K10** (reworded: the sources support less). Hu & Lewis say poor n-back scores are due 'at least in part' to task comprehension and task-set drift (not 'much of'), and the curriculum prompting result (n=8 task accuracy 83.33% to 90.08%) was shown only for Llama-3.1-70B, the best-performing model, not for the weaker models. Corrected claim: LLM n-back accuracy falls with n like humans (Gong et al. 2024), but part of the low score in weaker models is task-set error (answering m-back instead of n-back); in-context curriculum prompting raised Llama-3.1-70B task accuracy at n=8 from 83.3% to 90.1% (Hu & Lewis 2025).
- **A13.10-K16** (now single-source: the sources are not independent). Both papers come from the same Ohio State lab (William Schuler is an author of Oh, Yue & Schuler 2024 and of Lin & Schuler 2026, which is a direct follow-up); the rare-word explanation is shown only in the reading-time paper, so this is one lab's line of work.
- **A13.10-K21** (number corrected). The training-free accuracy range does not follow: DEER reports CoT length down 19.1-80.1% with accuracy up 0.3-5.0% (no negative end), and the -0.7 in the answer-convergence paper is a token change (-0.7%) in a Learn-to-Stop row, not an accuracy loss; answer consistency cuts over 40% on NQ. Corrected claim: Adaptive stopping saves tokens: trained difficulty-aware methods cut length about 30-63% with equal or higher accuracy (DAST over 30%, AdaptThink 53% on average and up to 63.5% on one dataset), and training-free confidence or answer-consistency rules cut tokens by 19-80% (DEER 19.1-80.1% with accuracy +0.3 to +5.0%; Answer Consistency over 40% on NQ). None found uses human-RT difficulty, so a human-RT-following rule is untested.
- **A13.10-K15** (now single-source: only one opened source, code check).
