# Competence-based motivation: deep document

*Subfield C07.06. Focus: flow and the autotelic principle (Steels 2004), plus the competence and learning-progress line that grew from White (1959). Built from evidence_a-d.jsonl (ids a01-d20), claims.jsonl (K01-K25) and critique.md in this folder. Why it matters for our agent: background, with one practical thread (difficulty-aware effort and subtask choice). Status marks: [E] established, [S] single-source, [C] contested.*

## 1. What it is

Competence-based motivation says an agent is driven by the sense of getting better at things it chooses to do. It is not driven by outside reward, and not by novelty alone. The human root is White (1959) "effectance" and the Deci and Ryan idea that people need to feel competent (a14). The flow root is Csikszentmihalyi (1975, 1990): people enjoy tasks where challenge matches skill (a06).

The machine version has three layers.

1. **Steels (2004), the autotelic principle.** An agent should seek a balance between challenge and skill. Too easy means boredom, so raise challenge. Too hard means anxiety, so lower it (a01-a04).
2. **Oudeyer and Kaplan (2007), competence progress.** Reward the change in competence over time, not a fixed band. They call the two-threshold flow rule fragile (a10-a12).
3. **Modern autotelic and LLM work.** Pick goals by learning progress (CURIOUS, ALP-GMM, MAGELLAN), add an interestingness judge (OMNI), write tasks at the edge of ability (ACES, AZR, Voyager), and in LLM reinforcement learning keep prompts near 50 percent success (Bae, DAPO, LILO, AdaRFT).

Contrast case: knowledge-based curiosity (RND, ICM) rewards prediction error or novelty. It solves sparse-reward exploration but does not organise a skill repertoire (a17, a27, a28, K18).

Key honesty point. The founding paper (Steels 2004) has no data. The human flow literature is correlational with moderate effects. Almost all LLM evidence is training-side. Only Voyager and a few effort-routing studies work without weight updates (c24, K17).

## 2. History and theories in depth

**White (1959).** Rejected drive-reduction accounts of exploration. Proposed "effectance": organisms act on the world to feel competent (a14). De Charms (personal causation) and Deci and Ryan (competence need) built on it.

**Csikszentmihalyi (1975, 1990).** Named flow. Preconditions: clear goals, immediate feedback, challenge-skill balance (a06). Boredom is skill above challenge. Anxiety is challenge above skill. Massimini, Csikszentmihalyi and Carli (1987) gave an eight-channel model: flow is most likely when both challenge and skill are above the person's own average (a06). Nakamura and Csikszentmihalyi (2001) list six components: focused concentration, merged action and awareness, loss of self-consciousness, sense of control, altered time, autotelic experience (a09). Measurement uses the Experience Sampling Method: forms at eight random times a day, 13 categorical and 29 scaled items (a07). Neuroscience links (locus coeruleus, Van der Linden 2021) are untested; Gold and Ciorciari (2020) call the field early-stage with conflicting findings (a09).

**Steels (2004), "The Autotelic Principle" (a01-a05).** Twelve pages, conceptual. Argues that behaviourist reward and punishment is incomplete for embodied AI. Names three earlier regulators of development, all needing a designer: simplified environments, staged reward functions, maturational schedules (Elman). Proposes that the agent regulates itself. Experiments on grounded language "will be reported" later; none are in the paper.

**Oudeyer and Kaplan (2007) typology (a10-a14).** Competence-based motivation is reward from how well the agent reaches self-set goals. Two time scales: atomic actions and goal episodes that end on success or timeout. Three variants: IM (reward goals where performance is worst), CPM (reward competence improvement, the "flow-like" one) and CM (reward by absolute competence level). Their critique of Steels-style bands: thresholds need hand tuning. Playground experiment: a robot with unlabelled sensors went through body babbling, then focused on tasks of rising complexity (no numbers in this paper).

**Autotelic agents (Colas, Karch, Sigaud, Oudeyer 2022, JAIR; a17, b14, c05).** Survey. Autotelic agents represent, generate, select and solve their own goals. Goal selection strategies: intermediate difficulty (GoalGAN style, feasibility near 50 percent), learning progress, novelty and diversity. Difficulty is detected by disagreement between measures.

**Forestier et al. (2022) IMGEP (a15, a16).** The agent self-generates goals as parameterised fitness functions, picks them by intrinsic reward, and reuses data. A humanoid robot with hundreds of continuous goal dimensions and distractors showed an automatic curriculum.

**Language-model era.** OMNI (2023), MAGELLAN (2025), ACES (2024), OMNI-EPIC (2025), Voyager (2023), LMA3 (2023), AZR (2025), Self-Challenging agents (2025). See sections 3 and 6.

**Rewards and intrinsic motivation (b01-b05, b22, b26, b27).** The competence line meets the overjustification debate. Deci, Koestner and Ryan (1999): tangible expected rewards reduce later free-choice engagement; competence feedback raises it. Cameron (2001) argues harm is narrow. Both agree praise helps and unexpected rewards do no harm.

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Steels' autotelic principle has no data in the founding paper | 12 pages, 0 results; "will be reported" | a01, d15 | [E] as a fact about the paper |
| Autotelic rule: plateau at low score lowers challenge (anxiety), plateau at ceiling raises it (boredom) | monitors M in [0,1], cost C = 1 - M, optimum 0; two phases: operation, shake-up | a02-a04 | design, no test |
| Later autotelic language agents rise through challenge levels | 10 agents, 4 to 5 levels, max confidence by about 9,000 interactions; no control arm | c03, d14 | [S] |
| Flow and performance in sport and gaming | r=.31, 95% CI .24-.38, 22 studies, 20 articles | b06 | [E] correlation; cause unclear |
| Flow causes performance? Longitudinal link runs mainly from performance to flow | Engeser 2008, small causal effect | a08 | [C] |
| Flow and well-being | r=.36, CI .31-.41, k=255, I2=95.8%; no publication bias (Egger p=.486) | b10, b11 | [S] |
| Challenge-skill balance and flow | moderate; 28 studies, N=9,620 (snippet); r=.48 and r=.56 unverified | b07, d17 | [C] numbers not citable |
| Balance effect is weaker in work, education and in-the-moment measures | snippet only; 2-4% of variance in weak cases | d17, d18 | [C] |
| Manipulating game difficulty changes felt balance, not behaviour | preregistered, n=309, five Go-like matches vs AI; draw rated most balanced; no uniform inverted-U | b08 | [S] failed prediction |
| Matching demands to skill raised flow on a reasoning task | n=89, four trials | b09 | [S] snippet |
| Self-efficacy and work performance | r=.38, k=157, N=21,616 (r=.52 low vs .20 high complexity unverified) | b12, d19 | [C] |
| Within a person, self-efficacy follows performance more than it drives it | past performance to self-efficacy rho .18-.52 | b13 | [C] |
| Tangible rewards lower free-choice engagement | d=-0.34 (92 studies); engagement-contingent -0.40, completion -0.36, performance -0.28; self-report d=0.04 | b01, b02 | [C] pooling |
| Positive feedback raises intrinsic motivation | d=0.33; larger for college students than children | b01, b03 | [E] |
| Children are hurt more by tangible rewards | d=-0.46 (43 studies) | b03, b27 | [E] |
| Cameron and Pierce free-choice effect | d=-0.21 | b22 | [C] |
| Absolute learning progress beats random task sampling in RL | ALP-GMM 14.9% of test set mastered, Covar-GMM 10.6%, RIAC 8.6% at 20M steps; all LP teachers vs Random p<=0.001 | c06 | [E] |
| Learned LP curriculum can beat a hand-built oracle | ALP-GMM beat Oracle on default walkers; three teachers on quadrupeds | c25 | [S] |
| Modular goals with ALP learn faster than a single policy | about 250k episodes for multi-module (comparison figure partly unread) | a18 | [S] |
| ALP recovers faster after perturbation | 45% faster, p<10^-4 | a19 | [S] |
| LP alone is distracted; interestingness judge fixes it | Crafter learned tasks: uniform 4 (0.103 success on interesting), LP 55 (9 interesting, 0.52), OMNI 82 (14 interesting, 0.78); CIs 54-56 and 80-87 | a21, a22, b16, c11 | [S] |
| Uniform sampling is useless in sparse tasks | BabyAI uniform 4.7e-3 mean success; LP 5.9e-3; OMNI 7.5e-3 | c12 | [S] |
| LLM predicts its own competence over goals | Little-Zoo, 80% of goals impossible, 8 seeds; only method reaching >=90% in all categories without expert groups; zero extra eval episodes vs Eval-ALP's 2048 per 1000 | a23-a25, b15, d16 | [S] |
| Training-free automatic curriculum helps an agent | Voyager 63 items, 3.3x baselines; tech tree 15.3x / 8.5x / 6.4x faster; 2.3x distance; random curriculum -93%; 3 runs each | a26, c15, d10 | [S] |
| Prompts near 50% success give most learning signal | Bae: 3B average gain +4.2 vs plain 26.3, up to +10 on AIME, +12 on AMC | b17 | [E] |
| Dynamic sampling in DAPO | AIME24 avg@32: 30, 36, 38, 41, 42, 50; dynamic sampling +8 | c17 | [E] |
| LILO: prioritise variance p(1-p) | about 3x fewer steps | c16 | [E] |
| AdaRFT: target reward 0.5 | up to 2x less training time; excludes 1.28M scoring rollouts | b18 | [E] with cost caveat |
| Value model finds intermediate prompts faster than rollouts | 12.1x (MATH), 16.9x (DeepScaleR) | b19 | [S] |
| Learnability-rewarded self-play | AZR +5.7 / +10.2 / +13.2 (3B/7B/14B coder); math +10.9 / +15.2 vs +0.65 | c18 | [E] |
| Self-Challenging agents | over 2x on Llama-3.1-8B (exact scores not extracted) | c19 | [S] |
| ACES puzzles at edge of competence | difficulty = 1 - success of Llama-3-70B over 50 tries; about 700 niches; best solver 47.3% pass@1 | c14 | [S] |
| Reasoning models overthink | wrong answers over 6,000 tokens vs under 3,000 for right; shortest sample correct for over 60% of questions | d02 | [E] |
| Difficulty-adaptive effort saves tokens | DiffAdapt up to 22.4% fewer tokens; oracle +7.2% accuracy; Sonata 17-52% fewer; Qwen3-8B 74.1 to 75.3 at 82% tokens | d01, d03 | [E] |
| Sample agreement is a cheap competence signal | Adaptive-Consistency up to 7.9x fewer samples, under 0.1% accuracy drop (3.3x avg at 0.04%) | d04 | [E] |
| Verbalised confidence beats token probability on factual QA | ECE cut about 50% relative | d05 | [S] |
| P(IK) calibration fails on new tasks | abstract statement | d06 | [S] |
| LLM self-reported motivation is stable | test-retest r=.882; want beta 0.40, able beta 0.24; task effect F=596.4, R2=.68; five models | b20 | [S] |
| Demotivating prompts hurt; motivating prompts mixed | demotivation all T<-30.34 vs enhancement T>22.04; reported motivation vs judged performance r=0.33-0.41 | b21, d07 | [C] |
| Effort exhortation lifts judged quality (writing) | harmful-side aggregate win rate 40.5% (CI 35.7-45.3) | d08 | [S] |
| Trust framing deepens agent investigation; fear framing does not | Claude Sonnet 4, 9 scenarios: hidden issues 51 vs 32, steps 42 vs 23, W=45, p=0.002 | d09 | [S] |

## 4. Mechanisms and models

### 4.1 Steels' autotelic controller (a02-a04, c04, d14)

State per component: challenge parameters P, monitors M in [0,1] averaged over an observation window, skill S. Cost = 1 - M.

Loop:
1. Operation phase. Hold challenge fixed. Learn and repair until performance is steady.
2. Detect plateau: no significant change in mean performance and no skill increase over windows.
3. Shake-up phase. If plateau is low, state A (anxiety): lower challenge. If plateau is near ceiling, state B (boredom): raise challenge. If the last change made things worse, undo it.
4. Start at the lowest challenge.

Cornudella variant (c04, d14): confidence per challenge level; raise level when confidence hits 1.0 with enough experience; lower when failing. Confidence update +0.008 on success to -0.032 on failure, alignment steps of 0.1.

Per-component states are allowed: one component may be anxious while another is bored, and a dependency may need an upstream component simplified (a04).

Implementation: keep `level[type]` and a rolling window of outcomes, `p = mean(window)`. If `p < lo` for two windows, `level -= 1`. If `p > hi` for two windows, `level += 1`. Else hold. Thresholds `lo` and `hi` are free parameters; this is the fragility Oudeyer and Kaplan name.

### 4.2 Competence progress and absolute learning progress (a11, a18, c06)

For each goal region `r`: `progress(r) = |mean(success over recent window) - mean(success over earlier window)|`. Choose regions in proportion to progress, with some uniform exploration. ALP-GMM fits a Gaussian mixture over task parameters weighted by ALP and samples from high-ALP components (c06). The absolute value matters: it also catches forgetting (a19).

Threshold-free, but needs enough attempts per region to measure a slope. With a handful of attempts the slope is noise. No opened study compares band against slope in that regime (d20).

### 4.3 Interestingness filter (a21, a22, b16)

Learning progress picks tasks. A foundation model, given the archive of learned and failed tasks, labels candidates interesting or not. Only interesting tasks stay in the pool. Failure modes covered: learnable but boring tasks (LP alone) and impossible tasks (a21). Few-shot GPT-3 Davinci was the judge. OMNI-EPIC extends this: the LLM writes tasks as code, keeps an archive, rejects uninteresting ones (c13).

### 4.4 MAGELLAN competence predictor (a23-a25, b24, d16)

A learned head over goal embeddings predicts success on each goal. Learning progress comes from the change in predicted competence. It generalises to unseen goals by semantic similarity, with no evaluation episodes. Online-ALP cannot score unseen goals (default competence 0). The head is trained, so this is not prompt-only.

### 4.5 Band filter in LLM RL (b17-b19, c16, c17)

Per prompt, estimate pass rate `p` from `k` rollouts. Gradient signal scales with variance `p(1-p)`, largest at 0.5 (Bae theory: improvement bounded below by variance). Drop prompts with `p=0` or `p=1` (DAPO dynamic sampling). AdaRFT keeps a target difficulty and moves it up or down by average reward, target 0.5. A learned value model replaces rollouts for the estimate (b19).

### 4.6 Learnability self-play (c18)

Proposer reward = 0 if the solver always fails, else 1 - solve rate. Task validity is checked by code execution (d12), not for harm.

### 4.7 Voyager next-task proposer (a26, d10, d11)

GPT-4 sees agent state and past successes and failures and proposes the next task. After 4 failed code-generation rounds it asks for a different task (d11). No weights change.

### 4.8 Cheap competence signals without training (d04, d03, d05)

Adaptive-Consistency: sample sequentially; stop when a Dirichlet test says the majority answer will not change. Sonata: label difficulty by 32-sample agreement; threshold 0.3; 1,000 calibration problems (but a probe on hidden states is needed at run time).

## 5. What holds up

**Established.**
- Learning-progress or intermediate-difficulty selection beats uniform sampling in RL curricula (c06, c16, c17, b17, b18). Many independent groups.
- In LLM reinforcement learning, prompts near 50 percent success carry most signal (b17, b19, c16, c17).
- Reasoning models overthink easy items and spend long on wrong ones (d02, d01).
- Sample agreement is a cheap, training-free difficulty and stop signal (d04, d03).
- Positive competence feedback raises intrinsic motivation; unexpected rewards do no harm (b01, b22).
- Flow correlates with performance and with well-being at moderate size (b06, b10).

**Fails or does not replicate.**
- Steels' idea has no founding data and no quantitative follow-up baseline (a01, c03, d14, d15).
- Flow-performance cause is unproven; the longitudinal link runs from performance to flow (a08). Self-efficacy shows the same pattern within persons (b13).
- Manipulating game difficulty did not change behaviour in a preregistered study of 309 (b08).
- Overjustification is contested: Deci says d=-0.34, Cameron says narrow (b01, b04, b22).
- Fear framing gave no gain; motivating prefixes are mixed across models (d07, d09).

**Moderators.**
- Task interest: rewards help on low-interest tasks; tangible expected rewards hurt on high-interest tasks (b26).
- Age: children hurt more by tangible rewards (b03, b27).
- Task complexity: self-efficacy effect larger on simple tasks (b12, unverified).
- Work and education settings: weaker balance-flow link (d17, snippet).
- Personality: balance gave flow only with internal locus of control or action orientation (a08).
- Goal space composition: LP is distracted by boring learnable and impossible tasks (a21); expert groups help by discarding impossible goals (a24).

**Interventions that worked:** ALP selection, interestingness filter, online difficulty filter, dynamic sampling, learnability self-play, adaptive sample stopping, difficulty probe routing. **Did not or unclear:** fear prompts, unstructured exhortation for accuracy, hard-coded flow bands.

**Cost caveats.** AdaRFT's 2x excludes 1.28M scoring rollouts (b18). Bae, LILO and AdaRFT use different models and sets, so the gains are not comparable (critique section 3). Voyager has 3 runs per arm and no replication (d10).

## 6. Language models

No opened study measures flow or Steels-style challenge-skill balance in a prompted LLM (c23, d20). What exists:

**Training-side (weights change).**
- Online difficulty filtering, Qwen2.5-3B: plain GRPO average 26.3; balanced filtering above 30 for all thresholds; +4.2 average, up to +12 on AMC, +10 on AIME (b17).
- DAPO on Qwen2.5-32B: 30 to 50 on AIME24, dynamic sampling +8 (c17).
- LILO, Rho-1B and Qwen-2.5-1.5B: about 3x fewer steps (c16).
- AdaRFT: up to 2x less time (b18). Value model 12.1x and 16.9x faster than rollout filtering (b19).
- AZR: +5.7 / +10.2 / +13.2 on coder models; one unsafe trace flagged (c18, d12).
- MAGELLAN: LLM agent masters a 25k-goal space where 80 percent are impossible (a23-a25).
- GFlan-T5 reached 0.8 success at 250k steps; baselines under 0.2 after 1.5M (c08).

**Training-free.**
- Voyager: 3.3x items, 15.3x / 8.5x / 6.4x faster tech tree, random curriculum -93% (a26, c15). GPT-4 is the model; GPT-3.5 code generation is much worse (c26). The manual curriculum is reported to fall short, with no number (d10).
- Adaptive-Consistency: 7.9x fewer samples at under 0.1% loss (d04).
- DiffAdapt and Sonata save tokens at equal accuracy but need a trained probe (d01, d03).

**Self-report and prompting.**
- LLM self-reports of motivation are stable (r=.882) and split into want and able (b20). Prefixes that say the task is futile lower effort, performance and length; motivating prefixes help less and depend on the model (b21, d07).
- Performance in those studies is an LLM-judge score, not accuracy (d07). Zhou and Ackerman: exhortation raises judged quality on writing; harmful-side aggregate win rate 40.5% (d08). Trust framing deepened agent investigation (51 vs 32 hidden issues) at the cost of more steps (d09).
- Verbalised confidence beats token probability on factual QA (d05), but calibration fails on new task types (d06). SCHEMA 4b already lists "verbal confidence to stop" as not to add.

**Overthinking as a boredom analogue.** Wrong answers run twice as long as right ones (d02). Entropy drops 22-25% from easy to medium difficulty and rises again on hard items (d01). So effort is misallocated at both ends.

**Safety.** Self-proposed task loops can drift: AZR one unsafe trace, Voyager impossible tasks, OMNI discusses risk only (d11-d13).

## 7. What our agent should take

### Add now (established)

| # | Item | Part | Status | Evidence |
|---|---|---|---|---|
| A1 | Measure difficulty by code from agreement among 2 to 3 short samples; spend more on mixed-agreement items, stop early on unanimous ones. Count the sampling cost in the budget. This sharpens G12. | G12 / S0 | [E] | d04, d03, d01, K19, K21 |
| A2 | Do not spend extra rounds verifying sub-steps that two samples already agree on and the check passes (the overthinking waste). | G11 | [E] for the waste; [S] for the saving in a scaffold | d02, d01, K20 |
| A3 | Do not add flow prefixes, "stay motivated" or fear framing as accuracy levers. A "this is futile" frame can hurt. Keep neutral wording. | 4b | [E] negative; [C] positive | d07, d09, b21, K16, K23 |
| A4 | Log per problem class the plain pass rate and the agreement rate, so S0 can look up difficulty. Difficulty estimation cost must be counted (G7). | S0 / memory | [E] | b18, b19, K09 |

These add emphasis, not new states. Nothing here needs the autotelic loop itself.

### Test first

| # | Item | Part | Status | Evidence |
|---|---|---|---|---|
| T1 | Prompted challenge-skill controller for subtask depth: lower difficulty after repeated failure, raise after unanimous success. | S6 / O3 | [S] | a02-a04, K01, K17 |
| T2 | Band rule (p about 0.5) versus slope rule for subtask choice with few attempts. | O3 | [S] | a12, K05, d20 |
| T3 | State-conditioned next-subtask proposer instead of a fixed order. | O3 | [S] | a26, d10, K10 |
| T4 | Interestingness or "worth it" filter before expanding a subgoal. | G7 / O3 | [S] | a21, K07 |
| T5 | Per-problem-type self-estimate of success (outcome-updated) used to rank which type to attempt first. | memory | [C] | a23, d05, d06, K12, K22 |
| T6 | Give-up rule: after N failed rounds, switch subtask (Voyager uses 4). | S6 | [S] | d11 |
| T7 | Task-proposer content check and fail-count cap for any self-generated practice items. | G | [S] | d11-d13, K24 |
| T8 | Neutral vs exhortation vs futility prefix at fixed token cap. Expect no accuracy gain; run once to close the question. | G | [C] | b21, d07-d09, K23 |
| T9 | Novelty-seeking versus competence-seeking subtask choice (contrast arm). | O3 | [S] | a27, a28, K18 |

## 8. Concrete tests on our bench

All tests use the same items. Both arms get equal total tokens (setup, scoring and retries counted).

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T-A: agreement-gated effort | ARC and BrainTeaser items with a check; 100+ items | (1) uniform effort; (2) 2-sample agreement picks effort tier (stop if unanimous and checked) | accuracy at equal tokens; tokens per correct answer | tokens per correct 10-30% lower, accuracy flat or +1-3 (from d04, d03) |
| T-B: controller vs fixed decomposition | multi-step items where decomposition is used | (1) fixed O3 split; (2) challenge-skill controller changes subtask depth from success window | accuracy; tokens | small gain; may be null (untested, K17) |
| T-C: band vs slope | same pool, 5-8 attempts per type | (1) band 0.3-0.7; (2) progress slope | accuracy; tokens wasted on solved or hopeless types | slope noisier at low counts; band likely wins unless attempts exceed about 10 (our guess) |
| T-D: next-subtask proposer | long-horizon items (chains of 4+ steps) | (1) fixed order; (2) state-conditioned proposer | solve rate; steps | modest gain, as in Voyager (3 runs only) |
| T-E: worth-it filter | items with many candidate subgoals | (1) expand all; (2) LLM judges "worth it" blind to authorship, code applies the cut | accuracy; tokens | fewer tokens at flat accuracy |
| T-F: self-estimate ranking | mixed-type batches | (1) random type order; (2) order by running success estimate | accuracy under a fixed budget | gain only if estimate calibrates; else null |
| T-G: prefix check | 100 items, token cap | neutral; exhortation; futility | accuracy; length | futility lowers; exhortation no accuracy gain |
| T-H: drift check | self-generated practice items | with and without content check | rate of degenerate or harmful items | check lowers rate |

Report per-arm token totals, accuracy with confidence interval, and a paired test across items.

## 9. What does not transfer, and why

- **Flow as a feeling.** There is no evidence that an LLM has a flow state. Self-reports of motivation move with prompts but are a proxy (b20, b21). Do not treat them as an internal variable.
- **Intrinsic reward and overjustification.** These rest on human motivation; a weight-free scaffold has no persistent drive to undermine. Weak analogy only (K13).
- **Weight-updating curricula (DAPO, Bae, AdaRFT, LILO, AZR, MAGELLAN).** Our agent trains nothing. Only the idea (skip unanimous items, spend on mixed ones) carries over (K08).
- **The 50 percent band.** It comes from math RLVR on small Qwen models and is tuned per setting (critique section 3). It may not hold for prompted reasoning at inference.
- **Many-episode learning progress.** ALP needs many attempts per region. Our bench has a handful per problem type.
- **Voyager's environment.** Minecraft gives cheap, checkable outcomes and a persistent skill library. Our items are one-shot.
- **Verbal confidence as a stop rule.** Already in SCHEMA 4b; calibration fails on new tasks (d06).
- **Human flow numbers.** Correlations with well-being or sport performance say nothing about reasoning accuracy.

## 10. Open questions

1. Does a prompt-only challenge-skill controller beat a fixed decomposition at equal tokens? (no opened study tests it; d20, K17)
2. Band versus slope with a handful of attempts per type.
3. Is prompt-only self-estimated competence per problem type good enough to rank types, and does outcome updating fix calibration?
4. Does an interestingness filter in a scaffold cut tokens at equal accuracy?
5. Does Voyager's curriculum effect survive other task families and more than 3 runs?
6. Do learnability-driven task generators drift into harmful or degenerate tasks, and at what rate?
7. Exact Fong et al. (2015) and Stajkovic and Luthans (1998) values.
8. Is the flow-performance link really performance-to-flow in digital or reasoning tasks?
9. Does a motivational prefix change benchmark accuracy at equal tokens, or only judged quality and length?
10. Did Steels' later robotics and language work report any speed-up figure? (none found, d14, d15)

## 11. Sources

[V] opened; [M] snippet or secondary only.

- [V] Steels (2004) The Autotelic Principle. https://glotta.ntua.gr/StateoftheArt/Motor-Action/MirrorNeurons/steels-04b.pdf (a01-a05)
- [V] Wikipedia, Flow (psychology). https://en.wikipedia.org/wiki/Flow_(psychology) (a06-a09)
- [V] Oudeyer and Kaplan (2007). https://www.frontiersin.org/articles/10.3389/neuro.12.006.2007/full (a10-a14)
- [V] Forestier et al. (2022) IMGEP. https://arxiv.org/abs/1708.02190 (a15, a16)
- [V] Colas et al. (2022) Autotelic agents survey. https://arxiv.org/abs/2012.09830 (a17, b14, c05)
- [V] Colas et al. (2019) CURIOUS. https://arxiv.org/abs/1810.06284 (a18-a20)
- [V] Zhang et al. OMNI. https://arxiv.org/abs/2306.01711 (a21, a22, b16, c11, c12, d13)
- [V] Gaven et al. (2025) MAGELLAN. https://arxiv.org/abs/2502.07709 (a23-a25, b15, b24, c09, c10, d16)
- [V] Wang et al. (2023) Voyager. https://arxiv.org/abs/2305.16291 (a26, c15, c26, d10, d11)
- [V] Burda et al. (2018) RND. https://arxiv.org/abs/1810.12894 (a27)
- [V] Pathak et al. (2017) ICM. https://arxiv.org/abs/1705.05363 (a28)
- [V] Deci, Koestner, Ryan (1999). https://depts.washington.edu/techdocs/papers/deciExtrinsicRewardsAndIntrinsicMot (b01-b03, b27)
- [V] Cameron (2001). https://www.behavior.org/resources/331.pdf (b04, b22, b26)
- [M] Lepper, Henderlong, Gingras (1999). https://pubmed.ncbi.nlm.nih.gov/10589298 (b05)
- [V] Harris et al. flow-performance meta-analysis (abstract confirmed). https://www.tandfonline.com/doi/pdf/10.1080/1750984X.2021.1929402 (b06)
- [M] Fong, Zaleski, Leach (2015). https://doi.org/10.1080/17439760.2014.967799 ; https://www.researchgate.net/publication/267450034 (b07, d17)
- [V] CHI PLAY 2023 difficulty-skill balance (abstract). https://dl.acm.org/doi/10.1145/3611065 (b08)
- [M] Schiefele and Raabe (2011). https://www.semanticscholar.org/paper/Skills-Demands-Compatibility-as-a-Determin (b09)
- [V] Sweeny et al. (2026) flow and well-being. https://www.katesweeny.com/uploads/2/6/9/4/26944848/sweeny_et_al._2026__emotion_ (b10, b11)
- [M] Stajkovic and Luthans (1998). https://psycnet.apa.org/doiLanding?doi=10.1037%2F0033-2909.124.2.240 (b12, d19)
- [M] Sitzmann and Yeo (2013). https://onlinelibrary.wiley.com/doi/abs/10.1111/peps.12035 (b13)
- [V] Bae et al. (2025). https://arxiv.org/pdf/2504.03380 (b17)
- [V] AdaRFT. https://arxiv.org/pdf/2504.05520 (b18)
- [V] Prompt Curriculum Learning. https://arxiv.org/pdf/2510.01135 (b19)
- [V] Nahum et al. (2026) Motivation in LLMs. https://arxiv.org/pdf/2603.14347 (b20, b21, d07)
- [M] Fong and Harris combined summary. https://www.semanticscholar.org/paper/A-systematic-review-and-meta-analysis-of-t (b25)
- [M] Steels (2004) and Steels and Wellens (2007) summaries. https://www.semanticscholar.org/paper/The-Autotelic-Principle-Steels/34186a287cd ; https://www.researchgate.net/publication/4249751_Scaffolding_Language_Emergence_ (c01, c02, d15)
- [V] Cornudella et al. (2015). https://pdfs.semanticscholar.org/cd22/b9ada636cd2d9832d2bcb88fa823c39ddaa0.pdf (c03, c04)
- [V] Cornudella and Poibeau (2015). https://aclanthology.org/W15-2407.pdf (d14)
- [V] Portelas et al. (2019). https://arxiv.org/abs/1910.07224 (c06, c25)
- [V] Colas et al. (2020) imagined goals. https://arxiv.org/abs/2002.09253 (c07)
- [V] Carta et al. (2023) GLAM. https://arxiv.org/abs/2302.02662 (c08)
- [V] OMNI-EPIC. https://arxiv.org/abs/2405.15568 (c13)
- [V] ACES. https://arxiv.org/abs/2310.10692 (c14)
- [V] LILO. https://arxiv.org/abs/2502.12272 (c16)
- [V] DAPO. https://arxiv.org/abs/2503.14476 (c17)
- [V] Absolute Zero. https://arxiv.org/abs/2505.03335 (c18, d12)
- [V] Self-Challenging agents. https://arxiv.org/abs/2506.01716 (c19)
- [V] LMA3. https://arxiv.org/abs/2305.12487 (c20)
- [V] Colas et al. (2022) language and culture. https://arxiv.org/abs/2206.01134 (c21)
- [M] Flow review, PMC7033418. https://pmc.ncbi.nlm.nih.gov/articles/PMC7033418/ (c22)
- [V] DiffAdapt. https://arxiv.org/abs/2510.19669 (d01)
- [V] Su et al. (2025) under- and overthinking. https://arxiv.org/abs/2505.00127 (d02)
- [V] Sonata summary page (secondary). https://en.papernotes.org/ICLR2026/llm_reasoning/adaptive_thinking_large_languag (d03)
- [V] Adaptive-Consistency. https://arxiv.org/abs/2305.11860 (d04)
- [V] Tian et al. (2023). https://arxiv.org/abs/2305.14975 (d05)
- [V] Kadavath et al. (2022). https://arxiv.org/abs/2207.05221 (d06)
- [V] Zhou and Ackerman (2026). https://arxiv.org/abs/2606.22974 (d08)
- [V] Trust Over Fear. https://arxiv.org/abs/2603.14373 (d09)
- [V] Wikiversity Work and flow. https://en.wikiversity.org/wiki/Motivation_and_emotion/Book/2022/Work_and_flow (d18)

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 9 established claims: 5 confirmed as written, 4 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **C07.06-K08** (reworded: the sources support less). LILO's speed-up is 1.5x (GRPO), 1.9-2.5x (PPO) and 3.2-3.3x (VinePPO), so 'about 3x' is the best case; Bae's '+12 on AMC' is a 7B result measured against the SFT start (+4.2 average is the 3B figure, Table 1 shows 3.8 over plain GRPO); DAPO +8 and AdaRFT up to 2x match. Corrected claim: Training prompts of intermediate difficulty (about 50 percent success) give the most learning signal in LLM RL, and filtering or ordering by difficulty cuts steps: Bae et al. report +4.2 average on 3B and up to +12 on AMC (7B, relative to the SFT start); DAPO dynamic sampling adds +8 on AIME24; LILO needs 1.5x to 3.3x fewer steps depending on algorithm; AdaRFT up to 2x less training time.
- **C07.06-K18** (reworded: the sources support less). RND and ICM do not 'solve' sparse-reward exploration without extrinsic reward: ICM crosses about 30 percent of Mario Level-1 and RND's pure-exploration mode finds many rooms on Montezuma's Revenge, while RND's above-human result uses extrinsic plus intrinsic reward. Corrected claim: Knowledge-based curiosity bonuses (RND, ICM) drive useful exploration without extrinsic reward (ICM crosses about 30 percent of Super Mario Level-1; RND in pure-exploration mode covers many Montezuma's Revenge rooms) and, combined with extrinsic reward, solve hard sparse-reward games (RND exceeds average human on Montezuma's Revenge); this is the contrast case to competence-based motivation.
- **C07.06-K19** (number corrected). Sonata's published abstract reports 20 to 60 percent fewer thinking tokens at the same accuracy; 17-52 percent appears only in a secondary summary as a GPQA-specific range (average savings are 10-18 percent across models). DiffAdapt 22.4 and +7.2 oracle confirmed (Qwen3-4B, vs best fixed strategy). Corrected claim: Per-question difficulty-adaptive effort (a probe choosing Easy/Normal/Hard settings) saves tokens at equal or better accuracy: DiffAdapt up to 22.4% fewer tokens, oracle choice +7.2% accuracy over the best fixed strategy (Qwen3-4B); Sonata reports 20-60% fewer thinking tokens at about equal accuracy.
- **C07.06-K20** (reworded: the sources support less). The over-6,000 vs under-3,000 token gap holds only on MATH (about 6,100-6,500 vs 2,500-2,900); on GSM8K the gap is 3,069 vs 1,375 for one model and 842 vs 667 for the other. The shortest-correct over 60% holds for all four model/dataset pairs. The 'no study tests an interestingness filter' part is a negative claim not checkable. Corrected claim: LLMs overthink easy items: on MATH, incorrect answers average over 6,000 tokens versus under 3,000 for correct ones (a much smaller gap on GSM8K), and for over 60% of questions in all four model-dataset pairs the shortest of 10 sampled answers is already correct; a boredom-like waste exists in reasoning, but no study found tests an interestingness filter in a scaffold.
- **C07.06-K03** (now single-source: only one opened source, code check).
