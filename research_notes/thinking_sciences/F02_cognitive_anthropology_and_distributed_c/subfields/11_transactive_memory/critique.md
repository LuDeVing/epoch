# F02.11 Transactive memory - critique

## Corrections made (sources re-opened this session)
- Li, Naito, Shirado (arXiv 2505.11556): 30.1% vs 80.7%, Reveal-All 0.926/0.982, exchange-then-decide 0.800/0.727/0.743 confirmed in the PDF text.
- Kim et al. FANToM (2310.15421): Human 87.5, GPT-4 0613 CoT 26.6 (June) and 14.8 (Oct), Flan-T5-XL FT 53.7 confirmed. The 87.5 and 26.6 are the ALL* score (all six question types right).
- Kim et al. Multi-Agent Transactive Memory (2606.19911): 47.1 / 64.3 / 10.35 / WebArena 18.2 and 20.5 confirmed. Note the paper's text also gives a rounded 47 to 55% with steps 11.77 to 11.18 for single-stage retrieval; a25 mixes steps from different conditions (11.77 to 10.35 is no-retrieval to reranker, fine).
- Luo et al. 2024 (MDPI): d=0.54, trim-and-fill 0.40 (CI 0.33-0.51), Q(184)=688.61, I2=73.28%, fail-safe 31,401, N=19,492, membership QB=17.68, strangers d=0.75, monitoring QB=18.47, d=0.14 (p=.2) confirmed. The older-adult d=-0.09 text was not found in the page by string search (table likely); keep with caution.
- Hesselmann 2020 (PMC7651475): page text gives final BF01=5.07 at N=89 and N=117 tested. CORRECTION: a15 says BF01=9 with all participants and about 5 for 57 who consulted the internet; this was not found in the page text. Use b17 (BF01=5.07, N=89) as the number; treat a15's BF01=9 as unverified.
- Not re-opened: Wegner 1991 numbers (a08-a11), Gong and Yang 2024 numbers, Zhou ECL, CPB, AMA, b12-b14. Rely on the lines' own opened:true flags.

## Contradictions between sources
- a15 vs b17: BF01 of 9 vs 5.07 for the same Hesselmann replication (see above).
- a16/b16: Gong and Yang meta effect is North America only (-1.04, CI -1.88 to -0.20), upper CI near zero, yet earlier lines call the literature "mixed". Consistent but fragile.
- b01 vs a23: lab inhibition (d=0.54) vs long-married older couples gaining; the meta shows older adults d=-0.09 and couples d=-0.19 (CI crossing 0), so both agree the effect vanishes with familiarity. Not a real contradiction.
- c25: AMA LongMemEval average 0.710 (ablation) vs 0.698 (main table), internal inconsistency in the source.
- a29 (self-report SEM) and b15 (observational panel) both give correlational "AI/internet helps" readings, opposite in direction to Google-effect claims; none is causal.

## Weak spots
- The Wegner 1991 crossover rests on one study (59 couples), one tailed t-tests "not particularly robust"; no direct replication was found in this run. Giuliano and Wegner 1985 is unpublished-style data (20 couples).
- Seen only as abstract or snippet: a14, a17, a18, a19 (scanned PDF), a20, a21, a22, b09-b11, b30, c16-c20.
- Almost every LLM claim is from 2026 preprints with one group each; most are single-source.
- Most LLM "transactive memory" papers (MATM, LLMA-Mem, AMA) borrow the name; they do not test Wegner's label-plus-location mechanism or differentiated vs integrated structure.
- Hidden-profile LLM results use small N per cell (e.g. N=5-7 agent cells have 5 tasks).
- No study found testing whether an LLM agent's explicit "who knows what" directory beats flat retrieval at equal tokens.

## GAPS
1. Does an explicit who-holds-what directory (label plus location) beat flat shared retrieval at equal tokens in LLM agent teams? No direct test found.
2. Does exchange-then-decide (b26) hold on independent tasks and other labs, and what is its token cost vs plain debate?
3. Is the Wegner 1991 crossover (imposed assignment hurts natural couples) replicated, and is there an LLM analogue (imposed vs self-chosen specialisation)?
4. Does the memory-monitoring result (d=0.14 vs 0.66) hold with more than 12 studies, and does a monitor agent reduce LLM group recall loss?
5. Is there collaborative inhibition in LLM groups (joint vs pooled-solo recall), and does shared-history "familiarity" remove it?
6. Which LLM backbones benefit from forced dissent, and can this be predicted before use (b24)?
7. How much does peer-history trust modelling (ECL) help at equal tokens when the unreliable peer is not adversarial?
8. Does provenance-tagging with lineage actually lower false memory admission beyond de-duplication in real (not synthetic) multi-agent stores (CPB)?
9. Wegner 1991 and Sparrow 2011: exact numbers for Sparrow Studies 2-4 and their replication status (only Study 1 checked).
10. Do TMS field findings (Lewis scale, Bachrach 2019 moderators) have effect sizes usable as priors for agent team design? Correlations not read.

## Gap search results
Evidence is in evidence_d.jsonl (d01-d19). Search tools were rate limited (Semantic Scholar, OpenAlex and arXiv API returned 429; the WebSearch budget was exhausted after one call), so discovery used arXiv search pages and Europe PMC.

1. Directory vs flat retrieval at equal tokens: STILL OPEN. Closest is Incognita (d01-d03): discovering capability costs 5.4-7.3 wasted questions per trial and success drops 0.74 to 0.45, but the authors say a disclosed capability-map arm is future work. Competence-Aware Orchestration (d11-d12) shows a structured model profile beats prose (90.84 vs 87.74, tokens +100.67% for prose) but is about backbones, not fact holders.
2. Exchange-then-decide on other tasks and labs: PARTLY CLOSED. Consilience (d09-d10) from another lab: 15 models, round-robin 0.285, full info 0.731, controlled 0.843; GroupTravelBench variant 0.4982 fixed discussion vs 0.6682 best. Human field analogue d13 (32.6% to 56.5%). Token cost vs plain debate still not reported.
3. Wegner 1991 crossover replication and LLM analogue (imposed vs self-chosen specialisation): STILL OPEN. No replication and no LLM study found.
4. Memory monitoring d=0.14 with more studies; monitor agent: STILL OPEN. Not searched successfully (no open full text found).
5. Collaborative inhibition in LLM groups: STILL OPEN. arXiv search for the phrase returned nothing. Related: d14 shows the complete transcript can score below no notes.
6. Which backbones benefit from dissent, predictable: PARTLY CLOSED. d11 shows a probe fingerprint predicts collaboration need per backbone (strong: -36.26% tokens, weak: gains). Not tested on dissent itself.
7. Peer-history trust at equal tokens, non-adversarial: PARTLY CLOSED. Sigma-Mem (d04): +1.8 over majority vote (60.86 vs 59.12), +3.3 over best fixed peer, with uneven peers; token parity not reported.
8. Provenance on real stores: PARTLY CLOSED. CAMA (d06-d08) confirms provenance prior adds about 2.9 over decoupling (67.3 vs 64.4) but on synthetic paraphrase pools only. Real multi-agent stores remain untested.
9. Sparrow Studies 2-4: PARTLY CLOSED. Only Study 1 was replicated (Camerer 2018, N=104+130, failed; Hesselmann N=89, BF01=5.07, failed). Studies 2-4 have no replication found. Schooler and Storm 2021 (d16) gives a boundary: effect only when saving is seen as reliable. Exact original numbers for Studies 2-4 still unverified (paper paywalled).
10. TMS field effect sizes: PARTLY CLOSED. Bachrach 2019 numbers not accessible (closed). One open field study (d18): coordination 0.309, specialisation 0.230, credibility 0.229, correlations with performance 0.57-0.62, self-report, one country.

New claims K21-K25 added; K08, K12, K16, K17 updated. Caveat: d14 numbers come from the abstract page only (PDF damaged).
