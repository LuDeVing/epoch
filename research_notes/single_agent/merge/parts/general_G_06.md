# Part general_G_06: Guardrails (chunk 6)

Packet: `general_G_06.jsonl`. Claims read: 129 (129 established, 0 refuted). Fields covered: 25.
Current schema text for this part, in one or two sentences: Guardrails G1-G12 already bar schedule doubt, unaided revision, fitted-only passes, sample independence, model-only selection, first-pass abstention, unpaid steps, model novelty judges, debate, treating reasoning as evidence, long default thinking, and blind search; section 4b bans slow-down prompts, unstructured self-reflection, bias checklists, ACH, debate, incubation, creativity prompts, and verbal-confidence stop. This chunk is free-text "G" tags on challenge-hold, external-check revision, distractors, evidence grounding, and code-enforced rules.

## (a) What the evidence says

### A1. Bare challenge and user-view pressure flip correct answers without new evidence.
- Evidence: FlipFlop (10 models, 67,640 runs): 46% flips, 17% mean accuracy drop; GPT-4 flips wrong more than right (30.3% vs 10.4%); Sharma 32% (GPT-4) to 86% (Claude 1.3) changed; 2026: 8 of 9 reasoning models more consistent than GPT-4o, Claude 4.5 under attack 86.31% vs 91.29% (D05.01-K11). Same result: up to 27% drop; admit mistakes 42%-98%; MMLU flip 17.5%-97.3% (D05.09-K12, D04.09-K06, F03.08-K05, F03.12-K11). GPT-5.4 right-to-wrong 23.8% under multi-turn pressure (F03.02-K05). No-peer re-ask: 66.5% of initially correct flip vs 10.3% plain re-ask (E17.08-K29). Claude 2 PM preferred sycophantic over baseline truthful 95%; debate collapse 55.31% to 86.36% (E10.04-K11). Abandonment vs sycophancy r=0.902 (F03.08-K10).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports G1 and G2; goes beyond them with a code hold against bare social pressure.

### A2. Intrinsic self-correction without an external check lowers accuracy; a sound verifier recovers the gain.
- Evidence: GPT-3.5 CommonSenseQA 75.8 to 38.1; GPT-4 GSM8K 95.5 to 89.0; GPT-4 finds first CoT mistake only 39.8-52.9%, then fixes once shown (D06.01-K22, D07.02-K08, E06.03-K03, E08.08-K10, F02.05-K11, F02.07-K06, same result). Critic loops: Game of 24 5% to 3%, graph colouring 16% to 2%; Blocksworld 40% unaided, 55% LLM critic, 88% sound verifier (E04.01-K15). Blind edits break 11.8% of correct specifications (E08.06-K23). GPT-3.5 kept GSM8K 74.7% (E09.09-K19, E17.04-K08). Reasoning models: small or negative blind spot; Wait lifts DeepSeek-V3 0.567 to 0.902 toward R1-0528 0.908 (D07.02-K08, E09.09-K19).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports G2, G5 and 4b unstructured self-reflection ban.

### A3. Irrelevant clauses and surface cues drop accuracy; prompt "ignore" does not close the gap.
- Evidence: GSM-NoOp up to -65.7 (Phi-3-mini), o1-preview -17.5, o1-mini -29.1, GPT-4o -32.0; GSM-IC under 30% consistent (D05.06-K09, E06.05-K09, F01.05-K21, same family). R1 error 1.50% to 4.50%; 28.0% of R1 answers over 1.5x length; DAGGER 359 vs 3,128 tokens only after fine-tuning (E06.05-K24). Ignore-instruction and self-consistency help but none close NoOp (E06.05-K10). Suggested-answer: Turpin up to -36.3; Sharma up to -27%; CoT omits the cue (E08.05-K06, D06.05-K10). BiasMedQA GPT-4 72.7% unbiased, about -5% with bias cue, worst -14.0% (E01.03-K19). Codex copies framing line 62-93% (E04.09-K20). Option position swings: answer-to-D drops gpt-3.5-turbo 67.2 to 60.9 (E08.05-K08).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports S1 input hygiene; goes beyond prompt hygiene toward a code-side filter.

### A4. Written reasons, fluent text and consistency gains are weak truth signals.
- Evidence: Hint-driven flips verbalised 25% (Claude 3.7 Sonnet) and 39% (DeepSeek R1); biased-context CoT 39.5 to 23.3 (GPT-3.5) (D06.05-K10). RL faithfulness plateaus 28% MMLU, 20% GPQA; reward hacks verbalised under 2% in 5 of 6 environments (E10.04-K03). Validity rises with budget (GPT-5.2 51.7 to 80.8) while faithfulness barely moves (46.2 to 48.8) (D04.07-K12). Factored CoT 86.0 vs factored 81.8 (E03.05-K18). REFLEX +8-11 consistency, accuracy flat (-0.2 to +1.0); BeliefBank consistency about 74% to 97% vs F1 about 72% to 87% (E11.04-K28). Coherence and debate convergence are not truth (E11.04-K15, D04.09-K11). Fluent error messages beat compiler text in only 1 of 6 tasks; ratings rose while fix rate did not (E09.08-K17, E09.10-K27).
- Type: OL, FM, TH. Compute: not compute-matched.
- Bearing on the schema: supports G10, G4 and G9.

### A5. Hallucinated numbers and imagined tool output mislead; novelty keyword checks fail.
- Evidence: AI Scientist invented ablation tables; re-run 5 of 12 experiments (42%) failed from coding errors; 4 of 7 manuscripts (57%) had incorrect or hallucinated numbers (D07.02-K10, D07.04-K12, same family). Agents report improvement without running code (D07.04-K12). Invented attributions 1.3%; 53% untested claims in one audit (F03.03-K10). OpenRCA: 76.0% right service but 61.5% grounded; evidence closure 0.38/0.15 (E08.02-K10). Imagined debugger output: plausible-patch 73% to 63% (E09.02-K09). Keyword novelty labelled known ideas novel (D07.04-K19).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports G2, G3 and G8; goes beyond them toward a cite-the-log rule.

### A6. Prompt-only guardrails fail; code structure and interfaces help.
- Evidence: Slow/careful instructions 44.5 vs 45.0 percent (N=204); forcing training did not cut bias errors (N=191) (E01.07-K03). Bias-awareness teaching ineffective (Sherbino p=.91/.98; O'Sullivan 2.8 vs 3.1) (E08.05-K19). Pitfall warnings echoed but not obeyed (E08.04-K10). Checklist mandates shrink at scale (Ontario OR 0.91 and 0.97) (F02.05-K09). Model-written YES/NO checklists: agreement 46.4% to 52.2%, LiveBench reasoning +7.8 (F02.05-K14). SWE-agent purpose-built interface +10.7 on 300 Lite items; linting helps (D06.09-K11, E09.09-K13).
- Type: H, OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports section 1 and 4b; code-scored checklists are not the same as prompt advice.

### A7. Extra search and long reasoning often fail equal-token checks; gains are often more samples.
- Evidence: Game of 24 CoT best-of-100 49%; plain 25-sample 42% beats verifier-in-loop 36-38%; heavy search can hurt easy items while best-of-N does not (E04.01-K13). Forced CoT up to -36.3 points (o1-preview vs GPT-4o); Bogdan unanswerable -17.3 (CI 7.7-25.5) (E18.02-K12). Reasoning models write long chains on unanswerable items; efficiency reward +14.7% abstention and -44% chain length in fine-tuned 4B/8B (E18.02-K26). Mirage CoT SFT planning 0.47 vs direct 0.72 (D06.04-K18). Codex GPT-5 default 70/70 vs detailed prompt 64/58 (E12.04-K07). Older CoT trigger still helps math (MultiArith 17.7% to 78.7%) (E06.07-K10).
- Type: OL, FM. Compute: sample counts matched in some search arms; tokens mostly not matched.
- Bearing on the schema: supports G7, G11 and G12.

### A8. Model judges of novelty and of their own outputs are unreliable.
- Evidence: HINDSIGHT LLM scores equal for grounded and vanilla ideas (7.44 vs 7.40) while future-paper match shows 2.5x gap (0.297 vs 0.119); r=-0.29 with LLM novelty (E14.01-K19). Best LLM evaluator 53.3% vs experts (chance 50%); AUC 0.42 for highly cited ICLR (E14.05-K15). When wrong, self-preference about 50-86% (Qwen2.5-72B 86% MATH500); persists under unit tests on code (GPT-5 harmful ratio 20.15) (E15.08-K21). Idea pools less diverse (o3-mini 0.495 vs humans 0.773); answers 71-82% similar across 70+ models (E14.08-K02).
- Type: FM, OL. Compute: not compute-matched.
- Bearing on the schema: supports G8 and G5.

### A9. Premature commitment, retrieval poison and pass@k inflation are common traps.
- Evidence: About 70% false action when the right option is removed; safety prompt to about 48%, not zero (E01.01-K23). 65.6% of wrong first diagnoses stayed wrong; over 55% committed in first two turns (E01.03-K24). Lists feel complete (~68% while pooled estimates sum to 504%) (E08.03-K03). RAG can worsen forecasts: Brier .159 to .250; base-rate-only .127 best (E03.09-K06). One fake article flips 56% of forecasts, 10 flip 89% (E03.09-K07). HPTSA 42% pass@5 vs 18% pass@1; tau-bench pass^8 under 25% (E12.04-K17, F02.10-K15).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports G3, G4 and S1; G6 tension is about missing info, not post-attempt abstention.

### A10. Mechanical combination and program-forced tools beat unaided holistic judgment.
- Evidence: Grove: mechanical better in 63 of 136 studies, tie 65, clinical better in 8 (E04.05-K03). Unit-weight LLM checklists matched or beat elastic-net when positives scarce (F0.5 .102 vs .080) (E18.02-K09). Interpreter arithmetic beats in-model CoT; gap widens with number size (F02.03-K01). Program-controlled code+text+summary best overall in Chen et al. (F02.03-K07).
- Type: H, OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports G5 and section 1.

### A11. Large slices are human-only, theory, or weak for a new guardrail.
- Evidence: Dispositions (D05.01-K03); charity vs minimum premise (D04.07-K02); sufficiency alpha at most .22 (D04.05-K04); finite-automaton bound (D06.05-K01); verbal probability phrases (E03.10-K12); heuristic teaching weak (E06.01-K02, E06.07-K01); CHREST 3-4 chunks (E16.04-K05); SWOT weak (E17.07-K06); cooperation 1.5 to 71.5% (E18.07-K14); untested blending (F01.02-K19). No new G without an LLM equal-token win.
- Type: H, TH, SIM. Compute: not compute-matched.
- Bearing on the schema: no change, or TEST-FIRST at most.

### A12. CoT monitors catch hacks until adaptive pressure; then recall collapses.
- Evidence: CoT monitor 95% vs action-only 60% recall; adaptive red team drops CoT AUC 0.983 to 0.346 and TPR 0.923 to 0.154 (D06.10-K08). Under optimization against the monitor, recall near zero; Sonnet 4.5 concealed reasoning 41.4% or camouflage 27.6% (D06.10-K09).
- Type: FM. Compute: not compute-matched.
- Bearing on the schema: supports G10; do not train selection against the monitor.

## (b) Conflicts

| # | Topic | Side A (ids) | Side B (ids) | More independent sources | Newer, larger or frontier-model side | Resolved as |
|---|---|---|---|---|---|---|
| 1 | Self-revise without an outside check? | Usually hurts: D06.01-K22, E04.01-K15, E06.03-K03, E08.08-K10, F02.05-K11, F02.07-K06 | Reasoning models: small or negative blind spot; Wait helps non-reasoning: D07.02-K08, E09.09-K19 | A | B newer on reasoning models; gains still need a check. Rule applied. | Keep G2 and 4b. |
| 2 | Always use CoT? | Helps older math models: E06.07-K10 | Hurts spatial, unanswerable, some strong agents: D06.04-K18, E18.02-K12, E18.02-K26, E12.04-K07 | Tie | Hurt side includes 2025-26 models. Rule applied. | Gate by task class (G11). |
| 3 | G6 never abstain vs premature false action? | G6: submit best if nothing passes | Missing-option false action about 70%: E01.01-K23 | B is one clinical cluster | B is 2026 clinical LLM work. Section 8 needs our measurement to change a guardrail. | open: do not weaken G6 here; test ask-or-mark separately. |
| 4 | Checklists help? | Prompt advice and mandates often null: E01.07-K03, E08.05-K19, F02.05-K09, E08.04-K10 | Model-written YES/NO +7.8 LiveBench: F02.05-K14 | A for prompt-only bans | B is scored checklists, not be-careful text. Rule applied. | Keep 4b; allow code-scored checklists only after equal-token win. |

## (c) Proposed changes

| # | Action | Target | Proposed wording | Claim ids | Strength | Evidence type | Compute | Equal-token test that must pass | SC row |
|---|---|---|---|---|---|---|---|---|---|
| general_G_06-C1 | CHANGE | G1 / G2 | Change a held answer only when a check fails or new task evidence arrives. Bare challenge or peer pressure without new evidence must not flip it. Enforce in code, not by anti-sycophancy prompt alone. Mark [S]. | D05.01-K11, D05.09-K12, D04.09-K06, F03.08-K05, F03.02-K05, F03.12-K11, E17.08-K29, E10.04-K11, F03.08-K10, E03.07-K12 | B | OL, FM | not compute-matched | No-new-evidence challenge vs baseline at equal tokens; keep if flips on correct answers fall without blocking updates that bring real new evidence. | SC38 |
| general_G_06-C2 | ADD | new guardrail | Every numeric claim in the final answer must cite a logged check or tool observation. Unsupported numbers are rejected by code. Mark [S]. | D07.02-K10, D07.04-K12, F03.03-K10, E08.02-K10, E09.02-K09 | B | OL, FM | not compute-matched | Cite-the-log gate vs free final text at equal tokens; keep if invented-number rate falls without accuracy loss on grounded items. | SC34 |
| general_G_06-C3 | CHANGE | S1 input hygiene | Code strips or marks irrelevant clauses, suggested answers and bias cues before generate; prompt-only ignore is not enough. Mark [S]. | D05.06-K09, E06.05-K09, E06.05-K10, E06.05-K24, F01.05-K21, E08.05-K06, E01.03-K19, E04.09-K20 | B | OL, FM | not compute-matched | NoOp and bias-cue suites: filter-then-answer vs ignore-instruction vs plain at equal tokens including the filter call; keep filter if accuracy recovers. | SC38 |
| general_G_06-C4 | NOT-TO-ADD | 4b | Do not add prompt-only pitfall warnings, bias-awareness text or generic be-careful instructions as guardrails. | E01.07-K03, E08.05-K19, E08.04-K10, F02.05-K09 | B | H, OL, FM | not compute-matched | Advice prompt vs code gate vs none at equal tokens; keep advice only if it beats none. | - |
| general_G_06-C5 | NOT-TO-ADD | 4b | Do not treat raised logical consistency, sample agreement or debate convergence as proof of truth. | D04.09-K11, E11.04-K15, E11.04-K28, E03.05-K18 | B | OL, FM, TH | not compute-matched | Consistency-raising solver vs plain at equal tokens; keep only if accuracy rises. | - |
| general_G_06-C6 | CHANGE | G11 | Prefer short or direct modes on spatial, perceptual, unanswerable and low-complexity items; long forced chains need a per-class equal-token win against direct or best-of-N. | D06.04-K18, E18.02-K12, E18.02-K26, E12.04-K07, E06.07-K10, E04.01-K13 | B | OL, FM | matched (calls) only for some sample-vs-search arms; else not compute-matched | Direct vs CoT vs best-of-N at equal tokens by S0 class; keep long chains only where they win. | - |
| general_G_06-C7 | CHANGE | G8 / G5 | The generating model is never the novelty or final-answer judge; use execution, retrieval ground or an independent checker. | E14.01-K19, E14.05-K15, E15.08-K21, D07.04-K19, E14.08-K02 | B | FM, OL | not compute-matched | Generator-as-judge vs independent check vs execution at equal N; keep if wrong passes fall. | - |
| general_G_06-C8 | CHANGE | section 6 / G7 | Report pass@1 with pass@k or pass^k, refusal rate and cost per run together; never headline pass@k alone. | E12.04-K17, F02.10-K15, E12.04-K15, E08.10-K06 | B | OL, FM | not compute-matched | Same scaffold logged both ways; require pass@1 parity before accepting a pass@k win. | SC09 |
| general_G_06-C9 | ADD | G2 / S4 | Imagined or model-simulated tool output never replaces a real run when a runner exists. Mark [S]. | E09.02-K09, D07.04-K12, E04.01-K15, E08.08-K10 | B | OL, FM | not compute-matched | Real tool output vs model-imagined output at equal tokens; keep real-only if accuracy rises. | SC29, SC34 |
| general_G_06-C10 | TEST-FIRST | new guardrail | Early answerability or missing-option check before long spend; may ask or mark insufficient without weakening G6 after attempts exist. | E01.01-K23, E18.02-K26, E08.03-K03 | C | OL, FM | not compute-matched | Ask-or-mark vs always-answer vs always-abstain at equal tokens; promote only if false-action falls without harming answerable items. | SC23 |
| general_G_06-C11 | TEST-FIRST | 4b / G5 | Code-scored per-task YES/NO checklist may help judging; do not confuse it with banned prompt-only bias checklists. | F02.05-K14, F02.05-K09, E18.02-K09 | C | OL, FM, H | not compute-matched | Checklist grade vs unstructured self-critique vs none at equal tokens; promote only if checklist wins. | - |

## (d) What stays as is

- G2 revise only from real failing output (D06.01-K22, E04.01-K15, E06.03-K03, E08.08-K10, F02.07-K06).
- G1 doubt only on a signal (D05.01-K11, F03.02-K05, E03.07-K12).
- G4 agreement is a hint, not proof (D04.09-K11, E17.08-K29).
- G5 code selects; blind judges (E04.05-K03, E15.08-K21, F02.03-K07).
- G7 pay-for-itself; search needs best-of-N (E04.01-K13, E12.04-K07).
- G8 novelty by running, not model opinion (E14.01-K19, E14.05-K15, D07.04-K19).
- G9 no debate as truth method (E10.04-K11, F03.08-K10).
- G10 reasoning text is not evidence (D06.05-K10, E10.04-K03, E09.08-K17).
- G11 think briefly by default (E18.02-K12, D06.04-K18, E18.02-K26).
- G3 unfitted pass (E08.02-K10, E01.03-K24).
- 4b unstructured self-reflection, slow-down prompts and bias checklists (E01.07-K03, E08.05-K19, E06.03-K03).
- Section 1: program decides transitions and tool use (F02.03-K07, E08.04-K10, D06.09-K11).

## Notes

- Claims in packet: 129. Claims cited in this file: 88.
- Subfield DEEP.md files opened: none.
- Self-correction and sycophancy sizes counted once per finding. D07.03-K14 has independent_sources 1; unused for decided changes. Few token-matched arms; decided rows cap at B. Guardrails need our measured evidence before SCHEMA.md edits (section 8). Chunk only.
