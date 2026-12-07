# E17.07 Analysis tools: cross-check critique

## Checks done (re-opened or re-confirmed)
1. Armstrong and Brodie (1994): full PDF text read. 63.5% (188/296) BCG vs 44.7% (102/228) control vs 37.1% (86/232) NPV; N=1015; 173/296 (58.4%) used the matrix; 86.8% of users chose the star. CONFIRMED (d01).
2. Csaszar, Ketkar, Kim (2024): arXiv PDF read. +0.14 SD, r=0.52, 29% variance, 0.25 ICC among VCs, accepted plans +0.6 SD. CONFIRMED. CORRECTION: venue is Strategy Science (DOI 10.1287/stsc.2024.0190), not any "Discovery" journal (d02).
3. Ittner, Larcker, Randall (2003): PDF read. 140 firms (23.3%), 20% scorecard users, 10.7% implementing, 76.9% little reliance on causal models. CONFIRMED (d03).
4. McGahan and Porter (1997): abstract via search. 2/19/4/32%. CONFIRMED. b21 was "unverified" and is now supported; a18's 10.81% manufacturing figure is not re-checked. Rumelt 46.37/8.32 also matches (d05).
5. Vanneste (2017): a20 shares "0.08 industry, 0.14 corporation, 0.36 business" are consistent with Eshraghi (2026), which cites 8% industry and about 50% firm-specific (14+36). Mostly confirmed; the per-component split is still only a snippet.
6. Crook et al. (2008): r=0.22, 0.29, 125 studies, over 29,000 firms, confirmed by search of the abstract. D'Oria (2021) is 255 samples, 111,614 observations; a17's "0.10" is still unverified.
7. Newbert (2007): 55 articles, 549 tests, 53% supportive confirmed. Capability/resource split: one weak source says about 72% and 37%; a/b say 71%. Treat as roughly 71-72% vs 37%.
8. Dell'Acqua et al.: CORRECTION to c18. Control 84.5% correct; GPT-4 alone about 70.6%; GPT-4 plus prompt overview 60.0%. The "about 60%" applies only to the prompt-guidance arm; the "about 19 point" headline is the average of the two AI arms. Sample split: 385 inside, 373 outside. Inside-frontier quality gain differs by source (about 32% vs 38% vs "over 40%"); do not quote a single figure. Seen in search summary only (PDF 403).
9. Brath et al. and Moneta: not re-opened; kept as single-source.
10. Lipe and Salterio "97% weight on common measures": NOT confirmed; keep as unverified.

## Contradictions
- a07 says Armstrong and Brodie report harm in "over 1,000 subjects"; b01 gives the exact rates. They agree. a08 rates (14/34/60%) come from a different experiment (competitor-oriented objectives), not BCG; do not mix.
- a18 (industry 10.81% in manufacturing) vs a19 (8.32%) differ by model, not by error.
- c18 "about 19 points" vs per-arm differences (10 and 24.5) see item 8.
- b20 claims BCS implementation mostly succeeds; a12/a13 show limited real difference. Different questions (self-report vs measured), unresolved.

## Weak spots
- Almost the whole human evidence for BCG harm is one research group (Armstrong) and one stylised case; Wensley's critique ("task unfair") was never answered by an independent replication.
- Evidence for SWOT, PEST, VRIO is review-level and mostly critique; no effect sizes for PEST or SWOT.
- LLM studies: Csaszar uses GPT-3.5 and one worked Five Forces example; Brath is qualitative with no scored metrics. No blinded benchmark of LLM SWOT/PEST/BCG/BSC/VRIO exists in what we reached (a31, c24).
- Seen only in snippets: a17, a19, a20 (shares), b09 (split), b13, b16, b17, b20, c19, c20, d04, d05.
- Search APIs (OpenAlex, Semantic Scholar) were rate-limited this session, so forward citation chasing for Armstrong and Brodie replications was not done.

## GAPS
1. Does a framework prompt (BCG, SWOT, five forces) lower an LLM's accuracy on conflict cases like Armstrong and Brodie, at equal tokens? (Not tested anywhere.)
2. Has anyone independently replicated Armstrong and Brodie 1994 with managers or LLMs after 1996?
3. Do LLMs show the balanced-scorecard common-measures bias, and does a strategy map remove it (as in humans)?
4. What is the size of the order and framing bias in LLM-written five-forces ratings (low/moderate/high) across repeated samples?
5. Does a coverage checklist fix the known LLM under-coverage of entry and substitutes (Moneta 2026)? Needs full text and effect sizes.
6. Exact Dell'Acqua et al. outside-frontier results per arm and the inside-frontier quality figure from the published Organization Science version.
7. Lipe and Salterio 2000 sample sizes and the real weight on common measures.
8. Are there scored LLM benchmarks for PESTEL or VRIO (human-guided multi-agent PESTEL paper, c20) with numbers?
9. Does pooling many samples (Doshi et al. 2025) improve strategy-framework outputs at equal tokens versus one long chain?
10. Do strategy convergence findings (Choi et al. 2026) hold for framework-structured outputs, and can a divergence step help?

## Gap search results (gap searcher run, evidence_d d06-d20)
Tool limits: WebSearch budget exhausted, arXiv/Semantic Scholar/OpenAlex returned 429, SSRN/ScienceDirect/INFORMS gave 403. Worked: arXiv PDFs by id, Crossref API (abstracts and title search).

1. LLM accuracy drop from framework prompts on conflict cases: STILL OPEN. No such test found (d20). Closest: Choi et al. (d06) and Allen and McDonald (d16) show LLM strategy weaknesses but do not test frameworks.
2. Replication of Armstrong and Brodie: STILL OPEN. None found after 1996 (d18); forward citation search failed.
3. LLM common-measures bias: STILL OPEN for LLMs. Human side now richer: the 97% figure and six debiasers (d09-d13). No LLM test found.
4. Order and framing bias in LLM five-forces ratings: STILL OPEN. Only indirect: order bias of LLM pairwise judges (Doshi, c14).
5. Coverage checklist effect (Moneta): PARTLY. Full abstract read (d15): author recommends structuring all five forces; no checklist effect size exists in the abstract. Full text unreachable.
6. Dell'Acqua per-arm numbers: PARTLY. Published abstract (d14) confirms N=758, 12.2%, 25.1%, 19% less likely correct. Per-arm 84.5/70.6/60.0 and the inside-frontier quality figure stay unverified.
7. Lipe and Salterio: PARTLY CLOSED. The 97% weight is stated in Hibbets et al.'s abstract (d09), so it is no longer fully unverified. Original sample sizes still unseen.
8. PESTEL/VRIO scored benchmarks: STILL OPEN. Human-guided PESTEL paper (c20) still 403; no new benchmark found (d20).
9. Pooling vs long chain: PARTLY CLOSED. Csaszar foresight (d07, full text): ensembles never beat the best single model; Doshi: pooling fixes noisy single judges. No equal-token comparison. Claim K20 downgraded to contested; K26 added.
10. Convergence with framework outputs: PARTLY. Choi et al. (d06, full PDF) confirm convergence on open decisions at temperature 0, with 4 of 11 models finding the higher-value startup idea; no framework prompt or divergence step tested.

New items: Allen and McDonald (d16, strategy simulation benchmark), Sen et al. (d17, analogy recall vs precision), Strategy Science special issue (d19). Claims K24-K30 added; K13, K17-K22 updated.
