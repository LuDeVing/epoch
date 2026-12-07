# B03.08 Link to variational methods: cross-check and critique

## Numbers re-opened this session (from PDF text) and verdicts
1. TRICE (Phan 2023), BBH: STaR 62.0, rejection sampling 64.6, TRICE no CV 67.8, with CV 72.8; valid rationales 98.7 vs 91.6 percent. CONFIRMED.
2. Zhou 2025, Qwen3-4B-Base: math average 21.38 to 55.72; MATH500 45.30 to 88.30; AIME24 4.79 to 31.67; other-domain 18.26 to 46.12; 8B 33.30 to 62.77. CONFIRMED (Table 1).
3. Hu 2024 GFlowNet arithmetic: 95.2 / 75.4 / 40.7 vs SFT 72.1 / 19.6 / 12.8 vs PPO 30.6 / 13.7 / 5.6; n-shot CoT 10.2 to 35.5 (3 operands). CONFIRMED.
4. Hu 2024 SUBJ table: CORRECTION. Row order in the PDF is few-shot prompting (61.3 / 61.8 / 65.8), supervised fine-tuning (64.3 / 69.1 / 89.7), GFlowNet (71.4 / 81.1 / 87.7). c09 mislabelled 61.3 and 65.8 as "supervised" and 89.7 as "few-shot-style". b18 has it right. Real picture: at 50 labels SFT (89.7) beats GFlowNet (87.7); at 10 and 20 GFlowNet wins. c09's numbers field is wrong; trust b18.
5. LaTRO: Mistral-7B 47.8 to 67.3 greedy; Phi-3.5 74.0 to 90.5 with self-consistency (paper text); averages 12.5, 13.1, 9.6, 13.2; ARC +1 / +2.4 average. CONFIRMED from paper text. Note c13 says "Phi-3.5 74.0 to 90.5": the paper text gives this pair as the largest self-consistency gain, but the extracted table is scrambled, so the per-model attribution rests on the text only.
6. Kong 2025 LTM: 10.95 vs 11.5 (GPT-2-Large), 3.05 validation perplexity, 52.2 and 91.7 percent reductions. CONFIRMED as stated by the authors in the abstract; c15 and b21 give the same numbers (not independent).
7. Alemi 2018: rate 0.0002 vs 0.4999 nats, 209 runs, 12 architectures, best ELBO 80.2 nats at R=0. CONFIRMED.
8. Wake-sleep digits: 4.8 percent error vs 6.7 percent for the comparison method. CONFIRMED (the 4.8 and 6.7 lines were found; the comparison method name was not re-checked).
9. STaR: 89.5 percent after 16 iterations vs 76.3 for no-rationale baseline; 25.0 percent of data without rationalisation. CONFIRMED.
10. BoLT: 25.4 vs 5.74 (raw) vs 19.4 (synthetic CoT paraphrase) on MATH, 1.1B model. CONFIRMED.

## Contradictions and weak spots
- Hu 2024 table: see correction 4. Do not cite "GFlowNet beats supervised" at 50 labels.
- Posterior collapse: Bowman 2016 (fix with annealing and word dropout), Alemi 2018 (the ELBO itself is under-specified), Lucas 2019 (the ELBO is not to blame; model and data are). These explain it differently; K05 is contested.
- Deep active inference: Tschantz 2019 and Millidge 2019 report wins; the independent rebuild (Champion 2023) found only DQN and one reward-only variant solved dSprites under epsilon-greedy and none with softmax. The sample-efficiency claim compared a stopped agent (100 epochs) to DDPG at 1500 epochs, 5 seeds only. Millidge's runs are bimodal (near-optimal or near-zero), so the mean hides it.
- Active inference vs RL (Sajid 2021, c08): labelled replication by the collector, but it is the original authors' own comparison, not an independent replication. Treat as model/primary.
- LLM variational-reasoning gains are for trained models (fine-tuning), different base models and data (Qwen3 with Bespoke-Stratos-17k; PaLM 2 prompt tuning; GPT-J 6B). None is a scaffold test at equal tokens, and the baselines differ between papers, so cross-paper sizes are not comparable.
- Prakki 2024 (active inference controller over LLM): no accuracy result and no baseline. Weakest LLM item.
- Kong 2025 perplexity claims are self-reported by one group; the 91.7 percent figure is against GPT-2-scale models trained with different data budgets.
- Xie 2022 explains in-context learning on synthetic data only; the real-LLM extension is by analogy.

## Seen only in snippets or not opened
- a16 Neal and Hinton 1998 (PDF unreadable; claims taken from other papers).
- a17 Wikipedia Active inference (not opened; the claim is confirmed by Sajid 2021 and Mazzaglia 2022).
- c19 Helmholtz machine book summary (not opened; a05 covers the Dayan et al. paper itself).
- No evidence_d.jsonl exists in this folder, so there is nothing to continue; the gap searcher should continue claim numbering from K18.
- Not covered by any file: Jordan et al. 1999 on variational methods; Hoffman and Johnson; IWAE (Burda 2016); beta-VAE; diffusion-model ELBO; RLHF as KL-regularised variational inference (the KL to the reference model); variational inference for test-time compute and process reward; failed replications of VAE-style LLM work.

## GAPS (most decision-relevant first)
1. Does any study compare a latent-rationale sampling scaffold (several rationales, weight by answer agreement, no training) against plain self-consistency at equal tokens? This is the nearest test to our agent.
2. KL-regularised RLHF and GRPO are variational objectives with a KL to a reference model: what do measured results say about the KL weight and loss of diversity or exploration (2023 to 2026)?
3. Do variational-reasoning gains survive on hard tasks (AIME, GPQA) and in independent replications, or only for the authors' base models?
4. Is there an independent measurement that an LLM's chain of thought is a faithful latent (answer changes when reasoning is corrupted), connecting the posterior-collapse literature to LLM reasoning?
5. Does an explicit information-gain (epistemic) term in question or probe selection beat reward-only selection in LLM agents, with baselines? The Prakki-style controller lacks any.
6. Importance-weighted and multi-sample bounds (IWAE, Zhou's K-trace bound): what do tighter bounds buy in measured LLM results as K grows, and at what token cost?
7. Amortised vs per-instance inference: when does iterative test-time refinement of a latent (Kong 2025, BoLT) beat a single forward pass at equal compute, from independent groups?
8. Mean-field underestimation of posterior variance: any LLM evidence that variational self-training collapses diversity (mode seeking reverse KL vs mass covering forward KL), measured by diversity or pass@k at large k?
9. Is there independent evidence that the free energy principle's variational claims (Markov blanket) matter for artificial agents, beyond the formal critique (Aguilera 2022)?

## Gap search results (evidence_d.jsonl, d01 to d20; claims K18 to K25 added; K11 and K17 updated)
1. Gap 1 (latent-rationale sampling vs self-consistency at equal tokens): PARTLY CLOSED. Self-consistency is itself the training-free marginaliser, and likelihood weighting adds nothing (d01). A particle filter with a trained PRM beats voting at equal generation count (d02), but no equal-token test of agreement-weighted rationales without a verifier was found. Stays open at that point.
2. Gap 2 (KL weight, diversity): CLOSED with caveats (d07 to d11). KL weight is rarely swept; Gao shows the KL penalty acts like early stopping, Cui shows a reference-KL sweep keeps entropy but not accuracy, Yue shows a small KL lowers pass@128, Wang shows forward KL gives more diversity.
3. Gap 3 (hard tasks, independent replication): PARTLY CLOSED, negative. Spurious-reward and contamination studies (d12, d13) show base-model dependence. No independent replication of TRICE, LaTRO or Zhou 2025 on AIME or GPQA found. Open.
4. Gap 4 (CoT as faithful latent): CLOSED (d14 to d16). Faithfulness is task and size dependent.
5. Gap 5 (information-gain selection): CLOSED (d17 to d19), with matched-token comparison (UoT) and a human study. Prakki remains the weak item.
6. Gap 6 (tighter bounds, K): CLOSED for the VAE side and sampling (d03 to d05); no LLM study of IWAE-style K-trace bound token cost was found.
7. Gap 7 (amortised vs per-instance): PARTLY CLOSED from VAEs only (d06); no independent LLM equal-compute test. Open.
8. Gap 8 (diversity collapse, mode seeking): CLOSED for RL and DPO (d09 to d11); not tested for variational self-training such as TRICE or LaTRO specifically. Open for those.
9. Gap 9 (FEP independent evidence): OPEN. Only a second formal critique (d20); no empirical artificial-agent test of the Markov-blanket claim found.
Notes: d02 Table 1 and d11 Table 2 columns were scrambled in extraction, so only text-stated numbers were used; the Handa and Piriyakulkij results are in figures only. Did not use WebSearch.
