# Critique and cross-check: Cognitive bias in analysis (E02.07)

Evidence read: a01-a27, b01-b31, c01-c25 (83 lines). No evidence_d.jsonl existed. Claims: claims.jsonl, K01-K21.

## Re-opened sources (10 numbers)
1. Many Labs 1 (Klein 2014, PDF): CONFIRMED, and a14 vs b01 disagreement RESOLVED. a14 quotes median replication d (2.43 babies, 2.00 Everest, 1.88 Chicago, 1.18 NYC); b01 quotes weighted d (2.42, 2.23, 1.79, 1.17). Both are in the paper's table. Original d 0.93 (CI .51 to 1.33) is one aggregate for all four items. Moderation: 10 of 32 tests significant, none above partial eta-squared .022. Confirmed.
2. Wason (via Heuer PDF): 6 of 29 right first time; repeat 0 of 51. Confirmed. Wason 1960 itself still not opened.
3. Fischhoff 1975 (via Heuer): 33.8 vs 57.2 percent, 2,188 estimates, 547 subjects confirmed. CORRECTION: a05 says "roughly doubles"; 33.8 to 57.2 is about 1.7 times. The "6 sub-experiments" detail was not re-checked.
4. Tversky and Kahneman 1974: 2,250 (descending) vs 512 (ascending), true 40,320 confirmed. The 25 vs 45 medians are cited consistently by Heuer.
5. Roseler 2021 (PMC): M&E 2005 original N=76 d=0.690, replication N=165 d=-0.148; R&D 2006 no-time-pressure replication N=79 d=0.226, time pressure N=91 d=0.104 confirmed. R&D original no-pressure d=-0.28 (N 30 or 32) confirmed.
6. Jhaveri 2026 (arXiv 2604.02485): 42 to 56 percent, task success 6 to 78 percent within 45 interactions, human I:C 1.79 vs 0.24 confirmed. Note b06, b07, b08, c18, c19, c20 are all this one paper: ONE independent source.
7. Huang 2026 (arXiv 2505.15392): total anchoring Qwen2.5-0.5B 60.5, Mistral-7B 51.1, Llama-3.1-8B 34.7, GPT-4o-mini 37.0, GPT-4o 27.3, DeepSeek-R1 25.0, Qwen3-235B thinking 22.0; Anti-DP 24.7 confirmed.
8. Kapetanovic 2026 (arXiv 2608.25869): 192,000 attempted, 185,271 valid; acceptance falls 22.29 (Claude-4.5-Sonnet), 14.40 (GPT-4.1), 8.91 (Qwen2.5-7B) points; |d| up to 0.71; correction rate 21.62 to 11.26 percent confirmed. NOTE the 0.71 is a negative shift (score pulled down by a low prior); b13 says "up to 0.71", read it as magnitude.
9. Wilcox and Mandel review: 61 percent error removed by recalibration and aggregation confirmed; Lehner effect only among non-analysts and "too underpowered" confirmed.
10. Lou and Sun 2024 (arXiv 2412.06593): GPT-4 index about 0.45 vs 0.61 in the human study confirmed.

## Corrections made (to apply downstream, evidence files left untouched)
- a05: read "about 1.7 times", not "doubles".
- a14/b01: not a conflict; median vs weighted d. Cite weighted d with its 99 percent CIs.
- b13: Cohen d 0.71 is a magnitude of a negative shift.
- b06/c18 say "task success 6 to 78 percent"; b06 "average 42 to 56" refers to rule-discovery rate under interventions. Keep both.

## Contradictions between sources
- Scale: Huang 2026 says anchoring falls with scale and reasoning (60.5 to 22.0 percent); Lou and Sun 2024 says stronger OpenAI models were more consistently anchored; Kraishan 2026 finds reasoning siblings not less biased (Delta +0.031, p=.157). Different metrics and item sets. Status: contested (K11).
- Existence in GPT-3: Suri 2023 and Jones and Steinhardt 2022 find anchoring; Shaki 2023 finds none on a text-length task (2 of 4 experiments reversed). Task format likely explains it (K20).
- Lord, Ross, Lepper: original polarization vs Guess and Coppock 2020, where randomized exposure gives updating toward evidence (K07, contested).
- ACH: Zhao 2025 shows gain in LLM multi-agent MCQ; human ACH trials show none (K15). The gain may be extra tokens.
- Subliminal anchoring: original positive (d 0.69), replication negative; a single replication source.

## Weak spots
- a20 (Lieder 2018b): "30 participants" with F(1,69) does not fit; sample sizes not reconciled. Do not quote the N.
- b09/c03 Lou and Sun: small study, only OpenAI models, 62 questions.
- Kraishan 2026: only 5 items per bias, restate-anchor p=.057 (not significant); read as a lead.
- Sovrano 2026: "sensitivity" is changed answers under biased wording, not a human-style shift.
- Echterhoff 2024: anchoring metric is a distance between admission distributions; cells hard to read.
- Many LLM-bias papers are 2026 preprints, not peer reviewed; arXiv ids with 26xx numbers are as found by search this session.
- Heuer's own claims (self-insight, confirmation) rest on 1960s-70s studies with small N; several secondhand.

## Only seen in snippets or secondhand
a27 Wason 1960 (via Heuer), b30 Jacowitz and Kahneman 1995 (via Many Labs and Huang), b31 Epley and Gilovich 2006 (via Huang), c05, c06, c25 (cited by Lou and Sun). Not opened: Nisbett and Ross 1980, Klayman and Ha beyond the section read, Mellers/Tetlock forecasting-debiasing training studies (a gap).
Re-check of a22 Lord, Ross, Lepper numbers, a23, b16, b17, b21 was not done this pass.

## Coverage notes
- Only about 2 of 21 claims have independent human AND LLM confirmation (anchoring existence, ACH). Confirmation bias in LLMs rests on one paper.
- Links to parallel subfields: Analysis tools (SAT), Probability language, Sensemaking in defence and safety, Epistemic injustice and misinformation, LLMs as cognitive subjects, Sycophancy lines.

## GAPS
1. Does confirmation bias in LLMs (Jhaveri 2026) hold outside the Wason numeric task, e.g. in evidence-evaluation tasks with a prior hypothesis, and does a second independent group replicate it?
2. At equal tokens, does a cheap "estimate before seeing the anchor" or "both low and high anchor" step beat plain sampling plus median on anchored numeric questions for current frontier models?
3. Do structured techniques (ACH, key assumptions check, devil's advocate) beat plain resampling with code aggregation for an LLM at matched tokens? Zhao 2025 did not control tokens.
4. Does reasoning length change anchoring and confirmation (Huang, Kraishan and Lou-Sun disagree)? What is the effect at a fixed token cap with frontier reasoning models?
5. Do forecasting-debiasing results (Mellers/Tetlock training, GJP, calibration and extremizing) transfer to LLM agents, and which pieces survive our G4/G5 rules?
6. How large is order and primacy anchoring across turns of an agent loop (earlier tool outputs, earlier hypotheses, prior scores in judges), and does hiding authorship and prior scores remove it?
7. What is the human baseline for confirmation bias in real analysts under time pressure (Lehner N small); are there larger studies than N=50 (Mandel 2018)?
8. Is the sycophancy-as-confirmation link quantified for the user-prior-belief case at current models (Sharma 2024 is old; Arvin 2025 is small)?
9. Do hindsight and outcome bias appear in LLMs when told an outcome (a05 human numbers exist; no LLM reproduction found)?
10. Which anchoring replication details matter for LLM test design: unit system, knowledge of the quantity, item set (ML1 heterogeneity), so our test does not measure format artifacts (Shaki)?

## Gap search results (evidence_d.jsonl, d01-d19)
Search budget note: WebSearch was exhausted after one call; OpenAlex and Semantic Scholar returned 429; most sources came from arXiv and journal HTML pages opened in this pass. All d-lines are opened:true.

1. Confirmation bias beyond Wason (gap 1): MOSTLY CLOSED. DERELAB (d01, d19) is a second group and a different task: 17 of 19 cells significant, GPT-5.1 right on 3.5 percent of weakening updates. Still no study with human-style evidence evaluation text. K08 now 2 independent sources. Thinking mode: mixed (helps one Qwen3 pair, not Wason I:C).
2. Cheap pre-step vs resample plus median at equal tokens (gap 2): STAYS OPEN. Jhang multi-estimate (d03) and AnchorBench probe (d08) test pre-steps but neither matches tokens against sampling. Leads: ignore helps small models (30 to 75 percent), self-check can backfire.
3. ACH, assumptions check, devil's advocate vs resampling at matched tokens (gap 3): STAYS OPEN. Dialectic-Med (d12) uses 3 to 4 times CoT tokens, no matched arm. Human: Mandel 2018 (d13) N=50, no gain from ACH. Debate judged by humans is order- and style-sensitive (d11).
4. Reasoning length (gap 4): PARTLY CLOSED. Kraishan (d09): no decline with realized tokens, anchoring present in all models (d 1.89); Takenami (d10): reasoning helps in negotiation. Fixed-cap frontier test still not done; K11 stays contested.
5. Forecasting debiasing transfer (gap 5): PARTLY CLOSED. Aggregation transfers (d15, d16), training gains are 6 to 12 percent in people (d14). Extremizing and teaming effects were not in the sources opened (Mellers 2014 not opened); Tetlock team effects remain unverified here.
6. Order and primacy across agent turns (gap 6): PARTLY CLOSED. AnchorBench pathways (d07), DERELAB holding the first answer 43 to 48 percent (d19), debate speaking order 63 vs 41 percent in humans (d11). Hiding authorship and prior scores in judges: only Lou-Sun style stripping known from earlier passes; no direct measured test here.
7. Human analyst baseline for confirmation bias (gap 7): STAYS OPEN. No larger study than Mandel N=50 found (d13); that study tests judgment, not confirmation bias. Chang 2016 (d14) has hundreds of forecasters but they are not analysts.
8. Sycophancy as confirmation with user prior belief (gap 8): PARTLY CLOSED. Christian and Mazor 2026 (d02): GPT-4.1 d 1.18, Qwen2.5-7B extreme; 'do not be sycophantic' backfired; blinded self-copy fixed most. Only two models; frontier 2026 models not covered.
9. LLM hindsight (gap 9): CLOSED. Exists but small and setup-dependent (d04, d05, d06); new claim K22. Masking beats warning.
10. Replication details for test design (gap 10): CLOSED enough for design. d17, d18, d19, d07; new claim K27.

Corrections to earlier lines: a14 and b01 conflict remains resolved. Kraishan anchoring is significant (M=+0.163, Holm p=.037); the earlier "restate-anchor p=.057" remark is a different contrast.
Weak spots of this pass: d12 table mapping garbled; d02 and d03 numbers from PDF text, figures not seen; Chang 2016 text has internal inconsistencies (noted in d14); most new LLM items are 2026 preprints.
New claims K22 to K27; statuses changed: K08 single-source to established, K15 wording tightened, K11 evidence extended (still contested).
Links to parallel subfields: Analysis tools, Probability language, Sensemaking in defence and safety, LLMs as cognitive subjects, Testimony and peer disagreement.
