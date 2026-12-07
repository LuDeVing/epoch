# Merge progress

One line is appended after each finished part. If the run is restarted: read this file, then continue from the
first part in the plan below that has no line under "Done".

## Plan

Step 1, packets: `build_packets.py` writes `packets/` and `counts.md`.
Step 2, parts: one file per group under `parts/`, written by the rules in `PART_INSTRUCTIONS.md`.
Groups with several packet files are merged chunk by chunk (`parts/<group>_NN.md`), then joined into
`parts/<group>.md`.

| Order | Part files to write | Packet files |
|---|---|---|
| 1 | G1, G2, G3, G4, G5 | one packet each (G4 has two files) |
| 2 | G6, G7, G8, G9, G10, G11, G12 | one packet each |
| 3 | S0 to S9 | one packet each (S0 and S6 have two files) |
| 4 | O1 to O8 | one packet each |
| 5 | memory_01 to memory_04, then memory | four chunks |
| 6 | logging, general_other, general_S | one packet each |
| 7 | general_O_01 to general_O_03, then general_O | three chunks |
| 8 | general_G_01 to general_G_06, then general_G | six chunks |
| 9 | none_01 to none_05, then none | five chunks |

Step 3, check: `verify_parts.py` checks every cited claim id and every table against the packets.
Step 4, final documents: `../MASTER_SYNTHESIS.md` and `../SCHEMA_v2_PROPOSED.md`.

## Done

| When | Part | Claims read | Claims cited | Changes proposed | Conflicts | Note |
|---|---|---|---|---|---|---|
| 2026-12-07 | packets | 5,054 kept of 17,498 scanned | - | - | - | 37 groups, 54 files. The "general" family (1,362 claims with free-text tags such as "G (calibration)") was split by kind into general_G, general_O, general_S, general_other; 17 measurement tags went to logging. |
| 2026-12-07 | G1 | 122 | 65 | 10 (ADD 2, CHANGE 5, NOT-TO-ADD 1, TEST-FIRST 2) | 4 | Supports G1 as written; no claim is an equal-token test of signal-fired doubt, so no row reaches strength A. |
| 2026-12-07 | G9 | 25 | 25 | 6 (ADD 1, CHANGE 2, NOT-TO-ADD 2, TEST-FIRST 1) | 2 | Supports G9; matching is mostly by calls, not tokens; no frontier reasoning-model test. |
| 2026-12-07 | G2 | 148 | 120 | 8 (CHANGE 6, NOT-TO-ADD 1, TEST-FIRST 1) | 3 | Supports G2; strongest: revision only from code-located failing output; S5 adopt patch only when check improves. Verified clean (0 unknown, 0 flagged). |
| 2026-12-07 | G4 | 151 | 118 | 8 (ADD 2, CHANGE 4, NOT-TO-ADD 1, TEST-FIRST 1) | 5 | Supports G4; strongest: quantify dependence (n_eff, shared-error ceiling); agreement never a pass. Verified clean. |
| 2026-12-07 | G5 | 133 | 128 | 8 (ADD 2, CHANGE 3, NOT-TO-ADD 2, TEST-FIRST 1) | 4 | Supports G5; strongest: code selects whenever a check/solver/ledger exists; judge may order never gate. Verified clean. |
| 2026-12-07 | RESUMED | - | - | - | - | Resume: G3 missing; then Order 2 (G6-G8,G10-G12). G4/G5 recovered from prior run. |
| 2026-12-07 | G7 | 53 | 53 | 8 (ADD 2, CHANGE 2, NOT-TO-ADD 3, TEST-FIRST 1) | 3 | Supports G7; equal-token pay-for-itself. Verified clean. |
| 2026-12-07 | G8 | 21 | 21 | 7 (ADD 1, CHANGE 3, NOT-TO-ADD 2, TEST-FIRST 1) | 1 | Supports G8; novelty by running not model opinion. Verified (1 number flag). |
| 2026-12-07 | G11 | 62 | 50 | 9 (ADD 1, CHANGE 2, NOT-TO-ADD 4, TEST-FIRST 2) | 3 | Supports G11; brief thinking / short parallel attempts. Verified clean. |
| 2026-12-07 | G12 | 64 | 55 | 8 (ADD 3, CHANGE 2, NOT-TO-ADD 2, TEST-FIRST 1) | 3 | Supports G12; spend by difficulty / search with foothold. Verified (2 number flags). |
| 2026-12-07 | G3-retry | - | - | - | - | G3 agent reported success but parts/G3.md missing; resumed agent to rewrite file. |
| 2026-12-07 | G3 | 150 | 97 | 8 (ADD 2, CHANGE 3, NOT-TO-ADD 1, TEST-FIRST 2) | 3 | Recovered from agent branch; unfitted-check pass. Verified clean. |
| 2026-12-07 | G6 | 27 | 27 | 6 (ADD 1, CHANGE 2, NOT-TO-ADD 3) | 2 | Recovered from agent branch; submit best-by-check. Verified clean. |
| 2026-12-07 | G10 | 37 | 25 | 6 (ADD 2, CHANGE 2, NOT-TO-ADD 2) | 2 | Recovered from agent branch; reasoning text not evidence. Verified clean. |
| 2026-12-07 | Orders1-2 | - | - | - | - | All G1-G12 on disk under cursor/g5-schema-merge-4f4c. Agents had committed to separate branches; files extracted via git show. Next: Order 3 S0-S9. |
| 2026-12-07 | S2 | 134 | 72 | 10 (ADD 3, CHANGE 3, NOT-TO-ADD 2, TEST-FIRST 2) | 4 | Verified clean. |
| 2026-12-07 | S4 | 107 | 72 | 10 (ADD 7, NOT-TO-ADD 2, TEST-FIRST 1) | 3 | Verified; 1 unknown id, 4 number flags. |
| 2026-12-07 | S5 | 92 | 46 | 8 (CHANGE 5, NOT-TO-ADD 2, TEST-FIRST 1) | 3 | Verified clean. |
| 2026-12-07 | S7 | 106 | 72 | 10 (ADD 2, CHANGE 4, NOT-TO-ADD 2, TEST-FIRST 2) | 4 | Verified; 1 unknown id, 5 number flags. |
| 2026-12-07 | S8 | 33 | 32 | 8 (ADD 1, CHANGE 3, NOT-TO-ADD 2, TEST-FIRST 2) | 4 | Independent code/tool check not self-approve. Verified clean. |
| 2026-12-07 | S9 | 45 | 44 | 8 (ADD 2, CHANGE 2, NOT-TO-ADD 2, TEST-FIRST 2) | 3 | Verified; 3 number flags. |
| 2026-12-07 | S0 | 215 | 78 | 10 (ADD 2, CHANGE 3, NOT-TO-ADD 3, TEST-FIRST 2) | 3 | Verified clean. |
| 2026-12-07 | S1 | 144 | 79 | 9 (ADD 3, CHANGE 3, NOT-TO-ADD 1, TEST-FIRST 2) | 4 | Verified (1 number flag). |
| 2026-12-07 | S3 | 142 | 78 | 10 (ADD 3, CHANGE 2, NOT-TO-ADD 3, TEST-FIRST 2) | 4 | Verified (3 number flags). |
| 2026-12-07 | S6 | 156 | 78 | 11 (ADD 3, CHANGE 3, NOT-TO-ADD 3, TEST-FIRST 2) | 4 | Verified clean. |
| 2026-12-07 | Order3 | - | - | - | - | S0-S9 complete. Next: O1-O8. |
| 2026-12-07 | O2 | 15 | 15 | 5 (CHANGE 3, NOT-TO-ADD 1, TEST-FIRST 1) | 2 | Verified; 1 unknown id to scrub. |
| 2026-12-07 | O3 | 52 | 42 | 8 (ADD 1, CHANGE 4, NOT-TO-ADD 1, TEST-FIRST 2) | 3 | Verified clean. |
| 2026-12-07 | O5 | 18 | 18 | 7 (ADD 1, CHANGE 2, NOT-TO-ADD 2, TEST-FIRST 2) | 2 | Verified clean. |
| 2026-12-07 | O8 | 8 | 8 | 5 (CHANGE 2, NOT-TO-ADD 2, TEST-FIRST 1) | 0 | Verified; 1 foreign id. |
| 2026-12-07 | O1 | 55 | 38 | 7 (ADD 2, CHANGE 1, NOT-TO-ADD 3, TEST-FIRST 1) | 2 | Verified; 2 unknown ids to scrub. |
| 2026-12-07 | O4 | 21 | 21 | 7 (ADD 1, CHANGE 2, NOT-TO-ADD 2, TEST-FIRST 2) | 2 | Verified clean. |
| 2026-12-07 | O6 | 25 | 25 | 8 (ADD 2, CHANGE 2, NOT-TO-ADD 4) | 2 | Verified clean. |
| 2026-12-07 | O7 | 104 | 78 | 8 (ADD 2, CHANGE 3, NOT-TO-ADD 2, TEST-FIRST 1) | 4 | Verified (1 number flag). |
| 2026-12-07 | Order4 | - | - | - | - | O1-O8 complete on disk. Next: memory chunks. |
| 2026-12-07 | Order5-start | - | - | - | - | Launched memory_01..04 chunk merges. |
| 2026-12-07 | memory_03 | 119 | 78 | 10 (ADD 3, CHANGE 3, NOT-TO-ADD 2, TEST-FIRST 2) | 5 | Verified (1 number flag). |
| 2026-12-07 | memory_04 | 119 | 72 | 8 (ADD 2, CHANGE 3, NOT-TO-ADD 2, TEST-FIRST 1) | 4 | Verified (1 number flag). |
| 2026-12-07 | memory_01 | 119 | 76 | 8 (ADD 2, CHANGE 4, NOT-TO-ADD 1, TEST-FIRST 1) | 4 | Verified clean. |
| 2026-12-07 | memory_02 | 119 | 84 | 9 (ADD 4, CHANGE 3, NOT-TO-ADD 1, TEST-FIRST 1) | 4 | Verified after scrubbing unknown id. |
| 2026-12-07 | memory | 476 | - | 8 joined (deduped) | - | Joined memory.md from chunks 01-04. |
| 2026-12-07 | logging | 17 | 17 | 6 (ADD 5, NOT-TO-ADD 1) | 1 | Verified clean. |
| 2026-12-07 | general_other | 76 | 57 | 10 (ADD 3, CHANGE 4, NOT-TO-ADD 2, TEST-FIRST 1) | 4 | Verified clean. |
| 2026-12-07 | general_S | 120 | 78 | 12 (ADD 4, CHANGE 3, NOT-TO-ADD 2, TEST-FIRST 3) | 4 | Verified; 1 unknown id flag. |
| 2026-12-07 | general_O_01 | 126 | 59 | 10 (ADD 4, CHANGE 1, NOT-TO-ADD 4, TEST-FIRST 1) | 3 | Verified clean. Debate NOT-TO-ADD strongest. |
| 2026-12-07 | general_O_02 | 126 | 96 | 10 (ADD 5, CHANGE 1, NOT-TO-ADD 3, TEST-FIRST 1) | 5 | Verified clean. |
| 2026-12-07 | general_O_03 | 125 | 78 | 10 (ADD 2, CHANGE 1, NOT-TO-ADD 5, TEST-FIRST 2) | 5 | Verified clean. |
| 2026-12-07 | general_O | 377 | - | 7 joined | - | Joined general_O.md from chunks 01-03. |
| 2026-12-07 | general_G_01 | 132 | 86 | 11 (CHANGE 3, ADD 2, NOT-TO-ADD 4, TEST-FIRST 2) | 4 | Verified (2 number flags). Budget stop + calibration. |
| 2026-12-07 | general_G_03 | 132 | 89 | 9 (CHANGE 4, ADD 3, NOT-TO-ADD 1, TEST-FIRST 1) | 3 | Verified (1 number flag). Verify + sample-select. |
| 2026-12-07 | none_02 | 147 | 63 | 10 (NOT-TO-ADD 6, CHANGE 1, ADD 2, TEST-FIRST 1) | 3 | Verified clean. Debate/persona bans; O6 verify-or-skip. |
| 2026-12-07 | none_04 | 147 | 68 | 11 (NOT-TO-ADD 5, ADD 1, CHANGE 1, TEST-FIRST 4) | 3 | Verified clean. Persona/premortem/IIT bans; ARC-2 eval. |
| 2026-12-07 | none_05 | 146 | 77 | 10 (NOT-TO-ADD 8, ADD 1, CHANGE 1) | 3 | Verified clean. Persona/debate/TRIZ/D-index bans. |
| 2026-12-07 | Order8-9-resume | - | - | - | - | Landed G01/G03 + none02/04/05. Restarting missing: general_G_02/04/05/06, none_01/03. |
| 2026-12-07 | general_G_04 | 132 | 78 | 10 (CHANGE 3, ADD 3, NOT-TO-ADD 3, TEST-FIRST 1) | 3 | Verified clean. Outside-check revise; pushback hold. |
| 2026-12-07 | general_G_05 | 132 | 75 | 10 (ADD 5, CHANGE 2, NOT-TO-ADD 2, TEST-FIRST 1) | 4 | Verified after scrubbing unknown D02.05-K12; 3 number flags remain. |
| 2026-12-07 | none_01 | 147 | 59 | 10 (NOT-TO-ADD 6, CHANGE 3, TEST-FIRST 1) | 4 | Verified clean. Tip/persona/curriculum bans; single-agent default. |
| 2026-12-07 | none_03 | 147 | 72 | 10 (ADD 1, NOT-TO-ADD 5, CHANGE 3, TEST-FIRST 1) | 3 | Verified (1 number flag). Info-gain probes; EFE/PC/sleep bans. |
| 2026-12-07 | general_G_02 | 132 | 95 | 10 (CHANGE 2, ADD 3, NOT-TO-ADD 4, TEST-FIRST 1) | 5 | Verified after scrubbing unknown A04.02-K13, B01.01-K17. |
| 2026-12-07 | general_G_06 | 129 | 76 | 10 (ADD 3, CHANGE 4, NOT-TO-ADD 1, TEST-FIRST 2) | 4 | Verified after scrubbing foreign E08.02-K09. Hold-under-challenge strongest. |
| 2026-12-07 | Order8-9-chunks | - | - | - | - | All general_G_01-06 and none_01-05 on disk. Next: join general_G.md + none.md. |
| 2026-12-07 | general_G | 789 | - | 8 joined (deduped) | - | Joined general_G.md from chunks 01-06. |
| 2026-12-07 | none | 734 | - | 8 joined (deduped) | - | Joined none.md from chunks 01-05. Order 8-9 complete. |
| 2026-12-07 | verify_all-start | - | - | - | - | Running full verify_parts.py before final docs. |
| 2026-12-07 | verify_all | - | - | - | - | Full verify: leaf parts 0 unknown after scrubs. Number flags remain on some files (acceptable). Joined files short-table badrows expected. |
| 2026-12-07 | MASTER_SYNTHESIS | - | - | - | - | Wrote research_notes/single_agent/MASTER_SYNTHESIS.md |
| 2026-12-07 | SCHEMA_v2_PROPOSED | - | - | - | - | Wrote research_notes/single_agent/SCHEMA_v2_PROPOSED.md (v0.3-proposed). SCHEMA.md NOT edited. |
| 2026-12-07 | DONE | - | - | - | - | Orders 1-9 + verify_all + final docs complete. |
