# Critique and cross-check: C11.06 Model selection links (BIC, Lasso, Ridge)

## Re-opened sources and corrections (10 key numbers)
Sources re-fetched from arXiv this session (text extracted, then deleted from D:/research_scratch/C11.06/).
1. Hastie et al. 2017 (1707.08692): SNR 1.0 gives PVE about 0.45 (max 0.5), SNR 0.25 gives PVE 0.1; PVE 0.86 = SNR 6; PVE 0.2 "more typical". CONFIRMED (a07, b21). Crossover SNR about 1.22 (low setting) and 0.42 (medium setting): CONFIRMED (b01). Correction: the SNR grid has 10 log-spaced values 0.05 to 6 (b01 right); a07's "20 steps, 20 repetitions" refers to a different figure and was not re-checked.
2. Garg et al. 2022 (2208.01066): transformer 0.58 and 0.09 vs lasso 0.62 and 0.08 at k=5 and 10: CONFIRMED (a15, b13, c16). Robustness error lists 0.0012, 0.0008, 0.0016, 0.0278 and 0.30, 0.013, 0.043, 0.58 CONFIRMED as quoted (b22).
3. Deletang et al. 2024 (2309.10668): Chinchilla 70B ImageNet 43.4%, LibriSpeech 16.4%, PNG 58.5%, FLAC 30.3%: CONFIRMED. gzip enwik9 32.3, Chinchilla 70B enwik9 raw 8.3, Llama 2 7B 8.9: CONFIRMED. Table 1 text extraction is scrambled, so the raw/adjusted column assignment for Chinchilla and the 2048-chunk LZMA2 23.0 figure rest on a garbled layout; the adjusted Chinchilla 70B enwik9 figure appears as 14008.3 (far above 100, consistent with c11). One caution: the 215.8/228.2/224.0 values in the Chinchilla row belong to the adjusted columns of the 1B/7B-type rows or to the raw non-text columns, not text; do not quote them without the original table image.
4. Huang et al. 2024 (2404.09937): 31 LLMs, 12 benchmarks, Pearson -0.93, RMSE 3.1%, about -0.95 per domain: CONFIRMED (a19, c13). Per-benchmark values vary: HellaSwag -0.881, TriviaQA -0.951 and one other -0.890 appear, so the linear claim is weaker on some single benchmarks.
5. Zhang et al. 2025 LLM-Lasso (2502.10648): 1592 genes, 161 samples, 800 genes selected by OMIM relevance, RAG recall@1 90.74, @3 87.04, @50 79.24: CONFIRMED. Correction to b15/a21: the adversarial design keeps the 800 most OMIM-relevant genes and replaces the remainder with random base64 strings. Evidence line b15 says "800 replaced"; the paper text says 800 are selected as most relevant and the others are corrupted ("Select most relevant 800 genes, Replace -> corrupted genes"). The exact corrupted count is therefore not 800 with certainty (likely 792). Claim K16 phrases it as "800 of 1592 replaced"; treat as unresolved (see GAPS 4).
6. Akyurek et al. 2023 (2211.15661): SPD Ridge(1/4) vs ICL 3.30e-05 and Ridge(4/9) vs ICL 6.10e-05 hold in the table at the matching ratios; the table shows Ridge(4/9)-ICL 7.52e-04 in another column. CONFIRMED with the note that 6.10e-05 is the best of several columns.
Not re-opened: Schwarz 1978, Zou 2006, Tibshirani 1996, Hoerl and Kennard 1970, Chen and Chen 2008 (b06, b18-b20 never opened; all labelled "from memory").

## Contradictions and tensions
- Bertsimas et al. (2016) said best subset beats lasso; Hastie et al. show this holds only at SNR above about 0.4-1.2. Mazumder et al. (2022) agree that L0 overfits at low SNR but fix it with an L2 term. These agree, not contradict, but the "who wins" answer depends wholly on SNR.
- BIC consistency (favours truth with large n) versus lasso CV (prediction): Xu et al. (c23) favour exhaustive BIC; Hastie et al. favour shrinkage at low SNR. Different goals (identify versus predict).
- LLM-Lasso reports o1 worse than GPT-4o and RAG hurting DeepSeek-R1; LLM-Select reports bigger models better. Not contradictory but model-size effect is not monotone.
- BoxLM: domain metadata helped overall but hurt on peregrine; Jeong et al. say names help. Metadata is not reliably useful.

## Weak spots
- Most LLM links are by analogy. No study in the evidence tests a pretrained LLM agent using a BIC, lasso or ridge rule on text reasoning; b24 says so explicitly.
- Many LLM-Lasso results are given only as plots (no headline numbers, c03); claim K16 is single-source.
- Huang et al. is correlational with 31 models and possible shared-confound with model scale.
- Evidence lines for the classical papers (b06, b18, b19, b20) were not opened; the claims using them (K06, K20) are marked single-source.
- AutoStan (2026) and SR4MDL are single reports with no replication.
- Only seen in snippets or memory: Chen and Chen 2008, Zou 2006, Tibshirani 1996, Hoerl and Kennard 1970.

## GAPS
1. Does a penalty on the number of reasoning branches or hypotheses (BIC-style ln(n) cost) improve answer accuracy at equal tokens versus a fixed cap? No LLM study found.
2. For a pretrained LLM (not a small trained transformer), does in-context behaviour on noisy text tasks shrink toward a prior like ridge, and at what noise level? b24 says not shown.
3. What is the signal-to-noise of an agent's own candidate answers (agreement across samples), and is it low enough that soft weighting beats hard best-of-N selection, as the Hastie crossover suggests?
4. In the LLM-Lasso adversarial test, exactly how many genes were corrupted, and does the result hold with other corruption rates and other datasets?
5. Does stability selection (keep claims recurring across subsampled runs) cut false claims relative to single-run or majority vote at equal tokens?
6. Is code length of a chain under a reference model (compression view) a useful verifier of chain correctness within one model, not only across models (Huang et al. is across models)?
7. Does the relaxed-lasso pattern (broad shortlist, then unshrunk commitment) beat single-stage selection in agent aggregation?
8. What do Chen and Chen (2008) EBIC, Zou (2006) adaptive lasso and Tibshirani (1996) actually report (open and confirm)?
9. Does the weight-decay / in-context ridge story carry over to scaffold design (how much instruction text is too much), measured as scaffold length versus accuracy?

## Gap search results
Evidence is in evidence_d.jsonl (d01-d17; 15 opened, 2 not opened). Claims K22-K29 added; K02, K03, K06, K14, K16, K21 updated.

1. Branch/hypothesis penalty (BIC-style) vs fixed cap: OPEN. No study found. Nearest tested ideas are budget-aware stopping and allocation (d07, d08, d15, d16). The last two WebSearch calls were refused by the shared budget, so the negative is weak (d17).
2. Pretrained LLM shrinkage toward a prior under noise: OPEN. Vacareanu et al. (d12) used noise 0 in all datasets, so ridge-like behaviour at different noise is untested (K28).
3. Agent SNR and soft vs hard selection: PARTLY CLOSED. Same-prompt samples are strongly correlated, effective sample size only about 1.7-2.2 (d07). On easy GSM8K, agreement is near unanimous (d08). GLS analysis says uniform majority is optimal under equal correlation, so soft weighting gains appear only when paths are heterogeneous. Self-certainty-weighted voting gains only 0.3-0.7 points (d09). No evidence that soft weighting beats majority in general.
4. LLM-Lasso corruption: CLOSED on the count, with a correction. The text says the 800 most OMIM-relevant genes are REPLACED by random base64 strings (800 corrupted, the informative ones). The earlier critique reading (800 kept, about 792 corrupted) was wrong. OPEN on generality: one rate, one task, GPT-4o only, results as plots (d01).
5. Stability selection for LLM claims: PARTLY CLOSED. SelfCheckGPT shows cross-sample consistency detects false sentences (AUC-PR 92.5-93.4 vs 83-87.5 for own probabilities, d11), but on biographies, not at equal tokens against majority vote, and without a subsampling error bound.
6. Code length of a chain as a within-model verifier: CLOSED as mostly negative. Perplexity does not separate correct from incorrect (d09); next-word accuracy correlates negatively with reasoning accuracy across input lengths (d14); better signals are self-certainty or sample consistency (d09, d11) and trace confidence (d10, 99.9% AIME 2025, up to 84.7% fewer tokens). The across-model compression-accuracy line (Huang et al.) does not carry within a model.
7. Relaxed-lasso pattern (broad shortlist then unshrunk commit): PARTLY CLOSED. BOSS (d15) shows sample-then-judge under a token cap beats Adaptive-Consistency (60.5 vs 58.6; 22 of 24 cells). It is not a shrink-then-unshrink design; gain is small.
8. EBIC, adaptive lasso, Tibshirani: CLOSED for theory and design, with caveats. Tibshirani 1996 full paper read (d05, d06). Zou 2006 and Chen and Chen 2008 read only through lecture or talk slides (d04, d03); the journal texts were not obtainable. EBIC behaviour confirmed in Foygel and Drton (d02). Zou's simulation table values were not extracted.
9. Scaffold length vs accuracy: PARTLY CLOSED. IFScale (68% for the best model at 500 instructions, d13) and Levy et al. (0.92 to 0.68 by 3000 tokens of padding, d14) show length costs. Neither tests a real scaffold, and no weight-decay analogy is established.

Unverified in this pass: d16 (Adaptive Self-Consistency numbers came from a search listing).
