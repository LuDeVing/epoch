# Neurochemistry of sleep and memory: deep document

Scope: what glutamate, GABA, dopamine, acetylcholine (ACh) and cortisol do to memory during sleep, how solid the human evidence is, and what (little) transfers to a scaffold-only language-model agent. Evidence ids (a01-a26, b01-b26, c01-c25, d01-d17) refer to the evidence_*.jsonl files in this folder. Claim ids (K01 to K28) are B04.07-K01 to K28 in claims.jsonl. Overlaps are only linked: active systems consolidation (01), synaptic homeostasis (02), relevance-based fate (03), targeted memory reactivation (04), sleep stages (05), complementary learning systems (08), replay in AI (10). Subfields researched in parallel (sleep and insight, pathology of replay, structure learning, precision weighting and attention) are not covered here.

Bottom line. The human drug evidence is small, mostly from one lab (Born), mostly healthy young men, one night, N = 11 to 29. Several simple predictions failed: more slow-wave sleep did not help memory; blocking glutamate did not hurt declarative memory; blocking dopamine did not remove reward tagging. The chemistry does not transfer to a prompt-only agent. What transfers is structure: a low-input offline mode, a tag set at first read, a forgetting gate that is off while "resting", and the warning that more offline time is not more consolidation. No LLM paper manipulates a chemical analog (K20).

## 1. What it is

Sleep consolidation is the offline strengthening and reorganisation of memories after learning. The neurochemistry question: which transmitters and hormones set the conditions for it? Five systems.

- Glutamate: main excitatory transmitter. AMPA and NMDA receptors drive potentiation and, in sleep, possibly depotentiation (a01, a23).
- GABA: main inhibitory transmitter. GABA-A drugs (zolpidem) raise spindles. GABA reuptake blockers (tiagabine) and GABA-B agonists (sodium oxybate, baclofen) raise slow-wave activity (a17, b14, b15).
- Dopamine: reward and novelty signal. Proposed as a "tag" marking memories worth consolidating (a18). In flies it also drives forgetting while the animal is active (b06).
- Acetylcholine: high in waking and REM, very low in slow-wave sleep (SWS). The low-ACh dip lets information flow from hippocampus to cortex (a02, a21).
- Cortisol: lowest in the first half of the night (SWS-rich), rising in the second half, peaking at waking. Medium levels are best for plasticity (inverted U) (a16).

Two big theories frame the chemistry (a01, a23, K19). Active systems consolidation (ASC): the hippocampus replays traces in SWS, nested in slow oscillation, spindle and ripple, and the cortex slowly takes them over. Synaptic homeostasis (SHY) and down-selection: sleep downscales most synapses and spares the important ones. Neurochemistry fits both. No human drug study separates them.

Main review: Feld and Born (2019/2020) (a01, a02, a16-a19, a24, a25). It says most findings need independent replication and that human drugs cannot be aimed at one brain area.

## 2. History and theories in depth

1. 1995: complementary learning systems (McClelland, McNaughton, O'Reilly) (a22). A fast hippocampal store learns single cases; a slow cortical store learns with interleaved replay. This avoids catastrophic interference. See 08.
2. 1999: Hasselmo's ACh model (a21). High ACh suppresses recurrent feedback so new input is encoded. Low ACh in SWS lets feedback dominate so stored patterns are re-read into cortex. The cleanest statement of an encode mode and a consolidate mode. A model, not data.
3. 1999: Plihal and Born gave 2 mg dexamethasone 7 h before retention sleep. It blocked early-sleep gains on paired associates without changing SWS and spared mirror tracing (b08, a15).
4. 2004: Gais and Born. Physostigmine in early SWS-rich sleep blocked the word-pair gain (a08, b02). Founding human result for the ACh switch.
5. 2005: Wagner and colleagues. Metyrapone (cortisol synthesis blocker) cut SWS, impaired neutral text memory and spared emotional text (a14, b09, b10).
6. 2006: Rasch, Born, Gais. Combined muscarinic plus nicotinic blockade in waking after learning improved declarative consolidation and hurt acquisition of new material; neither drug alone helped (a09, abstract only).
7. 2006/2014: Tononi and Cirelli SHY (a23). Wake raises synaptic strength; sleep downscales. AMPA receptor density up after wake and down after sleep. Direct evidence that selective downscaling improves memory is lacking.
8. 2013: the surprises. Blocking AMPA or NMDA did not reduce declarative consolidation (a04, b07). Raising SWS with tiagabine did not help memory (a06, b11). Raising spindles with zolpidem helped verbal memory but hurt perceptual learning (a07, b12).
9. 2014 to 2020: dopamine tagging. Pramipexole erased the high-reward advantage (a11). Sulpiride did not (a12, b19). Authors favour a tag set at learning (a18). Mouse work: optogenetic dopamine burst at learning raised later reactivation (a13); locus coeruleus can supply the dopamine (b05).
10. 2015: flies. Dopamine neurons drive forgetting while active; sleep switches them off (b06). In 2026, a second fly study showed dopamine disruption can impair memory by fragmenting sleep (d14).
11. 2018: Klinzing. Odor cueing under physostigmine still helped (a10, b03). Suggests cued reactivation may use different chemistry from spontaneous reactivation (a19).
12. 2020 onward: pooled evidence exists only for cueing (Hu 2020; d06) and, in 2026, zolpidem alone (d08). No pooled analysis for the other drugs (K24).
13. 2025 to 2026: sleep-inspired AI. Sleep-time compute (c01), SleepGate (b23), SCM (b24), Language Models Need Sleep (c07), offline recurrence (c08), gist compression (c09), memory-lifecycle papers (d04, d05). They borrow structure, not chemistry.

Repeated idea: memory outcome tracks oscillation coupling and chemical state, not "amount of deep sleep" (a17). This explains the tiagabine failure and the zolpidem trade-off.

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| High ACh (physostigmine 0.75 mg) in early SWS-rich sleep blocks word-pair gain | Gain 5.2 +/- 0.8 vs 2.1 +/- 0.6 words, P<.001 (11 good sleepers of 18); full sample 5.4 vs 2.6; initial learning 26.6 vs 28.2 (P>.25); wake no effect P>.40; mirror tracing P>.40 | Gais and Born 2004 (a08) | Single-source; no human replication found |
| Odor-cued reactivation survives physostigmine | N=29 men; odor main effect p=.026, eta2=.17; placebo 63.65 vs 48.97 %; physostigmine 63.71 vs 54.91 %; interaction p=.56; post hoc placebo p=.013 d=.77, physostigmine p=.31 d=.27 | Klinzing 2018 (a10, b03) | Contested: null interaction, low power |
| AMPA block (caroverine) removes overnight visual texture gain | -18.4 +/- 6.3 vs -4.8 +/- 6.7 ms, F(1,10)=5.0, p=.05, N=11 | Gais 2008 (a03) | Single-source, p at threshold |
| NMDA block (ketamine) removes it too | -14.7 +/- 6.6 vs +1.5 +/- 4.3 ms, F(1,14)=4.9, p=.04, N=15 | Gais 2008 (a03) | Single-source |
| AMPA/NMDA block does not impair declarative word-pair retention | Direction only; no numbers read | Feld-lab 2013 (a04, b07) | Contested (abstract only) |
| D-cycloserine before sleep helps word pairs | New pairs 57.30 +/- 1.40 vs 54.63 +/- 1.43 (+2.7), F(1,45)=6.512, p=.014; sleep N=26, wake N=21; DCS cut REM t(25)=2.768; effect not sleep-specific | Alizadeh Asfestani 2018 (a05) | Contested |
| Tiagabine (10 mg) raises SWS but not memory | N=14 (12 in memory); finger-tap gain 2.50 +/- 0.5 vs 5.03 +/- 1.17 sequences (tiagabine lower), F(1,11)=5.58; word pairs -2.17 vs -1.58, p>.72; SWS up t(10)=3.10; REM down; phase-locked spindles down | Feld 2013 (a06, b11) | Established: more SWS is not more memory; spindle confound |
| Zolpidem raises spindles, helps verbal memory, hurts perceptual learning | Verbal ZOL vs placebo p=.03; contrast t(28)=3.89; texture ZOL worse p=.01; motor p=.65; nap, N about 19 | Mednick 2013 (a07, b12) | Established as trade-off (nap, small N) |
| Zolpidem pooled on word pairs | 0.57, 95% CI 0.04 to 1.10 (65-study review, only drug pooled) | 2026 systematic review (d08) | Single-source; abstract only |
| GABA-B agonists give non-physiological slow waves, no memory gain | N=13; oxybate vs placebo verbal p=.21 in nap | b15, a07 | Established (small N) |
| Oxybate 2026: recognition unchanged, emotional selectivity reduced | N=19 men crossover; tracks REM loss, not NREM gain | b16 | Single-source |
| Oxybate 50 mg/kg raises SWS in depression, no change in N-back or BDNF | 29 randomised, 23 analysed | b17 | Single-source |
| Pramipexole (D2 agonist) erases high-over-low reward advantage | 16 men, 160 pictures, 24 h; also suppressed SWS and REM | Feld 2014 (a11) | Contested (sleep confound; abstract only) |
| Sulpiride (D2 blocker, 800 mg) does not remove reward advantage | N=17 men, 80 high plus 80 low reward pictures, retest about 22 h; about 60% D2-like block | Alizadeh Asfestani 2020 (a12, b19) | Contested |
| Dopamine burst at novel exploration boosts later reactivation (mouse) | P=0.00016 in one test; sample sizes not extracted | McNamara 2014 (a13) | Single-source (mouse) |
| Novelty after encoding boosts persistence via LC dopamine (mouse) | 120 mice; VTA inactivation left effect intact; blocked by D1/D5 antagonist | Takeuchi 2016 (b05) | Single-source (awake window) |
| Fly dopamine neurons drive forgetting when active; sleep silences them | MV1 calcium tracks locomotion below 0.002 Hz | Berry 2015 (b06) | Single-source |
| Fly dopamine disruption impairs memory by fragmenting sleep | Qualitative only | Wu 2026 eLife (d14) | Single-source (abstract) |
| Dexamethasone 2 mg blocks early-night declarative gain | No SWS change; mirror tracing spared | Plihal and Born 1999 (b08, a15) | Single-source (abstract) |
| Metyrapone cuts SWS, impairs neutral text, spares emotional text | N=14 men, double blind | Wagner 2005 (a14) | Single-source |
| Suppressing over 50% of SWS or REM acoustically did not impair consolidation | N=28 (SWS), 15 also REM; SWS suppression improved procedural gain | 2024 study (b20) | Single-source |
| Lower anterior cingulate GABA goes with shorter sleep | N=166, t=-2.21, p=.03; GABA vs spatial working memory beta=-0.21 in short sleepers only | MRS study (b21) | Single-source, correlational |
| Mouse physostigmine impairs motor skill, via sleep disruption | Rotarod; cut slow-wave power | Inayat 2020 (b04) | Contested |
| TMR overall effect | g=0.29 [0.21, 0.38]; 91 experiments, 212 effects, N=2,004; I2=71%; bias-adjusted 0.05 to 0.21; trim-and-fill 0.18 | Hu 2020 (d06, d15) | Established but small |
| Sleep-time compute | Same accuracy at about 5x less test-time compute; up to +13% (GSM-Symbolic) and +18% (AIME); 2.5x cheaper per query over 10 queries | Lin 2025 (c01, c02) | Single-source (synthetic splits) |
| Sleep-time compute crossover | SWE-Features: 1.5x fewer tokens at low budget; test-time only better at high budget; none on math | Lin 2025 (d01, c03) | Single-source |
| SleepGate | 99.5% depth 5, 97.0% at 10, 73.5% at 15, 30.5% at 20, 16.5% at 30; baselines under 18% everywhere; 793K parameters | Xie 2026 (b23, c04, d11) | Single-source, toy |
| SCM | 22/22 recall with 24 concepts vs FIFO 8/22, vector DB 19/22 with 55; no value tagger 18/22 | Shinde 2026 (c06) | Single-source, own benchmark |
| Offline passes before eviction | Ouro op6 0.281 to 0.530, op8 0.124 to 0.230 (N=1 to 4) | Lee 2026 (c08, c21) | Single-source |
| Sleep phase after training | Qwen3-8B AIME-24 79.2 vs GRPO 76.4, SFT 75.5, base 73.8; knowledge incorporation 48.1 vs SEAL 46.7; no-dreaming 35.7 | Behrouz 2026 (c07, c22) | Single-source; changes weights |
| Gist compression | Temporal expression preservation 3.05% to 62.39%; temporal accuracy +0.314 [0.254, 0.375] | Kyrkewood 2026 (c09) | Single-source |
| Proactive interference in LLMs | Latest-value retrieval falls log-linearly with update count; about 35 models; prompts help little | Wang and Sun 2025 (d10) | Established |
| Stress prompt shifts model reports and choices | STAI-s 30.8 to 67.8 (GPT-4); relaxation 44.4; basket health -0.105 vs -0.007, d=-1.52, 3 models, 2,250 runs | Ben-Zion 2025 (c10, c11, d09) | Single-group; no consolidation test |
| Write-time vs retrieval | Retrieval spans 20 points, write method 3 to 8 points (LoCoMo) | Yuan 2026 (d03) | Contested |
| Write-time importance beats recency | Macro-AUC 0.829 vs 0.527 (LoCoMo); 0.708 vs 0.478 (LongMemEvalS) | LRE 2026 (d05) | Contested, single group |
| Importance revised after use | +1.50 Rec@5 (p=.0004, 10/10 folds) on baseline 58.82% | MEMOIR 2026 (d04) | Contested, single group |
| Sleep-like replay in ANNs | MNIST then Fashion-MNIST 47% to 61%; CUB-200 old-task 5% to 63.2% | Tadros 2022 (a20, c17) | Established in image models |

## 4. Mechanisms and models

Written so an engineer can reuse the logic with or without the chemistry.

### 4.1 Encode mode vs consolidate mode (ACh)

Wake: high ACh. Cortex drives hippocampus, feedback is suppressed, new input is written. SWS: ACh near zero. Feedback dominates; the hippocampus re-reads stored patterns into cortex (a02, a21). Gais and Born forced ACh up in early sleep and the gain vanished (a08).

Computational form (Hasselmo, a21): one scalar gates two things. (1) How strongly external input overrides stored activity. (2) How strongly stored activity feeds back. Agent sketch: a mode flag. ENCODE accepts new context and writes notes. CONSOLIDATE blocks new input and only reads from notes and rewrites notes. Code flips the flag on a signal, never the model by its own wish. A working model: Gonzalez 2020 (c18) uses biased STDP in learning (LTD amplitude 0.001 vs 0.002 balanced, mimicking raised ACh) and balanced STDP with no input in sleep; sleep matched or beat interleaved training without data access.

Boundary: odor-cued reactivation may bypass this switch (a10, a19). Weak support.

### 4.2 Dopamine as a tag with an eligibility trace

Two accounts (a18). (1) A loop: hippocampal replay drives ventral striatum and VTA, which feed dopamine back in sleep. (2) A tag at learning: dopamine at encoding marks the trace and sleep replays marked traces more. Their agonist-erases, antagonist-does-not data fit (2) better, with the caveat that pramipexole also cut SWS and REM (a11).

Implementation: a write-time scalar (reward, surprise, importance) stored with each note. The offline phase replays in tag order. Eligibility-trace form (Backpropamine c12; Phasor Agents c16): wake writes a small tag with a trace; a sparse global signal makes it stick; a later gated step commits. In Phasor Agents a timestamp-shuffled reward control failed, so signal timing mattered (c16). LLM-memory counterparts: LRE write-time scorer (d05) and MEMOIR importance revised after use (d04). They disagree on when to set the tag. Cautious design: tag at first read, revise on use.

### 4.3 Forgetting gate

Fly model (b06): forgetting neurons fire when the animal is active and stop in rest. Engineering form: notes decay or are demoted while working. In review, decay is frozen and only tagged conflicts are removed. SleepGate (b23, d11) implements conflict-aware tagging plus a gate over the KV cache, triggered by attention entropy; it works at depth 5 and 10 and fails at depth 30 (16.5%), where baselines also fail.

Prompt-level form: explicit overwrite. A code-kept state table holds only the latest value and marks old ones superseded. PI-LLM shows models cannot ignore old values by instruction (d10). The overwrite step is untested.

### 4.4 GABA, oscillations and why more SWS is not more memory

Slow oscillation (about 0.75 Hz) nests spindles (12 to 15 Hz), which nest ripples (a02). Memory tracks coupling, not raw amount (a17). Zolpidem: more spindles, less SWS and REM, verbal up, perceptual down. Tiagabine: more SWS and slow-wave activity, fewer coupled spindles, memory not up, finger tapping worse. Oxybate and baclofen: non-physiological delta, no gain (b15). The critique notes tiagabine also lowered fast and slow spindle activity, so it is not a clean "SWS up, rest unchanged" test.

Lesson: "more offline time" is not the lever. The lever is quality of the pass: right items, right order. Test by sweeping pass length at equal tokens.

### 4.5 Glutamate: routes differ by memory type

AMPA/NMDA block removes procedural visual texture gain (a03) but not declarative word-pair gain (a04, b07). D-cycloserine helps word pairs but also helps waking learning of new material (a05). Reading: visual cortical skill needs local plasticity in sleep; declarative transfer may depend more on oscillation structure. SHY adds that ripples depotentiate synapses and NMDA block impairs that (a23). Lesson: no single offline operator fits all task types (K06).

### 4.6 Cortisol: time-of-night and inverted-U

Raising cortisol in the low first half blocks declarative consolidation (b08). Blocking the late rise impairs neutral memory and spares emotional memory (a14). Medium levels maximise potentiation (a16). The only prompt analog is stress context, which shifts later decisions (c11) but is not shown to degrade a later consolidation step (d09).

### 4.7 Sleep-time compute (engineering analogue, no chemistry)

Lin 2025 (c01): given a context C and no question yet, a model writes a richer learned context C'. At query time it answers from C' with a small budget. Cost is amortised across queries on the same context (2.5x per query over 10, c02). The benefit grows as the question becomes more predictable (five bins, d02). The only crossover: SWE-Features, where test-time-only wins at high budget with higher precision (d01). The 5x and 13/18% numbers come from synthetic splits where the question follows from the context by construction (d16).

## 5. What holds up

### 5.1 Established or well supported

- More SWS or slow-wave activity from drugs does not by itself improve memory (tiagabine, oxybate, baclofen; K05, K07). Three drug classes, same direction. Caveat: tiagabine also cut spindles.
- Spindle boosting by zolpidem trades verbal gain against perceptual loss (K06). Small N, nap. Pooled effect 0.57 with lower bound near zero (d08).
- Cued reactivation works but is small: g=0.29, bias-adjusted 0.05 to 0.21; REM cueing about null; moderators learning type Q(3)=8.056 p=.045 and cue stage Q(4)=10.744 p=.03; age not significant (d06, d15, d17).
- Proactive interference degrades LLM retrieval across about 35 models; prompts do not fix it (d10).
- Sleep-like replay in image networks reduces forgetting (a20, c17, c18). Not language models.
- Dopamine forgetting signals are switched off by sleep in flies (b06); LC dopamine supports persistence in mice (b05).

### 5.2 Failed predictions and contradictions

- Glutamate: block kills procedural gain, not declarative (a03 vs a04). D-cycloserine helps declarative but also waking learning (a05).
- Dopamine: pramipexole abolishes reward tagging, sulpiride does not. Pramipexole also suppressed SWS and REM, and fly work shows dopamine can act through sleep fragmentation (a11, a12, d14).
- ACh: physostigmine blocks word-pair consolidation (a08) but not odor-cued reactivation (a10). In mice it impairs skill through sleep disruption (b04).
- SWS: more SWS does not help, yet 50% SWS suppression does not hurt (b20). Strict stage dependence is too simple (K21).
- Combined muscarinic plus nicotinic blockade in waking helped consolidation; neither alone did (a09).

### 5.3 Weak spots

- One lab, N = 11 to 29, men, single dose, one night, crossover.
- Many lines opened only at abstract or review level (a04, a09, a11, a12, a14, a15, b01-b02, b07-b15, b19, b20).
- Cortisol evidence is 1999 to 2009, single lab, no replication found (K10).
- No pooled analysis of ACh, GABA, glutamate or dopamine drug studies (K24).
- Gais and Born analysed 11 of 18 (7 poor sleepers excluded).
- Klinzing null interaction (p=.56) is weak: odor effect inside the physostigmine group was d=.27, p=.31.
- "No replication found" is weak: Semantic Scholar, OpenAlex and arXiv search were rate limited during the gap search.

### 5.4 Moderators

Memory type (procedural, declarative, perceptual, emotional); time of night (early SWS vs late REM); drug given in sleep or wake; memory strength (weak memories benefit more, a19); emotional arousal; cueing stage (d17).

### 5.5 Interventions

Worked (small): zolpidem for verbal memory in a nap (a07); D-cycloserine for word pairs (a05, b07); closed-loop auditory slow-wave stimulation and so-tDCS (b18); TMR (d06); combined cholinergic blockade in wake (a09).
Did not work: tiagabine (a06); oxybate and baclofen (b15, b17); AMPA/NMDA block for declarative memory (a04); sulpiride for removing the reward tag (a12); fenobam (unpublished, a04); suppressing SWS or REM did not harm (b20).

## 6. Language models

No LLM or AI study manipulates a glutamate, GABA, dopamine, ACh or cortisol analog inside a sleep phase and measures memory (K20; a26, c24). Four groups exist.

### 6.1 Offline thinking before the question

- Sleep-time compute (c01, c02, c19, d01, d02, d16). GPT-4o-mini and GPT-4o on Stateful GSM-Symbolic; o1, o3-mini, Claude 3.7 Sonnet thinking, DeepSeek-R1 on Stateful AIME. About 5x less test-time compute at equal accuracy; up to +13% and +18% when scaled; 2.5x cheaper per query across 10 queries. Beats pass@k at the same test-time budget even with an oracle verifier (d02). SWE-Features: 1.5x fewer tokens at low budget, worse at high budget (d01). No equal-total-token comparison on the math sets. Synthetic split.
- PANINI (d13): write-time structuring into entity-linked QA networks; F1 56.1 vs 53.3 HippoRAG2 and 50.5 dense over six QA sets; 2 to 30x fewer answer tokens. Conflicts in spirit with d03.
- Offline recurrence (c08, c21): N=1 to 4: op2 0.678 to 0.842, op4 0.768 to 0.923, op6 0.281 to 0.530, op8 0.124 to 0.230. Hard items stay mostly unsolved. Needs a trained architecture.

### 6.2 Write-time tags and forgetting

- SleepGate (b23, d11): toy 793K model; gains collapse at depth 30. No independent replication.
- SCM (c06): tagging mattered after NREM-like merge (no tagger 18/22 vs 22/22); REM-style dreaming added nothing. Own benchmark.
- LRE (d05) and MEMOIR (d04): tags help; timing disputed.
- Yuan 2026 (d03): retrieval matters more than write-time processing (20 vs 3 to 8 points). Raw chunks with hybrid rerank 81.1%.
- Gist compression (c09): beats truncation but loses dates; one prompt sentence lifted temporal preservation from 3.05% to 62.39%.

### 6.3 Replay as training

- Behrouz 2026 (c07, c22): self-generated rehearsal ("dreaming") carries the gain; removing it costs about 12 points on continued pretraining. AIME-24 79.2 vs 76.4 GRPO. Weight update; out of scope.
- SRC in image nets (a20, c17, c18). Not language.
- Gated plasticity (c12, c13, c15, d12): small gains. Backpropamine PTB 104.26 to about 102.5; large LSTM no gain (61.44 vs 62.48). Neuromodulated Hebbian fast weights 0.319 vs 0.274 (CIFAR-FS 1-shot); freezing the neuromodulation removes the gain (0.296). Three seeds, small scale. Mei's survey: no single neuromodulator maps to one continual-learning objective (c14).

### 6.4 Stress analog

Ben-Zion 2025 (c10, c11, d09, c25): GPT-4 state anxiety rises from 30.8 to 67.8 after trauma narratives and falls to 44.4 after relaxation (still above baseline). Agents under anxiety narratives chose less healthy baskets (d = -1.07 to -2.05 per scenario, pooled -1.52). Self-written relaxation worked best. No later-memory test (K28).

### 6.5 Reading

Structural pieces (offline step, tag, gate, forget, replay) show gains in toy or synthetic settings. The best-measured result (sleep-time compute) saves cost on predictable queries. Direct tests of "tag at first read", "block input in offline phase" and "stress before review" do not exist. Many papers are 2026 preprints, not peer reviewed.

## 7. What our agent should take

Chemistry gives no component. Codes: [E] established, [S] single-source, [C] contested.

### Add now (established)

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| More offline passes or time is not better consolidation. A review pass must be judged on held-out items at equal tokens, not assumed useful. Reinforces G7. | G7 | [E] | a06, b11, b15, b17, K05 |
| Choose the offline operator by task class. A summarising step may help fact recall and hurt pattern tasks; do not apply one summary to every class. | O, S0 | [E] human trade-off; LLM transfer untested | a07, b12, K06 |
| Expect replay or cue-style review to give a small gain (about 0.2 to 0.3 SD); size tests accordingly. | G7 test design | [E] | d06, d15 |
| Proactive interference is real in LLMs and prompts do not fix it; keep only the latest value of updated facts in code-kept state (the problem is established; the fix is in Test first). | memory, G | [E] problem | d10, K27 |

### Test first

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| Offline pre-computation pass over stored context before tasks, gated by reuse likelihood | S/O, S0 | [S] | c01, c02, d01, d02, K11, K12 |
| Block new input during an offline review (low-ACh analog) | S (offline state) | [S] human only | a08, a21, c18, K01 |
| Tag importance at first read, revise on reuse, review in tag order | memory, S9 | [C] | a18, d04, d05, c06, K08, K26 |
| Forgetting gate: decay while working, frozen in review, remove only tagged conflicts | memory | [S] | b06, b23, d11, K09, K13 |
| Number of review passes with a plateau check | O (iterate) | [S] | c08, c21, K14 |
| Write-time structuring vs raw storage plus good retrieval | memory | [C] | d03, d13, K25 |
| Verbatim keep-list for dates and numbers in summaries | memory | [S] | c09, K16 |
| Neutralise distressing text before an offline review | S1 | [S] | c10, c11, d09, K28 |
| Two-phase tag then gated commit to long-term notes | G3, memory | [S] | c16, c20 |

Do not add: any prompt "dopamine", "ACh" or "cortisol" knob; weight-training sleep methods (K15, K18). SCHEMA 4b already lists incubation by distraction as failed; a structured offline pass is a different thing and must be tested on its own.

## 8. Concrete tests on our bench

All arms at equal total tokens (setup, offline phase and test time all counted, G7).

| ID | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 | Several questions sharing one long context (stateful splits of math or code) | A: plain at test time. B: offline pass, then answer with a smaller test budget; same total | Accuracy; cost per query over 5 and 10 queries | Gain only with 3+ predictable queries per context; none or loss for a single query (c02, d01) |
| T2 | Same, budgets low/med/high | Same arms | Crossover budget | Crossover at high budget (d01) |
| T3 | Fact-update stream, 3 to 400 updates (PI-LLM style) | A: plain list. B: code-kept state table with supersede marks | Latest-value accuracy by update count | B higher at many updates; no effect at few |
| T4 | Multi-session tasks with notes | A: review with new input open. B: review with new input blocked | Old-fact recall; mix-up errors | Small gain for B where new input conflicts with notes |
| T5 | Long-memory QA (LoCoMo-like) | A: raw chunks plus hybrid retrieval. B: summary plus tags. C: tag at first read plus revision on use | Accuracy; Rec@5 | Retrieval dominates (d03); tag adds 1 to 3 points |
| T6 | Same | Review order: recency vs tag order vs random | Accuracy under fixed review budget | Tag order beats recency at tight budget (d05) |
| T7 | Hard multi-step items | N = 1, 2, 4 review passes (shorter passes at higher N) | Accuracy by difficulty | Helps hard items; plateau beyond N=2 to 4 |
| T8 | Notes with dates and numbers | Summary with vs without keep-list | Temporal and numeric accuracy | Large gain on temporal items (c09: +0.314) |
| T9 | Fact-recall vs pattern items | One summarising operator on both | Per-class accuracy | Gain on facts, null or loss on patterns (K06 analog) |
| T10 | T1 or T4 repeated | Neutral vs anxiety-laden context before review | Later recall and choices | Degrades if the Ben-Zion effect carries over (d=-1.5 on choices) |
| T11 | Update streams | Always-decay vs never-decay vs gated decay | Current vs superseded fact accuracy | Gated beats both |

Sizing: at least 100 paired items per arm because TMR-size effects are 0.2 to 0.3 SD (d06); report variance (Lee's N=1 table shows SD up to 0.149).

## 9. What does not transfer, and why

- The chemicals. Prompts have no receptors, dose or timing. A "dopamine" word in a prompt manipulates nothing.
- Drug effects on sleep stages. We have no SWS or REM to enlarge or suppress; the tiagabine and zolpidem results are about oscillation coupling.
- Receptor-level plasticity differences by memory type apply to weights, not to a frozen model plus a scaffold.
- Cortisol timing across a night: a prompt has no circadian rhythm.
- Weight-changing sleep methods (SRC, Language Models Need Sleep, gated plasticity, NeuroLoRA, offline recurrence with fast weights) need training (K15, K18).
- Spiking and image continual-learning gains (a20): different modality.
- Fly and mouse results, and one-night human studies in young men.
- "Sleep on it" incubation: failed to replicate (SCHEMA 4b).
- Toy-model headlines: SleepGate at 793K parameters is not evidence for LLM-scale agents (d11).

## 10. Open questions

1. Does an offline pass beat equal tokens at test time for our agent, and where is the crossover (GAP 1)?
2. Does a tag set at first read beat recency, without a revision step (GAP 2)?
3. Does "more SWS, no memory gain" survive when spindles are controlled (GAP 3)?
4. Does blocking new input during offline review help an LLM agent (GAP 4)?
5. Does a stress prompt degrade a later consolidation step (GAP 5)?
6. Does Klinzing's cueing-under-ACh result replicate at larger N; is there a separate cueing route (GAP 6)?
7. Is there an independent replication of SleepGate-style forgetting on real LLMs (GAP 7)?
8. What is the pooled effect of ACh, GABA, glutamate and dopamine drugs, and how large is Born-lab publication bias (GAP 8)? Only zolpidem is pooled.
9. Do gated plasticity networks help at LLM scale (GAP 9)?
10. Does dopamine act as a tag or through sleep in humans (d14)?
11. Do SHY and ASC predict different chemical signatures (K19)?

## 11. Sources

[V] = opened and read. [M] = snippet or abstract only.

- [V] Feld and Born (2020) Neurochemical mechanisms for memory processing during sleep. https://pmc.ncbi.nlm.nih.gov/articles/PMC6879745/ (a01, a02, a16-a19, a23-a25; b01 [M])
- [V] Gais and Born (2004) Low ACh during SWS. https://pmc.ncbi.nlm.nih.gov/articles/PMC357065/ (a08; b02 [M])
- [V] Klinzing et al. (2018) Odor cueing during SWS under physostigmine. https://pmc.ncbi.nlm.nih.gov/articles/PMC5748395/ (a10, b03)
- [V] Gais et al. (2008) AMPA/NMDA block and visual texture gain (a03); numbers re-opened in the critique.
- [M] Feld-lab (2013) glutamate block and declarative memory. https://pubmed.ncbi.nlm.nih.gov/23887151/ (a04, b07)
- [V] Alizadeh Asfestani et al. (2018) D-cycloserine. https://pmc.ncbi.nlm.nih.gov/articles/PMC6135744/ (a05)
- [V] Feld et al. (2013) Tiagabine. https://pmc.ncbi.nlm.nih.gov/articles/PMC3738040/ (a06); [M] https://pubmed.ncbi.nlm.nih.gov/23997364/ (b11)
- [V] Mednick et al. (2013) Spindles and zolpidem. https://pmc.ncbi.nlm.nih.gov/articles/PMC3744388/ (a07; b12 [M])
- [M] Rasch, Born, Gais (2006) Cholinergic blockade. https://pubmed.ncbi.nlm.nih.gov/16768378/ (a09)
- [M] Feld et al. (2014) D2-like activation. https://pubmed.ncbi.nlm.nih.gov/24669794/ (a11)
- [M] Alizadeh Asfestani et al. (2020) Reward memory without dopamine. https://pubmed.ncbi.nlm.nih.gov/32459129/ (a12, b19)
- [V] McNamara et al. (2014) Dopamine and reactivation. https://pmc.ncbi.nlm.nih.gov/articles/PMC4241115/ (a13)
- [M] Wagner et al. (2005) Cortisol suppression. https://pubmed.ncbi.nlm.nih.gov/16005438/ (a14)
- [M] Plihal and Born (1999) Dexamethasone. https://pubmed.ncbi.nlm.nih.gov/10101736/ (a15, b08)
- [M] Born-lab cortisol reviews. https://pubmed.ncbi.nlm.nih.gov/15677410/ ; https://pubmed.ncbi.nlm.nih.gov/17853075/ (b09, b10)
- [V] Tadros et al. (2022) Sleep replay consolidation. https://pmc.ncbi.nlm.nih.gov/articles/PMC9755223/ (a20, c17)
- [M] Hasselmo (1999) and McClelland et al. (1995), via the Feld and Born review (a21, a22)
- [M] Inayat et al. (2020) Low ACh and motor memory in mice. https://pmc.ncbi.nlm.nih.gov/articles/PMC7294415/ (b04)
- [V] Takeuchi et al. (2016) LC dopamine. https://pmc.ncbi.nlm.nih.gov/articles/PMC5161591/ (b05)
- [V] Berry et al. (2015) Sleep blocks dopamine forgetting. https://pmc.ncbi.nlm.nih.gov/articles/PMC4671826/ (b06)
- [M] Zolpidem and emotion nap study (2013). https://pubmed.ncbi.nlm.nih.gov/23767926/ (b13)
- [M] Scoping review of drugs and spindles (2022). https://pubmed.ncbi.nlm.nih.gov/35313262/ (b14)
- [M] Oxybate and baclofen (2012). https://pmc.ncbi.nlm.nih.gov/articles/PMC3397788/ (b15)
- [V] Oxybate and emotional memory (2026). https://pmc.ncbi.nlm.nih.gov/articles/PMC13819743/ (b16)
- [V] Oxybate for SWS in depression (2025). https://pmc.ncbi.nlm.nih.gov/articles/PMC12170893/ (b17)
- [V] Review: can SWS enhancement improve memory (2019). https://pmc.ncbi.nlm.nih.gov/articles/PMC6430170/ (b18)
- [M] Acoustic suppression of SWS or REM (2024). https://pubmed.ncbi.nlm.nih.gov/39326217/ (b20)
- [V] MRS GABA and sleep duration (2020). https://pmc.ncbi.nlm.nih.gov/articles/PMC7302996/ (b21)
- [V] Systems consolidation review (2025). https://pmc.ncbi.nlm.nih.gov/articles/PMC12576410/ (b22)
- [V] Xie (2026) SleepGate. https://arxiv.org/abs/2603.14517 (b23, c04, d11)
- [V] Shinde (2026) SCM. https://arxiv.org/abs/2604.20943 (b24, c06)
- [V] Behrouz et al. (2026) Language Models Need Sleep. https://arxiv.org/abs/2606.03979 (b25, c07, c22)
- [V] Lee et al. (2026) Do Language Models Need Sleep? https://arxiv.org/abs/2605.26099 (b26, c08, c21)
- [V] Lin et al. (2025) Sleep-time Compute. https://arxiv.org/abs/2504.13171 (c01-c03, c19, d01, d02, d16)
- [V] Wang and Sun (2025) PI-LLM. https://arxiv.org/abs/2506.08184 (d10; c05 [M])
- [V] Kyrkewood (2026) Gist compression. https://arxiv.org/abs/2608.11775 (c09)
- [V] Ben-Zion et al. (2025) State anxiety in LLMs. https://pmc.ncbi.nlm.nih.gov/articles/PMC11876565/ ; https://doi.org/10.1038/s41746-025-01512-6 (c10, c23, c25, d09)
- [V] Ben-Zion et al. (2025) Anxiety in LLM agents. https://arxiv.org/abs/2510.06222 (c11)
- [V] Miconi et al. Backpropamine. https://arxiv.org/abs/2002.10585 (c12)
- [V] Chaudhary (2025) Neuromodulated Hebbian fast weights. https://arxiv.org/abs/2510.21908 (c13, d12)
- [V] Mei et al. neuromodulation survey. https://arxiv.org/abs/2501.06762 (c14)
- [V] Yang et al. (2026) NeuroLoRA. https://arxiv.org/abs/2603.12378 (c15)
- [V] Trappe (2026) Phasor Agents. https://arxiv.org/abs/2601.04362 (c16, c20)
- [V] Gonzalez et al. (2020) Sleep and catastrophic forgetting. https://pmc.ncbi.nlm.nih.gov/articles/PMC7440920/ (c18)
- [V] Yuan, Su, Yao (2026) Retrieval vs utilization. https://arxiv.org/abs/2603.02473 (d03)
- [V] Anand et al. (2026) MEMOIR. https://arxiv.org/abs/2611.07631 (d04)
- [V] LRE (2026) Learning What Not to Forget. https://arxiv.org/abs/2606.20954 (d05)
- [V] Hu, Cheng, Chiu, Paller (2020) TMR meta-analysis. https://www.psychology.hku.hk/scnlab/files/publications/2020/Hu%20et%20al.,%202020,%20Psychological%20Bulletin.pdf (d06, d07, d15, d17)
- [M] 2026 systematic review of drugs and sleep-associated consolidation. https://doi.org/10.1177/02698811261456185 (d08)
- [V] Rajesh et al. (2026) PANINI. https://arxiv.org/abs/2602.15156 (d13)
- [M] Wu et al. (2026) eLife, dopamine neurons and sleep fragmentation in flies. https://doi.org/10.7554/elife.104862 (d14)

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 3 established claims: 1 confirmed as written, 2 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **B04.07-K07** (reworded: the sources support less). The 2026 oxybate study (Colin et al., J Sleep Res; N=19, recognition unchanged, emotional selectivity reduced, with a ceiling effect) and the 2019 Zhang & Gruber review (5 of 9 drug studies no cognitive difference vs placebo) support it, but neither uses the phrase or measures 'non-physiological' slow waves, and baclofen has a single study with no memory benefit; the 2025 oxybate trial page could not be opened (fetch blocked). Corrected claim: GABA-B-related drugs (sodium oxybate, baclofen) increase slow-wave sleep but in most studies do not improve memory (5 of 9 pharmacological studies in a 2019 review showed no difference from placebo, and oxybate lowered spindle power); a 2026 crossover study (N=19) found recognition memory unchanged but reduced emotional selectivity in pupil and brain responses, tracking REM loss.
- **B04.07-K20** (reworded: the sources support less). Anxiety numbers (30.8 to 67.8 STAI-s, GPT-4) are correct and no memory step was tested, but 'No LLM or AI study' is a universal negative resting on about 8 arXiv query sets (listed url is the search API itself), which cannot establish absence. Corrected claim: In roughly 8 targeted arXiv query sets we found no LLM or AI study that manipulates analogs of glutamate, GABA, dopamine, acetylcholine or cortisol inside a sleep-like phase and then measures memory; the closest is anxiety induction by prompt (GPT-4 state anxiety 30.8 to 67.8), a stress analog that did not test memory or sleep.
- **B04.07-K05** (now single-source: only one opened source, code check).
- **B04.07-K06** (now single-source: only one opened source, code check).
- **B04.07-K17** (now single-source: only one opened source, code check).
- **B04.07-K23** (now single-source: only one opened source, code check).
- **B04.07-K27** (now single-source: only one opened source, code check).
