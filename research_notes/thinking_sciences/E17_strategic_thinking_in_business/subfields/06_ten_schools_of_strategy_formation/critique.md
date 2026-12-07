# Critique and cross-check: E17.06 Ten schools of strategy formation

## Numbers re-opened this session (10)
Confirmed against source text (scratch copies under D:/research_scratch/E17.06):
1. Csaszar et al. 2024: LLM plans +0.14 SD (p<0.001), investment likelihood +2.55 (SE 0.94), LLM vs judges r=0.52. Confirmed.
2. Schwenk and Shrader 1993: d=.400 (growth) and .415 (return). Confirmed.
3. Boyd 1991: overall r=.151. Confirmed (via a review text).
4. Brinckmann et al. 2010: d=0.20. Confirmed (via Frese et al.).
5. Kiechel 1984 "fewer than 10 percent" quoted in Mintzberg 1990. Confirmed, and it is second hand.
6. Alekseenko et al. 2025: human means 27.05 and 36.73, LLM gaps 10.11 to 16.77. Confirmed.
7. Hamann et al. 2023: 183 samples, 84 new. Confirmed from the Crossref abstract.
8. Vending-Bench: Sonnet 3.5 $2,217.93, o3-mini $906.86, human $844.05; days 102/86. Confirmed from the arXiv PDF.
9. Csaszar, Peterson and Wilde 2026: 870 pairwise comparisons, 346 Prolific managers, Gemini 2.5 Pro 0.74. Confirmed. Correction: the 870 comparisons are per model (double round robin), not in total.
10. Dell'Acqua et al.: the 19 point drop was opened earlier; 84.5/70.6/60.0 and 43%/17% remain search summary only (SSRN blocked).

## Corrections and housekeeping
- Brath et al. author order differs between a21 and b13 (Bradley/Jonker vs Jonker/Bradley). Same paper (arXiv 2406.10249).
- Many lines repeat the same source (a19/b11/c01, a20/b12/c03, a08/b07). Counted as one source in claims.
- Hamann et al. moderators are task interdependence and uncertainty avoidance; "manufacturing and larger firms gain more" is a secondary finding.
- Claim K01 independent_sources set to 1 (all lines are Mintzberg and Waters).

## Contradictions
- Boyd (very weak) vs Miller and Cardinal (real effect) on nearly the same data.
- Mintzberg (planning cannot create strategy) vs Ansoff (planning-fit raises success); neither ran a shared test.
- Csaszar: LLM plans beat entrepreneurs on average, but not against accepted plans. Headline hides this.
- Foresight paper: LLMs beat humans, but aggregation did not help; Doshi et al. say aggregation helps. Different task and models.

## Weak spots
- No empirical test of the ten schools on LLMs exists (c22). Evidence is by analogy.
- Most LLM business studies use GPT-3.5 or GPT-4 and tiny item sets (10 plans, 30 projects, 60 models).
- Planning meta-analyses show correlation; causality is unresolved.
- Mintzberg and Waters' evidence is case-based with no counts.
- Brews and Hunt (a18, b06), Ehn and Zheng (b16), Moneta (b14), c05, c09, c21, c26, c27 were not fully opened (abstract, snippet or blocked publisher page).
- Dell'Acqua subgroup figures and Doshi correlations unverified.

## GAPS
1. Does an explicit up-front plan step help an LLM agent at equal tokens, and does the benefit shrink when tool outputs change mid-task (the environment-predictability moderator)?
2. Does a plan-then-revise loop beat plan-only and revise-only at equal tokens (the Brews and Hunt complementarity claim)?
3. What are the exact Doshi et al. (SMJ 2025) correlations between aggregated LLM rankings and experts, and how many samples are needed?
4. Do LLM strategy advice and plans hold up with current frontier models (Csaszar's GPT-3.5 result, and the accepted-plans null)?
5. Is there any measured link between school-specific prompts (design, positioning, learning, configuration) and answer quality?
6. Why do models fall for the wrong but persuasive strategy answer (Dell'Acqua), and does a verify step remove the 19 point loss?
7. What drives the convergence on conventional strategy in FuzzyDecisionBench, and can a diversity step reduce it at equal tokens?
8. Which planning-performance moderators (uncertainty avoidance, task interdependence) have clear analogues for agent tasks?
9. Were the Mintzberg-Waters strategy types ever coded in a replication with counts (Ehn and Zheng 2006 was not read)?

## Gap search results
Evidence in evidence_d.jsonl (d01-d18). Claims K09, K11, K12, K13, K16 updated; K19-K23 added. Web search budget ran out, and arXiv, Semantic Scholar and OpenAlex APIs were rate limited, so gaps 5 and 9 stayed open.

1. Plan step at equal tokens and environment predictability: PARTLY CLOSED. ADaPT: Plan-and-Execute equals ReAct on ALFWorld (43.3 vs 43.3), worse on WebShop (17.0 vs 32.0), better on TextCraft (27.0 vs 19.0). Plan-and-Act: static planner 9.85 to 14.21 on WebArena-Lite, authors blame stale plans on dynamic content. FuzzyDecisionBench: a written plan (63.1%) did not beat none (65.5%). Budgets are comparable, not token-matched.
2. Plan-then-revise vs plan-only vs revise-only: PARTLY CLOSED. Plan-then-revise wins over both plan-once and ReAct (ADaPT 71.6 vs 43.3; replanning +10.31 over static). No revise-only arm at equal tokens exists.
3. Doshi correlations: CLOSED. Study 1 comprehensive Pearson 0.675, Spearman 0.463 (37,878 pairs); study 2 0.663 and 0.720; scale beats diversity; non-experts 0.447/0.416. No sample-size curve beyond three aggregation levels.
4. Frontier models: PARTLY CLOSED. Csaszar GPT-3.5 result confirmed as concentrated in rejected plans (+7 pp acceptance, p=0.003; cancelled for accepted plans; 10 plans). No frontier replication of plan writing found. Frontier evidence on judging: Gemini 2.5 Pro 0.74; on deciding: FuzzyDecisionBench closes 33.3-69.1% of the gap.
5. School-specific prompts vs quality: OPEN. No direct test found (search partial).
6. Wrong persuasive answer and verify: PARTLY CLOSED. Dell'Acqua 84.5/70.6/60.0 confirmed from the paper; coherence +1.47/+1.05 even when wrong; the prompt-training arm did worse; challenged models escalate persuasion (summary page only). No test that a verify step removes the 19-point loss.
7. FuzzyDecisionBench convergence and diversity step: OPEN on the cause and the fix. Convergence is documented (4 of 11 models found the better startup idea); no diversity-step test.
8. Moderators with agent analogues: PARTLY CLOSED by inference. Environment predictability (WebShop vs TextCraft, dynamic content) is the clearest analogue; task interdependence maps to sub-task dependence (ADaPT deep recipes). Not directly measured.
9. Ehn and Zheng and coded Mintzberg-Waters types: OPEN. Portal blocked; no count-based replication found.

Corrections: Dell'Acqua sub-figures 84.5/70.6/60.0 now confirmed from source. Randazzo et al. counts unverified (summary page only).
