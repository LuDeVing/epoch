# Critique and cross-check: F01.10 Usage-based and connectionist models

Cross-checker pass, 2026-12-07. Sources re-opened as full text: Yedetore et al. 2023 (arXiv), Misra and Mahowald 2024 (arXiv), Hu et al. 2020 (ACL), Warstadt et al. 2020 BLiMP (TACL), Warstadt et al. 2023 BabyLM (CoNLL), Kirov and Cotterell 2018, Marvin and Linzen 2018, Chang and Bergen 2022, Wei et al. 2021 (partial). Vong et al. 2024: abstract only. Verification lines are in evidence_d.jsonl (d01 to d10).

## Corrections made
1. BLiMP overall accuracies (a11) were wrong. Published table: 5-gram 60.5, LSTM 68.9, Transformer-XL 68.7, GPT-2 80.1, human 88.6. a11 had 61.2 / 69.8 / 69.6 / 82.6. Row labels are scrambled in the text extraction, so the model order is inferred from table order.
2. BabyLM track sizes (b07) were swapped. Strict = 100M words; Strict-Small = 10M words. a05 and c06 were right.
3. Yedetore corpus size: 9.6M words total, 90% for training (about 8.6M). The "8.5M" in c-lines and "9.6M" in b-lines are both approximately right; quote it as "9.6M words, about 8.6M for training".
4. Vong et al.: 61 hours (not "about 60"). The 61.6% classification figure is still from recall and unverified.
5. Hu et al. 2020 (a08): architecture beats data size, but only by 7 AIC points (-581 vs -574). Treat as moderate, not strong.
6. Chang and Bergen: child R2 is 0.01 in one regression and 0.03 in another; both near zero. Model corpus was 852.1M tokens vs 7.5M for CHILDES.

## Contradictions between sources
- Yedetore et al. (hierarchy not learned from about 9.6M words of CHILDES) vs Mueller and Linzen 2023 (over 50% hierarchical answers from 5M words of child-directed speech). They differ in model depth, data filtering and test. Not resolved; this is the most decision-relevant open conflict for the "structure from exposure" story.
- Chang and Bergen (models learn by frequency, not like children) vs Misra and Mahowald (models generalise past frequency via related constructions). Compatible only if frequency applies to word learning and abstraction applies to constructions.
- Constantinescu et al. 2024 (no critical period in LMs) contradicts claims that critical-period effects follow from statistical learning alone.
- Starting small: Elman 1993 positive; Rohde and Plaut 1999 negative; BabyLM curricula mostly negative. Only seen in snippets and secondary reviews (b22 to b25, c24).

## Weak spots
- Most "established" claims rest on one paper counted across several evidence lines. After review, 9 claims were downgraded to single-source (K01, K03, K04, K05, K06, K09, K15, K16, K17).
- Founding works (Elman 1990, 1993; Tomasello 2003; MacWhinney; Bybee) were never opened (a22, a23, c24 are snippet-level). No exact numbers from them.
- Many LLM results are about small models from 2018 to 2023; frontier-model results are scarce (only LINGOLY, Kalamang, wug, Hu 2024).
- Held-out irregulars in Kirov and Cotterell are 7 items; 28.6% is 2 of 7.
- Rohde and Plaut 1999, Elman 1993, Vong 2024 body: snippets or abstract only.
- No study here measures a scaffold or prompt-structure effect at equal tokens; agent tests in claims.jsonl are proposals only.
- Usage-based predictions that are about children (Tomasello's item-based learning, MacWhinney competition model) have no matched LLM tests recorded.

## GAPS
1. Does a scaffold step that forces explicit structure (bracketing, decomposition) fix the hierarchical-rule failure seen in plain next-word models, in current frontier LLMs? (Yedetore et al. tested only small models.)
2. Why do Yedetore et al. and Mueller and Linzen disagree on how much child-directed data is needed for hierarchical bias, and is it depth, filtering or the test?
3. Do frontier LLMs generalise rare constructions from near analogues (Misra and Mahowald style) and does retrieving analogues into the context mimic that?
4. What were the original Elman (1993) and Rohde and Plaut (1999) numbers, and does starting small help any modern setting (for example few-shot order)?
5. What did Vong et al. (2024) measure exactly (classification accuracy, Labeled-S results, controls)?
6. How do frontier models (2025 to 2026) score on BLiMP, wug tests (Weissweiler) and LINGOLY, and does reasoning or scaffolding change those numbers at equal tokens?
7. Do 2025 BabyLM results (third challenge, multimodal track) change the conclusion that curricula do not help and architecture does?
8. Is there evidence that item variability in few-shot examples (type frequency) improves LLM in-context generalisation, matching the Bybee-style finding in training data?
9. What are the primary figures from Tomasello (2003) and MacWhinney's competition model that make testable predictions for an LLM agent?

## Gap search results
Gap-searcher pass, 2026-12-07. Opened as full text this pass: Mueller and Linzen 2023, Rohde and Plaut 1999, BabyLM 2025 findings, Vong et al. 2024 (gwern copy), Ismayilzada et al. 2025, Hofmann et al. 2024, Levy et al. 2023, Xiao et al. 2025. Evidence is d11 to d23 in evidence_d.jsonl. Elman (1993), Tomasello (2003) and MacWhinney were not opened. Only 5 of 6 allowed searches were used; the arXiv, Semantic Scholar and OpenAlex APIs were rate-limited.

1. Scaffold structure fixing hierarchical failure in frontier LLMs: OPEN. No study found that tests explicit bracketing or decomposition on a frontier model. Related: chain-of-thought gave no gain on morphology for GPT-4 (d20).
2. Yedetore vs Mueller and Linzen: MOSTLY CLOSED (K02 now established). Yedetore used LSTM 2 layers and Transformer 4 layers with next-word training only. Mueller and Linzen found depth is the key factor (slope 0.70 per layer vs 0.13 hidden size) and fine-tuned on ambiguous data. CHILDES gives 0.73 at 5M words vs about 0.20 for 100M Wikipedia. Mixing CHILDES into larger corpora did not help (0.27, 0.67). No single experiment varies depth, test and filtering together.
3. Frontier LLMs and analogues from near constructions: OPEN for Misra and Mahowald style tests. Partial: Hofmann et al. (GPT-J only) show analogy to exemplars, weighted by token frequency; coverage-based retrieval helps in context (d21, d22).
4. Elman and Rohde and Plaut numbers: MOSTLY CLOSED. Rohde and Plaut read in full (d13, d14): complex regimen better, F(1,150)=53.8; limited memory 0.027 vs 0.025; Elman's quoted numbers 0.177 and 0.852. Elman 1993 original unread. Starting small in few-shot order: no evidence found.
5. Vong et al. measures: CLOSED (d17, d18). Labeled-S 61.6% (22 concepts), shuffled 26.7%, random features 38.0%, CLIP 66.7%, linear probe 81.6%; 64 novel categories 34.7%.
6. Frontier models on BLiMP, wug, LINGOLY: PARTLY CLOSED. GPT-4 on Turkish and Finnish productivity trails humans by 43 to 51 points; CoT does not help (d19, d20). Claude, GPT-5-class and reasoning models on BLiMP or LINGOLY with equal-token comparison: not found, OPEN.
7. BabyLM 2025: CLOSED (d15, d16). Conclusion holds: objective, architecture and teacher interaction win; curricula mixed; multimodal weak.
8. Item variability in few-shot examples: PARTLY CLOSED. Coverage and diversity help on hard or off-distribution items (d22, d23), but no study manipulates type frequency per se, and Hofmann et al. suggest LLMs follow token frequency (d21). K04 downgraded to contested.
9. Tomasello 2003 and MacWhinney figures: OPEN. Not opened; the one search aimed at them was refused for budget.
