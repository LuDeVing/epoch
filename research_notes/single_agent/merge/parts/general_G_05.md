# Part general_G_05: Guardrails (chunk 5)

Packet: `general_G_05.jsonl`. Claims read: 132 (132 established, 0 refuted). Fields covered: 31.
Current schema text for this part, in one or two sentences: Guardrails G1-G12 already bar schedule doubt, unaided revision, fitted-example passes, sample independence as proof, model-only ranking, first-pass abstention, unpaid steps, model novelty judges, debate, treating reasoning text as evidence, long default thinking, and blind search; section 4b bans slow-down prompts, unstructured self-reflection, bias checklists, ACH, debate, incubation, creativity training prompts, and verbal-confidence stop. This chunk is free-text "G" tags on evaluation leaks, self-veto, surface shortcuts, and when CoT or memory may fire.

## (a) What the evidence says

### A1. Intrinsic self-correction and same-model veto without an external check lower accuracy; a sound checker recovers part of the oracle gain.
- Evidence: GPT-3.5 keeps first GSM8K answer 74.7%; oracle lifts GPT-4 GSM8K 84.3 to 97.5 but CommonSenseQA 89.7 to 85.5; CRITIC with code interpreter +5.7 of +11.4 oracle points on GSM8k (ChatGPT) and +16 of +32.3 on TabMWP (LLaMA-2-70B); without the tool +4.5 and, on text-davinci-003, -1.8 (A19.02-K16). Same result: GPT-3.5 CSQA 75.8 to 41.8; GPT-4 GSM8K 95.5 to 89.0 (C08.06-K08, C11.10-K11, D03.04-K08). Blind edits flip correct answers: 38% on MATH; Gemini 1.5 Flash 15.8% correct-to-incorrect, Self-Refine 4.2%; Llama-3.1-8B 58.8% under a doubt prompt (C08.06-K21). Same-model verifier: Game of 24 5% to 3%, graph colouring 16% to 2%, mystery Blocksworld 4% to 0% (one Blocksworld rise 40% to 55%); external verifier Game of 24 36-38%, Blocksworld 60-87% (C02.08-K18). Solver feedback lifts LLM+ASP 54.6 to 78.0 (D03.04-K08).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports G2, G5 and 4b; goes beyond by barring same-model veto as a gate.

### A2. Written reasoning, Aha feelings and verbal confidence are weak truth signals.
- Evidence: hint faithfulness 25% (Claude 3.7 Sonnet) and 39% (DeepSeek R1); less on harder questions (-44% and -32% relative); unfaithful chains longer (A12.10-K24, A16.03-K29, same result). Magic-trick Aha: 37% of wrong answers (417/1124) rated above the correct-answer mean; correct M 66.50 vs wrong 52.34, N=70 (A12.10-K02, B01.03-K04, same result). Mid-trace Wait/Aha rare (6.31%) and lower accuracy (2.57 vs 16.44 percent, Qwen-1.5B) (B01.05-K14). Verbalized confidence often above 85% when wrong; confident answers 47% average error (D02.08-K09). Predicted success 77% when true 22% (Gemini, SWE-bench Pro, N=100) (C02.05-K23). Expressed uncertainty faithfulness near chance 0.52-0.57 vanilla (D02.05-K10).
- Type: H, OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports G10 and 4b verbal-confidence stop; Aha must not drive S8.

### A3. Multiple-choice and surface forms leak answers; renamed or counterfactual variants collapse strong-looking scores.
- Evidence: choices-only beat majority baseline in 11 of 12 model-dataset cases (up to +0.33); options before CoT give reasoning models 30 to 40 points over reasoning without options; NOTA shrinks the advantage 12.63 to 5.29 (A13.08-K11). RAVEN context-blind CoPINet 94.2% vs 91.4% normal; I-RAVEN context-blind 12.2 to 14.2% (chance 12.5%) (A13.08-K10). Mystery Blocksworld: GPT-4 34% to 0.16-4.3% (C05.07-K02) and 34.3% to 4.3% or 2% (C05.09-K18, C05.09-K30); o1-preview 97.8% to 52.8% to 37.3% (same family). Letter-strings: humans .753 vs GPT-4 .452; GPT-4o 0.85 Latin to 0.48 symbols while adults 0.88-0.91 (A11.05-K11, C10.04-K12, C08.06-K14). o3-mini 86.6% to 17.0% and R1 80.6% to 23.2% on I-RAVEN-X (A11.05-K26). Embedding similarity alone 77.9% on near ARN analogies; GPT-4 over 70% from C term alone (C10.02-K18). Vector-offset: nearest neighbour is b in 93% if inputs not excluded; ONLY-B .70 on plurals (C10.09-K07).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports and widens G3; matches SC10.

### A4. Evaluation controls are fragile: padding, interface knobs, oracles and vacuous checkers inflate scores.
- Evidence: irrelevant padding drops accuracy 0.92 to 0.68 at 3,000 tokens (A13.05-K22, C11.06-K26, same result). CheeseBench interface settings moved a 7B model 20% to 57%; CoT hurt 31.9% vs 46.7% (A18.07-K21). Single-run sd .24-.38 of score; model variance eta2 .88 vs human .47 (A13.10-K20). LATS HotPotQA uses an oracle; Kapoor re-run HumanEval GPT-4 88.0 vs 92.7 published; without ground truth, self-reward no better than random (C05.06-K02). Random logits matched neuro-glucose on SATCOMP-2018 (C06.02-K18). lean-gym misjudged 21.1% of correct proofs; sorry/oops/timeouts must count as failure; 398 certified faulty items over 13 benchmark variants (C06.04-K10, C06.04-K17). Control prompts change rankings (GPT-4o 0.97, 0.78, 0.92 SD .09) (A18.06-K18).
- Type: OL, FM, TH. Compute: padding is a token-matched trap; others not compute-matched.
- Bearing on the schema: supports G7 and SC22; goes beyond on vacuous passes and random-hint controls.

### A5. Chain-of-thought helps mainly on math or symbolic tasks and can hurt elsewhere.
- Evidence: CoT avg +12-14 points on math/symbolic; o1-preview 57.7 vs GPT-4o direct 94.0 on artificial grammar (C01.10-K16). CoT hurts number and length conservation (F(3,333)=18.28, p<.001); reasoning models no significant gain in 10 of 12 CoreCognition abilities (A14.06-K10). Dense Zebra puzzles: all three reasoning models decline with longer natural reasoning (C05.10-K22).
- Type: FM, OL. Compute: not compute-matched.
- Bearing on the schema: supports G11 and SC11 task-type gate.

### A6. Models flip under challenge; prompt-only guardrails fail without a code filter.
- Evidence: sycophancy in 58.19% of cases (43.52% to correct, 14.66% to wrong, persistence 78.5%); Sure-Rebuttal average F 84.5% vs full rebuttal 56.1% (A19.02-K18). First-answer change 32% GPT-4 to 86% Claude 1.3; accuracy drops up to 27% (C10.04-K20). Choice-supportive bias: change-of-mind 32.5% answer hidden vs 13.1% shown (C03.09-K11). Guardrail-prompted tutors leak unless a separate filter is used (A20.09-K12). Tutoring leak rates: GPT-4o 35.2%, DeepSeek-V3 46.6%, Qwen2.5-72B 61.0% (A14.07-K11). Prompt-only diagnosis advice gave no gain; structure and enforced protocol helped (C09.02-K11).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports G5 and code-enforced constraints over wording alone.

### A7. Wrong hints and unverified stores cost accuracy; a verification gate beats add-all, but memory gains are often not compute-matched.
- Evidence: CodeCrash average pass@1 drop 23.2% (13.8% with CoT); XYEval drops up to 46.7% on five 2026 models (A20.06-K24). Wrong stores erase gains (Dynamic Cheatsheet GPT-4o-mini AIME24 16.7 to 13.3) (C08.02-K15). ASI unverified text 32.6 vs verified text 39.0 vs verified callable 40.1; Voyager without self-verification -73% items; Xiong strict evaluator 38.50 vs 13.05 add-all (C02.03-K10). Add-all below fixed seed on four agents (RegAgent 55.48 vs 67.53; EHRAgent 13.05 vs 16.75); strict filtering higher (C03.03-K27). DC vs 3-sample majority 50.0 vs 23.3 but output tokens 1831 DC-Cu vs 370 baseline; instruction-only already 36.7 (C03.03-K32, not compute-matched).
- Type: OL, FM. Compute: C03.03-K32 not compute-matched; others mixed.
- Bearing on the schema: supports S1 hygiene, section 5 and SC41; equal-token required before crediting memory.

### A8. Mechanical or code-side selection beats unaided judgment; LLM-as-bandit exploration fails.
- Evidence: Grove: mechanical prediction about 10% more accurate than clinical; substantially better in 33-47% of studies, clinical in only 6-16% (A10.10-K22; study count unverified; independent_sources 1 in packet). Adaptive retrieval 46.5% on PopQA, 5.3 points above best fixed policy, about half the API cost (A16.04-K27). GPT-4 basic bandit prompt suffix failure in more than 60% of replicates; only CoT plus externally summarised statistics worked among tested prompts (C07.01-K20). Soar RL only tunes ties; hard-coded safety stays in charge (C02.04-K04).
- Type: H, OL, FM, TH. Compute: retrieval cost reported; Grove human-only; bandit not compute-matched.
- Bearing on the schema: supports G5 and code-held operator selection; SC65 for cue-combination judgments.

### A9. Diagnosis fails by early commitment and ungrounded labels; few example-checks are weak.
- Evidence: 86.5% of detect-but-misattribute cases had unused probes (C09.02-K07). Correct service but valid path in 61.5%; symptom-as-cause 39.9% (C09.02-K12). Hallucinated interpretation 71.2% of runs; invented root causes 7 to 40% (C09.02-K16). SWE-agent: 52.0% unresolved were wrong or over-specific implementations (A20.04-K17). EvalPlus widening tests cuts pass@1 by 12-19% (C11.07-K25). Counterexample prompt lifts rule discovery 42% to 56% (D01.05-K12). Kernel-checked proofs remove step false positives relative to the formal statement (C06.04-K01).
- Type: OL, FM, TH. Compute: not compute-matched.
- Bearing on the schema: supports G1, G2, G3 and S7 discriminating test.

### A10. Large slices are human-only, sleep, style, or weak for a new guardrail.
- Evidence: colour under verbal load (A15.07-K03); gesture (A16.06-K04); change blindness (A16.07-K07); holistic-style coherence mean r=0.038 (A19.01-K04); WEIRD samples 68% US (A19.09-K01); sleep TMR (B04.04-K03, B04.04-K13); crow insight nulls (A18.04-K08, A18.07-K10); conditioned hallucination (B03.07-K30). These do not license a new G without an LLM equal-token win.
- Type: H, TH, SIM. Compute: not compute-matched.
- Bearing on the schema: no change, or TEST-FIRST at most.

## (b) Conflicts

| # | Topic | Side A (ids) | Side B (ids) | More independent sources | Newer, larger or frontier-model side | Resolved as |
|---|---|---|---|---|---|---|
| 1 | Same-model veto or self-revise without a tool? | Usually hurts; external check helps: A19.02-K16, C08.06-K08, C02.08-K18, C11.10-K11, D03.04-K08, C08.06-K21 | One Blocksworld rise 40% to 55%: C02.08-K18 | A | A (broader tasks). Rule applied: prefer larger multi-task LLM evidence. | A: no self-veto gate. |
| 2 | Verbalized confidence useful? | Overconfident; do not stop on it: D02.08-K09, C02.05-K23, A12.10-K24; 4b bans stop | Verbalized can beat label-prob ECE (TriviaQA 0.068 vs 0.140): C03.09-K06 | A for stop use | B is calibration-only. Rule applied. | Keep 4b stop ban; report ECE only, never gate. |
| 3 | Memory store vs sampling? | Verified store beats add-all: C02.03-K10, C03.03-K27 | DC vs majority not token-matched (1831 vs 370): C03.03-K32 | Tie on hygiene | Prefer compute-matched reading. Rule applied. | Gate writes; no credit until equal-token win. |
| 4 | Always use CoT? | Helps math/symbolic +12-14: C01.10-K16 | Hurts conservation and some grammar tasks: A14.06-K10, C01.10-K16, C05.10-K22 | Tie | Both include 2025-era models. | Gate by task class (G11/SC11). |

## (c) Proposed changes

| # | Action | Target | Proposed wording | Claim ids | Strength | Evidence type | Compute | Equal-token test that must pass | SC row |
|---|---|---|---|---|---|---|---|---|---|
| general_G_05-C1 | ADD | new evaluation guardrail / section 6 | Anti-leak controls: for every scored suite, code runs options-only or question-ablated, renamed or counterfactual, and ONLY-B or target-alone baselines; report the gap. Mark [S]. | A13.08-K11, A13.08-K10, C05.07-K02, C05.09-K18, C05.09-K30, C10.09-K07, C10.02-K18, A11.05-K11 | B | OL, FM | not compute-matched | Plain score vs options-only vs renamed twin at equal tokens; keep controls if gaps exceed noise and scaffold gains shrink when leaks are removed. | SC10 |
| general_G_05-C2 | ADD | G2 / G5 / S8 | No self-veto: a model may not be the final rejector of its own answer. Veto and revise gates need a code check, tool, solver or held-out test. Mark [S]. | A19.02-K16, C08.06-K08, C02.08-K18, C11.10-K11, D03.04-K08, C08.06-K21 | B | OL, FM | not compute-matched | Same-model critique veto vs code/tool veto vs plain sampling; equal tokens; keep if external veto raises accuracy and cuts correct-to-incorrect flips. | SC34 |
| general_G_05-C3 | NOT-TO-ADD | 4b | Intrinsic self-revision, same-model verifier, or doubt-prompt edit without an external failing check. They flip many right answers and lose to tool-backed revise. | A19.02-K16, C08.06-K08, C08.06-K21, C02.08-K18, C11.10-K11 | B | OL, FM | not compute-matched | Blind self-edit vs check-located revise vs plain retry at equal tokens; keep NOT-TO-ADD if blind loses or flips right to wrong more. | - |
| general_G_05-C4 | ADD | S8 / G3 / section 6 | Checker audit: reject vacuous passes (empty check, always-true test, sorry/oops/timeout counted as success). Log false-pass rate before a checker gates. Mark [S]. | C06.04-K17, C06.04-K10, C06.04-K01, C05.06-K02, C06.02-K18 | B | OL, FM, TH | not compute-matched | Known-good and known-bad candidates through the checker; keep if vacuous rejects rise and false-pass rate is reported before gating. | SC22 |
| general_G_05-C5 | CHANGE | G11 / S0 | Gate long CoT by task class: prefer direct or short on perceptual, conservation and artificial-grammar style items; allow longer reason on math/symbolic. Brief default stays [E]. | C01.10-K16, A14.06-K10, C05.10-K22 | B | FM, OL | not compute-matched | Direct vs CoT vs short-cap per class at equal tokens; keep the gate if CoT wins only on symbolic/math classes. | SC11 |
| general_G_05-C6 | ADD | S5 | Keep-best-unless-check: an edit replaces the best-so-far only when a code check improves; never on a written Aha or self-rated certainty. Mark [S]. | C08.06-K21, A12.10-K02, B01.03-K04, A12.10-K24, D02.08-K09 | B | H, OL, FM | not compute-matched | Always-adopt-edit vs adopt-only-if-check-improves at equal tokens; keep if correct-to-incorrect rate falls without losing true fixes. | SC34 |
| general_G_05-C7 | NOT-TO-ADD | 4b | Treating written Aha, Wait markers or a written check step as verification. Faithfulness is low; wrong answers also get strong Aha. | A12.10-K24, A16.03-K29, A12.10-K02, B01.03-K04, B01.05-K14 | B | H, OL, FM | not compute-matched | Marker-gated accept vs code-check accept at equal tokens; keep NOT-TO-ADD if marker arm passes more wrongs. | - |
| general_G_05-C8 | CHANGE | section 5 lessons | Admit a lesson or helper only after an execution check on its source item (prefer one held-out); never add-all. | C02.03-K10, C03.03-K27, C02.03-K06, C08.02-K15 | B | OL, FM | C03.03-K32 not compute-matched | Gated store vs add-all vs empty memory at equal tokens including maintenance; keep gate if gated wins. | SC41 |
| general_G_05-C9 | ADD | S1 / memory use | Run-and-compare before trusting a retrieved or stored plan: use a plan only after comparing a fresh run against it. Mark [S]. | A20.06-K24, C08.02-K15, A20.09-K12 | B | FM, OL | not compute-matched | Wrong-hint injection with vs without run-and-compare at equal tokens; keep if pass rate recovers. | - |
| general_G_05-C10 | TEST-FIRST | new guardrail | Predict-then-check before a tool call. People can be trained out of over-offloading; no direct LLM equal-token test is in the packet. | A16.05-K16, A16.04-K27 | C | H, OL | retrieval cost reported; predict-then-check not LLM-tested | Predict-then-check vs always-call vs never-call at equal tokens; promote only if calls fall without accuracy loss. | - |

## (d) What stays as is

- G10 reasoning text is not evidence (A12.10-K24, A16.03-K29).
- G2 revise only from real failing output (A19.02-K16, C08.06-K08, D03.04-K08).
- G3 unfitted pass and S7 counterexample search (C11.07-K25, D01.05-K12, A13.08-K10).
- G5 code selects; model judge hygiene (A10.10-K22, C07.01-K20, A19.02-K18).
- G7 pay-for-itself and equal-token discipline (A13.05-K22, C03.03-K32, C11.06-K26).
- G11 think briefly by default (C01.10-K16, A14.06-K10).
- G1 doubt only on a signal (C09.02-K07, C09.02-K11, D03.04-K08).
- 4b unstructured self-reflection and verbal-confidence stop (C08.06-K08, D02.08-K09).
- S1 input hygiene against suggestive cues (A20.06-K24).

## Notes

- Claims in packet: 132. Claims cited in this file: 72.
- Subfield DEEP.md files opened: none.
- A10.10-K22 has independent_sources 1 in the packet despite established status; treat Grove as human-only background for SC65, not strength A alone. Many self-correction numbers are one study family: count once. Dynamic Cheatsheet and several CoT comparisons are not compute-matched. Chunk only.
