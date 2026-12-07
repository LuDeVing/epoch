# Critique: B05.10 Pathology of replay (cross-check)

Date of check: 2026-12-07. Evidence files a, b, c read in full (78 lines). No evidence_d.jsonl existed; none was added. claims.jsonl (17 claims, B05.10-K01 to K17) and this file were missing at start and were written in this pass.

## Re-opened sources (10 numbers checked)
1. Chen 2024 overthinking (arXiv 2412.21187): 1,953% more tokens, 4.3% outcome efficiency (39/901), 35.8% process, -48.6% tokens ASDIV 741.8 to 381.6 at acc 96.9 to 96.8. CONFIRMED. (PDF table layout is scrambled; row labels needed care.)
2. Cuadron 2025 (arXiv 2502.08235): o1 high 29.1%, two low runs 27.3%, three 30.3%; regression slopes -7.894 (R2 0.892) and -15.938 (R2 0.839, p=0.010). CONFIRMED. Note: reasoning-model slope has p=0.000, so the p=0.010 belongs to the non-reasoning row only. Trajectory count is 4,018 in abstract, 3,908 in results (already noted in b20).
3. Huang 2024 (arXiv 2310.01798): GPT-3.5 GSM8K 75.9/75.1/74.7, CSQA 75.8/38.1/41.8; GPT-4 GSM8K 95.5/91.5/89.0; oracle GPT-4 GSM8K 97.5. CONFIRMED. The table labels these as 1, 3 and 5 calls (round 1 = 3 calls, round 2 = 5 calls).
4. Wang 2025 underthinking (arXiv 2501.18585): 225% more tokens, 418% more switches, over 70% of wrong responses hold a correct thought, QwQ AIME24 38.3 to 44.1, R1-Distill 61.4 to 64.1. CONFIRMED.
5. Gillan 2016 (PMC4786435): Exp1 N=548 OCD -0.040 p=0.049, depression p=0.439, anxiety p=0.778; Exp2 N=1413 eating disorders -0.037 p<0.001, impulsivity -0.034 p=0.007 (evidence a11 had -0.03 rounded), OCD -0.026 p=0.020. CONFIRMED. The a12 factor-vs-factor betas were not re-read.
6. Nour 2021 (PMC8357425): 28 patients (13 unmedicated), 27 controls; controls forward sequenceness at 40-60 ms, PFWE<0.001, patients none. CONFIRMED with correction: the sequenceness analysis uses n=27 per group (54 total), not 55; the 55 is the enrolled sample. Evidence a14 should read "55 enrolled, 54 in sequenceness".
7. Liu 2021 (PMC7610948): backward replay at 160 ms, high vs low utility t(28)=3.30 p=0.003; 30 ms forward t(28)=-0.34 p=0.74; no effect for need alone or gain alone. CONFIRMED. a17 says "no prioritisation for 30 ms forward"; the text says 30 ms replay (direction not stated in the sentence), so "forward" is the evidence-file reading, probably right but unchecked.
8. Hunter 2022 (PMC9849449): LSAS effect 0.029 (SE 0.008) t=3.61 p<0.001; N=743 (412 + 331) from 966 completers; Exp1 t=2.59, Exp2 t=2.507. CONFIRMED. Recruited 1000, 966 complete.
9. Kool 2016 (PMC5001643): median w 0.27 vs 0.48, rank-sum z=3.31 p<0.001; reward r=0.55 vs 0.10 (p=0.15); 381 kept; about 230-fold. CONFIRMED.
10. Fox 2026 (PMC12916499): N=7565 across nine datasets; CIT f2=-0.014 as top factor in the main comparison; ninth-best factor f2=-0.011, ahead of 99.88% of factors; r=0.85 refers to correlation between factor scores in the N=1413 discovery set, not "top factor r=0.85 with CIT" (b06 wording is loose). "7,665 candidate factors" and "4,990" were NOT found in the text I read; treat those two numbers as unverified. Candidate-factor count: derive from 99.88% rather than quote.

## Contradictions and tensions
- Fox 2026 says the CIT factor is the best explanation, yet f2=-0.014 is tiny and the same paper has factors nearly tied (-0.012). The "compulsivity deficits in planning" story is real but small; Kool 2016 adds that many such deficits cost no reward in the Daw task.
- Overthinking (Chen, Cuadron) versus underthinking (Wang): both say wrong answers are longer. They are consistent only if one separates "too many rounds after a correct answer" from "too many switches before any depth". Cuadron's pick-the-lower-overthinking selector and Wang's switch penalty push in different directions on depth.
- Reflection helps (Reflexion +22%) versus self-correction hurts (Huang). Resolution: outside feedback present or not. Reflexion's reported gains use environment signals; Huang uses none.
- PER helps on Atari (48% to 106%) but Fatemi notes uniform replay can win in places: priority is not free.
- Sharp 2022 worry link: p=0.04 with covariates, p=0.08 after Bonferroni, p=0.16 raw. Weak. Do not cite as support for rumination.

## Weak spots
- The whole subfield rests on one discussion sentence in Mattar and Daw 2018; no source measures rumination or craving against replay. Every pathology link is analogy.
- Rumination was measured in none of the human studies; they use compulsivity, social anxiety, worry, depression scores.
- Human replay-in-disease evidence is one lab (Nour 2021, 2023, overlapping samples) with 27-29 per group.
- Rodent anchors a19, a20, a21, a22, a23 and the c03, c04, c05, c19, c20, c21, c27 lines were not opened (c21 is relayed through Fatemi). a14 and c04 duplicate Nour 2021; use a14.
- LLM studies treat "overthinking" as token waste, not as a replay-priority error; mapping to rumination is a metaphor. Benchmarks are mostly math and short QA; QwQ-32B-Preview and o1 era models may not match later models.
- Claims with independent_sources=1 (K03, K06, K12, K14, K15, K17) need a second lab.

## GAPS
1. Does any study measure replay or intrusive-thought frequency in people with high rumination or craving, using a gain-x-need model? (Highest value: decides whether the pathology link is more than a sentence.)
2. At equal tokens, does a lesson-replay scheduler ranked by gain x need beat recency and random reuse in an LLM agent? (No test exists.)
3. How much of reasoning-model "overthinking" is repeated verification of already correct answers versus thought-switching before depth, on 2025-2026 models rather than QwQ and o1?
4. Does the Fatemi p(1-p) priority and uniform floor generalise from RL post-training to inference-time lesson memory?
5. Does the Fox 2026 CIT effect (f2 about -0.014) predict any behaviour that matters in a scaffolded agent, or is the effect too small to design around?
6. Is Nour 2021 reduced replay in schizophrenia replicated in an independent lab with larger N?
7. Does selecting between cheap runs by an overthinking score (Cuadron) hold outside SWE-bench Verified, on o1 only?
8. Why did Sharp 2022 find punishment perseveration but only a borderline worry link: is perseveration a better model of a stuck agent than rumination?
9. Do stored errors in agent memory (Xiong 2025) spread at the same rate for different agent architectures, and is deletion by later harm enough?
10. Can the "unwanted revisiting of pruned negative branches" (Huys 2012) be turned into a measured agent operator and tested?

## Gap search results (2026-12-07, evidence_d.jsonl d01-d16)
Tool limits: WebSearch budget was spent after two calls, Semantic Scholar and OpenAlex returned rate-limit errors, arXiv API returned HTTP 429 after the first batch. Gaps were worked with Europe PMC, arXiv PDFs and arXiv web search pages.

1. PARTLY CLOSED, still open for the real question. Yu 2025 (Nat Commun, EEG, N=68 of 80): higher trait anxiety goes with LESS reward backward replay (r=-0.27, p=0.029), the opposite of over-replay. The neutral-sequence "rumination" check was r=0.24, p=0.051, post hoc. Reward-replay increase vs depression scale r=-0.29 (p=0.015) and vs worry scale r=-0.22 (p=0.066). Nothing measures rumination or craving with a gain x need model (d07, d08, d09 unopened, d15). Do not cite as support for over-replay.
2. OPEN. No scheduler test. Nearest: mild recency decay beat none and fast decay inside one memory loop (0.998: 96.0% / 54.0% vs no decay 88.7% / 48.7%, d04) and read-time curation beat write-time (d14). Random reuse was not an arm anywhere. Still a test proposal.
3. PARTLY CLOSED. On 2025-26 models (R1, QwQ, Qwen3, R1-Distill) 61-93% of steps are removable after the answer exists, median critical prefix one step in 6 of 8 conditions (d01, math only, external judge gives only 31-60%). Long context removes post-answer checking (-36.1%) and some of that is real double-checking (d02). No paper gives a count split of repeated verification vs thought-switching; that split stays open.
4. OPEN. Nothing tests p(1-p) priority and a uniform floor at inference-time lesson memory. d14 and d03 support rebuilding guidance from raw cases at use time, which is a different lever.
5. NO NEW EVIDENCE; resolved by reasoning. f2=-0.014 predicts no behaviour in a text agent. The usable part is Kool 2016 (effort tracks pay-off) plus d12 (low effort enough on routine agent work). Treat CIT as non-actionable.
6. OPEN. No independent replication found; Kern 2026 cites only Nour 2021 and 2023 (same data) (d11). TDLM power (d10) means a replication would need larger N.
7. OPEN. No overthinking-score selector test outside SWE-bench Verified on o1. d12 and d13 show cheaper thinking holds on other agent tasks, which is not the same test.
8. OPEN with a lead. No new data on Sharp 2022. Eldar 2020, as cited in Kern 2026, links rest sequenceness to lessened flexibility when value-location pairings change, which fits perseveration more than rumination (secondary source only).
9. PARTLY CLOSED. Spread of stored errors is seen in two labs (Xiong 2025 on GPT-4o-mini, GPT-4o, DeepSeek-V3; Wang 2026 on Llama-4-Scout, Qwen3-Coder-Next, Gemma-4-31B). Deletion alone is not enough: deleting a rule leaves the runs made under it (d03, d05). No cross-architecture rate exists. K12 raised to established.
10. OPEN. No measured agent operator for Huys-style pruning found (d16).

New claims K18-K22 added; K02, K03, K08, K12, K17 extended with gap evidence.
