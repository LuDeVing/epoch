# Part general_other: Untagged and misc established claims

Packet: `general_other.jsonl`. Claims read: 76 (76 established, 0 refuted). Fields covered: 38.
Current schema text for this part, in one or two sentences: No dedicated schema section. Claims land on architecture (program decides; model fills slots), G7, G9, G11/G12, section 4b, section 5 class record and subgoal library, and check/select under G2/G5/S4/S7.

## (a) What the evidence says

### A1. At matched thinking tokens, one agent beats multi-agent splits on multi-hop QA.
- Evidence: at 1000 tokens single 0.418 vs debate 0.388, roles 0.381, sequential 0.379, subtask-parallel 0.369, ensemble 0.333 (F02.01-K22). Above 500 tokens one agent matched or beat planner/role/debate/ensemble; a centralised multi-agent system lost by 28 points and used 2.8 to 6.1 times the tokens (E14.03-K20). Self-consistency beats debate at equal response counts (GSM8K 88.2 at 9 vs about 83) (E01.05-K26). Same-model debate can raise bias (FOMC 0.5020 vs vanilla 0.3805) (E18.08-K19).
- Type: FM, OL. Compute: matched (tokens) for F02.01-K22 and E14.03-K20; matched (responses) for E01.05-K26.
- Bearing on the schema: supports section 1 and G9.

### A2. Intrinsic self-correction without an outside signal often hurts.
- Evidence: GPT-3.5 CommonSenseQA 75.8 to 41.8; GPT-4 GSM8K 95.5 to 89.0 after two rounds (D05.02-K04). Same pattern 95.5 to 91.5 to 89.0 and 75.8 to 38.1 (D06.05-K21; same result). Self-critique without tools: CRITIC -0.03/+2.33 F1; Self-Refine math 64.1 to 64.1 (D05.02-K06). SC 85.3 at 6 responses vs debate 83.2 (A08.05-K20).
- Type: OL. Compute: not compute-matched except matched (responses) for A08.05-K20.
- Bearing on the schema: supports 4b and G2.

### A3. Code agreement and short-first stopping cut samples or tokens with little accuracy loss.
- Evidence: Adaptive-Consistency cut samples up to 7.9x with under 0.1 percent average drop; ESC 33.8 percent (MATH) to 84.2 percent (Coin Flip); DeepConf saved 52.8 percent of tokens at 0.95; 0.90 cost accuracy (C05.11-K28). Shortest beat longest by up to 34.5 points; short-1@k matched majority with up to 40% fewer thinking tokens (E12.06-K32; same Adaptive-Consistency result). Within one question shorter samples win by up to 34.5 points; wrong gpt-5 legal answers used 45% more tokens (E11.05-K23). Probe/DEER early-exit cuts tokens about 24 percent or CoT 19.1 to 80.1 percent but needs internals or a probe call (E06.04-K18).
- Type: OL, FM. Compute: matched (accuracy at lower samples/tokens) for C05.11-K28 and E12.06-K32; not compute-matched for E11.05-K23.
- Bearing on the schema: goes beyond G11/G12; supports a code stop.

### A4. Check quality drives revise gain; coverage needs a program verifier.
- Evidence: sound verifier 88% vs LLM critic 55% vs none 40% (Blocksworld GPT-4); VisualWebArena none 24.5%, GPT-4o value tree 37.0%, ground-truth 43.5% (E04.01-K27). Oracle labels: GPT-3.5 GSM8K 75.9 to 84.3, CSQA 75.8 to 89.7; CRITIC with tools +7.7 F1 QA, +7.0 math (D05.02-K05). MATH coverage 82.9 to 98.44% while model selection plateaus 40.50 to 41.41% (E13.01-K26). GPT-4 self-recognition 73.5% (E13.01-K24). ReAct 0% vs 56% CoT failures on HotpotQA (E09.04-K21).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports G2, G5, G8, S4/S8.

### A5. Extra search and deep trees help only with a foothold.
- Evidence: Mystery Blocksworld with VAL about 10% vs one-shot GPT-4o 28.3% (C12.07-K16). Weakest Cloud-OpsBench models used 14-16 steps (about 3x the 5-6 of strong models); GPT-3.5 AIOpsLab gained nothing beyond 5 steps; AR-Bench +7.7% rounds 5-10 vs +2.5% rounds 20-25 (E08.04-K14). MCTS success 1.00, 0.92, 0.50, 0.11, 0.05, 0.00 for L=2..12; RAP 1.00/0.88/0.42 for 2/4/6 steps (C05.04-K16). SAFARI 100% vs CDA 0-74% (C09.09-K06).
- Type: OL, FM, SIM. Compute: not compute-matched.
- Bearing on the schema: supports G12 and tree depth caps.

### A6. A code-held per-class strategy record cuts cost more than accuracy rises.
- Evidence: Select-then-Solve 53.1% vs best fixed 50.3% vs Direct 47.6%, recovering 26% of the oracle gap, about 7.0k vs 14.0k always-ReAct (A02.04-K30; same router A04.04-K24). LIMBO: up to 83% lower inference cost, 53% on average; MemCon +2.6 to +4.2 points with 10.9-24.1% lower token cost (A02.04-K36). Oracle headroom large (TruthQuest 82.9 vs 47.2) or small (ZebraLogic 37.7 vs 27.3) (A04.04-K06). Route to Reason 82.5 vs 80.0 at 1091 vs 2745 tokens (A04.04-K24).
- Type: FM, OL. Compute: cost compared (tokens); not a full equal-token accuracy match for every arm.
- Bearing on the schema: supports section 5 class record; SC28.

### A7. Generic prompt debiasing, ACH and awareness training do not reliably raise accuracy.
- Evidence: best anti-anchoring about 10 points (34.7% to 24.7% Anti-DP); none in Lou and Sun (E18.08-K14). Six ACH experiments: no accuracy benefit and some harm (E02.01-K09). Awareness does not guarantee debiasing; one game-based study cut a confirmation-biased choice by 29 percent (D05.07-K20, D05.07-K23). Evidence for each of 30 biases in at least some of 20 LLMs (A03.05-K19). Analogical training helped only statistical-principle biases (A03.05-K09). Content checklists help only when they contain the truth (0.49 to 0.75) (E01.07-K09).
- Type: OL, H. Compute: not compute-matched.
- Bearing on the schema: supports 4b.

### A8. Memory write gating and small retrieval beat store-everything; extracted libraries help later.
- Evidence: write-time gating 100 vs 13.3 percent synthetic and 98.1 vs 85.2 percent Wikipedia facts; learned gates cut cost 31.9 percent on HumanEval with +2.44 points (C02.09-K19). Retrieve 1 gave 49.7, 4 gave 44.4; big Tier-3 libraries cut ESR 35.6 to 27.8 (A10.03-K21). DreamCoder SyGuS 3.7% to 79.6%; AWM +12.0 points (23.5 to 35.5%) (B04.09-K11).
- Type: OL, FM, SIM. Compute: not compute-matched.
- Bearing on the schema: supports section 5; limits retrieval k.

### A9. Program owns the loop; format, leakage and scaffold choice move scores as much as method.
- Evidence: program owns the loop; model is a callable component (E13.01-K19). Format shifts up to 76 points LLaMA-2-13B; about 10 on average; GPT-3.5 up to 56 (E13.04-K09). Lost-in-the-middle strongest at or below half window fill (E18.05-K30). Leaks: at least 3.8 percent Halawi early-resolved; backtests 1.5% to 1.65% leaking search, 7.0% questions exposed (E03.08-K20, E03.08-K30). IterativeAgent lifted o3-mini-high 2.6 to 8.5 but cut Claude 21.0 to 16.1; CORE-Bench scaffold gap about 44 pp (D07.04-K13). CORE-Agent Easy 35.6% to 60%; IterativeAgent helped o1 13.2% to 24.4% but hurt Claude 3.5 Sonnet 21.0% to 16.1% (F03.09-K15).
- Type: TH, OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports section 1, G7, S1 layout hygiene.

### A10. Thin or off-part claims stay out of forced changes.
- Evidence: belief-bias cells 92/46/92/8 (A01.04-K26). Sleep raised hidden-rule discovery about 60% vs 23% or N1 83% vs wake 30% (A09.07-K10); 4b already rejects incubation-by-distraction. Word-bin forecasts always lose accuracy (888,328 forecasts) (E02.08-K08). Unhedged AI access 63.9% vs no AI 74.2% (E13.01-K07). ARC TTT 8B 18.3% to 47.1% Pass@2 needs weight updates (C11.09-K10). Training bonuses and UCT constants are not scaffold steps (B03.04-K21, C05.04-K20). Text vs symbolic and visual-matrix bottlenecks are input notes (A18.11-K11, A13.06-K04).
- Type: H, OL, FM. Compute: not compute-matched.
- Bearing on the schema: no forced change.

## (b) Conflicts

| # | Topic | Side A (ids) | Side B (ids) | More independent sources | Newer, larger or frontier-model side | Resolved as |
|---|---|---|---|---|---|---|
| 1 | AI assistance speed | Copilot cut completion time 55.8% on HTTP-server task (E13.01-K10) | AI made 16 experienced developers 19% slower on 246 real issues (E13.01-K10) | Same claim, two trials | METR 2025 newer, longer-context | open by task class (DEEP E13.01 §7, §9) |
| 2 | Solver over formalisation | Logic-LM +39.2; VERGE 87.9 vs CoT 70.4 on FOLIO (E11.04-K18, E11.04-K11) | ProntoQA CoT 98.79 > Logic-LM 83.20; PoT 98.2 > VERGE 93.0 (E11.04-K18) | A has more solver wins | Both 2024-26 | open; route by task (DEEP E11.04 §7 A5) |
| 3 | Scaffold helps or hurts | CORE-Agent Easy 35.6% to 60%; IterativeAgent helps o1 (F03.09-K15, D07.04-K13) | Same IterativeAgent cuts Claude 21.0 to 16.1; scaffold gap about 44 pp (D07.04-K13, F03.09-K15) | equal | Both recent | open per base model |
| 4 | Short cap vs relative length | Shorter within-question samples win by up to 34.5 points (E11.05-K23, E12.06-K32) | Hard items need longer; Wait lifted AIME24 50 to 57; Chain of Draft keeps accuracy at 7.6% tokens on strong models only (B02.07-K26) | A has more stop studies | Both frontier-relevant | relative length re-check and agreement stop; no fixed tiny budget for hard items |

## (c) Proposed changes

| # | Action | Target | Proposed wording | Claim ids | Strength | Evidence type | Compute | Equal-token test that must pass | SC row |
|---|---|---|---|---|---|---|---|---|---|
| general_other-C1 | CHANGE | section 1 and G9 | Keep one agent with staged modes as the default. Multi-agent, debate and role splits enter only if they beat the single agent at equal thinking tokens. | F02.01-K22, E14.03-K20, E01.05-K26, E18.08-K19, A08.05-K20 | A | FM, OL | matched (tokens) | Single staged agent vs debate vs ensemble vs plain sampling, equal thinking tokens; keep single unless a split wins. | - |
| general_other-C2 | CHANGE | 4b unstructured self-reflection | Intrinsic self-correction without an external check often hurts (GPT-4 GSM8K 95.5 to 89.0; GPT-3.5 CommonSenseQA 75.8 to 41.8 or 38.1). Self-critique without tools stays out. | D05.02-K04, D06.05-K21, D05.02-K06, A08.05-K20 | B | OL | matched (responses) for A08.05-K20; else not compute-matched | Self-review vs tool-grounded revise vs second independent sample, equal tokens; stay out unless self-review beats both. | - |
| general_other-C3 | ADD | G11 / S3 stop | Code may stop sampling when the same code-checked answer appears early, or when the first finished short chain matches a verifier. Thresholds that cost accuracy stay out. | C05.11-K28, E12.06-K32, E11.05-K23 | B | OL, FM | matched (accuracy at lower samples/tokens) | Agreement stop or short-1@k vs fixed-N majority vs plain, equal max tokens; keep if accuracy holds and tokens fall. | SC12 |
| general_other-C4 | CHANGE | G2 / S4 check trust | Prefer executable or rule checks over prompted LLM critics (88% vs 55% vs none 40% on Blocksworld). A same-family model judge is not an independent check. | E04.01-K27, D05.02-K05, E13.01-K26, E13.01-K24, E09.04-K21 | B | OL, FM | not compute-matched | Executable check vs LLM critic vs none at equal tokens; keep trust order only if executable wins on wrong-candidate rejection. | SC66 |
| general_other-C5 | CHANGE | section 5 class record | Keep a code-held per-class table of mode and operator success. An outside bandit or summary may route; the model does not vote strategies. Measure the repeat-corrected oracle gap first; skip small-gap classes. | A02.04-K30, A02.04-K36, A04.04-K24, A04.04-K06 | B | FM, OL | cost compared (tokens) | Record routing vs best fixed mode vs random, equal tokens, 3+ repeats; keep only if cost falls or accuracy rises on large-gap classes. | SC28 |
| general_other-C6 | NOT-TO-ADD | 4b | ACH matrices, generic reflect or ignore-hint debiasing prompts, and bias-awareness instructions as accuracy tools. | E02.01-K09, E18.08-K14, D05.07-K20, D05.07-K23, A03.05-K19, A03.05-K09 | B | H, OL | not compute-matched | Each vs tuned plain at equal tokens; stays out unless it wins on held-out items. | - |
| general_other-C7 | ADD | G7 | Count checking and verification tokens in the budget. State the task class with every scaffold claim. | E13.01-K18, E13.01-K10, D07.04-K13, F03.09-K15 | B | H, OL, FM | not compute-matched | Scaffold vs plain with check tokens included, on short-specified and long-context classes; keep only if net tokens still win. | - |
| general_other-C8 | ADD | section 5 memory write | Write long-term memory only for content that survived selection and is non-redundant; cap retrieval k. | C02.09-K19, A10.03-K21, B04.09-K11 | B | OL, FM, SIM | not compute-matched | Gated write plus small k vs store-all vs no memory, equal tokens; keep gating if accuracy holds and noise falls. | - |
| general_other-C9 | NOT-TO-ADD | 4b | Rich domain primers or incidence matrices that do not improve conflict generation when model strength and tools matter more. | C09.09-K09 | C | OL | not compute-matched | Rich primer vs bare task at equal tokens; stays out unless rich wins. | - |
| general_other-C10 | TEST-FIRST | G11 early exit | Hidden-state or answer-probe early-exit rules that need model internals or an extra probing call. | E06.04-K18 | C | FM | matched (accuracy at lower tokens) in claim | Probe-exit vs agreement stop vs fixed-N at equal tokens; keep only if tokens fall without accuracy loss. | - |

## (d) What stays as is

- Section 1 program/model split (E13.01-K19, F02.01-K22, E14.03-K20).
- G9 no debate; 4b debate and unstructured self-reflection (E01.05-K26, E18.08-K19, D05.02-K04, D06.05-K21).
- G2/G5 check-and-code-select (E04.01-K27, E13.01-K26, D05.02-K05).
- G12 foothold search and tree depth (C12.07-K16, E08.04-K14, C05.04-K16).
- 4b ACH and bias checklists (E02.01-K09, E18.08-K14, D05.07-K20).
- Section 5 lessons and planned subgoal library (B04.09-K11, A10.03-K21).
- G7 pay-for-itself including setup (E13.01-K18, D07.04-K13, F03.09-K15).

## Notes

- Claims in packet: 76. Claims cited in this file: 57.
- Subfield DEEP.md files opened: `E13_.../01_joint_cognitive_systems` §7 and §9; `E11_.../04_computational_coherence_models` §7.
- Many zz_untagged rows are human-only, training-only or bench-hygiene. A01.04-K26 lists independent_sources 1 but status established after primary-paper resolve. SCHEMA §8 still needs our equal-token runs. SC12, SC28, SC66 already track stop, class record and check trust.
