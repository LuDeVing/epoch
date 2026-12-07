# Critique: Intertemporal and social choice (A03.10)

## Numbers re-checked against the source text (this session)
Confirmed by re-opening the PDF text:
- Zhu et al. (2405.19313): Arithmetic-GPT ecological R2 70.8 / 65.5 / 67.8 / 95.5%; hyperbolic 53.4% (gershman20) and 36.1% (agrawal23). Correct.
- Guo (2305.05516): mean offers 28.552, 30.940, 38.826, 40.278; overall rejection 0.050, 0.178, 0.006, 0.044. Correct.
- Xie et al. (2412.12362): human PD cooperation 45.12%; Gemini 1.5 Pro 60.00%; Llama 405B, Claude 3.5 Sonnet, Mistral Large 2 at 100%. Correct. (GPT-4o 94% not re-found in the lines checked.)
- Ross et al. (2408.02784): M=56 (fairness, risk) and M=217 (waiting game) confirmed in figure captions; GPT-4 interventions use N=10, others N=100.
- Piatti et al. (2404.16698): best survival below 54%; universalisation +4 months, +29 units, +24%; no communication +22% overuse (all p<0.001). Correct.
- Mazyaki et al. (2509.09704): maximum gap 0.33 (0.95 minus 0.62); only DeepSeek-reasoner and Grok-3 mini near it. Correct.
- Mroz and Shenk (2608.03892): 36.3% / 54.7% / 80.4% at -128 / 0 / +128. Correct. Probe accuracy range: table shows 96.0 to 99.0% explicit, 77.0 to 83.5% implicit. Correct.
- Rios-Sialer et al. (2606.05194): Kirby k 0.0025/0.0041/0.0016/0.0025 (Qwen), 0.0016 Gemini and Claude, human 0.013; probe 99.2% at layer 26. Correct.

Corrections and clarifications:
1. Guo: the 36.6% (after an offer decrease) versus 3.6% (after an increase) figures in a04/a12 come from a table whose row labels are mangled in text extraction. The rows read 0.036 (increase) and 0.366 (decrease) for the selfish-fair pair, so the ordering is plausible but the table labels were not verified directly. Treat as likely correct.
2. a05 says arithmetic-GPT "better than hyperbolic" and b10 gives 64.0 to 67.8% for gershman20. The ecological value is 67.8%; 64.0% is the uniform-data variant. Not an error, but quote the variant.
3. The three entries a03 / b12 / c06 (Ross), a05 / b10 / c24 (Zhu), a09 / c02 / c03 (Rios-Sialer), b20 / c05 (Babu), a15 / b21 / c13 (Araujo) are duplicates of the same paper, not independent sources. Claims count papers, not rows.
4. Evidence c01 and a08 say "GPT-4o sometimes moved the wrong way". Left as recorded; not re-verified beyond the 0.33 maximum.

## Contradictions between sources
- Discounting steepness of LLMs: Ross (steeper than humans, hyperbolic fit on a waiting game, delays 1 month to 50 years) versus Rios-Sialer (3 to 8 times shallower on Kirby, delays of days to months). The instruments, delay ranges and models differ, so no single "LLM discount rate" exists. Status contested (K04).
- Rationality: Chen et al. find GPT more GARP-consistent than humans; Ross and Rios-Sialer find unstable, inconsistent choices. Likely explained by task format (budget allocation versus discrete choice; Chen's own discrete variant lowered rationality). Contested (K16).
- Human present bias for money: null results (Andersen, Andreoni-Sprenger, Augenblick) versus beta 0.65 (Cheung et al.). Arbitrage against outside rates is the proposed reconcile.
- Persona effects: Horton and Guo show personas steer outcomes in the expected direction; Ma shows human personas do not make LLMs human-like. Both can hold: direction yes, distribution no.

## Weak spots
- Almost all LLM studies are single-run, small-N prompts on varying model versions; effect sizes are rarely reported with confidence intervals.
- Several 2026 sources (Rios-Sialer, Mroz, Babu, Manakina, Cook, He, Araujo) are preprints with ids that could not be cross-checked against a second index; one-paper claims are marked single-source.
- Mechanistic results (Mroz, Rios-Sialer) cover small open Qwen3 models only; no transfer to API models.
- No source tests whether delay or fairness reasoning improves a thinking scaffold at equal tokens. The subfield does not transfer to the schema directly; its value is as warnings (G3, G4, G10) about measuring "preferences" with prompts.

## Seen only in snippets or not opened
a04-b09 related: Amlung 2019 (b04), Imai 2021 (b05), Enke-Graeber-Oprea 2023 (b09), Engel 2011 (a24/b18), Fehr-Schmidt 1999 (a19/c26), Bolton-Ockenfels 2000 (a20), Frederick et al. 2002 (a21/c27, image scan, no text), Thaler 1981 (a22, numbers from memory), Guth 1982 (a23), Hagendorff/Chen (b23), Malberg 2024 (c28), Binz Centaur 2025 (c29). Numbers about these are secondhand.

## GAPS
1. Does any intervention (tool calculator, code-checked present value, short vs long reasoning) make an LLM's intertemporal choices stable across option order and wording at equal tokens? (Zhu and Rios-Sialer suggest arithmetic and position effects dominate.)
2. Is there a reliable instrument for LLM discount rate that gives the same ranking across Kirby, waiting-game and job-search framings on one model?
3. Do reasoning models (o-series, Claude thinking, DeepSeek-R1) behave differently from non-reasoning models in dictator, ultimatum and delay tasks, with matched token budgets?
4. What are the original Fehr-Schmidt (1999) calibration numbers and the Bolton-Ockenfels contrast? (Not opened; needed for a fair benchmark.)
5. Does Enke-Graeber-Oprea's complexity account of hyperbolic discounting replicate, and does it predict LLM discounting?
6. Does universalisation or social chain-of-thought (Piatti, Akata) improve agent cooperation in multi-step tasks at equal tokens, and does it survive different seeds?
7. How large is the gap between stated reasoning and behaviour in fairness tasks (Araujo and Uhlig) across models? This bears directly on guardrail G10.
8. Do activation-steering time-horizon directions (Mroz, Rios-Sialer) exist in non-Qwen model families?
9. Are there any failed replications of LLM-as-simulated-subject results (Horton, Aher) with newer models or different seeds?
10. What do multi-session or long-horizon agents do when asked to trade effort now against payoff later (planning, not questionnaires)?

## Gap search results
Closed or mostly closed:
- Gap 3 (reasoning vs non-reasoning): Li and Shirado (d01, d02) test five model pairs in six games; reasoning mode lowers cooperation in all five families (punishment mixed). Kitadai (d03) adds old GPT-4 CoT data. Still open: no token-matched comparison (thinking budgets are not equal), so claim K21 says so. Recorded as K21 (established, with that caveat).
- Gap 4 (Fehr-Schmidt, Bolton-Ockenfels): contrast and model-form caveats opened (d04, d05, d06). The exact calibration table (alpha 0/0.5/1 at 30%, 4 at 10%; beta 0/0.25/0.6) could not be opened; d13 holds it as unverified secondhand text. Partly closed.
- Gap 5 (Enke-Graeber-Oprea): opened the published JEEA paper (d07); no third-party replication found; the LLM prediction is untested. K14 upgraded to established for humans only.
- Gap 9 (replication failures of LLM-as-subject): d10 and d11 show over-replication and extraction sensitivity. K22.
- Gap 8 (non-Qwen): d09 finds a horizon direction in Gemma2, Llama-3.1 and Pythia, but no delay-choice steering outside Qwen. Partly closed.
- Gap 7 (reasoning vs behaviour): d12 shows judges fail to audit belief consistency; no cross-model size of the gap. Mostly open (K24 single-source).

Still open:
- Gap 1 (interventions that stabilise choices at equal tokens): no study found; d08 and d15 do not test a calculator.
- Gap 2 (a single reliable instrument): d08 adds a third instrument that does not agree with the others (K23 contested).
- Gap 6 (universalisation/social CoT across seeds): nothing new found.
- Gap 10 (long-horizon effort versus payoff): only d15, a 19-step wait-or-take task on one small model; no planning study found.

Limits of this pass: arXiv API and Semantic Scholar rate-limited searches, OpenAlex budget ran out, 4 of 6 web searches used. d13, d14 and d16 were not opened (opened:false).
