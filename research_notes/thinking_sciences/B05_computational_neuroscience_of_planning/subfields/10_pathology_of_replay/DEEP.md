# Pathology of replay: deep document

*Subfield B05.10. Focus: rumination and craving as dysfunction of prioritised memory access. Key work: Mattar and Daw 2018 [V]. Evidence ids (a01-a25, b01-b26, c01-c27, d01-d16) and claim ids (B05.10-K01 to K22) refer to files in this folder. Written 2026-12-07 from evidence_a-d.jsonl, claims.jsonl and critique.md. No new searching was done.*

**Headline.** The pathology link is one sentence in a theory paper. No study measures rumination or craving against a gain x need replay model, in people or in language models. What exists is (1) a good, human-tested theory of healthy replay priority, (2) small, indirect human links between compulsivity, worry or anxiety and planning or replay, and (3) a large LLM literature on the machine analogues: useless extra thinking, useless self-revision, and stored errors that spread. The third part is the useful part for our agent. The first part gives one design idea (rank what to revisit by gain x need) that nobody has tested in an LLM.

---

## 1. What it is

**The theory.** Mattar and Daw (2018) say that memory replay is planning done offline. An agent has many possible "backups" (one Bellman update: revise the value of an action using the value of what follows). It cannot do all of them, so it picks the most useful one first. The utility of a backup is **gain x need** (a01).

- **Gain**: how much the agent's policy would improve if it did this backup. It is asymmetric. News that changes the choice has high gain. News that does not change the choice has zero or negative gain (a02).
- **Need**: the expected discounted number of future visits to the state, starting now. It favours the state the agent is in and states it will reach soon (a03).
- The two terms explain two replay types. Need explains forward replay before a run. Gain explains reverse replay after a reward (a03).

**The pathology claim.** The abstract and one Discussion paragraph say that wrong selection of which memory to access may underlie craving, obsession, rumination and hallucination (a05, c01). There is no simulated disorder, no fitted data and no test. The critique file calls this the weakest spot: the whole subfield rests on one sentence.

**What "pathology of replay" could mean, as a mechanism list.** These are readings of the sentence, not findings:

1. Gain term too high for negative or drug-linked items, so they win the queue again and again.
2. Need term stuck on a past or imagined state, so replay keeps visiting it.
3. Gain term not falling as the task is learned. In the healthy model, gain falls with learning and replay falls with it (a04). If it did not fall, replay would never stop.
4. Priority fixed by one outsized error. Agrawal et al. 2022 argue that a trauma with a large negative prediction error gets sampled repeatedly and more often than neutral events, which fits reliving and rumination (c02). Argument only, no fitted data.

**Why it matters here.** Our agent is a language-model scaffold, not a brain. We use the topic for two things. First, the machine analogue of the fault: loops that revisit settled or useless material (extra reasoning rounds, self-revision with no outside signal, error-laden memory reuse). Second, the machine analogue of the cure: a priority rule for what to revisit, with coverage and stopping guards. The brief says "not relevant" for the agent. The evidence supports a narrow reading of that: the clinical link does not transfer, but the engineering side does.

---

## 2. History and theories in depth

**2.1 Prioritised sweeping (1993).** Moore and Atkeson and Peng and Williams proposed updating states in order of the size of their prediction error, mostly backward. Mattar and Daw add need (focus on states likely to be visited) and only fire when the update changes behaviour. They argue the data favour gain x need over error size alone: asymmetric effects of positive and negative errors (Ambrose 2016) and forward search from the current position (a06). The model was not fitted to the rodent data; the match is qualitative.

**2.2 Replay in rodents.** Foster and Wilson 2006 found reverse replay of the just-run path at the reward end of a linear track (a19, not opened). Ambrose et al. 2016 found reverse replay rises with larger reward and falls with smaller reward, while forward replay is similar across changes (a20, not opened). Mattar and Daw reproduce this: reward x4 in half the episodes gives more reverse events; reward 0 gives fewer; forward counts stay about equal (a02). Wu et al. 2017 found replay toward a shock zone without entering it, matched by the model: a shock gives positive gain only if there is a better alternative (a07, a21).

**2.3 Theories of the clinical side, before 2018.**

- Redish 2004: drugs give a non-compensable dopamine prediction error, so values of drug-related states keep rising and are never corrected. Mattar and Daw update this by asking which memories get replayed (a22, not opened; background recall only).
- Gillan and Robbins 2014: OCD and goal-directed deficits, habit and compulsion. Mattar and Daw cite "omitting deliberation could underlie habits and compulsion" as the earlier idea they extend with branch selection (a23, not opened).
- Dayan and Huys 2008: a model of affectively charged chains of thought. Serotonin prunes chains heading to negative outcomes. Low serotonin (tryptophan depletion) means negative chains are not cut, giving large negative errors and an average low mood (a10). The link to rumination is interpretive.
- Huys et al. 2012: people prune decision trees at a large loss, even when it costs reward (a08, a09). See section 3.

**2.4 After 2018.**

- Liu et al. 2021 tested Mattar and Daw directly in humans with MEG (a17).
- Nour et al. 2021 and 2023 gave the first clinical replay data, in schizophrenia, and found less replay, not more (a14, a15).
- Agrawal et al. 2022 extended the theory with opportunity cost and a trauma argument (c02).
- A 2020 iScience note on "computational psychiatry for computers" speculated that samples drawn from a model to train model-free learners could link to rumination (c03, snippet only, page returned 403).
- Yu et al. 2025 measured replay across trait anxiety in a general sample and found less reward replay at higher anxiety (d07, d08).
- Kern et al. 2026 showed the standard human replay method has low power (d10).
- A 2026 review says it is unknown whether faulty memory reactivation drives persistent rumination or top-down control does (d15).

**2.5 The competing frame: planning is costly and allocated by pay-off.** A second line says deficits in planning in psychiatric samples may be rational effort allocation, or may cost nothing. Kool et al. 2016: in the standard Daw two-step task, more model-based control earns almost no extra reward, so "deficits" there cost nothing (b03). Otto et al. 2013: planning is the first thing lost under working-memory load (b11). This frame suggests that over- or under-planning is a cost-benefit call, not only a queue fault.

**2.6 The LLM side.** Three separate lines developed from 2023 on, none linked to Mattar and Daw: (a) self-correction without feedback fails (c06); (b) reasoning models overthink and underthink (b17, b23); (c) agent memory spreads errors (c10, d03). Prioritised replay in LLM training exists (c14, c15, c16), but with ad hoc priorities (success rate, loss), not need x gain (c18).

---

## 3. Core findings with exact numbers

Status key: **E** established (two or more independent sources, or replicated), **S** single source, **C** contested or weak. Evidence ids in brackets.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Replay utility = gain x need; simulated forward replay before runs, reverse after reward | Linear track and open field simulations; need must be positive for either pattern (Fig S2); reward x4 gives more reverse events, reward 0 fewer, forward about equal | Mattar and Daw 2018 [a01-a04] | E (theory); rodent match qualitative only |
| Gain is asymmetric; negative news with no better option has zero gain | Shock zone: backup after shock, not before, only if an alternative exists | Mattar and Daw 2018 [a02, a07] | E |
| Human test: backward replay is prioritised by utility | 29 subjects, MEG. 160 ms backward: high vs low utility t(28)=3.30, p=0.003. 30 ms forward: t(28)=-0.34, p=0.74. Need alone or gain alone: no effect (Fig S7) | Liu et al. 2021 [a17] | E (one lab; healthy only; manuscript version read) |
| Pathology claim: wrong memory selection underlies craving, obsession, rumination | No numbers. One Discussion paragraph; no simulated disorder | Mattar and Daw 2018 [a05, c01] | C: untested |
| No test of rumination or craving as replay dysfunction found | No source measures replay or intrusions with a gain x need model in people high on rumination or craving. Europe PMC queries: 8 records each, none matching | Search notes [a25, b26, d16] | E (the absence, in a limited search) |
| Trauma-like large negative error gets replayed repeatedly (theory) | Argument only | Agrawal et al. 2022 [c02] | C |
| Schizophrenia: less rest replay of inferred structure, not more | 28 patients (13 unmedicated), 27 controls enrolled; sequenceness analysis n=27 per group. Controls forward sequenceness at 40-60 ms, PFWE<0.001; patients none. Group x session p<0.01. Sequence learning efficiency median -0.13 vs 0.00, Z=2.81 | Nour et al. 2021 [a14, d11] | S: no independent replication found |
| Replay-DMN coupling reduced in schizophrenia | 28 patients, 29 controls; group difference t(52)=3.93, P=0.018; coupling predicts memory maintenance rho(52)=0.31, P=0.02 | Nour et al. 2023 [a15] | S (same dataset family as 2021) |
| Higher trait anxiety goes with LESS reward backward replay | EEG, 80 recruited, 68 analysed. Backward replay of rewarded sequence 50-80 ms, peak 60 ms: t(67)=3.20, p=0.002, d=0.39. Change vs STAI trait anxiety r(66)=-0.27, p=0.029 | Yu et al. 2025 [d07] | S |
| Neutral-sequence replay ("possible rumination") vs trait anxiety | r(66)=0.24, p=0.051, 95% CI [-0.0006, 0.45]; post hoc. Reward replay vs depression scale r(66)=-0.29, p=0.015; vs anxiety scale r=-0.22 (p=0.071); worry scale r=-0.22 (p=0.066) | Yu et al. 2025 [d08] | C (borderline, post hoc) |
| Aversive planning: later-chosen goal reactivated; after outcome unchosen goals reactivated regardless of valence | 28 participants, MEG. Hippocampal theta predicted by reactivation: left t(27)=3.01, P=0.01; right t(27)=2.71, P=0.02 | Wise et al. 2021 [a13] | S |
| Compulsivity and intrusive-thought dimension goes with reduced model-based planning | Exp 1 N=548: OCD beta -0.040, p=0.049; depression p=0.439; anxiety p=0.778. Exp 2 N=1,413: eating disorders -0.037 p<0.001; impulsivity -0.034 p=0.007; OCD -0.026 p=0.020; alcohol -0.025 p=0.029. Factor 2 vs Factor 1 beta -0.062 p=0.001 | Gillan et al. 2016 [a11, a12] | E |
| The same effect in the largest test is tiny | N=7,565 over nine datasets. CIT vs planning f2=-0.014 (top factor in main comparison); ninth-best factor f2=-0.011, ahead of 99.88% of factors. Factor-weight correlations 0.94-0.95 and 0.84-0.96 (patients starting iCBT, N=862). CIT goes with overconfidence (f2 0.038); anxious-depression with underconfidence (-0.030) | Fox et al. 2026 [b06, b07] | E (effect small). Two candidate-count figures in b06 were not found in the text; do not quote |
| Social anxiety goes with more upward counterfactual updating | N=743 (412 + 331) from 966 completers. LSAS effect 0.029 (SE 0.008), t=3.61, p<0.001; Exp 1 t=2.59, Exp 2 t=2.507. Not beta (p=0.228) or phi (p=0.675). Loading correlations with Gillan factors R=.94, .91, .91 | Hunter et al. 2022 [b01, b02] | S (replicated inside the paper) |
| Humans prune trees after large losses, even at a cost | N=46 in 3 groups (15, 16, 15). Full look-ahead predicted 77% of choices; pruning models fit better by BIC. Specific pruning after loss correlates with Beck Depression Inventory (94% below clinical cutoff); no link to neuroticism | Huys et al. 2012 [a08, a09] | E for the effect family (with Sharp 2022); this sample healthy only |
| Perseveration on punishment-linked goals | N=192 of 248. 160 trials, goal switched on 41.8%. Simulated model-based agent earned about 40% more than goal perseveration. Model-based control weaker for punishment: difference 0.41 [0.20, 0.62]. Worry link: raw p=0.16; with covariates beta=3.14 (SE 1.38) p=0.04; Bonferroni p=0.08 | Sharp et al. 2022 [b13, b14] | C for the worry link |
| Model-based control tracks pay-off | N=406 (381 kept). Median w 0.27 (Daw task) vs 0.48 (novel); z=3.31, p<0.001. w vs reward r=0.55 (novel) vs 0.10 (Daw, p=0.15). Reward gain from w=0 to 1: +0.42% (Daw) vs +215% (novel). Five factors raised the trade-off about 230-fold | Kool et al. 2016 [b03-b05] | E |
| Load removes planning | Exp 1 N=25 analysed of 43: reward x transition -0.23 (SE .09, p=.011) at Lag-2 only; Lag-0 0.06 (p=.478), Lag-1 -0.07 (p=.383). Planning costs time: Lag-2 vs Lag-1 RT beta=2.05, p<.05 | Otto et al. 2013 [b11, b12] | E |
| Habit-like value leak survives instructions | Exp 1 N=504: lambda .94 (story), .87 (abstract); location repeat after reward 47-48% vs 43-44% after none. Exp 2 N=158 over 3 days: lambda .89, .88, .83 (no improvement). Exp 3 N=195: repeat 61% vs 47%. Working memory predicts suppression: slope 0.25 [0.16, 0.34] N=453; 0.38 [0.24, 0.52] N=135 | Ben-Artzi et al. 2026 [b08-b10] | S (reanalysis of N=50 data shows the same leak) |
| Mixed model-free and model-based control in people | N=17, 201 trials; median weighting 61% model-free, 39% model-based; hybrid model exceedance probability 92%; reward effect in 14 of 17, interaction in 10 of 17 | Daw et al. 2011 [b15, b16] | E (founding result) |
| Human replay detection (TDLM) is low power | Over 1 replay event/s (above 60/min) needed for significance; 80% power only above 50/min at N=60; a behaviour correlation could not be induced strongly | Kern et al. 2026 [d10] | S |
| LLM: reasoning models over-process easy items | o1-like models used 1,953% more tokens than conventional models on easy items. "2+3": 901 tokens, 13 solutions, first correct answer at token 39 (outcome efficiency 4.3%, process 35.8%). Over 92% of correct cases: first solution already right. MATH500 levels 1-2: 3.7 rounds (QwQ), 4.6 (R1) | Chen et al. 2024 [b17, b18, c07, c23] | E |
| Shortening costs little on easy tasks | QwQ + SimPO first-correct-solution: ASDIV tokens 741.8 to 381.6 (-48.6%), acc 96.9 to 96.8; GSM8K 772.8 to 416.6, acc 94.8 to 96.0; MATH500 2,407.9 to 1,330.7 (-44.7%), acc 93.0 to 92.8; GPQA -35.4%, acc 59.6 to 59.1; AIME24 -45.6%, acc 46.7 to 43.3 | Chen et al. 2024 [b19] | E |
| 2025-26 models: most of a correct trace is removable | 4 models, GSM8K 60 + MATH-500 150 problems, 3 samples: 2,520 traces, 1,880 correct. Redundancy 61-93% over 8 conditions; median critical prefix one step in 6 of 8. Still 46-85% at MATH level 5. External judge gives only 31-60% | Zhai et al. 2026 [d01] | S (math only), consistent with Chen |
| Long context removes post-answer checking | Reasoning traces cut by up to 74%; first candidate answer moves only -12.4% (long input), -5.5% (multi-turn); post-answer part cut by -36.1% | Rodionov et al. 2026 [d02] | S |
| Wrong answers are longer and switch more | Incorrect responses: 225% more tokens, 418% more thought switches; over 70% contain at least one correct thought | Wang et al. 2025 [b23] | E |
| A switch penalty helps without training | AIME24 pass@1: QwQ 38.3 to 44.1; R1-Distill-Qwen 61.4 to 64.1; DeepSeek-R1 73.8 to 74.8. GPQA Diamond QwQ 57.6 to 59.1; MATH500-Hard 83.1 to 83.7. QwQ self-consistency of 4: 43.7% to 51.4% | Wang et al. 2025 [b24, b25] | S |
| Overthinking in agents predicts failure | SWE-bench Verified, about 4,018 trajectories in the abstract (3,908 in Results). Regression slope -7.894 (R2 0.892) for reasoning models; -15.938 (R2 0.839, p=0.010) for non-reasoning | Cuadron et al. 2025 [b20] | S (one benchmark) |
| Selecting the lower-overthinking run | o1 high effort 29.1% ($1,400); low effort 21.0% ($400); two low runs, pick lower score 27.3% ($800, 43% cheaper); three runs 30.3% | Cuadron et al. 2025 [b21] | S (o1 only) |
| Native function calling reduces overthinking | o1 high: resolve rate 29.1% to 47.7%; overthinking score 2.43 to 1.05 | Cuadron et al. 2025 [b22] | S |
| Intrinsic self-correction hurts | GPT-3.5 GSM8K 75.9 / 75.1 / 74.7; CommonSenseQA 75.8 / 38.1 / 41.8. GPT-4 GSM8K 95.5 / 91.5 / 89.0; CSQA 82.0 / 79.5 / 80.0. GPT-4-Turbo GSM8K 91.5 / 88.0 / 90.0 (standard / after round 1 / after round 2) | Huang et al. 2024 [c06, c24] | E |
| Self-correction with oracle labels helps | GPT-4 GSM8K 95.5 to 97.5 with oracle | Huang et al. 2024 [c06] | E |
| Self-reflection and forced debate stall | Self-Reflect bias 29.0, diversity 19.3; multi-agent debate bias 24.8, diversity 49.7 (Table 4). Forcing 5 rounds raises bias and lowers diversity; adaptive stop best | Liang et al. 2024 [c08, c25] | S |
| Reflection with real feedback helps | Reflexion: AlfWorld +22% over 12 trials; HotPotQA +20%; HumanEval pass@1 91% vs 80% (GPT-4); ReAct alone stuck at 22% hallucination with no recovery; memory capped at last 3 reflections | Shinn et al. 2023 [c09, c26] | E |
| Replay buffer plus reflection on web tasks | WebArena 812 tasks, GPT-4o: R2D2 27.3% vs ReAct 13.1%, LATS 22.5%, BrowserGym 23.5%. Positive-only variant 20.5% (-6.8). Navigation errors cut about 50% | Huang et al. 2025 [c17] | S |
| Stored errors spread | Success, fixed vs add-all vs strict-selective: RegAgent 67.53 / 55.48 / 70.95; EHRAgent 16.75 / 13.05 / 38.50; AgentDriver 40.11 / 32.32 / 51.00; CIC-IoT 71.50 / 59.90 / 85.40 | Xiong et al. 2025 [c10] | E (second lab: d03) |
| Deleting harmful records is nearly free | EHRAgent 38.67 vs 38.59 with memory 1,012 vs 302 (about 70% smaller); AgentDriver 51.00 vs 50.94, memory 1,178 vs 467; CIC-IoT 85.4 vs 80.8, memory 904 vs 310 | Xiong et al. 2025 [c11] | E |
| Stored abstractions lose to raw trajectories | Mean held-out success over 9 settings (3 backbones x 3 tasks, 3 seeds): anti-persistence 59.9%, trajectory memory 53.5%, joint 49.3%, abstraction 49.0%, Reflexion about 52 | Wang et al. 2026 [d03] | E (with d14) |
| Mild recency decay beats none and fast decay | Qwen3-Coder-Next, 3 seeds. lambda 0.998: ALFWorld 96.0%, WebShop 54.0%. 0.990: 87.3% / 44.7%. 0.980: 90.0% / 48.7%. lambda 1 (no decay): 88.7% / 48.7% | Wang et al. 2026 [d04] | S |
| Read-time curation beats write-time lessons | +16.2 ALFWorld, +16.3 WebShop, +3.9 tau2-bench over the strongest baseline; Qwen3-8B: ALFWorld 61.2, WebShop 32.8 vs 16.5 | Zhou et al. 2026 [d14] | S (agrees with d03) |
| Agents follow which score belongs to which action | 48 tasks. Final utility: aligned 0.618; value reassigned 0.359; pair transport 0.617; consistent renaming 0.619 | Xu et al. 2026 [d06] | S |
| Replay of verified successes in RL helps | RLEP, Qwen2.5-Math-7B: AIME-2024 38.2 to 39.9; AIME-2025 19.8 to 22.3; AMC-2023 77.0 to 82.2 | Zhang et al. 2025 [c14] | S |
| Difficulty-targeted selection cuts cost | Time cut 23-62% at equal performance, 6 model-dataset pairs | Sun et al. 2025 [c15] | S |
| p(1-p) priority with a uniform floor | Priority peaks at 0.25 at p=0.5; 12.5% uniform draws; periodic retests; over 60% of problems solved or unsolvable for Qwen2.5-7B | Fatemi 2026 [c16, c22] | S |
| Classic PER on Atari | Median normalised score 48% to 106%; better in 41 of 49 games; uniform replay can win in some settings | Schaul 2015 via Fatemi [c21, c16] | E (as relayed; original not opened) |
| Extra reasoning effort buys nothing on routine agent tasks | 840 runs, 14 routine tasks: forbidden tool used 0 times at both effort levels; 43-44% fewer output tokens and 20% less time at low effort | Xu and Wu 2026 [d12] | S |
| Adaptive per-turn budgets | Up to 35% tokens and 30% latency saved on multi-turn math; up to 20% tokens, 15% latency on tool-use and terminal tasks, accuracy kept | Jali et al. 2026 [d13] | S (abstract read) |

---

## 4. Mechanisms and models

Each model is written so an engineer could implement it.

### 4.1 Mattar and Daw prioritised memory access

State: a set of stored transitions (s, a, r, s') and a table Q(s, a). Loop at every pause (before a run, after a reward):

1. For every stored (s, a): compute the backup target using the current Q of the next state.
2. **Gain(s, a)** = expected improvement in the policy value at s if Q(s, a) is replaced by that target. Compute it as the difference in expected return under the new policy vs the old policy at s. With a softmax policy, a change that does not alter action probabilities much has gain near zero.
3. **Need(s)** = expected discounted number of times the agent will be in s from now: the row of the successor representation of the current state, (I - gamma * T)^-1.
4. **EVB(s, a)** = Gain x Need. Pick the maximum, do the backup, repeat until EVB falls below a threshold (replay budget) or the budget is out.

Predicted behaviour: forward sequences begin at the agent (high need), reverse sequences begin at the reward (high gain at the last step). Gain falls as values converge, so replay falls with experience. Need must be positive for either pattern (a03, a04).

### 4.2 The "pathology" variants, as parameter faults (hypotheses, none tested)

- **Fault A (stuck gain).** The gain for a class of states is not reduced after the backup, because the update is blocked (e.g. a non-compensable error as in Redish 2004, a22). The queue head never changes: replay of that item repeats. Implementation: make the post-backup gain term for a tagged state a constant.
- **Fault B (inflated need).** Need is computed from a discount that is too long, or from a state that is not in the agent's future. The queue keeps favouring a past or imagined state.
- **Fault C (outsized-error priority).** Priority is set by error size alone (prioritised sweeping): one large negative error outranks everything (c02). The gain x need rule defends against this because an update that would not change the choice has zero gain (a02, a06).
- **Fault D (no stopping rule).** Replay does not end when gain falls under the threshold.

These are design sketches. No source fits any of them to rumination or craving data (K02).

### 4.3 Model-based vs model-free arbitration (the planning-deficit side)

Hybrid agent: choice value = w x Q_MB + (1 - w) x Q_MF, with w fitted per person (Daw 2011 median 39% MB, b15). Cost-benefit view: use the MB route when the extra reward it brings exceeds its effort cost. Kool 2016: in the Daw task the reward gain from w=0 to 1 is +0.42%; in a task with wide reward range, deterministic transitions and good feedback it is +215% (b03). Effort tracks that (median w 0.48 vs 0.27, b04). Engineer's rule: estimate the pay-off gap between deliberate and cached answers per problem class; spend deliberation only where the gap is large. That is G12.

### 4.4 Counterfactual updating and pruning (the rumination-like side)

- **Hunter 2022 delta**: after an outcome, the agent also updates value for the option it did not take, at rate delta. Upward counterfactuals (the unchosen move would have paid more) are the part social anxiety increases. Implement as a second update step with its own learning rate and a sign split (delta+ / delta-) (b01).
- **Huys 2012 pruning**: while searching a tree, at a node whose next step leads to a large loss, cut the whole subtree with probability p_prune (a Pavlovian reflex), independent of the rest of the subtree's value. Fit by BIC against full look-ahead (a08).
- **Sharp 2022 goal perseveration**: the agent keeps avoiding features that were linked to punishment even after the current goal is reward. Model as a goal-state variable that updates slowly after a switch (b13).

### 4.5 LLM-side measures that code can compute

- **Outcome efficiency** = tokens up to first correct answer / total tokens. **Process efficiency** = tokens in distinct strategies / total tokens (c23).
- **Thought-switch count** = number of tokens such as "alternatively" or "wait" that open a new line of thought (b23, b24).
- **Overthinking score** (Cuadron): rate of internal reasoning in place of environment feedback (b20). It was used as a selector (b21).
- **Post-answer tail** = tokens after the first candidate answer (d02).
- **Record usefulness**: for each stored memory record, success of later tasks that used it; delete when later uses fail (c11).
- **Priority p(1-p)**: p = running success rate of an item class; the priority is highest at p=0.5; add 12.5% uniform draws and periodic retests (c16).
- **Switch penalty**: at decode time, lower the logit of switch-marker tokens early in a thought (b24). Needs decode access; not available through a plain API.

### 4.6 Candidate "gain x need" lesson scheduler (our design, untested)

Store lessons by problem class. When a new problem arrives:

- Need(lesson) = estimated chance that the lesson's class matches the current problem (class-record frequency, similarity).
- Gain(lesson) = estimated improvement if applied = class failure rate near 50% weighted high (p(1-p), c16), times how often the lesson changed an outcome before.
- Priority = Gain x Need, with a uniform floor and a recency decay near 0.998 (d04), and deletion when later use fails (c11).
- Show the lesson after the first attempt, as the schema already does.

Every piece has a source, but the combination has none (K17).

---

## 5. What holds up

### 5.1 Replications and independence

- **Healthy-replay theory.** One human test (Liu 2021, N=29, MEG) supports prioritisation at one lag and one direction. The 30 ms forward lag shows none. Need alone or gain alone did not show the effect; only the product did (a17). The rodent anchors were not opened by us (a19, a20, a21). Status: supported but thin on independent human labs.
- **Pathology link.** Not tested anywhere (K02). Two human studies on anxiety-spectrum traits show the opposite sign from over-replay: Yu 2025 shows reduced reward replay with higher trait anxiety (r=-0.27, p=0.029, N=68). The neutral-sequence "rumination" check was p=0.051 and post hoc. Do not cite it as support for over-replay.
- **Schizophrenia replay.** One lab, overlapping samples (Nour 2021, 2023; 27-29 per group). No independent replication found (K03, d11). Eldar 2020 (as cited in Kern 2026, secondary source) links rest sequenceness to lessened flexibility when value-location pairings change, which fits perseveration more than rumination (d11).
- **Planning deficits and compulsivity.** Replicated: Gillan 2016 (two samples) and Fox 2026 (nine datasets, N=7,565). The effect is real and tiny (f2=-0.014). Fox 2026's top factor is only just ahead of near-ties (-0.012) (critique). Kool 2016 adds that many such deficits cost no reward in the Daw task.
- **LLM overthinking.** Consistent across Chen 2024 (QwQ, R1 era), Cuadron 2025 (o1), Zhai 2026 (four 2025-26 models). The measurement is mostly on math and short QA, and Cuadron on one benchmark.
- **Stored errors in agent memory.** Two labs (Xiong 2025; Wang 2026), different backbones: GPT-4o-mini, GPT-4o, DeepSeek-V3 vs Llama-4-Scout, Qwen3-Coder-Next, Gemma-4-31B. K12 is established. No cross-architecture rate exists.

### 5.2 Failed or weak results and tensions

- Sharp 2022 worry link: p=0.16 raw, 0.04 with covariates, 0.08 after Bonferroni. Weak.
- Huys 2012: no link of pruning to neuroticism, against the hypothesis; the reward-sensitivity link did not survive Bonferroni correction (a09).
- Yu 2025: anxiety goes with less, not more, reward replay (d07).
- Kern 2026: the standard TDLM method found no replay in a MEG rest dataset, and simulation shows it needs over 1 event/s (d10). Any replay-symptom correlation at N of 27 to 68 is low power.
- Prioritisation is not free: classic PER helps on average, but uniform replay can win in places (c21).
- Overthinking vs underthinking: wrong answers are longer (Chen, Cuadron) and also switch more (Wang). They fit together only if one separates "too many rounds after a correct answer" from "too many switches before any depth" (critique). A switch penalty (Wang) and an overthinking selector (Cuadron) push depth in opposite directions. No paper splits repeated verification from thought-switching by count (K18).
- Some of the post-answer tail is real double-checking (d02), so a hard stop at the first answer can cost accuracy on hard items. Shortening on AIME24 cost 3.4 points (46.7 to 43.3, b19).
- Reflexion helps and intrinsic self-correction hurts. Resolution: environment feedback present or not (critique).

### 5.3 Moderators

- **Difficulty.** Redundancy falls with difficulty but stays 46-85% at MATH level 5 (d01). Easy items get more redundant rounds (b18). Trim gain is large on easy items and small or negative on the hardest (b19).
- **Pay-off.** Planning effort follows pay-off in people (b04) and low effort is enough on routine agent work (d12, d13).
- **Load.** Working-memory load removes planning (b11); long context removes post-answer checking in LLMs (d02). Same pattern in two systems, as an analogy only.
- **Feedback.** Real feedback (oracle labels, environment signals, native function calls) turns loops from harmful to helpful (c06, c09, b22).
- **Recency.** Mild decay (0.998) beats none and fast (d04).

### 5.4 Interventions that worked

- Stop after the first verified solution, or train to stop (Chen 2024: -35% to -49% tokens, near-equal accuracy, b19).
- Pick the lower-overthinking of two cheap runs (27.3% at 43% lower cost than one high-effort run at 29.1%, b21).
- Native tool calls instead of text-only planning (29.1% to 47.7%, b22).
- Switch penalty at decode (b24).
- Strict write-selection and deletion by later failure of stored records (c10, c11).
- Keep raw cases, build guidance at read time (d03, d14).
- Replay verified successes (c14); target mid-difficulty items (c15); uniform floor and retests (c16, c22).
- Low effort by default on routine agent steps (d12).

### 5.5 Interventions that did not work

- Intrinsic self-correction under all tested prompt wordings (c24).
- Forced extra rounds of reflection or debate (c25).
- Add-all memory (c10).
- Stored abstractions or rules vs raw trajectories (d03).
- Instructions to override a habit leak in people (b08, b10). For agents this is an analogy; test it (see UNKNOWNS).
- Positive-only replay (c17: 20.5%, -6.8).
- Fast recency decay (0.990 gives 87.3% on ALFWorld vs 96.0%, d04).

---

## 6. Language models

No study puts Mattar and Daw's utility rule into an LLM (K17, c18). The LLM evidence is about the analogues.

**6.1 Over-processing (the "rumination" analogue).**
- o1-like models used 1,953% more tokens than conventional models on easy questions; 2 to 4 solution rounds are typical; in over 92% of correct cases the first solution was already right (b17, b18). Chen's "2+3" example: 13 solutions, 7 distinct strategies, first correct at token 39 of 901.
- On 2025-26 models, 61-93% of steps in correct traces are removable, with a median critical prefix of one step in 6 of 8 conditions (d01). Math only; a stricter external judge gives only 31-60%.
- Cuadron: higher overthinking means lower resolve rate in agentic coding. Slopes -7.894 (R2 0.892, reasoning) and -15.938 (R2 0.839, non-reasoning). This is observational; difficulty may drive both (our reading, not shown in the evidence).
- The metaphor to rumination is loose: these are token-waste measures, not replay-priority errors (critique).

**6.2 Under-processing.** Wang 2025: wrong answers hop between thoughts, 418% more switches, and over 70% of wrong responses hold a correct thought (b23). The remedy is the opposite of a stop rule: a penalty on early switches (b24).

**6.3 Self-revision.** Without outside signal, revising lowers accuracy. Biggest drop: GPT-3.5 on CommonSenseQA, 75.8 to 38.1 after round 1 (c06). GPT-4 on GSM8K falls 95.5 to 91.5 to 89.0. With oracle labels it rises to 97.5. Degeneration-of-thought: a confident model does not produce new thoughts in reflection (c08).

**6.4 What changed behaviour, by how much.**

| Change | Effect | Source |
|---|---|---|
| Train to the first correct solution | tokens -35% to -49%, accuracy within 1.3 points except AIME24 -3.4 | b19 |
| Switch penalty decode | AIME24 QwQ +5.8 points; R1 +1.0 | b24 |
| Select lower-overthinking of 2 cheap runs | 27.3% vs 29.1% at 57% of cost | b21 |
| Native function calling | 29.1% to 47.7% | b22 |
| Long input context | reasoning trace -74% at most; post-answer tail -36.1% | d02 |
| Low vs max effort, routine agent tasks | -43 to -44% tokens, same rule following | d12 |
| Adaptive per-turn budget | up to -20% tokens on agent tasks | d13 |
| Strict memory selection | EHRAgent 13.05 to 38.50 | c10 |
| Delete harmful records | -70% memory, same score | c11 |
| Anti-persistence (raw trajectories, rebuild guidance) | 49.0% to 59.9% | d03 |
| Read-time curation | +16.2 ALFWorld, +16.3 WebShop | d14 |
| Mild recency decay | ALFWorld 88.7% to 96.0% | d04 |

**6.5 Replay in LLM training.** Priority replay helps training cost: RLEP (+1.7 to +5.2 points over baselines, c14), difficulty targeting (23-62% less time, c15), PGR on Gym tasks with under 5% extra train time (c12), BTP "modest" gains (c13). Fatemi's p(1-p) and 12.5% uniform floor is the nearest to a utility rule (c16). These change weights. Our agent changes no weights.

**6.6 Caveats.** Benchmarks are mostly math and short QA. QwQ and o1-era models may not match newer ones. Zhai (math) and Rodionov (long context) are 2026 but narrow. Several 2026 items (d01, d03, d06, d12, d13, d14) are single-source until a second lab repeats them.

---

## 7. What our agent should take

Schema parts: G = guardrail, S = state, O = operator, memory = section 5 of the schema. Status: [E] established, [S] single-source, [C] contested.

### Add now (established)

1. **Stop after the first verified answer in routine and easy modes.** Cap tail tokens after the first check pass. Schema part: G11, G12 (cap per mode). [E] Evidence: b17, b18, b19, d01, K08, K18. Boundary: not on hard items (AIME24 -3.4 points when trimmed, b19); real double-checking exists (d02).
2. **Revise only from a located failing output; no second pass from opinion.** Already G2. The evidence adds sources for it. [E] Evidence: c06, c24, c08, c25, c09, K10, K11. No schema change; add these ids to G2's evidence column.
3. **Write a lesson only after a verified outcome; delete a lesson when later tasks that used it fail.** Schema part: memory (S9). [E] Evidence: c10, c11, d03, d05, K12. The schema already trusts a lesson only after it helps on two problems; add the deletion rule as code.
4. **Keep raw cases; build guidance from them at use time rather than trust stored abstract rules.** Schema part: memory. [E] Evidence: d03, d14, K20. Matches the schema's "shown after the first attempt" rule.
5. **Low effort by default on routine steps; raise only on a failed check.** Schema part: G12. [E] Evidence: d12, d13, b04, K05, K21. Already close to G12.
6. **Do not rely on instructions to override a leak; use code checks.** Schema part: G10 (code, not words). [E] on the people side (b08, b10; two sources) and consistent with schema 4b; [S] for agents specifically. Add as a note only.

### Test first (not yet established; see UNKNOWNS.md)

1. **Gain x need lesson scheduler** against recency and random reuse. Schema part: memory, S6. [S] (K17; K01 human support only). Evidence: a01-a04, a17, c16, c22, d04.
2. **Uniform floor (12.5%) on lesson retrieval.** Memory. [S] Evidence: c16, c22, K15.
3. **Overthinking-score selector between two cheap attempts.** S7 selection by code. [S] Evidence: b20, b21, K13.
4. **Post-answer tail cap vs run-to-budget** on current models. G11. [E] in direction, [S] on threshold. Evidence: d01, d02.
5. **Switch-count monitor** as a trigger for the impasse detector (S6), not as a decode penalty. [S] Evidence: b23, b24.
6. **"Revisit pruned negative branches once" operator.** Only if code can mark a branch as pruned after a failing output. [S] Evidence: a08, b13, K07; no agent test exists.
7. **Recency decay near 0.998 in class records.** Memory. [S] Evidence: d04, K17.
8. **Tail stopping by outcome efficiency** with a per-class threshold. G11/G12. Evidence: c23.
9. **Deleting a rule must also flag the runs made under it.** Memory. [S] Evidence: d03, d05.
10. **Scores attached to stored lessons must be audited.** Memory. [S] Evidence: d06.

---

## 8. Concrete tests on our bench

All tests: both arms at equal total tokens (count setup and memory tokens), same items, three seeds when sampling. Metrics are accuracy per token unless stated. "Plain" means the schema without the change. Item types come from our bench: ARC portfolio items and BRAINTEASER items (the two benchmarks the harness runs), plus a held-out stream of items grouped by problem class.

| # | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 | Stream of 100+ items from 6+ problem classes, each class repeated; lessons from S9 | (A) gain x need ranking with 12.5% uniform floor; (B) recency order; (C) random reuse | Accuracy on later items of the stream; lesson tokens shown | A beats B by 2 points or more and beats C; no regression on solved classes |
| T2 | Same stream | (A) lesson store with uniform floor; (B) priority only, no floor | Accuracy on classes already solved (starvation check) | A holds solved-class accuracy; B drops (c22) |
| T3 | Easy and mid items (plain pass rate above 70%) | (A) stop at first check pass; (B) run to full budget | Tokens and accuracy | A uses 35-50% fewer tokens, accuracy within 1 point (b19) |
| T4 | Hard items (plain pass rate below 30%) | Same as T3 | Accuracy | A loses accuracy or ties; confirms a difficulty gate is needed (b19 AIME24) |
| T5 | Multi-step items with a check | (A) two cheap attempts, code picks lower overthinking score; (B) one long attempt | Accuracy at equal tokens | A within 2 points of B at lower cost (b21); fails if the score does not track failure outside o1 |
| T6 | Items with a failing check | (A) revise from located failing output; (B) revise from model opinion | Accuracy after 2 rounds | A beats B (K10, K11) |
| T7 | Lesson store with seeded wrong lessons (20% wrong) | (A) add-all; (B) strict write plus deletion on later failure; (C) raw cases only, guidance rebuilt per task | Accuracy, store size | B and C beat A; B matches C at about 70% smaller store (c11) |
| T8 | Lesson store with shuffled lesson-to-outcome labels | Intact vs value-shuffled vs order-shuffled | Accuracy loss | Value-shuffle loses most; order-shuffle loses none (d06) |
| T9 | Items where a pruned branch holds the answer (planted) | (A) operator "revisit one pruned branch after a failing check"; (B) none | Accuracy on planted items; tokens on all items | A wins on planted items; cost under 5% on others |
| T10 | Items with a stated constraint that conflicts with a surface pattern | (A) constraint stated in prompt; (B) constraint enforced by code check | Violation rate | B lower (b08, b10 analogue) |
| T11 | Mixed difficulty stream | (A) effort set by class record; (B) uniform effort | Accuracy per token | A better by 20% or more (bar chosen by us; G12 cites over 4x elsewhere) |
| T12 | Items inside a long irrelevant context | (A) tail cap by outcome efficiency; (B) no cap | Accuracy, tokens | A saves tokens; no hard item loses its double-check (d02) |

---

## 9. What does not transfer, and why

- **The clinical claim.** Rumination, craving, obsession and hallucination are states of a person with affect, goals and a body. Our agent has none of those. The theory gives no measurable agent fault until a gain or need term is shown to be set wrong.
- **Replay as a neural event.** Human replay is measured as sequenceness at 30-160 ms lags in MEG, or 50-80 ms in EEG. There is no analogue in a text agent. The method is also low power (d10).
- **Anxiety and depression effects.** Yu 2025 found less reward replay, Hunter 2022 more counterfactual updating, Sharp 2022 weak worry links. They point in different directions and each is a small human effect. An agent has no trait anxiety.
- **Compulsivity effect size.** f2=-0.014 predicts nothing a text agent would do. Treat as non-actionable.
- **Rodent anchors.** Reverse and forward replay at reward ends of tracks has no direct counterpart in a language agent. The idea of utility transfers; the geometry does not.
- **Weight-level replay methods.** RLEP, PGR, PER and difficulty-targeted selection change model weights. Our agent changes no weights. Only the ranking logic can be borrowed.
- **Decode-time methods.** The switch penalty needs logit access. Through a plain API it is not available (b24).
- **Serotonin and dopamine accounts.** Dayan and Huys 2008 and Redish 2004 are chemistry stories. No analogue.
- **Planning-deficit measures.** The two-step task is a small-state task; the model-based weight w has no clean text-agent counterpart.
- **Benchmarks.** LLM overthinking results come mostly from math and short QA, one agentic benchmark (SWE-bench Verified), and one model family for the selector (o1).

---

## 10. Open questions

1. Does any study measure replay or intrusive-thought frequency in people with high rumination or craving, with a gain x need model? (Highest value; K02.)
2. At equal tokens, does a lesson scheduler ranked by gain x need beat recency and random reuse in an LLM agent? No test exists (K17).
3. How much of reasoning-model overthinking on 2025-26 models is repeated verification of an already correct answer vs thought-switching before depth? No count split exists (K18).
4. Does Fatemi's p(1-p) with a uniform floor carry from RL post-training to inference-time lesson memory? Raw-case reuse (d03, d14) is a different lever.
5. Is the Nour 2021 reduction in replay in schizophrenia replicated by an independent lab with larger N? (K03, K22.)
6. Does the overthinking-score selector hold outside SWE-bench Verified and outside o1? (K13.)
7. Is perseveration (Sharp 2022; Eldar 2020) a better model of a stuck agent than rumination?
8. Does the spread of stored errors vary by agent architecture, and is deletion by later harm enough? Deleting a rule does not remove runs made under it (d03, d05).
9. Can Huys-style unwanted pruning of negative branches be built as a measured agent operator and tested?
10. Is the 2025-26 redundancy of 61-93% (math) true for open-ended or agentic work?
11. Would a model with a mis-set gain or need term, fitted to rumination data, reproduce the dynamics of intrusive thought? No such model exists.
12. Why does anxiety reduce reward replay (Yu 2025) while social anxiety increases counterfactual updating (Hunter 2022)? Different measures, different tasks.

---

## 11. Sources

[V] = opened and read by the evidence agents (the critique pass re-opened ten). [M] = snippet, citation or memory only.

**Theory and replay**
- [V] Mattar and Daw (2018) Prioritized memory access explains planning and hippocampal replay. https://pmc.ncbi.nlm.nih.gov/articles/PMC6203620/ and https://www.princeton.edu/~ndaw/md18.pdf (a01-a07, a24, c01)
- [V] Agrawal, Mattar, Cohen and Daw (2022) The temporal dynamics of opportunity costs. https://www.princeton.edu/~ndaw/amcd021.pdf (c02)
- [V] Liu, Mattar, Behrens, Daw and Dolan (2021) Experience replay is associated with efficient nonlocal learning. https://pubmed.ncbi.nlm.nih.gov/34016753/ (a17; critique re-opened PMC7610948)
- [V] Kurth-Nelson, Economides, Dolan and Dayan (2016) Fast sequences of non-spatial state representations in humans. https://pmc.ncbi.nlm.nih.gov/articles/PMC4942698/ (a18)
- [V] Eldar, Lievre, Dayan and Dolan (2020) The roles of online and offline replay in planning. https://pmc.ncbi.nlm.nih.gov/articles/PMC7299337/ (a16; design and sample only)
- [V] Wise, Liu, Chowdhury and Dolan (2021) Model-based aversive learning in humans is supported by preferential task state reactivation. https://pmc.ncbi.nlm.nih.gov/articles/PMC8318377/ (a13)
- [M] Foster and Wilson (2006) Reverse replay of behavioural sequences in hippocampal place cells. https://doi.org/10.1038/nature04587 (a19)
- [M] Ambrose, Pfeiffer and Foster (2016) Reverse replay of hippocampal place cells is uniquely modulated by changing reward. https://doi.org/10.1016/j.neuron.2016.03.028 (a20)
- [M] Wu, Haggerty, Kemere and Ji (2017) Hippocampal awake replay in fear memory retrieval. https://doi.org/10.1038/nn.4507 (a21)
- [M] Redish (2004) Addiction as a computational process gone astray. https://doi.org/10.1126/science.1102384 (a22)
- [M] Gillan and Robbins (2014) Goal-directed learning and obsessive-compulsive disorder. https://doi.org/10.1098/rstb.2013.0475 (a23)
- [M] Gagne, Dayan et al. (2018), seen only as a citation in Agrawal 2022. https://www.princeton.edu/~ndaw/amcd021.pdf (c05)
- [M] Computational psychiatry for computers (2020), iScience, snippet only. https://www.cell.com/iscience/fulltext/S2589-0042(20)30969-X (c03)
- [M] Differential replay of reward and punishment paths (bioRxiv 2021), snippet only. https://www.biorxiv.org/content/10.1101/2021.11.18.468950v1.full (d09)

**Clinical and individual differences**
- [V] Nour, Liu, Arumuham, Kurth-Nelson and Dolan (2021) Impaired neural replay of inferred relationships in schizophrenia. https://pmc.ncbi.nlm.nih.gov/articles/PMC8357425/ (a14; c04 duplicate not opened)
- [V] Nour et al. (2023) Reduced coupling between offline neural replay events and default mode network activation in schizophrenia. https://pmc.ncbi.nlm.nih.gov/articles/PMC10026370/ (a15)
- [V] Yu et al. (2025) Trait anxiety is associated with reduced reward replay. Nature Communications. https://www.nature.com/articles/s41467-025-63281-w (d07, d08)
- [V] Kern, Nagel, Wittkuhn, Gais, Dolan and Feld (2026) Challenges in detecting replay at rest. eLife. https://elifesciences.org/articles/108023 (d10, d11)
- [V] Spontaneous thought and memory reactivation review (2026), Current Opinion in Behavioral Sciences. https://doi.org/10.1016/j.cobeha.2025.101622 (d15)
- [V] Gillan, Kosinski, Whelan, Phelps and Daw (2016) Characterizing a psychiatric symptom dimension related to deficits in goal-directed control. https://pmc.ncbi.nlm.nih.gov/articles/PMC4786435/ (a11, a12)
- [V] Fox et al. (2026) Cognitive arbitration between candidate dimensions of psychopathology. https://pmc.ncbi.nlm.nih.gov/articles/PMC12916499/ (b06, b07)
- [V] Hunter et al. (2022) Increased and biased deliberation in social anxiety. https://pmc.ncbi.nlm.nih.gov/articles/PMC9849449/ (b01, b02)
- [V] Huys, Eshel, O'Nions, Sheridan, Dayan and Roiser (2012) Bonsai trees in your head. https://pmc.ncbi.nlm.nih.gov/articles/PMC3297555/ (a08, a09)
- [V] Dayan and Huys (2008) Serotonin, inhibition, and negative mood. https://pmc.ncbi.nlm.nih.gov/articles/PMC2222921/ (a10)
- [V] Sharp, Russek, Huys, Dolan and Eldar (2022) Humans perseverate on punishment avoidance goals in multigoal reinforcement learning. https://pmc.ncbi.nlm.nih.gov/articles/PMC8912924/ (b13, b14)

**Planning cost and arbitration**
- [V] Daw, Gershman, Seymour, Dayan and Dolan (2011) Model-based influences on humans' choices and striatal prediction errors. https://pmc.ncbi.nlm.nih.gov/articles/PMC3077926/ (b15, b16)
- [V] Kool, Cushman and Gershman (2016) When does model-based control pay off? https://pmc.ncbi.nlm.nih.gov/articles/PMC5001643/ (b03-b05)
- [V] Otto, Gershman, Markman and Daw (2013) The curse of planning. https://pmc.ncbi.nlm.nih.gov/articles/PMC3843765/ (b11, b12)
- [V] Ben-Artzi et al. (2026) Automatic value learning results in persistent errors. https://pmc.ncbi.nlm.nih.gov/articles/PMC13550625/ (b08-b10)

**Language models and agents**
- [V] Chen et al. (2024) Do NOT think that much for 2+3=? https://arxiv.org/abs/2412.21187 and https://arxiv.org/pdf/2412.21187 (b17-b19, c07, c23)
- [V] Cuadron et al. (2025) The danger of overthinking. https://arxiv.org/abs/2502.08235 (b20-b22)
- [V] Wang et al. (2025) Thoughts are all over the place: underthinking of o1-like LLMs. https://arxiv.org/abs/2501.18585 (b23-b25)
- [V] Huang et al. (2024) Large language models cannot self-correct reasoning yet. https://arxiv.org/pdf/2310.01798 (c06, c24)
- [V] Liang et al. (2024) Encouraging divergent thinking in LLMs through multi-agent debate. https://arxiv.org/pdf/2305.19118 (c08, c25)
- [V] Shinn et al. (2023) Reflexion. https://arxiv.org/pdf/2303.11366 (c09, c26)
- [V] Xiong et al. (2025) How memory management impacts LLM agents. https://arxiv.org/pdf/2505.16067 and https://arxiv.org/abs/2505.16067 (c10, c11, d05)
- [V] Wang, Panaganti and Zhou (2026) More memory, worse agents. https://arxiv.org/abs/2610.27406 (d03, d04)
- [V] Zhou et al. (2026) Just-in-time memory. https://arxiv.org/abs/2609.27334 (d14)
- [V] Xu et al. (2026) ReplayLens. https://arxiv.org/abs/2609.34177 (d06)
- [V] Zhai, You, Yan and Wang (2026) How much thinking is enough? https://arxiv.org/abs/2605.23926 (d01)
- [V] Rodionov et al. (2026) Reasoning shift. https://arxiv.org/abs/2604.01161 (d02)
- [V] Xu and Wu (2026) Low reasoning effort is enough for routine agent tasks. https://arxiv.org/abs/2608.03169 (d12)
- [V] Jali, Nayak and Joshi (2026) Not all turns are equally hard. https://arxiv.org/abs/2604.05164 (d13; abstract read)
- [V] Huang et al. (2025) R2D2. https://arxiv.org/pdf/2501.12485 (c17)

**LLM replay in training**
- [V] Wang et al. (2025) Prioritized generative replay. https://arxiv.org/pdf/2410.18082 (c12)
- [V] Chen et al. (2025) BTP. https://arxiv.org/pdf/2410.12236 (c13; tables not extracted)
- [V] Zhang et al. (2025) RLEP. https://arxiv.org/pdf/2507.07451 (c14)
- [V] Sun et al. (2025) Difficulty-targeted online data selection. https://arxiv.org/pdf/2506.05316 (c15)
- [V] Fatemi (2026) Prioritized replay for RL post-training. https://arxiv.org/pdf/2601.02648 (c16, c22)
- [M] Schaul et al. (2015) prioritized experience replay, as relayed by Fatemi. https://arxiv.org/pdf/2601.02648 (c21)
- [M] Freshness-aware prioritized experience replay for LLM/VLM RL (2026). https://arxiv.org/pdf/2604.16918 (c19)
- [M] Rollout-level advantage-prioritized experience replay (2026). https://arxiv.org/pdf/2606.04560 (c20)

**Search notes**
- [M] a25, b26, c18, c27, d16: search logs; they record absences, not sources.

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 15 established claims: 9 confirmed as written, 6 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **B05.10-K02** (reworded: the sources support less). Mattar and Daw state the pathology idea in the abstract too ('mechanism whose dysfunction may underlie pathologies like rumination and craving'), not only one discussion sentence; the Yu 2025 numbers match (r(66)=-0.27 p=.029; neutral r=0.24 p=.051), but only one such human study is among the listed sources, not two. Corrected claim: The pathology claim (wrong memory priority underlies craving, obsession, rumination) appears as one abstract clause and one discussion sentence in Mattar and Daw 2018; no simulated disorder or direct human or LLM test of it was found in the searches. One human study (Yu 2025, N=68) links replay to trait anxiety, showing reduced reward replay (r=-0.27, p=0.029), and a post-hoc neutral-sequence test was r=0.24, p=0.051; nothing tests rumination or craving proper.
- **B05.10-K04** (number corrected). Gillan's beta -0.040 (N=548, p=0.049) is the OCD questionnaire effect in Experiment 1, not the CIT factor (Exp 2, N=1413, beta -0.046, p<0.001); in Fox, f2=-0.014 is the benchmark vs questionnaires and the 9th-of-7,665 rank has f2=-0.011. Corrected claim: A compulsivity and intrusive-thought dimension goes with reduced model-based planning, but the effect is small (Gillan 2016: OCD score beta -0.040, N=548, p=0.049 in Exp 1; the factor itself beta -0.046, N=1413, p<0.001 in Exp 2; Fox 2026, N=7,565: CIT f2=-0.014 as top factor vs questionnaires, and 9th of 7,665 candidate factors with f2=-0.011).
- **B05.10-K10** (reworded: the sources support less). Huang numbers match (GPT-3.5 CSQA 75.8 to 38.1; GPT-4 GSM8K 95.5 to 89.0 after round 2), but Liang et al. have no measurement of bias/diversity rising with forced rounds; Table 4 only compares Self-Reflect (bias 29.0, diversity 19.3) with MAD (24.8, 49.7), and forced debate rounds hurt translation quality. Corrected claim: Intrinsic self-correction without outside signal does not help and can hurt (GPT-3.5 CommonSenseQA 75.8 to 38.1 after round 1; GPT-4 GSM8K 95.5 to 89.0 after round 2); in Liang et al. self-reflection showed higher bias (29.0 vs 24.8) and lower diversity (19.3 vs 49.7) than multi-agent debate, and forcing extra debate rounds hurt translation quality.
- **B05.10-K12** (number corrected). In Xiong et al. the 1012 to 302 (about 70%) memory cut at 38.67 vs 38.59 is periodical-based deletion; history-based deletion of harmful records gave 42.06 at 784 entries, so deleting harmful records did not cut memory 70%. Corrected claim: Stored past runs can spread errors: add-all memory scored lower than strict selection (EHRAgent 13.05 vs 38.50), and periodic deletion cut memory about 70% (1012 to 302) with no real loss (38.67 vs 38.59), while history-based deletion of harmful records raised accuracy to 42.06 with 784 entries. Second lab (Wang 2026): abstraction memory 49.0% vs trajectory memory 53.5% mean success over 9 settings (abstraction below trajectory in 7 of 9), and errors re-appear in later abstractions; deleting a rule does not remove runs made under it.
- **B05.10-K13** (reworded: the sources support less). Cuadron numbers match (27.3% at 800 dollars vs 29.1% at 1,400 dollars), TIP is decoding-only, but shortest-response self-training needs a training run, so 'without extra compute' is wrong for it. Corrected claim: Cheap controls on loops work: picking the lower-overthinking of two low-effort runs gives 27.3% vs 29.1% at 43% lower cost; shortest-response self-training cuts tokens 35-49% with near-equal accuracy (after a one-off training step), and a thought-switch penalty at decoding raises accuracy without fine-tuning.
- **B05.10-K21** (reworded: the sources support less). Xu and Wu test rule-following on impossible-goal stress tasks with a ceiling of 0 violations (95% upper limits 3.50% and 5.21%), so they show low effort is enough there, not that extra effort gives no gain on routine agent work generally. Corrected claim: Low reasoning effort was enough for rule-following on 14 routine office tasks (840 runs): 0 forbidden-tool uses at both low and max effort (95% upper limits 3.50% and 5.21%), with about 43% fewer output tokens and 20% less time at low effort; separately, adaptive per-turn budgets saved up to 20% tokens (15% latency) on agent tasks with accuracy maintained.
