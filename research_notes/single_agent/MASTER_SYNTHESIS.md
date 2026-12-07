# Master synthesis: single-agent schema (from established claims)

*Date: 2026-12-07 (Asia/Tbilisi). Basis: 5,054 established/refuted claims in `merge/packets/`, merged into `merge/parts/*.md`. This file ranks decided proposals. It does **not** edit `SCHEMA.md`. Proposed wording lives in `SCHEMA_v2_PROPOSED.md`.*

## One-page summary

The v0.2 schema already matches the strongest literature: one program-owned agent; revise only from real checks; code selects; no debate; reasoning text is not evidence; brief parallel attempts; spend by difficulty; equal-token pay-for-itself.

Across parts, the evidence **confirms** G2, G4, G5, G7–G12, S3 fresh contexts, S4 harvest, S5 check-gated adopt, S7/S8 code verify, and section 4b bans on unaided reflection, bias checklists, ACH, debate, incubation, and verbal-confidence stop.

The main **proposed tightenings** (still need our equal-token runs before guardrails go to [E] edits per SCHEMA §8):

1. **G2/S5** — adopt a revision only when the check improves; skip S5 when no cheap check exists; never same-model veto.
2. **G11/G12/S0/S6** — cheap pilot then escalate; adaptive stop on check/agreement; open search only mid+foothold; no default MCTS; no force-Wait.
3. **S1** — code-mark/filter suggestive cues and user stance (structural anti-sycophancy), not ignore-prompts.
4. **New [S] candidates** — hold-under-challenge; no-unobserved-numbers; checker vacuous-pass audit; info-gain probe select when hypotheses are enumerable.
5. **Memory** — admit lessons only after execution/held-out check; show 1–3 entries; keep subgoal library [D].
6. **Logging/eval** — equal-token baseline on every scaffold arm; public/held-out split; seeds; leak controls; ARC-2-style suites.
7. **Expanded 4b** — personas/tips/emotion prompts; EFE/PC settle; sleep consolidation; TRIZ/D-index; LLM novelty scores; premortem defaults; entropy-as-explore.

**No new numbered state (S10+) is forced.** Untied (`none`) packets feed 4b and hygiene, not a new section.

41 strength-A change rows appear across leaf parts (many are same-family repeats of debate bans and G2/G12). Most ADD rows are strength B until our bench wins.

*Review fix (2026-12-07): 22 rows the merge had marked A said "not compute-matched", which breaks the A rule below. They were relabelled B in the part files ("B (was A: not compute-matched)") and re-ranked here. One irrelevant id (D06.03-K15) was removed from G7-C1.*

---

## Decided changes by schema part

Strength uses PART_INSTRUCTIONS: **A** = multi-field established + at least one compute-matched LLM arm; **B** = multi-claim LLM without match or older models; **C** = human/theory/single. Claim ids live in the cited part file rows.

### Guardrails G1–G12

| Rank | Action | Target | Proposal (short) | Strength | Part rows |
|---|---|---|---|---|---|
| 1 | CHANGE | G2 | Outside signal only; no dry-run/guessed location | A | G2-C1, general_G-C1 |
| 2 | CHANGE | G7 | Beat tuned plain + best-of-N at equal **total** tokens including setup | A | G7-C1 |
| 3 | CHANGE | G9 | Confirm matched-budget debate loses to vote | A | G9-C1, none-C1 |
| 4 | CHANGE | G11/G12 | Cap length; restart not extend; cheap-first; adaptive stop; foothold search | A | G12-C1..C4, general_G_01-C1 |
| 5 | CHANGE | G2 | No same-model or same-family approve as evidence | B | G2-C3 |
| 6 | CHANGE | G4 | Agreement = spend hint only; count same-source once; no extremizing; no vendor/persona mix as independence | B (C5 A) | G4-C1..C5 |
| 7 | CHANGE | G8/G5 | Novelty and selection by running; generator never final selector | B | G8-C1/C2, G5 parts |
| 8 | CHANGE | G10 | Exclude aha/wait/self-reports as evidence | B | G10-C1/C2 |
| 9 | CHANGE | G1 | Code-visible signals only; rethink pools, does not replace | B | G1-C2/C3 |
| 10 | ADD [S] | new | Hold under challenge until new checkable evidence | B | general_G_06-C1, G_04-C3 |
| 11 | ADD [S] | new | Cite-or-drop numbers / no unobserved claims | B | general_G_06-C3 |

### States S0–S9

| Rank | Action | Target | Proposal (short) | Strength | Part rows |
|---|---|---|---|---|---|
| 1 | CHANGE | S5 | Adopt only if check improves; S5 only when cheap check exists | A | S5-C1/C2, G2-C2/C6 |
| 2 | CHANGE | S3 | Fresh contexts; short independent samples + code vote | A | S3-C1 |
| 3 | CHANGE | S6 | No tree on easy; prune by checks not model score | A | S6-C2/C3 |
| 4 | CHANGE | S7 | Execution select when check exists | A | S7-C2 |
| 5 | CHANGE | S8 | Independent check / different family; credit vs equal-token SC | A | S8-C1/C4 |
| 6 | CHANGE | S0 | Difficulty = code Pass@1 bins; never model self-rated difficulty | A | S0-C2 |
| 7 | CHANGE | S6 | Impasse fired by code only, not model "stuck" | B | S6-C1 |
| 8 | CHANGE | S7 | Info-gain discriminating tests | B | S7-C1, none_03-C1 |
| 9 | ADD | S4 | Exact sub-steps must be code/solver-run, not simulated | B | S4-C1 |
| 10 | CHANGE | S1 | Code-mark suggestive cues / stance | B | S1 parts, general_G_02-C1 |
| 11 | CHANGE | S4 | Harvest dropped candidates then endorse | B | general_G_03-C5 |

### Operators O1–O8

| Rank | Action | Target | Proposal (short) | Strength | Part rows |
|---|---|---|---|---|---|
| 1 | CHANGE | O4 | Name one constraint; re-check before S7; keep [S] | A | O4-C1 |
| 2 | CHANGE | O7 | Structure-tagged retrieval; typed mapping; check before adopt; not always-on | B | O7-C1/C2 |
| 3 | CHANGE | O6 | Verify grid/ASCII state vs input; skip on symbolic-reducible | B | none_02-C5, O6 parts |
| 4 | NOT-TO-ADD | 4b | Debate / Wait-extend / default MCTS as operators | A | general_O join |
| 5 | ADD [S] | new ops | Cap-and-restart; early-stop; sample-then-check; probe-by-EIG; falsify-test — only after equal-token win | B | general_O-C5 |

### Memory (section 5)

| Rank | Action | Proposal (short) | Strength | Part rows |
|---|---|---|---|---|
| 1 | CHANGE | Admit lesson only after code/held-out check; never add-all | B | memory-C1 |
| 2 | CHANGE | Show at most 1–3 short entries after first attempt | B | memory-C2 |
| 3 | CHANGE | Subgoal library stays [D]; verified abstracted entries only | A/B | memory-C3, memory_01-C3 |
| 4 | CHANGE | Class record in code with k-of-n shrink | B | memory-C4 |
| 5 | NOT-TO-ADD | Add-all memory; unchecked skills; decay-delete default | B | memory-C7 |

### Logging (section 6)

| Rank | Action | Proposal (short) | Strength | Part rows |
|---|---|---|---|---|
| 1 | ADD | Public vs held-out / hidden-test flags and ratios | B | logging-C1 |
| 2 | ADD | Fixed format; ≥3 seeds; equal-token extra-sample arm every compare | B/C | logging-C2/C3 |
| 3 | ADD | Protocol id; sim vs real; tokens/dollars; contamination-filtered scores | B | logging-C6, none-C6 |
| 4 | NOT-TO-ADD | Embedding-only distinctness as sole novelty proof | B | logging-C5 |

### Section 1 / general

| Rank | Action | Proposal (short) | Strength | Part rows |
|---|---|---|---|---|
| 1 | CHANGE | Keep one agent with staged modes; multi-agent only if equal-token win | A | general_other-C1, none_01-C6 |
| 2 | CHANGE | Live working-state rewrite owned by code (general_S) | B | general_S |

---

## Combined “Not to add” (section 4b expansions)

Already in SCHEMA.md 4b (keep): slow-down prompts; unaided self-reflection; bias checklists; ACH; debate; incubation-by-distraction; creativity-training prompts; verbal-confidence stop.

**Add from merge (strength A or multi-chunk B):**

| Idea | Why | Key part rows |
|---|---|---|
| Multi-agent debate / Reflexion / peer panels as accuracy ops | Matched tokens: vote ≥ debate | G9, general_G_01-C8, general_O, none_02-C1 |
| Personas, tips, emotion/valence, celebrity “be creative” | Near-null on frontier; can hurt | none_01-C1/C2, none_05-C1 |
| Forced Wait / uncapped self-repair | Easy-bin hurt; right-to-wrong flips | general_G_01-C7, general_O_02-C4 |
| Default MCTS / unbounded tree | Must beat sampling+checker | general_O_03-C1, S6-C9 |
| LLM novelty / self-preference as selector | Near chance vs humans | G8, general_G_03-C4 |
| Prompt-only debias / ignore-anchor / be-unbiased | Large residual bias | general_G_02-C2, G7-C6 |
| EFE / active-inference stacks; PC settle-until-converged | Confounded / costly | none_03-C2/C3 |
| Sleep/TMR consolidation; habit-from-repetition | Nulls / unreplicated | none_03-C4/C5 |
| Premortem / scenario funnels as default | Human/prompt weak | none_04-C2, none_05-C4 |
| TRIZ / morphology / PSN; D/CD novelty rewards; IIT | No equal-token scaffold win | none_05-C3/C5, none_04-C3 |
| Temperature / entropy as diversity | Weak; prefer structured draws | none_02-C3, none_03-C9 |
| Model difficulty / stuck / Aha as S0/S6 triggers | Unreliable | S0-C6, S6-C7 |
| Mixing vendors/personas as independence fix | Shared errors remain | G4-C6 |

---

## Top 30 tests to run first

Equal-token (or equal-call where noted) on our suites. Prefer checkable items + one open suite. Log flips.

| # | Test | Arms | Keep if | Sources |
|---|---|---|---|---|
| 1 | Check-gated revise | plain \| unaided revise \| tool-gated revise \| best-of-N | gated wins net flips | G2, general_G |
| 2 | Short parallel vs one long | k short + vote \| one long \| best-of-N | short ≥ long | G11, S3 |
| 3 | Adaptive stop | fixed k=4/8/16 \| agreement-stop \| check-stop \| difficulty-route | accuracy drop &lt;~0.5pt, easy tokens fall | G12, general_G_01 |
| 4 | Debate vs vote | single+SC \| debate \| MoA | debate stays out unless wins | G9, none_02 |
| 5 | S1 filter | plain \| ignore-prompt \| code-mark/filter | filter wins on distractors | S1, general_G_02 |
| 6 | Hold under challenge | plain \| re-verify-before-flip \| anti-sycophancy prompt | wrong-flips fall | general_G_06-C1 |
| 7 | S5 adopt-if-improves | always-adopt \| improve-only | right-to-wrong falls | S5-C1 |
| 8 | S6 open gate | always tree \| mid+foothold \| never | mid gate wins | S6, G12 |
| 9 | Info-gain probes | model-pick \| EIG code \| deeper ToT | EIG wins questions-to-solve | S7, none_03-C1 |
| 10 | Memory gate | none \| add-all \| verify-before-store | gated wins | memory-C1 |
| 11 | Memory k show | k∈{0,1,2,4,8} | k=1–3 peak | memory-C2 |
| 12 | O7 mapping | unaided \| structure-tagged + check | checked mapping wins at impasse only | O7 |
| 13 | O6 verify-or-skip | silent \| unchecked ASCII \| verified state | verified on spatial; skip on symbolic | none_02-C5 |
| 14 | Novelty select | LLM-novelty \| run-based \| best-of-N | run-based | G8 |
| 15 | Judge hygiene | same-order same-family \| shuffle+other-family \| code | code / shuffle wins | G5, general_G_03 |
| 16 | Harvest-and-endorse | final-only \| harvest all candidates | recoveries rise | S4, general_G_03-C5 |
| 17 | Vacuous checker | known-good/bad through checker | false-pass reported | general_G_05-C4 |
| 18 | Cite-or-drop numbers | free \| must cite log line | unsupported numbers ↓ | general_G_06-C3 |
| 19 | Class-gated CoT | always \| never \| maths-only | maths gain, others hold | none_01-C5 |
| 20 | Cap-and-restart | Wait-extend \| restart at cap \| uncapped | restart wins | general_G_01-C2 |
| 21 | Equal-token scaffold tax | every new op vs best-of-N | op must win | G7, logging-C3 |
| 22 | Leak controls | plain suite \| options-only \| renamed twin | gaps exposed | general_G_05-C1, logging-C1 |
| 23 | ARC-1 vs ARC-2-style | same scaffold both | report both; don’t overfit ARC-1 | none_04-C10 |
| 24 | Persona ban check | plain \| expert persona \| tip/emotion | personas stay out | none_01, none_05 |
| 25 | No-tool re-check (high-verifiability only) | bare re-check \| tool \| none | adopt only if bare wins on checkable | general_G_04-C10 |
| 26 | Code-gated abstain/ask | always-submit \| gated ask \| model abstain | false-action ↓ | general_G_06-C9; backlog A01.01-U4 |
| 27 | Belief/content gate measure | measure bias on our base first | add check only if gap &gt;~2pt | general_G_03-C8; backlog A01.04-U1 |
| 28 | Counterexample / outside test | confirming-only \| discriminating EIG | discovery ↑ | S7; backlog A01.02-U1/U7 |
| 29 | Independent hypothesis sets | one refined k× \| k fresh sets | fresh wins | backlog A01.02-U11 |
| 30 | Thinking-mode baseline | one extended-thinking attempt vs full graph | graph must pay for itself | SCHEMA §7; G7 |

---

## Open conflicts (not settled by disagreement rule alone)

| Topic | Side A | Side B | Status |
|---|---|---|---|
| Blind self-review on reasoning models | Classic accuracy drops | Some 2025–26 gains on checkable items | Keep G2 default; TEST-FIRST scoped exception |
| Force-Wait / continue markers | Small Wait gains | Easy-bin hurt; first round often right | No default; optional TEST-FIRST after fail |
| Framing residual on frontier | Near EV-invariant on some batteries | Anchors/distractors still large | Keep S1 hygiene; measure on our base |
| Search vs sample-and-vote | Vote wins many equal-budget suites | Search wins some mid-diff Game24/MATH | Foothold+check gate only |
| Forecast LLM vs crowd | Near public on ForecastBench | Large gaps on other sets | Logging/hygiene; not a schema lever yet |
| Disruption-index trend | Artefact vs real | — | Never use D as agent reward |

---

## Method notes

- Packets: `merge/build_packets.py` → 5,054 kept / 17,498 scanned; 37 groups.
- Parts: Orders 1–9 in `merge/PROGRESS.md`; joins for memory, general_O, general_G, none.
- Verify: `merge/verify_parts.py` — leaf parts at 0 unknown ids after scrubs; joined files intentionally short (badrows expected).
- SCHEMA.md was **not** edited. Proposed text: `SCHEMA_v2_PROPOSED.md`.
- Guardrails still change only on **our** measured equal-token evidence (SCHEMA §8).
