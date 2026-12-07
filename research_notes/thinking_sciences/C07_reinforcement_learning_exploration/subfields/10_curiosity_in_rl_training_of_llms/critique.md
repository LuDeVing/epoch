# C07.10 Curiosity in RL training of LLMs: cross-check critique

Checker re-opened (PDF text, pdftotext) CDE (2509.09675), Entropy Mechanism (2505.22617), DAPO (2503.14476), Yue et al. (2504.13837), IMAGINE (2505.17621), MERCI (2510.16614) and Spurious Rewards (2506.10947). PDFs deleted afterwards.

## Numbers confirmed
- Cui: 73% entropy consumption and 76% gain in first 200 of 2400 steps; Table 2 (7B: 38.6 / 38.8 / 40.4 / 40.6; 32B: 45.8 / 47.2 / 50.3 / 52.2; AIME25 16.2 to 30.8).
- DAPO ablation ladder 30, 36, 38, 41, 42, 50 (AIME24 avg@32).
- MERCI Table: GRPO 40.5 to 42.2; DAPO 42.2 to 44.9; AIME25 mean 11.2 to 13.4 and 16.5 to 18.4; AIME24 28.7 to 29.6 and 31.9 to 35.2.
- IMAGINE: AIME24 Pass@1 0.30 to 0.3667 (22.23%); Avg@32 0.3073 to 0.3667 (19.33%); Countdown-34 0.6711 to 0.7132; Countdown-4 0.3872 to 0.4739.
- Yue: SE gap above 40 points for all RL algorithms (GRPO 43.9, RLOO 42.6 in-domain).
- Spurious Rewards: +21.4 random, +24.1 incorrect, +29.1 ground truth, Qwen2.5-Math-7B MATH-500.

## Corrections made
1. CDE headline "+3 on AIME" is overstated. Table 1: AIME24 Avg@16 20.8 to 23.3 (+2.5), AIME25 21.0 to 23.5 (+2.5). Evidence a01 and a04 used "about +3" and a swapped AIME24 value (21.0 to 23.5); b01/c02 are correct.
2. CDE AIME24 Pass@16 gain is +6.6 (41.9 to 48.5); the text claims "about 8 points". The text overstates its own table.
3. CDE Table 2 disagrees with Table 1: AIME24/AIME25 columns appear swapped, GRPO AMC Pass@16 is 91.1 in Table 2 vs 89.1 in Table 1. Table 1 is used as authoritative; the staircase row in Table 2 equals Table 1's PPL-bonus row with columns swapped.
4. CDE PPO critic: AIME25 Pass@16 jumps 33.7 to 45.5 at 4 heads but 37.1 at 8 and 38.8 at 16, and 2 heads gives MATH 83.2 (below baseline 86.6). The "saturates at 4 heads" reading is weak; the pattern is noise.
5. PPO plus PPL bonus gains are small (+1.2 avg) and AIME25 Pass@16 slightly drops (33.7 to 33.5).
6. Cui Clip-Higher on 32B: AIME24 +13.8 but MATH-500 -7.0 (84.2 to 77.2). Baseline AIME24 for GRPO is 21.8 here but 30 in DAPO (same base model class), so baselines differ by 8 points across papers.

## Contradictions between sources
- Yue (RLVR narrows pass@k at large k) vs ProRL (long RL with KL resets expands pass@k). Not resolved; training length and regulariser are confounds.
- Entropy bonus: Cui and AEnt say plain entropy bonus fails; Cheng et al. say an advantage-side entropy term works. Both can be true (loss vs advantage placement).
- Spurious rewards and entropy minimisation improve Qwen with no signal; this undermines attribution of any bonus gain to "exploration".
- Exploration vs exploitation as trade-off (token entropy view) vs uncorrelated (hidden-state effective rank, Huang et al.).

## Weak spots
- Almost all gains are +2 to +6 points on one model family (Qwen), no seeds or confidence intervals, AIME sets of 30 problems (one problem is 3.3 points at Pass@1).
- No head-to-head comparison of CDE, IMAGINE, MERCI on a shared benchmark, base model and compute.
- CDE is a technical report with 4B base and reduced compute.
- Decay requirement (no-decay gives zero gain) hints that benefits may be an early-training effect rather than lasting exploration.

## Only seen in snippets or not opened
b20, b21, b22 (2026 agent exploration papers), a27 (ICM, abstract only), a23 and c23 (COPO, via CDE description), Cheng et al. exact tables, He et al. unlikeliness reward numbers, Pass@k training exact numbers, Xie et al. UCAS (abstract), TTRL, Intuitor, EM papers (abstract level), ProRL, NSR tables only partly read.

## GAPS
1. Does any exploration bonus (CDE, MERCI, IMAGINE) give a gain on a non-Qwen model family with seeds and confidence intervals? (Decides whether the effect is real.)
2. Head-to-head: CDE vs MERCI vs IMAGINE vs Clip-Cov on one base model, one data set, equal compute.
3. Is the benefit of a decayed bonus only faster early learning, with the same final accuracy under longer training?
4. Does ProRL's pass@k expansion survive replication, and which ingredient (KL reset, task diversity, length) matters?
5. Do 2026 multi-turn agent exploration papers (b20 to b22) report measured gains, and do they transfer to scaffold-level exploration with no training?
6. Do curiosity or novelty signals at inference time (resampling at high-entropy fork tokens, perplexity-guided selection) help at equal tokens versus plain best-of-N or majority vote?
7. Does confidence-correctness calibration collapse (CDE) also occur in prompt-only agents over many reasoning rounds, and can it be measured?
8. How much of reported gains over GRPO remain after controlling for spurious-reward and entropy-minimisation baselines?
9. Evidence for LLM curiosity in open-ended or non-verifiable tasks (no checker), where exploration bonuses have no ground-truth reward.

## Gap search results
Evidence in evidence_d.jsonl (d01 to d16, 15 opened in full text, d16 snippet only). Claims K01, K08, K09, K17, K18 updated, K19 to K24 added.

1. Non-Qwen gain with seeds: PARTLY CLOSED, negative. ExpDis (d01, d02) tests Ministral-3-3B and Qwen3. A novelty bonus inside the reward lowers accuracy (3 seeds per weight, all weights). Gains appear only with explorer/student decoupling. No CDE, MERCI or IMAGINE test on a non-Qwen family was found. PREPO (d15) shows a Llama-3.1-8B gain but it is a data-efficiency method.
2. Head-to-head: PARTLY CLOSED for entropy methods only (d05, d08): GRPO, Clip-Higher, Clip-Cov, KL-Cov and others sit within about 1 point on Qwen2.5-Math-7B. CDE, MERCI and IMAGINE still have no shared-setup comparison. OPEN for those three.
3. Decayed bonus only early speed-up: PARTLY CLOSED. Longer plain training (4x steps) does not match explore-then-distill (d03), but no one ran CDE to convergence. OPEN for CDE specifically.
4. ProRL replication: STILL OPEN. BroRL (d11) is the same group and confirms a plateau after about 3000 steps. ProRL has no ingredient ablation (d10); its own data show gains vanish where the base already knows the task. ExpDis (d04) sees almost no pass@k expansion from plain DAPO at 300 steps.
5. Agent exploration papers: CLOSED. SGE (d12) and the state-space penalty paper (d13) were opened and report measured gains; SGE shows RND and entropy bonuses do not exceed base max pass@k. Transfer to scaffolds is a hypothesis; tests proposed in K18.
6. Inference-time novelty at equal tokens: PARTLY CLOSED. EAGer (d14) saves 59 to 64% tokens against full parallel sampling at similar pass rate, but was not compared with adaptive majority vote and uses 30-problem sets. OPEN against voting.
7. Calibration collapse in prompt-only agents: OPEN. Training-time collapse is now replicated on Qwen and Llama (d07), so K17 is upgraded to established, but no prompt-only measurement was found.
8. Gains after spurious-reward and entropy-minimisation baselines: PARTLY CLOSED. A random-token control matches Clip-Cov (d06) and clipping alone moves entropy (d09). No paper re-ran CDE, MERCI or IMAGINE against spurious-reward baselines. OPEN for those.
9. Curiosity in non-verifiable tasks: OPEN. Search budget ran out and arXiv API rate-limited; nothing opened.

Search note: WebSearch budget was exhausted by shared use after one successful query, and the arXiv API returned 429 for several queries, so gaps 7 and 9 and the ProRL replication search are limited by tooling, not by absence of papers.
