# Critique and cross-check: B01.09 Incubation, sleep, mood

Note: the task said an earlier critique.md and claims.jsonl existed. They did not in this folder, and no evidence_d.jsonl existed. Both were written fresh now from evidence_a/b/c (81 lines). Claims: B01.09-K01 to K19.

## Numbers re-checked this session (abstracts re-opened via PubMed and arXiv)
1. Wagner 2004 (a06): abstract confirms "more than twice as many" gained insight after sleep as after wake, and no effect without prior training. Counts 13/22 vs 5/22 not re-read; they come from a06/b04 and agree.
2. Lacaux 2021 (b01): abstract confirms N=103 and 83% vs 30%. CORRECTION to wording: the abstract defines the N1 group as at least 15 s in N1, not "about one minute". The one-minute figure is the group mean (1.35 min). Evidence line keeps both facts; use "at least 15 s" in any claim.
3. Sio and Ormerod 2009 (a01-a03): abstract confirms positive effect, divergent > linguistic/visual insight, longer preparation helps, demanding filler hurts, low-demand beat rest for linguistic insight. Effect sizes (0.29 to 0.41) not re-read.
4. Beijamini 2014 (b05): abstract confirms n=14 vs n=15, "almost twice as likely", 9 of 14 reached SWS and all solved. The 12/14 vs 7/15 counts are consistent (86% vs 47%).
5. Baas 2008 (b14): abstract now read: r=.15, -.03, .04 confirmed. b14 was marked opened:false; abstract-level confirmation only. 102 effect sizes not seen in this abstract text.
6. Sleep-time compute (c01): abstract confirms about 5x, +13% and +18%, plus 2.5x amortised cost.
7. EmotionPrompt (c13): abstract confirms 8.00% and 115% relative gains. The "best stimulus per task" caveat is from the paper body, not the abstract.
8. Vaugrante 2024 (c14/c15): arXiv abstract confirms a general lack of significant differences across techniques and models. The +1%, chi2=0.11 figures were not re-seen.
9. Segal 2004 (a05): NOT re-opened. Numbers come second hand from Sio and Ormerod. The "4 min equals 12 min" claim stays single-source.
10. Schonauer 2018 (b06) F values: not re-opened; two lines (b06, b19) agree with each other, same paper, so one source.
No numeric corrections beyond item 2 were needed.

## Contradictions between sources
- Sleep and insight: Wagner (59% vs 23%), Lacaux (83% vs 31%, N1 only) and Beijamini (nap) vs Schonauer (N=77 null), Holda (N=39 null), Vickrey (not significant). Stage that helps differs: N1 (Lacaux), slow-wave (Yordanova, Beijamini), REM (Cai).
- Mind wandering: Baird 2012 says undemanding task helps; Teng and Lien 2022 found a mind-wandering task did not beat control, only breathing did, moderated by trait mindfulness.
- Unconscious thought: proponents (a17) say conditions were wrong; replications (a13, a14) found none at g=0.15 with asymmetry.
- Emotion prompting: original +8% to +115%; replication about +1% not significant; NegativePrompt shows negative phrases help too.

## Weak spots
- Many human sleep studies are small (N 14 to 66) and one task (Number Reduction) dominates. Groups in Lacaux were formed after the fact.
- Subramaniam 2009, Segal 2004, Isen 1987, Ashby 1999, Ritter 2012, Dijksterhuis 2004, Debarnot 2017 were seen only in summaries or not at all (a11 abstract, a17-a23, b16, b03 abstract-level).
- LLM sleep-inspired memory papers (c04, c06, c11, c12) are mostly single-author, toy-scale or self-reported.
- No LLM study replicates any founding human result. LLM "sleep" work is about memory and compute, not incubation of a stuck problem.
- Semantic Scholar and OpenAlex were rate limited in earlier passes, so coverage of 2024 to 2026 LLM work is partial.

## GAPS
1. Does an equal-token off-task or "set it aside" step improve an LLM on insight-style items (RAT, matchstick, rule-discovery) vs simply continuing? Nobody has tested it directly.
2. Does sleep-time compute (precomputed notes) help when the next question is unpredictable, and does it help on insight tasks rather than math?
3. Is the Lacaux N1 effect real? Needs an independent preregistered replication with random assignment; what is the analogue of "light loosening" in an LLM (temperature, partial context dropout)?
4. Are emotional or mood prefixes null on current frontier reasoning models at mean-over-stimuli scoring, and do they matter for divergent creative output specifically?
5. What do Segal 2004 and Subramaniam 2009 report in full (N per condition, effect sizes, replications of the mood-ACC link)?
6. Do later replications of the mood-insight link exist (Davis 2009 mood meta-analysis, Baas follow-ups, 2015 to 2025 registered reports)?
7. Does incubation benefit depend on interactivity and representation change (Henok 2018) and does a re-representation step mimic it in LLMs?
8. Which mid-reasoning "better state not adopted" failures (AhaPro) are fixable with an explicit commit step, at equal tokens?
9. Does gist-compression memory (SleepGate, SCM, gist) hold on independent benchmarks, and what does it lose (temporal details)?
10. Targeted memory reactivation or cueing during sleep (Horowitz 2023, Ritter 2012): any LLM analogue such as cued retrieval before a retry?

## Gap search results (gap searcher, 2026-12-07)
Evidence file: evidence_d.jsonl (d01 to d24). Claims K20 to K26 added; K03, K05, K06, K07, K09, K11, K12, K14, K15, K16, K18, K19 got extra evidence ids and some text.

1. Equal-token off-task step on LLM insight items: STAYED OPEN. About 10 more arXiv-listing and Europe PMC queries found no such test (d24). Nearest: AhaPro restart experiment (d15), which is not token-matched.
2. Sleep-time compute with unpredictable questions and insight tasks: PARTLY CLOSED. Full text read (d13, d14): gain shrinks as questions get less predictable, authors say plain test-time scaling may be better, and at high budgets plain scaling won on SWE-Features. Only math and one code task tested; insight not tested.
3. Lacaux N1 effect: STAYED OPEN, now weaker. Preregistered nap study on another task (Lowe 2025, N=68) did not support N1 and favoured N2 (d06). No independent same-task replication found. The LLM analogue of 'light loosening' has no human basis to copy.
4. Mood prefixes on frontier reasoning models: PARTLY CLOSED for accuracy. Zhao 2026 and DoubtBench show small, sign-flipping effects (d16, d17); reasoning on weakens emotional appeal (d18). Divergent creative output still untested; abstract-level reading only for d16, d17, d18, d23.
5. Segal 2004 and Subramaniam 2009: PARTLY CLOSED. Subramaniam abstract-level numbers read (N=79, fMRI 27; d01). Segal design (4 or 12 min, crossword or newspaper, up to 6 min after) confirmed from a review and search summaries (d04, d05); Segal's own paper was paywalled (403), so cell sizes and effects remain unseen. K03 stays single-source.
6. Later mood-insight replications: STAYED OPEN. No 2015 to 2025 registered report on mood and insight found in Europe PMC; Davis 2009 (d=.52 vs neutral) seen only as search-result abstracts (d19). Akbari Chermahini and Hommel 2012 shows person-dependent effects (d02).
7. Interactivity and representation change: PARTLY CLOSED. Henok read in full (d03). A 2026 J Intell paper found physical manipulation alone did not help the Pencil problem; it helped only when the picture exposed the key constraint (d22, abstract only). Mimic by re-representation in LLMs untested.
8. Commit step for 'better state not adopted': STAYED OPEN. AhaPro tests restart and extra facts, not a commit step (d15). Restart cut wrong-candidate retention sharply, answer repair only slightly; selection was the bottleneck.
9. Gist-compression memory on independent benchmarks: PARTLY CLOSED. LightMem and LatentEvolve use public benchmarks but are abstract-level, author-reported (d21). SleepGate and SCM still unreplicated.
10. Cued reactivation or retrieval analogue: CLOSED as 'no firm human basis'. TMR gave no gain (Beijamini 2021, p=.99) and dream cueing only a post-hoc subgroup gain (Konkoly 2026) (d09, d10).

New nulls worth noting: Motomura 2026 sleep restriction (d07), Bieth 2026 nap solving (d08), McDaniel 2025 break (d11). Nap benefit appears again in Westerberg 2025 (d12), Beijamini 2021 (d10): sleep evidence stays split by task.
Limits of this pass: arXiv API, OpenAlex and Semantic Scholar rate limited; three tools via listing pages and Europe PMC only. Many LLM items are abstract-level (opened:true means the abstract page was read, see limits field).
