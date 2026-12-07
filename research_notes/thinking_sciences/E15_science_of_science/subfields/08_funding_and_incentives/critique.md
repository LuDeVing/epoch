# E15.08 Funding and incentives - cross-check and critique

## Note on the previous run
The task said critique.md, claims.jsonl and evidence_d.jsonl might exist. Only evidence_a/b/c.jsonl were present, so claims.jsonl (19 claims, E15.08-K01 to K19) and this file were written fresh. No evidence_d.jsonl exists.

## Re-opened numbers (full text or API abstract read this session)
1. Si et al. 2024 (arXiv 2409.04109, PDF): novelty 4.84 / 5.64 / 5.81, N=49 ideas per condition, Welch with Bonferroni. CONFIRMED. Added detail: the table counts 109 reviews per condition, so a02/b12 "298 reviews total" should not be read as per-condition.
2. Si et al. 2025 (arXiv 2506.20803, PDF): ideation 4.912 vs 5.778 (FDR p=0.035); AI novelty drop -1.049, difference p=0.025. CONFIRMED. Note p-values are FDR-corrected.
3. Nagarajappa 2026 (arXiv abstract): recall 78.95 (TF-IDF) vs 45.82 (LLM), false negatives 68 vs 175. CONFIRMED. Direction: the first number in c10's pairs is TF-IDF, the second is the LLM. Accuracy and precision were NOT visible in the abstract; they remain from the earlier read of the PDF.
4. Bol et al. 2018 (PMC): about 180,000 euro extra after 8 years; full professor 19% vs 28% (+47%, P<0.05). CONFIRMED. Extra detail: gap was 40,000 euro after 4 years; mid-career grant win rate 26% vs 10%.
5. Teplitskiy et al. 2022 (Europe PMC abstract): 20,538 + 6,785 manuscripts, +6.5 points novelty, +16.3 conventionality, +7.0 editors. CONFIRMED. These are top-versus-bottom quintile differences, not baseline-relative effects.
6. Fang et al. 2016 (Europe PMC abstract): 102,740 grants with percentile 20 or better, poor discriminator. CONFIRMED for N; slope and r2 not re-checked (PMC blocked by bot check).
Not re-opened (taken on trust from earlier reads): Azoulay 2011 (+39, +55, +97 percent; 35 percent flops), Pier 2018 (ICC 0), Machado 2026, Thelwall 2026 rho values.

## Corrections
- Direction of the c10/c24 numbers fixed as above (c24 wording "found 148 ... 175 false negatives vs TF-IDF 68" is consistent with LLM recall 45.82%).
- b15: agreement 62.6% (87/139) vs 60% in the abstract: the paper body figure is used.
- a17: "top-bottom quintile" difference, as noted.
- a05/b08: the 8% and 19% time figures are cited from other surveys, not measured by the paper.

## Contradictions
- Peer review conservatism: Teplitskiy (journals, novelty favoured) vs Machado (LLM judge rejects novel grants) vs Packalen (NIH more conservative). Different settings: manuscripts vs proposals, humans vs LLM. The "risk-averse funding" premise is not established for grants by direct causal evidence.
- Prediction of outcomes: Fang (percentile weakly predicts) vs Li and Agha (positive across range, as cited). Fang itself disputes by restricting to funded grants; selection on the outcome range explains much of the gap.
- Reliability: Pier (ICC 0) vs Heyard (ICC 0.82-0.85 on panel scores). Panel averaging and consensus changes the picture.
- LLM judges: Ding 2025 (rho about 0.6) vs Thelwall 2026 (about 0.26) vs Nagarajappa (recall 46%). Task, scale and metric all differ.

## Weak spots
- Almost all causal funding evidence is observational (Azoulay uses matching; Bol uses regression discontinuity near cutoff).
- LLM grant studies use small samples (Machado 139, Sandstrom 142) and one or two models, mostly open models (Gemma 3 27B).
- Relevance to the agent is indirect: no study here runs an agent under different internal incentives.
- Seen only in snippets or abstracts: a27-a29, b05-b07, b24, b25 (as cited), Latona 2024, Lu 2024 abstract only, Thakkar 2025, b22, Marie Curie retrospective.
- The Machado, Kousha and "Council of Personas" papers are 2026 and not peer-replicated.

## GAPS
1. Does an LLM judge's conservatism on novel items replicate across models and funders (other than GPT-4o on FWF with 139 proposals)?
2. Does any study show that an internal "tolerance for early failure" setting in an LLM search loop (Azoulay analogue) changes top-decile outcomes at equal tokens?
3. How much of LLM-LLM agreement (0.34) is shared bias, and does mixing different model families reduce it?
4. Do LLM pre-screens (high recall) change which novel proposals reach experts, in a field test, not an offline replay?
5. What is the causal evidence that funding lotteries (New Zealand, Swiss, Volkswagen) raise novelty or cut workload?
6. Can an agent's pre-execution score be improved to predict execution outcomes (Si 2025 shows near zero correlation)?
7. Are the Fang slopes and r2 reproduced on non-NIH data (ERC, NSF) and with full-range data?
8. What is the effect of reward shaping (volume vs verified correctness) on LLM agents' false-claim rates, parallel to Smaldino-McElreath?
9. Do novelty claims in text (Kousha) bias LLM judges more than human judges?
10. Which agent-side metric corresponds to "flop rate" and "top 1 percent" for tests like HHMI vs NIH?

## Gap search results
Evidence is in evidence_d.jsonl (d01-d19). WebSearch budget ran out after 5 calls; Semantic Scholar and OpenAlex returned 429 and arXiv API returned empty, so leads came from 5 searches plus known papers opened by WebFetch or pdftotext.

1. LLM-judge novelty conservatism across models and funders: STAYS OPEN. No replication found (d05). HindSight (d06) shows the opposite sign for a different judge: Qwen3-32B novelty rating correlates -0.291 with later real impact, so LLMs can overvalue novel-sounding ideas. LLM-REVal (d10) shows topic and style bias instead. K14 now "contested".
2. Failure-tolerance setting in an LLM search loop: STAYS OPEN. Nearest is AIRA-dojo (d15): operators were the bottleneck, exploration constant changes marginal, debug probability not ablated. AI Scientist-v2 (d16) has no ablation.
3. Shared bias in LLM-LLM agreement: MOSTLY CLOSED. Self-preference scales with self-recognition (d01), is partly legitimate but 73-86% harmful when the judge errs (d02), and is up to 20.15x on code (d03). Mixed committees help (GPT-5 20.15 to 4.18) but errors are shared (alpha 0.154-0.308) and judge quality beats family diversity (d04). The 0.34 LLM-LLM figure was not decomposed.
4. Field test of LLM pre-screens: STAYS OPEN (d19). Only offline replays exist.
5. Causal evidence for lotteries: PARTLY CLOSED, negative. One randomized trial (d11): publications rate ratio 0.95 (0.67-1.39), citations 1.06, underpowered, no novelty or workload outcome. Applicant survey (d12): 63% accept, no reported change in preparation time. SNSF paper (d13) is design not outcome. No evidence that lotteries raise novelty.
6. Improving pre-execution prediction: CLOSED in part. Fine-tuning on outcomes gives 77.0% (zero-shot 51.9%), 64.4% vs 48.9% for NLP experts, 63.6% on 33 unpublished pairs (d07, d08). Not reachable by scaffold alone; HindSight (d06) warns against ranking by judged novelty.
7. Fang slopes on non-NIH data: STAYS OPEN. Another NIH institute (NHLBI, 1,492 grants) agrees (d17); NSF and NWO leads were not openable (d18). SNSF ICC shows range dependence (d13).
8. Reward shaping and false claims in LLM agents: CLOSED in direction. d14: 30.5% vs 2.9% spontaneous hacking, 74.6% when allowed, evasion 7 to 56 of 150 pairs over five rounds, detailed feedback 40.5% vs 20.3%. A volume-versus-verified A/B in the Smaldino-McElreath style is still not run.
9. Novelty claims bias LLM vs human judges: PARTLY CLOSED. LLMs echo self-disclosed limitations 4.5 times more than humans and are steerable by hidden text (d09); direct novelty-claim wording test not found.
10. Agent-side flop-rate and top-1% metrics: STAYS OPEN, no source. Proposal: share of runs ending in verified failure, and share of tasks in the top decile by held-out score.
