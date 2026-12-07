# D02.07 Formal learning theory: cross-check critique

Cross-checker pass, 2026-12-07. Note: the task said an earlier critique.md and claims.jsonl existed; they did not in this folder, so both were written fresh (24 claims, K01-K24). evidence_d.jsonl does not exist.

## Sources re-opened (abstract via arXiv API, or PDF text via pdftotext)
1. Wang et al. 2309.05660: ARC 100-task subset, 17% direct, 30% LLM-summarised hypotheses, 33% human-selected. CONFIRMED (c12).
2. Qiu et al. 2310.08559 table: ACRE raw 64.0 (IO) to 82.5 (T=3,N=5); ACRE task accuracy 28.0 to 59.0; MiniSCAN task accuracy 0.0 to 46.0. CONFIRMED, with a CORRECTION: the 46.0 MiniSCAN figure is at T=3,N=1; the T=3,N=5 cell is lower or blank (the paper says N=1 beats N=5 on MiniSCAN). Read c11 as "T=3,N=1" for MiniSCAN.
3. Mirchandani et al. 2307.04721: ARC out of 800: davinci-003 85, davinci-002 64, davinci-001 11; Chromebook-word alphabet 52; five random alphabets average 43.6. CONFIRMED (c13, c25).
4. Delétang et al. 2207.02098: 20,910 models, 15 tasks; RNNs/Transformers fail on non-regular tasks. CONFIRMED (c17).
5. Kalai and Vempala 2311.14648: hallucination rate >= MF - miscalibration - 300 sqrt(|Facts|/|Possible hallucinations|) - 7/sqrt(n). Formula CONFIRMED in PDF text (c09). Abstract says near the Good-Turing singleton fraction (b16).
6. Kleinberg and Wei 2504.14370: abstract says only "strictly positive density". The 1/8 constant is not in that abstract; it comes from the 2511.05295 follow-up and b09. Treat 1/8 as secondhand for the abstract version (minor correction to a15).
7. Kleinberg and Wei 2511.05295: tight lower density 1/2; partial enumeration gives alpha/2. CONFIRMED (a16, b10, c08).
8. Kallini et al. 2401.06416: GPT-2 small struggles on impossible languages vs English. CONFIRMED qualitatively; perplexity numbers not rechecked.
9. Wang 2309.05660 abstract and Qiu abstract: "phenomenal proposers, puzzling appliers" CONFIRMED (c22 direction; the exact ">80% to near 0" for MiniSCAN not rechecked).
10. Kleinberg and Mullainathan 2024 generation theorem: taken from three independent summaries (a11, b01, c01) that agree.

## Contradictions and tensions
- Density constant history: 1/8 (v1 of Kleinberg and Wei) then 1/2 tight. Sources a15, b09 vs a16, b10, c08 are the same authors at different versions, not independent.
- Many entries for the same paper (K and M, Kleinberg and Wei, Qiu, Kallini) were counted as separate evidence lines by agents a, b, c. Independent_sources in claims counts papers/groups, not lines.
- Kalai and Vempala (statistical) vs Xu et al. (diagonalisation) both say "hallucination is inevitable" but under different assumptions; K-V explicitly says its bound does not apply to repeated facts.
- Tension: theory says generation is always achievable in the limit, but Arenas et al. show it is infeasible in resources. Neither says anything about a bounded-token agent.

## Weak spots
- Gold 1967, Angluin 1980, Kelly 1996 were not opened (a26-a28, c19-c20): paywalled; known only through secondary summaries.
- b22-b25 are search-snippet only (Peng et al. traces, list identification, MIRAGE, Bhattamishra et al.). Claim K11 rests partly on them.
- No empirical LLM study tests identification or generation in the limit itself (a25). Empirical entries (Qiu, Wang, Mirchandani, Gendron, Kallini, Delétang) are only loosely related: they test induction ability, not convergence guarantees.
- The key empirical numbers use GPT-3.5/GPT-4-era models (2023-2024); no 2025-2026 reasoning-model replication of the hypothesis-search results was collected.
- Relevance to our agent is "background only"; the only usable design lessons are propose-then-verify with an external checker, and avoid LM self-application of rules.

## GAPS
1. Do 2025-2026 reasoning models (o-series, Claude, Gemini thinking) close the rule-induction vs rule-application gap found by Qiu et al., and do propose-and-verify gains persist at equal tokens?
2. Is there any empirical LLM test of generation in the limit (a finite class of languages, adversarial stream, measure validity vs breadth over time)?
3. What is the short-run (finite-sample) behaviour of Kleinberg-Mullainathan style algorithms, and how many examples until validity is reached in practice (the t(C) bound for finite classes)?
4. Does the validity-breadth trade-off (density 1/2) show up measurably as hallucination vs mode collapse in LLM sampling when filtering strictness is varied?
5. Do computational traces / chain-of-thought annotations improve in-context identification of rules empirically, as the Charikar-Kleinberg-Pabbaraju and Peng et al. theory predicts? (Open the 2026 papers in full.)
6. Do Ockham-ordered (simplest-first) hypothesis enumerations reduce answer retractions and tokens for an LLM agent compared with random order (Kelly efficiency in practice)?
7. How robust are LLM induction loops to noisy examples (Qiu: brittle at 12.5% perturbation) and does a noise-tolerant generation algorithm (Raman and Raman) transfer?
8. Gold 1967, Angluin 1980 and Kelly 1996 primary texts: any statements missed in the secondary summaries (exact definitions of success criteria)?
9. Is Earman's conjecture (reliable method implies Bayesian updater) resolved beyond Juhl 1997?

## Gap search results (2026-12-07, gap searcher)
Evidence in evidence_d.jsonl (d01-d19). OpenAlex and Semantic Scholar were rate-limited, so web search (6 calls), arXiv PDFs and SEP were used.

1. Gap 1 (2025-26 reasoning models vs rule induction): PARTLY ANSWERED, stays open for the exact question. No matched-token replication of Qiu et al. exists in what we reached. SIRBench-V1 (d09): hypothesis refinement is below plain implicit induction for Gemini-2.5-Flash (39.06 vs 43.81) and about equal for GPT-4.1 and Claude-3.5-Haiku. ReDis (d10): rule following is the bottleneck (MiniSCAN 0.45 to 0.01 with a base follower). Claim K15 changed to "contested".
2. Gap 2 (empirical generation in the limit): OPEN. Fresh search found only theory (d18). Nearest: Allen-Zhu and Li small GPTs on synthetic grammars (d13).
3. Gap 3 (finite-sample behaviour): CLOSED for theory. Fixed bound t(C)=m+1 for finite classes (d01); Kleinberg-Wei say their algorithms are not finite-sample procedures (d02). No empirical sample counts exist.
4. Gap 4 (validity-breadth in LLM sampling): OPEN empirically. Theory sharpened to local breadth (d02, d03); Kalai et al (d14) is incentive-side only; no strictness sweep found.
5. Gap 5 (traces): theory CLOSED (Peng et al. opened, d06: DFAs tolerate 0.999 corruption, DPDAs need vanishing rate, TMs bounded errors); empirical effect on LLM identification OPEN. Bhattamishra et al. only second-hand (d07). K11 now established as theory.
6. Gap 6 (Ockham ordering for LLM agents): OPEN. Only a correlational length-quality result (r = -0.31 and -0.25 on two of four tasks, +0.17 ACRE) (d11) and a 3-task case study (d12). SEP gives the exact Ockham theorem (d15).
7. Gap 7 (noise): PARTLY CLOSED. Theory: finite noise is largely harmless, one noisy string still separates noisy from clean generation (d04, d05). Empirics: Li et al. (d08) with 10/20/30% noise; Raman-Raman transfer to LLMs untested.
8. Gap 8 (primary texts): STILL OPEN for Gold 1967, Angluin 1980, Kelly 1996 (paywalled or blocked). Exact Angluin condition and Gold's table recovered from secondary sources that agree (d16, d17).
9. Gap 9 (Earman's conjecture): NO CHANGE. SEP still lists the general case as open beyond Juhl 1997 (d15); no newer result found, but the literature search was thin because of rate limits.

Claims: K25-K30 added; K03, K04, K06, K09, K10, K11, K15, K16, K23, K24 updated; K15 "contested", K11 "established".
