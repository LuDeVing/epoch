# Curiosity in RL training of LLMs: deep document

*Subfield C07.10. Focus: exploration bonuses in RLVR (reinforcement learning with verifiable rewards). Key work: CDE, arXiv 2509.09675 [V]. For our agent this is background only: it is training-time work and our agent is a scaffold with no training. The value is in (a) what it tells us about how exploration fails in LLMs, (b) which controls any scaffold test must carry, (c) a few ideas that port to inference time. Evidence ids (a01 to d16) refer to evidence_a-d.jsonl in this folder; claim ids K01 to K24 refer to claims.jsonl. Overlap with earlier deep documents (C07 siblings on entropy, pass@k and RLVR basics) is referred to, not repeated.*

## 1. What it is

In RLVR a model samples several answers per prompt, a checker scores them 0 or 1, and the policy is updated toward the winners. Two things go wrong. First, policy entropy falls fast, so all samples become alike and the group has no signal (all right or all wrong). Second, the model only sharpens what it already does. "Curiosity" in this setting means adding a signal that rewards trying something new, on top of the checker reward.

Families of curiosity or exploration signal studied for LLMs (2025 to 2026):

| Family | Idea | Example |
|---|---|---|
| Perplexity bonus | reward responses the model finds unlikely | CDE actor bonus (a01, a03) |
| Value-ensemble disagreement | std across K critic heads as a pseudo-count | CDE critic bonus (a07) |
| Prediction-error (RND, ICM style) | a trained net predicts a fixed random net; error is novelty | IMAGINE (a08); ExpDis (d01) |
| Pseudo-count (coin-flip network) | learned head estimates visit counts per token | MERCI (a11), COPO (a23) |
| Entropy-shaped advantage | add clipped entropy to the advantage, not the loss | Cheng et al. (a20, b07) |
| Covariance control | stop updating tokens whose log-prob and advantage co-vary most | Clip-Cov, KL-Cov (a16) |
| Asymmetric clipping | raise the upper PPO clip so rare tokens can grow | Clip-Higher in DAPO (a18) |
| Uncertainty-shaped advantage | use model confidence to weight advantages | UCAS (b18) |
| Rare-correct reward | pay extra for correct but unlikely proofs | He et al. (b14) |
| Strategy-space exploration | sample a language-level plan first, then act | SGE (d12) |
| Explorer/student decoupling | explore with a bonus, distil only checked wins into a clean student | ExpDis (d01 to d04) |

The central finding of the field so far is modest. Gains are +2 to +6 points on one model family, and the cleanest outside tests show a bonus placed inside the reward can hurt (K01, K21).

## 2. History and theories in depth

**Classical roots.** Count-based exploration and UCB give a bonus that shrinks as a state is visited more. Pathak et al. 2017 (ICM, a27 [M]) rewarded the error of a forward model in a learned feature space. Burda et al. 2018 (RND, a26 [V]) rewarded the error of a network predicting a fixed random network's features; an agent with only the bonus found over half the rooms in Montezuma's Revenge, and the best agent often found 22 of 24. These need a state to count. An LLM's "state" is a long chain of thought, which has no natural counting key.

**Why that breaks for LLMs.** CDE (a02) first tried SimHash counts on sentence embeddings of chains of thought. Most responses landed in the same or neighbouring cells, so counts carried no signal (Figure 1 of the paper). Exact-count UCB needs a matrix inverse, judged impractical for long outputs. This is why later methods use learned proxies: critic-head spread (CDE), coin-flip network (MERCI, COPO), small RND nets on embeddings (IMAGINE) (K11).

**Entropy collapse as the motivating problem.** Cui et al. (a15, b05) fit accuracy to entropy: R = -a*exp(H) + b over 11 models in 4 families (0.5B to 32B). In 2400-step runs, 73% of entropy loss and 76% of the gain occur in the first 200 steps. Predicting later steps from the first 15% of steps gives RMSE 0.9% and 1.2% on Qwen2.5. So the ceiling is set early, when entropy runs out (K04, single source). Their mechanism: entropy change per step is minus the covariance between a token's log-probability and its advantage (a16). Tokens that are both likely and good push entropy down.

**The pass@k challenge.** Yue et al. (a19, b08, c13) show that at large k base models match or beat RLVR models, and the solvable-problem sets of RL models are nearly subsets of the base model's. Six RLVR algorithms leave the same sampling-efficiency gap (base pass@256 minus RL pass@1) above 40 points (GRPO 43.9, RLOO 42.6 in-domain). Reading: RLVR sharpens; it does not discover. This is the strongest argument that "exploration" bonuses should matter, and also the strongest boundary condition on them. ProRL disputes it with long training; see section 5.

**The 2025 wave of bonuses.** IMAGINE (May), Entropy Mechanism (May), Cheng et al. (June), 80/20 tokens (June), Spurious Rewards (June), NSR (June), CDE (Sept), MERCI (Oct). CDE's own positioning (a28): prior count-based RLHF (Bai et al., a23) and RND methods need extra modules and expressive representations of long CoT; CDE reuses the actor and critic already present.

**The 2026 corrective wave.** Head-to-head and control studies: Jin et al. (d05 to d07), the gradient-preserving entropy paper (d08), clip-low/clip-high entropy artifacts (d09), ExpDis (d01 to d04), agent exploration (d12, d13), inference-time branching (d14). These shift the picture from "bonuses help" to "most of the effect is small, confounded, or needs structure".

**Competing theories of what exploration is.**
1. Token-entropy view: exploration is spread of the next-token distribution; trade-off with exploitation.
2. Hidden-state view (Huang et al., a25, b17): exploration is effective rank of hidden states; nearly uncorrelated with exploitation, so no trade-off needed.
3. Prior-sharpening view (Shao, Intuitor, EM, TTRL; c19 to c22, a22): most RLVR gain is surfacing behaviour the model already has; even random reward or entropy minimisation helps Qwen-Math. Exploration bonuses are then secondary.
4. Optimiser-artifact view (d09): entropy moves with clipping rules even under random rewards.
5. Strategy-space view (d12): in agents, novelty should live in language-level plans, not tokens.

## 3. Core findings with exact numbers

Status key: E established (3 or more independent sources or replicated), S single source, C contested.

| Finding | Numbers | Source (evidence id) | Status |
|---|---|---|---|
| CDE perplexity bonus on GRPO, Qwen3-4B-Base, DAPO-17K | 4-benchmark avg 48.2 to 50.6 (+2.4); AIME24 Avg@16 20.8 to 23.3; AIME25 21.0 to 23.5 (about +2.5, not the "+3" in the abstract); AIME24 Pass@16 41.9 to 48.5 (+6.6; text says about 8); base model avg 9.2 | a01, a05, b01, c02 | S |
| CDE bonus must decay | avg: no decay 48.2 (MATH 87.3 to 85.1), linear 48.7, cosine 49.7, staircase 50.6. Table 2 columns conflict with Table 1 (AIME24/25 look swapped, AMC Pass@16 91.1 vs 89.1) | a04, b03, c04 | S |
| CDE critic heads on PPO | PPO 46.5; +PPL 47.7; 2 heads 46.6; 4 heads 48.5; 8 heads 48.1; 16 heads 48.6. AIME25 Pass@16 33.7 to 45.5 (4 heads), 37.1 (8), 38.8 (16). 2 heads MATH 83.2 below PPO 86.6. "Saturates at 4 heads" is noise-level | a05, b02, c03 | S |
| Critic-head std tracks novelty | std: train set < AMC23 < GPQA; bonus falls over training | a07 | S |
| Calibration collapse under GRPO | correct vs incorrect response perplexity converge; PPL bonus keeps gap (Fig 9, no single number). Same shrinking probability gap on Qwen2.5-Math-7B and Llama-3.1-8B-Instruct after GRPO | a06, b04, c05, d07 | E |
| IMAGINE on Qwen2.5-3B (5 runs) | GRPO to IMAGINE: GSM8K 0.8082 to 0.8251 (+2.09%); Countdown-34 0.6711 to 0.7132 (+6.27%); Countdown-4 0.3872 to 0.4739 (+22.39%). PPO: +1.47%, +7.2%, +15.27% | a08, c06 | S |
| IMAGINE headline on AIME24 | "+22.23%" is Pass@1 0.30 to 0.3667, two problems out of 30; Avg@32 0.3073 to about 0.3667 (+19.33%). Training time +5 to 20% (Countdown-34 12.13h to 14.55h) | a09, c07 | S |
| IMAGINE ablation, Countdown-34 | 0.6711; +trajectory bonus 0.6939; +error-conditioned allocation 0.7065; +advantage-preserving merge 0.7132. Naive KL or temperature tweaks do not match (no row numbers read) | c08, a10 | S |
| MERCI on Qwen2.5-Math-7B | mean@k avg GRPO 40.5 to 42.2; DAPO 42.2 to 44.9. AIME24 mean@256 GRPO 28.7 to 29.6, DAPO 31.9 to 35.2. AIME25 GRPO 11.2 to 13.4, DAPO 16.5 to 18.4 | a11, b15 | S |
| MERCI pass@k | AIME25 pass@256 GRPO 50.0 to 60.0, DAPO 56.7 to 60.0; AIME24 GRPO 76.7 to 80.0, DAPO 76.7 to 83.3. Flat or lower: Minerva pass@16 64.0 to 63.2, MATH500 91.8 to 91.4 | a12, b15 | S |
| MERCI on text-to-SQL, Llama-3.1-8B-Instruct | gains larger out-of-domain (Spider) than in-domain (Bird); table rows scrambled in text, no clean numbers | a13 | S |
| COPO count-based online DPO | AlpacaEval 2.0 LC win rate Zephyr-7B 22.19 to 27.21; Llama-3-8B-Instruct 33.17 to 35.54 | a23 | S |
| Entropy collapses early | 73% of entropy loss, 76% of gain in first 200 of 2400 steps; first 800 steps give over 93% of gains | a15, b05, c09 | S |
| Covariance control | Qwen2.5-32B avg: GRPO 45.8, Clip-Higher 47.2, Clip-Cov 50.3, KL-Cov 52.2; AIME25 16.2 to 30.8. 7B: 38.6, 38.8, 40.4, 40.6. Top 0.02% of tokens covariance 5.654 vs 0.152 for top 50% | a16, b06, c10 | S |
| Plain entropy bonus fails | coef 0.0001 and 0.001 barely move entropy; 0.01 explodes; 0.005 stable but no gain; reference-KL stable but lower accuracy. AEnt: Qwen2.5-math-1.5b AIME24 base 0.083, GRPO 0.192, EntReg 0.167, AEnt 0.217 | a17, c09, c12, c27 | E |
| DAPO ladder (Qwen2.5-32B, AIME24 avg@32) | naive GRPO 30; +overlong filter 36; +Clip-Higher 38; +soft overlong 41; +token-level loss 42; +dynamic sampling 50 (R1-Zero-Qwen-32B: 47) | a18, c11 | S |
| Entropy in the advantage | Pass@256 AIME25 GRPO 50.0 to 53.3; MATH500 Pass@16 70.4 vs 74.0; Pass@1 AIME25 entropy-reg 9.3 vs entropy-advantage 11.8 | a20, b07 | S |
| 20% of tokens are forks | train only on top-20% entropy tokens: Qwen3-32B +11.04 AIME25, +7.71 AIME24 vs full gradient; 14B +4.79/+5.21; 8B comparable. Lowest 80% only hurts. 10%, 50%, 100% worse than 20% | a21, b13, c14 | E (with a20, a24) |
| Temperature on forks only | raising decode temperature on forking tokens lifts AIME; lowering hurts (figure only) | c15 | S |
| RLVR narrows pass@k | SE gap above 40 points for six algorithms; Minerva 32B base beats RL by about 9% at k=128 | a19, b08, c13, a24, b19, d04 | C |
| ProRL expands pass@k | 1.5B: +15.7% math, +14.4% code, +25.9% STEM, +22.0% instruction following, +54.8% Reasoning Gym; math 44.45 to 60.14; no ingredient ablation; gains negatively correlated with base pass@128; 18 of 96 Reasoning Gym tasks | b09, d10 | C |
| BroRL (same group) | ProRL plateaus after about 3000 steps; N=512 rollouts for 191 steps: 63.03/54.20/63.09 (math/code/RG) vs ProRL N=16, 535 steps: 62.02/52.74/61.45 | d11 | S |
| Spurious rewards | Qwen2.5-Math-7B MATH-500: random +21.4, incorrect label +24.1, ground truth +29.1; no gain on Llama3.1-8B-Instruct, OLMo2-7B; code reasoning 65% to over 90% | a22, b10, c21 | E |
| Entropy minimisation and self-confidence | EM-RL on a 7B matches GRPO/RLOO on 60K labels (text only); Intuitor Qwen2.5-3B: GSM8K 0.792 vs GRPO 0.826, LiveCodeBench 0.153 vs GRPO 0.085; TTRL AIME24 about +211% relative | c19, c20, c22 | C |
| Negative-sample training | NSR alone keeps pass@k to k=256 and matches PPO/GRPO; PSR raises pass@1, loses diversity; Qwen3-4B thinking NSR 94.0 Pass@1, 98.0 Pass@64 on one set; W-REINFORCE best at k>=64 | b11, c18 | E (with b12, b14) |
| Pass@k as reward | improves pass@k without hurting pass@1; analytic advantage removes bootstrap variance (a bootstrap variant dropped sharply near step 400) | b12, c17 | S |
| Rare-correct reward (Lean) | GRPO can impair pass@N at large N; unlikeliness reward helps; tables not read | b14 | S |
| UCAS | Qwen2.5-Math-1.5B avg 41.2 to 47.3 (+6.1); 7B 50.5 to 56.7 (+6.2); sequence-level +3.5, plus token-level +3.9 | b18 | S |
| Hidden-state exploration (VERL) | Qwen2.5-7B AIME24 +10.0, AIME25 +6.7, Gaokao 2024 up to +21.4, avg +2.0 (GRPO), +1.9 (PPO); Llama -7.1 on one Gaokao split | a25, b17 | S |
| Head-to-head entropy methods, one setup (Qwen2.5-Math-7B, Avg@64 in-domain) | GRPO 44.12; Clip-Higher 43.96; Clip-Free 44.95; Clip-Cov 44.96; KL-Cov 43.54; Entropy-Adv 45.54; DAPO 43.96; Pos-Adv-Reweight 45.66. Base 20.40. Spread about 1 point while entropy ranges 0.015 to 0.54 | d05 | E (with d08, d06) |
| Random-token control | Rand-Pos-Clip 44.88 vs Clip-Cov 44.96 vs GRPO 44.12; Pass@64 73.13 vs 75.83 vs 74.39 | d06 | S |
| Entropy methods can cost transfer | Qwen2.5-Math-7B GPQA-Diamond: GRPO 37.22, Ent-Reg 29.58, GSPO 30.87, SAPO 26.45, Clip-Cov 27.40; AIME24: GRPO 24.4, Clip-H 30.5, Clip-L 22.9, Ent-Reg 21.6, Clip-Cov 27.1; Qwen2.5-7B AIME24 GRPO 15.9, Clip-Cov 13.9 | d08 | S |
| Clipping moves entropy | clip-low raises, clip-high lowers entropy, even under random reward (Qwen2.5-1.5B-Instruct); same sign on Qwen2.5-3B-Instruct | d09 | S |
| Bonus inside the reward hurts (non-Qwen included) | RND weight 0.25 to 2, 3 seeds each: pass@1 Qwen3-1.7B 45.63 to 45.08; Qwen3-4B 62.58 to 62.20; Ministral-3-3B 29.63 to 29.21; pass@64 Qwen3-4B 81.14 to 80.82; Ministral 60.12 to 59.22 | d02 | S |
| Explorer/student decoupling | pass@1 DAPO to ExpDis: Qwen3-1.7B 45.63 to 51.81; Qwen3-4B 62.58 to 66.50; Ministral-3-3B 29.63 to 34.76. Pass@64: Ministral 60.12 to 72.56 (base 56.50); Qwen3-1.7B 74.64 to 83.04; Qwen3-4B 81.14 to 87.63. 300 steps, 4 prompts/step, group 16, 200 explorer + 100 student updates | d01, d04 | S |
| Compute-matched control for ExpDis | DAPO 4x steps: Qwen3-4B 63.64, 1.7B 47.28, Ministral 30.90; ExpDis single round 64.69/48.93/32.16; multi-round 66.50/51.81/34.76 | d03 | S |
| Strategy-guided exploration (SGE) | 3 seeds; exceeds base max pass@k by about 11% relative on Coding and LangR; 144 hard coding problems with base pass@256 = 0; entropy and RND bonuses raised token entropy but did not pass base max pass@k; 600M model near 0% | d12 | S |
| State-repeat penalty (ALFWorld, WebShop; Qwen2.5-1.5B) | repetitive action rate 45.31% to 11.53%; mean episode length 32.27 to 22.02; WebShop success 65.0 (GRPO) / 67.1 (GiGPO) to 78.3; ALFWorld GRPO 86.7, GiGPO 90.6, to 94.0; paper has a labelling inconsistency | d13 | S |
| Inference-time fork branching (EAGer) | AIME25 Qwen3-4B pass rate: full parallel 0.62, EAGer-init 0.61, EAGer 0.69; pass@k 0.80/0.77/0.83; cons@k 0.70/0.70/0.73; 59 to 64% fewer tokens; SmolLM-3B pass@k 0.53 to 0.73; headline +37% needs labels (label-free about +12% pass@k) | d14 | S |
| Prompt-perplexity curriculum (PREPO) | Llama-3.1-8B avg 30.61 (266K rollouts) to 36.55 (115K); Qwen3-4B avg 71.33 to 75.99 (553K to 348K); Qwen2.5-Math-7B 39.45 vs 39.59 flat | d15 | S |
| Few-shot RLVR methods near equal | Clip-Higher, KL-Cov, entropy loss all within about 38 to 44 average; entropy loss alone can explode (snippet only) | d16 | S [M] |
| Exploration analysis (Deng et al.) | unsolvable sets of trained and base models do not nest: training reconfigures rather than expands the boundary; entropy concentrates at the start of sequences | a24, b19 | S |

## 4. Mechanisms and models

An engineer should be able to build each. Notation: r is the checker reward, A the advantage, pi the policy, y a response of length T.

**4.1 CDE actor bonus (a03).**
- Compute b = -(1/T) * sum_t log pi(y_t | context), the log perplexity of the sampled response.
- Reward becomes r~ = r + alpha_t * min(|r| / beta, B). The bonus is at most a fraction of the task reward and cannot flip the sign of a penalty.
- Use a decaying schedule alpha_t. Staircase (strong early, then off) was best (50.6 vs 48.2); no decay gave no gain (c04).
- Why it can work (Theorem 3.1): among correct answers, higher-perplexity ones get a larger probability increase; among wrong answers, lower-perplexity (confident wrong) ones get a larger decrease. This keeps confidence tied to correctness.
- Three hyperparameters: schedule, clip ratio beta, scale.

**4.2 CDE critic bonus (a07).**
- Give the PPO critic K value heads, each trained on a bootstrap sub-sample (fraction 0.5 or 1.0 gave similar results: 16 heads 48.6 vs 48.4).
- Bonus = std across heads of V(s). Theorem 3.2: in linear MDPs this std consistently estimates the UCB pseudo-count bonus. It shrinks over training and is larger on unseen data.
- Needs a critic, so it is not usable with GRPO.

**4.3 IMAGINE (a08, c06, c08).**
- A predictor net and a fixed random target net, both small (16-dim embedding, layers 16-8-1), run on whole-trajectory features. Bonus = prediction error.
- Error-conditioned allocation: give the bonus only to wrong samples, favouring rarely seen ones.
- Advantage-preserving integration: add the bonus after advantage normalisation so the correctness ordering is kept.
- Each part adds a little: 0.6711, 0.6939, 0.7065, 0.7132 (Countdown-34).

**4.4 MERCI (a11).** A Coin Flipping Network head outputs per-token pseudo-count and epistemic uncertainty. Aggregate to a normalised trajectory uncertainty, filter the bonus, add it as intrinsic reward to GRPO or DAPO. Bonus filtering and normalisation were needed.

**4.5 Entropy in the advantage (a20, c16).** Add a clipped, gradient-detached entropy term to the advantage: A' = A + min(alpha * H_t, |A| / k). One line of code. It favours longer, reflective chains instead of more randomness. Entropy in the loss failed (a17).

**4.6 Clip-Cov and KL-Cov (a16).** Per token, take the covariance of centred log-prob and centred advantage across the batch. Take the top fraction (about 0.02%) and either zero their gradient (Clip-Cov) or add a KL penalty on them (KL-Cov). This controls entropy decay. But d05 and d06 show a random-token control does about the same.

**4.7 Clip-Higher (a18).** Set PPO clip eps_low 0.2 and eps_high 0.28 so rare tokens can grow. It gave +2 on AIME24 in the DAPO ladder, but in Cui et al. 32B it gave +13.8 AIME24 and -7.0 MATH-500 (noisy). Clipping itself shifts entropy (d09).

**4.8 Fork-only updates (a21).** Compute token entropy and keep the top 20% in the policy-gradient mask. The same finding applied at inference gives branching at forks (EAGer, d14).

**4.9 ExpDis, explorer and student (d01 to d03).**
1. Train an explorer policy with the novelty bonus (RND) for about 200 updates.
2. Collect explorer rollouts and keep only those the checker marks correct.
3. Distil them into a student trained with no bonus for about 100 updates.
4. Optionally repeat (multi-round).
The bonus never touches the final objective. This is the only structure in the evidence that beat plain DAPO on a non-Qwen model (d01).

**4.10 SGE (d12).** Two-level sampling. Sample a natural-language strategy at high temperature, reflect on failed strategies, then sample actions conditioned on a chosen strategy at low temperature. Failed strategies shown as context mattered most in ablation.

**4.11 State-repeat penalty (d13).** An intrinsic penalty when a multi-turn PPO agent revisits an invalid or duplicate state. It reduces looping.

**4.12 Negative-sample reinforcement (b11).** Update only on wrong samples (push their probability down), or weight positives at 0.1 (W-REINFORCE). Mass removed from wrong tokens is redistributed in proportion to the prior, which keeps diversity.

**4.13 Pass@k reward (b12).** Reward = whether any of k samples is correct, with an analytic advantage. Raised both pass@k and pass@1 on Enigmata.

## 5. What holds up

**Replications.**
- Entropy collapse, and the calibration gap shrinking after GRPO, is replicated: CDE on Qwen3, Jin et al. on Qwen2.5-Math-7B and Llama-3.1-8B-Instruct (d07). Overconfidence ordering follows entropy-collapse ordering across entropy coefficients.
- Plain entropy regularisation failing is reported by Cui (a17), AEnt (c12, c26: GRPO entropy depleted after about 175 steps) and d08 (Ent-Reg hurts GPQA); d16 [M] agrees.
- "RLVR gain is surfacing prior" has four sources: spurious rewards, EM, Intuitor, TTRL (K15), all mostly on Qwen.
- Forking tokens (about 20%) carry the exploration: update masks (a21), entropy-correlated reflective tokens (a20), temperature on forks (c15).
- Negative reinforcement keeps diversity: NSR (b11), pass@k training (b12), unlikeliness reward (b14) point the same way.

**Failed or weak replications and negative results.**
- A novelty bonus added to the reward lowered accuracy at every weight (0.25 to 2) on Qwen3 and Ministral, 3 seeds (d02). It tests RND, not CDE or IMAGINE themselves, but it is the cleanest non-Qwen test.
- No CDE, MERCI or IMAGINE test exists on a non-Qwen family with seeds. MERCI's Llama text-to-SQL is a different task with unclear tables (a13).
- Head-to-head under one setup: entropy methods all within about 1 point (d05). A random-token control matches Clip-Cov (d06).
- Clip-Higher in Cui: 32B AIME24 +13.8 but MATH-500 -7.0 (84.2 to 77.2); GRPO AIME24 is 21.8 there but 30 in DAPO, an 8-point baseline gap across papers.
- CDE: no-decay bonus gives zero gain; the 2-head critic gives no gain (46.6 vs 46.5); PPO + PPL gains +1.2 with AIME25 Pass@16 slightly down (33.7 to 33.5).
- MERCI: Minerva and MATH500 pass@16 flat or lower.
- PREPO flat on Qwen2.5-Math-7B (39.45 vs 39.59).
- Hidden-state VERL: Llama -7.1 on one Gaokao split.
- ProRL: no ingredient ablation; gains vanish where the base already knows the task; 18 of 96 tasks run. BroRL is the same group (not independent). ExpDis (d04) sees almost no pass@k expansion from plain DAPO at 300 steps, which agrees with Yue.

**Contradictions not resolved.**
1. Yue (narrowing) vs ProRL (expansion). Confounds: training length, KL resets, task diversity, a distilled starting model. Open.
2. Entropy in loss fails, entropy in advantage works (a17 vs a20). Both can be true (placement), but a20's tables were only partly read.
3. Exploration-exploitation trade-off in token entropy vs near-zero correlation in hidden-state rank (a25).
4. Random reward, entropy minimisation (less exploration) and bonuses (more exploration) all raise Qwen-Math scores. Attribution to "exploration" is weak.

**Moderators and boundary conditions.**
- Model family: Qwen-Math is special (a22). Gains from spurious or bonus signals are mostly seen there.
- Base-model familiarity: no gain where the base already solves the task (d10).
- Decay: the bonus must be removed or the gain is zero (c04). This may be an early-training effect. Longer plain training (4x) did not match explore-then-distil (d03), but nobody ran CDE to convergence.
- Placement: bonus inside the reward hurts; separated from the final objective helps (d02 vs d01).
- Model size: SGE at 600M near 0% (d12); KL-Cov gain bigger at 32B (+6.4) than 7B (+2.0).
- Metric: pass@1 vs pass@k at large k; MERCI does not move Minerva or MATH500 pass@16.
- Task transfer: entropy tweaks can lose 8 to 10 points on GPQA (d08).

**Interventions that worked (with caution).** Decayed perplexity bonus (+2.4, one model, one paper). Covariance control (+2.0 at 7B, +6.4 at 32B, but matched by a random control at 7B). Fork-only updates. Negative-heavy weighting. Explorer/student decoupling (+4 to +5 pass@1 on three small models, 300 steps). Strategy-space exploration in agents. Repeat-state penalty.

**Did not work.** Plain entropy bonus. Reference-KL. Hash-count novelty on sentence embeddings. Novelty bonus mixed into the reward (d02). The 2-head critic. Raised temperature alone (IMAGINE appendix, a10; no numbers read).

**Weak spots across the field (K01, critique).** One model family. No seeds or CIs in most papers. AIME sets of 30 problems: one problem is 3.3 points at Pass@1. No shared-benchmark head-to-head of CDE, MERCI and IMAGINE. CDE is a technical report on a 4B base with reduced compute. Baselines differ across papers by 8 points.

## 6. Language models

This whole subfield is about language models, so this section says how models behave and what moved the numbers.

- **Plain RLVR.** Pass@1 rises fast and entropy falls: 73% of entropy loss in the first 200 of 2400 steps (a15). At large k the base model catches up or wins (a19; Minerva 32B base +9% at k=128, b08). Training reconfigures the set of unsolved problems rather than expanding it (a24).
- **Calibration.** After GRPO, perplexity and probability stop separating right from wrong answers (a06, d07). Models become overconfident. Entropy bonuses with larger coefficients reduce this (d07 ordering).
- **Entropy structure.** Only about 20% of tokens are forks (a21). They are words like "first", "however", "thus" and reflective moves (a20). Raising temperature at forks helps; lowering it hurts (c15).
- **What changed the numbers, in order of size:**
  - Model family and prior: +21.4 from random reward on Qwen2.5-Math-7B, nothing on Llama and OLMo (a22).
  - Training structure: ExpDis +4 to +5 pass@1 and +12 pass@64 on Ministral (d01) vs bonus-in-reward -0.4 to -0.6 pass@1 (d02).
  - Entropy-control family: +2 to +6 at best, about 1 point spread under an equal setup (d05).
  - Bonus type: CDE +2.4; MERCI +1.7 to +2.7; IMAGINE +1.5 to +22% relative depending on task; UCAS +6.1.
  - Clipping rule: moves entropy even at random reward (d09).
- **Agents.** Token-entropy and RND bonuses raised entropy but did not exceed base max pass@k in multi-turn agents; strategy-level exploration did, by about 11% relative (d12). A repeat-state penalty cut repeated actions from 45.31% to 11.53% (d13).
- **Inference time.** Branching at high-entropy tokens plus moving budget to unsolved prompts saves 59 to 64% of tokens against 32 full parallel samples at similar or better pass rate on AIME25 (d14). Not compared with adaptive majority voting.
- **Unlabeled signals.** Self-certainty (Intuitor), majority vote (TTRL) and entropy minimisation also improve Qwen-Math with no labels (c19, c20, c22). TTRL's +211% relative AIME24 starts from a very low base.
- **Non-verifiable tasks.** No evidence was opened. Exploration bonuses presuppose a checker; see section 10.

## 7. What our agent should take

Our agent has no training. Items are scaffold analogues. Status: [E] established, [S] single-source, [C] contested. Schema parts: G guardrail, S state, O operator, memory.

### Add now (established)

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| Any claimed scaffold gain must be re-run on at least two model families and must beat a random-choice or plain-resampling control at equal tokens. Random reward gives +21 on Qwen-Math, and a random-token control matches the covariance method | G7, G10 (strengthen "pays for itself" with a control arm and a second family) | [E] | a22, b10, c21, d05, d06 (K10, K19) |
| Do not use raised temperature or "be more creative" instructions as the exploration lever. Plain entropy lifting is weak and can explode. Spend extra diversity on structured differences (named strategies) | S3 (reinforces fresh independent attempts) | [E] | a17, c12, c27 (K06) |
| Dedupe or count candidate ideas by explicit label (strategy, operator, approach name), not by embedding similarity of text; hash counts of reasoning text collapse into few cells | O tree, memory (tried-directions list) | [E] | a02, c25, a11, a23 (K11) |
| When a step fails, show the failing attempt as "already tried, do not repeat" context; negative information keeps diversity better than success-only exemplars | S5, S6, memory | [E] | b11, c18, b12, b14 (K16); d12 for agents |
| Check whether stated confidence still separates right from wrong after many rounds, and never use the model's own confidence as the stop or select rule (already in 4b) | G5, G10 | [E] | a06, d07 (K17); SCHEMA 4b |
| Treat "exploration" gains that come with no check on a second task as suspect; report transfer to an unrelated task whenever a setting changes | G7 | [E] | a22 (K10); d08 (K20 is [S]) |

None of these needs a schema edit beyond a note. The first is a test-protocol rule.

### Test first

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| Branch or resample only at high-uncertainty steps (forks) instead of uniformly | S3, S6, O tree; G12 | [S] (training evidence [E], inference evidence single) | a21, a20, c15, d14 (K07, K23) |
| Explore wide with a novelty-seeking pass, then select with a checker-gated pass; do not mix novelty into the selection score | S3 vs S7; G8 | [S] | d01 to d04 (K21) |
| Strategy first, then act; high-temperature strategy, low-temperature action; failed strategies shown as context | S3, O tree, memory | [S] | d12 (K18) |
| Budgeted novelty phase: novelty-seeking only in early attempts, then none | G12, S3 | [S] | c04 (K03) |
| Repeated-state or repeated-action penalty in tool-using runs; log the repeat rate | S4, S6 detector | [S] | d13 (K18) |
| Calibration-collapse monitor: does the confidence-correctness gap shrink over rounds in prompt-only runs | G10, S9 log | [E] at training time; untested for prompts | a06, d07 (K17) |
| Move tokens from solved to unsolved items (early stop on agreement) | G12 | [S] | d14 (K23) |
| Pass@k at large k as the yardstick where search is meant to help | G7 | [C] | a19, b09 (K08, K09) |

## 8. Concrete tests on our bench

All arms at equal tokens (setup cost counted, G7), at least 5 seeds, at least 100 items per cell (not 30), two model families, and a random-choice control in every test. Report pass@1 and pass@k at k = 8 and 32 with bootstrap 95% intervals.

| # | Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|---|
| T1 | Fork-only branching | ARC and BrainTeaser items where plain pass rate is 20 to 70% | (A) plain independent samples; (B) find high-uncertainty steps, resample only there; (C) resample at random steps | solve rate by majority and pass@k at equal tokens | B beats A by +2 to +5 points; C near A. If C equals B, the fork claim fails |
| T2 | Explore then select | open-mode and ARC items | (A) one mixed pass scoring novelty plus checker; (B) wide novelty pass, then checker-only selection; (C) plain best-of-N | solve rate at equal tokens; distinct candidate answers | B above A and C by 2+ points; A at or below C (as ExpDis d02) |
| T3 | Strategy first | agentic or multi-step items | (A) plain resample; (B) strategy then action, failed strategies shown; (C) same, failures hidden | solve rate; repeated-action rate | B above A by about 5 to 10% relative; B above C shows the value of failure context |
| T4 | Decayed novelty budget | hard items (plain pass under 30%) | (A) novelty prompt on all attempts; (B) novelty on first third only; (C) none | solve rate; answer diversity | B above A and C; A near C (mirrors CDE no-decay) |
| T5 | Confidence collapse | long multi-round runs | track confidence vs correctness per round | AUROC of confidence for correctness at rounds 1, 3, 5 | AUROC falls with rounds; if it does not, drop the monitor |
| T6 | Repeat penalty | tool-use or agent items | (A) plain; (B) code blocks repeated invalid state and asks for a different action | repeated-action rate; success | repeat rate falls by half or more; success +3 to +10 |
| T7 | Adaptive allocation | mixed-difficulty set | (A) fixed N samples; (B) stop early on agreement, spend the saving on unsolved; (C) adaptive majority vote | solve rate at equal tokens | B above A; B vs C is the real question (EAGer lacks it) |
| T8 | Failure context | S5 and S6 items | (A) failures as "do not repeat"; (B) successes only; (C) none | solve rate | A above B by 2+ points |
| T9 | Cross-family check of any win from T1 to T8 | same items | repeat on a non-Qwen family | same | win survives; if on one family only, mark [family-specific] |

## 9. What does not transfer, and why

- **Reward bonuses.** A bonus changes weights. A scaffold has no weights, no policy gradient and no trained-policy entropy to protect. Perplexity bonuses, RND, CFN heads and multi-head critics are not usable.
- **Entropy collapse itself.** It is a training dynamic. Prompt-only runs do not collapse the same way; only the related calibration effect might (T5).
- **Covariance control and Clip-Higher.** Optimiser-level. The random control (d06) and clipping artifacts (d09) even question their training effect.
- **Large-N effects.** Gains came from hundreds of steps and thousands of rollouts; our bench has tens to hundreds of items.
- **Effect sizes.** +2 to +6 points on 30-problem AIME sets with no CIs is within noise for our bench.
- **Model-prior effects.** Spurious-reward gains rest on Qwen-Math's code-reasoning habits; our base model is different.
- **Exploration for new capability.** Even in training, the evidence says bonuses mostly sharpen. A scaffold cannot make the base model know what it does not.
- **Non-verifiable tasks.** Exploration signals assume a checker. G8 already says the generating model must not judge novelty.

## 10. Open questions

1. Does any bonus (CDE, MERCI, IMAGINE) help on a non-Qwen family with seeds and CIs?
2. Head-to-head of CDE, MERCI, IMAGINE and Clip-Cov on one model, data set and compute.
3. Is a decayed bonus only faster early learning? Run CDE to convergence against plain GRPO.
4. Does ProRL's pass@k expansion survive independent replication, and which ingredient matters?
5. How much gain over GRPO survives against spurious-reward and entropy-minimisation controls?
6. Does confidence collapse occur in prompt-only agents over many rounds?
7. Does fork-branching beat adaptive majority vote at equal tokens, on a set larger than 30 problems?
8. Exploration in non-verifiable tasks: no evidence opened (search budget ran out).
9. Token-entropy vs hidden-state exploration: which predicts gains?
10. Do strategy-space results (d12, d13) hold above 1.5B with more than one checkpoint and with intervals?

## 11. Sources

[V] opened (full text read this session or by the checker), [M] snippet or abstract only.

- [V] Dai, Song, Liu et al. (2025) CDE: Curiosity-Driven Exploration for Efficient RL in LLMs. https://arxiv.org/abs/2509.09675 (a01 to a07, a28, b01 to b04, c01 to c05, c25). Reported at ICLR 2026 and MATH-AI 2025 (b23 [M]).
- [V] Gao, Pan, Wang et al. (2025) Navigate the Unknown: IMAGINE. https://arxiv.org/abs/2505.17621 (a08 to a10, b16, c06 to c08)
- [V] Zhang, Li, Zhou et al. (2025) MERCI: Count Counts. https://arxiv.org/abs/2510.16614 (a11 to a14, b15)
- [V] Cui, Zhang, Chen et al. (2025) The Entropy Mechanism of RL for Reasoning LMs. https://arxiv.org/abs/2505.22617 (a15 to a17, b05, b06, c09, c10, c27)
- [V] Yu et al. (2025) DAPO. https://arxiv.org/abs/2503.14476 (a18, c11)
- [V] Yue et al. (2025) Does RL Really Incentivize Reasoning Capacity Beyond the Base Model? https://arxiv.org/abs/2504.13837 (a19, b08, c13)
- [V] Cheng et al. (2025) Reasoning with Exploration: An Entropy Perspective. https://arxiv.org/abs/2506.14758 (a20, b07, c16)
- [V] Wang et al. (2025) Beyond the 80/20 Rule. https://arxiv.org/abs/2506.01939 (a21, b13, c14, c15)
- [V] Shao et al. (2025) Spurious Rewards. https://arxiv.org/abs/2506.10947 (a22, b10, c21)
- [V] Bai et al. (2025) COPO, count-based online preference alignment. https://arxiv.org/abs/2501.12735 (a23; c23 [M] as described in CDE)
- [V] Deng et al. (2025) From Trial-and-Error to Improvement. https://arxiv.org/abs/2508.07534 (a24, b19)
- [V] Huang et al. (2025) Semantic-Space Exploration and Exploitation in RLVR (VERL). https://arxiv.org/abs/2509.23808 (a25, b17)
- [V] Burda, Edwards, Storkey, Klimov (2018) Random Network Distillation. https://arxiv.org/abs/1810.12894 (a26)
- [M] Pathak, Agrawal, Efros, Darrell (2017) ICM. https://arxiv.org/abs/1705.05363 (a27)
- [V] Liu et al. (2025) ProRL. https://arxiv.org/abs/2505.24864 (b09, d10)
- [V] Zhu et al. (2025) Surprising Effectiveness of Negative Reinforcement. https://arxiv.org/abs/2506.01347 (b11, c18)
- [V] Chen et al. (2025) Pass@k Training. https://arxiv.org/abs/2508.10751 (b12, c17)
- [V] He, Fried, Welleck (2025) Rewarding the Unlikely. https://arxiv.org/abs/2506.02355 (b14)
- [V] Xie et al. (2025) UCAS. https://arxiv.org/abs/2510.10649 (b18; the checker lists it as abstract-level, so treat numbers with care)
- [V] Shen (2026) On entropy control in LLM-RL (AEnt). https://arxiv.org/abs/2509.03493 (c12, c26)
- [V] Zhao et al. (2025) Intuitor. https://arxiv.org/abs/2505.19590 (c19)
- [V] Entropy minimisation paper. https://arxiv.org/abs/2505.15134 (c20; table values not recorded)
- [V] Zuo et al. (2025) TTRL. https://arxiv.org/abs/2504.16084 (c22; abstract-level numbers)
- [M] Pathak and Burda as described in CDE related work (c24)
- [V] Punjwani, Goldblum et al. (2026) Decoupling Exploration from Optimization in RLVR (ExpDis). https://arxiv.org/abs/2610.10536 (d01 to d04; b20 [M] earlier snippet)
- [V] Jin et al. (2026) Revisiting Entropy in RL for Large Reasoning Models. https://arxiv.org/abs/2511.05993 (d05 to d07)
- [V] Flexible Entropy Control in RLVR from a Gradient-Preserving Perspective (2026). https://arxiv.org/abs/2602.09782 (d08)
- [V] Park et al. (2026) Clip-Low Increases Entropy and Clip-High Decreases Entropy. https://arxiv.org/abs/2509.26114 (d09)
- [V] Hu et al. (2025) BroRL. https://arxiv.org/abs/2510.01180 (d11)
- [V] Szot et al. (2026) Expanding LLM Agent Boundaries with Strategy-Guided Exploration. https://arxiv.org/abs/2603.02045 (d12; b22 [M] snippet)
- [V] Dupty, Goh, Guo, Lee (2026) Productive State-Space Exploration for Multi-turn RL in LLM Agents. https://arxiv.org/abs/2610.25957 (d13; b21 [M] snippet)
- [V] Scalena et al. (2026) EAGer. https://arxiv.org/abs/2510.11170 (d14)
- [V] Sun et al. (2026) PREPO, Efficient RL for LLMs with Intrinsic Exploration. https://arxiv.org/abs/2511.00794 (d15)
- [M] HEALing Entropy Collapse in Few-Shot RLVR (2026). https://arxiv.org/abs/2604.17928 (d16)

Notes on source status: Cheng et al. exact tables, He et al. numbers, Pass@k training numbers, UCAS full tables, TTRL, Intuitor and the EM paper were read at abstract or partial-table level, so numbers from them are lower confidence. The checker re-opened CDE, Entropy Mechanism, DAPO, Yue, IMAGINE, MERCI and Spurious Rewards and confirmed the figures in section 3 for those papers.

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 7 established claims: 2 confirmed as written, 5 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **C07.10-K01** (reworded: the sources support less). Effect sizes check out (CDE +2.5 on AIME avg@16 vs GRPO, MERCI +1.7/+2.7, UCAS +6.1/+6.2) and ExpDis confirms RND bonus in DAPO lowers pass@1 on Ministral-3-3B (29.63 to 29.21), but the 'mostly 30-problem AIME sets, no confidence intervals' part is not shown by these papers: UCAS and MERCI headline numbers are 5-benchmark averages, UCAS reports 4 seeds, and MERCI also tests Llama-3.1-8B (SQL). Corrected claim: Exploration bonuses in RLVR give small average gains (about +1.7 to +6 points) on 1.5B-7B Qwen models (CDE +2.5 on AIME with Qwen3-4B-Base, MERCI +1.7 to +2.7, UCAS +6.1 to +6.2 over DAPO), mostly in Qwen-family models; a non-Qwen test (Ministral-3-3B) of an RND novelty bonus added directly to DAPO shows a small loss (pass@1 29.63 to 29.21; Qwen3-1.7B 45.63 to 45.08), not a gain.
- **C07.10-K07** (now single-source: the sources are not independent). a21, b13 and c14 are the same Wang et al. 2025 paper (numbers correct: 32B +11.04 AIME25, +7.71 AIME24; 14B +4.79/+5.21; 8B at parity, vs full-token DAPO); the fourth source (Cheng et al.) does not make the 20% or top-20%-update claim and only cites Wang as concurrent work.
- **C07.10-K11** (reworded: the sources support less). The SimHash-on-sentence-embedding failure is only a motivating observation in the CDE paper (Fig 1: most responses fall into the same or neighbouring hash cells), listed twice as a02 and c25; no accuracy numbers and no independent replication, and MERCI/COPO do not test hashing. Corrected claim: The CDE authors report that count-based exploration with SimHash on sentence embeddings of chains of thought was uninformative because most responses fell into the same or neighbouring hash cells (single-paper observation, no accuracy numbers); MERCI instead estimates pseudo-counts with a learned Coin Flipping Network head.
- **C07.10-K16** (now single-source: the sources are not independent). Only Zhu et al. 2025 (listed twice) supports the claim; He et al. (unlikeliness reward in Lean) and Chen et al. (pass@k training) do not test NSR. Also wording is wider than the paper: NSR 'improves over base across k up to 256' only for Qwen2.5-Math-7B (Qwen3-4B was evaluated up to k=64, and on Llama every RL method fell below base at large k) and 'often matches or surpasses' PPO/GRPO.
- **C07.10-K19** (number corrected). Table 2 values match (GRPO 44.12, Clip-Higher 43.96, Clip-Cov 44.96, KL-Cov 43.54, Entropy-Adv 45.54, DAPO 43.96, Rand-Pos-Clip 44.88; entropy 0.017 to 0.539), but the spread 43.54 to 45.54 is 2 points, not about 1; Rand-Pos-Clip's pass@64 (73.13) is also below Clip-Cov (75.83); a second paper (2602.09782) shows larger gaps on AIME24 on the same model. Corrected claim: Under one shared setup (Qwen2.5-Math-7B), GRPO, Clip-Higher, Clip-Cov, KL-Cov, Entropy-Adv and DAPO differ by about 2 points on in-domain average Avg@64 (43.5 to 45.5) despite final entropy ranging about 0.017 to 0.54; a random-token control (Rand-Pos-Clip, 44.88) matches Clip-Cov (44.96) on Avg@64, though not on Pass@64 (73.13 vs 75.83).
- **C07.10-K10** (now single-source: only one opened source, code check).
