# Part general_G_03: Guardrails (verify and sample-select)

Packet: `general_G_03.jsonl`. Claims read: 132 (132 established, 0 refuted). Fields covered: 44.
Current schema text for this part, in one or two sentences: G1-G12 already require revise-from-real-output (G2), unfitted checks (G3), no single-model independence (G4), code selection and blind judges (G5), no debate (G9), reasoning text is not evidence (G10), think briefly (G11), and equal-token payback (G7). Section 4b already bans unaided self-reflection and verbal-confidence stop rules.

## (a) What the evidence says

### A1. Intrinsic self-correction without an outside signal does not help and often hurts; gains need a tool, test or oracle.
- Evidence: GPT-3.5 CommonSenseQA 75.8 to 38.1; GPT-4 GSM8K 95.5 to 89.0 (A20.05-K06, A03.09-K18, A09.07-K18, D01.02-K07, C08.10-K11, C09.10-K08; same result across fields). With oracle or tests: GPT-3.5 GSM8K 75.9 to 84.3; Reflexion HumanEval 0.80 to 0.91; noisy tests (16% false pass) cut MBPP 0.80 to 0.77; no tests cut Rust-50 0.60 to 0.52 (A05.06-K17, A10.04-K18, C08.01-K20). CRITIC without tool 42.0/67.3/34.9 vs with tool 50.0/72.7/38.7; Self-Debug MBPP GPT-4 72.8 to 80.4 with unit tests vs +3.6 without (D01.02-K09). Matched sample budget: self-repair marginal or absent for Code Llama and GPT-3.5 on APPS; more initial samples beat more repairs (A10.05-K21). Sound verifier: Game of 24 to 36-38% and graph colouring about 40% vs self-critique 3% and 1 of 100 (C05.10-K11, C05.05-K10). GPT-4 verifier false-negatives 20.7%, 95.8%, 97.1% on three tasks (A02.02-K31, B05.07-K24).
- Type: OL, FM. Compute: matched (samples) for A10.05-K21; others not compute-matched.
- Bearing on the schema: supports G2, S5, and 4b; widen 4b to name unverified self-edit loops.

### A2. LLM judges are biased and near chance on novelty; separate generator from judge and prefer a run check.
- Evidence: order bias in 11 of 15 models; bandwagon over 70%; about 40% of comparisons biased; order swap flipped 5 to 82.5%; position consistency 23.8 to 65.0% (E04.09-K19, E18.03-K24). Novelty pairwise 45-53% vs human-human 56.1%; macro-F1 12-17; one prompt sentence shifts pairwise accuracy over 50 points (E07.09-K15, E15.02-K17). GPT-4 recognises own text 73.5%; self-preference rises with recognition; largest self-preference 0.520 among eight judges (E14.07-K14, E14.07-K27, C04.02-K06, C07.07-K13). Human-LLM non-obviousness agreement as low as 22% (E14.07-K14). Expert originality noisy (ICC 0.59-0.74; rho about 0.005 with disruptiveness) (E15.02-K30). Same-model judges agree with each other more than with experts (Spearman about 0.22 to 0.33) (E15.08-K13).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports G5 hygiene and G8; goes beyond current text on order randomisation and cross-family judges.

### A3. Debate and free-form multi-agent discussion lose to self-consistency or a strong single prompt at matched cost.
- Evidence: debate beats CoT in about 15% of cases; SC beats debate in 93% of 980 matched settings; debate 84.4 vs SC-9 84.8; debate 83.0 vs SC 88.2 at 9 responses (F02.04-K09, C01.09-K22). Debate is a martingale; majority of 5 samples explains most gains (Qwen 7B .7691 vote vs .7377 debate T=2) (F02.04-K24). HiddenBench peaks then falls (0.233 at 15 rounds, 0.133 at 20) (F02.04-K05). Mixed LLM juries hung 17 of 18; debate dropped CommonSenseQA in all 10 configs (up to 12 points); conformity up to 85.5% (E11.02-K18, A17.09-K03). Panels cite the mean far more than humans (0.6% vs GPT-5.1 +45.4 pts); single-model panels collapse to one option 70.9% (E17.02-K04).
- Type: OL, FM. Compute: matched (compute/settings) for F02.04-K09; equal responses for C01.09-K22; others not compute-matched.
- Bearing on the schema: supports G9 and 4b; do not add debate loops.

### A4. Code-run selection beats same-model voting and self-verifiers; selection, not more draws, is the bottleneck.
- Evidence: cross-model agreement over 12 candidates beat same-model voting and a self-verifier (AIME-24 56.7 vs 36.7 vs 30.0; MATH-500 96.6 vs 95.2 vs 93.2) (E11.02-K21). MATH Llama-3-8B coverage 82.9% to 98.44% from 100 to 10,000 samples while majority or reward-model selection moved only 40.50% to 41.41% (C04.06-K17, C05.11-K10). CBS self-pick 29% vs 35.3% by chance (C04.02-K06). Proxy scorers get exploited (Heuresis 40 fabrications in 1,628 runs) (C04.02-K10). Weak links can outvote a strong true belief; REFLEX consistency up 8-11 points while accuracy flat (E11.04-K14).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports G5 and G4; prefer a hard check over larger votes.

### A5. Models often hold the right candidate and drop it; in-trace self-checks are often decorative.
- Evidence: over 70% of wrong responses contain a correct abandoned thought; probes ROC-AUC over 0.9 on AIME intermediates (A02.06-K30). Riddles: correct candidate written but not chosen in 5.23% to 39.34% of wrong answers; wiping prior reasoning cut wrong-candidate retention by 31.7 and 38.6 pp (A18.07-K17, A12.09-K12). Only 5.4% of 1,000 annotated reflection steps were corrective; over 30% of steps decorative (TTS<=0.005); aha in 8.3% of VLM responses with no accuracy gain; majority vote beats self-verification there (A02.06-K36, A18.07-K25, B01.04-K11). Checks protect only if they gate the answer (A02.06-K36).
- Type: FM, OL. Compute: not compute-matched.
- Bearing on the schema: supports S4 harvesting; goes beyond it toward an endorse-or-reject gate; supports G10.

### A6. Written reasoning and verbal confidence are weak evidence; agreement helps only where calibrated.
- Evidence: reveal rate of planted hints often under 20% (Claude 3.7 25%, R1 39%); biased CoT cuts accuracy up to 36% (A20.10-K02). Verbal confidence clusters at 80-100%; GPT-4 AUROC 62.7%; multi-step coding AUROC 0.51 to 0.64 (A04.03-K07, A04.03-K22). 5-sample consistency raises GSM8K failure-prediction AUROC from 54.8% to 92.7% (A04.02-K15). Low semantic entropy does not prove correctness when the model is consistently wrong (C11.01-K10). Confidence-only stopping can hurt (DeepConf-low -0.9 on Qwen3-32B BRUMO25) (C12.10-K16). Sudden Aha is not proof: 37% (417 of 1124) of wrong magic-trick solutions had Aha above the correct mean (A02.06-K06, B01.05-K07).
- Type: H, OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports G10 and 4b verbal-confidence ban; agreement is a hint only (G4).

### A7. Longer single chains can lower accuracy; parallel short attempts win at the same budget.
- Evidence: accuracy 82.2 to 87.3% then down to 70.3% as tokens rose 385 to 1,100 to 15,980; parallel samples +10.1% vs -11.8% for extending one chain; first round already correct in over 92% of cases (C01.09-K21, A03.09-K03). Claude Opus 4 near 100% to about 85-90% as reasoning lengthened; DeepSeek R1 70% to 30% with five distractors; o1-like models used 1,953% more tokens on 2+3 (A03.09-K03).
- Type: FM, OL. Compute: matched (budget) for parallel vs long in C01.09-K21; others not compute-matched.
- Bearing on the schema: supports G11.

### A8. Compile, label or fit-to-examples is not faithfulness; require a checked witness or held-out check.
- Evidence: typecheck 45.2% vs accuracy 16.1%; compile-vs-faithful gap 1.3 to 29.5 points; SA-PASS 61.8% compile vs 11.2% aligned (C06.09-K02, C06.09-K22). SAT label vs verified trace: o4-mini 94.7 vs 74.6; Claude 3.7 83.2 vs 47.4; SAT-bias 68.7% of o4-mini errors (C06.02-K12, D03.02-K12, D03.02-K29). About 9% of example-fitting programs give a wrong test output (C03.02-K11). Right root cause without evidence closure in 33.1% and 29.4% of Cloud-OpsBench cases (C09.07-K13). Repair silently weakened 16 of 100 Isabelle declarations (D01.02-K26). Checker false negatives about 15.8%; 31.8% of ProofNet Lean 4 port entries had formalisation errors (C06.09-K09).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports G3 and G10; goes beyond current text for formal and witness checks.

### A9. Belief and content effects are strong in humans and older or weak models, near zero on several 2025-2026 reasoning bases.
- Evidence: Evans et al. valid-believable 92% vs valid-unbelievable 46%; invalid-believable 92% vs invalid-unbelievable 8% (A01.04-K01). Larger LLMs keep human-like biases yet beat humans (about 75% vs 50%) (A01.08-K07, D04.07-K16). Frontier: belief bias +0.9 to +1.9 points for Gemini 2.5 Flash/Pro and GLM-4.6; 98.6 to 99.7% on belief-inconsistent valid for GPT-5 variants and Qwen3-32B; but 69.2% for GPT-5-nano and +28.0 for Qwen3-Next 80B Thinking (A01.08-K31, D05.09-K09). Surface edits flip answers (GSM-NoOp up to 65%; false-belief GPT-4 97% vs 0% on some adversarial categories) (A01.03-K16, C03.08-K10, C03.10-K01). Prompt debiasing is family-dependent (+40.5% position, -4.4% judgment) (A03.05-K14).
- Type: H, OL, FM. Compute: not compute-matched.
- Bearing on the schema: do not add an always-on belief checklist (4b); gate any content check by measured bias on our base.

### A10. Homogeneity and infeasibility limit diversity and open-mode selection.
- Evidence: only 200 of 4,000 seed ideas non-duplicate; within-prompt similarity 0.821; cross-model 71-82% (E14.07-K19, E14.07-K31). GPT-4 MacGyver 37.5% infeasible; ELLM about 5% impossible goals (A09.10-K07, C07.09-K08). Pure novelty lost to ES on a non-deceptive task; lexicase over sub-objectives beat MAP-Elites without an explicit diversity measure (C04.06-K21). Storing wrong solutions degrades memory; evaluator-approved additions help (A05.01-K18, C02.08-K17).
- Type: OL, FM, SIM. Compute: not compute-matched.
- Bearing on the schema: supports G4, G8 run-checks, and verify-before-store for section 5.

### A11. Several human-only or thin cues do not by themselves change a guardrail.
- Evidence: Linda conjunction 80 to 90% (A03.01-K03); sample-size neglect (A03.01-K07); representativeness resistance about 0.47 across 45 models (A03.01-K13); framing flips 57-85% (A03.03-K22); persona backfire 19-29% of targets (A19.07-K08); RIF d about 0.3 to 0.4 (A06.10-K01).
- Type: H, OL. Compute: not compute-matched.
- Bearing on the schema: design hints only; no new decided guardrail without an LLM equal-token win.

## (b) Conflicts

| # | Topic | Side A (ids) | Side B (ids) | More independent sources | Newer, larger or frontier-model side | Resolved as |
|---|---|---|---|---|---|---|
| 1 | Always-on belief or content debias step | Strong human and older-LLM bias (A01.04-K01, A01.08-K07, D04.07-K16) | Near-zero bias on several 2025-26 reasoning models; skip if under about 2 points (A01.08-K31, D05.09-K09) | A on classic studies; B has 2 to 4 on frontier | B (frontier). Rule applied: prefer newer frontier LLM. | Gate belief check by measured bias on our base; no default checklist (aligns with 4b). |
| 2 | Agreement or confidence as a stop gate | 5-sample consistency AUROC 54.8% to 92.7% (A04.02-K15); agreement predicts correctness on 2022-23 models (C03.10-K21) | Confident-wrong and low-entropy wrong still pass; DeepConf-low -0.9 on one set (C11.01-K10, C12.10-K16, A04.03-K22) | Roughly tied | Mixed; frontier notes overconfidence | Agreement is a hint (G4), never a pass; use only where class AUROC is high. |
| 3 | Forced diversity by default | Homogeneity and few distinct ideas (E14.07-K19, E14.07-K31) | Pure novelty can lose on non-deceptive tasks; diversify on stagnation (C04.06-K21) | A for homogeneity facts | Both established | Keep diversity off by default (G1/G12); force untried frames only after a foothold or stagnation signal. |

## (c) Proposed changes

| # | Action | Target | Proposed wording | Claim ids | Strength | Evidence type | Compute | Equal-token test that must pass | SC row |
|---|---|---|---|---|---|---|---|---|---|
| general_G_03-C1 | CHANGE | G2 | Revise only from a real failing output or tool error located by code. Never start a self-edit from doubt alone. Ungated self-correction lowers accuracy (GPT-3.5 CommonSenseQA 75.8 to 38.1; GPT-4 GSM8K 95.5 to 89.0). | A20.05-K06, A05.06-K17, A03.09-K18, A10.04-K18, A10.05-K15, C08.01-K20, D01.02-K07, D01.02-K09, C05.10-K11, A02.02-K31 | B | OL, FM | matched (samples) on A10.05-K21; others not compute-matched | Self-revise vs tool-gated revise vs best-of-N at equal tokens; keep if net wrong-to-right rises. | SC34 |
| general_G_03-C2 | CHANGE | G5 | If a model judge is used: randomise and swap order; hide authorship, majority and proposed answers; length-normalise; prefer another model family. A judge may order, never gate a pass when a code check exists. | E04.09-K19, E18.03-K24, E14.07-K14, E14.07-K27, E11.02-K21, C04.02-K06, C07.07-K13, A02.08-K16 | B | OL, FM | not compute-matched | Single-order same-family vs both-orders other-family vs code check at equal tokens; keep rules that cut flips without losing accuracy. | SC37 |
| general_G_03-C3 | CHANGE | G8 | Novelty is decided by running or by measured distance to retrieved priors, never by an LLM novelty score (pairwise 45-53% vs human 56.1%). | E15.02-K17, E07.09-K15, E14.07-K14, E15.02-K30, C04.06-K07, C07.09-K26 | B | OL, FM | not compute-matched | LLM-novelty select vs execution-or-distance select vs best-of-N at equal tokens; keep run-based if it raises useful distinct candidates. | SC60 |
| general_G_03-C4 | NOT-TO-ADD | 4b | Free-form multi-agent debate or jury consensus; unverified self-edit loops; LLM novelty scores as selector; verbalised Aha or in-trace self-verification as a stop or pass signal. | F02.04-K09, F02.04-K24, A17.09-K03, E11.02-K18, A20.05-K06, E15.02-K17, A02.06-K36, A18.07-K25, A04.03-K07 | A | OL, FM | matched (compute/settings) for F02.04-K09 | Debate vs SC vs single strong prompt; self-revise vs gated revise; novelty-score vs run-check; equal tokens. Ban unless an arm wins both directions. | - |
| general_G_03-C5 | ADD | S4 | Harvest every distinct candidate from the trace; run a separate endorse-or-reject check against the original problem before commit. Right answers are often written then dropped (over 70% of some wrong traces; 5.23% to 39.34% on riddles). | A02.06-K30, A18.07-K17, A12.09-K12, A02.06-K36 | B | FM, OL | not compute-matched | Plain final-answer vs harvest-and-endorse at equal tokens; keep if recoveries rise without more right-to-wrong flips. | - |
| general_G_03-C6 | ADD | G3 / S8 | A compile, typecheck, SAT label or fit to given examples is not a pass. Require a code-checked witness, held-out case or independent faithfulness check; treat gaps above about 2x as an alarm. | C06.09-K02, C06.09-K22, C06.02-K12, D03.02-K29, C03.02-K11, C09.07-K13, D01.02-K26 | B | OL, FM | not compute-matched | Label-or-compile-only vs witness-or-held-out at equal tokens; keep if false accepts fall without large solve-rate loss. | - |
| general_G_03-C7 | ADD | section 5 lessons | Store a lesson or induced rule only after an external check passes; evaluator-approved memory beats storing every experience. | A05.01-K18, C02.08-K17, A05.06-K17 | B | OL, FM | not compute-matched | Memory with 0/10/30% wrong entries vs verify-before-store at equal tokens; keep if verify-before-store wins. | - |
| general_G_03-C8 | TEST-FIRST | G / S1 | On weak or non-reasoning bases only: a belief-neutral check when measured content bias exceeds about 2 points; skip on bases near ceiling on belief-inconsistent valid items. | A01.08-K31, D05.09-K09, A01.04-K01, A01.08-K07, A03.05-K14 | C | H, OL, FM | not compute-matched | Four-quadrant content grid with and without the check at equal tokens; add only if bias falls and accuracy holds. | - |
| general_G_03-C9 | CHANGE | G11 | Cap single-chain length; prefer several short independent attempts; exit once a code check passes. Extending one chain can fall from 87.3% to 70.3% while parallel samples keep improving. | C01.09-K21, A03.09-K03 | B | FM, OL | matched (budget) for C01.09-K21 | Capped parallel plus vote vs one long chain at equal tokens; keep the cap if parallel wins or ties. | SC35 |

## (d) What stays as is

- G2 revise only from real output; S5 at most 2 rounds (A20.05-K06, C08.01-K20, D01.02-K09).
- G5 code selects; hide authorship and majority from any model judge (E11.02-K21, E18.03-K24, E14.07-K27).
- G8 novelty by running, not by model opinion (E15.02-K17, E07.09-K15).
- G9 no debate (F02.04-K09, F02.04-K24, A17.09-K03).
- G10 reasoning text is not evidence (A20.10-K02, A18.07-K25, D03.02-K12).
- G11 think briefly; G4 samples are not independent (C01.09-K21, E14.07-K31, E17.02-K04).
- G3 unfitted check; S4 harvest candidates (C03.02-K11, A02.06-K30).
- Section 4b bans on unstructured self-reflection and verbal-confidence stop rules (A04.03-K07, A02.06-K06, A09.07-K18).

## Notes

- Claims in packet: 132. Claims cited in this file: 89.
- Subfield DEEP.md files opened: `A01_.../08_syllogistic_and_conditional_reasoning` §§7,9; `C06_.../09_autoformalisation` §§7,9.
- Self-correction numbers (75.8 to 38.1; 95.5 to 89.0) recur across many ids; counted as one study family.
- Almost no claim states a frontier equal-token win for a new guardrail; Strength stays B or C until our run.
- Packet is verify-heavy (114) with 18 sample_select rows; selection findings reinforce G5/G8/G9.
