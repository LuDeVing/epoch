# Part general_G_01: Guardrails (budget stop and calibration)

Packet: `general_G_01.jsonl`. Claims read: 132 (132 established, 0 refuted). Fields covered: 47.
Current schema text for this part, in one or two sentences: G1-G12 already ban schedule-driven doubt, unaided self-revision, treating agreement or reasoning as proof, debate, long-chain reward, and uniform spend; 4b bans verbal-confidence stops and unstructured self-reflection. This chunk sharpens G5, G7, G10, G11, G12 and 4b with measured stop/budget and calibration limits.

## (a) What the evidence says

### A1. Cheap-first routing and adaptive stop cut tokens at equal or higher accuracy; savings are large on easy items and shrink on hard ones.
- Evidence: Adaptive-Solver 46-85% cost cut; routers over 60% fewer tokens (A02.04-K11). Difficulty-aware methods cut length about 30-63% (AdaptThink 53% average, up to 63.5%); DEER 19.1-80.1% shorter with accuracy +0.3 to +5.0% (A13.10-K21). Vote-stability cuts samples roughly 2x to 5x vs 40-sample SC with about 0.1-1 point change; Adaptive-Consistency 3.3x on math (73.2 vs 73.1), up to 7.9x; ESC 34-84% of samples (C01.08-K01, C12.04-K07, C12.10-K07). About 4x less compute than fixed best-of-N in some settings (C12.10-K09, E17.04-K22). Easy: GSM8K -80%; hard: MATH -33.8% GPT-4 (C01.08-K02). Against 16 samples ESC saves 44.6%/15.4%/4.4% (GSM8K/MATH500/Omni-Math); ASC can cost 74% more when the prompt is re-sent (C01.08-K19). At equal average sample cost, adaptive is about +3 points on GSM8K at 10 samples (C12.04-K08). Weak models save little (Vicuna-13B 1.9x vs GPT-3.5 4.4x; Llama-2-7b uses 62.5 of 64 on MATH) (C12.04-K09).
- Type: OL, FM. Compute: C12.04-K08 matched average samples; many arms savings-at-accuracy; headlines often vs 40 samples, not equal tokens.
- Bearing on the schema: supports G12/G7; adds code stop-on-agreement as a spend rule (hint under G4).

### A2. Longer chains within one question are a failure signal; shortest often wins; do not reward length.
- Evidence: shortest beats longest by up to 34.5 points on 4 open reasoning models (A08.07-K22). Non-monotonic length 82.2 to 87.3 to 70.3%; parallel beats sequential extension by up to 20% (A09.07-K16). Wrong MATH answers average above 6,000 tokens vs under 3,000 when right; shortest of 10 already correct for over 60% of questions (C01.08-K08, C07.06-K20). Wrong runs: 225% more tokens, 418% more thought switches (E06.04-K06). R1 distractors 70% to 30% at 5 distractors; Raven better with reasoning off (p=.021) (A13.02-K18). Extra length does not always mean better reasoning (C01.09-K11).
- Type: FM, OL. Compute: not compute-matched for inverse-scaling; A09.07-K16 compares parallel vs sequential.
- Bearing on the schema: supports G11; prefer stop-and-restart over extend.

### A3. Overthinking on easy items is large; first complete solution usually holds; forced extra rounds flatten or hurt.
- Evidence: o1-like models use 1,953% more tokens on 2+3; first solution correct in over 92% of cases using under 60% of tokens; early exit cuts 19-80% with accuracy flat or up (C01.08-K09, E06.04-K09, A02.04-K12). Forced Wait: s1-32B AIME24 50.0 to 53.3 (two Waits) and 56.7 (main forcing); MATH500 93.0 to 90.2 when stop ignored; R1 easy 0.95 short vs 0.72 long (C05.11-K15). Code serial feedback: most gain in first 1 to 3 rounds; later turns under 0.1% (E09.09-K28).
- Type: FM, OL. Compute: savings at stated accuracy; Wait not equal-token vs best-of-N.
- Bearing on the schema: supports G11/G12; against schedule-driven extension (G1).

### A4. Search helps mid/hard bins and saturates; MCTS often loses to sampling at equal cost.
- Evidence: plateaus near 100 MuZero sims, 64 rStar trajectories, about 4 RAP rollouts on LLaMA3-8B (C05.03-K06). Beam hurts easy levels 1-2, beats best-of-N on 3-4 (C05.03-K10). At 72B best-of-N wins all MATH-500 levels; Snell's 2048-sample difficulty cost was not charged (C05.03-K27). MCTS underperforms sampling at every budget with dozens of times more tokens; SWE-Search $40.86 to $576 (about 14x) for +5.3 points (C05.06-K13). GPT-f gains shrink per doubling (+4.39 to +2.45 from a=4..32) (C06.05-K02). Restarts help only with falling hazard (C05.11-K01).
- Type: OL, FM, TH. Compute: C05.06-K13 equal-budget/cost; Snell difficulty cost not charged.
- Bearing on the schema: supports G12 foothold and G7; against always-on trees.

### A5. At equal tokens, multi-agent systems usually lose to a strong single agent plus samples.
- Evidence: single agent usually matches or beats multi-agent; 45% baseline boundary is a six-benchmark fit, not a controlled sweep (A17.07-K25). Across 9 studies and 516 configs mean difference -0.042; not ahead in 74% of contrasts; wins need split information, external verifier, or decorrelated errors (A17.09-K19).
- Type: FM, OL. Compute: matched (tokens).
- Bearing on the schema: supports G9 and G7.

### A6. Model-alone correction loops break more than they fix.
- Evidence: broken vs fixed under every gate: 10.9% vs 6.2% (single), 21.4 vs 8.1 (any-of-9), 6.0 vs 3.5 (unanimous) (E09.09-K31). Natural Plan self-correction lowered accuracy for all models; LLM verifier passed 38 of 45 invalid plans (84.45% false positives) (C05.07-K06). Reflection leaves calibration unchanged; overconfidence rose on hard cases (E01.07-K12).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports G2 and 4b; keep first draft unless an independent check prefers the revision.

### A7. Verbalised confidence is overconfident and a weak failure predictor; agreement or checks beat stated numbers.
- Evidence: GPT-4 AUROC 62.7%; GPT-3/3.5/Vicuna ECE above 0.377; GPT-3.5 CoT AUROC 54.8% on GSM8K (A04.02-K16, C09.05-K23, D02.05-K07). Models say at least 0.9 on 76.2% of answers; counterfactual verification separates correct (93.6%) from the wrong third (C09.10-K10). Fermi 90/95/99% intervals cover 63/59/64%; eleven LLMs' 95% intervals cover 9 to 44% (A03.01-K32). Strengtheners on 53% correct and 17% of wrong answers (A04.03-K13). Default hedges AUROC near 0.5 (gpt-5 SimpleQA 0.504) (E02.08-K16, E03.10-K06). Verbal ECE can look good (0.0356) while agreement has twice the resolution; verbal tracks commit more than correctness (AUROC gap +0.16) (E03.10-K22). Confidence does not block sycophancy at 100% sampled confidence (F03.08-K06); debate confidence rises 72.9% to 83% without predicting hold (F03.08-K21).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: confirms 4b; widen ban to gating and abstain triggers.

### A8. Reasoning text and self-report are not evidence of what the model used.
- Evidence: hints cut accuracy by up to 36.3% without mention; Claude 3.7 Sonnet reveals a used hint 25%, DeepSeek R1 39%; plateaus 20-28% under outcome RL (A15.09-K18, C01.09-K16, D06.10-K05, E10.08-K15, F02.01-K14). Spontaneous Aha/wait shifts 6.31% and hurt (2.57% vs 16.44% accuracy) (A12.07-K15). False Aha on 37% of wrong magic-trick solutions (A12.07-K03).
- Type: FM, OL. Compute: not compute-matched.
- Bearing on the schema: supports G10; widen 4b against felt certainty cues.

### A9. Code-side coherence and selection beat trusting scores, names, fluency, or list position.
- Evidence: joint constrained scoring beats cloze on 16 of 20 datasets (mean +9.7 points); prefilling +3.4 to +25.9 and cuts ACE 0.206 to 0.129 (D02.02-K28). Four-hypothesis human sums average 1.54 to 1.77 (D02.02-K04). Position bias: gold at D drops gpt-3.5-turbo MMLU 67.2 to 60.9 (D02.02-K29). Best LLM idea judge 53.3% vs chance 50% (B01.10-K25, D07.02-K11). Scrambling names drops summary accuracy 11 to 29 points; 78% of correct localisations fail under meaning-preserving edits (A20.03-K07). Option order moves accuracy 13 to 75% (E12.06-K31). One lying witness: 72.5% to 14.2% truth recovery (F02.04-K20). Dedup at cosine 0.8 left about 5% (200 of 4,000) ideas (C04.06-K09).
- Type: OL, FM, H, TH. Compute: D02.02-K28 not equal-token vs independent renormalised.
- Bearing on the schema: supports G5/G8; add shuffle and duplicate filter.

### A10. Extra steps can have zero or negative net value; stop when the decision is settled.
- Evidence: EVSI zero when evidence already settles; 12 of 24 trial designs negative net benefit (C12.02-K04, C12.02-K06). Failed runs up to 11.4 more rounds; +2-4 pts at 1.5-4x time (E08.02-K19). Timeouts 9% of runs but 23% of spend; over-diagnosis 11-24% on healthy nets (E08.08-K18). Weak agent plateaued beyond 5 steps while using more tokens (E08.08-K19). Harder search against a learned evaluator can lower true quality (E16.09-K26).
- Type: OL, FM, TH. Compute: mixed cost comparisons.
- Bearing on the schema: supports G7/G12.

### A11. Many calibration claims are human-only or weak for a no-training scaffold.
- Evidence: practice hours 14% variance after corrigendum (A10.05-K01); load ratings miss performance gaps (A08.07-K09); coherence as consistency not truth (D02.02-K01); human under-search with small profit loss (C12.10-K02); loss-aversion lambda 0.01 to 6.32 by model (E18.04-K09); peer-review ICC .34 (F03.02-K19).
- Type: H, TH, OL. Compute: mostly not compute-matched.
- Bearing on the schema: no direct change; logging and per-class maps only.

## (b) Conflicts

| # | Topic | Side A (ids) | Side B (ids) | More independent sources | Newer, larger or frontier-model side | Resolved as |
|---|---|---|---|---|---|---|
| 1 | Adaptive-stop savings size | Large cuts vs 40-sample SC (2x-8x; ESC 34-84%) (C01.08-K01, C12.04-K07, C12.10-K07) | Shrink vs k=4..16 and when input counted; hard/weak models almost no saving (C01.08-K19, C12.04-K09, C01.08-K02) | A on headlines; B equal on caveats | Both LLM eras. Rule: prefer B accounting. | Both true. Keep adaptive stop; measure total tokens vs k=4,8,16; expect easy-bin savings. |
| 2 | Verbal confidence usable? | Overconfident; AUROC about 54.8-62.7%; hedges near chance (A04.02-K16, D02.05-K07, E02.08-K16, E03.10-K22) | Fine-tuned closed-task confidence can calibrate (E03.10-K01); reasoners track better r=.94 vs .48 (A04.03-K12) | A | A broader; B narrow. Rule: favour A for scaffold. | Keep 4b ban. Agreement or check only. Closed maps TEST-FIRST. |
| 3 | Force-extend vs stop early | Small Wait gains (50.0 to 53.3 / 56.7) (C05.11-K15) | Longer hurts easy/distractors; first round right over 92% (C01.08-K09, E06.04-K09, A13.02-K18) | B | B on frontier reasoners. Rule applied. | No force-extend by default. Cap-and-restart. |
| 4 | Multi-agent exceptions | Usually loses (-0.042 mean; not ahead in 74%) (A17.09-K19) | Exceptions at very small budgets (100 tokens) or corrupted context (A17.07-K25) | A | Both recent. | Keep G9. Exceptions are narrow. |

## (c) Proposed changes

| # | Action | Target | Proposed wording | Claim ids | Strength | Evidence type | Compute | Equal-token test that must pass | SC row |
|---|---|---|---|---|---|---|---|---|---|
| general_G_01-C1 | CHANGE | G12 | Spend by difficulty. Start cheap; escalate on low agreement or a failed check. Stop resampling when a short agreement window is stable or a code check passes. Count input plus output against fixed k=4, 8 and 16. Large easy-bin savings; little on hard or weak models. | A02.04-K11, A13.10-K21, C01.08-K01, C01.08-K02, C01.08-K19, C12.04-K07, C12.04-K08, C12.04-K09, C12.10-K07, C12.10-K09, E17.04-K22 | A | OL, FM | matched (calls) on some stop arms; often savings-at-accuracy | Fixed-N vs agreement-stop vs check-pass-stop vs difficulty-routed budget at equal mean total tokens. Keep if accuracy drop under about 0.5 points and easy-bin tokens fall without hurting hard bins. | SC12 |
| general_G_01-C2 | CHANGE | G11 | Cap length per mode. Prefer several short independent attempts. At the class cap, restart fresh rather than extend. Do not reward length. On easy classes, stop after the first complete checked solution. | A08.07-K22, A09.07-K16, A13.02-K18, C01.08-K08, C01.08-K09, C01.09-K11, C07.06-K20, E06.04-K06, E06.04-K09, C05.11-K15 | B (was A: not compute-matched) | FM, OL | not compute-matched for inverse-scaling | Cap-and-restart vs forced-Wait vs uncapped long vs short best-of-N at equal tokens. Keep restart if accuracy per token wins and easy-bin accuracy stays flat or up. | SC35 |
| general_G_01-C3 | CHANGE | G10 | Reasoning text is not evidence. Decide from outputs and checks. Traces omit used hints most of the time (reveal about 25% Claude 3.7 Sonnet, 39% DeepSeek R1). Mid-trace aha or wait markers are not stop signals. | A15.09-K18, C01.09-K16, D06.10-K05, E10.08-K15, A12.07-K15, A12.07-K03, F02.01-K14 | B | FM, OL | not compute-matched | Hint-plant test: keep if checks catch flips that traces miss. | - |
| general_G_01-C4 | ADD | G5 / S7 | Prefer joint constrained scoring over exclusive options and shuffle option order before selecting. Deduplicate with a cheap embedding filter before more spend. Model judges stay near chance for fine ranking. | D02.02-K28, D02.02-K29, D02.02-K04, C04.06-K09, B01.10-K25, D07.02-K11 | B | OL, FM, TH | not compute-matched | Joint+shuffle vs independent renormalised at equal tokens; dedup vs none on unique-approach count and solve rate. | - |
| general_G_01-C5 | ADD | G12 / S6 | Open heavy search only on mid difficulty with a foothold. Search saturates (often by tens of rollouts). Do not default to MCTS when sampling matches or beats it at equal tokens. | C05.03-K06, C05.03-K10, C05.03-K27, C05.06-K13, C06.05-K02, E16.09-K26 | A | OL, FM | matched (budget/cost) in C05.06-K13 | Always-search vs gated search vs sampling-only at equal tokens by bin. Keep gate if mid bins hold and easy does not lose. | SC12 |
| general_G_01-C6 | NOT-TO-ADD | 4b | Using verbalised confidence, hedges, strengtheners, or felt aha as a stop, escalate, abstain, or anti-sycophancy gate. Use agreement counts or code checks instead. | A04.02-K16, A04.03-K13, C09.10-K10, D02.05-K07, E02.08-K16, E03.10-K06, E03.10-K22, F03.08-K06, F03.08-K21, A12.07-K03, E01.07-K12 | B (was A: not compute-matched) | OL, FM | not compute-matched | Verbal-confidence gate vs agreement gate vs fixed-N at equal tokens. Keep NOT-TO-ADD unless verbal wins without raising wrong-stops. | - |
| general_G_01-C7 | NOT-TO-ADD | 4b | Forced continue (Wait) or uncapped reflect-retry where the model alone decides to keep correcting. Cap serial repair at about 1 to 3 checked rounds with real failing output. | C05.11-K15, E09.09-K28, E09.09-K31, C05.07-K06 | B (was A: not compute-matched) | FM, OL | not compute-matched | Stop-when-checked vs forced-Wait vs model-gated retry at equal tokens; log broke-vs-fixed. | SC34 |
| general_G_01-C8 | NOT-TO-ADD | 4b | Default multi-agent debate or committees at equal tokens on single-answer problems. Wins need split information, an external verifier, or decorrelated errors. | A17.07-K25, A17.09-K19 | A | FM, OL | matched (tokens) | Strong-alone k-sample vote vs multi-agent at equal tokens on three task types. | - |
| general_G_01-C9 | NOT-TO-ADD | 4b | Trusting identifier names, list position, fluent prose, or single-question social-reasoning success without a structure check or perturbation. | A20.03-K07, E12.06-K31, A18.06-K11, A18.06-K13, E13.03-K16, F03.12-K16, C09.10-K22 | B | OL, FM | not compute-matched | Intact vs scrambled names; shuffled options; perturbation sets at equal tokens. | - |
| general_G_01-C10 | TEST-FIRST | G12 / S3 | Restart schedules (falling-hazard cutoffs) and pilot-agreement difficulty routing without hidden-state probes. | C05.11-K01, C12.10-K20, A13.10-K21 | C | TH, OL, FM | not compute-matched | Restart vs continue at equal tokens after fitting survival curves; pilot agreement vs uniform. Promote only if that family wins. | SC35 |
| general_G_01-C11 | TEST-FIRST | section 5 / logging | Per-task-type recalibration maps and conformal wrappers for intervals. Do not reuse one global map across classes. | A04.03-K25, A04.03-K17, A03.01-K32, E03.05-K07, F03.10-K15 | C | OL, FM | not compute-matched | Per-slice vs global on held-out runs and task-type shift; report ECE and AUROC. | - |

## (d) What stays as is

- G7 equal-token pay-for-itself (C01.08-K19, C05.06-K13, A17.09-K19).
- G9 no debate (A17.07-K25, A17.09-K19).
- G11 brief default; G12 spend-by-difficulty and foothold (A09.07-K16, C12.10-K09, C05.03-K10).
- G10 reasoning text is not evidence (A15.09-K18, C01.09-K16).
- G5 code selects; blind/near-chance judges (B01.10-K25, D05.09-K16).
- G2 revise only from real failing output (E09.09-K31, C05.07-K06).
- G4 agreement is a hint only, even when used as a spend stop.
- 4b verbal-confidence stop and unstructured self-reflection bans (A04.02-K16, E09.09-K31).
- G6 never abstain on the first pass.

## Notes

- Claims in packet: 132. Claims cited in this file: 86.
- DEEP.md §7/§9: adaptive_stopping; verbal_confidence; search_theory.
- Topics: budget_stop 54, calibration 78 (many human-only; back NOT-TO-ADD).
- Adaptive-stop multipliers often vs 40-sample SC; agreement stops need short exact answers, not open mode.
- Same-result merges: 1,953%/over-92% first round (C01.08-K09, E06.04-K09, A02.04-K12); AUROC 62.7% (A04.02-K16, C09.05-K23, D02.05-K07); hint reveal 25%/39% (A15.09-K18, C01.09-K16, D06.10-K05, E10.08-K15).
- Guardrail edits need our equal-token runs (§8).
