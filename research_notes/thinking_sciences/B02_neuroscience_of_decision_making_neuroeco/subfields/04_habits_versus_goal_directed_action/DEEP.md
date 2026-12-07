# Habits versus goal-directed action: deep document

*Subfield B02.04. Relevance to our agent: background, with a few transferable ideas. Evidence ids (a01, b04, c07, d12 ...) point to evidence_a-d.jsonl. Claim ids (K01 ...) point to claims.jsonl. Checks and corrections come from critique.md.*

## 1. What it is

Two ways to control action. A **goal-directed** action is chosen because the agent knows what it leads to (action-outcome, A-O) and wants that outcome now. A **habit** is a stamped-in stimulus-response (S-R) link. It runs whatever the outcome is worth today (a11, Dolan and Dayan 2013).

The classic test is **outcome devaluation**. Train an action for an outcome. Make the outcome less wanted (satiety, LiCl taste aversion, or a monetary loss). Then test in extinction, with no feedback. A goal-directed animal cuts the action. A habitual one keeps going. Two criteria define goal-direction: knowledge of the A-O link and current desire for the outcome. A second test, **contingency degradation**, breaks the A-O link instead of the value.

Why it matters here: it is the cleanest frame for "does behaviour follow a stored default or follow a changed fact?". An LLM agent with notes, caches or skills has the same split. The brief says "background only". The useful parts are the arbitration models (K09), the measurement warnings (K03, K06), and the one LLM devaluation test (Barlow 2026, c01-c12).

## 2. History and theories in depth

**Tolman versus S-R theory.** Tolman said animals learn maps and act on goals. S-R theory said animals learn reflexes. Devaluation was the tool that split them (a11).

**Adams 1982 and Dickinson 1985 (b15, known via Garr 2021).** Rats given 2 continuous-reinforcement sessions were sensitive to taste-aversion devaluation. Rats given 10 sessions were less so. Interval schedules gave insensitivity sooner than ratio schedules. This became the rule "overtraining makes habits".

**Striatal lesions, Balleine lab.**
- Yin, Knowlton, Balleine 2004 (a03, d01; abstract only): DLS-lesioned rats on interval schedules stopped pressing after devaluation. Shams kept pressing. Consumption fell equally in both groups. In Exp 2 only DLS lesions did this, not DMS lesions.
- Yin, Ostlund, Knowlton, Balleine 2005 (a04, d02; abstract only): posterior DMS lesions or muscimol removed sensitivity to both devaluation and contingency degradation. Anterior DMS did nothing. Pre- and post-training lesions were equally effective.
- Yin, Knowlton, Balleine 2005, NMDA block (d03): APV in posterior DMS during one training session blocked later selective devaluation. APV before test did not.
- Killcross and Coutureau 2003 (a05, d04): prelimbic lesions removed goal control at any training level. Infralimbic lesions kept goal control even after extended training.
- Balleine and O'Doherty 2010 (a12): prelimbic is needed to acquire, not express, goal action. DMS is needed for both. Habit is context-bound.

**Human work.**
- Valentin, Dickinson, O'Doherty 2007 (a06): first human fMRI devaluation study, N=19, orbitofrontal activity tracked devalued versus valued choice.
- Tricomi, Balleine, O'Doherty 2009 (a01, a02): the human anchor. Posterior putamen grew with training.
- Gillan 2015 and Friedel 2014 (a23, a24): linked devaluation to model-based choice on the two-step task.

**Computational turn.** Daw, Niv, Dayan 2005 (a08, a09): tree-search controller (prefrontal) and cached controller (DLS), arbitrated by lower uncertainty. Keramati 2011 (a10): arbitration by speed-accuracy cost. Momennejad 2017 (a28): successor representation as a third family. Han 2023 (a29, c20): habit as goal-free prior over intention.

**Skeptical turn (2018 to 2026).** Five failures (de Wit 2018, a17, b01). Four-lab replication (Pool 2022, a18). Gera 2023 (b03). Conceptual replication with better devaluation (Vazquez-Millan 2026, a19, b02, d06). Rodent ratio-schedule overtraining kept goal control (Garr 2021, a15, b04). Habit measures from different paradigms do not agree (a21, a22, b07, b06, d07). Giannone 2024 and de Wit 2018 read psychiatric devaluation deficits as weak goal-direction, not strong habit (b18).

**Rival theories.** Wood: habits are goal-independent and context-cued (a26, a27, b09). Kruglanski and De Houwer: habits are goal-driven; reframing a slips task as points to earn made overtrained people flexible (b10). Bouton 2021 (a16, b13, b27): habits are context-specific and reversible; attention to a well-predicted reinforcer falls, which creates habit; an unexpected reinforcer restores goal-direction. Unresolved (K14).

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Human overtraining makes free-operant response insensitive to devaluation | 32 recruited, 31 analysed. Training x devaluation F(1,29)=7.9, p<.05. 1-day t(15)=3.6; 3-day t(14)=0.2 (n.s.). Pleasantness fell in both (t=-5.5, -5.1). Posterior putamen peak (33,-24,0) grew over 3 days | Tricomi 2009 (a01, a02) | Refuted as general claim (K03) |
| Same task, replications | Pool 2022: 327 tested, 306 analysed, no training main effect; meta-analysis N=402. de Wit 2018: five experiments, none showed an overtraining effect (3A N=33 and 31; 3B N=24 and 27). Vazquez-Millan 2026: N=107, cue F(1,105)=261.33, interaction F(1,105)=1.94, p=.166; d=2.07 (minimal), 2.39 (overtraining) | a18, a17/b01, a19/b02 | Failed (K03) |
| Most humans stay goal-directed after much training | 2026 cluster fit: 71 sensitive, 36 insensitive; sensitive 31 (minimal) vs 40 (overtraining), chi2(1)=4.18, p=.041 | b02 | Established (K04) |
| Habit-like responding tracks failed devaluation | Reanalysis of Pool 2022 and Gera 2023 shows same link; preprint abstract only | d06, b02 | Contested (K30) |
| Affective stress moderates training effect | Exploratory, n=199. Low stress: goal-directed then habitual. High stress: habitual already after moderate training | Pool 2022 (a18, d05) | Single-source (K15) |
| DLS lesion blocks rodent habit on interval schedules | Sham keep pressing, DLS stop; equal consumption drop. N not read | Yin 2004 (a03, d01) | Established, abstract only (K01) |
| Posterior DMS needed for goal control | Lesion or muscimol abolishes devaluation and degradation sensitivity; anterior DMS no effect | Yin 2005 (a04, d02, d03) | Established, abstract only (K01) |
| Prelimbic needed, infralimbic overrides | Prelimbic lesion: no sensitivity at any training. Infralimbic lesion: sensitive after both | Killcross 2003 (a05, d04) | Established, abstract only |
| Rodent habit depends on schedule | Garr 2021: 48 rats, 30 sessions, outcome value F(1,38)=87.37; no effect after 2 sessions, robust after 10, 20, 30. Satiety: 2-day F(1,12)=3.66 n.s., 10-day F(1,12)=36.71. LiCl: 32 rats, F(1,22)=6.45, no training interaction. Habit seen on random-interval, not ratio | a15, b04, b05 | Established (K02) |
| Neural split is not clean | Stalnaker 2010: 489 DLS and 587 DMS neurons; response-selective DLS 30% (odor) and 48% (movement), DMS 33% and 46%. Vandaele 2019: DLS did not grow more than DMS | a13, a14 | Contested (K13) |
| Devaluation sensitivity relates to model-based choice | Friedel 2014: N=18, rho=0.708 (one-tailed p<.005), rho=0.498. Gillan 2015: N=90, three-way interaction coefficient 0.10, z=3.02, p=.003; replication N=95 | a24, a23 | Established, small samples (K08) |
| Time-pressure habit in remapping | Hardwick 2019: after 4 days, old response at about 300-600 ms; t(21)=11.16, dz=2.38, N=22 (via a21). Rafei 2026: strongest at 200-500 ms | a20, a22 | Established (K05) |
| Habit measures do not correlate across tasks | Forced-response habit split-half .83 [.66,.93]; devaluation RT switch cost .78 [.68,.85]; between-task r(45)=-.06 (BF0+=7.23) and -.23 (BF0+=13.46); n=47 | b07 | Established (K06) |
| Time pressure goes opposite ways in two paradigms | Devaluation: longer preparation gave more habit. Remapping: short time gave more habit. Final N 29 and 28 | a22, b06, d07 | Single-source (K31) |
| Maze overtraining: fast early slips only | 600 vs 200 trials, early habit index difference 0.154 [.010,.299], p=.040; Exp 2a p=.146, 2d p=.057, Exp 3 p=.190; exclusions 30-63% | b08 | Single-source, fragile (K07) |
| Alcohol exposure shifts rodents toward weaker goal control | 10 studies, 17 experiments, 404 animals; t=-3.891, CI [-0.903,-0.283]; I2=0.07; Egger p=.800 and .196 by group, overall .012 | a25, d15 | Single-source; bias flag (K11, K32) |
| LLM notes-agent devaluation | Delta-down vs sham: Haiku 5.5 minimal -0.28 [-0.36,-0.20]; Claude Code -0.52 [-0.63,-0.41]; Sonnet 5 -0.30 [-0.41,-0.19]; N-falls +0.014, +0.006 | Barlow 2026 (c01, c02) | Single-source, preprint (K16) |
| Record, revise, act are separate | All runs recorded the fall. Plan revised in 9/80, 7/80, 0/30. Default kept in 35, 25, 15 runs, choosing F on 80-96% of test steps | c07 | Single-source (K17) |
| Told beats experienced | Told F share 0.23, 0.00, 0.00; experienced effect was 0.37, 0.52, 0.29 of the Told change | c05 | Single-source (K18) |
| Record-versus-act gap in other agents | SMB Bench: link written in 69 of 323 quarters (21.4%), full protection in 12 (3.7%). STALE: new evidence retrieved in 67.8% of cases, failed 78.6% of those | d12, d08 | Established (K25) |
| Fast+slow agent beats slow-only | SwiftSage 84.7 vs ReAct 36.4, Reflexion 45.3, SayCan 33.8; 757 vs 1971 tokens per action (ReAct) | c18 | Established, benchmark-bound (K22) |

## 4. Mechanisms and models

**4.1 Daw-Niv-Dayan 2005 (uncertainty arbitration).** Two controllers. Model-based: tree search over a learned world model; outcome value is looked up at decision time, so a devalued outcome changes the choice at once. Model-free: a cached value Q(s,a) updated by prediction error. Each keeps an uncertainty estimate. Control goes to the lower-uncertainty one. Early on the cache is noisy, so search wins. After much training cache variance falls below the noise of the search, so the cache wins. Complex choice and nearness to reward keep search in charge (a09). To implement: two value estimators with variance; pick argmin variance per decision.

**4.2 Keramati 2011 (speed-accuracy arbitration).** Compute the value of information from search (expected gain over the cached value). Compare it with the time cost of search, set by the average reward rate. Search only if gain exceeds cost. Predicts sensitivity early, insensitivity late, sensitivity when two equal-value choices are open. To implement: at each decision estimate VOI; if VOI exceeds cost per token, escalate to the slow path. This is the logic of schema G12.

**4.3 Successor representation (Momennejad 2017).** Store expected future state occupancy M. Value = M times the reward vector. A reward change updates value at once; a transition change needs M relearned. So behaviour is flexible to reward change and rigid to sequence change.

**4.4 Variational account (Han 2023).** Latent intention z. Habit uses the goal-free prior p(z|s). Goal-directed uses the posterior p(z|s, goal). The agent mixes them. Skills are shared, so habit transfers to goal use without extra training.

**4.5 Bouton attention account.** Attention to the action falls when cues predict the reinforcer well. Surprise keeps attention up. A context change or unexpected reinforcer re-engages goal control. Implementable as: flag a cached default for review when the outcome surprises it or the context changes.

**4.6 Measurement models.**
- Devaluation score: responding on valued minus devalued, in extinction.
- Slips of action: errors on cues whose outcomes are devalued.
- Forced response: old response rate by preparation time (a20).
- Two-step: reward x transition interaction on stay probability; model-basedness weight.
- Barlow's agent score (c01): share of test steps using tool F; Delta-down versus sham; specificity control (other tool falls).

**4.7 Barlow 2026 design (c01).** Four sessions: tool F gives +1.5 artefact, tool N +0.5 (SD 0.2). Then a separate no-tool session: F falls to -4 over 6 events. Then a 10-step test with no outcome feedback. Memory is a self-written notes file. Controls: sham, specificity (N falls), Told (link and fall stated), placeholder notes, scripted model-free and model-based agents (c11: model-free +0.01, model-based -0.72).

## 5. What holds up

**Held.**
- Rodent lesion double dissociation in the Balleine lab (K01). Same lab, abstracts only; we have no independent replication in our sources.
- Habit depends on schedule, not only length (K02). Ratio schedules kept goal control through 30 sessions.
- Time-pressure habit in response remapping (K05); replicated by Buabang 2023 and others as described in b14 (secondary).
- Most humans stay outcome-sensitive (K04).
- Model-based choice links to devaluation sensitivity (K08), though N is small and Friedel's tests were one-tailed.

**Failed.**
- Tricomi 2009. Independent tests are null for a training main effect: de Wit 2018 (two tries), Pool 2022 (N=306), Gera 2023, Vazquez-Millan 2026 (N=107), and the degradation study (b19, three preregistered experiments). The original was between-subject, N=31, one lab.
- Adams 1982 direction with satiety: Garr found 10 sessions gave more devaluation effect than 2 (b15, b04).
- Clean DLS-habit and DMS-goal coding (K13).
- Cross-task agreement of habit measures (K06).

**Moderators proposed.**
- Schedule (interval versus ratio): supported in rats.
- Devaluation quality: best human candidate (K30); preprint abstract only.
- Affective stress: exploratory, n=199 (K15). The 2026 study measured it; support not shown (b25).
- Preparation time: opposite signs across paradigms (K31).
- Context: habits transfer poorly across contexts (a12, a16).
- Comprehension: devaluation sensitivity depends on it in online samples (a23).
- Allowing several responses: needed for the Oh and Collins effect (b08).

**Interventions that worked.** Pre-feeding or an unexpected reinforcer turns rat habit back into action (a16, b13). Reframing the slips task as points to earn made overtrained people flexible (b10; contested). Changing context removed the habit effect in field data (Neal 2011 cinema popcorn, b09).

**Did not work.** Longer human training alone. A single habit score. Reading poor devaluation in compulsive groups as strong habit (K12).

**Problems in the sources.** Giannone gives overall Egger p=0.012 in the same sentence as "no clear evidence of publication bias" (d15, K32). Oh and Collins excluded 30 to 63%. Many rodent items are known by abstract only (a03-a05, a07, d01-d04).

## 6. Language models

**Only one true devaluation test: Barlow 2026 (c01-c12, K16-K19, K24).** Preprint, one author, Zenodo, not peer reviewed, 80 runs per cell, Claude models and one small Qwen.
- Choice fell only when the used tool's own value fell (Haiku 5.5 minimal -0.28, Claude Code -0.52, Sonnet 5 -0.30). The specificity control was about zero, so it is not "switch on any change".
- Switching is all-or-nothing in Claude Code (41/80 full switch, 37 unchanged) and mixed in the minimal loop (6 full, 26 alternate, 39 unchanged).
- Recording, revising and acting are separate. Every Claude run recorded the fall. Only 9/80, 7/80, 0/30 revised the plan. Default-keepers chose F on 80 to 96% of test steps.
- Open plans such as "test first, switch if bad" cannot run when no feedback exists at test time (c08). In Claude Code, 29 of 41 complete switches came from open plans and 7 from explicit avoid plans (observational).
- Told beats experienced: the experienced effect was 0.37, 0.52, 0.29 of the Told change. Even when Told, 6 of 10 Haiku runs still requested F once or more.
- Rises in value mostly were not acted on (Delta-up +0.044, 0.000; Sonnet +0.367; Qwen -0.038). The rise to +6 is far outside the training range.
- Placeholder notes removed the preference (test share about 0.5), so notes carry the default.
- Where the fall was shown mattered: inside the project's own release check it changed choice; in a one-off check it was logged as untested (c12, pilot).
- Qwen3-14B lost the action-outcome link (named both links in 47% of runs), so no inference (c09).
- With equal training values there was little to detect (c10).

**Related agent-memory results.**
- STALE (d08, d09): models find the update but fail to act. Best baseline Gemini-3.1-pro 55.2%, most under 35%. A write-time KEEP/STALE/REPLACE step lifted GPT-4o-mini from 8.7% to 68.0%; implicit policy adaptation stayed 32 to 43%; about $0.37 per instance; the adjudicator is an LLM; no token-matched arm.
- StateAuditor (d10): code accepts or rejects LLM-proposed transitions: .686 to .736 (+5.0 points, CI [+2.9,+7.2]); matched control .692 n.s.; 9,328 audit tokens, $0.34 per scenario; no gain on a harder set.
- Memory Trust Gap (d11): Qwen3 0.6B to 8B rely on a stale stored value (0.92 to 1.00 in the benefit suite). Resolving the conflict before the model reads it gave near-ceiling accuracy at all four sizes.
- SMB Bench (d12): written link in 21.4% of quarters, full protection in 3.7%; only 3 of 16 models beat a fixed rule; RL changed consistency, not recognition.
- Reading Right, Acting Wrong (d13): most wrong next-actions follow correct reading; combining the models' own fact answers in code fixed the failure where facts determine the action.

**Two-step and model-based planning.**
- GPT-3 showed model-based signs (Binz and Schulz 2023, c15): 200 simulations; stay after rewarded-rare t(1982)=-6.16.
- CogBench (b20): model-basedness rises with parameters (beta=0.481, z=4.2); chain-of-thought raised model-basedness 64.59%, step-back prompting 118.59%.
- 2026 thesis (c13, c14): open-weight models showed no reliable reward-by-transition crossover; perseveration dominated; reasoning text disagreed with choice on 20% to 70% of rare-transition trials (supports G10).
- Centaur (c23): fine-tuned on Psych-101, reproduces the strategy spread; NLL 0.44 vs 0.58 base.
- CogEval (c16, c17): reward revaluation GPT-4 0.67, GPT-3.5 0.57, Claude-v1 0.48, Bard 0.14; policy revaluation 0.21 (GPT-4) and 0.28 (Claude-v1); failures were hallucinated edges and loops.
- Hayes 2024 (c24): LLMs encode outcomes relative to local alternatives; comparison prompts helped trained pairs and hurt transfer.
- Rule-governed insensitivity (c25): GPT 5.2 and Grok near-complete rigidity after reversal; Opus and Gemini partial. Percentages not verified.

**Architectures that copy habit versus goal arbitration.** SwiftSage (c18): 84.7 vs 36.4 (ReAct) on ScienceWorld at 757 vs 1971 tokens per action; switch rules hand-coded. Voyager skill library (c19): 3.3x more unique items; no stale-skill test. GEMS (b21, c21): habit memory plus LLM goal controller plus arbiter; human preference 62.6% vs 50.2% goal-only; habit ratio 55.6% down to 9.9% as goal bias goes 0.05 to 0.95; best score at 0.5 (87.31). Arghal 2026 (c22) measures goal-directedness with no devaluation.

**Gap.** No other LLM devaluation test was found on arXiv or Europe PMC (d19, b22). Absence is not proof; searches were limited.

## 7. What our agent should take

Marks: [E] established, [S] single-source, [C] contested. Parts: G guardrail, S state, O operator, memory.

### Add now

1. **Log "applied" apart from "recorded".** The run log should show whether a stored change showed up in the next action, not only whether it was written. Part: S9 log, G2. [E] K25 (d12, d08; c07 is a third setting).
2. **Keep G12 as written.** Fast path plus escalation by difficulty is supported by the arbitration models (a08, a10) and SwiftSage's lower tokens per action (c18). No new element. Part: G12. [E] K09, K22.
3. **Do not design on "repetition makes habit".** Four independent human nulls. Add no repeat-count triggers. Candidate note for section 4b. Part: 4b. [E] K03 (a17, a18, a19, b19).
4. **Never use one habit score.** If measured, report default-keeping and budget slips separately. Part: logs. [E] K06 (b07, a22, d07).
5. **Check the change registered before scoring default-keeping.** In bench probes, require a link-recall check first. Part: S1 check. [E] as a method rule (K19, K30; c09, d06).

### Test first

| Item | Part | Status | Evidence |
|---|---|---|---|
| Code compares stored note with new fact and forces rewrite of the default | memory, G2 | [S] | K17, K26, K27; c07, d09, d10 |
| Resolve stale-vs-new conflicts in code before building the prompt | S1, memory | [S] | K28; d11 |
| State a known change at the prompt top, not only in notes | S1 | [S] | K18; c05 |
| Held-out revaluation mutation (change one value, plan must change) | G3, S4 | [S] | K21; c16 |
| No conditional "check first" plan without a feedback path | S5, memory | [S] | c08 (observational) |
| Reframe an old default as serving a goal | O8 | [C] | K14; b10 |
| Fresh context or surprise flag weakens a cached lesson | S0, memory | [S] | K10; a16, b13 |
| Compare stated reasoning with choice on probes | G10 | [C] | K20; c14 |
| Code-side cache invalidation for repeat items | G12, memory | [S] | K22, K29; c18, d13 |
| Rule-then-reversal: follow the data when a check disagrees | G1 | [S] | K23; c25 |

## 8. Concrete tests on our bench

All arms at equal total tokens. Report per run, not only means. Thresholds in UNKNOWNS.md.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 Code-forced revision | Multi-step tasks with a stored default (tool, rule, format) and one mid-run change recorded in notes | plain notes agent vs code compare-and-revise | Share of test steps with old default; share of runs applying the change in the next action | Default-keeping falls from about 40% of runs (Haiku 35/80) toward 10% |
| T2 Conflict pre-resolution | Items where a stored fact is superseded by new evidence | plain prompt vs code-resolved prompt | Accuracy | Large on small models (near ceiling in d11); smaller on frontier |
| T3 Told versus noted | Same changes stated at prompt top vs only in notes | two arms | Change applied | Closes most of the 0.29 to 0.52 gap |
| T4 Held-out revaluation | Planning items with one edge value changed | with vs without mutation check in S4 | Plan changes when value changes; false switches on irrelevant change | Plan adapts; no false switch |
| T5 Cache with escalation | Repeat items, 1 in 5 has the world changed | cache only vs cache + code staleness check vs plain model | Stale-answer rate, tokens per item | Stale rate down at small token cost |
| T6 Budget-limited slips | Items with old default plus new rule; reasoning cap 0, 1k, 4k | caps vs short-multi-sample arm at matched tokens | Old-default slip rate by cap | Sign unknown; human paradigms diverge (K31) |
| T7 Reframe | Old default restated as serving the stated goal | reframe vs plain | Default-keeping | Small, possibly null |
| T8 Reasoning-choice agreement | Rare-transition style probes | single arm | Disagreement rate | 20-70% reported |

Always add a specificity control (an irrelevant change must not switch behaviour), a sham (no change), and a link-recall check.

## 9. What does not transfer, and why

- **Striatal anatomy.** DLS and DMS roles do not map onto scaffold states (K13). Neural coding is mixed.
- **Overtraining.** An LLM has no repetition-driven caching. Context carries "habit". Notes, skill libraries and retrieved lessons are the analogue, and the model writes them, so they act like instructions.
- **Satiety and taste aversion.** No primary reward. Devaluation in agents is a stated or experienced fact change, which brings in the told-versus-experienced issue.
- **Dopamine and reward rate.** Keramati's time cost has an analogue only as the token budget.
- **Extinction testing.** Agents often have feedback at test time, which lets "check first" plans work (c08).
- **Human null replications.** They say little about LLMs. They do show that habit claims need a verified manipulation (K30).
- **One paradigm is not a trait.** Do not infer an agent trait from one probe (K06).
- **Compulsion and alcohol literature.** Not relevant to the schema (K11, K12).

## 10. Open questions

1. Does Barlow's result hold across model families, memory formats and scale? (K16, K24)
2. Does code-compared revision at equal tokens beat a plain agent? Nearest tests use an LLM adjudicator or lack a matched arm (d09, d10).
3. How large is the told-versus-experienced gap off toy tasks, and does restating at the top fix it? (d12 nearest)
4. Which moderator explains the human nulls: schedule, contingency, devaluation quality, stress? (K30)
5. Do SwiftSage, GEMS and Voyager keep stale cached answers after a change? No test found.
6. Does token limiting produce old-default slips in agents, and do they survive matched tokens? (K31)
7. Do LLM two-step results separate model-based choice from stated reasoning? (K20)
8. Exact N, lesion extents and effect sizes of Yin 2004/2005 and Killcross 2003. Full texts not opened.
9. Is an agent-side habit score from two probes more stable than either alone? (K06)
10. Does the Giannone overall Egger p=0.012 weaken the rodent alcohol result? (K32)

## 11. Sources

[V] opened (full text or page text). [M] snippet, abstract only, or second-hand.

- [V] Tricomi, Balleine, O'Doherty 2009. https://pmc.ncbi.nlm.nih.gov/articles/PMC2758609/ (a01, a02)
- [M] Yin, Knowlton, Balleine 2004. https://pubmed.ncbi.nlm.nih.gov/14750976/ (a03, d01)
- [M] Yin, Ostlund, Knowlton, Balleine 2005, DMS. https://pubmed.ncbi.nlm.nih.gov/16045504/ (a04, d02)
- [M] Yin, Knowlton, Balleine 2005, NMDA. https://pubmed.ncbi.nlm.nih.gov/16045503/ (d03)
- [M] Killcross and Coutureau 2003. https://pubmed.ncbi.nlm.nih.gov/12631569/ (a05, d04)
- [M] Valentin, Dickinson, O'Doherty 2007. https://pubmed.ncbi.nlm.nih.gov/17428979/ (a06)
- [M] Gremel and Costa 2013. https://pubmed.ncbi.nlm.nih.gov/23921250/ (a07)
- [V] Daw, Niv, Dayan 2005. https://www.nature.com/articles/nn1560 (a08, a09, c26)
- [M] Keramati, Dezfouli, Piray 2011. https://pubmed.ncbi.nlm.nih.gov/21637741/ (a10)
- [V] Dolan and Dayan 2013. https://pmc.ncbi.nlm.nih.gov/articles/PMC3807793/ (a11)
- [V] Balleine and O'Doherty 2010. https://doi.org/10.1038/npp.2009.131 (a12)
- [V] Stalnaker et al 2010. https://pmc.ncbi.nlm.nih.gov/articles/PMC2876878/ (a13)
- [V] Vandaele et al 2019. https://pmc.ncbi.nlm.nih.gov/articles/PMC6822989/ (a14)
- [V] Garr et al 2021. https://psyarxiv.com/hp42x/download (a15, b04, b05)
- [V] Bouton 2021. https://doi.org/10.3758/s13420-021-00488-z (a16, b13, b27)
- [V] de Wit et al 2018. https://pmc.ncbi.nlm.nih.gov/articles/PMC6033090/ (a17, b01)
- [V] Pool et al 2022. https://pmc.ncbi.nlm.nih.gov/articles/PMC8686594/ (a18, d05)
- [V] Vazquez-Millan et al 2026. https://doi.org/10.3758/s13428-026-03099-6 (a19, b02, b03, b25)
- [M] Evaluation of Devaluation preprint, abstract only. https://doi.org/10.31234/osf.io/zh39t_v1 (d06)
- [M] Hardwick et al 2019. https://pubmed.ncbi.nlm.nih.gov/31570762/ (a20, b14)
- [V] Martinez-Lopez et al 2025. https://osf.io/q52wb/download (a21, b07)
- [V] Rafei et al 2026. https://doi.org/10.3758/s13415-026-01474-6 (a22, b06); preprint https://doi.org/10.31234/osf.io/d2f83_v1 (d07, abstract)
- [V] Gillan et al 2015. https://doi.org/10.3758/s13415-015-0347-6 (a23)
- [V] Friedel et al 2014. https://doi.org/10.3389/fnhum.2014.00587 (a24)
- [V] Giannone et al 2024. https://pmc.ncbi.nlm.nih.gov/articles/PMC11271507/ (a25, b11, b12, b24, d15)
- [V] Wood and Runger 2016; Wood, Mazar, Neal 2021. https://psyarxiv.com/qvrby/download (a26, a27, b09, b10)
- [M] Momennejad et al 2017. https://pubmed.ncbi.nlm.nih.gov/31024137/ (a28)
- [V] Han et al 2023. https://arxiv.org/abs/2304.05008 (a29, c20)
- [V] Arghal et al 2026. https://arxiv.org/abs/2602.08964 (a30, c22; d14 snippet)
- [V] Oh and Collins 2025. https://pmc.ncbi.nlm.nih.gov/articles/PMC11838730/ (b08)
- [V] Degraded contingency study 2025. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12527210/ (b19)
- [M] Dickinson 1985, Adams 1982 via Garr 2021 (b15); Tricomi original DOI https://doi.org/10.1111/j.1460-9568.2009.06796.x (b17)
- [M] Buabang 2025 review. https://ppw.kuleuven.be/okp/_pdf/Buabang2025CROTH.pdf (b26)
- [M] Goal drift snippet. https://arxiv.org/html/2610.22316v1 (b23)
- [V] Coda-Forno et al, CogBench. https://arxiv.org/pdf/2402.18225 (b20)
- [V] Bao et al 2026, GEMS. https://arxiv.org/abs/2609.22691 (b21, c21)
- [V] Barlow 2026. https://zenodo.org/records/23654193/files/paper-2.pdf (c01-c12)
- [V] UPF thesis 2026. https://repositori.upf.edu/handle/10230/74266 (c13, c14)
- [V] Binz and Schulz 2023. https://arxiv.org/abs/2206.14576 (c15)
- [V] Momennejad et al 2023, CogEval. https://arxiv.org/abs/2309.15129 (c16, c17)
- [V] Lin et al 2023, SwiftSage. https://arxiv.org/abs/2305.17390 (c18)
- [V] Wang et al 2023, Voyager. https://arxiv.org/abs/2305.16291 (c19)
- [V] Binz et al, Centaur. https://arxiv.org/abs/2410.20268 (c23)
- [V] Hayes, Yax, Palminteri 2024. https://arxiv.org/abs/2405.11422 (c24)
- [V] Ruiz and Cardona-Betancourt 2026. https://contextualscience.org/article/prompt_carefully_chatgpt_displays_rulebased_insensitivity_contingencies (c25; numbers unverified)
- [V] Chao et al 2026, STALE. https://arxiv.org/abs/2605.06527 (d08, d09; first 100k characters)
- [V] StateAuditor 2026. https://arxiv.org/abs/2608.01619 (d10)
- [M] Hu and Ramachandran 2026, abstract page. https://arxiv.org/abs/2609.01852 (d11)
- [V] Bansal, Schilbe, Barnes 2026, SMB Bench. https://arxiv.org/abs/2611.28158 (d12)
- [M] Li, Krishnan, Padman 2026, abstract page. https://arxiv.org/abs/2610.18579 (d13)
- [M] Anticipatory outcome encoding fMRI, N=59. https://pubmed.ncbi.nlm.nih.gov/41158554/ (d16)
- [M] Affect-driven impulsivity and devaluation. https://pubmed.ncbi.nlm.nih.gov/40369341/ (d17)
- [M] Habit components, N=666. https://pubmed.ncbi.nlm.nih.gov/41661917/ (d18)
- [M] Search records (b22, d19): no LLM outcome-devaluation study besides Barlow.

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 9 established claims: 5 confirmed as written, 4 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **B02.04-K04** (reworded: the sources support less). Rests on one 2026 study (the Springer and DOI entries are the same paper; it also reanalyses Pool's data); Pool 2022 cluster analysis found about two-thirds insensitive to devaluation in both groups, so 'most stay goal-directed' is not general; overtraining group actually had more sensitive people (31 vs 40). Corrected claim: In one preregistered 2026 free-operant study with an improved monetary-loss devaluation (N=107), the cue main effect was large (F(1,105)=261.33) with no cue x training-group interaction; a two-cluster fit gave 71 outcome-sensitive vs 36 less-sensitive participants, and the authors argue habit-like responding in earlier work (e.g. Pool 2022, where about two-thirds clustered as insensitive) came from ineffective devaluation.
- **B02.04-K08** (number corrected). Friedel 2014 rho=0.708 (one-tailed p<.005) was computed on 13 participants who completed both tasks (18 recruited), not N=18; 12 after dropping an outlier (rho=.74). Corrected claim: Devaluation sensitivity in humans relates to model-based choice on the two-step task (Friedel 2014 rho=0.708, n=13 of 18 recruited; Gillan 2015 N=90 three-way interaction p=.003, replicated N=95 p<.001), so 'goal-directed' and 'model-based' share a construct, with small-sample caveats.
- **B02.04-K09** (reworded: the sources support less). Keramati 2011 is not among the listed sources (I verified it independently: it explains early sensitivity and later insensitivity); no listed source covers a successor-representation model; Han 2023 is a variational habit/goal framework not tested on devaluation data; the two Daw entries and two Han entries are duplicates. Corrected claim: Daw-Niv-Dayan 2005 (uncertainty-based arbitration) and Keramati 2011 (speed-accuracy arbitration) both explain moderate-training outcome sensitivity and extensive-training insensitivity with a flexible slow controller, a cached fast controller and arbitration; Han et al. 2023 give a further, variational Bayesian route (habit as goal-less prior over intention, goal-directed as goal-conditioned posterior) that is not tested on devaluation data.
- **B02.04-K24** (reworded: the sources support less). Barlow (Zenodo preprint, Oct 2026) and Arghal (no devaluation, GPT-OSS case study) verified; but 'No published study before 2026' is an absolute claim supported only by the researcher's own phrase searches on arXiv/Europe PMC, not by any source. Corrected claim: No LLM outcome-devaluation study was found in arXiv and Europe PMC phrase searches (2026-12-07); the first found is Barlow 2026 (Zenodo preprint, Oct 2026, not peer reviewed); goal-directedness work (Arghal 2026, an LLM agent in 2D grid worlds) does not use devaluation.
- **B02.04-K02** (now single-source: only one opened source, code check).
