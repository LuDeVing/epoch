# Packet counts

Built by `build_packets.py`. Source: `research_notes/thinking_sciences/*/subfields/*/claims.jsonl`.

- Claims scanned: **17498**
- Claims kept (status starts with established or refuted): **5054**
- Distinct raw `schema_part` values among kept claims: 2295
- Kept claims with a multi-part tag (filed under the first part): 1925
- Duplicate claim ids among kept claims: 0
- Chunk limit: 150 claims per file

## Kept claims by status

| Status | Claims |
|---|---|
| established | 5036 |
| refuted | 14 |
| established-negative | 2 |
| established (humans); untested in LLMs | 1 |
| established-in-trained-models, untested-for-prompting | 1 |

## Groups

| Group | Claims | Established | Refuted | Fields | Files | Approx tokens |
|---|---|---|---|---|---|---|
| G1 | 122 | 122 | 0 | 40 | `G1.jsonl` (122) | 22,655 |
| G2 | 148 | 148 | 0 | 41 | `G2.jsonl` (148) | 26,661 |
| G3 | 150 | 150 | 0 | 38 | `G3.jsonl` (150) | 27,438 |
| G4 | 151 | 151 | 0 | 34 | `G4_01.jsonl` (76), `G4_02.jsonl` (75) | 27,213 |
| G5 | 133 | 133 | 0 | 41 | `G5.jsonl` (133) | 23,263 |
| G6 | 27 | 27 | 0 | 14 | `G6.jsonl` (27) | 4,727 |
| G7 | 53 | 52 | 1 | 30 | `G7.jsonl` (53) | 9,322 |
| G8 | 21 | 21 | 0 | 11 | `G8.jsonl` (21) | 3,847 |
| G9 | 25 | 25 | 0 | 11 | `G9.jsonl` (25) | 4,513 |
| G10 | 37 | 36 | 1 | 22 | `G10.jsonl` (37) | 6,491 |
| G11 | 62 | 62 | 0 | 22 | `G11.jsonl` (62) | 11,383 |
| G12 | 64 | 64 | 0 | 24 | `G12.jsonl` (64) | 11,064 |
| S0 | 215 | 215 | 0 | 40 | `S0_01.jsonl` (108), `S0_02.jsonl` (107) | 39,230 |
| S1 | 144 | 144 | 0 | 22 | `S1.jsonl` (144) | 26,017 |
| S2 | 134 | 134 | 0 | 34 | `S2.jsonl` (134) | 24,533 |
| S3 | 142 | 142 | 0 | 34 | `S3.jsonl` (142) | 25,950 |
| S4 | 107 | 107 | 0 | 28 | `S4.jsonl` (107) | 19,675 |
| S5 | 92 | 92 | 0 | 23 | `S5.jsonl` (92) | 15,795 |
| S6 | 156 | 156 | 0 | 25 | `S6_01.jsonl` (78), `S6_02.jsonl` (78) | 26,773 |
| S7 | 106 | 106 | 0 | 23 | `S7.jsonl` (106) | 19,047 |
| S8 | 33 | 33 | 0 | 8 | `S8.jsonl` (33) | 5,949 |
| S9 | 45 | 45 | 0 | 15 | `S9.jsonl` (45) | 7,777 |
| O1 | 55 | 55 | 0 | 25 | `O1.jsonl` (55) | 9,203 |
| O2 | 15 | 15 | 0 | 10 | `O2.jsonl` (15) | 2,683 |
| O3 | 52 | 52 | 0 | 19 | `O3.jsonl` (52) | 9,869 |
| O4 | 21 | 21 | 0 | 10 | `O4.jsonl` (21) | 3,950 |
| O5 | 18 | 18 | 0 | 7 | `O5.jsonl` (18) | 3,181 |
| O6 | 25 | 24 | 1 | 12 | `O6.jsonl` (25) | 4,349 |
| O7 | 104 | 104 | 0 | 21 | `O7.jsonl` (104) | 18,514 |
| O8 | 8 | 8 | 0 | 6 | `O8.jsonl` (8) | 1,410 |
| memory | 476 | 476 | 0 | 61 | `memory_01.jsonl` (119), `memory_02.jsonl` (119), `memory_03.jsonl` (119), `memory_04.jsonl` (119) | 85,526 |
| logging | 17 | 17 | 0 | 10 | `logging.jsonl` (17) | 3,033 |
| general_G | 789 | 789 | 0 | 65 | `general_G_01.jsonl` (132), `general_G_02.jsonl` (132), `general_G_03.jsonl` (132), `general_G_04.jsonl` (132), `general_G_05.jsonl` (132), `general_G_06.jsonl` (129) | 142,763 |
| general_O | 377 | 377 | 0 | 65 | `general_O_01.jsonl` (126), `general_O_02.jsonl` (126), `general_O_03.jsonl` (125) | 68,084 |
| general_S | 120 | 120 | 0 | 42 | `general_S.jsonl` (120) | 21,581 |
| general_other | 76 | 76 | 0 | 38 | `general_other.jsonl` (76) | 13,068 |
| none | 734 | 723 | 11 | 65 | `none_01.jsonl` (147), `none_02.jsonl` (147), `none_03.jsonl` (147), `none_04.jsonl` (147), `none_05.jsonl` (146) | 119,367 |
| **total** | **5054** | | | | 54 files | 895,904 |

## What went into the `general` family and `logging`

Tags with no specific state, guardrail or operator number (G#, G, O, O#, S#, G-budget, proposed G13+ or O9+,
free text). The family is split by kind so each packet is workable:
`general_G` = unnumbered or new guardrail, `general_O` = unnumbered or new operator,
`general_S` = unnumbered or new state, `general_other` = the rest; `logging` = measurement, harness and
evaluation tags (SCHEMA section 6). Inside each, claims are sorted by a rough topic read from the tag text,
so like claims share a chunk.

| Group | Topic | Claims |
|---|---|---|
| general_G | budget_stop | 54 |
| general_G | calibration | 79 |
| general_G | context_bias | 63 |
| general_G | memory_learn | 27 |
| general_G | represent_plan | 14 |
| general_G | revise_search | 11 |
| general_G | sample_select | 34 |
| general_G | verify | 196 |
| general_G | zz_untagged | 311 |
| general_O | budget_stop | 22 |
| general_O | calibration | 4 |
| general_O | context_bias | 22 |
| general_O | memory_learn | 24 |
| general_O | represent_plan | 20 |
| general_O | revise_search | 21 |
| general_O | sample_select | 59 |
| general_O | verify | 65 |
| general_O | zz_untagged | 140 |
| general_S | budget_stop | 12 |
| general_S | calibration | 1 |
| general_S | context_bias | 5 |
| general_S | memory_learn | 15 |
| general_S | represent_plan | 14 |
| general_S | revise_search | 5 |
| general_S | sample_select | 5 |
| general_S | verify | 19 |
| general_S | zz_untagged | 44 |
| general_other | budget_stop | 13 |
| general_other | calibration | 2 |
| general_other | context_bias | 5 |
| general_other | memory_learn | 5 |
| general_other | represent_plan | 5 |
| general_other | revise_search | 1 |
| general_other | sample_select | 5 |
| general_other | verify | 9 |
| general_other | zz_untagged | 31 |
| logging | context_bias | 2 |
| logging | verify | 2 |
| logging | zz_untagged | 13 |

Most common raw values:

| Raw schema_part | Claims |
|---|---|
| `G` | 51 |
| `G#` | 17 |
| `G#/memory` | 16 |
| `O#` | 13 |
| `O` | 13 |
| `O/memory` | 9 |
| `G/memory` | 7 |
| `G#/O#` | 7 |
| `S#/memory` | 7 |
| `G/S8` | 6 |
| `G (sum-to-one)` | 6 |
| `O#/memory` | 5 |
| `G (verification)` | 4 |
| `G-budget` | 4 |
| `O-select` | 4 |
| `G#/S0` | 3 |
| `G/S2` | 3 |
| `G (do not trust self-report)` | 3 |
| `G#/none` | 3 |
| `G/S7` | 3 |
| `G-verify` | 3 |
| `G/O5` | 3 |
| `G (calibration), S6` | 3 |
| `G#/S#` | 3 |
| `G confidence guardrail` | 3 |
| `G/S0` | 3 |
| `operators` | 3 |
| `restart operator / G budget` | 3 |
| `S/O8` | 3 |
| `output format` | 3 |
| `G (per-domain recalibration)` | 2 |
| `G/S6` | 2 |
| `G (context hygiene)` | 2 |
| `G (diversity), S1 seed choice` | 2 |
| `G (evaluation)` | 2 |
| `G#/O1` | 2 |
| `G/independence` | 2 |
| `G (anti-sycophancy)` | 2 |
| `G (evidence weighting)` | 2 |
| `G (default-culture guardrail)` | 2 |
| ... 1111 more distinct values | 1145 |

## Kept claims by field

| Field | Claims |
|---|---|
| A01 | 79 |
| A02 | 80 |
| A03 | 117 |
| A04 | 90 |
| A05 | 84 |
| A06 | 108 |
| A07 | 92 |
| A08 | 71 |
| A09 | 72 |
| A10 | 78 |
| A11 | 69 |
| A12 | 51 |
| A13 | 89 |
| A14 | 80 |
| A15 | 67 |
| A16 | 67 |
| A17 | 103 |
| A18 | 82 |
| A19 | 65 |
| A20 | 71 |
| B01 | 70 |
| B02 | 97 |
| B03 | 59 |
| B04 | 66 |
| B05 | 78 |
| C01 | 105 |
| C02 | 49 |
| C03 | 50 |
| C04 | 79 |
| C05 | 103 |
| C06 | 117 |
| C07 | 76 |
| C08 | 96 |
| C09 | 90 |
| C10 | 58 |
| C11 | 76 |
| C12 | 101 |
| D01 | 76 |
| D02 | 92 |
| D03 | 104 |
| D04 | 61 |
| D05 | 86 |
| D06 | 69 |
| D07 | 76 |
| E01 | 74 |
| E02 | 71 |
| E03 | 78 |
| E04 | 64 |
| E05 | 61 |
| E06 | 56 |
| E07 | 64 |
| E08 | 100 |
| E09 | 97 |
| E10 | 49 |
| E11 | 72 |
| E12 | 66 |
| E13 | 74 |
| E14 | 53 |
| E15 | 58 |
| E16 | 61 |
| E17 | 56 |
| E18 | 106 |
| F01 | 60 |
| F02 | 82 |
| F03 | 103 |

## All statuses seen (all claims, kept or not)

| Status | Claims | Kept |
|---|---|---|
| single-source | 10030 | no |
| established | 5036 | yes |
| contested | 2197 | no |
| open | 94 | no |
| supported | 24 | no |
| untested | 16 | no |
| refuted | 14 | yes |
| unverified | 9 | no |
| unsupported | 7 | no |
| provisional | 6 | no |
| open-gap | 5 | no |
| hypothesis | 5 | no |
| unresolved | 5 | no |
| supported-indirect | 3 | no |
| open-question | 3 | no |
| preliminary | 3 | no |
| supported-by-multiple | 3 | no |
| plausible | 3 | no |
| unknown | 2 | no |
| established-negative | 2 | yes |
| weak | 2 | no |
| speculative | 2 | no |
| not-found | 2 | no |
| weakened | 2 | no |
| gap-open | 2 | no |
| unverified-negative | 1 | no |
| no-evidence | 1 | no |
| replicated-preprint | 1 | no |
| hold | 1 | no |
| unreplicated | 1 | no |
| single-source, weakened | 1 | no |
| dropped-unsupported | 1 | no |
| no-evidence-found | 1 | no |
| established (humans); untested in LLMs | 1 | yes |
| single-source, contested | 1 | no |
| single-source, corrected | 1 | no |
| established-in-trained-models, untested-for-prompting | 1 | yes |
| single-source, abstract-level | 1 | no |
| downgraded | 1 | no |
| conjecture | 1 | no |
| absence-not-searched-exhaustively | 1 | no |
| open gap | 1 | no |
| mixed | 1 | no |
| zero-source | 1 | no |
| supported-by-related | 1 | no |
| model-only | 1 | no |
