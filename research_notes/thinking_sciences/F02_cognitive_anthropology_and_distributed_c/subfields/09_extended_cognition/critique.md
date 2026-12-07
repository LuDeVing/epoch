# Critique: F02.09 Extended cognition (cross-check)

## Corrections made after re-opening sources
Re-opened 12 sources: Kosmyna 2025 (arXiv 2506.08872), MemGPT, Park 2023, Extended Mind Transformers, Toolformer, Nye 2021, Bastani 2025 (PNAS via Europe PMC), Shen and Tamkin 2026, Dahmani and Bohbot 2020, Camerer 2018 (abstract page), Bastani correction notice.
- Confirmed unchanged: Kosmyna 83.3% (15/18) vs 11.1% (2/18), p<.001; MemGPT 38.7/66.9, 32.1/92.5, 35.3/93.4; Park 29.89/26.88/25.64/22.95; EMT perplexity 6.091 vs 6.207 and 59.34/52.28/50.21; Nye 9-10 digit out-of-distribution result; Bastani 0.137, 0.361, +48%, +127%, -17%, nearly 1,000 students, about fifty classes.
- Toolformer (a23): the LAMA row 33.8/11.5/53.5 IS Toolformer (best-baseline gap 11.7/5.2/18.6 in the text confirms it). GPT-3 175B is 26.8/7.0/39.8. The "appears to read" doubt in a23 is resolved.
- Shen and Tamkin (b15): the quiz gap is 4.15 points of 27 (15.4%), about 2 letter-grade points, not "2 points of 27". Cohen d=0.738, p=0.010, n=52 confirmed.
- Dahmani (a16): first-probe r=-0.22 [-0.41,-0.01] confirmed with N=50, but the two-probe average is r=-0.20 [-0.41,0.01] (marginal). Map drawing is also r=-0.22. Longitudinal n=13 is tiny. Treat the evidence as weak.
- Bastani: the PNAS correction (Aug 2025) only fixes an author affiliation; no number changed.
- Camerer (a12): 13 of 21 (62%), effect about half, confirmed. The page text did not show whether Sparrow 2011 is among the 21; a12 says the batch includes it, and that was NOT verified this session.
- Duplicates: a17=c15 (Kosmyna), a18=b18 (Gerlich), a21=c10 (Nye), a22=c11 (ReAct), a20=c13 (MemGPT), a25=c12 (Reflexion), b13=c18 (Bastani). Counted as one source each in claims.jsonl. a19 Park and a24 Voyager are the same group of agent papers, not independent of each other's design.

## Contradictions between sources
- ReAct alone is slightly worse than CoT on HotpotQA (27.4 vs 29.4) but better on Fever and in the hybrid; "tools always help" is false.
- Explanations: Bucinca and Vasconcelos find explanations help only if they cut verification cost; Bansal finds no complementarity; Kim finds explanations raise agreement regardless of correctness.
- Offloading harm: Bastani (-17%) and Shen (-15.4%) show harm; Brynjolfsson shows gains and durable skill for novices. Task and design differ (guardrails, field vs lab).
- Survey correlations (Gerlich, Lee) are far larger than experimental effects (brain drain g=-0.14), consistent with self-report inflation.

## Weak spots
- Almost no evidence tests extended-mind theory itself; the AI studies test offloading and memory without needing the theory.
- Agent papers (Memory in the Loop, AutoMem, EMT) are self-reported, mostly arXiv preprints, often small repeats (5 per cell).
- Kosmyna is a preprint with 18 per arm; Shen and Tamkin n=52, 35% non-compliance in pilots.
- Sparrow 2011 original never read; a15 brain-drain direct replication seen as title only.
- Gerlich was not re-opened (MDPI page blocked from this host); numbers remain from the earlier pass.
- Toolformer and Clark/Smart snippets: Smart 2025 and the Synthese piece were snippets only.
- The scratch search APIs (OpenAlex, Semantic Scholar) were rate-limited, so forward-citation tracing was thin.

## Only seen in snippets
a11 (Sparrow 2011), a15 (brain drain replication), c20 (Smart 2025), c21 (Synthese 2025).

## GAPS
1. Does an equal-token ablation exist for external scratchpad or memory vs the same tokens spent on longer internal reasoning (is the gain from the store or only from more compute)?
2. What did Sparrow et al. 2011 actually report (N, effects), and was it one of the 21 in Camerer 2018, with what replication effect?
3. Was the Ward 2017 brain-drain effect directly replicated (a15), and what was the result?
4. Do any LLM studies measure Clark and Chalmers' four criteria (constant, directly available, auto-endorsed, previously endorsed) as variables, rather than as a post hoc framing?
5. How does agent memory degrade over long horizons (store size, stale or wrong entries, retrieval errors), and what write-side filters beyond dedup are tested at equal tokens?
6. Which verification step reliably cuts wrongly accepted tool output for an agent (not humans), and at what token cost?
7. Hutchins-style distributed cognition in multi-agent LLM teams: does splitting a task across agents with shared artifacts beat a single agent at equal tokens?
8. Is the Shen and Tamkin and Bastani harm replicated in adult or professional settings, and does a conceptual-question prompting design remove it?
9. Do Adams and Aizawa style tests (non-derived content) have any operational version usable on agent memory, or is the dispute irrelevant to design?
10. Are Gerlich's offloading correlations reproduced with objective critical-thinking measures?

## Gap search results
Evidence is in evidence_d.jsonl (d01-d23, all opened except d10, the paywalled Sparrow original). New claims K22-K29; K06, K07, K10, K11, K12, K14, K15, K17 updated.

1. Equal-token store vs internal reasoning: PARTLY CLOSED, no direct ablation exists. Filler tokens recover about 90% of chain-of-thought gain (d01); an external test instrument beats reasoning-only at 1.57x tokens on 15 tasks (d05); an instructed restate-every-reply baseline equals a store on accuracy but costs more (d06). Still open: a clean scratchpad-vs-longer-thinking arm on a natural task.
2. Sparrow 2011: PARTLY CLOSED. Sparrow is in Camerer 2018 (reference list), but only Experiment 1 (Google Stroop priming) was replicated, and it failed (d09, d11; BF01=5.07, N=89). Original paper still unread (paywall); the 2011 N is 46 or 69, F(1,66)=5.02 on a post hoc four-word subset. Per-study SSRP effect size not read. Experiments 2-4 (memory) have no direct replication found.
3. Ward 2017 brain drain: CLOSED. Direct pre-registered replication (N=383) found nothing: location F(2,377)=0.10, p=.91 (d12).
4. Criteria as variables: PARTLY CLOSED. One study (Memory in the Loop, d06) manipulates constancy and availability as latency (0.0 to 7.2 of 12 redundant actions, p=0.0079) and shows endorsement failing in loop wiring; others use the criteria as framing only (d08, d23). Past endorsement (criterion 4) never varied.
5. Memory degradation and write filters: PARTLY CLOSED. Error propagation and utility-based deletion measured (d13); stale-fact overwrite at most 28% for every method (d14); compaction loss 106 of 108 (d07). Equal-token write-filter comparisons still missing; the d13 table was partly garbled in extraction.
6. Verification for agents: CLOSED at the level of principle. External signal works, same-model review does not (d15, d16, d05); token cost: about 3 extra calls for CRITIC, 2,643 vs 7,100 tokens per task for test execution vs critique.
7. Distributed cognition in multi-agent teams at equal tokens: CLOSED in the negative, with one dissent (d02-d04, d17, d18 vs d03 single-long-chain result). No positive equal-token evidence found.
8. Harm replication and conceptual prompting: PARTLY CLOSED. Replicated in adult online samples (d19, N=1,222, d=-0.20 to -0.45) but not in Lehmann labs or Maier (d20, d21); hint and explanation use removes most harm. No professional-setting replication found.
9. Adams and Aizawa operational test: STAYED OPEN. Nothing found; recent agent papers set the dispute aside (d06, d23).
10. Gerlich with objective measures: STAYED OPEN. No randomized study with a standardized critical-thinking test found; the nearest use unaided task scores (d19-d21). Gerlich itself still not re-opened.

New weak spots: most 2026 sources are arXiv preprints, often single-author or small n (d05 n=15 tasks, d07 n=1-3 per arm); the MemoryAgentBench and Xiong tables were read from jumbled text, only checked rows quoted; the arXiv and Semantic Scholar APIs were rate-limited during this pass, so forward-citation tracing remained thin; 4 of 6 web searches used.
