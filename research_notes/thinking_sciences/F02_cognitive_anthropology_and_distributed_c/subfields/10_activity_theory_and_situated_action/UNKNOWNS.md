# Activity theory and situated action: what we don't know and should test

*Candidates for the schema that are not established. Nothing here goes into SCHEMA.md until its test passes. Source: DEEP.md, claims.jsonl, critique.md in this folder.*

## Test before adding

| ID | What we don't know | If it works, we add | Schema part | Evidence so far | Test (arms at equal tokens; items; metric) | Add if | Priority |
|---|---|---|---|---|---|---|---|
| F02.10-U1 | Does replan-on-failure beat interleaved and plan-first on a strong current model? | Replan-on-failure as default S5/S6 route (O3 as needed) | S5, S6, O3 | K02 established on 2023 models (b18, c05); older models only; no 3-arm equal-token test (gap 1) | Arms: plan-first static, interleaved, replan on code-detected failure. Items: checkable multi-step puzzles, 3+ repeats. Metric: pass^3 per 1M tokens | Replan beats best other arm by >= 3 points, CI excludes 0 | High |
| F02.10-U2 | Does a code-set rigidity gate (static plan on predictable items, interleaved on open) beat any single fixed policy? | Plan rigidity gate in S0 | S0, G | K03 single-source (c07, c09, d02) | Tag items predictable vs open. Arms: always static, always interleaved, gate by code rule. Metric: pass rate per tag, tokens | Gate >= best fixed arm on both tags, and beats the average of fixed arms by >= 3 points | High |
| F02.10-U3 | Does re-injecting a state card (goal, constraints, plan, open subgoals) help on long tasks, and at what interval? | Periodic or drift-triggered state card | memory, S6 | K10 contested: reminder every 5 helped (c16, d06), plan pin did not (d05) | Needs 15-30 step items. Arms: none; every 5; every 10; on drift; plan-only pin. Metric: success, tokens | State card beats none by >= 3 points and plan-only pin does not | High |
| F02.10-U4 | Does a plan-adherence log or check improve success, or does enforcement hurt? | Adherence diagnostic (log only) or enforcement rule | G, S4 | K07 established as a fact about agents; effect on success single-source and negative lean (c02, d03) | Arms: free plan; log only; enforce "do step k next". Metric: success, repair events, pass^k | Enforce only if >= +3 points; else keep log only and add nothing | Med |
| F02.10-U5 | Does a structured domain summary (TMK-style) before planning lift obfuscated or opaque items? | Representation step in S2 for opaque domains | S2, O6 | K23 single-source, baselines differ from PlanBench (d11) | Familiar and renamed versions of the same items. Arms: plain plan; plain plan plus validator; summary then plan. Metric: plan validity | Summary lifts renamed items by >= 10 points at equal tokens | Med |
| F02.10-U6 | Does a goal restatement plus if-then trigger plan beat a plain step list for agents? | If-then plan format in S2 | S1, S2 | Human only, K18 (d12, d13: d = .36, bias-robust .15); agent single-source at best (d01) | Arms: no plan; plain list; goal restatement plus if-then triggers. 5 repeats, hard subset. Metric: success | If-then beats list by >= 3 points with no extra tokens | Med |
| F02.10-U7 | Does a re-open operator recover from a wrong early assumption? | Assumption audit trigger at S6 | G, S6 | K11 single-source (b22) | Plant a wrong assumption in multi-turn items. Arms: none; re-open on failed check. Metric: recovery rate | Recovery up >= 10 points | Med |
| F02.10-U8 | Does a verified, small routine library help later items, and does self-writing hurt on our bench? | Verified routine store in S9 with gate | memory, S9 | K12 established on 2026 coding-agent benchmarks (d14-d18); older bench types not tested | Repeated-class items. Arms: none; verified small (1-3); verified large (10+); self-written; raw trajectories. Metric: pass rate on later items | Verified small beats none by >= 3 points and beats raw trajectories | Med |
| F02.10-U9 | Is a plan quality check by execution outcome better than self-rating? | Execution-based plan scoring at S2 (code runs a dry run or checker) | S2, G5 | K24 single-source (d20); K09 human study (c20) | Generate 3 plans per item; rank by self-rating vs by code dry-run; execute the top one. Metric: success of the chosen plan | Dry-run selection beats self-rating by >= 3 points | Med |
| F02.10-U10 | Does a contradiction log (spec vs fact, step vs observation, sub-answers) improve operator choice at impasse? | Contradiction log feeding S6 / O8 | S6, O4, O8 | None (K25); Engestrom theory only (a11) | Items with planted conflicting sub-answers. Arms: no log; log in code. Metric: resolution rate, tokens | Resolution up >= 10 points at equal tokens | Low |
| F02.10-U11 | Does a loop detector (same action and observation twice) reduce ReAct-style loops? | Loop trigger into S6 | S6 | ReAct reasoning-error 47% incl. loops (b11); no test of a detector | Interleaved arm with and without detector. Metric: loop rate, success | Loops down and success up >= 2 points | Low |
| F02.10-U12 | Is the 2025-26 frontier model gap in planning still large on renamed domains? | Keep or drop the external plan check for long or opaque plans | G2, G3 | K22 for o1 and R1 only (d09, d10) | Own-plan validity with and without validator on familiar vs renamed items | Validator still adds >= 10 points on renamed items: keep. Else relax to familiar-only | Med |

## Open questions we cannot test on our bench yet

- **Long tool-heavy tasks (15-30 steps).** Needed for U3 and U4. Our current items are short. Unblock: build a small set of multi-step tool items with a code check.
- **Suchman's copier study details.** No open copy of the book; sample and method unknown (gap 8). Unblock: library access.
- **Multi-agent contradiction surfacing.** The arXiv search was rate limited and incomplete (d22). Unblock: a repeat search, or a built-in multi-agent test.
- **Skill rot over time.** Needs a long run with changing tasks. SkillBuffBench has no results yet (d19).
- **Transfer of if-then and commitment effects.** No agent-side notion of commitment is defined. Unblock: a definition we can manipulate in the prompt (goal restatement).
- **Replication of 2026 plan-following results (Liu, Oota, Mehta).** Single teams, few models (4 in Liu). Unblock: another team's replication or our own run on a coding benchmark.
- **A cheap predictability signal.** A model asked to decide when to plan failed (d07). Unblock: find code-side signals (check exists, step count, failed last step) and test them in U2.
- **Theory dispute (Vera and Simon vs Suchman).** No experiment. Unblock: a stated prediction on plan following under environment change.

## Order to run

1. **U1 (replan vs interleaved vs plan-first).** Cheapest, biggest expected gain, and the answer sets the default route for S5 and S6.
2. **U2 (rigidity gate).** Uses the same items as U1 with a tag, so it costs almost nothing extra and decides whether S0 should select a plan mode.
3. **U3 (state card re-injection).** Settles the contested K10 and affects every long run; needs the new long items built first, so run it right after U1 and U2.
