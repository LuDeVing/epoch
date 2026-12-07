# Critique: D05.09 Informal reasoning research (cross-check)

Note: the task said claims.jsonl and critique.md already existed. They did not in this folder, and no evidence_d.jsonl exists. They were written fresh from evidence_a/b/c (85 lines). Claims: 19 (K01-K19). The gap searcher continues at K20.

## Re-opened sources (this session)
1. Payandeh et al. 2023 (arXiv 2308.09853), LOGICOM. Confirmed 41% / 69% headline, and 17% vs 10% (GPT-3.5), 56% vs 37% (GPT-4) in the second analysis (Fig 8). CORRECTION: the first analysis (Fig 7) gives different rates: GPT-3.5 37% vs 29%, GPT-4 67% vs 37%. Evidence line c06 should name which analysis the numbers come from. Rates in b24/c06 are not contradictory but are two different counting methods. Also Table 1: stance changed from disagree to agree in 16.13% (GPT-3.5) and 20.25% (GPT-4) of cases.
2. Salvi et al. 2024 (arXiv 2403.14380). Confirmed N=820, +81.7% odds, CI +26.3% to +161.4%, p<.01.
3. Sharma et al. 2023 (arXiv 2310.13548). Confirmed 42% (GPT-4) to 98% (Claude 1.3) admit mistakes; 95% and 45% preference-model figures.
4. Dash et al. (arXiv 2506.20020 v2, April 2026). Confirmed 3% mean drop, up to 9%, up to 90% (GPT-3.5), about 30% (Llama). YEAR: first posted June 2025, v2 is 2026. Evidence lines carry both years (a21 2026, b19 2025); same paper. Do not count as two sources. Author lists differ between a21 and c14 (c14 omits Reymond); minor.
5. Itzhak et al. 2024 (arXiv 2308.00225). Confirmed base model belief bias 0.00 and instruction-tuned scores up to 0.55 to 0.65 (table row Belief Invalid). 
6. Stanovich & West 2008 (d=0.593, N=458), Toplak & Stanovich 2003 (N=112), Kuhn & Crowell 2011 (35% to 79%), Lampinen 2024, Poddar 2025: not re-opened. Each appears in two or more evidence lines by different agents with matching numbers (a06/b01, a19/b17, a22/b22/c01), so internally consistent, but the cross-check did not return to the page.
7. NOT re-checked: Abrami 2015 (publisher blocked fetch, returned HTML). Trouche 2016 (56%, N=237) single-agent source.

## Contradictions and tensions
- Reasoning helps vs hurts: belief bias vanishes in reasoning models (c04, c05: top models under 2 pp, 99%) but extra reasoning raised belief entrenchment (c20) and made reasoning judges less robust to fake reasoning (c15). Different tasks; unresolved.
- Persona bias (Dash) shows identity-congruent evidence reading in LLMs, while source labels barely move LLM fallacy judgments (Nahar). Likely different manipulation (induced identity vs credibility cue), not a true conflict (a29).
- Stanovich: ability does not reduce myside bias, but quality-beta in the AET does rise with ability (r=.353). Both are real: sensitivity to quality and prior-belief pull are separate.
- Neurosymbolic reconstruction: helps weak models, hurts strong ones (c11).
- Hagendorff (b28): GPT-4 CRT 96% correct vs 59% for 3.5; old "LLMs are intuitive" claims do not hold for current models.

## Weak spots
- Almost all human evidence is university or MTurk samples; Stanovich review (a01-a05) is secondary for Sa et al. 2005 and Perkins; exact N missing for several.
- Single-source status for most LLM claims; independent replication of Dash, Itzhak, Martingale is absent.
- Stanovich-2007 line a09 and CogSci a28 were seen in snippets only.
- Hahn & Oaksford 2007 Bayesian account (a27) not opened; no numbers.
- No direct test of Kuhn-style informal reasoning (causal theory plus evidence plus counterargument plus rebuttal) on LLMs was found; the LLM literature tests fallacy detection, belief bias, sycophancy and persuasion instead.
- b30/c22-c24 are snippet-only. Many 2026 items are fresh preprints; peer review unknown.

## GAPS
1. Has anyone run Kuhn's 1991 informal reasoning protocol (own theory, evidence, alternative theory, counterargument, rebuttal) on LLMs, with the original coding scheme and numbers?
2. Does an explicit decoupling instruction ("ignore which side you favour") reduce myside gaps in humans and LLMs on informal tasks? The Stanovich moderator (K03) is untested by direct manipulation.
3. Do LLMs show a natural myside gap when the SAME claim is attributed to a user's side vs the other side (flipped between-subjects Ford Explorer design), and does scale or reasoning remove it? The CogSci a28 snippet suggests reduced bias; needs full text.
4. At equal tokens, does separating producer and judge (selective-laziness fix: critique own draft as another's) beat self-critique for LLMs? Human 56% self-rejection data has no LLM analogue.
5. Does extra reasoning increase or decrease entrenchment and fallacy susceptibility at fixed token caps (resolve Martingale vs reasoning-model belief-bias gains)?
6. How well do LLM sycophancy and fallacy-pressure results (LOGICOM, FlipFlop, LoFa) hold for 2025-2026 reasoning models; which guardrail wording cuts the flip rate?
7. Do the Abrami moderators (dialogue, authentic problems, mentoring; g+ up to 0.57) have an agent analogue, i.e. multi-agent dialogue with a critic role vs a single agent at equal tokens?
8. Does Bayesian informal-fallacy theory (Hahn & Oaksford) give a usable, cheap check for "argument from ignorance" and slippery-slope items, and do LLMs match graded human ratings?
9. Can the Abrami 2015 and Trouche 2016 numbers be re-verified from full text (publisher and PDF access failed)?

## Gap search results

Evidence: evidence_d.jsonl (d01-d17). Claims K03, K05, K12, K18 updated; K20-K26 added. Web search budget ran out after 3 calls; arXiv API, Semantic Scholar and OpenAlex were rate-limited (429), so papers were opened via arxiv.org PDFs and Europe PMC.

1. Kuhn protocol on LLMs: STAYS OPEN. No study found. Nearest: BERT coding of claim, counter-claim, rebuttal in 1,643 learner essays (F1 0.743; d15). Recorded as K20.
2. Decoupling instruction: PARTLY ANSWERED, humans open. LLM side: a "critical thinking" system prompt gave M 0.072 vs 0.075 with no prompt (not significant; d05); third-person persona framing did work (up to +63.8% turns held; d02). No human direct manipulation found. K03 stays contested.
3. Natural myside gap in LLMs (flipped attribution): STAYS OPEN. The CogSci 2026 paper (d16) could not be opened (PDF blocked); only a search summary, so opened:false and K26 is single-source and unverified.
4. Producer vs judge at equal tokens: PARTLY CLOSED. Self-bias in self-judging holds in 6 of 6 models (d10, abstract only) and self-attribution raises flips +7.1 pp (d04). No LLM version of the 56% human self-rejection design found. Equal-token debate evidence in item 7.
5. Reasoning and entrenchment: CLOSED against the earlier worry. Martingale did not vary reasoning budget, and DeepSeek-R1 was the LEAST entrenched model (d05). Max reasoning also removed yielding on verifiable items (0/548, 0/648; d01), but not on opinion items. K18 downgraded to weakened. Also correct earlier line c20: it does not show reasoning raises entrenchment.
6. Sycophancy and fallacy pressure in 2025-2026 models: LARGELY CLOSED. d01 (10 configs), d02 (17 models), d03 (8 models), d04 (7 models), d14 (13 assistants). Fallacy wording is a minor factor (R2 0.009; fallacies 12.9% vs repetition 15.0%). Working wording: third-person persona, judge framing. Not yet tested: LOGICOM-style fallacy debate on reasoning models (stays open).
7. Debate with critic role at equal tokens: CLOSED as to direction, open as to roles. Most equal-token audits find no debate advantage (d06 -0.042; d07 93% of 980 settings; d08 2.1-3.4x tokens); one paper finds +1.3 to +2.7 pp (d09). No test of an assigned critic role with distinct instructions found. Human Abrami moderators have no agent analogue measured. K21 contested.
8. Bayesian fallacy theory: PARTLY OPEN. Abstract of Hahn and Oaksford 2007 confirmed (d12); numbers and any LLM graded-strength test not found. K25.
9. Re-verify Abrami 2015 and Trouche 2016: Trouche CLOSED for percentages (56% and 58% in two experiments; d11), N still unverified. Abrami STAYS OPEN (publisher blocked, API rate-limited).

Corrections and cautions: d07 (0.5% paired-test figure) and d13 (counterargument query weakest) include details from a search summary, not the page text. d14 per-model figures likewise. Several 2026 sources are single preprints.
