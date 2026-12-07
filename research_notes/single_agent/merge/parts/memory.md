# Part memory: Memory (joined from chunks 01–04)

Packets: `memory_01.jsonl` … `memory_04.jsonl`. Claims read: 476 (476 established, 0 refuted). Chunk files: `memory_01.md`–`memory_04.md`.
Current schema text: Section 5 keeps one-line lessons by class (shown after the first attempt; trusted after help on two problems), a code-held class record for S0, and a planned subgoal library [D].

This join does not replace the chunk files. It ranks the decided proposals that recur across chunks.

## (a) What the evidence says (cross-chunk)

### A1. Ungated add-all memory and unverified self-written skills hurt; admit only after a real check.
- Evidence: across chunks — add-all and model-graded stores lose to gated/small stores (memory_01-C1, memory_02-C1, memory_03-C1, memory_04-C1; claim ids in those rows).
- Type: FM, OL. Compute: mostly not compute-matched.
- Bearing: strengthens section 5 admit rule beyond “two different problems”.

### A2. Compact retrieval (about 1–3 short entries) beats dumps; show after first attempt.
- Evidence: memory_01-C2, memory_02-C4, memory_03-C2, memory_04-C2.
- Type: FM, OL. Compute: not compute-matched.
- Bearing: supports current “after first attempt” and tightens size.

### A3. Subgoal library stays off until verified abstracted entries beat no-library and raw traces at equal tokens.
- Evidence: memory_01-C3, memory_02-C6, memory_03-C3, memory_04-C4 (SC56, SC74).
- Type: FM, OL. Compute: mixed; one matched-token arm in memory_01.
- Bearing: keeps library [D]; sharpens admission and form.

### A4. Class record belongs in code (rates, k-of-n, operator wins); model-recalled priors are weak.
- Evidence: memory_01-C6, memory_04-C3 (SC28).
- Type: H, OL, FM. Compute: not compute-matched.
- Bearing: raises class record from [D] toward testable [S].

### A5. Retrieval needs structure/diagnostic keys and a no-match outcome; embedding top-1 alone fails.
- Evidence: memory_01-C5, memory_02-C3, memory_03-C8 (SC54, SC55).
- Type: H, OL, FM. Compute: mostly not compute-matched.
- Bearing: new retrieval rules for section 5 / S0.

## (b) Conflicts

| # | Topic | Side A | Side B | Resolved as |
|---|---|---|---|---|
| 1 | Structured store vs full history when history fits | Prefer history when it fits (memory_03-C4) | Always use compact store | Prefer history when it fits; compact store when it does not (open for equal-token) |
| 2 | Delete-by-decay vs rank-and-cap | Rank-and-cap (memory_03-C6) | Utility delete/demote (memory_02-C5) | Prefer demotion/rank-cap; decay stays NOT-TO-ADD |
| See chunk files for per-chunk conflict tables with claim ids. | | | | |

## (c) Proposed changes (ranked, deduped)

| # | Action | Target | Proposed wording | Claim ids (from chunks) | Strength | Equal-token test | SC row |
|---|---|---|---|---|---|---|---|
| memory-C1 | CHANGE | section 5 lessons | Admit a lesson only after a code or held-out outcome check. Never add-all. Never trust unchecked self-written skills. Keep one-line class lessons shown after the first attempt; trusted after help on two problems. Cap live store; prune low-reuse entries. | see memory_01-C1, memory_02-C1, memory_03-C1, memory_04-C1 | B | Gated vs add-all vs none vs best-of-N, equal tokens | SC41 |
| memory-C2 | CHANGE | section 5 lessons show | Show at most 1 to 3 short entries per step; never dump the store. | memory_01-C2, memory_02-C4, memory_03-C2, memory_04-C2 | B | Sweep k in {0,1,2,4,8} equal tokens | SC41 |
| memory-C3 | CHANGE | section 5 subgoal library | Keep [D]. Store verified abstracted rules/helpers with a readable name and one example, not raw traces. Offer by structure-aware similarity; no-match allowed. Off until equal-token win vs no-library and raw history. | memory_01-C3, memory_02-C3/C6, memory_03-C3, memory_04-C4 | B | Verified library vs raw vs none, equal tokens | SC55, SC56, SC74 |
| memory-C4 | CHANGE | section 5 class record | Code-held rates with k-of-n / shrink for thin classes; operators that helped; read at S0. Never ask the model for the class base rate. | memory_01-C6, memory_04-C3 | B | Code map vs model-recalled prior, equal tokens | SC28 |
| memory-C5 | ADD | section 5 retrieval | Unique diagnostic keys; structure tags; drop near-miss distractors; hybrid lexical+semantic where needed. | memory_01-C5, memory_02-C3, memory_03-C8 | B | Unique-key vs plain top-k, equal tokens | SC54, SC55 |
| memory-C6 | ADD | section 5 write path | Same-key replace/hide; regression gate on source and held-out before commit. | memory_01-C4, memory_02-C7, memory_04-C5 | B | Append vs replace vs regress-then-commit | - |
| memory-C7 | NOT-TO-ADD | 4b | Add-all episode memory; unchecked self-authored skills; unaided whole-store rewrite; bias-checklist memory; delete-by-activation-decay as default. | memory_01-C7, memory_02-C8, memory_03-C5/C6, memory_04-C6/C7 | B | Each vs gated store at equal tokens | SC41 |
| memory-C8 | TEST-FIRST | section 5 | Spaced re-show; skip-retrieve gate; utility rerank after similarity works; dual rules+archive store; graph router for multi-hop. | memory_01-C8, memory_02-C2/C9, memory_03-C9/C10, memory_04-C8 | C/B | Named arm vs gated lessons vs best-of-N | SC54 |

## (d) What stays as is

- Lessons shown after the first attempt, never before (all chunks).
- Two-problem trust rule (reframed as the outcome check in memory-C1).
- Subgoal library remains [D] until equal-token proof.
- Program owns the class record; model fills slots only.

## Notes

- Chunk claims cited: memory_01 76, memory_02 84 (1 unknown scrubbed if present), memory_03 78, memory_04 72.
- Join written by coordinator after all four chunks verified.
- Almost no compute-matched strength-A rows across chunks; equal-token runs required before SCHEMA [E].
