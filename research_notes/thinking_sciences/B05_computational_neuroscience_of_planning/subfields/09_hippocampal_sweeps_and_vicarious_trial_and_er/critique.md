# Critique: B05.09 Hippocampal sweeps and vicarious trial and error

Cross-check run 2026-12-07. Sources re-opened this session: Bett 2012 (PDF), PlanBench (PDF), Hao 2023 RAP (PDF), Kay 2020 (PMC page), Pfeiffer and Foster 2013, Wikenheiser and Redish 2015, Papale 2016 and Hasz and Redish 2018 (saved full text from the earlier pass). The earlier note that claims.jsonl and critique.md existed was wrong: neither file was on disk, so both were written now. evidence_d.jsonl did not exist; it was created (d01-d03).

## Corrections made
1. Bett 2012 group sizes: b07 said 7 lesion, 4 sham. The PDF says 12 ordered, 7 lesion and 5 sham at surgery, one lesioned rat died, 6 lesion and 5 sham tested (N=11). F(1,9)=12.3, p<0.007 is confirmed. a18 (12 rats) counts rats ordered. Logged as d01.
2. PlanBench: 206/600 (34.3%), 41/600 (6.8%), 191/600 verification confirmed. Mystery Blocksworld GPT-4: 26/600 (4.3%) deceptive and 12/600 (2%) randomised confirmed. The paper prints "14/600 (0.23%)" for Instruct-GPT3, which is internally inconsistent; do not quote it. Logged as d02.
3. Hao 2023 RAP: table 1/0.86/0.26 and 1/0.88/0.42 and CoT 0.17/0.02/0.00, GPT-4 CoT 0.50/0.63/0.40 confirmed. The paper's "64% average" matches no simple mean of the table rows I computed (RAP(10) about 71%, RAP(20) about 77%); quote the table, not the 64%.
4. Confirmed with no change: Kay 2020 (1756 cells, 12 rats; 1485 of 1644 theta-entrained; 1683 passes, 7 rats; 8 Hz, 125 ms); Pfeiffer and Foster 2013 (2028 events, 103.6 ms mean); Wikenheiser and Redish 2015 (F=172.09, z=17.03); Papale 2016 (33%/25%/14%; n=12058 laps; Cohen d only about 0.2); Hasz and Redish 2018 (rho -0.205, p=0.0156, Nrats=7).

## Contradictions between sources
- Hu and Amsel 1995 (fewer VTE after lesion) versus Bett 2012 (no lesion effect in visual discrimination, but removed extra VTE in reversal). Redish 2016 adds that lesions can raise late VTE. The lesion story is contested (K07).
- "Sweeps at hard points" (Redish) versus constant 8 Hz cycling (Kay 2020) and sweeps in an open field with no choice (Vollan 2025). If sweeping is always on, VTE is a behavioural read-out of something running all the time. G1 (lookahead only on a signal) is then a cost rule for our agent, not a copy of biology (K08).
- Johnson and Redish 2007 reported sweeps; Redish 2016 notes studies failed to link the decoded direction to the eventual choice (b04); Tang 2021 found CA1 sequences coding the unchosen option. The sweep-chooses-action link is unproven.

## Weak spots
- The founding sweep paper (Johnson and Redish 2007, a05/b06/c19) was never opened in full: the J Neurosci PDF returned a web page and PMC had no text. All its numbers come second-hand via Redish 2016. K03 stays single-source.
- van der Meer 2010 (c18), Hu and Amsel 1995 (a20, b08), Muenzinger/Tolman (a21), Mattar and Daw (c20), Foster and Wilson (c21) were not opened.
- Almost all rodent studies use 4 to 14 rats; many rely on correlation and a behavioural proxy (zIdPhi) that Miles 2021 found does not by itself separate hand-scored VTE from non-VTE.
- Several effects are small (Papale d about 0.2; Hasz rho 0.02 to 0.27).
- Human VTE data are thin (20 participants in Santos-Pata 2018).
- No LLM study tests VTE directly (K14). The only LLM probe (Sion 2026) was negative and its sources are a single preprint. Dyna-Mind (d03) was seen as an abstract only.
- LLM planning results use 2022 to 2025 models; PlanBench numbers for GPT-4 are out of date for current reasoning models.
- b17 (2026 Nature report on goal-direction sweeps) was blocked and not read. a05, b06, b08, b17, b21, b22, c18 to c21, d03 are snippet-level only.

## GAPS
1. What trigger best marks a "hard point" in an LLM at equal tokens: self-disagreement across samples, token entropy forks (Wang 2025), step-level surprise, or a verifier failure? No head-to-head exists.
2. Does lookahead only on a signal beat always-on cheap alternative sampling (the Kay 2020 8 Hz picture) at equal tokens on current reasoning models?
3. What are the original numbers of Johnson and Redish 2007 (sweep counts, ahead versus behind, error trials) and van der Meer 2010? They anchor the whole subfield and were not opened.
4. Does surprise (unexpected transition) rather than step index re-open deliberation, as in Hasz and Redish 2018, and does an LLM agent gain from surprise-triggered replanning on ALFWorld or similar?
5. How do current reasoning models do on obfuscated planning (Mystery Blocksworld) with and without explicit tree search; is search still worth its tokens?
6. Is there a published replication of the Wikenheiser and Redish look-ahead-by-goal-distance result outside the Redish lab, and of Pfeiffer and Foster goal-first replay?
7. Does the Goldilocks planning frequency (Paglieri 2025) shift with task horizon or model size, and can it be set without training?
8. What do Dyna-Mind (full paper) and the Nature 2026 goal-direction sweeps report in numbers, and do they say when simulation should be skipped?
9. Do human studies with larger samples than 20 show VTE-like pausing predicting accuracy or strategy, and does that carry to human LLM-assisted problem solving?
10. Can a decodability probe in an LLM (Sion 2026 style) be made to pass on any model, showing that unchosen branches are represented before the answer?

## Gap search results (2026-12-07)
Evidence in evidence_d.jsonl d04-d18. Several data APIs (Semantic Scholar, OpenAlex, arXiv search, Europe PMC) were rate-limited and the WebSearch budget ran out after one query, so searches were thin.

1. Trigger comparison: PARTLY CLOSED. ReDAct (d09) compares uncertainty signals on 2411 ALFWorld steps: mean token entropy ROC-AUC 0.710, sequence probability 0.704, perplexity 0.684, semantic entropy 0.665, number of semantic sets 0.545. Token-level signals beat sample-disagreement. Still open: no test of these as triggers for lookahead, and none against step-level surprise or a verifier failure at equal tokens.
2. Signal gate versus always-on: PARTLY CLOSED. At matched large-model calls, gated escalation beat random in every pair (d10); Paglieri (d14) shows every-4-steps beat always-plan at lower cost. Still open: cheap always-on alternative sampling at equal tokens (the Kay 2020 picture) is untested on current reasoning models.
3. Johnson and Redish 2007 and van der Meer 2010: CLOSED. Both read in full (d04, d05). Numbers: 3 rats, 4 sessions, 237 cells, 0.63 sweeps/s, 0.7 per lap, 9% of choice-point time; 98 / 96 / 31 sessions in the 2010 comparison and no lookahead at the control point T2. K03 raised to established, although the swept side was never shown to predict the choice.
4. Surprise-triggered replanning: OPEN. No LLM study with a surprise trigger on ALFWorld found. Nearest: uncertainty deferral (d09), likelihood-based skipping (d11), meta-policy with history (d12).
5. Reasoning models on Mystery Blocksworld: PARTLY CLOSED for 2024 models only (d07, d08): o1-preview 41.6% / 52.8%, 37.3% randomised; plain LLMs under 5%; verifier loop to 98.2% on hard Blocksworld. No 2025-2026 model numbers and no explicit tree-search-versus-no-search comparison found. Open for current models.
6. Replication outside the Redish lab: OPEN for theta-sequence goal distance and goal-first replay. Closed for hard-point VTE itself: Amemiya 2014 (d16) and 325 humans (d15).
7. Goldilocks shift with model size: CLOSED on direction (d14: 8B degrades with more planning, 70B best every 4 steps, Gemini 2.5 Flash worse with more planning on POGS). Setting it without training is not shown; a prompt alone failed in the main paper.
8. Dyna-Mind and Nature 2026: Dyna-Mind CLOSED (d06; always simulates, no skip rule; ALFWorld 92.5, Sokoban 82.5 with Dyna-GRPO). Nature Neuroscience 2026 sweeps paper OPEN: blocked by a login redirect.
9. Larger human samples: PARTLY CLOSED (d15: 325 people show hard-offer VTE-like pausing). Whether pausing predicts accuracy or strategy at scale is still open.
10. Decodability probe passing on any LLM: OPEN. No new probe study found.

New claims K21-K26 added; K01, K03, K14-K20 updated. Boundary added from d17: stress raised VTE on low-demand trials with no accuracy gain, supporting a cost cap in G1.
