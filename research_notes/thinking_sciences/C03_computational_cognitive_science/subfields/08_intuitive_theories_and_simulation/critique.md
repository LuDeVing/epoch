# Critique and cross-check: C03.08 Intuitive theories and simulation

## Corrections made (sources re-opened this session)
Re-opened and checked against full text: Mind's Eye (arXiv 2210.05359), Garrido et al. V-JEPA (2502.11831), Physion (2106.08261), Schulze Buschoff et al. (2311.16093 v3), MMToM-QA (2401.08743), AutoToM (2502.15676), Think Twice / SimToM (2311.10227), NIPE (2306.14325).
1. Mind's Eye: 24.0 to 51.9 zero-shot and 38.2 to 84.2 few-shot, gains 27.9 and 46.0, confirmed. 
2. V-JEPA: 98% IntPhys (CI 95-99), 66% GRASP, 62% InfLevel-lab, 0.1% of data = 128 hours, confirmed.
3. Physion: human 0.71, t=27.5, 800 participants, 112 excluded, confirmed. Nuance: the paper says GNS/DPI matched humans on MANY scenarios, not all; per-scenario accuracies in Table S1 vary (e.g. GNS 0.604 on one scenario). a22's phrase "reach human-level accuracy" should read "on many scenarios".
4. Schulze Buschoff: CORRECTION. b16 labels the Fuyu coefficient 0.26 (R2 0.067, human R2 0.556) as "counterfactual". In the paper that is the CAUSAL-type question ("Ball B went through the gate"). The COUNTERFACTUAL question gives Fuyu 0.42 (CI 0.28-0.57), R2 0.185, human-to-human 0.85, R2 0.698. a27 is right; b16 is wrong. Claude-3 -0.22 (R2 0.076) is on the causal question. Also: the 2024 and 2025 versions are the same study; counting them as two sources would be wrong.
5. MMToM-QA: humans 93.0 multimodal, GPT-4V 44.0, BIP-ALM 76.7 (LLaMA 2) and 75.3 (GPT-J); text-only humans 82.5, GPT-4 48.0, confirmed.
6. SimToM: the main table text extraction is column-shifted, but the ablation table confirms GPT-3.5 ToMI 81.0 (CoT 34.0, +47.0) and BigToM 70.5 (CoT 56.25); GPT-4 BigToM 92.0 vs CoT 93.25 (-1.2), ToMI 87.75 vs 74.25 (+13.5). c05 confirmed. Note c05 says "GPT-3.5 70.5 / GPT-4 92.0" per model; the paper's row labels are garbled in the extraction, so the model attribution for the 92.0/87.75 row rests on the delta values matching the CoT baselines, which they do.
7. AutoToM mean 82.43 vs GPT-4o 63.39, Gemini 2.0 Flash Thinking 74.18, o3-mini-high 73.94, confirmed.
8. NIPE R=0.927 (CI 0.877-0.953), GPT-4 0.658, GPT-3.5 0.100, n=46, confirmed.

## Contradictions and duplicates
- evidence_a, b, c repeat the same papers (Battaglia, Gerstenberg, Davis, Physion, Garrido, Schulze Buschoff, MMToM, NIPE, Mind's Eye). Independent source counts in claims.jsonl count papers, not lines.
- Garrido: a24 and b13 say Qwen2-VL-7B and Gemini 1.5 Pro are only marginally above chance; consistent across lines.
- IntPhys 2: b14 says best MLLM 64% on the easy subset; c08 says overall 55.63 (Gemini 2.5 Flash). Not contradictory (subset vs overall) but not re-checked.
- Ullman 2023: b19 (replication) vs c07 give the same numbers.

## Weak spots
- Not re-opened: Battaglia 66% accuracy, Gerstenberg r/RMSE values, IntPhys 2 (PDF download failed), PhysBench, LikePhys, LLMPhy, SIMPLE, LAIP, LIRAS. They remain as extracted by the earlier agents.
- Battaglia 2013 has few direct replications in the evidence; the critique side (Davis et al.) is a review, with failed-prediction studies (Ludwin-Peery 2020, 2021) only summarised, no sample sizes.
- c22-c25 were not opened (opened:false).
- No LLM study here tests the simulation hypothesis on text-only reasoning with a modern reasoning model; almost all LLM evidence is vision-language.
- Gelpi (LAIP) and LIRAS results come from small task sets.
- Counterfactual-simulation test on LLMs uses only 2024-era models; none on 2025-26 reasoning models.

## What was only seen in snippets
Nothing in the evidence files is marked as snippet-only except the opened:false lines c22-c25.

## GAPS
1. Do 2025-26 reasoning models (o3, Gemini 2.5 Pro, Claude 4-class) on text-described physics and causal scenarios match or beat humans, with and without a code-execution simulator, at equal tokens?
2. Does an explicit "remove the cause and re-simulate" step (Gerstenberg-style counterfactual) improve LLM causal-attribution judgments against human ratings, and by how much versus CoT?
3. How many imagined rollouts per question are optimal for an LLM agent (humans use about 3-7), and does adding noise to imagined states improve calibration as it does in the human models?
4. For which model strengths does perspective filtering (SimToM) help or hurt (GPT-3.5 +47 vs GPT-4 -1.2 on BigToM)? Does it still help current frontier models on adversarial ToM variants?
5. Does the hypothesis-likelihood-posterior scaffold (AutoToM, LAIP) keep its gain over reasoning models such as o3 on held-out ToM benchmarks, and what is its token cost?
6. Replications and failed replications of Battaglia 2013 (stability illusion, sample count estimates) with modern N; sample sizes of Ludwin-Peery 2020-2021 failed-prediction studies.
7. Does framing sensitivity (pendulum draw vs place, Davis et al.) appear in LLMs: same physics, different answer format, different accuracy?
8. Is the LLM failure on IntPhys 2 and GRASP a perception failure or a reasoning failure (Ballout et al. suggest encoders carry the information)? Does a text caption plus simulator close the gap?
9. Do gains from block-tower RL transfer when the training is instead a scaffold rather than weights (Schulze Buschoff 2026 found no transfer)?
10. Check IntPhys 2, PhysBench and LikePhys numbers against the full texts.

## Gap search results (evidence_d.jsonl, d01-d20)
Search note: the shared WebSearch budget was already used up, and the arXiv API, Semantic Scholar and OpenAlex returned rate-limit errors, so papers were found by known IDs, Crossref and the OSF API and read in full text (PDF).

Closed:
- Gap 10 (check numbers). IntPhys 2 (d01-d03) and PhysBench (d04-d06) confirmed from full text. IntPhys 2: best MLLM Gemini 2.5 Flash 55.63 overall, 64.42 on the easy split, humans 96.44; models are scored at their best run. PhysBench: GPT-4o 49.49 vs human 95.87. LikePhys was not read, so it remains unchecked.
- Gap 6 (part). Ludwin-Peery et al. sample sizes found (d16-d18): N=100 (201 recruited), N=60, N=60, all preregistered. No direct modern-N replication of the Battaglia 2013 stability illusion was found in any opened source, so that half stays open.

Partly closed:
- Gap 5. ThoughtTracing (d07-d10): hypothesis-weighting scaffold on GPT-4o beats o1, o3-mini and R1 on three of four ToM benchmarks with fewer tokens. Full o3, Gemini 2.5 Pro and Claude 4-class models are untested; AutoToM and LAIP against o3 also untested. Token ratios are only in a figure.
- Gap 4. Over-reasoning hurts on true-belief items (d10); ExploreToM shows ToM sets where GPT-4o scores 9% (d11). Nobody has tested perspective filtering (SimToM) on adversarial sets or on frontier models, so the SimToM question stays open.
- Gap 8. PhysBench error analysis (d05): perception 37-45% of errors, missing knowledge 23-35%. IntPhys 2 gives no split. A caption plus simulator pipeline was not tested anywhere.
- Gap 1. PHYBench (d19) shows Gemini 2.5 Pro 36.9% vs 61.9% for human experts on text physics, but no code-simulator arm and not intuitive physics.
- Gap 2. Only text counterfactual benchmarks found (d13-d14); no study compares an explicit re-simulation step with CoT against human causal ratings.

Stayed open:
- Gap 3 (number of rollouts and noise for LLMs): nothing found.
- Gap 7 (draw versus place framing in LLMs): only generic format sensitivity (d02) and counterfactual task variants (d15, abstract level only).
- Gap 9 (scaffold transfer): PhysAgent (d06) hints that tool wrappers help several subtasks, but it is a different setup; no direct test.
- Not opened: LikePhys, LLMPhy, SIMPLE, LAIP, LIRAS, and the Battaglia 2013 66% number.

Corrections to earlier files: claims saying 'o3' for ThoughtTracing should read 'o3-mini'; d01 shows b14 (64% easy) and c08 (55.63 overall) come from different columns of one table.
