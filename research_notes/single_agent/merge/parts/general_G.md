# Part general_G: Unnumbered / free-text guardrail claims (joined)

Packets: `general_G_01.jsonl`–`general_G_06.jsonl`. Claims read: 789. Chunk files: `general_G_01.md`–`general_G_06.md`.
Current schema text: G1–G12 and section 4b already cover signal-gated doubt, revise-from-check, unfitted passes, sample dependence, code select, no first-pass abstain, equal-token payback, novelty-by-running, no debate, reasoning-text-not-evidence, brief thinking, spend-by-difficulty; 4b bans slow-down, unaided self-reflection, bias checklists, ACH, debate, incubation, creativity prompts, verbal-confidence stop.

This join does not replace the chunk files. It ranks proposals that recur across chunks.

## (a) What the evidence says (cross-chunk)

### A1. Intrinsic self-correction / same-model veto without an outside signal hurts; revise only from tool, test or located failing output.
- Evidence: general_G_02-C3, G_03-C1, G_04-C1, G_05-C2/C3, G_06-C2 (claim ids in those rows).
- Type: OL, FM. Compute: mixed; some matched calls.
- Bearing: strengthens G2 and 4b.

### A2. Adaptive stop and difficulty routing cut tokens at equal or higher accuracy; force-extend and uncapped reflect lose.
- Evidence: general_G_01-C1/C2/C5/C7.
- Type: OL, FM. Compute: matched calls on some stop arms.
- Bearing: sharpens G11/G12.

### A3. Debate, persona/committee, verbal confidence, LLM novelty scores, and prompt-only debias stay out.
- Evidence: general_G_01-C6/C8, G_02-C2/C6/C8, G_03-C4, G_04-C6/C7/C8, G_05-C3/C7, G_06-C4/C5.
- Type: OL, FM. Compute: matched tokens on debate arms.
- Bearing: expands 4b; confirms G4/G5/G8/G9/G10.

### A4. Structural S1 hygiene (mark/filter cues) beats ignore-instructions; hold under challenge needs code, not anti-sycophancy prompts.
- Evidence: general_G_02-C1/C4, G_04-C3, G_06-C1/C7.
- Type: OL, FM. Compute: mostly not compute-matched.
- Bearing: S1 CHANGE + candidate new hold guardrail [S].

### A5. Eval/checker hygiene: anti-leak suites, vacuous-pass reject, cite-or-drop numbers, equal-token baselines for every scaffold arm.
- Evidence: general_G_05-C1/C4, G_06-C3/C8, G_01-C4, G_03-C6.
- Type: OL, FM. Compute: mixed.
- Bearing: section 6 and G3/G5/G7.

## (b) Conflicts

| # | Topic | Side A | Side B | Resolved as |
|---|---|---|---|---|
| 1 | No-tool re-check on 2025-26 models | Classic collapse without outside signal | Small gains on high-verifiability classes | Keep G2 default; no-tool exception TEST-FIRST only (G_04-C10) |
| 2 | Verbalized confidence | Overconfident; ban as stop | Sometimes better ECE as report metric | Keep 4b stop ban; report-only allowed |
| 3 | Force-extend vs stop early | Small Wait gains | Longer hurts easy; first round often already right | Cap-and-restart; no force-extend default |
| See chunk files for claim ids. | | | | |

## (c) Proposed changes (ranked, deduped)

| # | Action | Target | Proposed wording | Claim ids (from chunks) | Strength | Equal-token test | SC row |
|---|---|---|---|---|---|---|---|
| general_G-C1 | CHANGE | G2 | Revise only from outside signal (code-located fail, tool, test). Never unaided self-edit or same-model veto. | G_02-C3, G_03-C1, G_04-C1, G_05-C2, G_06-C2 | A/B | Self vs tool-gated vs best-of-N | SC34, SC48 |
| general_G-C2 | CHANGE | G11/G12 | Cheap-first; cap length; adaptive stop on agreement/check; open search only mid+foothold; no force-Wait. | G_01-C1/C2/C5, G_03-C9 | A | Fixed-N vs stop vs routed budget | SC12, SC35 |
| general_G-C3 | NOT-TO-ADD | 4b | Debate/committees; verbal-confidence stop; prompt-only debias; LLM novelty as gate; bare anti-sycophancy; Aha/Wait as verify. | G_01-C6/C8, G_02-C2/C6, G_03-C4, G_04-C6/C8, G_05-C3/C7, G_06-C4 | A | Debate/prompt vs SC/code at equal tokens | - |
| general_G-C4 | CHANGE | S1 | Code-mark or filter suggestive cues, stance, anchors; keep original beside clean restatement. | G_02-C1, G_06-C7 | B | Filter vs ignore vs plain | SC38 |
| general_G-C5 | ADD | new guardrail [S] | Hold under challenge: flip only on new checkable evidence or code-located fail. | G_04-C3, G_06-C1, G_02-C4 | B | Challenge with vs without re-verify | - |
| general_G-C6 | CHANGE | G5/G8/G10 | Code selects; novelty by running; reasoning text not evidence; harvest abandoned candidates then endorse. | G_01-C3/C4, G_03-C2/C3/C5, G_04-C2/C5, G_06-C5/C6 | B | Run-based vs text-judge | SC60 |
| general_G-C7 | ADD | G3/S8/section 6 | Checker audit (reject vacuous); anti-leak eval; cite-or-drop numbers; equal-token baseline for every scaffold. | G_03-C6, G_05-C1/C4, G_06-C3/C8 | B | Leak/vacuous/cite arms | SC10, SC22, SC15 |
| general_G-C8 | TEST-FIRST | G2/G6/G12 | No-tool re-check on high-verifiability only; code-gated abstain-or-ask; restart schedules. | G_04-C10, G_06-C9/C10, G_01-C10 | C/B | Named arm vs default | SC32, SC45, SC48 |

## (d) What stays as is

- G1 signal-gated doubt; G3 unfitted check; G4 agreement is a hint; G6 never empty-abstain first pass; G7 pay-for-itself; G9 no debate.
- Core 4b rows (unaided reflection, verbal-confidence stop, bias checklists, ACH, incubation).
- Guardrail edits still need our own equal-token runs (SCHEMA section 8).

## Notes

- Chunk claims cited (approx): G01 86, G02 95, G03 89, G04 78–88, G05 72–75, G06 76.
- Join written by coordinator after all six chunks verified; unknown/foreign ids scrubbed in G02/G05/G06.
- Strength A rows concentrate on debate bans and adaptive-stop clusters with matched compute; most new ADD rows are B until our run.
