# Incubation, sleep, mood: deep document

*Subfield B01.09. Sources: evidence_a-d.jsonl (a01-a28, b01-b26, c01-c27, d01-d23), claims.jsonl (K01-K26), critique.md in this folder. Status tags: [E] established, [S] single-source, [C] contested. [V] = page or PDF text opened; [M] = snippet or abstract-level only. "Abstract-level" is marked in the limits of each evidence line.*

Headline: the human effects are real on average but small and fragile. No study has tested incubation, sleep or mood as a manipulation on an LLM's stuck-problem solving at equal tokens. SCHEMA 4b (no "sleep on it" by distraction) stands. The cheapest open experiment is an equal-token off-task step against plain continuation.

## 1. What it is

Three linked ideas about what happens to a stuck problem when you stop working on it.

- **Incubation.** A break after an impasse, then a retry. The folk claim: the answer arrives after you "sleep on it". The lab claim: a pause raises the solve rate a little.
- **Sleep.** A long or short offline period in which memory is restructured. Claimed to double the chance of finding a hidden rule (Wagner 2004).
- **Mood.** Positive mood is said to widen attention and help insight and divergent thinking (Isen 1987; Subramaniam 2009; Baas 2008).

The focus line for this subfield: breaks help only a little (Segal 2004: 4 minutes about equals 12); sleep roughly doubled insight in one study (Wagner 2004); positive mood helps (Subramaniam 2009). Our check of each:

- Breaks: true on average, small (d about 0.3), with big spread between studies (a01).
- Sleep: true in the founding study and a few others, absent in several others (section 5).
- Mood: small average (r = .15), person-dependent, only one neural study (b14, d01, d02).

Why it matters for the agent: SCHEMA 4b excludes incubation by distraction. This document asks whether any part of it, in a form an agent can run, deserves a test. See B04 for the wider insight literature and the sibling subfield on slow-wave and REM roles.

## 2. History and theories in depth

**Wallas (1926)**: four stages, preparation, incubation, illumination, verification (a22, [M]). These already map to the schema: S6 is the impasse, S8 is verification. No new state is needed.

**Mednick (1962)**: creativity is remote association; the Remote Associates Test (RAT) measures it (a22, [M]). A 2000-2019 review counted 172 RAT papers; 36 touch the creative process including incubation, 28 individual differences, 19 of those affect (b20).

**Rival accounts of why a break helps** (a04, b12, b13):

1. *Forgetting of fixation.* The wrong frame fades. Cheap and plausible. Inhibition can help or hurt (Gupta 2012; Storm and Angelo 2010 via b13).
2. *Opportunistic assimilation of cues.* Something seen during the break nudges the solution. Relevant cues help, misleading cues hurt (Dodds 2003 via b13; Sio and Ormerod coded 29 misleading-cue studies vs 85 without, a03).
3. *Unconscious work / spreading activation.* The mind keeps working. Hardest to test, weakest in replications (a13, a14).
4. *Rest and recovery.* Fatigue falls. Fits the finding that quiet rest alone helped on one task (b03).
5. *Fresh look (Segal).* Shifting attention is enough; length and demand do not matter (d04).
6. *Enactment / interactivity (Henok 2018).* Changing the setting at the retry matters more than the gap (a15, d03).

Sio and Ormerod conclude several mechanisms operate across problem types (a04). The meta-analysis cannot separate them.

**Unconscious thought theory (Dijksterhuis 2004; Dijksterhuis and Nordgren 2006)** [M]. Distraction after gathering information lets the unconscious choose better. Strick 2011 pooled d about .22 (a19, [M]). Large replications failed (section 5). The proponents now concede the first paradigm often fails to replicate (a17, [M]).

**Sleep theories.** Sleep consolidates and restructures memory. Variants: slow-wave sleep (SWS) moves implicit knowledge to explicit (Wagner; Yordanova, a09); REM primes remote associations (Cai 2009, a10); the N1 "sweet spot" of sleep onset (Lacaux 2021, b01); N2 (Lowe 2025, d06). Targeted reactivation (cueing during sleep) was proposed as a booster (Ritter 2012, a23, [M]).

**Mood theories.** Isen: positive affect aids creative solving (a20, [M]). Ashby, Isen and Turken (1999): dopamine and the anterior cingulate (ACC) enable flexible switching (a21, [M]). Baas 2008: what matters is activation and regulatory focus, not pleasantness alone (b15). Subramaniam 2009: mood changes ACC activity before a problem starts, biasing toward insight (a11, d01).

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| A break gives a small average gain | 117 studies, 3,606 people; weighted random-effects d = 0.29 (CI 0.21-0.39); unweighted 0.41; 85 of 117 positive; Q = 173.99, p < .001 (high heterogeneity) | Sio and Ormerod 2009 (a01) [V] | [E] |
| Divergent tasks gain more than linguistic or visual insight tasks | Abstract wording; table cells scrambled in PDF extraction | Sio and Ormerod 2009 (a02) [V] | [E] (direction only) |
| Longer preparation raises the gain; demanding filler cuts it; low-demand filler beat rest on linguistic insight | Filler counts: high-load k = 76, low-load k = 22, rest k = 16 | Sio and Ormerod 2009 (a03) [V] | [E] |
| 4-minute break about equals 12-minute break | Sio and Ormerod coding of Segal: 12 min reading d = 1.09 (N 21); 4 min word puzzle 0.90 (N 20); 12 min word puzzle 0.57. Segal's own paper not seen | Segal 2004 (a05, d04, d05) [M] | [S] |
| Sleep doubles discovery of the hidden rule | Night sleep 13/22 (59%) vs night wake 5/22 (23%) vs day wake 5/22 (23%); chi2 = 8.54, df = 2, P = .014; response time per string 8.73 s to 2.39 s | Wagner 2004 (a06) [V] | [C] |
| No sleep gain without prior training | N = 40, 5/20 (25%) in each group | Wagner 2004 control (a07) [V] | [S] |
| Base rate without sleep is about 20%; night adds 30-40 points; half night does not | Early-night (SWS-rich) 9/29 (31%) vs late-night 5/26 (19%); 6/26 (23%) wake | Verleger 2013 (a08, b04) [V] | [C] (authors' own program) |
| SWS moves implicit to explicit knowledge | 55 analysed; of prior implicit learners 3 lost, 16 stayed, 7 became explicit; chi2 = 10.2, p = .006; SWS beta F(1,42) = 6.8 | Yordanova via Verleger (a09) [V] | [S] |
| Quiet rest, no sleep, also helps on the same task | 10 min awake quiescence: more than twice as likely to show explicit knowledge vs perceptual task. Counts unseen | Craig 2018 (b03) [M] | [S] |
| Sleep onset (N1) beats wake | N = 103; N1 20/24 (83%), wake 15/49 (31%), N2 2/14 (14%); Fisher P < .001; N1 group only 1.35 min in N1; groups formed after the fact | Lacaux 2021 (b01) [V] | [C] |
| Insight shows up late, in every group | Mean Eureka trial: wake 82.7, N1 101.6, N2 106.5; KW chi2 = 0.64, P = .73 | Lacaux 2021 (b02) [V] | [S] |
| N1 not replicated on another task; N2 instead | Preregistered, N = 68: N2 24/28 (86%), N1 14/22 (64%), wake 10/18 (56%); N2 vs wake p = .038; N1 vs wake p = .75; BF N2 > N1 = 24.7 | Lowe 2025 (d06) [V] | [C] |
| Silent sleep vs wake: same direction, not significant | N = 72; sleep 8/22 (36%), wake 4/25 (16%), pink noise 3/25 (12%); p about .09 one-tailed; N1 minutes OR = 1.21 | Vickrey and Lerner 2023 (b09, b24) [V] | [C] |
| Nap helps a logic video-game problem | Nap 12/14 vs wake 7/15; chi2 = 4.88, p = .02; 9 of 14 reached SWS, all solved | Beijamini 2014 (b05) [V] | [S] |
| Night of sleep helps the same type of problem; cueing adds nothing | N = 42: sleep 13/21 (62%) vs wake 5/21 (24%), chi2 = 6.22, p = .013. TMR N = 58: 55.6%, 57.9%, 57.1% (SWS cue, REM cue, wake cue), p = .99 | Beijamini 2021 (d10) [V] | [E] (cueing null) |
| No sleep gain on classic insight problems and magic tricks | N = 77; magic tricks sleep F(1,64) = 0.479, p = .492; incubation F(1,64) = 0.734, p = .395; classical problems state F(1,73) = 0.039, p = .845 | Schonauer 2018 (b06, b19) [V] | [E] with b07, d07, d08 |
| No nap gain on ill-defined crime riddle | N = 39 (19 vs 20); all t(37) n.s.; story recall 31.8 vs 31.5; flexibility 33.3 vs 32.1 | Holda 2020 (b07) [V] | [E] |
| Two hours in bed vs normal night: no change | N = 27 men; DAT F(1,25) = 1.50, p = .231, BF = 0.197; tangram BF 0.38-0.41 | Motomura 2026 (d07) [V] | [S] |
| 90-minute nap: riddle solving no different; word relations shift in REM | N = 84 behavioural; solved wake 4/20, NREM 1/20, REM 5/44; Fisher p = .36 | Bieth 2026 (d08) [V] | [S] |
| Afternoon nap helps re-attempt of failed analogue problems | N = 58; solved after 0.43 vs 0.15, F(1,56) = 17.8, p < .001; before 0.61 vs 0.59; REM in only 13 of 28 | Westerberg 2025 (d12) [V] | [S] |
| REM nap helps remote associates | Abstract only; no N or effect size | Cai 2009 (a10) [M] | [C] |
| Cueing a puzzle in REM changed dreams, not solving | N = 20; cued 30% vs uncued 22%, p > .6; post-hoc dreamers 20% to 40% | Konkoly 2026 (d09) [V] | [E] (no reliable gain) |
| Dream incubation at sleep onset raises creativity scores | N = 49; sleep > wake p = .0002; incubation p = .015; interaction p = .049; sleep coefficient 0.333 (p = .03), incubation 0.132 (p = .46) | Horowitz 2023 (b10, b22) [V] | [S] |
| Easy-task break beats hard-task or rest on old Unusual Uses items | Abstract only | Baird 2012 (a12) [M] | [C] |
| Mind-wandering task did not beat control; focused breathing did | N = 90; flexibility F(2,87) = 3.85, p = .025; breathing vs control d = 0.70; wandering n.s. | Teng and Lien 2022 (b11, b23) [V] | [C] |
| Preregistered: no break type beat no break on human-rated writing | N = 200; task F(3,117) = 0.17, p = .916; mind wandering to human ratings beta = -1.39, p = .793 | McDaniel 2025 (d11) [V] | [S] |
| Unconscious thought advantage mostly fails | 61 studies; g = 0.15 (CI .03-.26), asymmetric funnel; large replication no effect, Bayes factor favoured null; four further failures, pooled N = 128 | Nieuwenstein 2015, 2012 (a13, a14) [V] | [E] |
| Hands-on setting at retry beats paper after 2 weeks | Exp 2 N = 61: low-to-high 14/23 (61%), high-to-low 1/20 (5%); no no-delay control | Henok 2018 (a15, d03) [V] | [S] |
| Hands-on does not help unless it exposes the key constraint | Abstract only; pencil problem null; realistic matchstick picture helped | J Intell 2026 (d21) [M] | [C] |
| Classic 4-hour break gain mostly time on task | Silveira: 81% vs 38% (second hand) | a16 [V, second hand] | [S] |
| Positive mood: small creativity gain | 102 effect sizes; positive vs neutral r = .15; negative vs neutral -.03; positive vs negative .04; anxiety lowers flexibility | Baas 2008 (b14, b15) [M] | [E] |
| Larger mood effect in another meta-analysis | 62 experimental studies; d = .52 vs neutral; shrinks vs negative. Search-result abstracts only | Davis 2009 (d20) [M] | [C] |
| Mood effect depends on dopamine marker | N = 81; positive induction flexibility 5.7 to 7.1, t(42) = 3.26, p = .002; low-blink 5.8 to 8.0; high-blink 5.7 to 6.1 n.s. | Akbari Chermahini and Hommel 2012 (d02) [V] | [S] |
| Positive mood tied to insight via ACC | N = 79; fMRI N = 27; mood measured, not induced. No independent replication found | Subramaniam 2009 (a11, d01) [M] | [S] |
| Age moderates the sleep-insight effect | Older adults: no sleep gain; counts unseen | Debarnot 2017 (b16) [M] | [S] |

## 4. Mechanisms and models

Written so an engineer can see what each would be as a procedure.

**4.1 Fixation fades (forgetting account).**
State: the solver holds a wrong frame that keeps drawing attempts. Mechanism: activation of the wrong frame decays during the break, so the retry samples a different frame. Implementation: code drops the prior attempt text and re-runs from the bare task, listing the wrong candidates as "excluded". This is already S3 (fresh context per attempt). AhaPro supports the machine version: removing prior reasoning at a conflict point cut wrong-candidate retention from 56.7% to 25.0% and from 47.7% to 9.1% (d15). Repair rose only 10.0% to 18.3% and 11.4% to 15.9%. So fresh restart drops errors; it does not by itself supply the right answer.

**4.2 Cue assimilation.** The solver meets a stimulus that fits the hidden solution. Implementation: inject a retrieved remote cue before the retry. Human result: helpful cues help, misleading cues hurt (a03, b13). LLM result: random remote inspiration did not help seven LLMs on average (c21). Treat as a step with risk, not a free gain.

**4.3 Consolidation of a stored trace (sleep).** Sleep acts on a task representation formed before sleep. Evidence: no gain without prior training (a07); gain among people with implicit knowledge (a09, b21). Implementation analogue: store the failed attempt as a trace and revisit it later with new information. Westerberg's nap gain is on re-attempt of failed items with the earlier solution seen (d12). Agent rule: nothing to consolidate if no attempt was made first.

**4.4 Delayed use of a seeded strategy.** In Lacaux, the rule was used about 94 trials after the rest, equally in all groups (b02). Implementation: any off-task step needs a later chance to apply the new idea; test with a delayed retry of earlier failed items, not an immediate one.

**4.5 Sleep-time compute (prefetching).** Offline: the model reads the context and writes notes before any question. Online: it answers using the notes. Result: about 5x less test-time compute for equal accuracy; up to +13% (GSM-Symbolic) and +18% (AIME); 2.5x lower average cost per query across several queries (c01). Gain tracks how predictable the question is from the context (c02, d13). On SWE-Features it helped at low budgets and plain scaling won at high budgets (d14). This is consolidation of anticipated answers, not incubation of a stuck problem.

**4.6 Offline recurrence and memory consolidation.** Trained architectures (looped models, KV-cache sleep cycles, gist compression, wake/sleep memory) show gains on their own benchmarks (c04, c06, c07, c09, c11, c12, d22). Mostly need training or custom architectures, are self-reported, and test memory not insight. One warning for any summary step: gist compression drops dates; a one-sentence prompt fix raised temporal preservation 3.05% to 62.39% (c11).

**4.7 Mood and attention.** Mood as a preparatory attention state (Subramaniam), mediated by ACC; or dopamine-linked flexibility (Ashby; Akbari Chermahini). Nothing in a prompt creates a preparatory state. The only plausible LLM analogue is wording that changes sampling or checking behaviour. DoubtBench separates doubt wording from a plain "check your answer": the extra effect of the doubt wording was -1.43 to +2.59 points and flipped sign across 6 checkpoints (d17).

**4.8 Interactivity and re-representation.** Changing the working medium exposes constraints (a15, d03). It helps only when the new form shows the critical constraint (d21). Implementation: O6 change representation, with a requirement that the new form states every constraint explicitly.

**4.9 Wake-dream-judge loop (ReMIND).** Low-temperature baseline, a high-temperature "dream", a judge that extracts one novel idea, then a rewrite. Novelty rose in two of three themes; pass rates fell under 50% in some settings; one LLM judge; no best-of-N control (a24). It is a draw-and-filter pipeline.

## 5. What holds up

**Holds up (replicated or meta-analytic).**
- A break gives a small positive average effect, d about 0.29 weighted (a01). Divergent tasks gain more; light fillers beat heavy ones; longer preparation helps.
- Unconscious-thought-by-distraction does not hold: pooled g = 0.15 with funnel asymmetry; large replication null (a13, a14).
- Positive mood has a small effect against neutral, r = .15 (b14).
- Targeted cueing during sleep adds nothing (d10, d09).
- Sleep fails to help classic insight, magic tricks, ill-defined riddles and sleep restriction does not hurt creativity in small tests (b06, b07, d07, d08).

**Contested.**
- Sleep doubles insight: Wagner 59% vs 23% (a06); Beijamini 2021 62% vs 24% (d10); Lacaux; Westerberg. Against: Schonauer N = 77 null, Holda N = 39 null, Vickrey p about .09, Bieth p = .36.
- Which sleep stage: N1 (Lacaux), N2 (Lowe), SWS (Yordanova, Beijamini 2014), REM (Cai, Westerberg trend). The N1 result had no independent same-task replication and the one preregistered neighbour favoured N2 (d06).
- Mind wandering: Baird positive; Teng and Lien and McDaniel did not find a benefit from a wandering task (b11, d11).
- Mood prompting in LLMs: see section 6.

**Moderators found.**
- Prior training or an earlier attempt (a07, a09).
- Task type: rule-finding tasks (number reduction, logic game) respond; classic insight problems and riddles do not (b26).
- Baseline difficulty: with a 50% base rate the ceiling shrinks (a08).
- Age (b16), trait mindfulness (b23), dopamine marker (d02).
- Cue quality (a03, b13).
- Interactivity of the setting, and whether the new setting reveals the constraint (a15, d21).

**Interventions that worked (human).** Short undemanding filler on divergent tasks (a03, a12); quiet rest on number reduction (b03); a nap on rule-finding and analogy re-attempts (b05, d12); hands-on re-representation on the necklace problem (d03); focused breathing on flexibility (b11).

**Interventions that did not.** Distraction before choice (a13); targeted memory reactivation (d10); dream cueing (d09); pink noise (b09); 3-hour gap on magic tricks (b19); any break type on human-rated writing (d11); physical manipulation without constraint exposure (d21); sleep restriction (d07).

**Weak points in the base.** Small cells (14 to 66 typical); one task (number reduction) dominates; groups formed after the fact in Lacaux; the originating lab reviews its own work (a08); the classic 81% vs 38% break result confounds time on task (a16); several founding studies are only seen second hand (Segal, Subramaniam, Isen, Ashby, Dijksterhuis, Ritter 2012).

## 6. Language models

**No direct test exists.** About 30 arXiv queries across passes found no paper that gives a model a delay, a distractor or an induced mood on insight items and measures solving with matched compute (a27, b25, c27, d23). Absence is not proof; arXiv API, Semantic Scholar and OpenAlex were rate-limited in places.

**Closest studies and what they show.**

| Study | What it did | Result | Source |
|---|---|---|---|
| Sleep-time compute (Lin 2025) | Offline thinking on context before query | About 5x less test-time compute for equal accuracy; +13% GSM-Symbolic, +18% AIME; gain shrinks as questions get less predictable; plain scaling wins at high budgets on SWE-Features; no insight task | c01, c02, d13, d14 |
| ReMIND (Sato 2026) | High-temperature "dream" plus judge plus rewrite | Novelty up in 2 of 3 themes; pass rate below 50% in some settings; one LLM judge; no equal-cost sampling control | a24 |
| AhaPro (2026) | Rebus puzzles, 11 models, 400 puzzles | 7.7% to 60.2% of better states found mid-reasoning not adopted; fresh restart cut wrong retention to 25.0% and 9.1%; repair rose only to 18.3% and 15.9%; selection was the bottleneck (10 of 16) | c23, d15 |
| Only Connect Walls (2023) | RAT-like puzzles with red herrings | Humans about 80%; best model (GPT-4, 10-shot) 41-45% F1; without red herrings solved walls rose from up to 6 to up to 471 | c18 |
| Random remote inspiration (Liu 2026) | Cross-domain cues for 7 LLMs | Human gain; no average LLM gain; only top models with very distant sources | c21 |
| Semantic distance tests (Schapiro 2026) | RAT and others vs creativity | RAT validity +0.58 falls to +0.08 to +0.28 once general capability is controlled; Divergent Association Task best predictor of writing | c20 |
| CoUT (2025) | "Unconscious thought" prompt | Hidden reasoning with fewer steps: about 47.6% fewer tokens, similar math accuracy (94.28% vs 93.50% CoT on GSM8K and SVAMP). Token compression, not incubation | a25 |
| Pause tokens (Goyal 2024) | Learnable delay tokens | +18% SQuAD, +8% CommonsenseQA, +1% GSM8k at 1B; needs training | c03 |
| Reframing (Shin 2025) | 280 designers with LLM help | No significant gain in frame quality | a26 |

**Mood and emotional prompting.**
- Original EmotionPrompt: relative gains 8.00% to 115% (best stimulus per task); mean over stimuli nearly flat, GPT-4 falls (80.75 to 78.96) (c13).
- Independent replication on five models: +1% overall, chi2 = 0.11, p = .74; recomputing the original tables with mean over stimuli gave 4.42% on BIG-Bench and 2.58% overall, not 115% (c14).
- NegativePrompt: negative phrases also raise scores (12.89% and 46.25% best-of-stimuli), so valence is not the cause (c16).
- 2026: Encouragement +2.198% accuracy at best, anger -0.098%, with more sycophancy for positive cues (c17). Fixed emotional prefixes give small accuracy changes across six domains (d16). Reasoning-on weakens emotional appeals (d18). Long negative emotional narratives cut moral accuracy 12 to 31% (d18).
- Persona framing: very educated or uneducated user biography gave no significant change (chi2 = 1.64, p = .20; chi2 = 1.24, p = .27) (c15).
- Not tested: divergent creative output under mood prefixes.

**What changed results, by how much.** The benefit of offline compute depends on query predictability (c02, d13). A fresh restart changes wrong-candidate retention a lot and answer repair a little (d15). A summary prompt line changed date retention 3.05% to 62.39% (c11). Automated scoring can mislead: GPT-4 scores tracked a semantic-distance metric but not human ratings in McDaniel (d11).

**Memory-consolidation systems (author-reported).** SleepGate: 99.5% retrieval at depth 5 vs under 18% for five baselines, on a 793K-parameter toy model (c04). SCM: self-made benchmark (c06). LightMem: +7.7% to +29.3% QA accuracy, 38x or 20.9x fewer tokens (d22). LatentEvolve: up to +13.33% (d22). Offline recurrence: graph retrieval from about 10% to above 30% with 3-4 loops (c09). All need independent confirmation and none test stuck problems.

## 7. What our agent should take

Parts: G = guardrail, S = state, O = operator, memory = section 5 of SCHEMA. Status as defined at the top.

### Add now (established)

Nothing in this subfield justifies a new schema element. Items that confirm or sharpen what is already there:

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| A1 | Keep "incubation by distraction" in 4b. Add the new evidence: pooled g = 0.15 with asymmetry, large null replication, even the proponents concede. | 4b | [E] | a13, a14, a17, K10 |
| A2 | Do not add sleep, nap or dream steps. Sleep effects are task-specific and several preregistered or larger tests are null. | 4b | [E] | b06, b07, d07, d08, d09, d10, K05 |
| A3 | Do not add mood, persona or emotional prefixes. Independent replication about +1%; negative phrases help too; reasoning models are less moved; doubt wording adds -1.43 to +2.59 points beyond a plain check. | 4b | [E] | c14, c16, d16, d17, d18, K12 |
| A4 | Keep "fresh context per attempt" and "list excluded wrong candidates" as the machine form of forgetting fixation. Already S3. | S3 | [S] (human basis [C]) | a04, d15, K18 |
| A5 | Any scaffold test must match total tokens, because the classic big break effect confounded time on task. | G7 | [E] | a16 |
| A6 | If notes are summarised for memory, name numbers and dates in the summary prompt and keep the original text beside it. | memory | [S] | c11, c08 |
| A7 | Do not credit a restructuring step by a change in representation alone; require a solve gain. | G3 | [S] | d08 |
| A8 | Do not rely on an LLM judge alone to score creative gains; it tracked a cheap metric, not humans, in one study. Use code or human checks. | G5, G8 | [S] | d11 |

### Test first (not established; see UNKNOWNS.md)

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| T1 | Equal-token off-task step between two solving attempts vs continuing. | O (new rest/shift step at S6) | [C] | a01, a03, K01, K23 |
| T2 | Fresh restart with wrong candidates excluded, plus an explicit commit/adopt step. | S6, S4 harvest | [S] | c23, d15, K18 |
| T3 | Delayed retry of earlier failed items with notes from the first attempt. | memory, S9 | [S] | b02, d12, K08 |
| T4 | Sleep-time notes before queries vs equal tokens at query time, on predictable and unpredictable follow-ups, and on insight items. | memory, O | [E] for math, untested for insight | c01, d13, K14, K22 |
| T5 | Low-demand diverge step (high-temperature, low-evaluation sampling) vs focused re-read, for open mode. | O (diverge step) | [C] | a12, b11, d11, K09 |
| T6 | Constraint-exposing re-representation vs format change with no new information. | O6 | [C] | d03, d21, K19, K25 |
| T7 | Remote-cue injection on RAT-style items. | O7, S3 | [E] that unaided cues rarely help LLMs; contested for gated cues | c21, K17 |
| T8 | Mood or emotional prefix on divergent outputs, with plain-check and length-matched filler arms. | G (framing) | [C] | c13-c17, d16, d17, K12, K13 |
| T9 | Gist-compressed memory vs truncation at equal context. | memory | [S] | c11, d22, K15 |

## 8. Concrete tests on our bench

All arms use equal total tokens including setup (G7). Use paired items, at least three seeds, and a code-checkable answer wherever possible. Report per-model results; effects flipped sign across models in several 2026 studies (d17).

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 off-task break | RAT items, matchstick and rule-discovery items where plain pass rate is 20-60% (avoid ceiling: Verleger 2013, a08) | (a) attempt, neutral side task of fixed length, retry; (b) attempt, continue at same token total; (c) attempt, fresh restart with no side task | Solve rate on items unsolved after the first attempt | Near zero to small (d about 0.1-0.3); human mean is 0.29 and LLM has no fatigue to recover. Fresh restart (c) may beat both by dropping fixation |
| T2 commit step | Rebus or puzzle items with detected better states mid-trace | (a) trace as is; (b) fresh restart with excluded list; (c) restart plus code selector choosing among rollouts; (d) explicit adopt-or-reject check | Adoption rate of better states; final accuracy | (d) raises adoption (AhaPro non-adoption 7.7% to 60.2%); repair gain small unless selector is by code |
| T3 delayed retry | Items failed in first pass | (a) retry cold; (b) retry with a one-line lesson from the first attempt; (c) retry after an unrelated block of items | Solve rate on retry | (b) above (a) by a few points; (c) equals (a) |
| T4 sleep-time notes | Same context, 3 predictable and 3 unpredictable follow-up questions; plus RAT-style items drawn from the context | (a) precomputed notes then answer; (b) same total tokens spent at query time | Accuracy; tokens | Predictable: (a) wins as in c01. Unpredictable and insight: (a) equals or loses (d13) |
| T5 diverge step | Unusual Uses and open-mode items | (a) high-temperature free generation then code selection; (b) focused re-read; (c) plain best-of-N at equal draws | Distinct valid ideas per 1,000 tokens (code-measured), blind human check | (a) equals (c); neither beats (b) on accuracy tasks |
| T6 re-representation | Items with a hidden constraint (matchstick, pencil-type) | (a) restate all constraints in a table; (b) reformat with no new information; (c) retry as is | Solve rate | (a) above (b); (b) equals (c) (d21) |
| T7 cue injection | RAT items with a relevant cue, a misleading cue, a random far cue, none | Four cue arms at equal tokens | Solve rate | Relevant helps, misleading hurts, random far about zero (c21, a03) |
| T8 mood prefix | Divergent tasks and accuracy tasks | (a) plain; (b) positive emotional prefix; (c) negative prefix; (d) plain "check your work"; (e) neutral filler of the same length | Mean over stimuli, not best per task; chi-square | All within about 1-2%; (b) = (c) = (e); any gain disappears against (d) (c14, d17) |
| T9 gist memory | Long-run tasks with dates and numbers | (a) gist-compressed with a numbers-and-dates line; (b) truncation; (c) full context | Recall of facts, temporal accuracy | (a) above (b); temporal loss unless prompt names dates (c11) |

Controls for all tests: per-item pass rate in code, no LLM judge on its own for creative output, report variance and sign per model.

## 9. What does not transfer, and why

- **Sleep stages.** Nothing in an LLM maps to N1, N2, SWS or REM. A "light loosening" step has no human basis: the N1 result is one lab and the preregistered neighbour favoured N2 (d06).
- **Fatigue and rest.** An LLM does not tire within a task, so the rest account has nothing to recover.
- **Mood as a preparatory brain state.** The ACC account (d01) is about attention before a problem. A prompt does not create it. Valence is not the active ingredient in LLM prompts (c16).
- **Dopamine baseline moderators.** No LLM baseline to target (d02).
- **Spontaneous unconscious work.** An LLM computes only when tokens are generated. Hidden reasoning (CoUT) is compression, not incubation (a25).
- **Dream and TMR cueing.** No firm human gain in solving (d09, d10).
- **Weight-update sleep** (Sleep, GAPT, offline recurrence). Needs training; outside our no-training rule (c07, c09, c12).
- **Durations.** Human 4 or 12 minutes has no counterpart; matching "time" is meaningless, only tokens count (a05).
- **Divergent-task gains in a single person.** The effect is on idea sets, which sampling many fresh drafts already covers (G12).

## 10. Open questions

1. Does an equal-token off-task step beat continuing on LLM insight items? Untested after about 30 queries (K23).
2. Does sleep-time compute help on insight or unpredictable follow-ups? It fails by design as predictability falls (K22).
3. Is the Lacaux N1 effect real? No independent same-task replication (K07, K21).
4. Segal 2004 and Subramaniam 2009 full numbers: cell sizes, effect sizes, replications of the mood-ACC link (K03, K20).
5. Do 2015-2025 registered reports on mood and insight exist? None found (d19, d20).
6. Does a commit step raise adoption of better states, and by how much at equal tokens? (K18)
7. Does constraint-exposing re-representation transfer to LLMs? (K25)
8. Are mood prefixes null on divergent creative output of current frontier models? (K12)
9. Do gist-compression memories hold on independent benchmarks? (K15, K26)
10. Is the 20% to 60% sleep effect on number reduction an artefact of the task's sudden-rule structure?

## 11. Sources

Marked [V] = page or PDF text opened (abstract-level reads noted); [M] = snippet or search summary only.

**Human, incubation and break**
- Sio and Ormerod 2009 meta-analysis [V] https://gwern.net/doc/psychology/writing/2009-sio.pdf
- Segal 2004 [M, via meta-analysis table, Gilhooly 2016 and snippet] https://www.researchgate.net/publication/233226632_Incubation_in_Insight_Problem_Solving
- Gilhooly 2016 review [V] https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2016.01076/xml
- Baird et al. 2012 [M, abstract] https://pubmed.ncbi.nlm.nih.gov/22941876/
- Teng and Lien 2022 [V] https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0267187&type=printable
- McDaniel, Habibi and Kaplan 2025 [V] https://pmc.ncbi.nlm.nih.gov/articles/PMC12241419/
- Ritter and Dijksterhuis 2014 [V] https://www.frontiersin.org/articles/10.3389/fnhum.2014.00215/pdf
- Henok et al. 2018 [V] https://pmc.ncbi.nlm.nih.gov/articles/PMC6994426/
- Physical interaction with insight problems, J Intell 2026 [M, abstract] https://doi.org/10.3390/jintelligence14050082
- Nieuwenstein et al. 2015 [V] https://www.cambridge.org/core/services/aop-cambridge-core/content/view/A31405A97BC221C10153E9CF78A94DB6/S1930297500003144a.pdf
- Nieuwenstein and van Rijn 2012 [V] https://www.cambridge.org/core/journals/judgment-and-decision-making/article/unconscious-thought-advantage-further-replication-failures-from-a-search-for-confirmatory-evidence/876C6081F70DCDBABAF789080FBEFE2C
- Dijksterhuis and Strick 2016 [M] https://journals.sagepub.com/doi/abs/10.1177/1745691615615317
- Dijksterhuis 2004; Dijksterhuis and Nordgren 2006; Strick et al. 2011; Wallas 1926; Mednick 1962 [M, cited second hand]
- RAT systematic review 2000-2019 [V] https://www.frontiersin.org/articles/10.3389/fpsyg.2020.573432/pdf

**Human, sleep**
- Wagner et al. 2004 [V] https://pages.ucsd.edu/~achiba/SleepInsightWagnerNature04.pdf
- Verleger et al. 2013 [V] https://doi.org/10.5709/acp-0143-8 and https://pmc.ncbi.nlm.nih.gov/articles/PMC3902672
- Cai et al. 2009 [M, abstract] https://pubmed.ncbi.nlm.nih.gov/19506253/
- Lacaux et al. 2021 [V] https://pmc.ncbi.nlm.nih.gov/articles/PMC8654287/
- Lowe et al. 2025 [V] https://pmc.ncbi.nlm.nih.gov/articles/PMC12200826/
- Craig, Ottaway and Dewar 2018 [M, abstract] https://pubmed.ncbi.nlm.nih.gov/30388441/
- Beijamini et al. 2014 [V] https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0084342&type=printable
- Beijamini et al. 2021 [V] https://pmc.ncbi.nlm.nih.gov/articles/PMC7965947/
- Schonauer et al. 2018 [V] https://www.frontiersin.org/articles/10.3389/fnhum.2018.00072/pdf
- Holda et al. 2020 [V] https://www.frontiersin.org/articles/10.3389/fpsyg.2020.00559/pdf
- Vickrey and Lerner 2023 [V] https://www.frontiersin.org/articles/10.3389/fnhum.2023.1302836/pdf
- Horowitz et al. 2023 [V] https://www.nature.com/articles/s41598-023-31361-w.pdf
- Debarnot et al. 2017 [M, abstract] https://pubmed.ncbi.nlm.nih.gov/28219752/
- Motomura et al. 2026 [V] https://pmc.ncbi.nlm.nih.gov/articles/PMC13366970/
- Bieth et al. 2026 [V] https://pmc.ncbi.nlm.nih.gov/articles/PMC13542217/
- Konkoly et al. 2026 [V] https://pmc.ncbi.nlm.nih.gov/articles/PMC12875123/
- Westerberg et al. 2025 [V] https://pmc.ncbi.nlm.nih.gov/articles/PMC12215219/
- Ritter et al. 2012 [M, cited second hand]

**Human, mood**
- Subramaniam et al. 2009 [M, abstract] https://pubmed.ncbi.nlm.nih.gov/18578603/
- Baas, De Dreu and Nijstad 2008 [M, abstract] https://pubmed.ncbi.nlm.nih.gov/18954157/
- Davis 2009 [M, search-result abstract] https://www.sciencedirect.com/science/article/abs/pii/S074959780800054X
- Akbari Chermahini and Hommel 2012 [V] https://pmc.ncbi.nlm.nih.gov/articles/PMC3505842/
- Isen, Daubman and Nowicki 1987; Ashby, Isen and Turken 1999 [M, cited second hand]

**LLM and AI**
- Lin et al. 2025 Sleep-time Compute [V, full text] https://arxiv.org/abs/2504.13171
- Goyal et al. 2024 pause tokens [V] https://arxiv.org/abs/2310.02226
- Xie 2026 SleepGate [V] https://arxiv.org/abs/2603.14517
- Shinde 2026 SCM [V] https://arxiv.org/abs/2604.20943
- Behrouz et al. 2026 Language Models Need Sleep [V] https://arxiv.org/abs/2606.03979
- Lee et al. 2026 Do Language Models Need Sleep? [V] https://arxiv.org/abs/2605.26099
- Kyrkewood 2026 gist compression [V] https://arxiv.org/abs/2608.11775
- Yu 2025 GAPT [V] https://arxiv.org/abs/2505.08727
- Sato 2026 ReMIND [V] https://arxiv.org/abs/2601.07121
- CoUT 2025 [V] https://arxiv.org/abs/2505.19756
- Shin et al. 2025 reframing [V] https://arxiv.org/abs/2503.01631
- Li et al. 2023 EmotionPrompt [V] https://arxiv.org/abs/2307.11760
- Vaugrante et al. 2024 [V] https://arxiv.org/abs/2409.20303
- Wang et al. 2024 NegativePrompt [V] https://arxiv.org/abs/2405.02814
- Patel et al. 2026 emotional intensity [V] https://arxiv.org/abs/2604.07369
- Zhao et al. 2026 emotional framing [V, abstract] https://arxiv.org/abs/2604.02236
- Ahuja et al. 2026 DoubtBench [V, abstract] https://arxiv.org/abs/2611.37318
- Influence audits and BreakingBad 2026 [V, abstract] https://arxiv.org/abs/2602.22831
- Li et al. 2024 EmotionAttack [V, abstract] https://arxiv.org/abs/2312.11111
- Alavi Naeini et al. 2023 Only Connect Walls [V] https://arxiv.org/abs/2306.11167
- Schapiro et al. 2026 semantic distance [V] https://arxiv.org/abs/2605.13450
- Liu et al. 2026 cross-domain mapping [V] https://arxiv.org/abs/2603.19087
- Yang et al. 2026 CREATE [V] https://arxiv.org/abs/2610.18569
- Guo et al. 2026 AhaPro [V] https://arxiv.org/abs/2611.31268 and https://arxiv.org/html/2611.31268
- Sleep-Time Training, Proactivity-Gym, LightMem, LatentEvolve [V, abstract] https://arxiv.org/abs/2611.39784
- Park et al. 2023 Generative Agents [M] https://arxiv.org/abs/2304.03442
- Ben-Zion et al. 2025 state anxiety [M] https://www.nature.com/articles/s41746-025-01512-6
- Search notes: a27, b25, c27, d23 (https://export.arxiv.org/api/query; https://arxiv.org/search/?query=incubation+LLM)

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 7 established claims: 5 confirmed as written, 2 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **B01.09-K05** (now contested: a source does not say this). Schonauer (N=77), Holda (N=39), Motomura (N=27, BF 0.2-0.4) and Beijamini (62% vs 24%, N=42, no TMR gain) verify, but the Bieth 90-min nap figures (20% wake, 5% NREM, 11% REM, p=.36) appear in none of the listed evidence lines (the cited PMC12241419 is McDaniel et al. on writing) and I could not find the paper.
- **B01.09-K11** (now contested: a source does not say this). Akbari Chermahini and Hommel 2012 verified (N=81, 43/38, effect only in low eye-blink-rate group), but the headline numbers (positive r=.15, negative r=-.03, Davis 2009 d=.52 over 62 studies, activating moods best, fear lowers flexibility) are in none of the listed evidence lines and I could not open the Baas 2008 or Davis 2009 abstracts; Subramaniam 2009 page was blocked.
- **B01.09-K10** (now single-source: only one opened source, code check).
- **B01.09-K16** (now single-source: only one opened source, code check).
- **B01.09-K22** (now single-source: only one opened source, code check).
