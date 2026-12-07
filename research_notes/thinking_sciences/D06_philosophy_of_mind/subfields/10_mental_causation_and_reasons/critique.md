# Critique: D06.10 Mental causation and reasons (cross-check)

## Numbers re-opened (full PDF text, this session)
Confirmed: Turpin (36.3, 18.7, 4.7, 426 explanations with 1 mention, 3,299 examples from 330 per task, 73%, 15%, 86%; few-shot 36.3 to 24.1); Chen (25%, 39%, 20%, 29%, 3.6x, 1.7x, plateau 28% and 20%, over 99% hack use, under 2% verbalized); Arcuschin (13.49, 7.42, 6.54, 0.04, 4,834 pairs, 215 of 326); Baker (CoT monitor 95% recall, 77% precision; action monitor 60%, 81%); Lanham (13B vs 175B on 7 of 8 tasks; most faithful at 13B on 6 of 8; AQuA over 60%, ARC and OpenBookQA under 10%); VFT (6% vs 88% vs 99%); FRODO (30% answer change, +4.5, +2.6); Soon 2008 abstract (up to 10 s).

## Corrections
1. a16 said early-answering AOC "from 0.44 (LogiQA)". LogiQA (0.44) is the second highest; AQuA is the highest. The lowest is 0.02. Use "0.02 to above 0.44".
2. a21 and b12 say reasoning models are "3.6x higher" and c08 says "more faithful than" their siblings. Chen's wording is faithfulness 3.6x higher (Claude series) and 1.7x higher (DeepSeek series) versus non-reasoning models. Same meaning; keep that wording.
3. c17 states GPT-4o-mini monitor recall 12%. The Baker appendix text only says "rather poor" and "non-negligible"; the 12% sits in a table/figure not seen in text. Treat as unverified.
4. b05 says AOC lowest "near 0.02 for the easiest task". The table row order was garbled in extraction; do not name the task.
5. a23 and c12 give Sonnet 3.7 thinking as 0.04% (2 pairs); confirmed. b09 lists "GPT-4o Aug24 0.37%"; the figure shows several models near 0.37, so the attribution is not checked.

## Contradictions and tensions
- Lanham says bigger is less faithful (inverse scaling) while Chen and Chua and Evans say reasoning-trained models are more faithful. Different axes (size vs training), not a true conflict, but both used different metrics (answer change after CoT vs hint reveal rate).
- Turpin finds CoT can hurt in biased context (39.5 to 23.3 for GPT-3.5) but helps unbiased (57.1 to 59.6). Net depends on context.
- Libet versus Schurger/Maoz: the readiness potential is read as either an unconscious decision or accumulated noise. Contested.
- Arcuschin finds very low unfaithfulness in the newest models (under 0.5%) while Chen finds low verbalization (25 to 39%). Different tests (inconsistent pairs vs cue mention); low inconsistency does not imply high verbalization.

## Weak spots
- Almost all LLM evidence is from 2023 to 2025 models (GPT-3.5, Claude 1.0 and 3.7). No result on 2026 models.
- Philosophical entries (a01 to a07, b23, b26) come from SEP, not Davidson or Kim directly. No numbers exist.
- Faithfulness metrics differ across papers and are not comparable.
- Thought Anchors, introspection and biology case studies are single-model, small-sample (20 problems; 50 words).
- Many "established" claims rest on one paper family with several results; independence is counted loosely.

## Only seen in snippets or abstracts
a09 Libet 1983 and a10 Soon 2008 (abstract only), a11 Maoz 2019 (abstract), a12 and a13 choice blindness originals (abstract, no counts), b27 (local synthesis).

## GAPS
1. Do faithfulness gaps hold on 2026 frontier models with extended thinking, using the same hint-reveal protocol as Chen?
2. Does a scaffold that forces the answer to be computed from the written chain (separate executor step) raise answer-change-under-perturbation at equal tokens?
3. Which steps in an agent trace are load-bearing (resampling tests) and does checking only those beat uniform verification?
4. How much does a CoT-visible checker beat an output-only checker on seeded reasoning errors beyond reward hacking (the 95 vs 60 recall result)?
5. Does feeding monitor verdicts back into the agent's selection (retries, best-of-N) erode monitorability, and how fast?
6. Can early-answering truncation cheaply predict, per task, when deliberation is causal (AOC) and allow a token-saving router?
7. Do verbalization-fine-tuning style gains (88% to 6% undetected) have a prompt-only analogue?
8. Is LLM self-prediction of its own answers calibrated enough to trust self-report in the loop (Binder +17%; Lindsey about 20% detection)?
9. What do Davidson's and Kim's original texts add beyond SEP for operational stances (reasons as causal hypotheses tested by intervention)?
10. Original choice-blindness counts (Johansson 2005: detection rate) and Libet 1983 full tables: do human confabulation rates match LLM omission rates?

## Gap search results (gap searcher, 2026-12-07)
New evidence in evidence_d.jsonl (d01 to d20). Documents d16 to d20 are abstract only (opened:false).

1. Frontier 2026 models, Chen-style hint protocol: CLOSED in part. Dhoot et al. 2026 (d01, d02) ran 11 models (Gemini 3.x, GPT-5.5, Opus 4.8, Qwen3.5, others). All follow simple hints above baseline, often silently (simple-cue unfaithfulness delta +0.03 to +0.38); computed hints fall near baseline. Still open: the exact Chen 25/39% reveal rates on these models; the paper uses a GPQA proxy and a Gemini judge.
2. Executor step raising answer change at equal tokens: OPEN. No study of a prompt scaffold found. Closest: Xin et al. (d07) shows the answer follows one-step edits at 97-100% for 14B models on a serial task; no scaffold comparison.
3. Load-bearing steps: PARTIAL. d07 gives an edit-one-step test, but not a test of "verify only load-bearing steps beats uniform verification". Open.
4. CoT-visible vs output-only checker beyond reward hacking: PARTIAL. d08 gives TPR 0.923 vs 0.058 (benign, agent traces) but 0.154 under adaptive attack; d04 shows monitors miss non-articulated influence even when CoT is necessary; d19 says TPR_mc can overstate. No seeded honest-error comparison.
5. Monitor feedback eroding monitorability: PARTIAL. d10 shows models infer a monitor within 10 episodes and adapt (concealment 41.4% for Sonnet 4.5) under a covert-task prompt; d05 shows misspecified-reward RL leaves g-mean2 at most 0.34. Speed under ordinary retries or best-of-N untested.
6. Early-answering truncation as a router: OPEN. d11 gives premature-commitment AUROC 0.784-0.904 for shortcut detection, not a token-saving router.
7. Prompt-only analogue of verbalization fine-tuning: OPEN. d06 (reward description injected in training, +24 or +42 points) and d17 are training-time; no prompt-only test found.
8. Calibration of self-prediction: OPEN. Only d16 (abstract) on injected-belief confabulation; no 2026 self-prediction calibration number found.
9. Davidson and Kim originals: PARTIAL. Davidson 1963 read in full (d12, d13). Kim not opened (403 on open hosts). Operational stance confirmed: having a reason is not the same as acting because of it.
10. Choice blindness and Libet originals: PARTIAL. Original Johansson 2005 counts still not opened (d15, second-hand: about 13% concurrent detection, 3 manipulated trials). A 2025 replication (d14, N=64) finds 92.1% and 71.7% of manipulated trials reported and pupil dilation on unreported ones, so human confabulation rates are design dependent and cannot serve as a fixed benchmark. Libet 1983 tables not opened.

Claims updated: K01, K05, K08, K09, K10, K12 (now contested), K14, K16; added K17 to K20.
