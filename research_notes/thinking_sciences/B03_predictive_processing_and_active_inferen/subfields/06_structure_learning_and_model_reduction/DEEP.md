# Structure learning and model reduction: deep document

*Subfield B03.06. Sources: evidence_a-d.jsonl (a01-a25, b01-b27, c01-c25, d01-d17), claims.jsonl (B03.06-K01 to K27), critique.md (cross-check of 12 key numbers, 2026-12-07). Evidence ids are given in brackets. Corrections from the critique are applied here and override the raw evidence lines.*

## 1. What it is

Structure learning asks how a learner decides what its model should contain: how many hidden states, which links, which rules. Active inference splits it in two moves.

- **Expansion (growth).** Add a state, slot, cluster or rule when new data cannot be explained by the current ones. [a08, a14, b11]
- **Reduction (pruning and merging).** Remove or merge parts that carry complexity but add no fit. The tool for this is **Bayesian model reduction (BMR)**. [a01, a02]

BMR scores a reduced model (same likelihood, tighter or changed priors) from the posterior of the full model, in closed form, with no refit. Free energy is accuracy minus complexity. A part is pruned when the complexity it saves is larger than the accuracy it costs. [a02]

Why it matters for our agent. The brief names "memory pruning". Our agent has a lesson store (SCHEMA section 5) that only grows. BMR gives a worked, testable idea for when to drop, merge or commit. The key honest fact is that nobody has applied BMR inside an LLM agent. [K10, K27] All the LLM-side evidence is about neighbouring methods: bounded memory with deletion, consolidation, counterfactual-shift admission, evidence-based stopping. Those are summarised in sections 5 and 6.

Scope note. Sleep and insight (B04, a parallel subfield), precision weighting, and links to variational methods are covered elsewhere. Here they appear only as links.

## 2. History and theories in depth

**2.1 Roots (2011).** Friston and Penny introduced post hoc Bayesian model selection. The evidence of reduced models is derived from the full-model posterior using shrinkage priors. Savage-Dickey tests and automatic relevance determination are special cases. Laplace (Gaussian) approximation; examples are simulated (a general linear model, a four-region state-space network with 256 time bins). [a07]

**2.2 The general statement (2018).** Friston, Parr and Zeidman gave the review with Matlab code. BMR generalises Savage-Dickey. For Dirichlet counts the change in free energy is a sum of log beta functions of prior, reduced-prior and posterior counts (their Eq. 12). It needs one likelihood shared by all models and conjugate forms (Gaussian, Dirichlet, Gamma), so it only compares models that differ in priors. It also works hierarchically: a full hierarchical inversion becomes a chain of reduction problems, so higher-level changes need no re-inversion of lower levels. [a01, a02, a23, b01]

**2.3 Curiosity and insight (2017).** The founding "memory pruning" paper (Friston, Lin, Frith, Pezzulo, Hobson, Ondobaka, Neural Computation 29(10):2633-2683; 189 citing records in Europe PMC) was opened in full this run. [d01, d17] Earlier notes about it were wrong.
- It is a **colour-cue rule task**, not the three-ball task. A central cue colour tells the agent which of three rules holds, and so where to look for the informative colour.
- One simulated agent, 32 trials. BMR runs once before trial 12: the full model is compared with reduced models whose prior counts go from 1 to 8, so the hidden colour maps one to one to the outcome colour. If the reduced model is favoured, the uninformative concentration parameters are set to zero and their counts move to the surviving parameter.
- Acceptance rule: delta F <= -3. That is a Bayes factor of exp(-3) = 0.05, so the reduced model is about 20 times more likely. Chance performance is about 30%. [d01]
- Online BMR after every trial ("reflection") lifts performance sharply after about trial 5. Nearly all of 64 agents reach 100% near trial 10. The model space was 36 one-to-one models (6 colour mappings x 6 rule/location arrangements) against the full ambiguous model. **3 of 64 agents (4.7%)** adopted a wrong "superstitious" reduced model from chance coincidences and stayed poor for good. [d02]
- A sleep-like re-evaluation versus the cheap count-transfer approximation gave no difference in performance, confidence or free energy. The paper says reduction can run continuously (reflection, rest, mind wandering), so sleep is not required. It also says reduced-model priors can be passed to naive agents that share the same model space. [d02, d03]

**2.4 Sleep as model reduction (2012 onward).** Hobson and Friston proposed that offline sleep prunes redundant connections to cut complexity when sensory accuracy cannot add evidence. This is theory with predictions, no direct test. [a12] The rival is synaptic homeostasis (Tononi and Cirelli 2006), which says sleep scales synapses down globally. Not opened. [b21] Physical data are mixed: de Vivo et al. 2017 found axon-spine interface area fell about 18% in sleep with the largest 20% of synapses spared; Diering et al. 2017 found spines with more AMPA receptors more likely to shrink, which conflicts with de Vivo. The result is heterogeneous down-scaling, not evidence-ranked pruning. Read through a 2017 review only (first 100,000 of 116,596 characters); the Science originals were not opened. [d14] Sleep and insight belong to a parallel subfield.

**2.5 Expansion plus reduction as a loop (2020-2022).**
- Smith, Schwartenbeck, Parr and Friston (2020) split structure learning into expansion (spare hidden-state slots engaged on novel data) and reduction (BMR resets or merges slots when a simpler model has higher evidence). Tested on 8 animal concepts over 3 feature modalities. [a08, a09, a22]
- Smith, Friston et al. (2020) review of discrete state spaces: BMR is post hoc hypothesis testing that simplifies the generative model, used in abstract rule learning to simplify the prior over A at the end of each trial and stop the agent becoming overconfident. Expansion adds states only if the accuracy gain beats complexity. Policy-tree pruning is said not to scale. [b09]
- Neacsu, Mirza, Adams and Friston (2022): a two-level agent foraging 16 rooms. BMR after foraging reshapes the learned room concepts, including the symmetry between identical rooms. [a10, a11, a24]

**2.6 Scaling the idea (2023-2025).**
- Supervised structure learning (Friston, Da Costa et al. 2023): grow a discrete model on MNIST, then prune with BMR. Growth rule: add a style only if it raises evidence and expected free energy favours it. [a14, a15, a16, b10, b11]
- Renormalising generative models (Friston et al. 2024): fast structure learning by grouping and coarse-graining, with BMR as the post hoc option. [a17, a18, a25, b12, c02]
- AXIOM (Heins et al. 2025): grow a mixture model online from single events, merge by BMR every 500 frames. [c04, c05, c23]
- Position paper on aligned structure learning (Friston et al. 2024): the time scales are ordered perception < learning < structure learning < model reduction; the number of causal networks grows super-exponentially so full search is infeasible. No experiments. [b26]

**2.7 Insight as model reduction, and the link to LLM reasoning (2025).** Friston, Da Costa et al. extend expected free energy with expected information gain over models. In the three-ball task there are 81 candidate rules; the agent picks the probe that best separates them, then commits when the log-odds pass 16 nats and replaces the likelihood with the reduced model (the "aha"). The paper calls LLM-style reasoning a case of this by analogy; no LLM is run. [b13, c01, c24]

**2.8 Parallel line: weight pruning in deep networks.** Not BMR, but it measures redundancy. Lottery ticket (2019), SparseGPT and Wanda (2023-24), Occam penalties (2024-25), and BMR for networks (2022-24). See sections 3, 5 and 6.

**2.9 Competing views.**
- Prune after learning (BMR) versus find the sparse net before or during training (lottery ticket). The ticket needs retraining; BMR uses the existing posterior. [a21]
- Global down-scaling in sleep (Tononi and Cirelli) versus evidence-based removal (Hobson and Friston). [b21, d14]
- Rewrite-and-merge consolidation versus raw append of episodes versus delete-only pruning (section 6). [d04, d08]

## 3. Core findings with exact numbers

Status: E = established (two or more independent sources), S = single-source, C = contested. "Independent" for BMR is weak: nearly all BMR work comes from the Friston network. Only Beckers/de Vries and Wright/Selvan are outside it. [critique]

| Finding | Numbers | Source | Status |
|---|---|---|---|
| BMR scores reduced models from the full posterior, no refit; accept when reduced log evidence rises | closed form via beta functions of Dirichlet counts; thousands of models in seconds | a01, a02, a07, a23, b09 | E (theory, exact for the conjugate case) |
| Linear regression: greedy BMR recovers true structure | 20 regressors, 10 true; final search 256 models over 8 candidate parameters; best model 84%, runner-up 14.6%; parameter 7 present at 85.2%; one simulated dataset | a03, b02 (1805.07092) | S |
| Gaussian mixture: over-provision then prune | start 8 clusters, true 5; one cluster removed per iteration; extra merge rule: clusters under 3 nats KL apart merged | a04, b03 | S |
| 8-node network (DCM): BMR drops a true but redundant link | 256 best models averaged; 1 true edge (7 to 8) lost because node 6 input already explained node 8 | a05, b04 | S |
| Rule-learning "aha" by BMR (2017) | 32 trials; accept at delta F <= -3 (BF 0.05); 64 agents, nearly all 100% near trial 10; chance about 30%; 36 candidate models | d01, d02 | S |
| Over-pruning in the 2017 sim | 3 of 64 agents (4.7%) locked into a wrong model for good | d02 | S |
| Three-ball insight task, commit rule (2025) | 81 rules; 64 games x 32 trials; 16 nat threshold; rule picked on trial 18; 1 of 64 simulations committed to the wrong model | b13, c01 (2512.21129) | S |
| Information gain over models is needed | without the model-information term, two rules tied after 32 trials | c24 | S |
| Concept learning: expand then reduce | 8 animals; 100% report accuracy over 20 reporting trials first reached near 50 exposures; coarse (bird vs fish) before specific | a08, a09 | S |
| MNIST grown model then BMR | 2,336,768 likelihood parameters; 65,448 removed (2.8%); log marginal likelihood +5.53 nats per pixel (an average, not a total); accuracy 96.12% to 96.14% | a14, b10 (2311.10300) | S |
| MNIST growth | cap 128 styles; about 50 per digit; about 96% accuracy; up to 100% on the few thousand most confident digits | a14, b11 | S |
| Renormalising model on MNIST | structure from 13 images per class, 4 levels; learning over the first 10,000 training images; test accuracy 95.1% all, 99.8% on the half with highest marginal likelihood (median split on test data); authors refrain from benchmarking | a17, b12, c02 (2407.20292) | S |
| Pong structure learning | about 18 s on a PC from 21,280 random-play frames; about 20% of images used; confidence asymptotes near 400 frames | a17, a25, c02 | S |
| Tower of Hanoi, discrete structure learning | 60 latent states; 4-move problems: depth 2 about 40%, depth 4 about 85%, depth 5 100% | a15 | S |
| AXIOM: grow then merge | 10 pixel games, 10k steps, 10 seeds; BMR every 500 frames, up to 2000 component pairs; about 30 min per game (AXIOM, BBF) vs 2.5 h (DreamerV3); authors say higher or on par in every game (the garbled table shows Drive worse than DreamerV3, so this is the authors' claim, not a verified table fact) | c04, critique | S |
| AXIOM cost of pruning | BMR crucial in Gold and Hunt; BMR hurts in Cross (text says "hurts"; the table row is truncated) because early merging cuts information-gain-driven exploration | c05, c23 | S |
| BMR sparsification of nets | stochastic BMR gives lowest calibration error and NLL in most settings, about 30% faster SGD than Tiered-FF; accuracy comparable | b14, c07 (2309.12095) | S |
| BMRS structured pruning, MLP CIFAR10 | 76.36% compression, 43.59% vs 44.94% unpruned; L2 at the same rate falls to chance | b15, c06 (2406.01345) | E (outside group, with Beckers) |
| BMRS, LeNet5 MNIST | BMRS-N 86.90% compression, 95.59% accuracy vs 99.07% unpruned (3.5 points lost); L2 at 83.4% compression 11.35%; SNR 92.7% compression, 62.70 +/- 41.93 | c06, critique | E |
| BMRS, LeNet5 FashionMNIST | BMRS-U-4 88.7% compression, 81.1% vs 89.2%; SNR on MLP FashionMNIST 99.8% compression, 10.0% | b15 | E |
| Naive one-shot BMR errs in deep nets; iterative prune-retrain with stopping fixes it | reaches lower variational free energy than heuristics on UCI sets | c08 (2210.09134) | S |
| Occam penalty makes a net sparsifiable | ResNet CIFAR-10 at 95% sparsity: 89.98 (+/-0.61) SpaM+OPD vs 37.52 (+/-2.34) MAP+OPD; magnitude 81.80 vs 32.88; at 99%: 66.28 vs 17.32 | b17 (2402.15978) | S |
| Occam Gradient Descent | nanoGPT 11M: GD test loss min 1.4587 at 0.18 epochs, then rises; OGD overtakes at 0.264 epochs with 20% of weights, 60% of compute; MNIST 98.1% (100% size) vs 98.5% (21-23% size) | b18 | S |
| Lottery ticket | winning tickets under 10 to 20% of size on MNIST and CIFAR10; random re-init in the same mask loses | a21 | E |
| SparseGPT, one-shot | OPT-175B WikiText2 ppl dense 8.35, SparseGPT 50% 8.21, magnitude 4.3e4, 2:4 pattern 8.74; OPT-66B 9.32 (dense 9.32 to 9.34 across lines); small models hurt more (OPT-125M 27.66 to 36.85; OPT-2.7B 12.47 to 13.48) | a19 | E |
| Wanda | LLaMA-7B ppl dense 5.68, magnitude 17.29, SparseGPT 7.22, Wanda 7.26; LLaMA-65B dense 3.56, both 4.57; LLaMA-2-70B 3.12 to 3.98; 50%-sparse LLaMA-65B zero-shot 66.67% beats dense LLaMA-30B 65.38%; about 300x faster than SparseGPT | a20 | E |
| MemCon (bandit memory controller) | 400-task stream, full minus no-maintenance by 100-task block: -1, +1, +4, +8 points; overall 56.8% full; 10.9 to 24.1% fewer input tokens (descriptive averages over mixed benchmarks). The "+2.6 to +4.2 over G-Memory" headline was not verified in the text opened | c11, critique | S (gap shape); headline unverified |
| FSFM capped forgetting | 30.0% less storage, +29.2% SNR, +8.49% access efficiency; about 70% of high-value content kept (about 30% lost) | c12 | S |
| STRATA bounded memory | five-benchmark average: no GC (269 entries) 70.7%; GC with bridge protection (201 entries, 68 deletions) 72.9%; GC without 69.8%; regret 13.2% unprotected vs 4.8% protected | d06, d07 | S |
| Hippo | 400-task WebArena: 86% (first 50) and 82% (50 unseen), 24 and 22 points above best memory baseline; entries 83 vs 270 (AWM) vs 665 (ReasoningBank); +14.0 and +16 over its own append-only variant; GPT-5.6 Sol 64.2% to 72.9%, cost $1.93 to $2.17 per task | d08 | S |
| Rewrite consolidation can fall below no memory | GPT-5.4, 19-problem ARC-AGI slice: 100% with no memory, 54% with consolidation (ten repeats reproduce); 33 tasks: 33% unsolved at epoch 1, 40% at epoch 10; agent-gated choice doubles forced consolidation | d04, d05 | S, direction supported by Hippo (K21 E) |
| Memory size depends on model | DeepSeek-V3.2 +9.5 task points with all 191 guidelines; gpt-oss-120b 39.9% base, 51.2% with all 199, 55.4% with about 29 selected (gain near noise, under about 5 tasks) | d09, d10 | S |
| Counterfactual-shift admission (Anchor) | 2,785 ALFWorld candidates; Jensen-Shannon thresholds 0.05 (success) and 0.12 bits (failure); no memory 61.19%, write all 73.38%, magnitude filter 74.88%, full 96.27%; 41% fewer memories; WebShop 65.88 vs 59.05 | d11 | S |
| Evidence-based stopping on LLM samples | posterior threshold 0.95; up to 7.9x fewer samples, average accuracy drop under 0.1%; 17 datasets, 3 LLMs; at equal cost up to 5 points better than self-consistency | d13 | S |
| BED-LLM | 20 Questions: +37.4 points over direct prompting; frontier LLMs ask more questions than a DP oracle | c19, c25 | E (K14, two sources) |
| Module audit | 18 of 25 advertised cognitive modules never reached output; repairs raised planner success 0.028 to 1.000 | c15 | S |
| More CoT hurts under uncertain cues | 7 models, 7,875 responses, high-regime accuracy drop 17.3 points (CrI 7.7 to 25.5) | c16 | S |
| No BMR on LLM agents, transformers, KV cache | 11 arXiv results for "Bayesian model reduction", 0 on language models; only ViT sparsification (2309.12095); one name collision (2611.27794) | b27, c22, d15 | S (absence) |

## 4. Mechanisms and models

Written so an engineer can implement them. Section 7 maps them to the agent.

**4.1 Dirichlet BMR (the discrete case).**
- Setup. A categorical likelihood A has Dirichlet prior counts a and posterior counts a'. A reduced model has prior counts a~ (for example some counts set to zero, or two columns merged).
- Reduced posterior counts: a~' = a' + a~ - a.
- Change in log evidence per column: dF = ln B(a') - ln B(a~') + ln B(a~) - ln B(a), where B is the multivariate beta function (log gamma terms). No data are touched again; one pass over the counts. [a01, a18]
- Rule: dF > 0 means the reduction raises evidence, accept. The 2017 paper used a conservative form: accept only when the reduced model is about 20 times more likely (log Bayes factor 3). [d01]
- Implementation: counts per cell, `scipy.special.gammaln`. Cost is linear in the number of parameters tested. (The formula is the standard form; the evidence file gives the sum-of-log-beta description, so check signs against Eq. 12 of 1805.07092 before coding.)

**4.2 Gaussian BMR.** Full posterior mean and covariance plus the full prior and reduced prior give the reduced evidence in closed form (Savage-Dickey generalised). Sparse Bayesian learning (ARD) is the same trick. [a07, a01]

**4.3 Greedy search plus model averaging.**
1. Fit the full model once.
2. Score every one-step reduction (switch off one parameter or merge one pair).
3. Apply the best, repeat until nothing improves.
4. Keep the top K reduced models (K = 256 in the examples) and average by posterior probability to report a presence probability per parameter, not a hard cut. [a03, b02]
Note the extra merge rule: clusters under 3 nats KL apart are merged, which pure pruning did not do. [a04, b03]

**4.4 Expansion (growth).** Keep spare slots. Engage a slot when an observation is not explained by existing slots and the evidence gain beats the complexity; cap the number (128 styles on MNIST). Candidate reductions must be proposed by something: BMR only chooses among candidates it is given. [a08, a11, b11]

**4.5 Threshold-free neuron pruning (BMRS).** Put multiplicative noise on a unit's output with a prior. After training, prune a unit if the free-energy change of replacing its prior with a narrower one is <= 0. Variants BMRS-N and BMRS-U (needs a hyperparameter p1). No score threshold to tune. [c06, b15]

**4.6 Iterative prune-retrain (Beckers 2023).** In non-conjugate nets, prune a small fraction by the BMR score, retrain, re-score, and stop when the objective stops improving. This removes one-shot approximation error and gives a stopping rule. [c08]

**4.7 Commit rule for hypothesis sets (insight).**
1. Keep N candidate rules with Dirichlet counts (81 in the sim).
2. At each step pick the probe maximising expected information gain over models, not only over states and parameters. [c01, c24]
3. After the outcome, update counts and compute the log-odds of the leader over the rest.
4. When it passes a threshold (3 nats in 2017, 16 nats in 2025), commit: replace the likelihood by the reduced model and move the counts. [d01, b13]
5. Expect a wrong-commit rate of about 5% (3 of 64; 1 of 64) in small hand-built model spaces. [d02, b13]

**4.8 Counterfactual-shift stand-in for a likelihood (Anchor).** For each candidate lesson, replay the source decision with and without the lesson. Measure the Jensen-Shannon shift of the action distribution. Admit only if the shift passes a threshold and its direction fits its role (reinforces a success, or corrects a failure). Needs token log-probabilities and an enumerable action set. [d11] The gain came mostly from direction: magnitude alone +1.5 points, adding direction +21.4.

**4.9 Bayesian stopping (Adaptive-Consistency).** Model the vote counts as Dirichlet (Beta for two answers). Stop sampling when the posterior probability that the leader beats all others exceeds 0.95. [d13]

**4.10 Protected deletion with regret (STRATA).** Delete the lowest-score entries under capacity pressure, except graph bridge nodes (articulation points). Measure regret as the share of deleted entries whose task type recurs. [d06, d07]

**4.11 Time-scale ordering.** Run structure reduction as the slowest loop, rarely and on much data. [b26]

## 5. What holds up

**Replicated or independently supported**
- Pruning removes redundancy at little cost in large models: SparseGPT and Wanda agree (50% sparsity, LLaMA-65B 3.56 to 4.57 for both; OPT-175B 8.35 to 8.21). Magnitude pruning collapses on OPT-175B (4.3e4). The drop rule matters more than the amount. [a19, a20; K09 E]
- Evidence-based pruning beats heuristic thresholds in small nets, from outside the Friston group (Wright et al.): L2 collapses to chance where BMRS keeps accuracy; SNR is erratic (62.70 +/- 41.93). [c06, b15; K07 E]
- Training for sparsifiability matters more than the pruning criterion (SpaM, OGD, lottery ticket). [b17, b18, a21; K08 E]
- Bounded and gated memory beats unbounded memory in several independent LLM-agent papers (STRATA, Hippo, MemCon, Anchor, IBM). Each is the authors' own benchmark with a different method. [K11, K21, K22]
- Choosing probes by information gain beats default LLM questioning: BED-LLM +37.4 points; frontier models over-ask relative to an oracle. [c19, c25; K14 E]

**Moderators and boundary conditions**
- **Early versus late.** MemCon maintenance gains by block: -1, +1, +4, +8. The full controller was 1 point below no maintenance in the first 100 tasks. Report per block, never one average. [c11; K12]
- **Pruning too early removes exploration.** AXIOM Cross: early merging cuts the information-gain pull, and no-BMR is best there. BMR is crucial in Gold and Hunt. Scheduling BMR was left as future work. [c05; K06]
- **Model capability.** A strong model gains from all 191 guidelines; a weak one gains more from about 29. The optimal size depends on the model. [d09; K25]
- **Model size for weight pruning.** Small models lose more (OPT-125M 27.66 to 36.85). [a19]
- **Conjugacy.** The closed form is exact only for conjugate or Gaussian models; deep nets need iterative pruning. [c08; K02]
- **Order of data.** Dynamics are learnable only if data arrive in generation order. Theory with a few simulations. [a16; K17]

**Failures and costs**
- BMR drops true but redundant or weak links (1 edge in the 8-node net; parameter 7 at 85.2%). [a05, b04]
- Wrong commit: 3 of 64 agents (2017) and 1 of 64 games (2025) locked into a wrong model. In 2017 the lock-in was persistent. [d02, b13]
- BMRS-N costs accuracy on harder tasks: LeNet5 MNIST 99.07 to 95.59; LeNet5 FashionMNIST 89.2 to 81.1. It is not a clear winner on ResNet-50 and ViT. [c06, b15, b16]
- BMR gain on MNIST was tiny: 65,448 of 2,336,768 parameters (2.8%), accuracy +0.02 points. The benefit is evidence and compactness, not accuracy. [a14]
- Capped forgetting loses about 30% of high-value content. [c12]
- Rewrite-style consolidation: first helps, then hurts, can fall below no memory (100% to 54% on a 19-problem slice). Consolidation dropped provenance and support counts until fixed; flattening a hedge into a fact makes models obey it. [d04, d10, d12; K21]
- High support count is recurrence, not truth: a pagination lesson with high support backfired. [d10]
- Over-pruning for similarity-score deletion: regret 13.2% unprotected, 4.8% with a structural guard. [d07; K23]

**Contested or unresolved**
- Whether sleep implements evidence-ranked model reduction or global down-scaling. de Vivo (about 18% shrink, top 20% spared) and Diering (high-AMPA spines shrink more) disagree. The 2017 paper's own sim shows online reduction works as well. [d03, d14; K15]
- Whether the insight sim generalises: no outside replication found. [d16; K27]
- Selective-confidence effect: 99.8% on the top half by marginal likelihood is a median split on test data, so it is a selective-subset figure. No LLM version. [c02; K16]

**Interventions that worked**: bounded store with delete-lowest-score (STRATA 72.9 vs 70.7 no GC and 69.8 unprotected GC); merge-or-add against existing memory (Hippo +14 and +16 over append-only); admission by counterfactual shift plus direction (Anchor 73.38 to 96.27); Bayesian stopping (7.9x fewer samples); about 29 selected guidelines for a weak model.
**Did not work**: forced consolidation of every step; rewrite-and-merge without gating; one fixed store size for all models; magnitude-only shift filtering (+1.5 points); high support as a proxy for truth.

## 6. Language models

**There is no study of BMR inside an LLM agent.** [K10, K27] Searches (arXiv listing, 11 BMR results; Semantic Scholar and OpenAlex were rate-limited so forward citations were not pulled) found none on transformers, attention heads, KV caches or agents. The only vision-transformer test is 2309.12095. The Friston reasoning paper (2512.21129) maps LLM reasoning to BMR by analogy and runs no LLM. [b13, d15]

What LLM work does show, by topic:

**Weight pruning of LLMs (redundancy is the norm).** SparseGPT: OPT-175B 8.35 to 8.21 at 50%; magnitude 4.3e4. Wanda: LLaMA-7B 5.68 to 7.26 (SparseGPT 7.22); LLaMA-65B 3.56 to 4.57 both; 50%-sparse LLaMA-65B zero-shot 66.67% beats dense LLaMA-30B 65.38%. Occam training on an 11M nanoGPT: same loss at 20% of weights and 60% of compute. This does not transfer to scaffold design (section 9) except as a hint that capacity is redundant. [a19, a20, b18]

**Memory maintenance in agents.**
- Append-only stores follow an inverted U: they help, then fall below no memory. Hippo: 83 entries vs 270 (AWM) and 665 (ReasoningBank), +14 and +16 points over its append-only variant. [d08]
- Rewrite consolidation: a 100% solved slice fell to 54%. Raw episodic storage is competitive with ACE, AWM and Dynamic Cheatsheet consolidators on WebShop, ALFWorld and AppWorld. Agents choosing retain, delete or consolidate themselves double forced consolidation. [d04, d05] (The abstract says GPT-5.4 "fails on 54%"; the body says it falls to 54% accuracy. Use the body.)
- Bounded stores: STRATA 72.9 vs 70.7 (unbounded), with 201 vs 269 entries; the unbounded run injected 48.7 memory lines per task. [d06]
- Maintenance gains accrue late (MemCon, +8 by tasks 301-400; consolidate or forget frequency rose from 3.2% to 14.6%). A cross-task-credit variant reaches 57.3% against the full controller's 56.8%. [c11, critique]
- Admission by counterfactual shift took ALFWorld from 73.38 (write all) to 96.27 with 41% fewer memories. Needs logprobs. Benchmarks are ALFWorld and WebShop only. [d11]
- Size should depend on the model: gpt-oss-120b 55.4% with about 29 selected vs 51.2% with all 199 (near noise); DeepSeek-V3.2 keeps gaining. [d09]
- Forgetting by importance score (FSFM): 30.0% less storage, about 70% of high-value content retained. [c12]
- Confidence flattening: rewriting hedged remarks into facts makes five models obey them like verified facts. Store the evidence strength. [d12]

**Active information gathering.** BED-LLM +37.4 points on 20 Questions; Dutta's frontier models ask more questions than a dynamic-programming oracle at temperature 0 with no tools; best prompt autocompletion compliance 0.375 at about 219 tokens vs 0.0417 at about 112. [c19, c14, c25]

**Stopping.** Adaptive-Consistency: up to 7.9x fewer samples, average accuracy drop under 0.1%; 3.3x with 0.04% drop on reasoning categories; 4.4x on GPT-3.5-Turbo under 0.2%; 1.9x on Vicuna-13B. [d13]

**Reasoning length.** Under uncertain cue precision, longer CoT lowered accuracy 17.3 points in the high regime (7 models); absent or reversed in the two weakest models. [c16]

**Labels prove nothing.** An agent advertising 25 cognitive mechanisms had 18 whose output never reached the final answer. [c15]

**Minimal active-inference-on-LLM layers** (Prakki 2024) gave only qualitative results and no baseline comparison; Kulveit et al. is conceptual. [c13, c18]

Caveat on all agent-memory numbers: authors' own benchmarks, small margins, similarity or LLM judged rather than evidence ratio. The critique re-opened 2607.13591, 2604.20300 and 2606.15877 and they matched; 2608.19202 and 2610.41604 were not re-checked. [critique]

## 7. What our agent should take

Status: [E] established, [S] single-source, [C] contested. Schema parts: G guardrail, S state, O operator, memory = SCHEMA section 5.

### Add now (established)

1. **Report maintenance effects per block of tasks, not as one average; refuse early-block verdicts.** Part G7 and section 6 logging. [E] K12, K11. Evidence c11, c12, d06, d08.
2. **Raw episodes stay; any rewrite or merge is gated, logged and reversible. Prefer deleting to rewriting.** Part memory. [E] K21. Evidence d04, d05, d08, d12. Agent-gated beats forced; raw episodes are competitive. This agrees with SCHEMA section 5 (one-line lessons, trusted after helping on two problems).
3. **Keep provenance and evidence strength on every lesson (source episodes, support count, a "maybe" versus "always" flag).** Part memory. [E] K21. Evidence d10, d12.
4. **Log every deleted lesson and keep it recoverable; count recurrences of the dropped task type (regret).** Part memory and G7. [E] that true-but-weak items get dropped (a05, d02 and d07 agree); the regret metric itself is single-source (d07).
5. **Every schema element must log its effect on the final answer; unlogged elements count as absent.** Part G7. [E] by SCHEMA's own G7; the audit behind it is single-source (c15).
6. **Let code choose the next test that best splits the live hypotheses (S4 and S7 discriminating test), not the model.** Part S4, S7, G12. [E] K14. Evidence c19, c25, c24. This strengthens the existing S7 counterexample step.
7. **Do not cite sleep biology as support for a prune step.** Part memory (design rationale only). [C] K15. Evidence d14, d03.
8. **Do not rely on weight-pruning results for scaffold design.** [E] K09. Evidence a19, a20.

### Test first (single-source or contested; nothing here enters SCHEMA.md until its test passes)

| Item | Schema part | Status | Evidence ids |
|---|---|---|---|
| Evidence-ratio lesson prune (drop when removal does not lower fit by more than it saves in complexity, using a code-computed likelihood stand-in) vs LRU, importance score, no prune | memory, G7 | [S] K10, K01 | a01, a02, d11, c12, d06 |
| Growth rule: write a lesson only if a failure is not explained by existing lessons; merge otherwise | memory | [S] K05, K22 | a08, d08, c04 |
| Delay pruning until the store passes a size or age threshold | memory, G1 | [S] K06 | c05, c23, c11 |
| Commit-on-evidence over a live hypothesis set (posterior stopping) vs fixed-count voting; log wrong-commit rate | S3, S4, G12 | [S] K13, K26 | b13, d13, d02 |
| Counterfactual with/without-lesson shift as admission test | memory | [S] K24 | d11 |
| Memory size set per model | memory, S0 | [S] K25 | d09 |
| Offline "sleep" prune between sessions vs online prune after each episode | memory | [C] K15 | d03, d14, a06 |
| Iterative small prune with a retest between rounds vs one-shot | memory | [S] K02 | c08 |
| Evidence score to allocate retries (not to abstain; G6 bars abstention) | G6, G12 | [S] K16 | a17, d11 |
| Lessons in fixed class order vs shuffled | memory | [S] K17 | a16 |
| Merge near-duplicate lessons when the merged one explains stored cases as well | memory | [S] | c22, a04 |

## 8. Concrete tests on our bench

All arms get equal tokens, setup cost included (G7). Items come from the HTSA harness pools that carry a check. Each test runs on a long stream in blocks of 100 (25 on a small bench) and is scored per block. The stream must be long enough for the store to pass its cap, or pruning cannot matter.

| # | Item type | Arms (equal tokens) | Metric | Expected effect |
|---|---|---|---|---|
| T1 | Long stream of checkable items in repeating problem classes | (a) no prune, (b) LRU at cap N, (c) importance-score cap (FSFM style), (d) evidence-ratio prune: drop a lesson if held-out pass rate on its class is not lower without it, (e) similarity-score prune | pass rate per block; store size; tokens; regret (deleted lessons whose class recurs); true-but-weak lessons lost | (d) at least equal to (a) in late blocks with fewer tokens; regret below (e); about +2 points over no prune as in STRATA; early blocks flat or slightly negative |
| T2 | Same stream | write-always vs write-only-if-unexplained vs both plus prune | pass rate, entries, tokens | grow rule beats write-always by several points (Hippo +14 to +16 is an upper bound from its own benchmark) |
| T3 | Same stream | delete-only, rewrite-merge, raw append, gated merge | pass rate on items solved before any memory | rewrite-merge below delete-only; the d04 drop to 54% is an extreme case |
| T4 | Small seeded store: plant one redundant lesson and one true-but-weak lesson | BMR-like rule, LRU, score | which is dropped; is it recoverable | evidence rule drops the redundant one and keeps the weak one if it has any outcome link; a05 predicts some loss |
| T5 | Hypothesis-rule items (ARC-like, 20 to 80 candidate programs) | (a) fixed-n voting, (b) posterior stopping at 0.95, (c) stop at log-odds 3, 8, 16 nats, (d) model-chosen vs code-chosen discriminating test | accuracy, tokens, wrong-commit rate | (b) saves 30 to 70% of samples at under 0.5 point loss (Adaptive-Consistency reports up to 7.9x); wrong-commit near 5% in toy spaces; (d) code-chosen test lifts accuracy |
| T6 | Same stream | prune from block 1 vs prune after the store passes size or age M | per-block pass rate; novel-class performance | late prune protects novel classes (AXIOM Cross); gain appears after block 3 |
| T7 | Lessons with logprob access | no filter, magnitude shift only, shift plus direction (Anchor), held-out pass rate | pass rate, memories kept | shift plus direction beats magnitude only by a large margin (+21 in ALFWorld); run only where logprobs exist |
| T8 | Same stream, two models of different strength | store cap 10, 30, 100, all | pass rate | optimum differs by model; the weak model peaks at a small cap |
| T9 | Same stream | offline prune between sessions vs online prune after each episode vs both | pass rate per block, tokens | no difference (the 2017 sim shows none); online is cheaper in code |
| T10 | Same stream | one-shot prune of the bottom 20% vs 4 rounds of 5% with a retest | pass rate, lessons lost | rounds beat one-shot slightly (c08) |
| T11 | Same stream | lessons shown by class order vs shuffled | pass rate | small; a16 is theory |
| T12 | Answer sets with code evidence (agreement plus held-out pass) | extra retries to the bottom half by evidence vs uniform retries | accuracy at equal tokens | bottom-half retries beat uniform by a few points; abstention is not allowed (G6) |

Also log for every arm: tokens per state, doubt steps, flips, as in SCHEMA section 6. A verdict from the first block alone is not allowed. [K12]

## 9. What does not transfer, and why

- **Closed-form Dirichlet evidence needs a likelihood.** A lesson store has no generative model with counts. The nearest stand-in is a with/without-lesson replay (Anchor) or held-out pass. Whether that tracks truth is unproven. [d11, d10]
- **Compression numbers.** BMR removed 2.8% of MNIST parameters; weight pruning removes 50 to 99%. Different methods, models, goals. Do not compare. [critique]
- **Weight pruning in LLMs.** It needs weights and sparsity hardware. A prompt scaffold has neither. [a19]
- **Toy sims.** Hand-built model spaces (36, 81 rules), noise-free, deterministic agents, one group. BMR picks only among candidates it is given. [a11, d02]
- **The 99.8% selective-accuracy figure.** Median split on test data by the model's own marginal likelihood. It does not justify abstention (G6). [c02, K16]
- **Sleep biology.** The link is an analogy; physical data show heterogeneous down-scaling. [d14]
- **Information gain from the LLM's own predictive distribution** (BED-LLM) inherits the LLM's miscalibration; G5 says code computes it. [c19]
- **Active inference as a label.** Naming a module proves nothing (K19). Prakki's layer has no measured benefit. [c13, c15]
- **Support count as evidence** measures recurrence, not truth. [d10]
- **Memory papers' own benchmarks.** Single runs, small margins (STRATA 2 to 3 points; IBM about 4 points near noise). [d06, d09]

## 10. Open questions

1. Does an evidence-ratio prune beat LRU, importance score and no pruning at equal tokens? Not studied. [critique gap 1]
2. How big is the early-block cost, and how does over-pruning vary with store size, evidence amount and threshold? Regret is measured only for similarity deletion (13.2% and 4.8%). [gap 2]
3. What stands in for the likelihood of a lesson without logprobs? Anchor's thresholds are hand-set. [gap 3]
4. What is the wrong-commit rate for LLM hypothesis sets? Only 1 of 64 and 3 of 64 in sims. [gap 4]
5. Does grow-then-prune beat each alone? Hippo's append-only control tests growth only. [gap 5]
6. Does offline prune beat online? Unsettled; sleep data conflict. Link to B04. [gap 6]
7. Does anyone outside the group replicate the insight sim? Not found. [gap 7]
8. Do forward citations of the BMR papers touch transformers or KV cache? Not retrieved; the citation graph was rate-limited. [gap 9]
9. Does the selective-confidence effect hold with LLM or code evidence? [gap 10]
10. Is the optimum store size predictable from the model's baseline? IBM suggests so, near noise. [d09]
11. Can BMR-style reduction be applied to a hypothesis pool inside S4 and S7 rather than to a lesson store?
12. Does the sleep analogy do harm in design, for example by encouraging a scheduled prune that violates G1?

## 11. Sources

[V] opened (full text, HTML or PDF), [M] snippet or listing only.

**Founding BMR work**
- [V] Friston and Penny (2011) Post hoc Bayesian model selection. https://pmc.ncbi.nlm.nih.gov/articles/PMC3112494/
- [V] Friston, Parr, Zeidman (2018) Bayesian model reduction. https://arxiv.org/abs/1805.07092
- [V] Friston, Lin, Frith, Pezzulo, Hobson, Ondobaka (2017) Active inference, curiosity and insight. https://discovery.ucl.ac.uk/id/eprint/1570070/1/Friston_Active%20Inference%20Curiosity%20and%20Insight.pdf (DOI https://doi.org/10.1162/neco_a_00999; earlier lines a13, b19, c10 were [M], opened in d01 to d03)
- [V] Europe PMC record for PMID 28777724. https://europepmc.org/article/MED/28777724
- [V] Smith, Schwartenbeck, Parr, Friston (2020) An active inference approach to modeling structure learning. https://pmc.ncbi.nlm.nih.gov/articles/PMC7250191/ ; [M] bioRxiv version https://www.biorxiv.org/content/10.1101/633677v5.full (HTTP 403)
- [V] Smith, Friston et al. (2020) Active inference on discrete state-spaces. https://arxiv.org/abs/2001.07203
- [M] Smith, Friston, Whyte (2022) Step-by-step tutorial on active inference. https://doi.org/10.1016/j.jmp.2021.102632
- [V] Neacsu, Mirza, Adams, Friston (2022) Structure learning enhances concept formation. https://pmc.ncbi.nlm.nih.gov/articles/PMC9662737/
- [V] Jafarian, Zeidman, Litvak, Friston (2019) Structure learning in coupled dynamical systems. https://arxiv.org/abs/1904.03093
- [V] Friston, Da Costa et al. (2023) Supervised structure learning. https://arxiv.org/abs/2311.10300
- [V] Friston et al. (2024) From pixels to planning: scale-free active inference. https://arxiv.org/abs/2407.20292
- [V] Friston et al. (2024) Possible principles for aligned structure learning agents. https://arxiv.org/abs/2410.00258
- [V] Friston, Da Costa et al. (2025) Active inference and artificial reasoning. https://arxiv.org/abs/2512.21129
- [V] Heins et al. (2025) AXIOM. https://arxiv.org/abs/2505.24784
- [V] Heins et al. (2022) pymdp (term search only). https://arxiv.org/abs/2201.03904
- [V] Hobson and Friston (2012) Waking and dreaming consciousness. https://pmc.ncbi.nlm.nih.gov/articles/PMC3389346/ (DOI https://doi.org/10.1016/j.neubiorev.2012.03.003 was logged as not opened in b20; a12 records the PMC copy as opened, but the critique lists it as unopened, so treat it as [M]-grade)
- [M] Tononi and Cirelli (2006) Sleep function and synaptic homeostasis. https://doi.org/10.1016/j.smrv.2005.05.002
- [V] Niethard, Burgalossi, Born (2017) Plasticity during sleep (review of de Vivo 2017 and Diering 2017; those Science papers are [M] through this review). https://www.frontiersin.org/journals/neural-circuits/articles/10.3389/fncir.2017.00065/full

**Network pruning**
- [V] Markovic, Friston, Kiebel (2023) Bayesian sparsification for deep neural networks with BMR. https://arxiv.org/abs/2309.12095
- [V] Wright, Igel, Selvan (2024) BMRS. https://arxiv.org/abs/2406.01345
- [V] Beckers, van Erp, Zhao, Kondrashov, de Vries (2023) Principled pruning of Bayesian neural networks. https://arxiv.org/abs/2210.09134 (abstract, intro, algorithm only)
- [V] Dhahri, Immer, Charpentier, Gunnemann, Fortuin (2024) Shaving weights with Occam's razor. https://arxiv.org/abs/2402.15978
- [V] Kausik (2025) Occam Gradient Descent. https://arxiv.org/abs/2405.20194
- [V] Frankle and Carbin (2019) Lottery ticket hypothesis. https://arxiv.org/abs/1803.03635
- [V] Frantar and Alistarh (2023) SparseGPT. https://arxiv.org/abs/2301.00774
- [V] Sun et al. (2024) Wanda. https://arxiv.org/abs/2306.11695
- [M] Hoefler et al. (2021) Sparsity in deep learning. https://arxiv.org/abs/2102.00554
- [M] Blalock et al. (2020) What is the state of neural network pruning? https://arxiv.org/abs/2003.03033

**LLM agents, memory and information gain**
- [V] Jiang et al. (2026) MemCon. https://arxiv.org/abs/2607.13591
- [V] Gu et al. (2026) FSFM. https://arxiv.org/abs/2604.20300
- [V] Zhang et al. (2026) Useful memories become faulty when continuously updated. https://arxiv.org/abs/2605.12978
- [V] Zhu et al. (2026) STRATA. https://arxiv.org/abs/2610.19386
- [V] Song et al. (2026) Hippo. https://arxiv.org/abs/2610.24453
- [V] Jayaram et al. (2026) How much should an agent remember? https://arxiv.org/abs/2611.26361
- [V] Yin et al. (2026) From reflection to co-evolution (Anchor). https://arxiv.org/abs/2611.10382
- [V] Kwon (2026) Manufactured confidence. https://arxiv.org/abs/2606.29279
- [V] Aggarwal et al. (2023) Adaptive-Consistency. https://arxiv.org/abs/2305.11860
- [V] Kim et al. (2026) BED-LLM. https://arxiv.org/abs/2508.21184
- [V] Dutta (2026) Active inference as context acquisition. https://arxiv.org/abs/2608.19202 (not re-checked by the critique)
- [V] Chen et al. (2026) Real computation or merely naming? https://arxiv.org/abs/2610.41604 (not re-checked by the critique)
- [V] Bogdan (2026) Free energy heuristics. https://arxiv.org/abs/2606.15877
- [V] Prakki (2024) Active inference for self-organizing multi-LLM systems. https://arxiv.org/abs/2412.10425
- [V] Duraisamy (2025) Active inference AI systems for scientific discovery. https://arxiv.org/abs/2506.21329
- [V] Kulveit et al. (2023) Predictive minds. https://arxiv.org/abs/2311.10215
- [M] AIMAPP and cognitive-map agents. https://arxiv.org/abs/2510.09574 (with 2411.08447, 2408.05982)
- [M] Branching time active inference. https://arxiv.org/abs/2111.11276
- [V] arXiv listing for "Bayesian model reduction" (11 results, incl. name collision 2611.27794). https://arxiv.org/search/?query=%22Bayesian+model+reduction%22&searchtype=all
- [M] Search log for outside replications of the insight sim (absence claim, d16). https://arxiv.org/abs/2512.21129

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 9 established claims: 5 confirmed as written, 4 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **B03.06-K01** (now single-source: the sources are not independent). Content is correct (closed-form BMR from full posterior; prune when complexity saved exceeds accuracy lost), but every source is the Friston group (Friston/Parr/Zeidman 2018 listed four times, Friston & Penny 2011, Smith...Friston 2020), so there is one lab, not independent confirmation.
- **B03.06-K05** (now single-source: the sources are not independent). Numbers check out (MNIST 65,448 of 2,336,768 pruned, 96.12 to 96.14 percent; AXIOM 10 games, 10,000 steps, BMR every 500 frames), but all sources come from the Friston/VERSES group (Smith, Friston, Da Costa, Heins, Friston 2024), so the cross-task claim rests on one lab.
- **B03.06-K09** (reworded: the sources support less). Numbers are right, but costs little holds for OPT-175B (8.35 to 8.21) and OPT-66B (9.34 to 9.32) while LLaMA-65B rises from 3.56 to 4.57 (about 28% higher perplexity); magnitude pruning collapses on OPT but gives 5.90 on LLaMA-65B. Corrected claim: One-shot post-training pruning to 50% unstructured sparsity costs little perplexity on the largest OPT models (OPT-175B WikiText2 8.35 dense vs 8.21 SparseGPT; OPT-66B 9.34 vs 9.32) but more on LLaMA-65B (3.56 dense vs 4.57 for both SparseGPT and Wanda) and on small models (OPT-125M 27.66 vs 36.85); magnitude pruning collapses on OPT-175B (4.3e4) but is milder on LLaMA-65B (5.90).
- **B03.06-K21** (number corrected). Zhang et al. report GPT-5.4 on the 19-problem slice falling to 52.6% (10/19) by round 10; the abstract's 54% is a failure rate (intro says fails on 46%), so 'fell to 54%' matches no consistent reading. Corrected claim: Rewriting and merging an LLM agent's memory is lossy and can harm: consolidated memory first helps then degrades, below no memory in some cases (GPT-5.4 on a 19-problem ARC-AGI slice solved at 100% without memory fell to about 53% accuracy, 52.6% by round 10, with consolidation from ground truth; the paper's text is inconsistent, giving 54% and 46% as failure rates). Raw-episode storage is competitive, and agent-gated consolidation beats forced consolidation.
