# Critique: Epistemic injustice and misinformation (F03.12)

Cross-check done 2026-12-07. Sources re-opened: Hackenburg 2025 (arXiv 2507.13919, full PDF), Sharma 2024 (arXiv 2402.05880, full PDF), Bail 2018, Pennycook 2020, Pennycook 2022, Roozenbeek 2022 (Europe PMC full text), Vosoughi 2018 (abstract), Costello 2024 (record only).

## Corrections made
1. Bail 2018 (a19, from memory) said "0.12 SD". The paper says 0.12 points on a seven-point scale (most cautious ITT estimate, Republicans); the effect for fully compliant respondents is 0.60 points. Use b03/b24, not a19. N=1,652 (901 Democrats, 751 Republicans) confirmed.
2. Hackenburg 2025: abstract says 19 LLMs, the conclusion says 17 LLMs. Inconsistency inside the paper; the abstract figure is kept. N=76,977, 707 issues, 466,769 claims, 91,000 conversations, +51%, +27%, +1.59pp, +2.94pp (+41%), +3.60pp (+52%) all confirmed in text.
3. Sharma 2024 confirmatory queries 1.46% vs 15.00% vs 16.15% (p=0.01) confirmed. The "d=0.60" in a10 is only loosely matched: the text says "medium to large" effects; check the table before quoting d.
4. Pennycook 2022: 20 experiments, N=26,863, 10% relative drop in false-headline sharing confirmed. Roozenbeek 2022: n=22,632 field, 5.4 million shown, 967,347 watched 30 s or more confirmed. Pennycook 2020: d=0.657 and 32.4% confirmed.
5. Vosoughi 2018 (a18) numbers from memory now confirmed by abstract: about 126,000 stories, about 3 million people, 4.5 million tweets, 2006-2017, fact-checkers agree 95-98%.
6. Costello 2024 (a21, b09, c16): NOT verified. Europe PMC lists a 2026 erratum for this Science paper (doi 10.1126/science.aem1178). Its content is unknown. Do not quote the 20% / 2,190 figures until the erratum is read. Claim K18 is marked single-source.
7. Median like-minded exposure: b01 gives 55% civic and 47% news; c21 (via Piao) quotes 50.4%. Different measures, not a conflict. Both agree 20.6% get over 75%.

## Contradictions between sources
- Chuang 2024 (agents drift to truth, echo chambers need a bias prompt) versus Piao 2025 (thousands of agents polarize and cluster). Differences: network size, models, topics, whether opinion is seeded. Claim K13 is contested.
- Human field evidence (Nyhan, Bail) says exposure does not change attitudes; LLM-agent simulations treat exposure as the driver. The simulations may be modelling the wrong mechanism.
- Salvi 2024 personalized GPT-4 +81.7% odds versus Hackenburg 2025 where personalization matters little compared with post-training. Different designs (live debate vs static or chat messages, one demographic-aware prompt).
- Overt vs covert bias (Hofmann): models say positive things about groups yet act with prejudice; alignment widens the gap. This is a warning that stated fairness tests miss credibility deficits.

## Weak spots
- Core theory (Fricker 2007, Nguyen 2020) has no numbers and was never opened in full; Nguyen was seen as abstract only. No empirical measurement of Fricker-style testimonial injustice in an LLM exists in our evidence except Hofmann (a proxy). Kay 2024 and Mollema 2025 are theory only.
- Claim K04 "3 independent sources" really counts one research group (Pennycook et al.) plus a memory-only paper; treat as one program of work, replicated across 20 experiments but with the same lab.
- Wood and Porter (b04), Guess 2023 (c21), Hackenburg and Margetts 2024 (c17), Park 2023 (c18), Cinelli 2021 (a22) were not opened.
- Sharma 2024 N=115 and 223 on Prolific, short sessions; effects may not carry to long use.
- Hackenburg persuasion is on UK adults and issue attitudes, small pp effects; durability 36-42% at one month.
- Most LLM evidence concerns humans reading AI, not an AI agent reasoning about whose testimony to trust. Direct relevance to our scaffold is indirect.

## Seen only in snippets or from memory
a04, a18 (now abstract), a19, a20, a21, a22, b04, b09, b19, b20, c16-c21.

## GAPS
1. Does an LLM agent give less weight to the same evidence when it is written in a non-standard dialect or by a low-status source (Fricker testimonial injustice), measured at equal tokens with matched content?
2. What did the 2026 Science erratum change in Costello et al. (belief drop, durability, N)? Needed before using the AI-dialogue debunking claim.
3. Does a single-agent scaffold step that asks "what would change my mind, and from whom do I discount evidence" reduce sycophantic flips ("Are you sure?" 32-86%) without raising stubbornness?
4. Do Chuang (truth default) and Piao (polarization) disagree because of model, network size or prompt? A same-setup replication is missing.
5. What is the exact effect size (d) and replication status of the confirmatory-query effect in Sharma 2024, and does it appear for agents that search on their own rather than humans typing?
6. Is there any replication of Wood and Porter's near-zero backfire finding with LLM-generated corrections?
7. How strong is the accuracy-prompt effect outside the Pennycook lab and for LLM agents (an "accuracy check" before output)?
8. Does persuasion-accuracy trade-off (Hackenburg) appear when an agent argues in its own reasoning, i.e. does packing claims into a plan lower factual accuracy?
9. Which tested interventions against hermeneutical injustice in AI (Kay 2024 list) have any measured result?
10. Is the credibility-surplus claim (users over-trust LLM output, Mollema 2025) measured anywhere with numbers beyond Spitale 2023 (N=697)?

## Gap search results
Run 2026-12-07. Evidence in evidence_d.jsonl (d01-d18). New claims K19-K23; K04, K07, K11, K12, K13, K17, K18 updated. arXiv API and Semantic Scholar were rate-limited and WebSearch budget was spent, so papers were found through arxiv.org search pages, Crossref, PubMed and OSF.

1. Credibility deficit in LLMs (Fricker test): PARTLY CLOSED. Measured analogues now exist: Popovici 2026 (d04: persona status changes refusal 76.7% vs 62.2%, justification score 9.60 vs 6.90), Stranisci 2026 (d03), Borah 2025 (d09: same-politics sources chosen 72-89%), Pradhan 2026 (d05: weight follows methodology register, not numeric validity). Still missing: a matched-content dialect test at equal tokens beyond Hofmann.
2. Costello erratum: OPEN. Erratum exists (Science 22 Oct 2026, eaem1178, PMID 42912168) but its text was not reachable (d01). Follow-up N=2,193 (d02) supports the mechanism (facts), not the numbers.
3. Scaffold step against sycophancy without stubbornness: PARTLY CLOSED. Dubois 2026 (d11) shows restating statements as questions beats a "do not be sycophantic" prompt; He 2026 (d12) shows the stubbornness trade-off is real. No test of a "what would change my mind" step; that stays open.
4. Chuang vs Piao: PARTLY CLOSED. Not a model effect alone (Chuang holds for GPT-4 and Vicuna, d08; Piao used five models; Gu 2025 shows model-dependent results, d07). Network size, topic type and seeded identity remain untested. No same-setup replication.
5. Sharma effect size: CLOSED for d (d10: 0.76 and 0.60 in Study 1; 1.01-1.19 in Study 2). Agent-written queries: OPEN.
6. Wood and Porter with LLM corrections: OPEN. Paper still not opened (SSRN 403, Springer login). No LLM-correction backfire test found. Indirect: d02 shows AI corrections reduce belief and no backfire is reported in the abstract.
7. Accuracy prompt outside Pennycook lab and for LLMs: PARTLY CLOSED. Independent human replication direction: Stock 2026 (d15, N=965). Epstein 2021 (d14) shares authors. First LLM-agent numbers: Borah 2025 (d09). No independent LLM replication.
8. Persuasion-accuracy trade-off inside an agent's own plan: OPEN. Nothing found.
9. Tested interventions for hermeneutical injustice (Kay 2024): OPEN. Kay is a position paper; no measured result for its list. Only partial analogues (anonymisation d06, audit papers d03, d04).
10. Credibility surplus numbers beyond Spitale: CLOSED. d16 (N=404), d17 (reliance 65.42%, overconfidence 15.22-49.04%), d05 (74%).

Still unopened from the earlier list: Wood and Porter full text, Cinelli 2021, Guess 2023, Park 2023, Hackenburg and Margetts 2024, the Costello erratum.
