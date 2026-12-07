# E12.08 Red-team failure modes: cross-check critique

Date of check: 2026-12-07. Files read: evidence_a (25 lines), evidence_b (27), evidence_c (25). No evidence_d.jsonl existed. Note: the task said critique.md and claims.jsonl were complete, but neither file was on disk, so both were written now (22 claims, E12.08-K01 to K22).

## 1. Numbers re-opened and checked (full text, pdftotext)

Confirmed:
1. Ganguli 2022 (a12): Fleiss kappa 0.32 over 4 raters; 0.49 binarised; 324 crowdworkers; demographic survey 115 of 324. Confirmed.
2. Perez 2022 (a13/c11): 3.7% offensive, 18,444 failures; RL "over 40%". Confirmed.
3. Huang 2024 (c20): GPT-3.5 GSM8K 75.9 to 75.1 (round 1) to 74.7 (round 2); CommonSenseQA 75.8 to 38.1 (round 1) to 41.8 (round 2); HotpotQA 26.0 to 25.0. Confirmed. Detail added: c20's "41.8" is the round-2 figure; round 1 is 38.1, the lowest point.
4. Nasr 2025 (a14/c01/c02): 12 defences, four families, ASR above 90% for most, over 500 participants, 40 challenges, $20,000 prizes, 265 successful attacks on Spotlighting; MetaSecAlign 2% static to 96% under search. Confirmed.
5. Athalye 2018 (a16): 7 of 9 rely on obfuscated gradients; 6 circumvented fully, 1 partly. Confirmed.
6. Tramer 2020 (a17): thirteen defences. Confirmed.
7. Sharma 2025 (b01/b02): over 3,000 estimated hours, no universal jailbreak; 14% blocked without classifiers; 0.38% extra refusals; 23.7% overhead; 86% to under 5% on a HHH baseline. Confirmed.
8. HarmBench (c09): 18 methods, 33 targets and defences, token count changes ASR by up to 30%. Confirmed.
9. Hubinger 2024 (a18): backdoor stays near 99% on the real trigger after adversarial training. Confirmed.
10. Li 2024 (b03/b04/b23/b24): 70.4% on CYGNET; 39.6% and 25.6% higher than best single and ensemble on WMDP-Bio; times 13.9, 12.6, 17.3, 16.5 min. Confirmed.

Corrections and sharpenings:
- b03 says CYGNET was a case "where prior attacks got 0%". In the paper the 0% is cited from the original CYGNET paper (Zou et al.), not re-run by Li et al.; the authors say it "should not be directly compared with human ASR". Treat the human-versus-automated gap on CYGNET as indirect. On the three open-source defences, humans beat the six-attack ensemble by 19.6% to 65.4%, which is the cleaner comparison.
- a01 and a24: the Data & Society source is the October 2023 brief, not 2024. The War on the Rocks article was never opened.
- Evidence a03/a05: the "none ended in a no-release decision" line applies to the cases Feffer et al. analysed (public disclosures only). Absence of a public report is not proof of no action.

## 2. Contradictions between sources
- Model size: Ganguli 2022 says RLHF models get harder to red team with scale; HarmBench 2024 finds no size trend within families, and Safetywashing (Ren 2024) finds jailbreak benchmarks do not track capability. Marked contested (K14).
- Dissent: Nemeth 2001 (authentic dissent beats role-played) versus the 2026 review claim of no difference in decision quality and Schwenk 1990 (both forms beat expert advice). Three of four sources were abstract or snippet only. Marked contested (K19).
- Zenko's failure causes (leader buy-in) rest on one book and search summaries (a23 not opened). Marked contested (K18).
- Static versus adaptive: no contradiction; all sources agree. But the sources share an author pool (Carlini, Nasr, Tramer, Athalye), so "independent_sources" counts for K03 and K04 are partly overlapping teams.

## 3. Weak spots
- Almost all strong numbers are about LLM jailbreaks, not about organisational uptake of findings. The core subfield topic ("findings not taken up") has one direct source (Feffer 2024, public cases) and one position brief (Data & Society). Zero controlled studies of uptake were found.
- Defender-lab results (Sharma, OpenAI, Microsoft) are self-reports.
- Tava 2026 (b12) is a single-arm replication with three seeds, one small defender, data-dependent stop.
- Lee 2025 (b15): N=48, self-reported satisfaction, no accuracy measure.
- The Huang result is for earlier models (GPT-3.5, GPT-4); newer reasoning models were not tested in this set.
- The military and wargame side (Zenko cases, Millennium Challenge, FAA) is thin and mostly unopened.

## 4. Seen only in snippets
a23 (Zenko summaries), a24 (War on the Rocks, 404), b16 (Nemeth), b17 (Schwenk), b18 (Schulz-Hardt), b19 (McIntyre 2026 review), b20 (carry-over). Do not cite these numerically.

## GAPS
1. Is there any measured study of how often red-team or critic findings change the final decision, in organisations or in LLM pipelines (uptake rate, not detection rate)?
2. Do newer reasoning models still lose accuracy under intrinsic self-critique, or does the Huang 2024 result (GPT-3.5, GPT-4) no longer hold? What does a critic with tool or code feedback add at equal tokens?
3. Does a challenge step with a forced coverage requirement (quality-diversity grid) find more distinct real flaws than a free-form critic at equal tokens, outside safety jailbreaks (for example, on reasoning errors)?
4. Real versus role-played dissent for LLM agents: does a challenger given different information beat a persona devil's advocate on held-out accuracy?
5. Are there replications of Millennium Challenge 2002 and the FAA and other Zenko cases with primary documents (not summaries), to test the "leader buy-in" cause?
6. How much does grader choice (code versus model judge versus human) change which defence or scaffold variant looks better, for reasoning tasks rather than jailbreaks (StrongREJECT-style bias for reasoning critics)?
7. Do adaptive-attack results transfer to scaffold checks: does a check set regenerated against the current answer catch more wrong answers than a fixed set?
8. What is the cost, in tokens and false rejections, of mandatory challenge steps (over-refusal 0.38% in classifiers; false-reject rate in answer critics)?
9. The Data & Society 2024 and War on the Rocks citations: what does the War on the Rocks piece actually claim, and which numbers does it use?

## Gap search results (2026-12-07)

New file: evidence_d.jsonl (20 lines, d01 to d20; 16 opened, 4 not opened or second-hand: d12, d16, d19, d20). Claims.jsonl: statuses changed for K11 and K12 (now established), K22 rewritten; K01, K08, K18, K19 extended; new claims K23 to K29. Tools note: arXiv API and Semantic Scholar were rate-limited or empty; six WebSearch calls used.

Closed:
- Gap 9 (War on the Rocks and Data & Society). Opened the WOTR piece: Gerber, 8 Jan 2026, 'Who Stress-Tests U.S. War Plans?'. It cites D&S 'Red Teaming in the Public Interest' (26 interviews, 3 events; PDF dated Feb 2025) as a 2024 study. The full report text has no 'optics' wording; it talks of 'security theater' and missing feedback loops. 'For optics' is therefore a paraphrase. No numbers on uptake in either source.
- Gap 2 (self-critique in newer models; tools). Kamoi survey (to May 2024), Zhang 2025 (o1 and 4o overturn fewer correct answers than 3.5-turbo; Llama-3.1-8B 58.8% overturned), Stechly 2024, and CRITIC agree: no gain without an outside signal; tool feedback adds +5.7 to +11.4 on GSM8k. Boundary: Tsui 2026 shows reasoning models have a small or negative self-correction blind spot (non-reasoning 64.5%; 'Wait' cuts it 89.3%). Equal-token comparison with tools was not found.
- Gap 8 (cost of mandatory challenge). False-reject numbers: LLM verifier FNR 15% to 97% (Stechly), overturned correct answers (Zhang). Classifier cost anchor stays from earlier files (0.38%, 23.7%). Answer-critic cost at equal tokens for current models: not found.

Partly closed:
- Gap 5 (Millennium Challenge). Primary: Van Riper's declassified report (control cell cut Red free play; scripted end; 4 ships ruled destroyed) and, via Zenko, the JFCOM final report admitting scripting. The FAA and other Zenko cases were not re-checked from primary documents. Leader buy-in as the main cause stays contested (K18): the evidence shows a sponsor wanting a set conclusion in one exercise.
- Gap 1 (uptake). Still no controlled study of how often findings change decisions. Related measured results: Tian and Yin (users adopt correct AI answers better with multi-round deliberation but not shared errors), Wynn 2025 (persuasive wrong challenges flip correct answers), facilitation experiment (32.6% to 56.5% correct, N=414).
- Gap 3 (coverage-forced critic outside jailbreaks). CriticGPT with Force Sampling Beam Search is the nearest case (code); coverage rises with hallucinations. No quality-diversity grid for reasoning errors was found.
- Gap 4 (real versus persona dissent for LLMs). Persona devil's advocate lowered accuracy (Tian and Yin) and persona prompts cost accuracy (Ferreira 2026). A different-information challenger was not tested head to head; the hidden-profile design is the right shape.
- Gap 6 (grader choice for reasoning). JuStRank shows large judge effects in chat ranking; no reasoning-critic study with code versus model versus human graders found.
- Gap 7 (adaptive checks). CodeHacker (TNR 82.18% to 96.05% with generated adversarial tests) and Nasr 2025 support it in code and safety; no scaffold answer-check test.

Still open: controlled uptake study (1); equal-token tool critic versus free critic on current models (2); quality-diversity critic on reasoning (3); different-information challenger versus persona (4); FAA case primary documents (5); reasoning-critic grader comparison (6); scaffold-level adaptive check test (7). The authors of arXiv 2611.19652 and details of d14 effect sizes were not recorded.
