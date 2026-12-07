# Hippocampal sweeps and vicarious trial and error: deep document

*Subfield B05.09. Sources: evidence_a-d.jsonl, claims.jsonl (K01-K26), critique.md in this folder. Evidence ids (a01, b07, d05 ...) point to those files. Status tags: [E] established, [S] single-source, [C] contested.*

## 1. What it is

Vicarious trial and error (VTE) is a behaviour. A rat reaches a choice point, stops, and swings its head back and forth between the options before it commits. Muenzinger and Gentry named it in 1931 and Tolman described it in 1938-39 (a21, b01; second-hand). It is scored today with zIdPhi, the integrated absolute head angular velocity at the choice point. The zIdPhi distribution has a central peak (no VTE) and a long right tail (VTE) (b01).

Hippocampal sweeps are the neural counterpart. At the choice point the place-cell code, read out by Bayesian decoding, stops tracking the rat's position. It runs ahead, down one path and then the other, about one path per theta cycle (a05, b06, d04). The search account says VTE is the rat running a mental search through a model of the maze: find the options, evaluate each, select one (a01).

Why it matters for our agent: this is the best-studied biological case of "look ahead only at a hard point". It backs guardrail G1 (think more only on a signal) and G12 (spend by difficulty). It also shows where biology does not match G1 (section 5, K08).

Scope warning. Almost everything here is rodent work with 3 to 14 animals per study, a behavioural proxy (zIdPhi), and spatial tasks. No study tests an LLM for VTE (K14). Use the field as a design source, not as proof that LLMs sweep.

## 2. History and theories in depth

**1930s: naming and first theory.** Muenzinger (1938) tied VTE to learning. Tolman reported that VTE rose as rats learned a black-white discrimination, fell at asymptote, and came back when the discrimination was made harder (a21; not opened, taken from Redish 2016, Papale 2012, Bett 2012). Tolman read VTE as sampling of possible outcomes, a "cognitive map" view.

**1940s: the search account loses.** Situation-action-chain (stimulus-response) accounts won, because nobody could say how a search worked mechanically (a01). VTE was left as an unexplained oddity.

**2007: sweeps revive the search account.** Johnson and Redish (d04, read in full) recorded CA3 ensembles on a multiple-T maze. At the final high-cost choice point the decoded location became nonlocal and swept ahead of the rat, down one arm then the other. Numbers: 3 rats, 4 sessions, 237 spike trains (33-72 cells per ensemble); 0.63 +/- 0.21 sweeps/s; mean sweep length 153 +/- 13 ms, about one 7 Hz theta cycle; 0.7 +/- 0.2 sweeps per lap; 9 +/- 2% of choice-point time spent nonlocal; ahead-minus-behind above zero in all data sets (p<1e-10). Sweeps were rare but reliable.

**2009-2010: evaluation and dissociation.** Ventral striatum ensembles decode to reward sites when rats pause at the final choice point on early laps, with no reward present (a06, a07: 5 rats, 104 sessions; early versus late laps F=69.52). van der Meer et al. 2010 (d05) ran the same task and decoder over three areas. Hippocampus (1473 cells, 31 sessions, 6 rats) and ventral striatum (2323 cells, 96 sessions, 5 rats) looked ahead at the high-cost point T4 on early laps. Dorsal striatum (1646 cells, 98 sessions, 5 rats) did not (F=1.78, p=0.18). At the control point T2 no area looked ahead (largest F=0.25). This is the "triple dissociation": a flexible planning system (hippocampus plus ventral striatum) and a habit system (dorsal striatum).

**2012: competing explanations tested.** Papale et al. (a08, a09, a23) tested four accounts on a spatial delay-discounting task: exploration, conditioned orienting, neuroeconomic value equalisation, and search. Only search fit.

**2013-2015: planning signals beyond the choice point.** Pfeiffer and Foster 2013 (a11, a25): in an open arena, sharp-wave-ripple events before a move depicted a path from the current spot to the remembered goal, even for new start-goal pairs. Wikenheiser and Redish 2015 (a12, b10): theta-sequence look-ahead was longer for journeys to far goals.

**2014-2018: extensions.** Regret in restaurant row (a15); active inference model of VTE (a16, a17); human VTE (a10, a22); two-step task (a19, a29).

**2016: the review.** Redish (a01-a04, b01-b05) states three stages. Indecision: both options swept in turn. Planning: only the to-be-chosen option swept. Automation: no forward sweep.

**2020 onward: the challenge.** Kay et al. 2020 (a14, b11): CA1/CA2/CA3 cycle between future paths at 8 Hz during running, not only at head scans. Vollan et al. 2025 (b16): left-right alternating sweeps even in an open field without a choice. Both say sweeping may always be on. A 2026 Nature Neuroscience report on goal-direction sweeps (b17) was not readable.

**2025-2026: engineering side.** Dyna-Think and Dyna-Mind (c05, d06) cite VTE directly and train agents to simulate before acting. Learned planning gates (c07, c06, d12, d14) formalise "plan only when it pays".

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Decoded CA3 location sweeps ahead down one arm then the other at the costly choice point | 3 rats, 4 sessions, 237 spike trains; 0.63 sweeps/s; 0.7 per lap; 9% of choice-point time; mean 153 ms | Johnson and Redish 2007 (d04) | [E] K03 (swept side never shown to predict the choice) |
| Lookahead at the high-cost point only; none at the control T2 | hippocampus 31 sessions, ventral striatum 96, dorsal striatum 98; T2 largest F=0.25 | van der Meer 2010 (d05) | [E] |
| VTE at hard points, not easy ones | last T of multiple-T; restaurant row near-threshold offers | Redish 2016 (a03, b02) | [E] K01, replicated by a Tokyo lab (d16) and 325 humans (d15) |
| Difficulty raises VTE in an independent lab | 3 difficulty levels (0v4, 1v3, 2v2 pellets); VTE up with difficulty and choice time | Amemiya 2014 (d16) | [E] (abstract only) |
| Humans show VTE-like pausing on hard offers | 325 people (144 + 147 + 34) | Huynh 2021 (d15) | [S] |
| VTE falls with automation, returns after change | first-choice VTE vs repeats rho -0.205, p=0.0156, 7 rats, 357 sessions | Hasz and Redish 2018 (a19, b09) | [E] K02 |
| VTE tied to adjustment laps where choice matters | 33% / 25% / 14% of laps (titration / investigation / exploitation); 14 rats; 12,058 laps; d about 0.2 | Papale 2012, 2016 (a08, a13) | [S] K05 |
| Reward-like ventral striatal signal at choice point, early laps | 5 rats, 104 sessions, F=69.52 early vs late | van der Meer and Redish 2009 (a06, a07) | [S] K04 |
| Lookahead distance follows trip length and predicts destination | F(2,20268)=172.09 at departure; F=0.56 at arrival; 4 rats, 1263 cells, 26 sessions | Wikenheiser and Redish 2015 (b10) | [S] K06 |
| Replay before a move depicts path to goal, also from new places | 4 rats; 2028 events, none failed shuffle at P>0.02; mean 103.6 ms | Pfeiffer and Foster 2013 (a11) | [S] K09 |
| Ripple rate inversely related to VTE; disruption raises VTE | 1461 control vs 1719 disruption passes, z=-17 | Papale 2016 (a13) | [S] K10 |
| Constant 8 Hz cycling between futures during running | 12 rats, 1756 cells; 1485 of 1644 theta-entrained; 1683 passes, 7 rats; 125 ms per cycle | Kay 2020 (a14, b11) | [E] K08 |
| Alternating sweeps in an open field without a choice | 16 rats, 48.0 +/- 5.2% of theta cycles; 79.8% vs 61.1% shuffled triplets | Vollan 2025 (b16) | [S] |
| CA1 theta sequences code the unchosen option; prefrontal codes the actual choice | 9 rats; accuracy 92.5% inbound, 80.8% outbound | Tang 2021 (b12) | [S] |
| Lesion effects on VTE | Bett: accuracy impaired F(1,9)=12.3, 6 lesion + 5 sham; VTE group effect in visual task F(1,9)=0.14, p=0.72 | Bett 2012 (d01, b07); Hu and Amsel 1995 (b08, not opened) | [C] K07 |
| Place strategy and place-response conflict link to VTE (human) | 20 participants; IdPhi vs duration r=0.502, vs length r=0.431 | Santos-Pata 2018 (a10) | [E] K11 (small human N) |
| Within-lap deliberation at two points weakly correlated | median rho 0.0215, 357 sessions; after rare transition VTE rises | Hasz and Redish 2018 (b26) | [S] K12 |
| zIdPhi alone does not separate hand-scored VTE | KNN acc 0.86, AUC 0.93; SVM acc 0.86, AUC 0.95; zIdPhi K-S d=0.65-0.68 | Miles 2021 (b14) | [S] |
| Stress raises VTE on easy trials without performance gain | abstract only | Amemiya 2020 (d17) | [S] K24 (boundary) |
| GPT-4 plain Blocksworld plan generation | 206/600 (34.3%); obfuscated 26/600 (4.3%), randomised 12/600 (2%) | PlanBench (d02) | [E] K15 |
| CogEval GPT-4 shortest path one cluster away | 0 of 30 at temperature 0; 1-step ARI 0.99, 3-step 0.55, n-step 0.47, revaluation 0.21 | Momennejad 2023 (c01) | [E] K15 |
| o1-preview on obfuscated planning | Blocksworld 587/600 (97.8%); Mystery 247/600 (41.6%) zero-shot, 317/600 (52.8%) one-shot; randomised 224/600 (37.3%); 20-40 step plans 23.63% | Valmeekam 2024 (d07) | [S] K26 |
| Verifier loop | hard Blocksworld to 98.2% within 7 iterations; Sokoban 12.7% to 43.6% | Valmeekam 2024b (d08) | [S] |
| MCTS over imagined states (RAP) | 2/4/6-step: RAP(10) 1.00/0.86/0.26, RAP(20) 1.00/0.88/0.42; CoT 0.17/0.02/0.00; GPT-4 CoT 0.50/0.63/0.40 | Hao 2023 (c04) | [S] K16 |
| Adaptive lookahead beats fixed | ALFWorld 41.43 vs 28.57 (prompt-only); without learned horizon 88.57 falls to 71.42 | Imagine-then-Plan (c06, c25) | [E] K17 |
| Planning frequency has a middle optimum | 70B Crafter: never 0.343 / 560 tokens; every 4 steps 0.379 / 11,511; always 0.349 / 38,836 | Paglieri 2025 (c07, d14) | [E] K17, K24 |
| Skip reasoning when not needed | AdaptThink -53.0% length, +2.4 points; metareasoning -23 to -45% tokens; RACE -32 to -80% | c08, c09, d11 | [E] K18, K22 |
| Token entropy flags wrong steps better than sample disagreement | ROC-AUC 0.710 (mean token entropy), 0.704 (sequence prob), 0.665 (semantic entropy), 0.545 (number of semantic sets); 2411 ALFWorld steps | ReDAct (d09) | [S] K21 |
| Gated escalation beats random at matched calls | perplexity gate matched the large model with about 15% of steps deferred | ReDAct (d10) | [S] |
| Gate needs history | removing history: Box Push 4.5x worse, Fetch 1.7x worse | Labiosa and Hanna 2026 (d12) | [S] K23 |
| Unchosen-branch probe in an LLM failed | Gemma-4-31B: paired accuracy 0.020 vs 0.195 baseline, 293 pairs | Sion 2026 (b18, b24) | [E] K14 (single preprint) |

## 4. Mechanisms and models (engineer's view)

**4.1 The three-stage controller (Redish 2016).** State per choice class: INDECISION, PLANNING, AUTOMATION.
- Start: no model, no VTE (first exploration shows none; b03).
- INDECISION: options are unranked. Enumerate both, evaluate each, pick. Cost high.
- PLANNING: one option is favoured. Simulate only that one, as a check.
- AUTOMATION: answer repeated and stable. Skip simulation, emit the stored policy.
- Back to INDECISION on contingency change, devaluation or surprise (a03, K02, K12).
Implement as a small table keyed by problem class holding recent outcome history and a stability counter. Code updates it, not the model.

**4.2 Three-step deliberation.** (1) Find possible options from a model. (2) Evaluate each outcome (ventral striatum, early laps only; K04). (3) Select. In an LLM scaffold: generate options, score each with a check or value estimate, select in code (G5). The evaluation step must use real output, not opinion (G2, G10).

**4.3 The trigger.** In rats the trigger is knowing the model but not the best action, at a high cost of error (a03). Prelimbic cortex is proposed as the starter (a04). Engineering proxies, ranked by evidence in this folder:
1. Failed or missing check (verifier failure). Strongest by G2 and G3.
2. Mean token entropy or sequence probability of the action: ROC-AUC 0.71 for flagging wrong ALFWorld steps (d09).
3. Unexpected observation (surprise): VTE at the second choice point rose after rare transitions (a29, b09).
4. Progress history plus goal distance (d12).
5. Sample disagreement: weak (AUC 0.545 for number of semantic sets).
Add a cost cap. The active inference model (a16) says search only when the epistemic value of a sweep exceeds the cost of acting. Rule: expected information gain minus token cost must be above zero.

**4.4 Depth control.** Look-ahead distance grows with distance to the goal and predicts the destination (b10). Rule: planning horizon h = f(distance to goal), not fixed. Imagine-then-Plan (c25) found fixed k peaks in the middle and then drops while cost keeps rising.

**4.5 Goal-first replay.** Pfeiffer and Foster (a25): before moving, replay runs from here to the goal, including from novel places. Rule: write the goal state first, then fill the path (the same idea as O5 work backwards).

**4.6 Always-on alternative cycling (Kay 2020).** One alternative per theta cycle (125 ms), always on. Engineering analogue: cheap alternation, one short alternate candidate per step, escalating only on a signal. This has a different cost model from G1 and is untested for LLMs (U2).

**4.7 Simulate-then-act loops in LLMs.**
- RAP: LLM is world model and policy; MCTS over imagined states (c04).
- Dyna-Think and Dyna-Mind: write the predicted next state before acting; ReSim from search trees; Dyna-GRPO online RL (c05, d06). Simulation score correlates with success, r=0.46 to 0.96 across methods.
- LRM-Modulo: generate, verify with an external sound checker, feed back (d08).
- Surprise-prioritised replay (Curious Replay, c14) and gain-times-need replay order (Mattar and Daw, c20; not opened).

**4.8 Gate designs.** Learned gates (d12, c07, d11, c08) read uncertainty, progress history and goal distance. The RACE skip label comes from how much the likelihood of the reference action drops when earlier reasoning is removed (d11). All were trained. A prompt alone failed to make a model plan dynamically (c07).

## 5. What holds up

**Replicated.**
- Hard-point VTE: independent Tokyo lab (d16), 325 humans (d15), human virtual maze (a10, a22, b15). [E]
- Fall with automation, return after change: several labs and tasks (a03, a19, b03, b20). [E]
- Founding sweep result: re-found with a different decoder in d05 and again by Kay 2020. [E]
- Adaptive over fixed lookahead, and skip-when-easy, in LLM agents: four or more independent sources (c06, c07, c08, c09, d11, d14). [E]

**Failed, contested or limited.**
- Sweep-to-choice link: studies failed to link the decoded direction to the eventual choice (b04). Tang 2021 found CA1 sequences coding the unchosen option (b12). Sweeps look like option generation and may not be the decision itself.
- Lesions: Hu and Amsel found fewer VTE; Bett 2012 found none in visual discrimination but removed extra VTE in spatial reversal; lesions can raise late VTE (b05, b23, d01). [C]
- Sweeps are not limited to hard points: 8 Hz cycling during running (Kay), open-field sweeps (Vollan). [E] that sweeping is widespread. So VTE is a read-out, and G1 is a cost rule for our agent, not a copy of biology.
- Behavioural proxy: zIdPhi alone did not separate hand-scored VTE (Miles 2021, b14). Trajectory features did (AUC 0.93-0.95).
- Small effects: Papale d about 0.2; Hasz rho 0.02 to 0.27.
- Small samples: 3 to 14 rats; 20 humans in Santos-Pata. The 2007 paper had 3 rats and 4 sessions.
- No independent-lab replication found for goal-distance look-ahead or goal-first replay (d18).

**Moderators.**
- Learning stage, rule change, reward devaluation (a03).
- Cost of error: high-cost point only (d05).
- Strategy: place versus response, and conflict between them (b15, b22).
- Surprise: unexpected transitions (a29).
- Chemistry: a cannabinoid agonist raises VTE, clonidine lowers it (a04); noradrenaline tracks difficulty (d16).
- Stress: raises VTE on low-demand trials with no gain (d17).

**Interventions that worked (LLM side).**
- Learned adaptive horizon: ALFWorld 88.57 vs 71.42 without horizon learning (c06).
- Planning every 4 steps vs always: 0.379 vs 0.349 reward at 3.4x fewer tokens (70B, d14).
- External verifier loop: 98.2% on hard Blocksworld (d08).
- Reasoning skip: -32% to -80% tokens at about equal success (d11).

**Did not work.**
- BFS or DFS instructions to GPT-4: partial, task-specific gains (c02). Chain of thought: perfect on one shortcut task, 0.50 on another (c23).
- A prompt alone to set planning frequency (c07).
- Removing self-consistency action sampling in SAND hurt (d13).
- The Gemma-4-31B unchosen-branch probe (b18).
- More planning on weaker models: 8B degraded, Gemini 2.5 Flash worse with more planning on POGS (d14).

## 6. Language models

No study tests an LLM for VTE or sweeps (K14, c22: about 25 arXiv queries). What exists is indirect.

**Planning without search is weak.**
- PlanBench (2022-23): GPT-4 34.3% on Blocksworld; 4.3% when names are obfuscated; Instruct-GPT3 6.8% (d02). Obfuscation points to pattern matching, not search.
- CogEval (2023, 8 LLMs): GPT-4 0/30 on shortest path one cluster away at temperature 0 (c01). Failure types: invented edges, overlong paths, loops.
- Reasoning models: o1-preview 97.8% Blocksworld but 41.6% (zero-shot) and 52.8% (one-shot) on Mystery, 37.3% randomised; 23.63% on 20-40 step plans; 40-110 s and about 20x cost per item (d07). Plain LLMs stay below 5%.
- All of these are 2022-2024 models. No 2025-2026 reasoning-model number was found.

**Explicit search over imagined states helps.**
- RAP (LLaMA-33B base): 1.00/0.86/0.26 vs CoT 0.17/0.02/0.00 (c04). No equal-token comparison with best-of-N.
- Verifier loop on o1: 98.2% (d08). A cheap model in a verifier loop matched o1-mini at similar cost on calendar scheduling ($2.48 for 97% vs $2.70 for 94%).

**Simulate before acting.**
- Dyna-Mind (Qwen2.5-7B): ALFWorld 92.5 and Sokoban 82.5 with Dyna-GRPO; ReAct 35.4 and 25.8 (d06). Distill(ReSim) writes 11x fewer tokens than Distill(R1). It always simulates; there is no skip rule.
- Dyna-Think on OSWorld: 23.2-26.6 vs R1 31.2 on single runs; best-of-n 44.3 vs R1 44.8 with about 2x fewer tokens (c05, c24).

**Adaptive lookahead and gates.**
- Imagine-then-Plan: prompt-only 41.43 vs ReAct 28.57 on ALFWorld (Qwen3-8B); trained 88.57 (c06).
- Learning When to Plan: Crafter 70B every 4 steps 0.379 vs always 0.349 vs never 0.343; SFT+RL 8B dynamic 0.387 at 1,714 tokens (d14). The optimum shifts with model size.
- ReDAct: token-level uncertainty flags wrong steps (ROC-AUC 0.704-0.710) better than sample disagreement (0.545-0.665); a perplexity gate matched the large model with about 15% of steps deferred (d09, d10).
- SAND: ALFWorld unseen 91.8 vs SFT 71.6 (Llama-3.1-8B) at 2-3x tokens per task; best-of-5 costs 5x (d13).
- RACE: tokens -32% to -80% vs SFT+RL at about equal success (d11). AdaptThink: -53.0% length, +2.4 points (c08). Metareasoning: -23% to -45% tokens (c09).
- Gate ablation: removing history made Box Push 4.5x worse (d12).

**Internal evidence.**
- Claude 3.5 Haiku plans rhymes ahead: planned-word features at the newline; injecting an end word worked in 70% of 25 poems (b19). This is forward planning in a model, not choice-point search.
- The unchosen-branch probe in Gemma-4-31B failed: 0.020 vs 0.195 baseline (b18).

**Memory, not sweeps.** HippoRAG: up to 20% gain on multi-hop QA, 10-20x cheaper than IRCoT (c11). This is hippocampal indexing, not VTE.

## 7. What our agent should take

### Add now (established)

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| Lookahead only where a hard point is detected; never on a schedule. Already G1; this adds biological and LLM-agent support. | G1 | [E] | K01, K17; a03, d16, d15, c07, d14 |
| Keep a per-class stage state (new, undecided, planning, automatic) in S0; skip lookahead when the class is stable and passing. | S0 / S9 memory | [E] | K02; a03, b03, a19, d11 |
| Re-open deliberation after a contradiction or changed contract (code-detected). | S6 trigger | [E] | K02; a03, a29 |
| Cap lookahead budget per step and per problem; log tokens against gain. | G7 / G12 | [E] | K24; d14, d17 |
| Do not use a fixed global planning frequency; set it by difficulty and model. | G12 | [E] | K17; d14 |
| Skip reasoning on turns already supported by an earlier plan. | G11 | [E] | K22, K18; d11, c08, c09 |
| Keep an external check on every plan; never treat a model's own plan as verified. | G2, G3, S8 | [E] | K15, K26; d02, d07, d08 |
| Do not claim LLMs "sweep"; VTE is a design metaphor. | memory note | [E] | K14 |

All of these fit SCHEMA.md as it stands. They confirm G1, G11 and G12. No new state or operator comes from this subfield.

### Test first (not established)

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| Token-entropy or sequence-probability trigger for lookahead, versus self-disagreement | G1 signal | [S] | K19, K21; d09, c10 |
| Cheap always-on alternative sampling versus on-signal lookahead | G1 | [C] | K08; a14, b16 |
| Surprise-triggered replanning versus a step-index schedule | S6 trigger | [S] | K12; a29, b26 |
| Goal-distance-dependent planning horizon | depth control / O5 | [S] | K06; b10, c25 |
| Goal-first path writing before forward generation | O5 / S3 | [S] | K09; a25 |
| Early-both, later-one alternative schedule per problem class | S3 / S-state | [S] | K03; d04, a02 |
| Predicted-outcome check of one action before acting | O / S4 | [S] | K20; c05, d06 |
| Progress signal added to the gate | G1 / S6 | [S] | K23; d12 |
| Explicit value check on each imagined branch early in a class | S4 | [S] | K04; a06 |
| Search over imagined states versus best-of-N at equal tokens | O (search) | [S] | K16; c04 |

## 8. Concrete tests on our bench

Both arms at equal tokens, setup cost counted (G7). Report effects with a paired bootstrap interval.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 signal gate vs always vs never | Obfuscated planning (Mystery Blocksworld style); ARC-like items with a check | always lookahead; never; lookahead only when the entropy trigger fires | pass rate at equal tokens | gated at least equal to always at about 3x fewer tokens (Paglieri: 0.379 vs 0.349) |
| T2 trigger comparison | Same items; 4-step tool tasks | token entropy; sequence probability; self-disagreement; verifier failure | AUC for step error; pass rate when used as trigger | entropy AUC about 0.7; disagreement 0.55-0.66 (d09) |
| T3 always-on alternation vs on-demand | Mixed hard items | one cheap alternate per step plus signal escalation; signal only | pass rate at equal tokens | unknown; small gain if the Kay picture transfers |
| T4 surprise trigger | Task with a mid-run rule change or rare transition | replan on surprise; replan every k; never | recovery rate after change; tokens | surprise beats schedule at lower tokens |
| T5 depth by goal distance | Multi-step planning with known goal distance | h = f(distance); fixed h=1; fixed h=4 | success; tokens | adaptive beats fixed (c25) |
| T6 goal-first | Planning items with a clear goal state | backward then forward; forward only | success | modest gain on obfuscated items |
| T7 skip on stable class | Repeated item classes with one rule shift | skip after 3 passes; never skip | tokens saved; error after the shift | tokens down 30% or more, no loss before the shift |
| T8 imagined-branch search vs best-of-N | Blocksworld 4 and 6 step | tree search; best-of-N | pass rate | RAP-like gain, likely smaller with strong models |
| T9 verifier loop | Hard planning | loop with sound checker up to 7 iterations; single shot | pass rate; cost | large gain (d08) |

Log in S9: tokens spent in lookahead, trigger type, pass or fail, class.

## 9. What does not transfer, and why

- **Anatomy and timing.** Theta cycles, CA3 and ventral striatum have no LLM counterpart. The unchosen-branch probe in Gemma-4-31B failed (b18).
- **Hippocampal lesions.** Mixed, and no use for scaffold design (K07).
- **The sweep as the choice mechanism.** Unproven even in rats (b04).
- **Constant 8 Hz cycling.** A sweep costs the brain almost nothing. Tokens cost money, so always-on cycling may not pay (open, U2).
- **Rat tasks.** Mazes, 3 to 14 animals, one proxy, spatial structure. Text tasks differ.
- **Human VTE data.** Thin (20 participants; 325 in one online study). Pausing is not shown to predict accuracy.
- **Drug and stress effects.** They show VTE is not a pure quality signal (d17).
- **Learned gates.** ITP, Paglieri, RACE, AdaptThink and SAND train the gate with RL or SFT. We do not train. A prompt alone failed to set frequency (c07), so our gate must be code.
- **Model age.** PlanBench and o1 numbers are 2022-2024.
- **Dyna-style training.** Gains from Dyna-GRPO need training.

## 10. Open questions

1. Which trigger best marks a hard point in an LLM at equal tokens: entropy, self-disagreement, surprise, or verifier failure? ReDAct compares error flags, but nobody used them to trigger lookahead.
2. Does signal-gated lookahead beat cheap always-on alternative sampling on current reasoning models?
3. Does surprise, not step index, re-open deliberation and help an LLM agent on ALFWorld-style tasks?
4. Do 2025-2026 reasoning models still need external search on obfuscated planning, and is search worth its tokens?
5. Does the Goldilocks planning frequency shift with horizon and model size, and can it be set without training?
6. What does the 2026 Nature Neuroscience goal-direction sweep paper report (b17), and when does it say simulation is skipped?
7. Is there an independent replication of goal-distance look-ahead and goal-first replay?
8. Does VTE-like pausing predict accuracy or strategy in humans at scale, including with LLM help?
9. Can a decodability probe pass on any LLM, showing unchosen branches are represented before the answer?
10. Does the sweep decide the choice, or only generate options?

## 11. Sources

[V] opened (this session or the earlier pass); [M] snippet only.

- [V] Redish 2016, Vicarious trial and error, Nat Rev Neurosci: https://pmc.ncbi.nlm.nih.gov/articles/PMC5029271/
- [V] Johnson and Redish 2007, CA3 paths forward (read in d04): https://pmc.ncbi.nlm.nih.gov/articles/PMC6673267/ (DOI https://doi.org/10.1523/JNEUROSCI.3761-07.2007)
- [V] van der Meer, Johnson, Schmitzer-Torbert, Redish 2010, Triple dissociation: https://pmc.ncbi.nlm.nih.gov/articles/PMC4020415/
- [V] van der Meer and Redish 2009, Covert expectation-of-reward: https://doi.org/10.3389/neuro.07.001.2009
- [V] Papale et al. 2012, delay discounting: https://pmc.ncbi.nlm.nih.gov/articles/PMC3774285/ ; [M] journal PDF: https://link.springer.com/content/pdf/10.3758%2Fs13415-012-0097-7.pdf
- [V] Pfeiffer and Foster 2013: https://pmc.ncbi.nlm.nih.gov/articles/PMC3990408/
- [V] Wikenheiser and Redish 2015: https://pmc.ncbi.nlm.nih.gov/articles/PMC4428659/
- [V] Papale et al. 2016, SWRs and VTE: https://pmc.ncbi.nlm.nih.gov/articles/PMC5145752/
- [V] Kay et al. 2020, Constant sub-second cycling: https://pmc.ncbi.nlm.nih.gov/articles/PMC7126188/
- [V] Steiner and Redish 2014, regret: https://pmc.ncbi.nlm.nih.gov/articles/PMC4113023/
- [V] Pezzulo et al. 2016, active inference: https://pmc.ncbi.nlm.nih.gov/articles/PMC4918783/
- [V] Bett et al. 2012: https://www.frontiersin.org/articles/10.3389/fnbeh.2012.00070/pdf
- [V] Hasz and Redish 2018: https://www.frontiersin.org/articles/10.3389/fnint.2018.00030/pdf
- [V] Santos-Pata and Verschure 2018: https://doi.org/10.3389/fnbeh.2018.00237
- [V] Tang, Shin, Jadhav 2021: https://pmc.ncbi.nlm.nih.gov/articles/PMC7993991/
- [V] Stout et al. 2022: https://www.nature.com/articles/s41598-022-14707-8.pdf
- [V] Miles et al. 2021: https://www.frontiersin.org/articles/10.3389/fnins.2021.676779/pdf
- [V] Schmitzer-Torbert 2020 preprint: https://psyarxiv.com/f8rhn/download
- [V] Vollan et al. 2025: https://pmc.ncbi.nlm.nih.gov/articles/PMC11946909/
- [V] Huynh et al. 2021, human restaurant row: https://pmc.ncbi.nlm.nih.gov/articles/PMC8072010/
- [V] Amemiya et al. 2014 (abstract): https://pubmed.ncbi.nlm.nih.gov/24480363/ ; Amemiya et al. 2020 (abstract): https://pubmed.ncbi.nlm.nih.gov/32693161/
- [M] Hu and Amsel 1995: https://pmc.ncbi.nlm.nih.gov/articles/PMC41724/
- [M] Muenzinger 1938 and Tolman 1938-39 (via Redish 2016)
- [M] Conflict between place and response navigation strategies, 2013: http://learnmem.cshlp.org/content/20/3/130.full.pdf
- [M] Mattar and Daw 2018; Foster and Wilson 2006 (no URL recorded)
- [M] Hippocampal theta sweeps indicate goal direction, Nat Neurosci 2026 (blocked): https://doi.org/10.1038/s41593-026-02365-2
- [V] Sion 2026, Before the Choice: https://arxiv.org/pdf/2611.25170
- [V] Lindsey et al. 2025, Biology of a Large Language Model: https://transformer-circuits.pub/2025/attribution-graphs/biology.html
- [V] Momennejad et al. 2023, CogEval: https://arxiv.org/abs/2309.15129
- [V] Valmeekam et al., PlanBench: https://arxiv.org/pdf/2206.10498
- [V] Valmeekam, Stechly, Kambhampati 2024: https://arxiv.org/pdf/2409.13373 ; Planning in Strawberry Fields: https://arxiv.org/pdf/2410.02162
- [V] Hao et al. 2023, RAP: https://arxiv.org/abs/2305.14992
- [V] Yu et al. 2025, Dyna-Think: https://arxiv.org/abs/2506.00320 ; Dyna-Mind: https://arxiv.org/pdf/2510.09577
- [V] Liu et al. 2026, Imagine-then-Plan: https://arxiv.org/abs/2601.08955
- [V] Paglieri et al. 2025, Learning When to Plan: https://arxiv.org/pdf/2509.03581
- [V] AdaptThink: https://arxiv.org/abs/2505.13417 ; Rational Metareasoning: https://arxiv.org/abs/2410.05563
- [V] Wang et al. 2025, high-entropy tokens: https://arxiv.org/abs/2506.01939
- [V] ReDAct: https://arxiv.org/pdf/2604.07036
- [V] Cheng et al. 2026, RACE: https://arxiv.org/pdf/2610.12061
- [V] Labiosa and Hanna 2026: https://arxiv.org/pdf/2607.16421
- [V] Xia et al. 2025, SAND: https://arxiv.org/pdf/2507.07441
- [V] HippoRAG: https://arxiv.org/abs/2405.14831
- [V] Whittington et al. 2022: https://arxiv.org/abs/2112.04035 ; Whelan et al. 2021: https://arxiv.org/abs/2102.11914 ; Kauvar et al. 2023: https://arxiv.org/abs/2306.15934 ; He et al. 2026: https://arxiv.org/abs/2609.13219 ; Kryven et al. 2025: https://arxiv.org/abs/2504.20628 ; Peyrache 2022: https://arxiv.org/abs/2205.02665

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 11 established claims: 7 confirmed as written, 4 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **B05.09-K02** (now single-source: the sources are not independent). Redish 2016, Papale 2012 and Hasz and Redish 2018 all come from Redish's lab, and the devaluation and place-response return of VTE is taken from the Redish review's secondary citations; Hasz and Redish also found VTE at the second choice point did not fall with repeats, so 'a state tied to learning stage' is not uniform.
- **B05.09-K11** (reworded: the sources support less). Santos-Pata 2018 (N=20) shows VTE-like IdPhi falls with learning and tracks duration and length, and Schmitzer-Torbert 2020 (a non-peer-reviewed preprint) links VTE to place strategies in humans, but neither listed source tests place-response conflict, and no listed source covers the rat finding (Schmidt 2013 appears only as a reference). Corrected claim: In human virtual navigation, VTE-like head scanning (IdPhi) falls over trials and predicts route duration and length (Santos-Pata and Verschure 2018, N=20), and reorientation and pausing rise with the use of place strategies, especially at high-cost decision points (Schmitzer-Torbert 2020, preprint); the rat place-response conflict effect on VTE (Schmidt et al. 2013) was not among the opened sources.
- **B05.09-K15** (reworded: the sources support less). Numbers verified (206/600, 26/600, CogEval 0/30 at temperature 0) but they describe GPT-4-era models; the same research thread's o1 follow-up (listed source) reports o1-preview 97.8% on Blocksworld and 41.6% on Mystery Blocksworld, so 'planning in LLMs is weak' is not general. Corrected claim: GPT-4 (2022-23 era) planned weakly: 206/600 (34.3%) on plain Blocksworld, 26/600 (4.3%) with obfuscated names, and 0 of 30 at temperature 0 on a hard CogEval shortest-path item; later reasoning models do much better (o1-preview 97.8% on Blocksworld, 41.6% on Mystery Blocksworld) but still degrade with obfuscation and plan length.
- **B05.09-K17** (number corrected). The 28.57 ALFWorld figure is the RAP baseline; the ReAct baseline for prompt-only ITP-I (Qwen3-8B) is 19.29, so '41.43 vs 28.57 prompt-only' mislabels the comparison. Corrected claim: Adaptive depth or frequency of lookahead beats fixed settings: Goldilocks planning frequency (Llama-3.3-70B, 100 seeds), Imagine-then-Plan (prompt-only ITP-I 41.43 on ALFWorld with Qwen3-8B vs 19.29 ReAct and 28.57 RAP) and fixed-k success peaking at a middle k (k=3).
