# Part general_S: unnumbered and new state proposals

Packet: `general_S.jsonl`. Claims read: 120 (120 established, 0 refuted). Fields covered: 42.
Current schema text for this part, in one or two sentences: The graph is fixed as S0 to S9 with modes (direct, checked, no-check, open); no extra numbered states exist. Live working memory, hypothesis ledgers, subgoal summaries and gather-before-verify steps are absent or only sketched.

## (a) What the evidence says

### A1. A code-owned written working state beats scratchpad CoT and raw history on tracking and multi-step work.
- Evidence: external symbolic memory CLUTRR 92.34 vs 83.83, AR-LSAT 70.00 vs 41.25 on GPT-4; VeriScore +2 to +6 (A06.09-K17). MAKER rewrite-every-step plus voting: 20-disk Hanoi (1,048,575 steps) zero errors after collapse near 7-8 disks (A13.03-K17). Writing hidden state partly fixes tracking failures (A08.08-K18). Scratchpad 8.8% to 20.1%; PAL 72.0 vs CoT 65.6; simulate-in-text +4.5 (F02.05-K16, A16.02-K02). Fine-tuned scratchpad 20% to 41.5% (A16.04-K19). Math Magic 0-26% without CoT vs 96.7% (o3-mini) with; rehearsal +18 (A13.05-K13). Written scratch helps mainly on symbolic or arithmetic steps (F02.08-K01).
- Type: FM, OL. Compute: not compute-matched.
- Bearing on the schema: goes beyond current text; no named live-state object across S2 to S6.

### A2. An explicit hypothesis ledger beats belief held only in the prompt.
- Evidence: BED-LLM GPT-4o Animals in-context 25 vs explicit 93 (prompt-only 45); GoS no causal graph 18.12, no state machine 12.32; Qwen2.5-72B ICL 46, Implicit Max 61, Split 87, BED-LLM 95 (C09.07-K11). Graph of States 39.86 vs 26.09; HypoAgent Jaccard 0.885 vs 0.718; LATS-RCA 91.3 vs ReAct 39.8 (C09.02-K10). Open-set success 16.5% to 67.4% (C09.07-K08). Golden chain True Detective GPT-4 0.38 to 0.83 (C09.02-K05). Pool-minus-final gaps 10.0 to 22.5 (C09.07-K14).
- Type: FM. Compute: not compute-matched.
- Bearing on the schema: supports a ledger for checked or diagnostic paths; distinct from ACH in 4b.

### A3. Closing a subgoal by replacing its trace with a summary chunk helps long-horizon agents.
- Evidence: HiAgent 21% to 42% with 35% less context; Context-Folding 0.420 vs 0.386 at 32K (0.567 vs 0.527 plain GRPO); SWE-Bench Verified 0.492 vs 0.488; MEM1 about 27% of peak tokens (10.4 vs 38.4 hundred) (E16.04-K19). AgentBoard summaries 21 to 42% (small N); masking 54.8 vs 53.8% (A16.07-K16). Cliffs: EB-Habitat Claude 96 to 58%; ENACT 73.33% at 3 steps to 0% at 9-10 (A16.07-K16).
- Type: FM, OL. Compute: Folding same 32K budget; HiAgent not equal-token vs best-of-N.
- Bearing on the schema: belongs at subgoal close, not as a new permanent state.

### A4. Route spend by difficulty and stop on code signals; verbal confidence is not a stop rule.
- Evidence: AdaptThink length -53% with +2.4 accuracy; Meta-R1 87.0 vs 84.0 at 31% fewer tokens (A04.04-K17). Router length 4,796 to 2,811 at 0.782 vs 0.796 MATH500 (D03.10-K18). DEER length -19% to -80%, accuracy +0.3 to +5.0; answer repetition converges at about 60% of steps; first solution correct in over 92% of easy-set cases (D05.02-K26). CAS up to 12.33x; CGES 16.0 to 6.7 calls; 90-94% confidence bin only 53.33% accurate (C03.09-K13). Verbalized AUROC 62.7% vs 5-sample consistency 92.7% (E11.02-K22). Confidence clusters 80-100%; failure AUROC 62.7% (E08.06-K27).
- Type: FM. Compute: some matched length or call cuts.
- Bearing on the schema: supports S0, G11, G12 and 4b; stop in code, not a new numbered state.

### A5. Sequential depth needs a long chain; wide search needs parallel samples; CoT is not always a gain.
- Evidence: serial-depth tasks favour one long chain; Mirtaheri also reports sequential cannot efficiently replace parallel on AIME2024 with s1-32B; Zeng finds parallel better coverage than sequential revision on AIME for R1-Distill-32b and QwQ, wrong-to-right under 10% (D03.10-K17). Without intermediate tokens transformers sit in AC0/TC0 (D06.05-K02). CoT helps weak models (davinci-003 5% to 28%) but blocking barely hurts ChatGPT-3.5/4 (A12.07-K10). CoT can lower accuracy (GPT-4o 87.5 to 64.4; faces 64.0 to 51.2) (A12.07-K22). Lateral: GPT-3.5 direct 72.5-75.0 vs Specified-Internal-CoT 60.0-62.5; GPT-4 95.0 vs 97.5 (A12.07-K20). Dual-process 84.7 vs Reflexion 45.3, not compute-matched (A12.07-K17).
- Type: FM, OL, TH. Compute: partly equal-token on AIME arms.
- Bearing on the schema: supports S0/S3 routing; against a global always-CoT state.

### A6. Order of facts is a representation act: chronological or proof order beats shuffled or source order.
- Evidence: human story vs witness order moves guilty % (78 vs 31; both witness 63; N=130; replicate N=414) (E11.01-K02). Test of Time: GPT-4 60.71 vs 65.36; Gemini 1.5 Pro 63.04 vs 75.00; Claude-3-Sonnet 45.71 vs 73.57; forward premise order beats others by up to 20-30 points for GPT-4-turbo and over 40 for weaker models (E11.01-K22). Format moves accuracy up to 76 points (LLaMA-2-13B), median 6.4 (GPT-3.5) (A15.09-K31). Middle context used worst at moderate fill (A08.08-K15, A06.02-K15, A08.09-K18).
- Type: H, FM, OL. Compute: LLM order arms at equal tokens.
- Bearing on the schema: strengthens S1/S2 ordering, not a new state.

### A7. Early frame commitment and under-gathering need forced reopen or gather checks.
- Evidence: multi-turn loss averages 39%; recaps recover only 15-20% (Opus 4.6 7 of 8, Qwen3 Next 1 of 14) (E10.01-K14). Active evidence seeking -12.75 points; VivaBench 0.35 vs 0.69 (E01.07-K19). Cluster workspace 34.4% to 75.9-84.2% (E10.05-K08). Route by stuck focus, not task label (A02.06-K03, A02.06-K12). Impasse from over-narrow constraints (C04.09-K06).
- Type: FM, H. Compute: not compute-matched; gather-check fix untested.
- Bearing on the schema: gather-or-restate before final verify is TEST-FIRST.

### A8. With a verifier, many cheap samples beat one strong sample; model self-scores are near chance.
- Evidence: DeepSeek-Coder-V2 SWE-bench Lite 15.9% at 1 to 56% at 250 vs SOTA 43%; tests plus scorer reach 51% on Verified (C01.03-K03). Island search TravelPlanner 95.6% vs Best-of-N 55.6% and sequential 82.8% (C04.06-K11). Idea quality 43-53% vs 50% (E14.06-K08). Structure can raise distinct ideas about 4x (225 vs 56.5); iterative refinement collapses topics (E14.06-K07). Novelty is a weak value filter (E14.06-K18).
- Type: FM. Compute: island vs BoN at equal conversations in one ablation.
- Bearing on the schema: supports S3 many draws and G8; no new select state beyond S7.

### A9. Models find their own errors poorly; locate-then-fix and code checks matter.
- Evidence: GPT-4 finds first error in 52.87% of 2186 traces; given location, backtracking fixes 23.53% and breaks 11.11%; 64.5% blind spot to own errors (C08.10-K12). Belief-state text raises ToM probes (60.0 to 80.1; 64.3 to 69.4) (E13.03-K15). SimpleToM state over 95%, behaviour much lower; reminder lifts behaviour to 82.8-96.9 (A14.05-K11, A18.06-K12). PDDL drafts need validators (E08.06-K21). Pool all failing observations: 1140/1140 vs 177-185 (E08.06-K04).
- Type: FM, OL. Compute: not compute-matched.
- Bearing on the schema: supports G2 and S5; optional partner-belief slot only.

### A10. Structured information pooling beats free multi-agent chat.
- Evidence: distributed groups 30.1% vs full-information single agent 80.7%; structured protocol 0.037 to 0.800; 8B split evidence 0.182 vs 0.925 (A17.09-K11, F02.11-K11). Two-case comparison 48% vs 19% (C10.03-K04). Summarised history beats raw history (EVOLvE Pro 60.0 vs 45.5) (A18.08-K06).
- Type: FM, H. Compute: not compute-matched.
- Bearing on the schema: code must pool facts; do not add debate (G9).

### A11. Hypothesis refinement loops and ACH-style matrices do not reliably beat plain induction.
- Evidence: SIRBench-V1 Gemini-2.5-Flash 39.06 vs 43.81 implicit; GPT-4.1 33.25 vs 32.41; Claude-3.5-Haiku 31.63 vs 31.53 (D02.07-K28). ACH: N=50 no accuracy gain; N=191 no guilt-rating difference; experts N=159 F(1,153)=1.79, p=.183 (E02.03-K09). Forecasting strategy prompts fail; gains from search and sampling; no equal-token comparison (E02.09-K23, E02.09-K14). Resampling cures under 20% of strong violations (D02.02-K12).
- Type: FM, H. Compute: not compute-matched.
- Bearing on the schema: supports 4b; refinement is not a new state by default.

### A12. Many packet claims have weak or no bearing on new states.
- Evidence: Mecattaf n=12 (A18.01-K26); EVSI plateau (C12.02-K05); discovery benchmarks (C04.10-K13, D07.08-K13); FBS/co-evolution surveys (E05.10-K01, E05.10-K16); APA Delphi (D05.01-K02); muddy children (D03.05-K05); SWOT caps (E17.07-K23); AUT/DAT scoring (A09.08-K01, A09.08-K11); practical-inquiry kappas (D05.02-K17); stress-test history (E17.02-K09); legal annotation F1 .51-.57 (E11.05-K18); burden-of-proof theory (E11.06-K02).
- Type: mixed H, TH, OL. Compute: n/a.
- Bearing on the schema: do not force a new state.

## (b) Conflicts

| # | Topic | Side A (ids) | Side B (ids) | More independent sources | Newer, larger or frontier-model side | Resolved as |
|---|---|---|---|---|---|---|
| 1 | Sequential vs parallel spend | Serial-depth and some AIME favour one long chain (D03.10-K17 Mirtaheri; D06.05-K02) | Parallel better AIME coverage than sequential revision; wrong-to-right under 10% (D03.10-K17 Zeng) | Same claim lists both; 3 sources | Both FM 2025-2026; keep task-shape split | Route by task depth in S0/S3 |
| 2 | Hypothesis ledger vs refinement/ACH | Explicit ledger and graph-of-states large gains (C09.07-K11, C09.02-K10) | ACH null (E02.03-K09); 2025 refinement not above plain induction (D02.07-K28); 4b bans ACH | Ledger has strong LLM deltas | Prefer FM ledger; prefer nulls against ACH | Ledger as code object; ACH and free refinement out |
| 3 | Confidence stop vs agreement stop | Token/RL confidence gates save calls (C03.09-K13, D05.02-K26) | Verbal confidence weak (90-94% bin 53.33%; AUROC 62.7%) (C03.09-K13, E08.06-K27, E11.02-K22) | Both multi-source | Prefer agreement and answer-repetition | Stop on agreement or repeated answers; not verbal confidence |
| 4 | More structure vs light scaffold | Ledger, plan-then-act, workspace help (C09.07-K11, A16.08-K21, E10.05-K08) | Adaptive investigation beats rigid pipelines (E08.02-K18); forecasting scaffolds fail (E02.09-K14) | Structure has more task-specific sources | Structure only with a check or ledger | Structure for checked/long-horizon; keep light direct mode |

## (c) Proposed changes

| # | Action | Target | Proposed wording | Claim ids | Strength | Evidence type | Compute | Equal-token test that must pass | SC row |
|---|---|---|---|---|---|---|---|---|---|
| general_S-C1 | ADD | new element: live working-state object across S2-S6 | Code holds a short named working-state block (about 3 to 5 units). The model rewrites it each step; code removes stale values. Prefer this over raw history or free scratchpad on tracking and multi-step items. Mark [S]. | A06.09-K17, A13.03-K17, A08.08-K18, F02.05-K16, A16.02-K02, A16.04-K19, A13.05-K13, F02.08-K01 | B | FM, OL | not compute-matched | Rewrite vs raw history vs scratchpad vs best-of-N at equal tokens on tracking and depth tasks; keep if rewrite wins on depth and does not lose on short facts. | - |
| general_S-C2 | ADD | new element: hypothesis ledger (checked or diagnostic mode) | For checked diagnostic items, code keeps a live hypothesis set with support and refute marks and an other/none slot. Not a full ACH matrix. Mark [S]. | C09.07-K11, C09.02-K10, C09.07-K08, C09.02-K05, C09.07-K14 | B | FM | not compute-matched | Ledger plus code filter vs free-text vs plain vs best-of-N at equal tokens on diagnosis; keep if ledger wins. | SC23 |
| general_S-C3 | ADD | S6 subgoal return / section 5 | When a subgoal closes, replace its full trace with a short summary chunk; keep the raw trace retrievable. Mark [S]. | E16.04-K19, A16.07-K16 | B | FM, OL | matched (calls) on Folding 32K; HiAgent not | Close-summary vs full history vs summarise-when-full vs best-of-N at equal tokens; keep if close-summary beats full history. | - |
| general_S-C4 | CHANGE | S1 / S2 | Before generate, present multi-fact items in causal-chronological or proof order, not shuffled or source-by-source order. | E11.01-K22, E11.01-K02, A15.09-K31 | B | FM, H, OL | matched (tokens) for LLM order arms | Ordered vs shuffled vs source order vs best-of-N at equal tokens; keep if ordered wins without hurting single-fact items. | - |
| general_S-C5 | CHANGE | S0 / S3 | Route serial-depth classes to one longer chain; route wide-search classes to several short parallel attempts. Skip forced CoT where direct wins. | D03.10-K17, D03.10-K18, D06.05-K02, A12.07-K10, A12.07-K22, A12.07-K20, A04.04-K17 | B | FM, OL, TH | matched (tokens) on some AIME and router arms | N short chains vs one long chain vs routed mix at equal tokens; keep if routed mix matches or beats the best fixed arm. | - |
| general_S-C6 | ADD | S4 / S7 stop rule | Stop resampling when code sees k identical trial answers or sample agreement above a class threshold. Do not stop on verbalised confidence alone. | D05.02-K26, C03.09-K13, E11.02-K22, E08.06-K27 | B | FM | matched (calls) in CGES/CAS family | Agreement or k-identical stop vs fixed-n vs verbal-confidence vs best-of-N at equal tokens; keep if code stop near fixed-n accuracy. | - |
| general_S-C7 | CHANGE | S3 / S5 (frame reopen) | On staged or multi-turn input, force a restate-all-facts pass or a fresh context after a failed check. | E10.01-K14 | C | FM | not compute-matched | Restate-all-facts vs fresh-context vs continued chain vs best-of-N at equal tokens; keep if recovery rises. | SC27 |
| general_S-C8 | TEST-FIRST | new step before S8 on interactive items | Forced what-is-still-missing check before final answer when evidence must be sought. Mark [S] until equal-token win. | E01.07-K19 | C | FM | not compute-matched | Missing-check vs no check vs more free rounds at equal tokens; adopt only if utilisation and accuracy rise. | - |
| general_S-C9 | NOT-TO-ADD | 4b | Full ACH matrix, unguided hypothesis-refinement loops, and forecasting strategy prompt packs as new states. | E02.03-K09, D02.07-K28, E02.09-K14, E02.09-K23 | B | H, FM | not compute-matched | Matrix or refinement or strategy pack vs plain vs best-of-N at equal tokens; keep NOT-TO-ADD unless an arm wins. | - |
| general_S-C10 | NOT-TO-ADD | 4b | Verbalised confidence alone as the stop or escalate signal for a new checkpoint state. | C03.09-K13, E08.06-K27, E11.02-K22, A04.03-K06 | B | FM, H | not compute-matched | Verbal confidence vs agreement vs class pass rate at equal tokens; keep NOT-TO-ADD unless verbal confidence wins. | - |
| general_S-C11 | TEST-FIRST | open-mode phases | Named diverge then converge phases as optional open-mode controls, not new permanent graph states. | E05.05-K06, A09.02-K13, E14.06-K07 | C | H, FM | not compute-matched | Alternate diverge/converge vs one long generate then evaluate vs best-of-N at equal tokens; adopt only if both diversity and quality rise. | - |
| general_S-C12 | TEST-FIRST | optional partner-belief slot | When the task names another party, code inserts a what-X-knows line before the action step. | E13.03-K15, A14.05-K11, A18.06-K12 | B | FM | not compute-matched | Belief slot on vs off at equal tokens on ToM probes; adopt only if behaviour accuracy rises. | - |

## (d) What stays as is

- Fixed S0 to S9 graph; no renumbering (A12.07-K17 not compute-matched; E08.02-K18 favours light structure).
- G1, G2, G4, G8, G9, G11, G12 as written (A04.04-K17, D05.02-K26, A17.09-K11, E14.06-K08, C08.10-K12).
- S3 fresh context and many draws then code select (C01.03-K03, C04.06-K11, E14.06-K07).
- S5 at most 2 rounds with failing output located by code (C08.10-K12).
- S6 impasse from code signals (A02.06-K03, A02.06-K12).
- S7 code select; novelty and self-rank are weak filters (E14.06-K08, E14.06-K18).
- Section 4b ACH and verbal confidence stop remain out (E02.03-K09, E02.09-K14, C03.09-K13).
- Section 5 lessons and planned subgoal library stay; C3 only adds close-summary mechanics (E16.04-K19).

## Notes

- Claims in packet: 120. Claims cited in this file: 79.
- Subfield DEEP.md files opened: C09/07_diagnosability, A06/09_working_memory, D03/10_computability_and_complexity, E16/04_computational_chunk_models, E01/07_reflective_reasoning_and_second_look, E11/01_story_model_of_juror_decisions (section 7 or 9 only).
- SCHEMA_CANDIDATES: E10.01-K14 to SC27; C09 ledger theme to SC23. A06.09-K17, E16.04-K19, E11.01-K22, D05.02-K26, A04.04-K17 have no exact SC rows.
- Almost no claim is a full equal-token scaffold vs best-of-N on ARC-like suites. Same-result merges: A17.09-K11/F02.11-K11; A14.05-K11/A18.06-K12; A16.02-K02/F02.05-K16.
- No new permanent S10+ node; additions are cross-cutting objects plus stops or reopen rules.
