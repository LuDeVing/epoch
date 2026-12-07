# The single-agent thinking schema (PROPOSED v0.3)

> **Superseded (2026-12-07):** the accepted proposals were folded into `SCHEMA.md` v0.3 as **[P]** rows, keeping all v0.2 text. This draft is kept as the merge record only; it drops v0.2 content (routes table, S7 [O] measurement, O7/O8 caveats, the conjecture-refinement slot), so do not use it as the schema.

*Proposed draft only. Do not treat as live until the owner accepts it and equal-token tests in `MASTER_SYNTHESIS.md` pass. Live file remains `SCHEMA.md` v0.2. Source: merge of 5,054 established/refuted claims (`merge/parts/`, `MASTER_SYNTHESIS.md`). Date: 2026-12-07 (Asia/Tbilisi).*

Sources: v0.2 SCHEMA.md; `merge/parts/*.md` claim ids; earlier briefs F01–F12 where unchanged.

**Status marks** (unchanged)

| Mark | Meaning |
|---|---|
| **[E]** | established: two or more independent sources agree |
| **[O]** | our own measurement |
| **[S]** | single source or contested; usable, but test first |
| **[D]** | design choice with no direct evidence; a placeholder to replace |
| **[P]** | proposed from this merge; enters only after our equal-token win (SCHEMA §8) |

---

## 1. Who does what

- **The program** decides every transition, counts, compares, runs checks and keeps the budget. It is plain code.
- **The model** only fills a slot: write an attempt, restate a problem, apply one operator, explain one failing
  output. It never decides what happens next, and it never grades its own answer without a check.

Reason: judged steps add noise and counted steps do not; models favour their own text when judging; written
reasoning is not a reliable record of how the model decided. **[E]** (F08, F12, F11)

**Keep one agent** with staged modes as the default. Multi-agent, debate or role splits enter only if they beat
the single agent at equal thinking tokens. **[E]** / **[P]** (G9; `general_other`, `none_01`)

---

## 2. Guardrails (never broken, whatever the state)

| # | Guardrail | Status |
|---|---|---|
| G1 | **Doubt only on a signal.** Rethink, reframe or search for alternatives only after a **code-visible** signal: a check fails, attempts disagree, or the impasse detector fires. Never on a schedule. The model's stated confidence, its own "maybe wrong"/"stuck", and a model judge's score are **not** signals. A rethink **pools** a new candidate; it never silently replaces the prior answer (code selects in S7). | **[E]** core; signal list **[P]** (G1 parts) |
| G2 | **Revise only from real output.** A revision must cite the actual failing output, tool return or test that **code** located. No revision from opinion, dry-run, guessed location, or same-model approve. Same-model or same-family reviewer approval is not evidence. | **[E]**; tighten **[P]** (G2, general_G) |
| G3 | **A pass must be on something the answer was not fitted to:** a held-out example, a symmetry, a mutated input, witness or independent faithfulness check. Fitting the given examples, compile-only or always-true tests is not proof. | **[E]**; vacuous-pass ban **[P]** |
| G4 | **Samples from one model are not independent.** Agreement is a hint for **stopping or routing spend**, never proof and never a pass. Count same-source repeated checks once. No persona or strategy voters on single-answer problems. No blind extremizing of same-model vote shares. Mixing vendors or debate voices is not a fix for shared errors. | **[E]**; spend-hint / same-source **[P]** (G4) |
| G5 | **Code selects.** Ranking, voting, grouping, information-gain probe choice and probability normalising are done in code. A model judge, if used, sees no authorship, no majority and no proposed answer; scores are length-normalised; prefer another model family and shuffled order. A judge may **order**, never **gate** a pass when a code check exists. | **[E]**; EIG / judge scope **[P]** |
| G6 | **Never abstain on the first pass.** If nothing passes, submit the best attempt so far. Code-gated ask / no-fit remains **[P]** / TEST-FIRST only. | **[O]**; exception **[P]** |
| G7 | **The schema must pay for itself.** Every element is kept only if it beats a tuned plain arm **and** best-of-N (or plain sampling) at **equal total tokens**, including setup and re-sent context. Every scaffold comparison logs that baseline. | **[O]** / **[E]** literature; wording **[P]** (G7) |
| G8 | **Novelty is judged by running, not by a model's opinion.** The generating model is never the final selector of ideas. LLM novelty or quality scores never gate survivors. | **[E]** |
| G9 | **No debate.** Several agents arguing does not beat plain voting at matched cost; most of its gain is extra sampling, and its errors are correlated. | **[E]** |
| G10 | **Reasoning text is not evidence.** Decide from outputs and checks. Also excluded as evidence: insight/"Oh!" language, model-written execution narratives, self-reports of bias absence, mid-trace Wait/Aha markers, and verbalised confidence. | **[E]**; exclusions **[P]** (G10) |
| G11 | **Think briefly by default.** Cap reasoning length per mode. Prefer several short independent attempts over one long one. At the class cap, **restart fresh** rather than force-extend. Gate longer CoT by task class (math/symbolic yes; perceptual/conservation often no). | **[E]**; restart / class gate **[P]** |
| G12 | **Spend by difficulty, and search only where there is a foothold.** Allocate from a cheap difficulty signal (code Pass@1 bins), not uniformly. Adaptive stop when a check passes or a short agreement window is stable (agreement is never a pass). Grow the idea tree only on mid difficulty with a foothold and a code-checkable partial state. Do not default to MCTS when sampling matches it at equal tokens. | **[E]**; adaptive stop / no default MCTS **[P]** |
| G13 **[P]** | **Hold under challenge.** After a code or tool pass, do not flip on bare pushback, repeats, tone or authority unless new checkable evidence appears or code locates a failing output. Report wrong-flip and correction rates separately. | **[P]** — enters [S] only after equal-token win (`general_G_06-C1`) |
| G14 **[P]** | **No unobserved claims.** Every number in the final answer must cite a logged observation or tool line; code counts unsupported numbers. | **[P]** (`general_G_06-C3`) |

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
| **S0 GATE** | Look up the problem class: is there a check, is the answer small and exact or open, what is this class's **code-held** plain Pass@1 (bins: easy 50–100%, medium 10–50%, hard 0–10%). Never ask the model how hard the item is. Choose mode: direct, short reason, step-by-step, checked, or open. Prefer heavy checked path on maths/symbolic classes. | always, to S1 | **[S]** / difficulty bins **[P]** |
| **S1 UNDERSTAND** | Restate the task; say what makes an answer correct. Keep the original wording beside it. **Input hygiene:** code moves suggestive material, peer/user stance, authority labels, supplied hypotheses and irrelevant sentences into a marked block (prefer filter/rewrite over "ignore" instructions). | always, to S2 | **[E]**; hygiene widen **[P]** |
| **S2 REPRESENT** | Study every example: what changes, what stays, how examples differ. Write 1 to 4 candidate rules in plain words. Skipped in direct mode. Optional **code-owned live working state** for multi-hop / state-tracking classes **[P]**. | always, to S3 | **[E]**; live state **[P]** |
| **S3 GENERATE** | Produce attempts, **each in a fresh context that shows no other attempt**. In direct and checked modes, 2 to 4 short independent attempts (G11). In open mode: isolated attempts; code keeps history of directions; many draws then code selects. Cap further samples once selection stops improving. | always, to S4 | **[E]**; coverage cap **[P]** |
| **S4 TEST** | **Harvest:** code extracts every distinct candidate, including ones raised then dropped, and tests them all. Exact arithmetic / constraint sub-steps must be **run** by code or a solver, not simulated in prose. Run every candidate on the unfitted check (G3). With no check: keep the first natural answer, go to S7. | pass to S7; fail to S5 | **[E]**; solver-run **[P]** |
| **S5 REVISE** | Show the failing output, located by code. The model writes one line naming what is wrong, then fixes it. **Keep best-so-far; code adopts a revision only when the check improves** (and no previously passing check breaks). Log right-to-wrong and wrong-to-right. At most 2 rounds. **Run S5 only where a cheap sound check exists**; otherwise spend on independent samples. | pass to S7; impasse to S6; 2 rounds used to S6 | **[E]**; adopt-if-improves **[P]** |
| **S6 IMPASSE** | Fired by **code**: no pass, two rounds with no change, the same error twice, or a budget fraction spent — not by model "stuck"/Aha. Write one state line. Pick one unused operator (section 4). **Do not open the tree on easy items or without a check/foothold.** Rank/prune children only by code checks. | subgoal solved → S2/S3; all operators used → S7 | **[S]**; gates **[P]** |
| **S7 SELECT** | Group by behaviour on fresh inputs; symmetry first, then group size, then shortest among fitting. If two rules still fit, run a **code-ranked discriminating test** (expected information gain over the live set). Where a runnable check exists, select by execution, not by vote. | always, to S8 | **[E]** / EIG **[P]** |
| **S8 VERIFY** | Final check on the unfitted part: code, tool, held-out, or different-family verifier in a fresh context — not same-context re-read. Checker audit: reject vacuous passes. If it fails and budget remains, back to S5 once. Otherwise submit (G6). Credit S8 only for margin above equal-token CoT+SC. | to S9 | **[E]**; audit **[P]** |
| **S9 LOOK BACK** | Code records the outcome; the model writes one lesson line. Class Pass@1 and agreement record updated in **code**. | end | **[S]** |

**Routes** (unchanged table from v0.2): direct / checked / no-check / open.

---

## 4. Operators: the idea tree used at an impasse

At S6 the program grows a tree. Each child applies **one** named operator. Operators are never applied outside S6 or open mode (G1). Any new operator must beat repeated sampling plus the same checker at equal tokens (G7).

| # | Operator | What the model writes | Source | Status |
|---|---|---|---|---|
| O1 | **Specialise** | the easiest special case, solved | Polya | **[S]** |
| O2 | **Generalise** | the broader problem this is an instance of | Polya | **[S]** |
| O3 | **Decompose** | 2 to 4 sub-problems whose answers combine | Newell and Simon; F03 | **[S]**; held-out composition TEST-FIRST **[P]** |
| O4 | **Drop a constraint** | the problem without one named condition; code re-checks that condition before S7 | Brown and Walter; Ohlsson | **[S]**; re-check **[P]** |
| O5 | **Work backwards** | from the goal state to what must come before | Polya | **[S]** |
| O6 | **Change representation** | other terms: objects, counts, regions, symmetry. Grid/table/ASCII state must be **code-checked** against the input; skip when the task reduces to symbolic computation | Ohlsson; F03, F06 | **[S]**; verify-or-skip **[P]** |
| O7 | **Map an analogue** | distant problem and typed mapping, checked by code. Structure-tagged retrieval; which-case-or-none; project only grounded mapped facts. Far analogues only at impasses / open mode | Gentner; F05 | **[E]** caution; mapping **[S]** / **[P]** |
| O8 | **Reframe the goal** | after naming what the failing output says about the framing | Schön; F06 | **[S]** |

**Tree rules [D] / [P]:** at most 3 children per expansion, at most depth 2, at most 2 expansions per problem. Children ranked by **code** test result. No default MCTS. An operator that solved a subgoal is recorded with the class in S9.

**Candidate operators [P]** (not in the live catalogue until equal-token win): cap-and-restart; early-stop; sample-then-check; probe-by-EIG; falsify-test. See `general_O` join.

---

## 4b. Not to add: tried and found not to work

Established in the research; listed so they are not re-proposed.

| Idea | Why not | Status |
|---|---|---|
| Telling the model to slow down, be careful or analytic | did not raise diagnostic accuracy over "be fast" | **[E]** |
| Unstructured self-reflection on its own first answer | breaks as many as it fixes; without feedback lowers accuracy | **[E]** |
| Bias checklists and debiasing / ignore-anchor instructions | large residual bias; can backfire | **[E]** |
| A full competing-hypotheses matrix (ACH) | no gain in controlled tests | **[E]** |
| Debate between agents / Reflexion / peer panels | see G9; matched tokens favour vote | **[E]** |
| Incubation by distraction ("sleep on it") | failed to replicate | **[E]** |
| Creativity training methods as prompts | effect shrinks after publication-bias correction | **[E]** |
| Using a model's verbal confidence to stop | stated certainty exceeds hit rates | **[E]** |
| Expert / role / emotion / tip / celebrity-persona prompts as accuracy tools | near-null or harmful on frontier | **[P]** from merge |
| Forced Wait / uncapped model-gated reflect-retry | easy-bin hurt; right-to-wrong flips | **[P]** |
| Default MCTS or unbounded tree search | must beat sampling + checker at equal tokens | **[P]** |
| LLM novelty or self-preference scores as selectors | near chance vs humans | **[P]** |
| Mixing vendors/personas as an independence fix | shared wrong answers remain | **[P]** |
| EFE / active-inference stacks; predictive-coding settle loops | confounded or costly; info-gain alone covers the win | **[P]** |
| Sleep-branded consolidation / TMR as scaffold steps | fragile / unreplicated | **[P]** |
| Premortem / scenario funnels as default states | weak as always-on prompts | **[P]** |
| TRIZ / morphological boxes / PSN; D/CD novelty as reward; IIT | no equal-token scaffold win | **[P]** |
| Temperature / entropy bonuses as the diversity operator | prefer structured multi-sample draws | **[P]** |
| Model-stated difficulty, stuck, or Aha as S0/S6 triggers | unreliable | **[P]** |
| Embedding-only cosine as sole proof of distinctness | use run-based / structure checks (G8) | **[P]** |
| Add-all episode memory; unchecked self-authored skills | gated stores win | **[P]** |

---

## 5. Memory

- **Lessons**: one line each, by problem class. Shown **after** the first attempt, never before. Show at most **1 to 3** short entries. Admit only after a **code or held-out outcome check**. Trusted after help on two different problems (or equivalent verify-before-store). Cap the live store; prune low-reuse. **[S]** / gate **[P]**
- **Class record**: plain Pass@1, agreement-was-right rate, operators that helped. Kept in **code** with k-of-n / shrink for thin classes; read by S0. Never ask the model for the class base rate. **[D]** → raise toward **[S]** after our test **[P]**
- **Subgoal library** (planned): verified abstracted rules/helpers with a name and one example, offered by structure-aware similarity; no-match allowed. **[D]** until equal-token win vs no-library and raw traces
- **Retrieval**: unique diagnostic keys; drop near-miss distractors; empty-library and irrelevant-case controls when evaluating memory **[P]**

---

## 6. What every run logs

So each element can be judged at equal tokens:

- Mode, path, tokens per state, transitions and triggers
- Doubt steps and right↔wrong flips; operators tried; selector pick vs best available; final result
- **Equal-token baseline arm** (extra samples / best-of-N) and total tokens including setup **[P]**
- Eval split: public vs held-out/private; hidden-test flag; public-to-private ratio **[P]**
- Seeds, model version, temperature; protocol id; sim vs real; dollars where relevant **[P]**
- Checker false-pass / vacuous-pass counts when a checker gates **[P]**
- Do not feed long rationales into S8 as evidence (G10) **[P]**

---

## 7. Open slots for the next research

| Slot | Question | Where to look |
|---|---|---|
| S0 gate | cheap class/difficulty without model self-report | our Pass@1 map; resource-rational meta-reasoning |
| S6 control | which operator when; when to abandon | Schoenfeld; Soar; our benign traces |
| Operator catalogue | full list and preconditions; EIG/falsify candidates | Polya; merge `general_O` |
| Analogy (O7) | mapping build and score | Structure-Mapping Engine |
| Tree search | expand/prune at known cost vs sampling | ToT, LATS; G12 foothold rule |
| Subgoal library | verified reusable tools | Soar/ACT-R; DreamCoder-style notes |
| Hold / cite-numbers (G13/G14) | equal-token win on our base | `MASTER_SYNTHESIS` tests 6, 18 |
| Thinking-mode baseline | one extended-thinking attempt vs this graph | our equal-token test, first |
| Top backlog | High-priority UNKNOWNS | `thinking_sciences/00_TEST_BACKLOG.md` (e.g. A01.02-U1/U7, A01.04-U1, A01.05-U4) |

---

## 8. How this file changes

Unchanged from v0.2:

1. A research finding may change text/status only with a source in the research notes. **[E]** needs two independent sources.
2. A new element enters marked **[S]** or **[D]** (here also **[P]**), with its equal-token test.
3. **Our measurements overrule the literature** for this agent.
4. **Guardrails change only on our own measured evidence**, not on a new citation alone.
5. Every change bumps the version and adds a changelog line.

---

## 9. Changelog

| Version | Date | Change | Source |
|---|---|---|---|
| 0.1 | 2026-10-20 | First version | `00_PLAN.md`, briefs F01–F12 |
| 0.2 | 2026-10-20 | G9–G12; G5/G8 widen; S1 hygiene; S3/S4/S7; section 4b | claims.jsonl F01–F12 |
| 0.3-proposed | 2026-12-07 | Merge of 5,054 established/refuted claims: tighten G1–G12; propose G13 hold / G14 cite-numbers; S0–S9 check-gated adopt, EIG select, solver-run exact steps, adaptive stop; expand 4b; memory verify-before-store; logging equal-token + leak controls. All **[P]** pending our equal-token runs. **SCHEMA.md v0.2 unchanged.** | `merge/parts/*`, `MASTER_SYNTHESIS.md` |

---

## Owner review checklist

- [ ] Accept or reject each **[P]** row after reading `MASTER_SYNTHESIS.md` top-30 tests
- [ ] Run tests 1–4 (revise, short-vs-long, adaptive stop, debate) before any guardrail [E] edit
- [ ] Do not promote G13/G14 until hold and cite-or-drop win on the shipped model
- [ ] Keep live `SCHEMA.md` at 0.2 until this file is accepted and renamed/merged by the owner
