# Critique: F03.03 Laboratory studies and ANT (cross-check)

## Corrections made (sources re-opened this session)
Re-opened: Si et al. (arXiv 2409.04109), Lu et al. AI Scientist (2408.06292), Schmidgall et al. Agent Laboratory (2501.04227).
1. Si et al.: the two novelty pairs are both right but are different tests. 5.64 vs 4.84 (AI vs human) and 5.81 for AI+rerank treat each review as a data point (109 reviews per condition, Test 1). 5.62 vs 4.86 and 5.78 average per idea (N=49, Test 2). N=49 writers, N=79 reviewers, 298 reviews confirmed. a23 and b16 do not conflict. Do not mix the pairs.
2. AI Scientist Table 3 (diffusion): Sonnet 3.5: 51 ideas, 49 novel, 38 passed, 38 completed, mean 3.82, max 6.0, $250 (confirmed). GPT-4o: 41 novel, 17 passed, 16 completed, mean 3.70, max 5.0, $300 (b11 said 17 passed, c04 said 16 completed: both right, different columns). DeepSeek Coder: mean 3.32 (c04 said 3.21: wrong), 31 completed, $10. Llama-3.1 405b: mean 2.30 (c04 said 2.31), $120.
3. AI Scientist reviewer: 70% accuracy, F1 0.57 vs 0.49, AUC 0.65 vs 0.65, human-human correlation 0.14 vs LLM-average human 0.18 confirmed. Note the paper's human accuracy is 73%, and the LLM F1 win depends on a threshold of 6.
4. Agent Laboratory: 6.1 vs 3.8 (-2.3), clarity 3.6/4 vs 2.4/4, backend means 3.5/3.8/4.0, co-pilot 4.13 (+0.33), accepted NeurIPS 2024 average 5.85 (-2.05) confirmed. Co-pilot utility 3.5/5, continuation 3.75, satisfaction 3.63, usability 4.0 confirmed.
5. Not re-verified (source not located by arXiv ID in time): Rios-Garcia et al. 2026 (68%, 71%, 26%, 41.4% vs 1.5%), Park et al. TrueSkill and d=8.16, Beel et al. (42% fail, median 5 citations), co-scientist IC50. Treat these as opened by the first-pass agents only. Note that "41.4%" also appears in PaperBench (ML PhD baseline), a different study; do not confuse.

## Contradictions between sources
- Si et al. 5.64 vs 5.62 (above): same data, different test.
- a21 versus b14/c18: "6.1 vs 3.8" is overall score; "3.6 vs 2.4" is clarity on a 4-point scale. Different scales.
- a22 says 4 of 7 manuscripts flawed; b12 says the run was a single student on one task, so the 42% failure rate is a lower bound at best and one domain.
- b01 argues the Bayesian and constructivist accounts are incompatible but also says they overlap; the 75% fewer competitors (b04) number is an encyclopedia summary, not from the book text.

## Weak spots
- ANT and laboratory studies give no effect sizes or replications. The only "tests" are LLM-agent papers that do not use ANT; b22, b25, b26 found none.
- All LLM-science evidence is graded by LLM reviewers or the system's own metric (Elo, reviewer). Human ground truth is small (N=3 papers, 4 runs, 7 experts).
- Single-observer ethnography (N=1 lab); the central case predates the fieldwork.
- Scaffold effect is weak in c15 (1.5% of variance) while the model dominates; this challenges any scaffold-centred reading of this subfield.
- No LLM paper tested "inscription", "translation" or "tacit knowledge" directly.

## Only seen in snippets (opened:false)
a27 (Knorr Cetina book), a28 (Collins and Yearley), a29 (Science in Action), b05 (TEA set), b08, b09 (Bloor), b10, c24 (Hao et al.), c25, c26, c27, c28 (Virtual Lab: 92 nanobodies).

## GAPS
1. Does any experiment show that a scaffold step adds value beyond the model at equal tokens in autonomous research (c15 says scaffold explains 1.5% of variance)? Find replications of that split.
2. What is the real rate of hallucinated or unsupported numeric results in agent-written papers, with and without a "only include results you directly observed" rule? Only anecdotes exist.
3. Does an LLM critic match human reviewers on ground truth (accepted or replicated results), not just accept/reject agreement of low reliability (0.14 correlation)?
4. Original Hao et al. (Nature) on 41.3 million papers: open it and verify the 3x output, 5x citations and topic narrowing figures.
5. Open Knorr Cetina (1999) and Collins (1974): get exact counts for the TEA laser (how many of about 12 labs succeeded and how) and the epistemic cultures claims.
6. Collins and Yearley's critique and Bloor's "Anti-Latour": what are the strongest objections, and has anyone tested an actor-listing step on reasoning tasks?
7. Is there any measured test of tacit-knowledge transfer in LLM agents (paper only vs paper plus worked trace) at equal tokens?
8. Do Rios-Garcia's trace-intervention results (injecting 1-2 steps) replicate on other domains?
9. Does the Virtual Lab (Nature 2025) multi-agent design outperform a single agent at equal tokens?
10. Does the actor-type result in ActorBreaker (77.7%) reflect ANT-style structure or just prompt diversity?

## Gap search results
Opened this session (evidence_d.jsonl, d01-d15): Rios-Garcia et al. 2026 (full PDF), ActorBreaker (full PDF), Si et al. Ideation-Execution Gap (full PDF), Hao et al. Nature (page, paywalled body), Virtual Lab Nature (page, paywalled body), Wikipedia ANT critiques. arXiv API, Semantic Scholar and OpenAlex returned 429 and web search budget ran out.

1. Scaffold beyond model: PARTLY CLOSED. The 41.4% vs 1.5% split is real but rests on 3 models and only 2 near-identical scaffolds (ReAct, tool calling). It does not test epistemic-check steps. No replication found. (K23)
2. Rate of invented numbers with/without rule: OPEN. Only untested-claim (53%) and evidence-ignored (68%) rates exist. (K27)
3. LLM critic vs ground truth: PARTLY CLOSED. Si et al. execution study: LLM ideas drop 1.0-2.0 points after execution, human ideas about 0; plan-stage scores do not predict outcomes. Still no LLM-critic vs replicated-results test. (K22)
4. Hao et al.: CLOSED. 41.3 M papers; 3.02x papers, 4.84x citations, 1.37 years earlier to leader; topics -4.63%, engagement -22%; detector F1 0.875. (K20)
5. Collins 1974 and Knorr Cetina: OPEN. Primary text blocked (403, bot page). TEA counts remain secondary.
6. Critics: PARTLY CLOSED. Collins and Yearley, Amsterdamska named from a secondary source; Bloor not read; no actor-listing test on reasoning tasks. (K26)
7. Tacit transfer in LLM agents: OPEN. Closest is trace injection in the same task (K24), not a new-task transfer test.
8. Trace-intervention replication: OPEN. Not found; search failed.
9. Virtual Lab vs single agent: OPEN. No control in the accessible text; 92 designs, two improved binders. (K25)
10. ActorBreaker: PARTLY CLOSED. Success rises with actor types (GPT-4o 44% to 80%), diversity is higher, but no equal-prompt-count non-ANT control, so ANT credit is untested. Table averages for baselines differ slightly from the text (Crescendo 49.3 vs 45.0; CoA 19.3 vs 18.3). (K19)

Corrections to earlier notes: Rios-Garcia labels came from a Claude Sonnet 4.5 pipeline with expert calibration (agreement checked on 25 traces), not purely hand labels; "5x citations" in Hao is 4.84x.
