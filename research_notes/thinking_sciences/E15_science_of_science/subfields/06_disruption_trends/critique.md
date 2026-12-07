# Critique: E15.06 Disruption trends (cross-check)

## Source re-checks (arXiv abstracts re-opened this session)
- Macher et al. (2306.10774): "88 percent of the decrease ... explained by truncation" confirmed.
- Holst et al. (2402.14583): zero-reference CD=1 records hide the decline; rewiring null replicates decline. Confirmed (the 97/78 percent figures were seen in the full text earlier, not re-read now).
- Huang catalyst papers (2607.05401): AUC EDM 0.83, CD 0.60, node2vec 0.49, LLM 0.42 confirmed.
- Fang and Evans (2510.03240): qualitative result confirmed (generalization up, foundation and extension down since the 1990s). Exact 0.218 to 0.382 not re-read.
- Lin, Frey, Wu remote (2206.01878): 20M papers, 4M patents confirmed; 28 to 22 and 67 to 55 percent not re-read.
- Citations Are Late (2610.07397): 2016-Q1 vs 2022-Q2, about 25 quarters, confirmed.
- Petersen et al. (2406.15311): citation inflation lowers CD mechanically; confirmed in the abstract.

## Corrections and inconsistencies
- Patent counts differ: Park abstract says 3.9M patents, the USPTO analysis in b01 says 3.5M, Holst PatentsView has 2.9M, Park reply 2.9M. These are different samples and years, not errors.
- a01 says only the abstract was readable; the detailed Park percentages come from b01 (full text).
- Evidence a10 (Sixt and Pasin 2024) and c12 (Pasin and Sixt 2023) are the same system. Counted once in K02 for independence.
- Petersen entries (a06, a07, a08, b04, b05, c01-c04) are one author group; independent_sources is 1 for K06.
- Zhou et al. AUC figures (b12) were not re-opened; treat as single-source.
- Original Funk and Owen-Smith 2017 (a03), Chu and Evans (a14), Bornmann 2020 (a20, b24) were never opened.

## Contradictions
- Decline is real (Park, Spinellis, Sixt, Li, Yu) vs artefact (Holst, Macher, Petersen). Both sides use the same indices on different cleaning rules; nobody has a metric immune to both artefacts.
- Team size: Wu 2019 and Lin 2025 vs Huang and Xie 2026 reverse sign when reference counts are equalised.
- Peer review does not predict EDM, yet EDM predicts later citations (c16 vs c14). Disruption and citations are related but differ.

## Weak spots
- Most LLM evidence is 2025-2026 preprints (arXiv 26xx IDs), with no replication.
- The LLM-rater AUC 0.42 is one model (gpt-4o-mini) and one corpus.
- EDM is unstable to seeds (rho 0.55) so its 0.83 AUC is fragile.
- Snippet only: c28 (IS journals LLM novelty), c18 theory/methods numbers.
- Relevance to the agent is background only: the findings are measurement lessons, not thinking-process results.

## GAPS
1. Does a disruption or novelty measure free of zero-reference and truncation artefacts still show a decline? (decisive for the main claim)
2. Does any LLM-judged novelty score survive length and reference-count controls on agent outputs?
3. Is embedding isolation (EDM-like) stable enough across seeds to use as a novelty check at equal tokens?
4. Why do zero-shot LLM raters score below chance (AUC 0.42) on ICLR? Prompt, model, or construct?
5. Does LLM use causally raise cross-field generalization, or is the DiD result selection?
6. Do the Citations-Are-Late belief signals replicate outside NLP and vision?
7. Which disruption variant (DI5, CD^nok, weighted) is best validated against expert judgement beyond milestone papers?
8. Does the team-size finding hold in OpenAlex with reference-length matching, across fields?
9. Are rising disruption in AI after 2014 and the patent rebound after 2008 robust to the same artefacts?
10. Original Funk and Owen-Smith 2017 and Chu and Evans 2021 were not opened; what exact claims do they make?

## Gap search results
Evidence is in evidence_d.jsonl (d01-d19, all read in full text except d19). Claims K24-K32 added; K10, K14, K16, K19, K23 updated.

1. CLOSED with a qualified answer. A decline survives exclusion of zero-reference works, but it is much smaller and depends on the metric: Park reply (d02) gets 15.53 percentile points for CD5 and 36, 23, 16, 7.5 for CYG5, CD55, CDn5oK, ID5 (WoS 1945-2010). Holst (d01) still shows the paper decline vanishes on SciSciNet when CD5=1 zero-reference works go (97 percent of CD5=1). A reference-only measure (knowledge independence, d03) and Fang and Evans (d04) also decline or shift, with turning points that move two decades under different inclusion rules. No metric is immune to both artefacts; the dispute over document types (Park: 40 to 8 percent non-research) is unresolved.
2. OPEN. No LLM novelty score tested with length or reference controls on agent output. Related: LLM judges at 43-53 percent accuracy (d16); LLM ideas lose 1.0-1.9 points after execution (d17); AI ideas were about 32 percent longer and length was not controlled in the regression.
3. CLOSED. EDM is usable for group-level comparisons only: cross-seed rho 0.55, Jaccard 0.27, cross-pipeline rho -0.145 (d07). Use ensembles and a fixed pipeline.
4. CLOSED (mostly). Most likely construct and label, not model: rubric says disruption is not quality or citations; AUC 0.749 against an LLM-judge set vs 0.424 on citations; scores saturate at 7/10 (d06). No multi-prompt ablation was run, so the prompt effect is not isolated.
5. CLOSED as not causal. The design is detector-based treatment with pseudo-treatment dates for controls; the authors say association only (d05). Selection not excluded.
6. PARTLY OPEN. Replicates on cs.CV (14-19 quarters, 35,265 papers) but still computer science, n=2 shifts, selected on outcome (d09).
7. PARTLY CLOSED. D5, ND and 1D best on award sets; DI5 best on F1000 tags in one study, wrong direction in another; none beats citation counts (d12-d14). No variant is validated across fields against expert judgement.
8. OPEN. Opposing methods: regression controls on MAG keep the negative sign at 10+ year windows (d11); reference-count equalising on OpenAlex flips it positive in four domains (d10). Not run on the same data.
9. PARTLY CLOSED. Patent rebound after 2008 is robust to truncation and exclusion bias (d15) but not tested against reference-length or zero-reference artefacts. AI after 2014: ICLR embedding trend flat, not rising (d08); the Tang 2024 AI study (646,100 papers) was not located.
10. CLOSED for Chu and Evans (d18, full numbers from PMC). Funk and Owen-Smith 2017 remains abstract only (d19).

Search note: OpenAlex, arXiv API and Semantic Scholar APIs were rate-limited this session; new sources came from papers already in scratch plus direct arXiv and Europe PMC downloads. Zero WebSearch calls used.
