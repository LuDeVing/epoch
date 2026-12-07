# Critique A14.08 Core knowledge

## Corrections made (sources re-opened from saved texts this session)
Confirmed unchanged: MB4 (1018 tested, 567 included, 49.34%, BF01 8.40; b01), Izard 2009 (15/16, T(15)=5.3; 4v8 T(15)=1.9, P=0.071; a15), CoreCognition (74.91, 69.25, 68.29; 2,530 data points; 1,503 questions; a23/b14/c01), IntPhys 2 (GPT-4o 53.75, V-JEPA 2 57.51, humans 96.44, V-JEPA old 98.30; b13/c05), Slater 2010 (t(31)=5.45, chi2=12.5, 9.58 s vs 7.73 s; b07), Schlingloff 2020 (16 of 32, p=0.57; b02), Garrido 2025 (98/66 percent; b12).
Corrections and cautions:
- b17: the Testolin et al. leaderboard table extracts garbled; accuracy values (Qwen-72B .89, Qwen-7B .82, GPT-4V .74, Gemini Pro .60) are consistent, but the counting-level labels per model cannot be assigned reliably (GPT-4V is shown as 2-knower or 3-knower in the garbled rows, not stated). Treat knower labels as unverified.
- a01 and a28 say CoreCognition-style lists "objects, actions, number, space" versus Chollet's "agentness/geometry"; wording differs by source, not an error.
- a22 (Luo et al. 2025) is a position paper; its "GPT-4o fails 1-digit counting" is a citation of another work, not measured there.
- c22 and the ANS rows: no Chollet accuracy figures were read.

## Contradictions between sources
- Wynn 1992: direct replication works (b07) yet novelty control also produces the same direction; infants' reading remains contested (b07, b08, b25).
- Object permanence: looking-time effects at 10 months (a05 line) versus no pupil effect at 10 months (b09).
- ANS and math: correlations r .2-.4 (b05) but training g .11 with bias-adjusted about 0 (b06); b10 gives symbolic r .30 and no non-symbolic value.
- V-JEPA 98% IntPhys (b12) versus 57.51% IntPhys 2 (b13): benchmark specific.
- Prompting: cognitive-instruction prompt helped over 6% (c03) yet step-by-step hurt in other work (c14, c16).
- Hamlin helper effect: original and meta-analysis positive (b03) versus MB4 and the 15-month replication null (b01, b02). MB4 tested only the hill paradigm (b22, b23).

## Weak spots
- Most infant numbers (a02-a14) come secondhand through one review (Nikoloska 2008); original papers not opened. Xu & Spelke 2000 and Xu 2003 are single-source in this set.
- Looking-time studies are small-sample, often single lab. Only Izard, Slater, Schlingloff and MB4 give N and statistics.
- No pure text-LLM test of core knowledge was found except number-representation probes (c09, c10); most AI evidence is vision-language or video, which is weak evidence for our text-scaffold agent.
- Relevance to the agent is background only; no claim here changes the schema.

## Only seen in snippets (opened:false)
a01, a02, b06, b08, b10, b20, b21, b23, b24, c19, c24, c25, c26, c27. Qiu et al. 2021 numbers (b06) unverified.

## GAPS
1. Is there any text-only LLM study (no images) that tests counting, permanence or object tracking, with scaffold vs plain at equal tokens?
2. Does an external exact-count tool beat chain-of-thought counting in LLMs, and by how much at fixed tokens?
3. Do the CoreCognition low-level gaps hold for current 2026 frontier models and reasoning models, and for text-described versions of the items?
4. Original Xu & Spelke 2000, Xu 2003 and Feigenson et al. 2004: exact statistics, N and replications.
5. Have large-scale replications (ManyBabies) tested number or object permanence, not only helper preference?
6. What is the status of the Wynn 1992 effect in later multi-lab work, and Bremner 2017 eye-tracking numbers?
7. Do LLM number representations (Weber fraction, log line) predict behavioural errors across models beyond 7-8B?
8. Does object-based re-encoding of input (ARC objectness) generalise to non-grid tasks, with measured gains at equal tokens?
9. Does a persistent explicit goal/preference state help LLMs on BIB/AGENT-style text versions of agent reasoning?
10. Are there failed replications for the geometric-module reorientation or Dehaene cross-cultural (Munduruku) number findings?

## Gap search results
Evidence in evidence_d.jsonl (d01-d19). Sources opened in full or in part: d01-d09, d16, d17. Snippet or abstract only: d05 (partly), d10-d15, d18, d19. Search tools were limited (arXiv, Semantic Scholar and OpenAlex rate limits; 5 of 6 web searches used).

1. Text-only counting, plain vs scaffold: PARTLY CLOSED. d01 (GPT-4o-mini, Claude-3.5-sonnet) and d04 (Qwen2.5-7B, Llama3-8B, Gemma3-27B, GPT-4o, Gemini-2.5-Pro) are text-only. Decomposed counting gives large gains (Qwen 41-50 items 0.00 to 0.24; GPT-4o 81-90 items 0.18 to 0.83). Token cost not matched in either. No text-only test of permanence; d07/d08 test entity tracking only (models do well at small scale, K29).
2. External exact count vs CoT: CLOSED for direction, OPEN for exact tokens-matched size on text lists. d02: 1.00 vs 0.57 CoT; d03 gives tokens (TextCode 96% at 0.9k vs routing control 91% at 1.5k). Different tasks, single labs.
3. CoreCognition on 2025-2026 frontier models: PARTLY CLOSED. d06: GPT-5 84.37, Gemini-2.5-pro 76.70 (official protocol), human-level on several subtasks; the old "scale does not close the gap" claim is out of date (K13 now contested). Text-described items still untested; per-subtask numbers garbled.
4. Original Xu and Spelke 2000, Xu 2003, Feigenson 2004: PARTLY CLOSED. d09 (author review, read) confirms the ratio limits and the set-size limit of 3. Original N, means and tests NOT obtained (paywalls). d10 stays snippet only.
5. ManyBabies on number or permanence: OPEN. None found. Only a p-curve (d13, abstract) and the pupil study (b09). Treat as no large-scale replication.
6. Wynn 1992 in later multi-lab work and Bremner 2017: PARTLY CLOSED. Bremner replicates the looking effect with eye tracking and favours object tracking (abstract only, d12); no multi-lab Wynn replication found.
7. LLM Weber fraction beyond 7-8B: OPEN. No new study. d04 shows counting-state limits also in 27B and proprietary models, which is not a Weber test.
8. Object re-encoding beyond ARC grids: OPEN. Only the ARC paper (d18, snippet); d03 and d04 hint that re-encoding to clean text units helps in counting.
9. Persistent goal state on BIB/AGENT text: OPEN. Nothing found (d19).
10. Failed replications of the geometric module or Munduruku: PARTLY CLOSED. Conceptual challenges and adaptive-combination results exist (d15, snippets); Piraha exact-number debate summarised in d16; no clean failed direct replication of Hermer and Spelke or of Pica 2004 was found. Blind-adult geometry result supports the regularity effect (d17).

Claims changed: K13 to contested (GPT-5 result); K05, K23, K01, K03 got extra evidence ids. New: K26-K31. Open items for a later pass: 5, 7, 8, 9, exact statistics for gap 4.
