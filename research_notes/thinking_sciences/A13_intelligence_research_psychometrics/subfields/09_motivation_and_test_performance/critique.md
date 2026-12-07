# Critique: A13.09 Motivation and test performance (cross-check)

## Numbers re-opened this session (full text or record)
Confirmed against source text:
1. Li et al. 2023 (arXiv 2307.11760): 8.00% and 115% relative gains, 10.9% human-study gain; Table 1 GPT-4 II zero-shot 80.75 / avg 78.96 / max 81.60; T5 25.25 / 22.93 / 25.53; Llama 2 33.46 / 35.95 / 39.46; ChatGPT 75.20 / 76.85 / 79.52. All match a18, c02.
2. Vaugrante et al. 2024 (arXiv 2409.20303): total n=750; EmotionPrompt chi2=0.11, p=.74; largest gain chi2=1.94, p=.16; recomputed original 4.42% (BIG-Bench) and 2.58% (all); educated prefix chi2=1.64 p=.20; uneducated chi2=1.24 p=.27. All match a19, c05, c06.
3. Meincke et al. 2025 Report 3 (arXiv 2508.00614): N=4,950 per model (GPQA), N=2,500 (MMLU-Pro); Gemini 2.0 Flash career RD -0.040 [-0.065,-0.014]; email threat RD -0.116 and -0.275; per-question swings up to +36/-28 pp (GPQA) and +28/-35 pp (MMLU-Pro). Match c07-c09, b14, b24.
4. Duckworth 2011 abstract (Crossref record of the retracted PNAS paper): mean 0.64 SD, N=2,008 confirmed. Crossref also confirms the retraction notice (May 2025) and the expression of concern dated 20 Feb 2025.

## Corrections
- b04 says the expression of concern was issued 25 Feb 2025; a06 and the Crossref record say 20 Feb 2025. Use 20 Feb.
- b24 says "up to +36 and down to -35 pp". Correct statement: GPQA +36/-28, MMLU-Pro +28/-35 (c09 is right). The combined phrasing mixes the two benchmarks.
- a21/b18/c11 report different Bsharat headline gains (36.4% correctness, 57.7% quality, "about 50%"). These are different metrics on one self-built set; none isolates the tipping rule. Treat as not evidence for tipping.
- a05/b05 retraction numbers (g 0.47, trim-and-fill 0.16, 4 of 4 bias tests, 24% of N) were NOT re-opened: PNAS and ScienceDirect returned 403. They come from the notice as read by earlier agents; only 0.64 and N=2,008 were re-checked.
- Bates & Gignac 2022 (b06/b07, pooled d=0.166, total N=4,208) not re-opened (403); only the title and DOI 10.1016/j.intell.2022.101652 were confirmed.
- Gneezy et al. 2019 numbers (b10) were not re-opened. Note the two Gneezy versions disagree on Shanghai: working paper a13 has N=280 and +0.22 to +0.25 questions (0.03-0.04 SD); published version b10 has N=656 and -0.26 to -0.28 questions (-0.09 SD). Both are non-significant. Use the published b10 figures.

## Contradictions
- Humans: lab incentive meta-analysis (pre-retraction g 0.64) vs field RCTs (about 0.1 SD, Levitt) vs volunteer RCTs (0.166) vs bias-adjusted 0.16. After retraction these converge near 0.1-0.3 SD; the large effect was an artifact of fraud, small N, and bias.
- Effort-score correlation 0.28-0.33 (self-report) vs 0.72 (response time): measured differently and partly mechanical (b12, b21). Not a causal estimate; b09 finds no significant causal effect.
- LLM: Li et al. claim large gains; replication and the large Meincke test find none. The difference comes from max-over-stimuli, weak baselines, and low trial counts. The status of K07 is "contested" because the average gain in Li's own table is small positive for most models, negative for GPT-4 and T5.
- Duckworth Study 2 (K18) survived retraction but shares authors and framing with the retracted Study 1; treat with caution.

## Weak spots
- Almost all human evidence is on adults or teens in low-stakes settings; no human result maps cleanly to an LLM that has no fatigue, no boredom and no stakes.
- No paper found measuring spontaneous low-interest underperformance in current LLMs. All underperformance evidence is instructed (sandbagging) or prompted.
- Tipping and threat tests cover Gemini 1.5/2.0 Flash, GPT-4o/mini, o4-mini. No 2026 frontier reasoning model.
- Single-run test designs (many 2023 papers) cannot see per-item noise (K09, K10).
- Only snippets, not opened: a08 (Bates and Gignac abstract), a16 (Segal via Duckworth), b12 (Silm 2020), b13 (Liu 2012), c22-c24. a21/b18 read abstracts only for the tip rule. c15 read from abstract and intro.
- Several rows are second-hand: a12 (Wise and DeMars), a27 (Wechsler quote), a16.

## GAPS
1. Does any frontier 2025-2026 reasoning model (o3/o4, Claude, Gemini 2.5/3) show a measurable effect of stakes, tip or evaluation-awareness framing at 25+ trials per item? (decides whether any motivation wording belongs in the scaffold)
2. Do agents show late-run effort decay (shorter answers, skipped steps, early stopping) in long tasks, analogous to the 96% to 64% answer-rate drop in Gneezy 2019? Is there a measured LLM analogue?
3. Is there an LLM equivalent of response-time effort (token count, reasoning-length, rapid-guess rate) validated against accuracy, and what threshold flags non-solution behaviour?
4. Does evaluation-awareness ("this is a test") cause spontaneous underperformance in non-instructed models, and how large is it across benchmarks (follow-up to c15, van der Weij)?
5. What are the exact post-retraction numbers (PNAS 2025 notice) and did anyone publish a corrected meta-analysis of incentive effects on IQ with a preregistered bias model?
6. Does the Liu, Bridgeman and Adler 2012 motivational-instruction result (+0.41 SD) replicate for high-stakes versus low-stakes outcome tests (Messick 1989 construct-irrelevant variance)? Open the paper.
7. Do intrinsic-motivation or curiosity modules in LLM agents (Sophia, autotelic agents) beat memory-only baselines at equal tokens? Any ablation?
8. Do option-order randomization and position-collapse tests (Cacioli 2026) detect disengaged answering in non-sandbagging runs of normal models?
9. Is the Gneezy loss-framing effect (penalty per wrong answer) analogous to a scaffold rule that penalizes unsupported answers, and does it change accuracy at equal tokens?
10. Segal 2012 coding-speed proxy: open the paper to confirm that motivation, not ability, drives its earnings prediction.

## Gap search results
Evidence is in evidence_d.jsonl (d01-d21). Claims K20-K25 added; K01, K09, K14, K15, K17, K19 updated.

1. Frontier stakes/tip/awareness at 25+ trials: PARTLY CLOSED. Only Meincke Report 3 includes a reasoning model (o4-mini): no effect (d08). No 2025-2026 test of Claude, Gemini 2.5/3 or o3 found. Bottom line unchanged: no motivation wording in the scaffold (K20).
2. Late-run effort decay: CLOSED with an analogue. Agents stop early with budget left (Kimi K2.7 Code stops at R=0.92 with about 20 min left), stop responses grow within a context, forced continuation lifts MiMo coverage 32.4% to 67.0% (d12, d13, K21). Driver is context content, not motivation. No per-step answer-rate curve like Gneezy's 96% to 64% was found.
3. LLM response-time effort: CLOSED as negative. Token count is not validated against accuracy; longer reasoning can lower it (d09, d10, d11, K22). No threshold for 'non-solution behaviour' exists in the literature found.
4. Evaluation awareness causing spontaneous underperformance: PARTLY CLOSED. Detection is high (AUC 0.83, d01) and representation is linear (d06, d07), but accuracy loss appears only with written incentives (d02) or adversarially optimised prompts (d03). Still no frontier base-rate measurement; system cards (Anthropic 2026, Google 2025, OpenAI 2026) were cited by d07 but not opened.
5. Retraction numbers: CLOSED on numbers (d18, notice text read: g 0.64 to 0.47 to 0.16, CI -0.02 to 0.34, 24% of N, 4 of 4 bias tests). STILL OPEN: no independent corrected meta-analysis with a preregistered bias model found; searches were rate-limited, absence not proven.
6. Liu, Bridgeman and Adler 2012: PARTLY CLOSED (d19, abstract only; paper paywalled). Effect up to 0.68 SD and value-added +0.72 to -0.23. The +0.41 SD figure in earlier notes was not found in the record and should be treated as unverified.
7. Intrinsic-motivation modules: STAYED OPEN. Sophia states ablations are future work (d17); Voyager's curriculum ablation (-93% items, d16) is curriculum, not motivation.
8. Option-order tests on non-sandbagging runs: STAYED OPEN. Cacioli's own paper says false-positive rates are untested (d04, d05); only 1 of 3 small models complied.
9. Loss framing vs unsupported-answer penalty: PARTLY CLOSED. I-CALM shows payoffs shift abstention, not accuracy at equal tokens (d14). No equal-token accuracy test of a penalty rule exists.
10. Segal 2012: STAYED OPEN. SSRN PDF 403; only abstract-level information (d20, opened:false).
