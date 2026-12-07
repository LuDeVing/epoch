# Critique and cross-check: B04.06 Sleep and insight

Note on the run: the task said critique.md and claims.jsonl already existed. They did not, so both were written now from evidence_a/b/c.jsonl. No evidence_d.jsonl existed.

## Re-opened sources (numbers confirmed or corrected)
Opened this session: Verleger 2013 (PMC3902672), Lacaux 2021 (PMC8654287 full text), Lowe 2025 (PMC12200826 full text), Lin 2025 sleep-time compute (arXiv 2504.13171 PDF), Zou 2026 (arXiv 2611.21648 PDF).
1. Wagner 2004 via Verleger 2013: sleep 13/22 (59%), 5/22 in each wake group, 5/20 in each control; global chi2=10.2, p=.03. CONFIRMED (a03).
2. Lacaux 2021: N1 83.33% (20/24), Wake 30.61% (15/49), N2 14.29% (2/14); Wake vs N2 P=0.32; only 3 of 16 early solvers counted. CONFIRMED (a12, b06). This also replaces c03, which was recorded as "not opened (HTTP 403)".
3. Lowe 2025: N2 85.7% (24/28), N1 63.6% (14/22), Wake 55.5% (10/18); N1 not different from others; baseline 49.5% from earlier no-nap work; preregistered, N=90. CONFIRMED (a-b04). CORRECTION: the task is a perceptual insight task (colour hidden strategy), not an NRT-style rule task, so b27's phrase "same-style hidden-rule tasks" overstates comparability with Lacaux.
4. Lin 2025: about 5x less test-time compute, up to +13% (Stateful GSM-Symbolic), +18% (Stateful AIME, 60 questions), 2.5x lower cost per query on Multi-Query GSM-Symbolic. CONFIRMED. Models: o1, o3-mini, Claude 3.7 Sonnet, R1 (Claude averaged over 10 runs).
5. Zou 2026: 30 runs, 40% detail corruption recall 76% to 60%, random text 0 +/- 2, corrupted-detail questions 40% correct vs 75%. CONFIRMED. Added: multi-session recall 71 +/- 7 with clean rewrite; the agent was Claude Opus 5.5. Detail-corruption multi-session fell to 67, 61, 59, 45%.
Not re-opened (full texts paywalled or unreachable): Wagner 2004 Nature (b01's chi2=8.54, df=2, p=.014 for the 3-group main test is not checked and differs from the 5-group chi2=10.2 in a03; both can be true, but treat 8.54 as unverified), Cai 2009, Beijamini 2021 (62% vs 24%), Sanders 2019 (31.7% vs 20.5%; PMC text not available), Schonauer 2018 (three entries a09/b11/c02 are one study with consistent F values), Zhang 2026 illusion of insight (arXiv search failed), the 2026 sleep-memory LLM papers.

## Other corrections and duplicates
- a01/b01/c01, a09/b11/c02, a08/b10, a12/b06, a25/b21/c05/c06, a26/b23, a27/b24/c09, a13/b09, a16/b19-type duplicates are the same sources seen by different agents. They do NOT add independence.
- a05 (9/29 early vs 5/26 late, Verleger Exp 3) and a07 (8/25 vs 5/23, Yordanova 2010) give slightly different early/late counts for what looks like the same paradigm. Unresolved; probably different samples or sub-selections. Both are non-significant.
- b13/b20 null results are about sleep loss or naps in other tasks, not the NRT.

## Contradictions
- Stage: N1 helps (Lacaux), N2 helps (Lowe), early SWS night (Yordanova), REM (Cai, Walker anagrams). No stable stage story.
- Baseline: wake group 30.6% (Lacaux) vs 55.5% (Lowe); the sleep advantage depends on room above baseline.
- Rule-discovery tasks mostly positive; classical insight problems, magic tricks and ill-defined problems null.

## Weak spots
- The founding result is one lab, N=22 per cell, global p=.03. Positive follow-ups (Yordanova, Verleger, Kirov) are the same group.
- Independent replications are mixed to null; Debarnot 2017 partial, Landmann 2016 and Schonauer 2018 null.
- Lerner and Gluck 2019 is a vote count, not a meta-analysis.
- Seen only in snippets or listings: c13-c16, c23, c25, c27, a20, a21 numbers, b25, b26.
- No direct LLM test of a sleep-vs-wake insight paradigm exists (c28, about 12 queries). LLM "sleep" papers are engineering analogues; sleep-time compute is the best-measured one.
- No LLM-side evidence on whether a rethink pass produces insight or only precomputation of predictable queries.

## GAPS
1. Does an offline consolidation pass (rethink over stored context, no query) raise rule discovery on an NRT-like hidden-rule task for an LLM agent, at equal total tokens versus an idle or no-pass control?
2. Is the benefit of sleep-time compute driven by query predictability alone (Lin 2025), or does it also help tasks that need restructuring of the representation?
3. What is the independent replication count for the Wagner 2004 effect with preregistration and N above 100 per cell, and what is the pooled effect size?
4. Which operation matters for the agent: replay (strengthening), recombination, or a quiet pause? Isolate each at equal tokens.
5. Does cueing unsolved problems (TMR analogue) help beyond plain retries, and was Sanders 2019 replicated (31.7% vs 20.5%, N=57)?
6. Do instructions that rules may exist remove the offline gain for an LLM, as they remove the sleep gain in humans (Lerner and Gluck 2019 moderator)?
7. Does the effect depend on task difficulty for LLMs (hard RAT items benefit, easy do not; Sio 2013)?
8. Is partial pre-pass knowledge (the implicit-knowledge analogue) a prerequisite for benefit from an offline pass?
9. Do spontaneous "aha" revisions in LLM reasoning (Zhang 2026: 2.57% vs 16.44% accuracy) change under an offline pass, and was that number correct (not re-opened)?
10. Does injected noise ever help an agent whose memory is rewritten by a weaker or fine-tuned model that cannot filter it (Zou 2026 conclusion)?

## Gap search results
Evidence is in evidence_d.jsonl (d01-d16). Search limits: arXiv and OpenAlex APIs returned HTTP 429 (shared quota), so arXiv listing pages, Europe PMC and PMC were used; 2 of 6 WebSearch calls ran before the shared budget ran out.

Closed or mostly closed
- Gap 9 CLOSED. The paper is d'Aliberti and Ribeiro 2026 (arXiv 2601.00514), not Zhang. 2.57% vs 16.44% is correct (Qwen2.5-1.5B, N=723,200). Pooled shift rate 6.31%. Not tested under an offline pass. Forced reconsideration gave +8.41 pp on math, +0.45 pp on crosswords. The paper has internal inconsistencies (d09).
- Gap 5 PARTLY CLOSED. Sanders 2019 numbers confirmed (31.7% vs 20.5%, N=57, dz=0.47, not preregistered, correction only changed Fig 2). No direct replication found. Related work is null: Beijamini 2021 cueing added nothing (p=.99), Konkoly 2026 REM cueing null overall (N=20). Plain-retry comparison still untested for LLMs (d02-d05).
- Gap 3 CLOSED as "no": no preregistered N>100 replication and no pooled effect size in opened sources. All positive follow-ups share the Born-linked network (d01, d02, d16).
- Gap 2 PARTLY CLOSED. Lin 2025 shows the gap grows with query predictability and reverses at high budget on SWE-Features. Predictability is confounded with simplicity; restructuring tasks not tested (d06).
- Gap 7 PARTLY CLOSED for LLMs: offline recurrence helps harder items more (d07), but it is a trained architecture. Human side (Sio 2013) not re-opened; my PMC guess for it was wrong.

Stayed open
- Gap 1 (offline pass on an NRT-like task at equal tokens): no study found (d15).
- Gap 4 (replay vs recombination vs pause): only indirect evidence (d11 wake reactivation fails to match sleep; d12 dedup works as consolidation).
- Gap 6 (rule-may-exist instruction): no LLM test found.
- Gap 8 (partial prior knowledge as prerequisite): no LLM test found.
- Gap 10 (noise with a weak rewriter): no new evidence; Haber and Tononi 2026 is theory only (d13).

Corrections: the a05/a07 half-night counts are different numbers; Verleger 2013 gives 9/29 vs 5/26 for Yordanova 2008 (d16). Not opened: Sio 2013, Lerner and Gluck 2019, Wagner 2004 original.
