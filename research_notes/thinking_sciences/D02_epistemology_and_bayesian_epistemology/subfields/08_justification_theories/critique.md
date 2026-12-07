# Critique: D02.08 Justification theories (cross-check)

## Numbers re-opened (full PDFs, this session)
1. ParaRel (Elazar 2021): BERT-base consistency is 58.5 in the main results table and 58.2 (+-23.9) in the improvement table (a21/b14 say 58.2, c04 says 58.5). Both are real; different tables. BERT-ft 64.0 confirmed. Best-model 61.1 (c04) not re-found in text but plausible.
2. BeliefBank (Kassner 2021): raw F1 69.3 (69.2 at batch 1), constraints only 85.8, relevant feedback + constraints 86.6 at batch 10; text says about 95% consistency, +17% over raw. Confirmed. Note c01 and a22 differ only by rounding.
3. Self-consistency (Wang 2022): GSM8K +17.9, SVAMP +11.0, AQuA +12.2, StrategyQA +6.4, ARC-c +3.9 confirmed. c06 ranges (+3 to +6 UL2, +9 to +23 LaMDA/GPT-3) are different models; not a conflict.
4. Liu 2023: 51.5% recall and 74.5% precision confirmed.
5. Turpin 2023: up to 36% drop; Suggested Answer -36.3 (GPT-3.5), Always-A -18.7 confirmed.
6. Jiang 2021: ECE 0.095 to 0.044 (UnifiedQA + Combo), "over 53%" confirmed.
7. Maieutic: 72.5 vs standard 58.1 and CREAK 85.2 vs 60.3 confirmed.
8. Xie 2023: GPT-4 80% memorization ratio for most popular questions confirmed.
9. Zhou 2024: 47% average error among confident responses confirmed.
10. Kadavath 2022: "well-calibrated on diverse multiple choice and true/false" confirmed in abstract/text.
Not re-opened: Cohen 2023 LM vs LM (85.4 vs 65.2; PDF id guess failed), CoVe, Entailer, Self-RAG.

## Contradictions and weak spots
- Task note said claims.jsonl, critique.md and evidence_d.jsonl existed; none were on disk, so they were written fresh (16 claims; no evidence_d).
- Philosophy evidence (a01-a18, b01-b13) is almost all via SEP summaries, not the original papers. Weinberg 2001 was never opened (b13). c20-c25 are unopened book entries.
- a27/a28 were search snippets only; b24 and b26 opened but have no measurements.
- No LLM study tests reliabilism, evidentialism or foundationalism as such. Mapping from LLM work to theories is our interpretation.
- Most LLM results use old models (T5, BERT, GPT-3.5); 2024-2026 frontier models are barely covered. Few results are at equal tokens.
- Coherence impossibility results rest on fixed-reliability assumptions; Klein-Warfield vs Bovens-Olsson remains contested.

## GAPS
1. At equal tokens, does a BeliefBank-style contradiction check on a belief store beat plain self-consistency for current frontier models?
2. Do frontier LLMs weight sources by track record when given labelled reliability history (reliabilist hint), and does it beat relevance-only weighting?
3. Is sample-agreement confidence better calibrated (ECE, Brier) than verbalized confidence for 2025-2026 reasoning models?
4. How often do independent drafts from the same model share errors, making agreement a weak coherence signal (Olsson problem)?
5. Does forcing premise grounding (Entailer-style foundationalism) raise accuracy or only judged plausibility, on current models?
6. Is Goldman-style generality typing (what process produced this belief: recall, retrieval, inference) useful as a tag in the agent's memory for later weighting?
7. Do 2024-2026 studies measure reasoning-model CoT faithfulness (follow-ups to Lanham, Turpin)?
8. Do the original Weinberg-Nichols-Stich 2001 findings replicate (Truetemp, Gettier by culture), and does it matter for design?
9. What do Conee-Feldman evidentialism and Williamson E=K imply for what counts as the agent's "evidence" in a long context?
10. Does attribution training (Self-RAG, source-aware training) transfer outside synthetic data?

## Gap search results
Evidence in evidence_d.jsonl (d01-d14, d16-d17). WebSearch budget and the arXiv/OpenAlex APIs were throttled, so several gaps stayed open.
- Gap 1 (BeliefBank-style check vs self-consistency, frontier, equal tokens): OPEN. No study found.
- Gap 2 (source reliability weighting): CLOSED, answer is mostly no by default. Source discernment about 0 across 13 models (d08, d13); reliability swap effect ranges 0 to 100 points by model (d09); recency beats reliability (d10); validity ignored (d11). An explicit "assess source reliability first" prompt helped (d08). New claim K17.
- Gap 3 (sample agreement vs verbalized confidence, 2025-26): PARTLY CLOSED. Reasoning models overconfident (d06), calibration helped by reasoning training but abstention worse (d05); the only direct comparison (d07) is tiny and favoured verbalized confidence. Needs a larger equal-token study.
- Gap 4 (shared errors in same-model drafts): PARTLY CLOSED by d07 only (K18, single source).
- Gap 5 (Entailer-style grounding on current models): OPEN.
- Gap 6 (generality typing tag in memory): OPEN; no empirical study, design question only. d12 supports tagging provenance at write time.
- Gap 7 (reasoning-model CoT faithfulness): CLOSED. d01-d04. Faithfulness low and model-dependent; metric choice matters (K11 now contested).
- Gap 8 (Weinberg 2001 replication): OPEN, not opened (d17 placeholder).
- Gap 9 (evidentialism / E=K and long context): OPEN, no empirical source; philosophical mapping only.
- Gap 10 (attribution training transfer): PARTLY CLOSED, negative: d12 is synthetic only; no real-data transfer found.
Caveats: d07, d09, d11 are 2026 preprints from small or unknown groups; d09 numbers are from the text, not the table.
