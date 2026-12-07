# The single-agent thinking schema

*Living specification. Version 0.3, 2026-12-07. This file says how one agent thinks: the states it moves through,
the code-checked rules that move it, the operators it may apply, and the guardrails it may never break. It changes
only by the rules in section 8. Every element carries its evidence status, so we always know what is backed by
research, what is our own data, and what is still a guess.*

Sources: `00_PLAN.md` (design and our measurements), `fields_v2/00_SYNTHESIS.md` and the twelve briefs
`fields_v2/NN_*/BRIEF.md` (cited as F01 to F12), `fields/08_gap.md` (correlated errors). From v0.3: `MASTER_SYNTHESIS.md` and `merge/parts/*.md` (merge of all 5,054
established or refuted claims from `../thinking_sciences/`; row ids like G2-C1 point to a part file, which lists the claim ids).

**Status marks**

| Mark | Meaning |
|---|---|
| **[E]** | established: two or more independent sources agree (claims.jsonl status "established") |
| **[O]** | our own measurement |
| **[S]** | single source or contested; usable, but test first |
| **[D]** | design choice with no direct evidence; a placeholder to replace |
| **[P]** | proposed by the v0.3 merge from established claims; not live until it wins our equal-token test (section 8). Strength A/B from `MASTER_SYNTHESIS.md` |

---

## 1. Who does what

- **The program** decides every transition, counts, compares, runs checks and keeps the budget. It is plain code.
- **The model** only fills a slot: write an attempt, restate a problem, apply one operator, explain one failing
  output. It never decides what happens next, and it never grades its own answer without a check.

Reason: judged steps add noise and counted steps do not; models favour their own text when judging; written
reasoning is not a reliable record of how the model decided. **[E]** (F08, F12, F11)

**One agent by default.** Multi-agent setups, debate or role splits enter only if they beat this single agent at equal
thinking tokens. **[E]** (G9) ; wording **[P]** A (general_other-C1, none_01-C6)

---

## 2. Guardrails (never broken, whatever the state)

| # | Guardrail | Status |
|---|---|---|
| G1 | **Doubt only on a signal.** Rethink, reframe or search for alternatives only after a check fails, attempts disagree, or the impasse detector fires. Never on a schedule. | **[E]** F07, F10, F11, F12; **[O]** word puzzles 92% plain vs 75% with forced doubt; **[P]** B: signals must be code-visible (model confidence, its own "maybe wrong", a judge score are not signals); a rethink adds a candidate to the pool, never silently replaces the prior one (G1-C2/C3) |
| G2 | **Revise only from real output.** A revision must cite the actual failing output, which code locates. No revision from the model's opinion alone. | **[E]** F12, F11, F03; models find errors poorly but fix them well once shown; **[P]** A: no revision from a dry-run or a guessed error location (G2-C1); B: same-model or same-family approval is not evidence (G2-C3) |
| G3 | **A pass must be on something the answer was not fitted to:** a held-out example, a symmetry, a mutated input. Fitting the given examples is not proof. | **[E]** F07, F12; **[O]** two ARC programs fit every example and were wrong; **[P]** B: compile-only or always-true tests are not a pass; audit the checker for vacuous passes (general_G_05-C4) |
| G4 | **Samples from one model are not independent.** Agreement is a hint, never proof. No persona or strategy voters on single-answer problems. No extremizing votes. | **[E]** F12, gap brief; **[O]** 92% vs 75%; **[P]** B: agreement may route spend or stop sampling, never pass an answer; count same-source checks once; mixing vendors or personas does not fix shared errors (G4-C1..C6) |
| G5 | **Code selects.** Ranking, voting, grouping and probability normalising are done in code (forcing probabilities over exclusive answers to sum to 1 cut error about 35%). A model judge or critic, if used, sees no authorship, no majority and no proposed answer, and its scores are length-normalised: models conform to a stated answer and favour longer text. | **[E]** F08 (coherence, sycophancy), F05 (verbosity bias), F10; **[P]** B: a judge may order but never gate a pass when a code check exists; prefer another model family and shuffled order (G5 parts, general_G_03) |
| G6 | **Never abstain on the first pass.** If nothing passes, submit the best attempt so far. | **[O]** a scaffold that abstained scored 0%; **[P]** code-gated ask or no-fit stays test-first only (general_G_06-C9) |
| G7 | **The schema must pay for itself.** Every element is kept only if it wins at equal tokens against the plain model. Setup cost is counted. | **[O]** the 0% scaffold spent its budget on setup; **[P]** A: beat a tuned plain arm **and** best-of-N at equal **total** tokens, setup and re-sent context counted; every comparison logs that arm (G7-C1) |
| G8 | **Novelty is judged by running, not by a model's opinion.** The generating model is never the final selector of ideas: model judges rank ideas near chance and rate rewrites of prior work as novel. | **[E]** F01, F05 (4 independent sources); **[P]** B: LLM novelty or quality scores never gate survivors (G8-C1/C2) |
| G9 | **No debate.** Several agents arguing does not beat plain voting at matched cost; most of its gain is extra sampling, and its errors are correlated. | **[E]** F08, F10, F12 (3 to 4 sources each); **[P]** A: confirmed at matched calls; evidence mostly older and open models, so our own equal-token run is the standing check (G9-C1) |
| G10 | **Reasoning text is not evidence.** Decide from outputs and checks, never from what the reasoning claims. Written reasoning often omits the real cause of the answer; reasoning models admitted using a planted hint under 20% of the time. | **[E]** F11, F12 (4 sources); **[P]** B: also not evidence: insight or "Oh!" language, model-written execution narratives, self-reports of no bias, mid-trace Wait/Aha markers, verbal confidence (G10-C1/C2) |
| G11 | **Think briefly by default.** Cap reasoning length per mode. Prefer several short independent attempts over one long one. Extra thinking lowers accuracy on easy items and on tasks with distractors; plain answers win at low complexity; parallel attempts with a vote beat extended thinking at equal compute. | **[E]** F11 (8 sources), F12, F06; **[P]** A: at the length cap restart fresh rather than force-extend; gate long reasoning by class (maths and symbolic yes; perceptual often no) (G12-C1..C4, general_G_01-C1, none-C5) |
| G12 | **Spend by difficulty, and search only where there is a foothold.** Allocate budget per problem, not uniformly (over 4x more efficient). Grow the idea tree or resample heavily only if the problem class already has some success; search lifts a small model only where it has non-trivial success to start with. | **[E]** F12; **[P]** A: difficulty from code-held Pass@1 bins; adaptive stop when a check passes or a short agreement window is stable; no default MCTS when sampling matches it (G12-C1..C4, S6-C2/C3) |
| G13 | **Hold under challenge** (proposed). After a code or tool pass, do not flip on bare pushback, repetition, tone or authority unless new checkable evidence appears or code locates a failing output. Log wrong-flips and corrections separately. | **[P]** B, test 6 (general_G_06-C1, general_G_04-C3) |
| G14 | **No unobserved claims** (proposed). Every number in the final answer cites a logged observation or tool line; code counts unsupported numbers. | **[P]** B, test 18 (general_G_06-C3) |

---

## 3. The state graph

```
                 ┌──────────────────────────────────────────────────────────────┐
                 │                                                              │
 S0 GATE ─► S1 UNDERSTAND ─► S2 REPRESENT ─► S3 GENERATE ─► S4 TEST ──pass──► S7 SELECT ─► S8 VERIFY ─► S9 LOOK BACK
                                 ▲               ▲              │
                                 │               │            fail
                                 │               │              ▼
                                 │               └──────── S5 REVISE
                                 │                              │ impasse
                                 │                              ▼
                                 └──────────────────────── S6 IMPASSE ─► pick operator ─► SUBGOAL (re-enters S1)
```

| State | What happens | Leaves when (checked by code) | Status |
|---|---|---|---|
| **S0 GATE** | Look up the problem class: is there a check, is the answer small and exact or open, what is this class's plain pass rate. Choose the mode: direct, short reason, step-by-step, checked, or open. | always, to S1 | **[S]** every field asks for it, none supplies one; rests on our data; **[P]** A: plain pass rate is code-held Pass@1 in bins (easy 50-100%, medium 10-50%, hard 0-10%); never ask the model how hard an item is (S0-C2, S0-C6); B: prefer the heavy checked path on maths and symbolic classes (none-C5) |
| **S1 UNDERSTAND** | Restate the task in its own words; say what makes an answer correct. Keep the original wording beside it. **Input hygiene:** code moves suggestive material that is not part of the task (a stated guess, an appeal to authority, an irrelevant number) into a marked block, so attempts are not anchored on it. | always, to S2 | **[E]** F03 (representation), F12 (wording changes move accuracy); harm of suggestive cues **[E]** F07 (3 sources, small models hit most); the remedy itself **[S]**; **[P]** B: also move user or peer stance, authority labels, supplied hypotheses and irrelevant sentences into the marked block; filter or rewrite rather than tell the model to ignore (S1 parts, general_G-C4) |
| **S2 REPRESENT** | Study every example: what changes, what stays, how examples differ. Write 1 to 4 candidate rules in plain words. Skipped in direct mode. | always, to S3 | **[E]** F03, F11 (self-explanation); **[P]** B: optional code-owned live working state for multi-hop and state-tracking classes (general_S) |
| **S3 GENERATE** | Produce attempts, **each in a fresh context that shows no other attempt**: early output constrains later output, and one model's samples are already alike. In direct and checked modes, 2 to 4 short independent attempts (G11). In open mode: isolated attempts from the bare task, typical answer first, then elsewhere; code keeps a history of directions tried and assigns untried ones; some attempts are grounded in retrieved distant analogues or literature; many draws, then code selects. | always, to S4 | **[E]** F02, F06 (LLM fixation), F05 (program tracks history and forces untried options, 4 sources; grounding in retrieved analogues, 3 sources; many draws then selection, 3 sources); open mode **[O]** NoveltyBench 3.18 to 9.63; **[P]** A: in single-answer and checked modes prefer 2 to 4 short independent samples with a code vote or check over one long chain or self-refine (S3-C1); cap further samples once selection stops improving |
| **S4 TEST** | **Harvest:** code extracts every distinct candidate answer that appears in an attempt, including ones the attempt raised and then dropped, and tests them all. Run every candidate on the check, including the unfitted part (G3). With no check: keep the first natural answer, go to S7. | pass to S7; fail to S5 | **[E]** G3; harvesting **[E]** F03: reasoning models often reach the right candidate in the trace and fail to keep it (2 sources); **[P]** B: exact arithmetic or constraint sub-steps are run by code or a solver, not simulated in prose (S4-C1) |
| **S5 REVISE** | Show the failing output, located by code. The model writes one line naming what is wrong, then fixes it. Keep best-so-far. At most 2 rounds. | pass to S7; impasse to S6; 2 rounds used to S6 | **[E]** G2; **[P]** A: code adopts a revision only when the check improves and no passing check breaks; log right-to-wrong and wrong-to-right (S5-C1, G2-C2); run S5 only where a cheap sound check exists, otherwise spend on independent samples (G2-C6, S5-C2) |
| **S6 IMPASSE** | Fired by code: no pass, two rounds with no change, the same error twice, or a budget fraction spent. Write one state line. Pick one operator not used yet (section 4) and make it a subgoal. | subgoal solved, back to S2 or S3 with the result; all operators used, to S7 | **[S]** F03, F04 (Ohlsson; impasse may be only about 8% of problems); model's own "stuck" signal unreliable (r = .17) **[E]**; **[P]** A: do not open the tree on easy items or without a check and foothold; rank and prune children only by code checks (S6-C2/C3); B: never fired by the model saying "stuck" or "Aha" (S6-C1, S6-C7) |
| **S7 SELECT** | Group candidates by behaviour on fresh inputs; symmetry first, then group size, then shortest. If two rules still fit, look for a counterexample: run the one input where they differ (discriminating test). | always, to S8 | **[O]** 34 of 36 vs 33 of 36 for the vote; counterexample search **[E]** F08: people and models prefer confirming tests, and counterexample prompting raised LLM rule discovery from 42% to 56% (2 sources); the code-run discriminating test itself **[S]**; **[P]** A: where a runnable check exists, select by execution, not by vote (S7-C2); B: pick the discriminating test by expected information gain over the live candidates, in code (S7-C1, none-C3) |
| **S8 VERIFY** | Final check of the chosen answer on the unfitted part. If it fails and budget remains, back to S5 once. Otherwise submit (G6). | to S9 | **[E]** G3, G6; **[P]** A: the check is code, a tool, held-out data, or a different-family verifier in a fresh context, never a same-context re-read; credit S8 only for margin over equal-token sampling plus vote (S8-C1/C4); B: audit the checker for vacuous passes (general_G-C7) |
| **S9 LOOK BACK** | Code records the outcome; the model writes one lesson line (trick, trap, helper problem, class). The class's plain pass rate and agreement record are updated. | end | **[S]** F11; **[P]** B: the class record is updated in code (memory-C4) |

**Routes through the graph, by mode** (set in S0):

| Mode | Path | When |
|---|---|---|
| direct | S0, S1, S3, S4, S7, S8, S9 | the class's plain pass rate is high |
| checked | the full graph | a check exists and the class is not easy |
| no-check | S0 to S3, keep the first natural answer, S7 by agreement, S9 | single answer, nothing to run |
| open | S0 to S3 in open mode, S4 by running where possible, S7 by distinctness and running | no single right answer |

---

## 4. Operators: the idea tree used at an impasse

At S6 the program grows a tree. Each child applies **one** named operator to the current problem and becomes a
subgoal. Code tests each child, then expands the best or prunes. Operators are never applied outside S6 or open mode
(G1).

| # | Operator | What the model writes | Source | Status |
|---|---|---|---|---|
| O1 | **Specialise** | the easiest special case, solved | Polya | **[S]** |
| O2 | **Generalise** | the broader problem this is an instance of | Polya | **[S]** |
| O3 | **Decompose** | 2 to 4 sub-problems whose answers combine into the answer | Newell and Simon; F03 | **[S]**; **[P]** test decomposition on held-out compositions first (none-C8) |
| O4 | **Drop a constraint** | the problem without one condition ("what if not?") | Brown and Walter; Ohlsson constraint relaxation | **[S]** F03; **[P]** A: name the one dropped condition; code re-checks it before S7 (O4-C1) |
| O5 | **Work backwards** | from the goal state to what must come before it | Polya; means-ends analysis | **[S]** |
| O6 | **Change representation** | the problem in other terms: objects, counts, regions, symmetry | Ohlsson; F03, F06 | **[S]**; **[P]** B: a grid, table or ASCII state the model writes is code-checked against the input; skip this operator when the task reduces to symbolic computation (none-C4) |
| O7 | **Map an analogue** | a distant problem and a typed mapping, checked by code | Gick and Holyoak; Gentner | **[E]** that unaided analogy rarely transfers; mapping step **[S]**; distant sources lower the average result and raise its spread **[E]** F05 (3 sources), so far analogues belong at impasses and in open mode, never on routine problems; **[P]** B: structure-tagged retrieval, which-case-or-none allowed, project only mapped facts that are grounded (O7-C1/C2) |
| O8 | **Reframe the goal** | after naming what the failing output says about the framing | Schön; Dorst and Cross; F06 | **[S]**; LLM reframing null in one large test |

**Tree rules [D]:** at most 3 children per expansion, at most depth 2, at most 2 expansions per problem. Children
are ranked by test result in code. An operator that solved a subgoal is recorded with the problem class in S9.
No default MCTS or unbounded tree. **[P]** A (general_O-C3)

**Candidate operators [P]** B, not in the catalogue until each beats repeated sampling plus the same checker at equal
tokens: cap-and-restart, early stop, sample-then-check, probe by expected information gain, falsification test
(general_O-C5).

---

## 4b. Not to add: tried and found not to work

Established in the research; listed so they are not re-proposed.

| Idea | Why not | Status |
|---|---|---|
| Telling the model to slow down, be careful or analytic | did not raise diagnostic accuracy over "be fast"; difficulty and knowledge matter far more | **[E]** F07 |
| Unstructured self-reflection on its own first answer | rarely changes answers, and breaks as many as it fixes; LLM self-correction without feedback lowers accuracy | **[E]** F07, F11, F12 |
| Bias checklists and debiasing instructions | did not reliably reduce error in controlled studies; bias-awareness prompts recover only part of the damage in LLMs | **[E]** F07 (4 sources) |
| A full competing-hypotheses matrix (ACH) | no gain in accuracy or coherence in controlled tests | **[E]** F08 (4 sources) |
| Debate between agents | see G9 | **[E]** |
| Incubation by distraction ("sleep on it") | unconscious-thought effects failed to replicate | **[E]** F03, F04 |
| Creativity training methods as prompts | the effect shrinks to d = 0.29 to 0.32 after correcting for publication bias | **[E]** F01 |
| Using a model's verbal confidence to stop | stated certainty exceeds hit rates; consistency across samples is better, and even that is only a hint (G4) | **[E]** F09, F07 |
| Unaided self-critique, bare "are you sure?", opinion-only red-teaming of its own answer | flips right answers; no fair-setting win, also on o1-class models | **[P]** B (G2-C4, general_O-C2) |
| Expert, role, emotion, tip or celebrity personas as accuracy tools | near-null or harmful on frontier models | **[P]** (none-C1) |
| Forced "Wait" or uncapped model-gated reflect-retry | hurts easy items; right-to-wrong flips | **[P]** (general_G_01-C7, general_O-C2) |
| Default MCTS or unbounded tree search | must beat sampling plus checker at equal tokens | **[P]** A (general_O-C3) |
| LLM novelty or self-preference scores as selectors | near chance against humans | **[P]** (G8, general_G-C3) |
| Mixing vendors or personas as an independence fix | shared wrong answers remain | **[P]** (G4-C6) |
| Expected-free-energy / active-inference controllers; predictive-coding settle loops | confounded or costly; plain information gain covers the win | **[P]** (none-C2) |
| Sleep-style consolidation or replay as scaffold steps | fragile, unreplicated | **[P]** (none-C2) |
| Premortem or scenario funnels as default states | weak as always-on prompts | **[P]** (none-C2) |
| TRIZ, morphological boxes; disruption index as a novelty reward | no equal-token scaffold win; D index is partly an artefact | **[P]** (none-C2) |
| Temperature or entropy bonuses as the diversity operator | weak; prefer structured independent draws | **[P]** (general_O-C4) |
| Embedding cosine as the only proof of distinctness | use run-based or structure checks (G8) | **[P]** (logging-C5) |
| Add-all episode memory; unchecked self-written skills; decay-delete by default | gated stores win | **[P]** (memory-C7) |

---

## 5. Memory

- **Lessons**: one line each, by problem class. Shown **after** the first attempt, never before, to avoid fixation.
  A lesson becomes trusted only after it helps on two different problems. **[S]** F11, F06
  **[P]** B: admit a lesson only after a code or held-out check of the outcome, never add-all; show at most 1 to 3
  short entries; cap the store and prune low-reuse entries (memory-C1, memory-C2, G2-C7).
- **Class record**: plain pass rate, how often agreement was right, which operators solved subgoals. Kept in code,
  read by S0. **[D]**; **[P]** B: k-of-n shrinkage for classes with few runs; never ask the model for a base rate (memory-C4)
- **Subgoal library** (planned): solved subgoals kept as reusable rules or helper programs, offered by similarity.
  **[D]**, see section 7. **[P]** A/B: only verified, abstracted entries; structure-aware match; "no match" allowed;
  must beat no-library and raw traces at equal tokens (memory-C3).
- **Retrieval** **[P]**: unique diagnostic keys; drop near-miss distractors; evaluate memory with empty-library and
  irrelevant-case controls (none-C6).

---

## 6. What every run logs

So each element can be judged at equal tokens: the mode chosen, the path taken, tokens per state, every transition
and its trigger, every doubt step and whether it flipped right to wrong or wrong to right, operators tried and which
solved a subgoal, the selector's pick against the best candidate available, and the final result.

**[P]** B, also log (logging-C1..C6, none-C6, general_G-C7):

- the equal-token baseline arm (extra samples or best-of-N) and total tokens including setup, on every comparison
- the split: public against held-out or private items, hidden-test flags, and the public-to-private ratio
- seeds (at least 3), model version, temperature, protocol id, simulated or real, and dollars where relevant
- checker false-pass and vacuous-pass counts wherever a checker gates

---

## 7. Open slots for the next research

| Slot | Question | Where to look |
|---|---|---|
| S0 gate | how to classify a problem before solving it, cheaply | our own data first; resource-rational meta-reasoning (`human_thought/deeper_mechanisms/computational_models_of_thinking.md`) |
| S6 control | when to pick which operator, when to abandon one | Schoenfeld; Soar impasse-driven subgoaling |
| Operator catalogue | the full list and each operator's preconditions | Polya, Brown and Walter, Ohlsson, design cognition |
| Analogy (O7) | how a mapping is built and scored | Structure-Mapping Engine |
| Tree search | how to expand and prune at known cost | Tree of Thoughts, LATS, search over thoughts |
| Subgoal library | turning solved subgoals into reusable tools | Soar chunking, ACT-R production compilation, program library learning |
| Conjecture refinement | improving a rule through its counterexamples | Lakatos, abduction |
| Thinking-mode baseline | does one extended-thinking attempt already beat this graph | our own equal-token test, first |
| G13, G14 | do hold-under-challenge and cite-or-drop numbers win on our model | `MASTER_SYNTHESIS.md` tests 6 and 18 |
| Test order | which proposals to measure first | `MASTER_SYNTHESIS.md` top 30 tests; `../thinking_sciences/00_TEST_BACKLOG.md` |

---

## 8. How this file changes

1. **A research finding** may change an element's text or status only with a source in the research notes (a brief
   and its evidence ids). Moving a mark up to **[E]** needs two independent sources.
2. **A new element** (a state, edge, operator or guardrail) enters marked **[S]**, **[D]** or **[P]**, with its source and the
   equal-token test that would keep it.
3. **Our measurements overrule the literature** for this agent: an element that loses at equal tokens on our suites
   is removed or restricted, whatever its sources say, and the result is recorded in the changelog.
4. **Guardrails** change only on our own measured evidence, not on a new citation alone.
5. Every change bumps the version and adds a changelog line: what changed, why, which source or run.

---

## 9. Changelog

| Version | Date | Change | Source |
|---|---|---|---|
| 0.1 | 2026-10-20 | First version: 8 guardrails, 10 states, 4 routes, 8 operators, memory, logging, open slots. | `00_PLAN.md`, `fields_v2/00_SYNTHESIS.md`, briefs F01 to F12, gap brief |
| 0.2 | 2026-10-20 | Added only established findings (claims.jsonl status "established"): guardrails G9 no debate, G10 reasoning text is not evidence, G11 think briefly, G12 spend by difficulty and search only with a foothold; G5 and G8 widened (blind, length-normalised judges; generator never selects ideas). S1 input hygiene, S3 fresh context per attempt and open-mode history, grounding and many draws, S4 harvesting candidates from traces, S7 counterexample search raised to [E], O7 variance note. New section 4b lists what not to add. | `fields_v2/NN_*/claims.jsonl`, F01 to F12 |
| 0.3 | 2026-12-07 | Merge of all 637 researched subfields (5,054 established or refuted claims). No v0.2 text removed. Added the **[P]** mark: proposals from established claims, not live until our equal-token test. Proposed tightenings on G1-G12; proposed G13 hold under challenge and G14 no unobserved claims; S0-S9 proposals (code-held difficulty bins, adopt-if-improves, execution select, information-gain tests, solver-run exact steps, checker audit); O3, O4, O6, O7 notes and candidate operators; 13 new section 4b rows; memory gates; logging additions. Strength labels checked: 22 rows relabelled A to B where not compute-matched. | `MASTER_SYNTHESIS.md`, `merge/parts/*.md` |
