# Intuitionistic and constructive logic: what we don't know and should test

*Candidates for the schema that are not established. Nothing here goes into SCHEMA.md until its test passes. Source: DEEP.md, claims.jsonl, critique.md in this folder.*

## Test before adding

| ID | What we don't know | If it works, we add | Schema part | Evidence so far | Test (arms at equal tokens; items; metric) | Add if | Priority |
|---|---|---|---|---|---|---|---|
| D03.07-U1 | Does voting only among checker-certified runs beat CoT plus majority vote? | Certified-run vote as the S7 selector where steps are checkable | S4, S7, G5 | K11; b13-b16, d06; single-source, contested (weak baseline) | A: CoT + majority over k. B: certified-run vote, fallback to A. 200+ exact-answer items (GSM8K and harder) | B beats A by >= 3 points at equal tokens on two item sets | High |
| D03.07-U2 | Do failed attempts kept in a prompted trace help (TrialMaster, SoS were trained models)? | Keep failed attempts and checker output in context at S5 | S5, memory, G2 | K05, K22; b03, d07; single-source, trained models only | A: failures + checker output visible. B: best-so-far only. Held-out checkable puzzles | A beats B by >= 3 points, token cost within 10% | High |
| D03.07-U3 | How long may the failure trace be before it hurts? | A length cap on retained failures | S5 | K07; b05 (88.7 vs 72.4); single-source, trained | A: last 1-2 failures. B: all failures. C: summarised failures | Short arm >= long arm and uses fewer tokens | Med |
| D03.07-U4 | Can LLMs separate classical from intuitionistic validity, and does a certificate requirement help? | A class-record probe and a countermodel-certificate rule for logic tasks | G3, class record | K17; c14, d15, d16; one anecdote, no benchmark | 200 formulas (LEM, DNE, Peirce, Glivenko pairs, true theorems), ground truth from an IPC decision procedure. A: plain; B: proof or Kripke countermodel checked by code; C: CoT | B cuts false-valid rate by >= 20% relative at equal tokens | Med |
| D03.07-U5 | Does requiring an explicit witness cut wrong answers on existence tasks? | Witness-required output for "find x" items; unchecked claims flagged | S4, S8 | K24, K16; d14 (120/120 vs 114/120, structured only), a21; single-source | A: free answer. B: answer must include x, code checks, one repair round. MathConstruct-like subset, 100 items | B reduces wrong-answer rate by >= 5 points at equal cost per item | High |
| D03.07-U6 | Does code execution as a verifier pay for itself on constructive items? | Code-run check in S4 for construct-type classes | S4, S0 gate | K16; c06 (about 2x accuracy, ~5x cost); single-source | A: no tools. B: up to 4 executions. Compare cost per solved item | B wins on cost per solved item, not only accuracy | Med |
| D03.07-U7 | Does a true/false/unknown verdict with late abstention improve calibration? | Final-stage "unknown" flag (never on first pass, G6) | S8 | K20; c10 (F1 0.699 vs 0.633 at coverage 0.589), d17; single-source | A: forced verdict. B: three-valued after full attempt. Mixed answerable/unanswerable items | Net score (F1 minus a coverage penalty set in advance) improves, no drop in first-pass answers | Med |
| D03.07-U8 | What fraction of agent steps can be turned into checkable witnesses? | Route table: which classes use certified gates | S0 gate | K12; b16 (43% full, 38% partial, 19% low), d14; single-source | Parse 300 traces over our task types; count checkable steps | At least 40% checkable for a class, then U1 and U5 run for that class | High |
| D03.07-U9 | Does reason-before-step ordering in prompts help? | Order rule in S2/S3 prompt templates | S2, S3 | K08; b06-b08 (+11 points best vs worst order, trained models); single-source | A: reason then step. B: step then reason. Multi-step items | A beats B by >= 3 points | Low |
| D03.07-U10 | Does testing generated lemmas by use catch errors that compile checks miss? | Downstream-use test in S8 for generated helpers | S8, G3 | K19; c09 (80.3 compile vs 38.9 test); single-source | A: compile-only. B: run dependants. Generated helper functions | B cuts false-accept rate by >= 25% relative | Med |
| D03.07-U11 | Does task-local context before the first attempt help on proof-like items as much as in Coq? | Context pack (local lemmas, similar solved items) in S1/S3 | S1, S3 | K14; b18 (25.7 to 49.2), c12, c25; established for Coq, untested for our items | A: context pack. B: none. Proof-like tasks | A beats B by >= 5 points at equal tokens | Med |
| D03.07-U12 | Do long constructions need forced subgoal splitting (success halves above about 30 steps)? | Length trigger into S6/O3 with per-subgoal checks | S6, O3, G12 | K25; d11, b20; established for Rocq provers | A: one long attempt. B: split at 10-step subgoals with checks. Long-chain items | B beats A by >= 5 points on items above 30 steps | Med |

## Open questions we cannot test on our bench yet

- Human studies of witness-seeking proof reading: full texts of Inglis and Alcock (2012) and Panse et al. (2018) were not readable. Unblock: access to the papers, or our own small reading study.
- Whether 2026 frontier models change MathConstruct scores: no new published numbers. Unblock: run the benchmark ourselves or find a 2026 leaderboard.
- Free-text witness requirement: EG-VAR works only where a formaliser and kernel exist. Unblock: a checkable free-text proxy (quote check, retrieved passage match).
- Whether the Typed CoT result replicates at all: one preprint, weak baseline. Unblock: independent code or our own implementation (U1).
- Exact TrialMaster Lean call counts and the DeepSeek-Prover-V2 figure mapping were not verified. Unblock: re-open the tables.
- Whether intuitionistic (rather than classical) reasoning matters for a model: no measurement exists. Unblock: U4 results.

## Order to run

1. D03.07-U8 (checkability census): cheapest, and it decides which classes U1 and U5 apply to.
2. D03.07-U1 (gated vs plain majority vote): the biggest claimed gain, and the baseline is weak, so a fair test settles it.
3. D03.07-U2 (failed attempts visible vs pruned): small change, links to guardrail G2, and has two domains of support in trained models.
