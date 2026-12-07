# Link to variational methods: deep document

Scope: the identity "negative variational free energy = evidence lower bound (ELBO)", where it came from, what it buys and what it does not, and every measured result we found on LLMs or AI agents that uses it. Evidence ids (a01 to d20) point to evidence_a-d.jsonl in this folder; claim ids (K01 to K25) to claims.jsonl (full id B03.08-Kxx). Related subfields researched in parallel, not covered here: structure learning and model reduction, precision weighting and attention, philosophy and interoception.

## 1. What it is

Take a model with hidden causes z and data x. The true posterior p(z|x) is usually intractable. Pick a simpler distribution q(z) and fit it to be close to the posterior.

The identity (a07, a08, a10):

- log p(x) = ELBO(q) + KL(q(z) || p(z|x))
- ELBO(q) = E_q[log p(x,z)] - E_q[log q(z)] = E_q[log p(x|z)] - KL(q(z) || p(z))
- Variational free energy F = -ELBO. F is an upper bound on surprise, -log p(x).

KL is never negative, so the ELBO is a lower bound on log evidence. Raising it does two things at once: it improves the fit to data, and it pulls q toward the true posterior. The second form reads "accuracy minus complexity": reconstruct the data, pay for leaving the prior.

This is a mathematical identity, not an empirical claim (K01, established, five sources). Physics calls it free energy, statistics the ELBO, coding theory description length. Active inference uses F; the VAE literature uses its negative.

What follows from it and what does not:

- Perception can be framed as optimising q (inference) and learning as optimising model parameters (a11, a09).
- A Gaussian, factorised q gives predictive coding (K06).
- A higher ELBO does not mean a useful latent (K04).
- Expected free energy (planning) is not free energy "in the future" (K08).
- No prompt scaffold benefits automatically. The measured value sits in four derived practices: sample several latent rationales, weight them by something that touches the answer, spend inference compute per instance, and pick probes by information gain. Each is examined below.

## 2. History and theories in depth

**1993, description length.** Hinton and van Camp (a01, a02) treat weights as a noisy Gaussian posterior and train by minimum description length: data misfit plus KL from weight posterior to prior. Bits-back argument: send weights sampled from q, then recover the random bits used to sample them. Net cost equals F. So the KL term is partly refunded, not a pure penalty. Task: peptide effectiveness, 128 inputs, 105 training and 420 test cases, 4 hidden units, 521 weights, 5-Gaussian adaptive prior. In a preliminary few-data task the noisy-weight cost gave relative error 0.286 vs 0.967 for noise-free weights with no information penalty and 0.317 for the best simple weight decay (b02).

**1995, Helmholtz machine and wake-sleep.** Dayan, Hinton, Neal, Zemel (a05) learn bottom-up recognition weights and top-down generative weights together; the recognition net is q. Eq. 5 splits log probability into the bound plus a non-negative KL. Hinton, Dayan, Frey, Neal (a03, a04, a28): wake phase updates the generative net on recognition samples; sleep phase updates the recognition net on dreamed samples. Sleep minimises the KL in the reverse order, so it is an approximation, and the authors say so. Numbers: toy problem final KL term 0.08 bits vs 0.10 bits divergence from real data; handwritten digits (CEDAR, 8x8 binary, 700 per digit, ten 64-16-16-4 nets, 500 sweeps) 4.8 percent test error vs 6.7 percent for nearest neighbour; code length 59.0 bits with pixel base rates only, 33.8 bits with the ten nets (including 3.3 bits to name the model).

**1998, EM as free energy.** Neal and Hinton: EM is coordinate ascent on F(q, theta); the E-step sets q to the posterior, the M-step raises theta. We could not read the PDF (a16, snippet only); the claim comes from opened papers that cite it.

**1999 to 2017, VI as a field.** Blei, Kucukelbir, McAuliffe (a08, a24, a26): mean-field VI usually underestimates posterior variance; CAVI finds only a local optimum (ten random starts on a Gaussian mixture reached ten different final ELBOs). Example scale: 30 clusters, 10,000 train and 10,000 test images, 576-dim histograms; CAVI fit in under a minute, far faster than MCMC.

**2013, the VAE.** Kingma and Welling (a06, a07, b03, c01) reparameterise z = g(eps, x), so the bound trains by ordinary backprop. MNIST (500 hidden units) and Frey Face (200), minibatch 100, one sample per datapoint, Adagrad. It beat wake-sleep on the bound and on estimated marginal likelihood; MCEM could not run on the full set (exact values only in plots). Latent sizes 3 to 200 showed no overfitting rise, a hint of the later collapse concern (a25).

**2016 to 2019, the ELBO is under-specified.**

- Bowman et al. (b06): the first text VAE collapses to a plain RNN language model unless KL is annealed and words dropped (75 percent word dropout in the large run, about 80M sentences).
- Alemi et al. (b04): equal-ELBO models can ignore the latent or copy the input. Toy data with true I(x;z)=0.5 nats: ELBO-trained VAE rate 0.0002 nats, target-rate model 0.4999. MNIST: 209 runs, 12 architectures, best ELBO 80.2 nats at rate 0.
- Lucas et al. (b05): collapse is mostly model and data (local optima), not the KL term. KL annealing cut collapse early, then the model fell back.
- They disagree on cause (K05, contested) but agree on practice: measure whether the latent is used.

**2016 to 2018, tighter bounds and amortisation.** IWAE (d05): k=50 gives MNIST test NLL 84.78 vs 86.76 for the VAE (one layer); two layers 82.90 vs 85.33. Rainforth et al. (d04): tighter bounds can lower the inference-gradient signal-to-noise ratio as O(1/sqrt(K)) while helping the generative net as O(sqrt(K)). Cremer et al. (d06): the inference gap splits into approximation and amortisation gaps; amortisation (one pass for every input) is larger on harder data (Fashion-MNIST, 3-bit CIFAR; table numbers scrambled, only text claims used).

**2017 to 2021, the active inference lineage.** Buckley et al. (a09): Gaussian recognition density, precision-weighted prediction errors. Millidge, Tschantz, Buckley (a11): predictive coding is VI with factorised Gaussian posterior; updates converge to autodiff gradients (up to learning rate 0.5; CNNs on SVHN, CIFAR10, CIFAR100; RNN/LSTM). Levine (a14, b25, c03): max-entropy RL is exact inference with deterministic dynamics, variational with stochastic. Millidge et al. (a13, a24, b07): active inference and control-as-inference are both variational but encode goals differently (a biased prior over observations vs an optimality variable). Da Costa et al. (b15): standard active inference is Bellman-optimal only at horizon 1; Friston et al. (b16): the recursive "sophisticated" version is a deep tree search.

**2020 to 2024, expected free energy.** Millidge et al. (a15, b08, c07): the natural future extension of F discourages exploration; the epistemic term comes from the right EFE definition. Champion et al. (b09): the four common EFE formulas cannot all be derived from one root; a justified root (risk over observations plus ambiguity) gives 2 of 4, an unjustified root 4 of 4.

**2022 to 2026, the LLM turn.** Chain of thought is treated as a latent variable and the marginal likelihood of the correct answer is maximised (TRICE, GFlowNet fine-tuning, LaTRO, variational reasoning, latent thought models); see section 6. Critiques of the free energy principle itself (b17, d20) are formal; no empirical artificial-agent test exists.

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Negative free energy equals ELBO | log p(x) = ELBO + KL(q\|\|posterior) | a05, a07, a08, a10, c06 | established (K01) |
| Wake-sleep digit recognition | 4.8% error vs 6.7% nearest neighbour; 33.8 vs 59.0 bits | a04 | established, toy scale |
| VAE beats wake-sleep and MCEM on bound | MNIST, Frey Face; values in plots only | a06, b03 | single-source (K03) |
| ELBO does not guarantee a used latent | rate 0.0002 vs 0.4999 nats (true 0.5); MNIST 209 runs, best ELBO 80.2 nats at R=0 | b04 | established (K04) |
| Posterior collapse cause | Bowman: annealing + 75% word dropout; Lucas: model and data, not KL | b05, b06 | contested (K05) |
| Predictive coding approximates backprop | converges to autodiff gradients, lr up to 0.5 | a11 | established (K06) |
| AIF and control-as-inference both variational | differ in value encoding, action-divergence term | a13, b07, c02, a14 | established (K07) |
| EFE is not future free energy | differ by epistemic entropy term; 2 of 4 formulas from justified root | a15, b08, b09 | established (K08) |
| Deep AIF fragile under independent rebuild | dSprites: only DQN and reward-only CHMM solved (epsilon-greedy); none with softmax | b10 | contested (K09) |
| Original deep AIF claims | CartPole mean 500 (20 runs x 15,000 episodes, bimodal); 10x sample efficiency vs DDPG, agent stopped at 100 epochs vs 1500, 5 seeds | a12, a27, b11 | contested (K09) |
| AIF Bellman-optimal only at horizon 1 | theorem | b15, b16 | established (K10) |
| TRICE on BBH (PaLM 2-M, prompt tuning) | STaR 62.0, rejection sampling 64.6, TRICE 67.8, with control variate 72.8; valid rationales 98.7% vs 91.6% | a18, a22, b19, c10 | established for trained models (K11); re-checked |
| Control variate | +5.0 BBH (67.8 to 72.8); +3.3 human start (73.4 to 76.7); GSM8K 72.8 to 74.7 | a22 | single-source |
| Variational reasoning (Qwen3-Base, Bespoke-Stratos-17k) | 4B math avg 21.38 to 55.72; MATH500 45.30 to 88.30; AIME24 4.79 to 31.67; other-domain 18.26 to 46.12; 8B 33.30 to 62.77 | a20, b20, c12 | contested by base-model dependence (K11, K22) |
| LaTRO | GSM8K Mistral-7B 47.8 to 67.3 greedy; Phi-3.5 74.0 to 90.5 with SC (text only); ARC-Challenge +1 greedy, +2.4 with SC | c13 | task-dependent (K12) |
| GFlowNet posterior sampling (GPT-J 6B) | arithmetic 3/4/5 operands: 95.2/75.4/40.7 vs SFT 72.1/19.6/12.8 vs PPO 30.6/13.7/5.6; n-shot CoT 10.2 to 35.5 (3 ops), 3.2 to 10.5 (5 ops) | a19, a23, c22 | single-source (K14) |
| GFlowNet on SUBJ (corrected rows) | 10/20/50 labels: GFlowNet 71.4/81.1/87.7; supervised 64.3/69.1/89.7; few-shot 61.3/61.8/65.8 | b18 (right), c09 (mislabelled) | SFT wins at 50 labels |
| STaR ignores hardest items | STaR weights by p(y\|x); binary reward weight proportional to accuracy | c11, c23, c24 | established (K13) |
| BoLT latent thoughts (TinyLlama 1.1B, FineMath) | MATH 25.4 vs 5.74 raw vs 19.4 paraphrase | c14 | single-source |
| Latent thought models | LTM-Medium 10.95 vs GPT-2-Large 11.5 ppl at 6.7% of parameters; LTM-Large 3.05 val ppl (76M params, 3B tokens) | b21, c15, c25 | single-source, self-reported (K15) |
| ICL as latent inference | works on synthetic GINC; fails in 3 controls | b23, c16, c26 | single-source (K16) |
| Likelihood weighting adds nothing to SC | PaLM-540B vote 74.4 vs normalised weighted 74.1; unnormalised 59.9 | d01 | single-source (K18) |
| Particle filter + PRM beats SC, BoN at equal generations | Llama-3.1-8B FinanceBench 67.33/68.00/70.33; NumGLUE 80.47/80.92/84.22; Qwen2.5-Math-7B 87.7% MATH500 vs o1-preview 87.0 | d02 | single-source (K19) |
| Diminishing returns on K | MATH Llama-3-8B coverage 82.9% to 98.44% (100 to 10,000 samples), vote or RM 40.50 to 41.41; IWAE k=50 about 2 nats; inference SNR O(1/sqrt(K)) | d03, d04, d05 | established (K20) |
| KL-regularised RL loses diversity | RLHF KL 0.05 lowers diversity; Minerva 32B base beats RL by about 9% at k=128; KL 0.001 lowers pass@128; KL sweep 0 to 0.1 keeps entropy, no gain; KL-Cov 52.2 vs GRPO 45.8 (Qwen2.5-32B, 7 benchmarks) | d07-d10 | established (K21) |
| Gains depend on base model | random reward +21.4 MATH-500 on Qwen2.5-Math-7B (truth +29.1), none on Llama3, OLMo2; Qwen2.5 completes 54.60% of truncated problems vs 3.8% Llama | d12, d13 | contested (K22) |
| CoT only sometimes a faithful latent | answer changes under 10% (ARC, OpenBookQA), over 60% (AQuA); 13B changes answer more than 175B on 7 of 8 tasks; bias costs up to 36% unmentioned; reasoning-model faithfulness 25% (Claude 3.7 Sonnet), 39% (R1) | d14-d16 | established (K23) |
| Information-gain selection beats reward-only | UoT matched tokens: 20Q 54.4 vs 40.9 (9.2k vs 9.3k); medical 92.5 vs 86.7; troubleshooting 66.0 vs 63.7; CoT-SC k=33 32.6/37.6/42.5; humans about 39 to 48 per arm | d17-d19 | established (K24) |
| Reverse vs forward KL | Pythia-2.8B entropy 12.25 vs 13.01; distinct-2 0.151 vs 0.210; reverse KL most accurate | d11 | single-source (K25) |
| FEP formal critique | Markov blanket and solenoidal flow hold only in narrow linear regimes; original lemma wrong by counterexample | b17, d20 | single-source (K17) |
| LLM active inference controller | 3 state factors, 7 observation modalities, 33 prompt states; plots only, no accuracy, no baseline | b22, c18 | weakest item |

## 4. Mechanisms and models

**4.1 ELBO as code.** Sample z_1..z_K from q(z|x). ELBO estimate = mean over k of [log p(x, z_k) - log q(z_k|x)]. Reparameterise for gradients (z = mu + sigma * eps). A Gaussian q against a Gaussian prior has a closed-form KL. Log reconstruction and KL separately: KL near zero with good reconstruction means the latent is ignored (a25, b04, b06).

**4.2 Importance-weighted bound.** log (1/K) sum_k w_k, w_k = p(x,z_k)/q(z_k|x). K=1 is the ELBO. Larger K tightens it, but inference-gradient SNR falls as O(1/sqrt(K)) at one outer sample (d04); PIWAE, MIWAE, CIWAE fix this. The K-trace bound of Zhou 2025 (a21) is the same device: L_ELBO = log P(correct|x) minus KL(q(z|x,y) || P(z|x,correct)); K=1 is the plain ELBO.

**4.3 Wake-sleep.** Wake: sample z from the recognition net on real x; train the generative net on (z, x). Sleep: sample (z, x) from the generative net; train the recognition net to recover z. Flaw: the recognition net minimises KL(p||q), not KL(q||p) (a28). Mean-field q underestimates variance (b24).

**4.4 Rationale as latent (training).** p(y, z | x) = p(z|x) p(y|x,z), z = chain of thought. Maximise log sum_z p(z|x) p(y|x,z).

- STaR (c11): sample z, keep those with correct y, fine-tune, repeat. Approximate EM, hard biased E-step, weights by p(y|x), so the hardest items are under-weighted (c24).
- TRICE (a18, a22): MCMC-EM with a control variate from the proposed rationales; gradient variance goes toward zero as the model improves; rationales resampled each iteration.
- GFlowNet fine-tuning (a19, b18): train the LLM to sample z in proportion to p(z) p(y|x,z). Distribution matching, so diverse; test uses a majority vote over 10 sampled rationales.
- LaTRO (c13): the model scores its own rationales; no external reward model.
- Variational reasoning (a20, a21): forward-KL training of q, multi-trace bound. Binary-reward RL (GRPO) has a weight proportional to current accuracy, which starves hard questions (c23).

**4.5 Latent thought models (b21).** Per-sequence latent thought vectors z. Fast inner loop of VI on z per sequence; slow outer loop learns the decoder. Extra scaling axes: inference steps and latent count (c25). This is per-instance refinement that closes the amortisation gap (d06).

**4.6 Training-free marginalisation.** Sample N rationales, take the answer with most votes. This is a Monte Carlo estimate of sum_z p(z|x) 1[answer(z)=y] (d01). Likelihood weights do not beat a plain vote because path probabilities are nearly equal; unnormalised weighting is worse (59.9 vs 74.4). Resampling partial rationales with a process reward model is a particle filter (d02), a sequential version of the same idea, but it needs a trained scorer.

**4.7 EFE and information gain.** EFE = risk over observations plus ambiguity (b09). Practical split: extrinsic value plus epistemic value (expected information gain about hidden state). The measured implementation in LLM agents: for each candidate question, simulate each possible answer, update the posterior over a hypothesis set, score by expected entropy drop (UoT d17; Handa d18; Piriyakulkij d19 samples 8 candidate questions and scores each; entropy reduction equals expected model change).

**4.8 Planning depth.** Horizon-1 EFE is Bellman-optimal; deeper needs recursion over action and consequence beliefs (b15, b16). Cost grows with the tree.

**4.9 KL leash.** KL-regularised RLHF: maximise E[reward] minus beta KL(policy || reference). Reverse KL is mode-seeking, forward KL mass-covering (d11). The penalty acts like early stopping on overoptimisation (d08). Reference-KL alone does not preserve exploration (d10).

## 5. What holds up

**Holds, several sources.**

- The identity and its lineage (K01, K02, K06, K07).
- The ELBO alone is not enough; measure latent use (K04).
- EFE needs an information-gain term; the naive future free energy does not explore (K08).
- Training on correct-answer rationales (STaR, TRICE, variational reasoning) raises accuracy on the authors' models; TRICE beats STaR by 5.8 to 10.8 on BBH (critique re-opened and confirmed).
- Diminishing returns on K (K20); a KL leash costs diversity (K21).
- Information-gain question selection beats self-evaluation at matched tokens (K24, three groups).
- CoT faithfulness is task and size dependent (K23).

**Fails or is fragile.**

- Deep active inference: the independent rebuild (b10) found only DQN and a reward-only variant solved dSprites under epsilon-greedy, none under softmax. The original comparison stopped the agent at 100 epochs against DDPG at 1500, with 5 seeds (b11). Millidge's CartPole runs are bimodal (a27).
- Active inference vs RL (c08) is the original authors' own comparison, not independent.
- Variational-reasoning gains depend on base model and may reflect contamination (d12, d13). No independent replication of TRICE, LaTRO or Zhou 2025 on AIME or GPQA was found.
- Gains are task-dependent: LaTRO on ARC-Challenge +1 greedy and +2.4 with SC; GFlowNet loses to SFT at 50 labels on SUBJ (87.7 vs 89.7). The collected row c09 was mislabelled; b18 is right.
- Likelihood weighting of rationales adds nothing over voting (d01).
- The FEP's Markov-blanket claims have formal critiques (b17, d20) and no artificial-agent test.

**Moderators.** Base model family; task type (arithmetic and BBH benefit, multiple-choice science barely); whether the answer depends on the rationale (K23); whether a verifier or PRM exists (d02); K (coverage keeps rising, selection does not, d03); hard items (STaR-like objectives starve them, c23, c24).

**Worked.** Control variate (a22); resampling each iteration (c24); multi-trace IWAE-style bound (a20); particle filtering with a trained PRM (d02); expected-information-gain selection (d17 to d19); KL-Cov and Clip-Cov entropy control (d10: 45.8 to 52.2 on Qwen2.5-32B); KL annealing plus word dropout in text VAEs (b06).

**Did not work.** Likelihood weighting (d01); reference-KL for exploration (d10); KL penalty for overoptimisation beyond early stopping (d08); PPO on arithmetic with a poorly calibrated reward (c22: 30.6 / 5.6); an active-inference controller over an LLM with no baseline (b22).

## 6. Language models

All results below are on trained models unless marked. None is a scaffold test at equal tokens against a plain baseline except where stated, and baselines differ between papers, so cross-paper sizes are not comparable (critique).

**Training with a latent-rationale objective.**

- TRICE (PaLM 2-M, prompt tuning, BBH 27 tasks, 150 train and 100 test each): STaR 62.0, rejection sampling 64.6, TRICE 67.8, with control variate 72.8; direct prompt tuning 70.4; human-start 73.4 to 76.7; GSM8K 72.8 to 74.7 (a18, a22, b19).
- Variational reasoning (Qwen3-4B/8B-Base): math average 21.38 to 55.72 and 33.30 to 62.77; other-domain 18.26 to 46.12 and 27.45 to 54.69; MATH500 45.30 to 88.30; AIME24 4.79 to 31.67 (a20, b20).
- LaTRO: GSM8K Mistral-7B 47.8 to 67.3; averages +12.5, +13.1, +9.6, +13.2 across models; ARC +1 / +2.4 (c13).
- GFlowNet (GPT-J 6B): out-of-distribution 5-operand arithmetic 40.7 vs 12.8 SFT vs 5.6 PPO (a19, c22).
- BoLT: 1.1B model MATH 25.4 vs 5.74 raw vs 19.4 paraphrased (c14).
- LTM: 10.95 vs 11.5 perplexity, one group (b21).
- What changed the gain: the control variate (+5.0), base family (d12, d13), task type (K12), human-rationale start (smaller control-variate gain, +3.3).

**Training-free marginalisation and search.**

- Self-consistency is the scaffold analogue. Likelihood weights gave 74.1 vs 74.4 for vote on PaLM-540B (d01).
- Particle filter with a trained PRM at equal generation budget: +2.3 to +3.3 over SC on FinanceBench, +3.7 on NumGLUE (Llama-3.1-8B); Qwen2.5-Math-7B 87.7 percent on MATH500 at budget 32. It counts generations, not tokens (d02).
- Large Language Monkeys (d03): coverage rises log-linearly; vote or reward selection nearly flat (40.50 to 41.41 against 82.9 to 98.44 coverage); SWE-bench Lite 15.9 percent at 1 sample to 56 percent at 250.
- No equal-token test of agreement-weighted rationales without a verifier exists. This is the nearest test to our agent and is open.

**RL with a KL term.**

- RLHF at KL 0.05: lower diversity per input and across inputs; better out of distribution than SFT (d07).
- RLVR: pass@1 up (26.1 to 42.5 in one run), pass@256 down; base beats RL at large k (Minerva 32B about 9 percent at k=128); sampling-efficiency gap above 40 points across PPO, GRPO, Reinforce++, RLOO, ReMax, DAPO (d09).
- Entropy: 73 percent of entropy loss and 76 percent of gain in the first 200 of 2400 steps; KL-Cov 52.2 vs GRPO 45.8 (d10).
- DPO divergence: reverse KL most accurate and least diverse; forward KL most diverse (d11).

**Is the CoT a faithful latent?**

- Under CoT corruption the answer changes under 10 percent on ARC and OpenBookQA, over 60 percent on AQuA (175B); 13B changes more than 175B on 7 of 8 tasks (d14).
- Bias features cut accuracy up to 36 percent and are not mentioned (d15). Reasoning models verbalise used hints in a minority of cases; outcome RL plateaus at 28 percent (MMLU) and 20 percent (GPQA); reward hacks used on over 99 percent of prompts but verbalised under 2 percent in 5 of 6 environments (d16).
- So the latent in LLM variational methods is real only when the answer depends on it.

**Information gain and active inference agents.**

- UoT (d17): 38.1 percent average success-rate gain over direct prompting; at matched tokens 54.4 vs 40.9 (20 Questions); replacing its uncertainty reward by self-evaluation costs about 5.9 percent.
- Bayesian preference elicitation (d18): about 39 to 48 users per condition, six conditions; OPEN beat LM-only pairwise questions and BOED-only (figures only).
- Active preference inference (d19): 8 sampled questions scored by entropy reduction; beats vanilla and ReAct baselines after four questions on binary reward.
- Active inference controller (b22, c18): no accuracy, no baseline. Not usable as evidence.

**In-context learning.** Xie 2022 explains it as latent concept inference on synthetic GINC data, with three failure controls. Wang 2024 (c17) reports a 12.5 percent relative gain from demonstration selection under a latent-variable view. Extension to real LLMs is by analogy.

## 7. What our agent should take

Status: [E] established, [S] single-source, [C] contested. Schema parts as in SCHEMA.md.

### Add now

1. **Select by agreement vote in code, without likelihood weights.** G5, G4, S7. [E for vote and the weighting null is single-source, d01]. Ids: d01, K18, K11. Agreement is a hint, not proof (G4).
2. **Cap K where selection stops improving; put extra budget into a verifier or difficulty-based allocation.** G12, G7. [E] d03, d04, d05, K20.
3. **Measure whether the answer depends on the stated rationale before weighting or trusting it.** G10. Early-answering and corruption test per task type. [E] d14, d15, d16, K23.
4. **Choose the next probe or question by expected information gain over an explicit hypothesis set, not by self-evaluation.** S3/S6 selection, computed in code (G5). [E, three groups, one at matched tokens] d17, d18, d19, K24. Needs a finite hypothesis set the code can enumerate; confirm on our bench (U3) before it becomes default for new item types.
5. **Do not rely on a KL leash or similar regulariser to keep exploration; keep multi-sample inference and judge by pass@k at large k.** G11, G12. [E] d07, d09, d10, K21.
6. **Treat latent-reasoning gains as base-model dependent; require two model families and a leakage-free set before trusting a win.** G7. [C] d12, d13, K22. (An evidence rule for us, not a feature.)
7. **A stated latent step (plan, hypothesis) stays only if ablating it at equal tokens changes the answer.** G7, G10. [E] b04, b05, b06, K04.
8. **Do not credit active inference or EFE for gains; it is a reading, not a mechanism.** [E] b10, a27, b11, c05, K09. Do not build on LLM plus active-inference controllers without a baseline (b22, K17).
9. **Allocate samples by difficulty.** G12 already says this. Training evidence (c23, c24, K13) supports the principle only; the specific rule goes to Test first.

### Test first

- T1. Agreement- or self-score-weighted rationale vote vs plain vote at equal tokens (K18, K19). [S] d01, d02. G5, S7.
- T2. Particle-filter resampling of partial steps with code checks vs plain vote. [S] d02. S3, S4, S7.
- T3. Iterative refinement of a latent plan against failing output vs the same tokens in more samples (K15, K25). [S] b21, c14, d06. O3, O6, S6.
- T4. Extra samples on hard items vs uniform (K13). G12.
- T5. Information-gain probe selection on our own item types (K24). S3, S6.
- T6. Goal-as-preferred-outcome vs goal-as-reward phrasing (K07). [E formally, no LLM test] S1, O8.
- T7. One-step vs depth 2 to 3 lookahead (K10). S6.
- T8. Early-answering gate to choose short vs long reasoning per task type (K23). S0, G11.
- T9. Stratified restatement sampling vs plain temperature sampling for coverage at large k (K21, K25). S3, G4.

## 8. Concrete tests on our bench

Both arms at equal total tokens, setup counted (G7). Report per item type and per model family (two families minimum, K22). Also log agreement rate and the share of items where all samples agree and are wrong (G4).

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 | BBH-style reasoning, GSM8K, brainteaser | A: N-sample majority vote. B: same samples, weighted by agreement cluster or self-score | accuracy at equal tokens | none (K18); a gain would be a surprise. Cheap run |
| T2 | ARC items with code verifier, math with unit checks | A: N full samples + vote. B: particle filter on partial steps scored by code checks | accuracy; share of budget on dead branches | +2 to +4 where partial progress is checkable (d02), none where not |
| T3 | hard ARC and math | A: k samples. B: one plan refined 2 to 3 rounds against failing output (G2) | solve rate; tokens to solve | B better on hard items only; equal or worse on easy (G11) |
| T4 | mixed-difficulty set | A: uniform samples. B: cheap first pass, extra samples where agreement is low or checks fail | accuracy at equal tokens | +1 to +3 (G12 reports over 4x efficiency from difficulty allocation) |
| T5 | brainteaser and 20-questions-like probing, ARC "which probe next" | A: model picks probe. B: code enumerates 5 to 8 hypotheses, scores each candidate probe by expected entropy drop | questions to solve; accuracy at matched tokens | about +5 to +14 points where hypotheses are enumerable (UoT 54.4 vs 40.9; reward swap about 5.9), none otherwise |
| T6 | brainteaser reframing items | A: goal as reward. B: goal as preferred outcome, ask which hypotheses predict it | accuracy | null expected (formal difference only); one run |
| T7 | planning-like items | A: one-step best-first. B: depth 2 to 3 | accuracy, tokens | B better only if tokens suffice |
| T8 | mixed tasks | A: always full CoT. B: early-answering test on 20 calibration items per type; if answer unchanged in over 90 percent, use short answers and more samples | accuracy at equal tokens | B gains on multiple-choice types where CoT is ignored (K23: under 10 percent change) |
| T9 | any, pass@k up to 64 | A: temperature samples. B: stratified across problem restatements or operators | pass@64, distinct answers | coverage up; selection may stay flat (d03) |

## 9. What does not transfer, and why

- **Training objectives (TRICE, LaTRO, GFlowNet, variational reasoning, LTM).** They change weights; our agent does not train. Numbers like 72.8, 55.72, 67.3 are not predictions for our bench. Only the design ideas carry: several rationales, weight by answer, spend per instance.
- **Bits-back and description length.** Nothing to compress. A lens only; no measured scaffold use.
- **The ELBO value.** We have no tractable p(x,z). Counterparts are sample agreement and checks.
- **Deep active inference results.** Fragile under independent rebuild (b10); small control tasks.
- **EFE as a mechanism.** Useful only through its information-gain term, which we can use without the name (K08, K24).
- **Predictive coding as VI (K06).** Concerns neural weight updates; no prompt analogue.
- **Markov blanket and FEP claims.** Formal critiques only; no test possible on our bench (K17).
- **Xie 2022 ICL as Bayesian inference.** Synthetic data only; analogy.
- **LTM perplexity gains.** One group, different data budgets.
- **KL leash to a reference model.** An RLHF concept; we do not tune. It matters only as a reason base models have limited diversity, which we cannot change.

## 10. Open questions

1. Does agreement-weighted rationale sampling without a verifier beat plain self-consistency at equal tokens? No study found.
2. Do TRICE, LaTRO or variational reasoning replicate independently on AIME, GPQA and non-Qwen bases?
3. Does variational self-training collapse diversity (pass@k at large k)? Tested for RL and DPO, not for TRICE or LaTRO.
4. Does iterative latent refinement beat a single pass at equal compute in independent LLM work? Only VAE evidence (Cremer 2018).
5. What do K-trace bounds cost in tokens and buy as K grows?
6. Does the Markov-blanket reading of the free energy principle matter for any artificial agent?
7. Do frontier reasoning models' hidden traces serve as faithful latents (d16 says often not)?
8. Does the information-gain advantage hold with open-ended hypothesis sets?
9. Not opened: Neal and Hinton 1998, the Wikipedia article, and the Helmholtz machine book summary. The claims they support are confirmed elsewhere.

## 11. Sources

[V] opened and read in this series, [M] snippet only or not opened.

- [V] Hinton and van Camp (1993) Keeping neural networks simple. https://www.cs.toronto.edu/~hinton/absps/colt93.pdf (a01, a02, b02)
- [V] Hinton, Dayan, Frey, Neal (1995) The wake-sleep algorithm. https://www.gatsby.ucl.ac.uk/~dayan/papers/hdfn95.pdf and https://www.cs.toronto.edu/~hinton/absps/ws.pdf (a03, a04, a28, b01)
- [V] Dayan, Hinton, Neal, Zemel (1995) The Helmholtz machine. https://www.cs.toronto.edu/~hinton/absps/helmholtz.pdf (a05)
- [M] Neal and Hinton (1998) A view of the EM algorithm. https://www.cs.toronto.edu/~radford/ftp/emk.pdf (a16)
- [M] Wikipedia, Free energy principle / Active inference. https://en.wikipedia.org/wiki/Free_energy_principle (a17)
- [M] Helmholtz machine book summary (c19; no url)
- [V] Kingma and Welling (2013) Auto-Encoding Variational Bayes. https://arxiv.org/abs/1312.6114 (a06, a07, a25, b03, c01)
- [V] Blei, Kucukelbir, McAuliffe (2017) Variational Inference: a review. https://arxiv.org/abs/1601.00670 (a08, a26, b24)
- [V] Buckley, Kim, McGregor, Seth (2017) The free energy principle for action and perception. https://arxiv.org/abs/1705.09156 (a09)
- [V] Sajid, Ball, Parr, Friston (2021) Active inference: demystified and compared. https://arxiv.org/abs/1909.10863 (a10, b14, c08)
- [V] Millidge, Tschantz, Buckley (2020/21) Predictive coding approximates backprop. https://arxiv.org/abs/2006.04182 (a11)
- [V] Millidge (2019) Deep active inference as variational policy gradients. https://arxiv.org/abs/1907.03876 (a12, a27, b12, c04, c20)
- [V] Millidge, Tschantz, Seth, Buckley (2020) Active inference and control as inference. https://arxiv.org/abs/2006.12964 (a13, a24, b07, c02)
- [V] Levine (2018) RL and control as probabilistic inference. https://arxiv.org/abs/1805.00909 (a14, b25, c03, c27)
- [V] Millidge, Tschantz, Buckley (2020) Whence the expected free energy? https://arxiv.org/abs/2004.08128 (a15, b08, c07)
- [V] Phan et al. (2023) TRICE. https://arxiv.org/abs/2312.02179 (a18, a22, b19, c10, c24)
- [V] Hu et al. (2024) Amortizing intractable inference in LLMs. https://arxiv.org/abs/2310.04363 (a19, a23, b18, c09, c22)
- [V] Zhou et al. (2025) Variational reasoning for language models. https://arxiv.org/abs/2509.22637 (a20, a21, b20, c12, c23)
- [V] Alemi et al. (2018) Fixing a broken ELBO. https://arxiv.org/abs/1711.00464 (b04)
- [V] Lucas et al. (2019) Don't blame the ELBO. https://arxiv.org/abs/1911.02469 (b05)
- [V] Bowman et al. (2016) Generating sentences from a continuous space. https://arxiv.org/abs/1511.06349 (b06)
- [V] Champion et al. (2024) Reframing the expected free energy. https://arxiv.org/abs/2402.14460 (b09)
- [V] Champion et al. (2023) Deconstructing deep active inference. https://arxiv.org/abs/2303.01618 (b10)
- [V] Tschantz et al. (2019) Scaling active inference. https://arxiv.org/abs/1911.10601 (b11)
- [V] Fountas et al. (2020) Deep active inference agents using Monte-Carlo methods. https://arxiv.org/abs/2006.04176 (b13, c05)
- [V] Da Costa et al. (2023) Reward maximisation through discrete active inference. https://arxiv.org/abs/2009.08111 (b15)
- [V] Friston et al. (2021) Sophisticated inference. https://arxiv.org/abs/2006.04120 (b16)
- [V] Aguilera et al. (2022) How particular is the physics of the free energy principle? https://arxiv.org/abs/2105.11203 (b17)
- [V] Kong et al. (2025) Latent thought models. https://arxiv.org/abs/2502.01567 (b21, c15, c25)
- [V] Prakki (2024) Active inference for self-organizing multi-LLM systems. https://arxiv.org/abs/2412.10425 (b22, c18)
- [V] Xie et al. (2022) An explanation of in-context learning as implicit Bayesian inference. https://arxiv.org/abs/2111.02080 (b23, c16, c26)
- [V] LaTRO (2024) Language models are hidden reasoners. https://arxiv.org/abs/2411.04282 (c13)
- [V] BoLT (2025) Reasoning to learn from latent thoughts. https://arxiv.org/abs/2503.18866 (c14)
- [V] Wang et al. (2024) LLMs are latent variable models. https://arxiv.org/abs/2301.11916 (c17)
- [V] Mazzaglia et al. (2022) The free energy principle for perception and action: a deep learning perspective. https://arxiv.org/abs/2207.06415 (c06, c21)
- [V] Zelikman et al. (2022) STaR. https://arxiv.org/abs/2203.14465 (c11)
- [V] Wang et al. (2023) Self-consistency. https://arxiv.org/abs/2203.11171 (d01)
- [V] Puri et al. (2025) Rollout Roulette. https://arxiv.org/abs/2502.01618 (d02)
- [V] Brown et al. (2024) Large Language Monkeys. https://arxiv.org/abs/2407.21787 (d03)
- [V] Rainforth et al. (2018) Tighter variational bounds are not necessarily better. https://arxiv.org/abs/1802.04537 (d04)
- [V] Burda et al. (2016) Importance weighted autoencoders. https://arxiv.org/abs/1509.00519 (d05)
- [V] Cremer et al. (2018) Inference suboptimality in VAEs. https://arxiv.org/abs/1801.03558 (d06)
- [V] Kirk et al. (2024) Effects of RLHF on generalisation and diversity. https://arxiv.org/abs/2310.06452 (d07)
- [V] Gao, Schulman, Hilton (2022) Scaling laws for reward model overoptimization. https://arxiv.org/abs/2210.10760 (d08)
- [V] Yue et al. (2025) Does RL really incentivize reasoning capacity? https://arxiv.org/abs/2504.13837 (d09)
- [V] Cui et al. (2025) Entropy mechanism of RL for reasoning LMs. https://arxiv.org/abs/2505.22617 (d10)
- [V] Wang et al. (2023) Beyond reverse KL. https://arxiv.org/abs/2309.16240 (d11)
- [V] Shao et al. (2025/26) Spurious rewards. https://arxiv.org/abs/2506.10947 (d12)
- [V] Wu et al. (2025) Reasoning or memorization? https://arxiv.org/abs/2507.10532 (d13)
- [V] Lanham et al. (2023) Measuring faithfulness in chain-of-thought reasoning. https://arxiv.org/abs/2307.13702 (d14)
- [V] Turpin et al. (2023) Language models don't always say what they think. https://arxiv.org/abs/2305.04388 (d15)
- [V] Chen et al. (2025) Reasoning models don't always say what they think. https://arxiv.org/abs/2505.05410 (d16)
- [V] Hu et al. (2024) Uncertainty of Thoughts. https://arxiv.org/abs/2402.03271 (d17)
- [V] Handa et al. (2024) Bayesian preference elicitation with language models. https://arxiv.org/abs/2403.05534 (d18)
- [V] Piriyakulkij, Kuleshov, Ellis (2024) Active preference inference using language models. https://arxiv.org/abs/2312.12009 (d19)
- [V] Biehl, Pollock, Kanai (2021) A technical critique of some parts of the free energy principle. https://arxiv.org/abs/2001.06408 (d20)

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 14 established claims: 11 confirmed as written, 3 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **B03.08-K02** (now single-source: the sources are not independent). All sources (Hinton and van Camp 1993; Hinton, Dayan, Frey, Neal 1995; Dayan, Hinton, Neal, Zemel 1995) are one lab's papers (Hinton group); contents match (bits-back, free-energy cost, sleep phase swaps the KL order giving an asymmetry error), but no independent source confirms the lineage.
- **B03.08-K06** (now single-source: the sources are not independent). Millidge/Tschantz/Buckley 2020 and Buckley/Kim/McGregor/Seth 2017 share an author (Buckley, Sussex/Seth group); Mazzaglia 2022 only supports free energy = negative ELBO, not predictive coding = Gaussian factorised VI or approximating backprop. Claim rests on one group's work.
- **B03.08-K10** (now single-source: the sources are not independent). Da Costa et al. 2023 and Friston et al. 2021 share authors (Da Costa, Friston, Parr); both are from one research group; the two sources are theory only.
