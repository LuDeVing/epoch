# Slow-wave and REM roles: deep document

*Subfield B04.05. Evidence files in this folder: evidence_a-d.jsonl (ids a01-a27, b01-b25, c01-c26, d01-d23), claims.jsonl (K01-K23), critique.md. Status marks: [E] established, [S] single source, [C] contested. Written 2026-12-07.*

Overlap note. Targeted memory reactivation, spindles and ripples, and replay as such are covered in sibling subfields of B04 (01, 02, 03, 04, 10). Sleep-time compute and wake-sleep program libraries are covered in 01, 02, 10. This document keeps to the stage question: what slow-wave sleep (SWS) does, what REM does, how firm that is, and what the 2020-2026 machine work shows about a "faithful replay" step versus a "distorted or recombining" step.

---

## 1. What it is

The classic claim has two legs.

1. SWS (deep non-REM sleep) is the stage that stabilises declarative memory (facts, word pairs, events). The hippocampus replays recent traces, and they are redistributed to the neocortex.
2. REM sleep is the stage for procedural skill, emotional memory, and integration or gist. This leg is weaker and less settled.

The claim comes from the "dual-process" tradition (Plihal and Born 1997) and was later sharpened into the active system consolidation account (Born and Wilhelm 2012). That account has three parts: reactivation, selectivity, and qualitative change of the memory (a01, a24).

Where the field stands today, in one paragraph. The SWS-for-declarative leg has causal support (stimulation studies, cueing studies) but the effects are small and some replications fail. The REM leg has mostly correlational support. Human REM deprivation is largely null for simple declarative material. Meta-analyses find no general sleep advantage for emotional memory. The recent coupling meta-analysis treats the old clean split as outdated and talks about NREM oscillation coupling instead (b16).

Why it matters for our agent. The schema is a scaffold with no training. A "sleep" analogue for us would be an offline step between sessions or between problems. The stage question becomes a design question: should that step be (a) faithful replay and rewrite of notes (SWS-like), (b) recombination or noisy exploration (REM-like), (c) both in a fixed order, or (d) neither at all. The biology gives a hypothesis. The machine papers give mostly weak, small, single-group tests. Section 7 sorts what is safe from what must be tested.

---

## 2. History and theories in depth

### 2.1 Early split-night work

Plihal and Born (1997, d06): 20 healthy men. Early night sleep is rich in SWS. Late night sleep is rich in REM. SWS time was 5 times longer early than late, REM about 2 times longer late than early (p < 0.005). Paired-associate recall (declarative) improved more over early sleep. Mirror-tracing skill (procedural) improved more over late sleep. Wake controls were run in the same clock windows. Cortisol differed between windows but did not explain the memory effects. Only the abstract was read (a06, d06). The per-condition means were not recovered.

Wagner, Gais and Born (2001, a07): 3 h of early or late sleep against matched wake, men only, emotional versus neutral texts. Sleep beat wake overall (P < 0.02), but the benefit was substantial only after late REM-rich sleep (P < 0.005). Late sleep favoured emotional over neutral texts (P < 0.01). REM was about 3 times greater in late sleep. The effect was still visible years later (Wagner 2006, cited in a10). Abstract only was read.

The design flaw. Stage is confounded with time of night, time since learning, circadian phase and hormones (b01, a06). Later work tried to control some of this. The design stays correlational about stage.

### 2.2 Emotional trade-off

Payne, Stickgold, Swanberg and Kensinger (2008, a08, b09): negative objects on neutral backgrounds. After 30 minutes, negative objects were remembered at the expense of their backgrounds. After 12 h awake the whole scene decayed alike. After 12 h with sleep, negative objects were preserved and backgrounds were not. Group sizes from the 2012 follow-up: 30 min n = 40, 12 h wake n = 24, 12 h sleep n = 24. Sleep stage was not staged or manipulated, so this study itself does not show REM or SWS.

Payne, Chambers and Kensinger (2012, a09, opened full text): Experiment 1, overnight polysomnography, n = 27. Memory for negative objects correlated with REM minutes (r(27) = 0.57, p = 0.002) and REM percent (r(27) = 0.58) and with no other stage. Experiment 2: 24 h delay. Sleep First (n = 22) kept the object-by-valence effect, F(1,21) = 73.3; Wake First (n = 22) F(1,21) = 5.1. So sleep soon after learning locks in the salient core. The authors admit an interference account is still possible (a10).

### 2.3 Active system consolidation (Born and Wilhelm 2012)

Source: a01-a05, a24, a26. The two-stage model (Marr 1971; McClelland et al. 1995) says a fast store (hippocampus) learns quickly and a slow store (neocortex) learns slowly. During SWS, hippocampal traces are reactivated, with ripples nested in spindles nested in slow oscillations, and the cortex integrates them. Rat replay is seen almost only in SWS and very rarely in REM (a01).

Three claims: reactivation, selectivity, qualitative change.
- Selectivity (a03). Expected reward before sleep raised finger-tapping gain only for the rewarded sequence and only across sleep, not wake. Weakly encoded items gained more (Drosopoulos 2007, single lab).
- Quality change (a04). Number Reduction Task (Wagner 2004): after 90 practice strings and 8 h of sleep, more than twice as many people found the hidden shortcut as after wake. Insight effects carry replication questions covered elsewhere in the series.
- Cued reactivation (a05). Odor cues in SWS strengthen memory and make it resistant to interference (Rasch 2007; Diekelmann 2011), even in naps with no REM. The same cue during wake destabilises the memory.

The authors state that the role of REM is "presently obscure" (a26) and cite doubts (Siegel 2001; Wamsley 2010). They propose a sequential hypothesis: SWS does system consolidation, then REM stabilises the redistributed traces by synaptic consolidation (a02). Support is correlational. Rat data: the number of SWS periods followed by REM correlated with avoidance performance (b04).

### 2.4 Rival accounts

From Rasch and Born (2013, b01-b05) and Payne 2012 (a10):
- Passive interference reduction: any state with little new input helps declarative memory. Sleep is not special.
- Synaptic homeostasis (Tononi and Cirelli): sleep downscales synapses globally. Reactivation signs are metabolic by-products.
- Dual process: SWS for declarative, REM for procedural.
- Sequential hypothesis: SWS prunes, REM integrates.
- Overfitted brain (Hoel 2021, c05): dreams are corrupted input that fights overfitting. Predicts that memorisation is less hurt by sleep loss than generalisation is. No new experiment.

Two objections to a REM memory role (b03): species differ hugely in REM time (ferrets over 6 h/day, humans about 2 h) without obvious memory differences, and near-total REM suppression by antidepressants does not obviously impair human memory. The authors flag confounds (serotonin, crude species comparison).

### 2.5 Causal tests: boosting the slow oscillation

- Marshall et al. 2006 (a15, b10, d02): 0.75 Hz transcranial oscillating potentials in early NREM raised SWS, slow oscillations and slow spindle activity and improved hippocampus-dependent declarative retention. 5 Hz reduced slow oscillations and left memory unchanged. Only the abstract was available. The N and word-pair gain were not recovered (paywall). Treat the size as unknown.
- Ngo et al. 2013 (a16, b11, d03): click sounds timed to the slow-oscillation up state boosted oscillations, phase-coupled spindles and declarative memory. Out-of-phase sounds did nothing. Abstract only. Papalambros 2017 (read) quotes about a 26% improvement in word pairs over sham for the in-phase effect (a16).
- Papalambros et al. 2017 (a13, b12): 13 older adults (60 to 84), within-subject, one night each, 88 word pairs. Recall gain 9.2 (SE 2.1) words STIM vs 3.1 (1.8) SHAM, t12 = 2.6, p = .02. Percent gain 26.8% vs 5.7%, p = .016. Gain correlated with mean stimulation phase (r = .63, p = .02) and with slow-wave activity change (r = .64, p = .018). Total SWS time did not predict the gain (STIM r = .38). Whole-night SWA was unchanged and total SWS was lower on the STIM night. So a transient, event-locked change carried the effect.
- Ngo and Staresina 2022 (a18): cues at up states vs down states, N = 24. Overnight forgetting 5% (UP) vs 15% (DOWN), t(23) = 2.28, p = .032. Uncued items 12%. Spindle power UP > DOWN, t(22) = 2.64, p = .015. EEG re-instated the target image category after UP cues only.

---

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Early (SWS-rich) sleep helps word pairs more than late (REM-rich) sleep; late sleep helps mirror tracing | N = 20 men; SWS 5x longer early, REM 2x longer late (p < .005); recall means not recovered | Plihal and Born 1997 (a06, d06) | [E] for the direction (2 sources: split-night plus later cueing and stimulation); stage confounded with time of night |
| Late REM-rich sleep helps emotional over neutral text | sleep vs wake P < .02; late sleep P < .005; emotional vs neutral P < .01; REM 3x greater late | Wagner 2001 (a07) | [C] abstract only; not borne out in meta-analyses |
| REM minutes correlate with negative-object memory | r(27) = .57 (minutes), .58 (REM%), n = 27 | Payne 2012 (a09) | [C] correlational, small n |
| Sleep keeps negative objects, drops backgrounds | 30 min n = 40; 12 h wake n = 24; 12 h sleep n = 24; Sleep First F(1,21) = 73.3 vs Wake First 5.1 | Payne 2008, 2012 (a08, a09) | [S] stage not manipulated; interference account open |
| No general sleep advantage for emotional memory | 31 studies, 36 datasets; negative vs neutral: sleep d = .52 (k = 20, n = 785) vs wake d = .58 (k = 20, n = 739); positive: .22 vs .12; I2 = 62.1% | Lipinska 2019 (a11) | [E] meta-analysis of the claim |
| Emotional effect shows up only under some conditions | free recall d = 1.79 (n = 269) vs recognition .85 (n = 152); male-only d = 1.08 (n = 128) vs mixed .50 | Lipinska 2019 (a12) | [C] post-hoc-like subgroups |
| Recognition meta-analysis: no sleep-specific emotional advantage | N = 1059; sleep vs wake k = 22 n.s.; with estimated wake parameters k = 34 the advantage is larger in wake; REM vs SWS 8 studies favour REM | Schafer 2020 (b08) | [E] for null in general; REM vs SWS narrow |
| Selective REM deprivation leaves emotional picture memory intact | N = 29; REM 11.9% to 1.4% (4.8 vs 57.8 min); deprivation main effect F(1,27) = .003, p = .816; sleep vs wake F = 6.52, p = .017 | Morgenthaler 2014 (b06) | [E] with Lipinska; small N, between groups |
| REM deprivation spares simple verbal declarative memory | about 9 studies null, 2 positive with complex material | Rasch and Born 2013 (b02) | [E] |
| Slow-oscillation tDCS boosts memory | 0.75 Hz helps, 5 Hz does not; N and sizes not recovered | Marshall 2006 (a15, d02) | [C] direct null replication (below) |
| tDCS replication fails | N = 12; active +3.1 vs sham +3.8 words | Sahlem 2015 (d01) | [S] square wave, tiny N |
| Phase-locked auditory stimulation boosts word-pair recall in older adults | N = 13; +9.2 vs +3.1 words; 26.8% vs 5.7%; r = .63 with phase | Papalambros 2017 (a13, b12) | [C] small, one night |
| Up-state cues beat down-state cues | forgetting 5% vs 15%, t(23) = 2.28, p = .032; N = 24 | Ngo and Staresina 2022 (a18) | [S] p near .03 |
| CLAS pooled effect is small | 10 studies, 11 experiments, 177 participants: g = .25 (p = .07); young g = .31; phase-locked g = .36; young plus phase-locked g = .44 (p = .01, 6 experiments) | Meta-analysis 2021 (b13) | [C] fragile, subgroup dependent |
| CLAS replications that failed | N = 12 and N = 19: BF10 .302, .299, .249 (95% power for a moderate effect); N = 34 home CLAS: no Group x Session effect | Henin 2019 (d04); Baldassarri 2026 (d05) | [E] that the physiology changes without a reliable memory gain |
| CLAS in early Alzheimer disease | N = 37, dz = .42, p = .04 | Lopez-Larraz 2026 (d07) | [S] abstract only, borderline |
| Odor cueing in SWS works without low acetylcholine | N = 29 (14 and 15); placebo 63.65% vs 48.97% (d = .77); physostigmine 63.71% vs 54.91% (d = .27, n.s.) | Klinzing 2017 (a17) | [S] |
| SO-spindle coupling predicts retention, weakly | 23 studies, 297 effects; phase r_z = .07 [.01, .13], BF10 = 58.35; strength .08 [.02, .15], BF10 = 111.04; coupling percentage -.03, BF10 = .38; no publication bias | Ng 2025 (a19, b14) | [S] one meta-analysis; correlational |
| SWS vs N2 is not separated | stage BF10 = .70; night vs nap BF10 = .33; fast vs slow spindle BF10 = 11.39 | Ng 2025 (b17, a20) | [S] inconclusive |
| Sleep helps insight and rule finding | more than 2x as many finders after sleep (Wagner 2004) | Born and Wilhelm 2012 (a04) | [C] review summary; group sizes not given |
| ML: faithful NREM-like replay carries most retention | WSCL Tiny-ImageNet final accuracy: wake 4.70; +REM 25.68; +NREM 27.61; both 35.68 | Sorrenti 2024 (c08) | [E] for replay in vision nets (with a21, b24, c07) |
| ML: sleep replay recovers old tasks | CIFAR-10 44% vs 19%; Inc. MNIST rehearsal 79.91 to 86.47 with SRC; gain vanishes at large buffer (K = 2000: 92.9 vs 92.7) | Tadros 2022 (a21, b24) | [E] in small image nets |
| LLM agent: corrupting replay never helped | 30 runs; detail corruption at 40%: recall 76% to 60%; random text filtered (0 +/- 2 points) | Zou 2026 (c01, c02) | [S] one model, 3 histories |
| Offline pre-computation lowers test-time cost | about 5x less test-time compute at equal accuracy; +13% and +18%; 2.5x lower cost per query | Lin 2025 (b20, d21) | [S] one group; math sets |
| Cross-domain recombination in fine-tuning | +5.64 +/- 2.31 pp at r = 256 (5/5 seeds); shuffled +1.74; r = 128 null (+1.17); 70B null (+.51, +.41); Mistral-7B -4.29; in-context 671B -9.2 pp | Zahn 2026 (c09, d09-d12) | [C] |
| Raw evidence is nearly all the gain in multi-session agent memory | none 21/180; verbatim 82/180; typed plus raw 83/180; Mem0 97/180 | DreamBench-SWE (d13) | [S] |
| Mild dedup keeps accuracy; aggressive merge destroys it | raw RAG 78.4; dedup 76.8; adaptive-10K 57.0; aggressive 48.4 | Kerestecioglu 2026 (d16) | [S] |
| Gist compression drops exact dates | temporal preservation 3.05%, fixed to 62.39%; +.314 on temporal questions (n = 315); salience-tiered .468 vs truncation .171 | Kyrkewood 2026 (d17) | [S] |
| Offline passes pay only when the online window is too short | no sleep advantage when task fits in local memory; GSM-Infinite op8 .124/.168/.230 at N = 1/2/4 | SHARP (d15); Lee 2026 (d08) | [E] (3 sources, all non-LLM-agent or small) |

---

## 4. Mechanisms and models

This section is written so an engineer can build the pieces. Each block says what to implement and what is known about its value.

### 4.1 Two-store model with offline transfer (Born and Wilhelm; McClelland)

- Fast store: raw session log (verbatim events, tool outputs, answers). Fast to write, never edited.
- Slow store: curated notes, rules and lessons, written only during an offline pass.
- Offline pass (SWS-like): read the fast store with no new task input. For each item, decide: keep (rewrite into notes), merge with an existing note, supersede an old note, or drop. Write the result to the slow store.
- Selection rule (a03): items tagged as relevant to a future task get priority. The tag must come from code (task type, expected re-use, failure count) and not from the model's feeling.
- Evidence for value. Raw logs matter more than the rewrite (d13: verbatim 82/180 vs typed plus raw 83/180). The rewrite pays when the context exceeds the window or later queries are predictable (d08, d15, d21).
- Therefore: keep the raw log as ground truth and treat the notes as an index (see 7).

### 4.2 Closed-loop timing (Ngo 2013; Papalambros 2017; Ngo and Staresina 2022)

- Biological version. Detect the slow-oscillation up state online. Deliver a cue in a window of about 340 degrees phase (target; up-state peak 360). Five pulses ON, then pause OFF. Cue at the down state gives no benefit and may hurt (forgetting 15% vs 5%; uncued 12%).
- Machine analogue to implement. Replay a note only when its context is active: the current task matches the note's class, or the retrieval trigger fires. Measure retention of the note under aligned and mismatched replay.
- Known value. Zero LLM tests. A scheduling comparison (token threshold vs idle window) was "near-identical" with no table (d18). REALM use-triggered rewrite gave +2.01 (LoCoMo) and +2.13 (LongMemEval) (d20). Biological phase effects themselves have a failed replication (d04, BF10 .249).

### 4.3 Targeted memory reactivation as a cue-bound replay (a05, a17)

- Biological version. Tie a cue (odor or sound) to material at learning. Re-present the cue in SWS. Benefits are larger for items the cue was tied to. Done in wake, the cue destabilises the memory.
- Machine analogue. Tag items at write time. During the offline pass, replay only tagged items (or tagged first) and compare with untagged items at equal tokens.
- Known value. None in LLMs. Human effect: 63.65% vs 48.97%, d = .77, N = 29 (a17).

### 4.4 Interference reduction and downscaling (Tononi and Cirelli; Bazhenov 2026; SleepGate)

- Biological reading. Weaken most synapses so that overlapping traces separate.
- Network version (SRC; d23). After training on a new task, run an offline phase with noisy input and local Hebbian updates in a spiking-converted net. Most synapses weaken. One sleep after 2 to 5 tasks recovers old-task accuracy. More tasks before sleep lower the mean (CIFAR-10 drops sharply from 2 to 3 tasks).
- Memory version. SleepGate (b21, d22): tag conflicting KV entries, forget stale entries, merge survivors. 4-layer, 793K-parameter transformer: 99.5% retrieval at interference depth 5 and 97.0% at depth 10. Five baselines (full cache, sliding window, H2O, StreamingLLM, decay-only) stayed under 18%. Decay-only gave about 12.5%. Needs training. Forgetting vs merging was not isolated.
- Prompt-level version. When a new fact supersedes an old one, code marks the old note "superseded" and removes it from retrieval. Dedup shrinks the store with little accuracy change (76.8 vs 78.4). Aggressive merging fails (48.4).

### 4.5 Faithful replay vs generative replay (WSCL, Robinson, van de Ven)

- NREM-like: replay stored real samples (veridical). WSCL ablation says this carries the most retention (27.61 vs wake-only 4.70).
- REM-like: replay generated or unrelated data. In WSCL "REM" is exposure to out-of-class images and adds an additive gain (35.68 with both) and the main forward-transfer boost (11.89 with REM alone vs -0.67 with NREM alone, 8.60 combined).
- Labels differ by paper. In Robinson 2022 (c07) the "REM" stage is generative replay of earlier tasks, and without it earlier-task accuracy collapses. Brain-inspired replay (a22) replays hidden representations and scales to CIFAR-100 without stored data. Machine "REM" is not one thing: noise, generative replay, cross-domain mixing, high temperature.

### 4.6 Wake, NREM, REM as control phases (Phasor Agents, Trappe 2026)

- Wake tags. NREM commits safely under a weight-norm budget. REM replays for planning.
- Results (c12-c14): stable-regime score 0.92 vs 0.55 wake-only (+67%). REM replay in a maze: success 43.0% to 88.5% in the seen region. Phase-scramble drops unseen-region success 54.1% to 8.8%. Dyna-Q beats it (99.98% seen, 91.6% unseen). REM-only best for reversal learning (288.2 vs 313.4 trials, 8% faster) and latent learning (39.4 +/- 11.3% vs 6.5 +/- 3.4% wake-only). Adding NREM reduced reversal benefit because NREM consolidates the old mapping. Coherent consolidation +12.7% retention vs +6.9% for phase-scrambled (n = 30, p = .016), same update budget.
- Lesson. Extra offline compute alone is not the benefit. Structure and order matter. Stabilising a belief can block updating after the world changes.

### 4.7 Recombination loops (Discovery by Dreaming; ReMIND)

- Discovery by Dreaming (c09-c11, d09-d12): REM as cross-domain recombination, NREM as within-domain rehearsal. Neural arm: LoRA fine-tune on cross-domain pairs. Symbolic arm: replay knowledge objects from distant fields through an LLM pass and look for bridges. Within-domain rehearsal was null (-1.8 +/- 4.4 pp, n = 3x150, p > .30). Symbolic arm: 5 of 5 real domain pairs judged genuine vs 0 to 1 of 5 random pairs (Fisher p <= .05). Capability scaling on a genuine-novel task: Haiku 0/15, Sonnet 4/15, Opus 8/15.
- ReMIND (c15, c16): wake (temperature 0), dream (temperature 1, 3 or 10), judge (filter), rewake (consolidate). 11 of 19 configurations had a significant overall novelty gain on Periodic Tarot. No clear gain on Aperiodic Craft. Novelty judged by gpt-5.2. Dream outputs that failed the judge were skipped, which inflates the dream-stage gain. Nemotron best in the wake role; Gemma no effect in any role.
- Both rely on LLM judges. G8 says novelty is judged by running, not by a model's opinion.

### 4.8 Offline recurrence before cache clear (Lee 2026; SHARP)

- Lee (d08): a hybrid model runs N offline recurrent passes to write fast weights before the attention cache is cleared. Rule-110 at same token budget: no loop about 10%, 2 loops about 20%, 3 or 4 loops over 30%. GSM-Infinite on Ouro 1.4B, 3 seeds, N = 1/2/4: op2 .678/.841/.842, op4 .768/.886/.923, op6 .281/.414/.530, op8 .124/.168/.230. Short window L = 512: .596 to .905. First extra pass gives most of the gain on easy items.
- SHARP (d15): offline accelerated replay (SWS-inspired) helps text8 bits-per-char only when needed context exceeds the local memory span. Too much acceleration degrades. Update threshold 1e-3 to 1e-2 best. Both are trained architectures, not prompt-only scaffolds.

### 4.9 Sleep-time compute (Lin 2025)

- Pre-process a known context offline into likely inferences. At query time, answer from the pre-processed context.
- Results (b20, d21): about 5x less test-time compute at equal accuracy; +13% (GSM-Symbolic) and +18% (AIME) when scaling sleep-time compute; 2.5x lower cost per query at 10 queries per context. Stateful AIME has 60 questions. At the largest test-time budgets, the test-time-only baseline slightly wins. Gain grows with query predictability. Benefit is lower when queries are hard to predict.

---

## 5. What holds up

### 5.1 Human biology

Holds up.
- Sleep beats wake for declarative retention in many designs (Morgenthaler: F(1,27) = 6.52, p = .017; Plihal and Born; Payne). [E]
- SWS-linked NREM oscillations relate to retention, weakly: r_z about .07 to .08 with Bayes factors 58 and 111 (b14). Frontal phase quadratic effect r = .26. Correlational. [S]
- Cueing in SWS helps (a05, a17). [S] on numbers; consistent across Rasch 2007, Diekelmann 2011, Klinzing 2017.
- SWS is not special chemically: cueing works under physostigmine (a17), though that arm is partial because physostigmine also cut slow-oscillation power.

Does not hold up, or is contested.
- Stimulation memory gains. Pooled g = .25 (p = .07). Direct nulls: Sahlem 2015 (active +3.1 vs sham +3.8 words, N = 12); Henin 2019 (BF10 .249 to .302, 95% power); Baldassarri 2026 (N = 34, no Group x Session effect); also Schneider 2020 and Diep 2021 listed as nulls in d05. The authors of b13 judge evidence insufficient for commercial devices. Henin notes positive but smaller effects from Ong 2016 and others (d04).
- Emotional selectivity of REM. Meta-analyses find no sleep over wake advantage (d = .52 vs .58). Morgenthaler found REM deprivation left it intact. Hu 2006 and Groch 2011 found the benefit only for high-confidence answers (b07). Lewis 2011 found context memory decayed less overnight.
- REM for declarative memory. About 9 null deprivation studies (b02).
- SWS vs N2 specificity. BF10 .70, inconclusive (b17).
- Sequential SWS-then-REM. Correlational in rats (b04). [E] that it is unproven.

Moderators that appear in the data.
- Free recall larger than recognition (d = 1.79 vs .85, a12).
- Sleep-deprivation controls inflate emotional effects (d .80 vs .56, a11).
- Male-only samples larger (d = 1.08 vs .50).
- Scoring rule (high-confidence only, b07).
- Age: older adults lose SWS and have over 40% fewer frontal spindles (b15). Stimulation helped older adults (Papalambros) and early AD (dz = .42). Age moderator after excluding older adults BF10 = 5.51 (b15).
- Phase accuracy (r = .63 with gain) and spindle speed (fast better than slow; BF10 = 11.39).
- Stimulation frequency (5 Hz reversed the effect, b18).

Interventions that worked: phase-locked auditory pulses in older adults (+9.2 vs +3.1 words); up-state cues (5% vs 15% forgetting); odor cues in SWS (63.65% vs 48.97%).
Interventions that did not: square-wave tDCS (Sahlem); closed-loop auditory stimulation in young adults (Henin; Baldassarri); down-state cues (no benefit, possibly harm); 5 Hz stimulation.

### 5.2 Machine work

Holds up (replicated across several groups, in small networks).
- A faithful replay stage supplies most retention in continual learning (WSCL, SRC, Robinson, van de Ven). [E]
- Offline passes pay only when the online window is too short (SHARP, Lee, sleep-time compute). [E]
- Distorted replay does not help a pretrained LLM that can detect noise (Zou 30 runs). [S] but consistent with the shuffled control in Zahn.

Does not hold up, or is not tested.
- REM-like recombination as a general gain. Zahn's headline needs LoRA rank >= 192, is judge-dependent (+5.64 Qwen-judged vs +3.54 Sonnet-judged, kappa .229), null at r = 128 and at 70B/72B, negative on Mistral-7B, and negative in-context on a 671B model (-9.2 pp). Shuffled-pair control +1.74. The "p = .0055" figure was not re-checked.
- REM step in agent memory. SCM: no REM leaves recall at 22/22 and long-term-memory size 24 to 26 (c17). Self-reported tests are tuned on the test set, a bug fix moved noise removal from 0% to 90.9%, zero variance over five seeds.
- Typed rewrite over raw evidence. DreamBench-SWE: no component ablation changed the result; removing contradiction repair even went up (88/180 vs 80/180 typed-only).
- Phasor Agents: a plain tabular replay (Dyna-Q) beats the oscillatory agent.
- Affect or salience re-ranking. Conflict-critical retrieval .933 vs .500 and .667, but human ratings not significant (+.22 SD) and no task success measured.

Caveats on the whole machine literature (critique.md): almost all are 2026 preprints from single groups, small models, 3 to 10 seeds. None tests a faithful rewrite against the same tokens spent on longer test-time thinking in multi-session tasks. Sleep-time compute is the nearest.

---

## 6. Language models

### 6.1 No LLM study runs the human paradigms

No study found runs slow-oscillation timing, split-night, REM deprivation, or the Payne trade-off on an LLM (c22, c23; K16). Machine "sleep" is design inspiration, not a test of the biology. Coverage came from about 10 arXiv queries and a few web searches, so absence is not proof.

### 6.2 LLMs saturate human memory probes

Zou 2026 (c04): ordered-list recall 93 to 100%, fan-effect questions 96 to 100%. A missing DRM lure was labelled studied 0 times (humans 0.98 to 1.11 times the rate of real list words). Text memory is a veridical store and cannot produce false memories it never wrote. Cao, Schooler and Zafarani (c21): gpt-4.1 shows list-length, list-strength, fan effects and DRM-style false memory but no serial-position effect. Fan task accuracy .893 at fan 1 down to .740 at fan 20; hit rate .970 to .988. So human probes cannot serve as sleep-benefit measures in LLMs (K17). Use long-horizon recall with interference.

### 6.3 Text-memory agents with a nightly rewrite

- Zou 2026 (c01-c03): Claude Opus 5.5 agent, 10 simulated days on LongMemEval, 30 runs, about 1,990 USD, 20,323 calls. No corruption condition beat the clean rewrite on transfer. Detail corruption at 40% of turns: recall 76% to 60%. Random text: paired difference 0 +/- 2 points; 112 corruption notes vs 1 in the detail run. Questions with some answer turns corrupted: 79% correct (random, n = 57), 40% (detail, n = 67), 75% clean. Clean-rewrite run-to-run SD about 5 points. Lesson: the model rejects noise but stores plausible wrong detail as fact.
- DreamBench-SWE (d13, d14): 180 cells per condition. None 21/180 (.117); verbatim 82/180 (.456); typed plus raw 83/180 (.461); Mem0 literal 97/180 (.539). Original fold hybrid 95/180 vs raw 89/180, clustered p = .518. Ablations: typed-only 80/180; episodic-only 20/180; no retrieval gate 72/180; no counterfactual replay 77/180; no stale suppression 79/180; no contradiction repair 88/180; forced consolidation 70/180. Harmful-memory rate 0.000 in all conditions.
- LongMemEval memory (d16): raw RAG 78.4 [74.8, 82.0]; dedup-only 76.8; dedup plus reconsolidation 75.8; adaptive-25K 76.8; adaptive-10K 57.0; aggressive 48.4 [44.0, 52.8]. Preference recall 56.7 to 70.0 (+13.3 pp, not significant, 30 questions). VSCode issues dedup 97.2% retention precision.
- Sleeping Agent (d17): LoCoMo, 1501 questions per condition, Sonnet 4.6 answers, Haiku 4.5 compresses and judges. Salience-tiered gist .468 [.444, .495]; SWC-Full .379; sliding window .238; truncation .171; full context ceiling .706. Temporal questions: SWC-Full .156, anchor fix +.314 [.254, .375]. Scheduling: token threshold vs idle window near-identical, no table.
- REALM (d20): retrieval-driven reconsolidation, LoCoMo 73.96 to 75.97 (+2.01; multi-hop +4.97, open-domain +5.21), LongMemEval 62.98 to 65.11 (+2.13; preference +6.66, knowledge update +4.17).
- SCM (c17): 22/22 recall vs FIFO 8/22 and vector DB 19/22; 50 of 55 noise concepts removed. Tuned on its own tests.
- SleepGate (b21): small trained model; see 4.4.

Reading. Nearly all gain comes from having an external store with raw evidence. A rewrite adds little and aggressive rewriting hurts. Detail loss (dates) is the main failure and a one-sentence fix recovers most of it.

### 6.4 Offline compute for reasoning

Sleep-time compute (b20, d21): about 5x less test-time compute at equal accuracy, +13% and +18%, 2.5x cheaper per query across 10 queries per context. The test-time-only baseline wins slightly at the largest budgets. o1 showed limited gains. Claude 3.7 Sonnet averaged over 10 runs, others 3. Gap widens with query predictability. Sleep-time tokens are extra cost, so total-token parity is not what the Pareto plots show.

### 6.5 Fine-tuning and architecture papers

- Discovery by Dreaming: see 4.7 and the table. The base-model dependence: Llama-3.1-8B +5.64 (5/5 seeds), Qwen-2.5-7B +2.56 (9/9 cells positive), Mistral-7B -4.29 (0/9 positive), Llama-3.2-3B 5/9 positive (p = 1.0), Llama-3.3-70B +.51 and +.41 (null), Mixtral-8x7B +3.68 +/- 5.80 (CI crosses 0). Minimum detectable effect about 3 pp (8B) and 5 pp (70B/72B).
- Language Models Need Sleep (Behrouz 2026, b23): consolidation (Knowledge Seeding) then dreaming (RL-generated synthetic curriculum). Only the abstract-level claim was read; per-task numbers were not extracted.
- Lee 2026 and SHARP: see 4.8.
- ReMIND: see 4.7. Mixed model families helped (top configurations nqo, qoq, qoo). LLM-rated.

### 6.6 What changed results, by how much

| Change | Effect | Source |
|---|---|---|
| Keep raw evidence vs none | 21/180 to 82/180 | d13 |
| Typed rewrite on top of raw | +1/180 (null) | d13 |
| Aggressive merge vs raw retrieval | 78.4 to 48.4 | d16 |
| One-sentence temporal anchor in gist prompt | +.314 on temporal questions | d17 |
| Salience tier vs truncation at 4000 tokens | .468 vs .171 | d17 |
| Corrupted replay (plausible detail, 40%) | recall 76% to 60% | c02 |
| Cross-domain pairs vs shuffled pairs | +5.64 vs +1.74 pp | d12 |
| LoRA rank 128 vs 256 | +1.17 vs +5.64 | d09, d10 |
| Base model | -4.29 (Mistral) to +5.64 (Llama-8B) | d10 |
| In-context version, 671B | -9.2 pp | d11 |
| Offline loops N = 1 to 4 | op8 .124 to .230 | d08 |
| Sleep-time pre-compute | up to +13% and +18% | b20 |
| Use-triggered reconsolidation | +2.01 and +2.13 | d20 |

---

## 7. What our agent should take

Format: item; schema part; status; evidence ids.

### Add now (established)

1. **Keep the raw log as ground truth; any offline notes are an index over it, never a replacement.** Part: memory. Status [E] (two or more independent: d13 verbatim 82/180 vs none 21/180, d16 aggressive merge 48.4 vs raw 78.4, Zou c02 plausible errors stored as fact). Evidence: d13, d16, c02, a21.
2. **Offline rewriting must be faithful: code checks the rewrite against the source, no injected noise, no dream-style distortion.** Part: guardrail (extends G2 and G3, "replay only from real output"). Status [E] for faithful replay carrying the retention (c08, a21, b24, c07); [S] for the LLM noise result (c01, c02). Evidence: c01-c03, c08, c26.
3. **Protect exact values (dates, ids, numbers, names) during any compression.** Part: memory rule (a field list that code copies unchanged). Status [S] (d17 only, but the failure is large: 3.05% preserved) and consistent with Payne detail trade-off [C]. Treat as low-risk because it only keeps more, so add. Evidence: d17, a08, a09.
4. **Run an offline pass only when it can pay: the task exceeds the window, or later queries are predictable.** Part: G7 and G12 (spend by difficulty). Status [E]: SHARP d15, Lee d08, sleep-time compute d21, SRC gain vanishes at large buffer (b24). Evidence: d08, d15, d21, b24.
5. **Never consolidate a belief that the environment may have changed without a recheck (no "stabilise" step on stale rules).** Part: memory (S9 lessons are trusted only after help on two problems, already in schema). Status [S]: Phasor c13 (REM-only best for reversal; NREM-before-REM reduced the benefit). Weak, so only as a note on lesson expiry. Evidence: c13.
6. **Do not add a REM-like operator on the strength of biology.** Part: section 4b candidate row ("REM / dream recombination in prompts: no demonstrated gain"). Status [E] that the biology is unproven (K06, K09) and [C] machine; prompt-only recombination was negative on 671B (d11) and null on a second vendor. Evidence: a26, b02, b03, c17, c18, d11.
7. **Include a quiet-no-replay control in every test of an offline step.** Part: test method (G7). Status [E] (K08). Evidence: a10, b05, b19.

### Test first

1. **Offline typed rewrite vs same tokens on longer test-time reasoning vs raw-store retrieval, on multi-session tasks.** Part: S6 or memory. Status [S]; open gap 1. Evidence: d13, d21, b20. Test T1 below.
2. **Salience or importance tag weighting of the replay (and of what to keep verbatim).** Part: memory tags. Status [C]: a03 and a08 for; a11, b06, b08 against; d19 no task success. Evidence: a03, a11, b08, d17, d19, b22. Test T3.
3. **Replay timing: replay a note when its context is active vs mismatched vs at a fixed token threshold.** Part: operator timing under G1 (trigger on a signal). Status [C]: biological phase effect has nulls (d04); no LLM test; d18, d20 weak. Evidence: a14, a16, a18, d04, d18, d20. Test T4.
4. **Recombination (O7 analogue mapping or cross-note pairing) as an offline step, with two judges and a shuffled-pair control.** Part: O7 / O-recombine. Status [C]. Evidence: c09, c11, d09-d12, c15. Test T5.
5. **Forgetting and supersession vs replay: which part of any gain comes from dropping stale notes.** Part: memory. Status [S]. Evidence: b21, d22, d16, d14, d23. Test T6.
6. **Order: faithful pass then recombination vs the reverse vs each alone.** Part: sequencing of offline steps. Status [S] / unproven (K09). Evidence: a02, b04, c13, c08. Test T7.
7. **Batch several sessions then one consolidation pass vs per-session passes.** Part: memory scheduling. Status [S]. Evidence: d23, a21, d08. Test T8.
8. **Cheap model for the exploratory stage and a different model for the stabilising stage.** Part: G4 (decorrelate). Status [S]: ReMIND c16 role specialisation, LLM-judged. Test T9.
9. **Per-model gating of any offline step.** Part: S0 gate and class record. Status [S]: d10 sign flips by base model. Test: run on each model used, report per-model deltas.

---

## 8. Concrete tests on our bench

All arms get equal total tokens, including the offline pass tokens (G7). Run at least 5 seeds per arm. Use two independent judges when any judge is needed, or code-checked answers where possible. Report the raw-store arm as the baseline.

| ID | Item type | Arms (equal total tokens) | Metric | Expected effect |
|---|---|---|---|---|
| T1 | Multi-session tasks (3 to 6 sessions, later questions on earlier facts); LongMemEval-style and executable-oracle tasks | A raw store with retrieval; B raw plus offline typed rewrite; C raw plus the same tokens spent on longer test-time thinking; D no memory | exact-match or oracle accuracy; tokens per correct answer | B about equal to A (+0 to +2 pp, based on d13); C below A on recall items; gain only where context exceeds the window |
| T2 | Notes that include dates, ids, numbers | rewrite with protected exact-value fields vs rewrite without | accuracy on exact-detail questions | large gain on temporal and numeric questions (d17: +.314 on temporal) |
| T3 | Mixed high- and low-stakes facts (failure cost tagged by code) | tag-weighted replay vs uniform replay vs no replay | recall of high-stakes items; task success; recall of low-stakes items | small gain on high-stakes, small loss on low-stakes; success gain uncertain (d19) |
| T4 | Notes whose relevance depends on current task context | replay when context active; replay when context mismatched; replay at a token threshold; no replay | retention at later probe; wrong-context retrievals | aligned over mismatched by a few points if the biology transfers; likely null (d04, d18) |
| T5 | Transfer items that need a bridge between two earlier topics | cross-domain note pairing; within-domain pairing; shuffled pairing; none | transfer accuracy by code check; two judges for any open item | within 0 to 3 pp of none; shuffled should not match cross-domain if real |
| T6 | Memory with superseded facts and distractors | A dedup and supersede only; B replay only (no forgetting); C both; D neither | accuracy on current-fact questions; stale-answer rate | most of the gain from A, as in b21 and d16 |
| T7 | Same as T5 plus fact recall items | faithful then recombine; recombine then faithful; faithful only; recombine only | fact accuracy and transfer accuracy | faithful only matches or beats order variants on facts; no order effect on transfer |
| T8 | Several sessions, then probes | one batched consolidation after 4 sessions vs consolidation after each session vs none | accuracy per probe; tokens | batch equal or better at lower cost (d23, d08) |
| T9 | Open-mode idea generation (NoveltyBench style) | one model for explore and stabilise vs different models; each with run-based novelty, not model-rated | novelty by execution or code distance, plus quality | small effect; judge-free metric needed (G8) |
| T10 | Any item class where an offline step is considered | per-model run of the winning arm on each base model used | per-model delta with CI | sign may flip by model (d10); keep only models with a positive CI |

---

## 9. What does not transfer, and why

- **Slow-oscillation phase.** There is no oscillation in a prompt. Phase-locked timing has a human null replication (d04) and no machine test. Only a coarse analogue (replay when context is active) is testable.
- **Acetylcholine, cortisol, spindle speed and scalp site.** No counterpart.
- **Word-pair recall by humans.** An LLM holds the context verbatim and shows ceiling effects on human memory probes (c04, c21). Gains from reducing misses do not exist inside the window. The analogue is across sessions, where context is cleared.
- **REM dreaming as noise regularisation.** A pretrained model recognises noise as noise (c03). The overfitted-brain mechanism needs a learner that trains only on its own days (c05, Zou). Plausible wrong details are worse: they get stored as fact.
- **Stage labels.** In machine papers "REM" means different things (noise, generative replay, cross-domain mixing, high temperature). Results with the same label do not stack.
- **Human emotional trade-off.** It is not robust even in humans (a11, b08). Our "importance" tag comes from code, not from feeling. Treat it as a retention weight to be tested (T3), not as a REM analogue.
- **Weight-level effects.** SRC, WSCL, Lee, SHARP, Discovery by Dreaming need training or fast weights. Our scaffold has none. The one in-context test of recombination was negative (d11).
- **Small human effects.** Pooled g .25 to .44 and r .07 to .26 mean any analogue should be expected to give small gains.

---

## 10. Open questions

1. At equal total tokens, does a faithful offline rewrite beat the same tokens on longer test-time thinking in multi-session agent tasks? (critique gap 1.) Not answered by any study.
2. Does a recombination step give transfer gains over faithful replay in a prompt-only or memory-only agent, with two judges? Evidence leans negative (d11, d12).
3. Does replay timing or selection matter in LLM memory, as the up-state vs down-state result predicts? (gap 3.)
4. How much of the gain from sleep-style steps is forgetting and dedup, and how much is replay? (gap 4.)
5. Do importance tags help task success, or only change retrieval? (gap 5.)
6. Is noise at replay ever better than clean replay for LLMs outside Zou's single pretrained-model test? (gap 7.)
7. Do SleepGate, SCM, Language Models Need Sleep and Discovery by Dreaming replicate outside their authors, at larger scale, with per-task numbers? (gap 8.)
8. What is the best number and order of offline cycles in an agent? Lee gives a dose-response (N = 1, 2, 4) for a trained model. Order is untested. (gap 9.)
9. Is there a machine analogue of the Ng 2025 age moderator (weaker models gain more)? d10 shows sign dependence on base model but no clean weak-vs-strong test in one family. (gap 10.)
10. What are the exact effect sizes and N in Marshall 2006, Ngo 2013 and Plihal and Born 1997? Paywalled; only pooled g = .25 is available (gap 6).
11. Liu et al. 2025 (Commun Biol, SWS and REM transform memory representations differently) was cited but not opened (c25).
12. Does REM matter for skill or procedural memory in an agent (tool use, code idioms)? Human evidence is also thin (Plihal and Born; b01).

---

## 11. Sources

[V] = opened and read this session (full text or substantial text). [M] = snippet or abstract only.

**Human theory and reviews**
- Born and Wilhelm (2012), System consolidation of memory during sleep [V] https://link.springer.com/content/pdf/10.1007/s00426-011-0335-6.pdf (a01-a05, a24, a26)
- Rasch and Born (2013), About sleep's role in memory, Physiol Rev [V] https://pmc.ncbi.nlm.nih.gov/articles/PMC3768102/ (b01-b05, b25)
- Hoel (2021), The overfitted brain [V] https://arxiv.org/abs/2007.09560 (c05)
- Review of sleep oscillation boosting in older adults (2020), Brain Sci [V] https://pmc.ncbi.nlm.nih.gov/articles/PMC7287854/ (b18, b19)

**Human primary studies**
- Plihal and Born (1997) [M, abstract only] https://pubmed.ncbi.nlm.nih.gov/23968216/ (a06, d06)
- Wagner, Gais and Born (2001) [M, abstract only] https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22Emotional%20memory%20formation%20is%20enhanced%20across%20sleep%20intervals%22 (a07)
- Payne et al. (2008) [M, abstract only] https://pubmed.ncbi.nlm.nih.gov/18816285/ (a08, b09)
- Payne, Chambers and Kensinger (2012) [V] https://www.frontiersin.org/articles/10.3389/fnint.2012.00108/pdf (a09, a10, a25)
- Morgenthaler et al. (2014), REM deprivation and emotional memory [V] https://pmc.ncbi.nlm.nih.gov/articles/PMC3937423/ (b06, b07)
- Marshall et al. (2006), Nature [M, abstract only] https://pubmed.ncbi.nlm.nih.gov/17086200/ (a15, b10, d02)
- Ngo et al. (2013), Neuron [M, abstract only] https://pubmed.ncbi.nlm.nih.gov/23583623/ (a16, b11, d03)
- Papalambros et al. (2017) [V] https://pmc.ncbi.nlm.nih.gov/articles/PMC5340797/ and https://www.frontiersin.org/articles/10.3389/fnhum.2017.00109/pdf (a13, a14, b12)
- Klinzing et al. (2017), odor cueing and physostigmine [V] https://link.springer.com/content/pdf/10.1007/s00213-017-4768-5.pdf (a17)
- Ngo and Staresina (2022) [V] https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9636934/fullTextXML (a18)
- Sahlem et al. (2015) [M, abstract only] https://pubmed.ncbi.nlm.nih.gov/25795621/ (d01)
- Henin et al. (2019) [M, abstract only; marked opened in evidence file] https://pubmed.ncbi.nlm.nih.gov/31604814/ (d04)
- Baldassarri et al. (2026) [V] https://pmc.ncbi.nlm.nih.gov/articles/PMC13193352/ (d05)
- Lopez-Larraz et al. (2026) [M, abstract only] https://pubmed.ncbi.nlm.nih.gov/42780054/ (d07)
- Liu et al. (2025), Commun Biol [M, cited only] https://doi.org/10.1038/s42003-025-08812-3 (c25)

**Human meta-analyses**
- Lipinska et al. (2019) [V] https://www.frontiersin.org/articles/10.3389/fpsyg.2019.01014/pdf (a11, a12)
- Schafer et al. (2020), recognition memory meta-analysis [M, abstract only] https://pubmed.ncbi.nlm.nih.gov/32179376/ (b08)
- Acoustic stimulation meta-analysis (2021) [M, abstract only] https://boris.unibe.ch/151205/ (b13)
- Ng, Noh and Spencer (2025), Bayesian meta-analysis of SO-spindle coupling [V] https://pmc.ncbi.nlm.nih.gov/articles/PMC12507438/ (a19, a20, b14-b17)

**Network and ML models**
- Tadros et al. (2022), sleep replay consolidation [V] https://pmc.ncbi.nlm.nih.gov/articles/PMC9755223/ (a21, a27, b24)
- van de Ven, Siegelmann and Tolias (2020), brain-inspired replay [V] https://pmc.ncbi.nlm.nih.gov/articles/PMC7426273/ (a22)
- Golden et al. (2022) [V, numbers not extracted] https://pmc.ncbi.nlm.nih.gov/articles/PMC9674146/ (a23)
- Bazhenov et al. (2026), not just after one [V] https://arxiv.org/pdf/2606.08447 (d23)
- Robinson et al. (2022) [V] https://arxiv.org/abs/2209.05245 (c07)
- Sorrenti et al. (2024), WSCL [V] https://arxiv.org/abs/2401.08623 (c08)
- Franceschelli and Musolesi (2024) [V] https://arxiv.org/abs/2403.07979 (c06)
- Trappe (2026), Phasor Agents [V] https://arxiv.org/abs/2601.04362 (c12-c14)
- De Luca et al. (2023) [V] https://arxiv.org/abs/2211.06889 (c19)
- Dey et al. (2026), SHARP [V] https://arxiv.org/pdf/2606.00732 (d15)
- Lee et al. (2026), Do language models need sleep [V] https://arxiv.org/pdf/2605.26099 (d08)

**LLM and agent studies**
- Lin et al. (2025), Sleep-time compute [V] https://arxiv.org/abs/2504.13171 and https://arxiv.org/pdf/2504.13171 (b20, d21)
- Xie (2026), SleepGate [V] https://arxiv.org/abs/2603.14517 (b21, c20, d22)
- Shinde (2026), SCM [V] https://arxiv.org/abs/2604.20943 (b22, c17, c18)
- Behrouz et al. (2026), Language Models Need Sleep [V partial: abstract, introduction, method] https://arxiv.org/abs/2606.03979 (b23)
- Zou (2026), Can an LLM dream? [V] https://arxiv.org/abs/2611.21648 (c01-c04)
- Zahn, Evans and Eagleman (2026), Discovery by Dreaming [V] https://arxiv.org/abs/2607.16256 and https://arxiv.org/pdf/2607.16256 (c09-c11, d09-d12)
- Sato (2026), ReMIND [V] https://arxiv.org/abs/2601.07121 (c15, c16)
- Cao, Schooler and Zafarani (2025), memory effects in LLMs [V] https://arxiv.org/abs/2509.17138 (c21)
- Singh (2026), DreamBench-SWE [V] https://arxiv.org/pdf/2608.20664 (d13, d14)
- Kerestecioglu et al. (2026), human-inspired memory architecture [V] https://arxiv.org/pdf/2605.08538 (d16)
- Kyrkewood (2026), The Sleeping Agent [V] https://arxiv.org/pdf/2608.11775 (d17, d18)
- Amanlou et al. (2026), PsychoAgent [V] https://arxiv.org/pdf/2608.07438 (d19)
- Song et al. (2026), REALM [V] https://arxiv.org/pdf/2609.16053 (d20)

Notes on duplicates (critique.md): a19 and b14 are one paper (Ng 2025); a21 and b24 are one paper (Tadros 2022); a13 and b12 are one paper (Papalambros 2017). Count each as one source. Ids a15, a16, b10, b11, a06, a07, b09 and d01-d03 are abstract-level only. Sibling coverage is in B04 subfields 01, 02, 03, 04 and 10.

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 7 established claims: 4 confirmed as written, 3 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **B04.05-K08** (reworded: the sources support less). Payne 2012 and Rasch and Born both argue sleep-stage data speak against a pure passive-interference account (Rasch and Born call it 'untenable'; Payne says it is difficult to explain the data by interference alone), so the behavioural data do discriminate that one; only synaptic homeostasis vs active consolidation are described as not mutually exclusive or unresolved. Corrected claim: Several accounts of sleep's memory benefit compete: passive interference reduction, synaptic homeostasis (SWS downscaling) and active systems consolidation. Stage-dependent findings argue against a purely passive interference account (Rasch and Born 2013; Payne et al. 2012), but synaptic homeostasis and active consolidation are not cleanly separated by behavioural data and are not mutually exclusive.
- **B04.05-K10** (reworded: the sources support less). WSCL ablation numbers match (4.70, 25.68, 27.61, 35.68) but +NREM (27.61) is only about 2 points above +REM (25.68) and the combination is needed for 35.68, so NREM does not supply 'most' retention; Robinson 2022 finds earlier-task accuracy collapses without REM generative replay; Tadros frames SRC as REM-like, not NREM; SRC CIFAR-10 44 vs 19 not checked in full text. Corrected claim: In WSCL (Tiny-ImageNet ablation, final average accuracy) wake-only gives 4.70, +REM 25.68, +NREM 27.61 and both 35.68, so replay stages each add roughly equal retention and are complementary; Robinson et al. 2022 find earlier-task accuracy collapses without REM-style generative replay; Tadros et al. 2022 report that an unsupervised sleep-like phase (SRC) recovers old tasks (CIFAR-10 44% vs 19%) and frame it as REM-like.
- **B04.05-K17** (reworded: the sources support less). Only Zou 2026 (one Claude Opus 5.5 agent with a text-notes memory) found ceiling on serial position (93-100%) and fan (96-100%) and a floor, not ceiling, on DRM (lure never called studied); Cao 2025 finds gpt-4.1 shows fan effects (accuracy .89 to .74) and DRM-style false memory, so the probes are not generally at ceiling. Corrected claim: In one test of a Claude Opus 5.5 agent that keeps its memory as rewritten text notes, serial-position recall (93-100%) and fan-effect questions (96-100%) were at ceiling and the DRM lure was never called studied, so those probes could not show sleep-like effects there; plain LLMs such as gpt-4.1 do show fan and DRM-style effects (Cao et al. 2025).
- **B04.05-K16** (now single-source: only one opened source, code check).
