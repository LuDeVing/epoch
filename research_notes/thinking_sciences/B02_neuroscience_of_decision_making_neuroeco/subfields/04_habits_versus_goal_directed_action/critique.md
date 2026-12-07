# B02.04 Habits versus goal-directed action: cross-check and critique

Cross-checker pass. Evidence files read: evidence_a (30 lines), evidence_b (27), evidence_c (26). No evidence_d.jsonl existed. Claims written: B02.04-K01 to K24 (gap searcher continues at K25).

## Re-opened numbers (10)

1. Tricomi 2009 (a01). Confirmed from full text: F(1,29)=7.9, P<0.05; 1-day t(15)=3.6; 3-day t(14)=0.2; extinction group difference t(29)=2.3. Correction: 32 recruited, but one 3-day subject was excluded as an outlier, so 31 analysed (F df fits 31). Pleasantness t=-5.5 and -5.1 confirmed.
2. Pool 2022 (a18). Confirmed: 327 tested, 17 preregistered exclusions, 3 technical, 1 extreme value = 306 primary; 199 in the stress analysis; meta-analysis N=402. The abstract says no statistical evidence for a main effect of training.
3. Friedel 2014 (a24). Confirmed: rho=0.708 (p<0.005, one-tailed) and rho=0.498 (p<0.05, one-tailed). Weak spot: both tests are one-tailed, and the outlier-removed check ran on 12 participants (not 17), which the paper does not explain.
4. Gillan 2015 (a23). Confirmed: 90 on Mechanical Turk, three-way interaction coefficient 0.10, z=3.02, p=.003; reward x transition p=.020.
5. Giannone 2024 (b11, a25). Confirmed: 17 experiments, 404 animals, t=-3.891, CI [-0.903,-0.283], I2=0.07, Egger p=.800 and .196. Correction: the paper also gives an overall Egger p=0.012 in the same sentence that says "no clear evidence of publication bias". b11 and a25 must not claim a clean bias test.
6. Garr 2021 (b04). Confirmed in local text: F(1,38)=87.37 and F(1,12)=36.71.
7. Yin, Knowlton, Balleine 2004 (a03). Opened the PubMed abstract this session: matches the finding (DLS lesions refrain from pressing after devaluation; consumption drop equal in both groups; Exp 2 specific to DLS, not DMS). Marked opened false in a03; the abstract, not the full text, was read. Exact N still unchecked.
8. Vazquez-Millan 2026 (a19, b02). Confirmed: N=107 (55 minimal, 52 overtraining), cue F(1,105)=261.33, interaction F(1,105)=1.94, p=.166. Correction to a19: d=2.07 is the minimal-training devaluation effect; overtraining was d=2.39 (larger), which is the opposite of the habit prediction.
9. Barlow 2026 (c01, c02, c03, c07). Confirmed from the Zenodo PDF: -0.28 [-0.36,-0.20]; -0.52 [-0.63,-0.41]; 41 of 80 switched fully and 37 unchanged in Claude Code; plan revised in 9 of 80, 7 of 80, 0 of 30; default kept in 35, 25, 15 runs.
10. SwiftSage (c18). Confirmed: 84.7 vs 33.8, 36.4, 45.3; 757.07 vs 1855.84, 1971.03, 2983.46 tokens per action.

## Contradictions between sources

- Tricomi 2009 (overtraining makes humans habitual) against de Wit 2018, Pool 2022, Gera 2023, Vazquez-Millan 2026, the degradation study (b19): all four independent tests are null for a training main effect. Tricomi's design was between-subject, N=31, one lab.
- Rodent interval-schedule habit (Adams, Dickinson, Yin) against Garr 2021: ratio schedules keep goal-directed control through 30 sessions. The two agree only if schedule is the moderator, not training length.
- Yin 2004/2005 dissociation against Stalnaker 2010 and Vandaele 2019: neural coding is mixed, and DLS did not grow as predicted.
- Wood (habit is goal-independent) against Kruglanski / De Houwer (habit is goal-driven).
- LLM two-step: Binz and Schulz 2023 find model-based signs in GPT-3; the 2026 thesis finds no reliable crossover in open-weight models. CogBench shows a size effect, so the disagreement may be model size or prompt format.
- Vazquez-Millan b25 listed stress moderators but the evidence line does not say whether Pool's stress finding held (open).

## Weak spots

- Human habit work rests on one paradigm (Tricomi free-operant). Time-pressure paradigms have good within-task reliability but low cross-task agreement (a21/b07/a22/b06), so "habit" is not one construct.
- Rodent foundations (a03, a04, a05, a07, b15, b16) are known from abstracts or reviews, not full texts; exact N, means and lesion sizes are missing. b16 and b17 are second-hand.
- The whole LLM devaluation result (K15 to K19) is one author, one Zenodo preprint, not peer reviewed, 80 runs per cell, with Haiku 5.5, Sonnet 5 and a small Qwen. Nothing has been independently replicated.
- No LLM paper tests devaluation on a standard task; K24 is a search-gap claim and only five web searches were used in the evidence passes.
- Several evidence lines record only title or snippet: a28 (Momennejad 2017 abstract only), b22, b23, b26 (snippets). Do not cite their numbers.
- Giannone meta-analysis pools rat and mouse alcohol studies with 10 studies; overall Egger p=0.012 (see above).
- Evidence items b01 and a17 are the same paper (de Wit 2018), and b02/a19, b04/a15, b11/a25, c01 to c12 are repeated rows of one source; independent source counts in claims already collapse these.

## Seen only in snippets or abstracts

a03 (abstract opened this session), a04, a05, a07, a10, a20 (via later papers), b15, b16, b17, b22, b23, b26, a28.

## GAPS

1. Does any LLM study run a true outcome-devaluation test (learn an action-outcome link, then devalue the outcome, then test without feedback) other than Barlow 2026, and does Barlow's result hold for other model families and for memory formats other than a notes file?
2. Does a scaffold step that forces revision of a stored default after any recorded change (code compares notes with the new value) cut default-keeping, at equal tokens, relative to the plain agent? Barlow found recording, revising and acting separate.
3. How large is the told-versus-experienced gap in agents on non-toy tasks, and does restating a known change at the prompt top remove most of it (Barlow: experienced effect 0.29 to 0.52 of the told change)?
4. Which moderator explains the human null replications (schedule type, contingency strength, devaluation method, individual stress), and does the 2026 data support Pool's exploratory stress moderation (n=199)?
5. Do fast-and-slow agent designs (SwiftSage, GEMS, Voyager skills) keep stale cached answers when the world changes, and what does an escalation or cache-invalidation rule cost in tokens?
6. Do the human time-pressure habit paradigms (Hardwick forced-response, aliens task) have an agent analogue, i.e. does limiting reasoning tokens produce old-default slips that long reasoning removes, and does the effect survive matched tokens?
7. Do LLM two-step results (Binz and Schulz, CogBench, the 2026 thesis) separate model-based choice from stated reasoning, and does a model's written reason match its choice on rare-transition trials (20 to 70% disagreement in the thesis)?
8. What are the exact N, effect sizes and lesion extents in Yin 2004/2005 and Killcross and Coutureau 2003 (full texts not opened), and did later rodent studies replicate the DLS and DMS dissociation with ratio and interval schedules in the same lab?
9. Can habit and goal-directed measures from different paradigms be linked at all (cross-task correlation near zero in the 2025 study), and is an agent-side habit score from two probes more stable than either alone?
10. Is the Giannone overall Egger result (p=0.012) a real publication-bias signal that weakens the rodent alcohol finding, and has it been replicated in humans beyond the small AUD set?

## Gap search results

Evidence in evidence_d.jsonl (d01 to d19). Claims K25 to K32 added; K01, K06, K11, K13, K15, K17, K24 gained evidence ids. Tools: PubMed E-utilities, Europe PMC, PMC full text, arXiv pages. The web search budget ran out after three queries, and OpenAlex and Semantic Scholar were rate limited.

1. Other LLM devaluation tests: stays open. Phrase searches on arXiv found none; Arghal 2026 does not use devaluation (d14, d19). Barlow remains the only one and unreplicated across model families and memory formats. Absence is not proof.
2. Forced revision of stored default by code: partly closed. Nearest tests are STALE write-time adjudication (8.7% to 68.0%, but the step is an LLM, no token-matched arm; d09), StateAuditor (+5.0 points, 9,328 tokens; d10) and Memory Trust Gap pre-resolution (near ceiling; d11). Nobody ran code-compares-notes versus plain at equal tokens.
3. Told versus experienced gap on non-toy tasks: partly closed. SMB Bench gives the record-versus-act gap (21.4% vs 3.7%) on a 90-day simulator (d12). Restating a known change at the prompt top was not tested; the nearest is pre-resolution (d11).
4. Moderator of human nulls: partly closed. Devaluation quality is the best-supported candidate (d06, preprint abstract only). Stress moderation stays exploratory (d05); no 2026 test found.
5. Fast-slow designs and stale cached answers: partly closed. Stale-memory work shows the failure (d08, d11, d13); no paper tests SwiftSage, GEMS or Voyager for it, and no escalation-rule token cost found.
6. Agent analogue of time-pressure habit: open. Only the human result that paradigms diverge (d07); no LLM study with matched tokens found. MedEinst is a fixation analogue without a token manipulation (d19).
7. LLM two-step versus stated reasoning: open. No new source found beyond the 2026 thesis and CogBench already recorded.
8. Yin 2004/2005 and Killcross 2003 exact numbers: partly closed. Abstracts read (d01 to d04); full texts paywalled, so N, means and lesion extents still unknown. Same-lab replication within papers only (Exp 2 of d02, d03).
9. Cross-task habit score: open. More evidence habit is not one construct (d07, d17, d18); no agent-side two-probe score found.
10. Giannone Egger p=0.012: open. Confirmed in full text (d15) and unexplained; funnel plots in supplement not opened.
