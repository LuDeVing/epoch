# Part none: Untied claims (joined)

Packets: `none_01.jsonl`–`none_05.jsonl`. Claims read: 734. Chunk files: `none_01.md`–`none_05.md`.
Current schema text: Untied claims have no home section. Skim for new parts, new guardrails, or section 4b Not-to-add. Across chunks, almost no new numbered state or guardrail is forced; residue is 4b bans, eval/logging hygiene, and confirmations of G2/G4/G5/G7/G9/G11.

This join does not replace the chunk files. It ranks proposals that recur across chunks.

## (a) What the evidence says (cross-chunk)

### A1. Multi-agent debate / persona / tip / emotion prompts do not beat a single agent plus vote at matched compute.
- Evidence: none_01-C1/C2/C6, none_02-C1/C2, none_04-C1, none_05-C1/C2.
- Type: FM, OL. Compute: matched tokens on several debate arms.
- Bearing: confirms G9, G4; expands 4b.

### A2. Premortem, EFE/active-inference stacks, predictive-coding settle loops, sleep-branded consolidation, TRIZ/morphology, D-index novelty rewards stay out.
- Evidence: none_03-C2/C3/C4, none_04-C2/C3/C4, none_05-C3/C4/C5.
- Type: H, TH, FM. Compute: mostly not compute-matched.
- Bearing: 4b expansions; no new operators.

### A3. Actionable scaffold hits: info-gain probe select; O6 verify-or-skip for grids; class-gated CoT; empty-library memory controls; contamination-aware logging.
- Evidence: none_03-C1/C8, none_02-C5/C6, none_01-C5, none_04-C9/C10, none_05-C9.
- Type: FM, OL. Compute: matched on UoT info-gain.
- Bearing: S6/S7, O6, S0/G11, section 5/6.

### A4. No new schema part is warranted from untied claims.
- Evidence: every chunk Notes section.
- Bearing: feed 4b and hygiene, not a new S10 or G13 number yet.

## (b) Conflicts

| # | Topic | Side A | Side B | Resolved as |
|---|---|---|---|---|
| 1 | Emotion/tip prompts | Older-model gains | Frontier near-null | NOT-TO-ADD for strong models |
| 2 | EFE vs plain info-gain | EFE-framed lifts | Matched-token wins from plain info-gain | Code info-gain; ban EFE controller |
| 3 | Incubation / sleep | Lab incubation d≈0.29 | Large nulls; unreplicated LLM sleep | Keep 4b; no sleep operator |
| See chunk files for claim ids. | | | | |

## (c) Proposed changes (ranked, deduped)

| # | Action | Target | Proposed wording | Claim ids (from chunks) | Strength | Equal-token test | SC row |
|---|---|---|---|---|---|---|---|
| none-C1 | NOT-TO-ADD | 4b | Debate/multi-agent default; role/expert/emotion/tip personas; "be creative" celebrity lines. | none_01-C1/C2/C9, none_02-C1/C2, none_04-C1, none_05-C1/C2 | A/B | Single+vote vs debate/persona | SC46, SC69 |
| none-C2 | NOT-TO-ADD | 4b | Premortem/scenario defaults; EFE/PC settle; sleep/TMR consolidation; habit-from-repetition; TRIZ/morphology/PSN; D/CD novelty as reward; IIT; MML/TTT weight updates; curriculum few-shot; germane-load scores; entropy-as-explore. | none_03-C2..C5/C9, none_04-C2..C5, none_05-C3..C8, none_01-C3/C4, none_02-C3/C4/C7/C8 | B | Named arm vs plain/info-gain/SC | - |
| none-C3 | ADD | S6/S7 / G5 | When hypotheses are enumerable, code picks probes by expected information gain. | none_03-C1 | B | Info-gain vs model-pick vs deeper search | SC24 |
| none-C4 | CHANGE | O6 | Grid/table/ASCII state must be code-checked against input; skip when task is symbolic. | none_02-C5 | B | Verified state vs silent CoT | - |
| none-C5 | CHANGE | S0/G11 | Prefer heavy checked path on maths/symbolic; short elsewhere. | none_01-C5, none_03-C7 | B | Class-gated CoT vs always/never | - |
| none-C6 | ADD | section 6 | Log seeds/versions/temp; tokens/dollars; leak-checked retrieval; contamination-filtered scores; empty-library memory controls. | none_02-C6/C9, none_03-C8, none_04-C9, none_05-C9 | B | Logged/leak-checked vs raw | - |
| none-C7 | CHANGE | G3 / eval | Include ARC-AGI-2-style and shifted discovery items so scores are not fitted to ARC-1. | none_04-C10 | B | ARC-1 vs ARC-2-style | SC10 |
| none-C8 | TEST-FIRST | O3/O6/O8/memory | Decompose-then-solve on held-out composition; typed externalisation; Wait after fail; shortest-consistent tie-break; offline prune. | none_02-C10, none_04-C6/C7/C8/C11, none_03-C10, none_01-C10 | C/B | Named arm vs baseline | SC69 |

## (d) What stays as is

- Section 1 single program-run agent; G9 no debate; G4 no persona voters; G7 equal-token; G2/S5 check-gated revise; G8 novelty by running; G10 text not evidence.
- No new numbered guardrail or state forced by untied packets.
- Subgoal library stays [D]; frozen weights / no training inside scaffold.

## Notes

- Chunk claims cited (approx): none_01 59, none_02 63, none_03 72, none_04 68, none_05 77.
- Join written by coordinator after all five chunks verified.
- Strongest A-leaning cluster is matched-token single-agent vs debate; most other 4b rows are B (multi-field but not compute-matched).
