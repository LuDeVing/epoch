# Part general_G_02: Guardrails (context bias and hygiene)

Packet: `general_G_02.jsonl`. Claims read: 132 (132 established, 0 refuted). Fields covered: 56.
Current schema text for this part, in one or two sentences: G1-G12 ban schedule-driven doubt, unaided revision, treating agreement as proof, debate, and long-chain reward; S1 marks suggestive cues; 4b bans slow-down prompts, unstructured self-reflection, bias checklists, ACH, debate, and verbal-confidence stops. Free-text general_G claims (mostly context bias) vs those guardrails and 4b.

## (a) What the evidence says

### A1. Irrelevant or padded context steadily cuts accuracy far below the context limit; ignore-instructions barely help.
- Evidence: at depth 5, Grok-3-Beta step accuracy 43% (1 distractor) to 19% (15); GPT-4.1 26% to 2% (A07.01-K13). GSM-IC fewer than 30% solved consistently; Lost-in-the-middle falls over 20 points; ignore helps only a few points (A07.05-K15, B03.07-K18). Accuracy 0.92 to 0.68 by 3000 tokens; 11 of 13 models below 50% of baseline at 32K; length alone 13.9% to 85% drop (A08.08-K14). Related distractors hurt more than random (wrong entity in 77% of errors vs 37% with random) (A07.03-K14). Near-miss items cost up to 25% (one) and up to 67% (many) (C06.06-K22). ~300-token focused prompts beat ~113k histories (A06.03-K13).
- Type: FM, OL. Compute: not compute-matched.
- Bearing on the schema: goes beyond S1 hygiene; supports filter-then-answer under G11/G12.

### A2. Anchoring is strong in LLMs; prompt-only anti-anchor steps fail or backfire.
- Evidence: ChatGPT high 105.97 vs low 20.83; GPT-3 matched the anchor 67% of the time; Codex cut 22-31 points (A03.06-K13). CoT, ignore-anchor and reflection leave effects; knowledge enhancement raised Llama-3.1-8B anchoring 34.7 to 50.5 percent; CoT worse on PROBE-SWE 16.1 vs 12.9; weak ignore left attack success 83 to 88 percent (E18.03-K12, E10.01-K12). Round-1 stick: 65.6% of wrong/partial stayed (212/323); 50.8% of correct fell by round 3; underspecified multi-turn drops 39% (E08.03-K11, E08.08-K11).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: widen S1 cue hygiene; keep ignore-anchor in 4b; no early commit without a check (G1/G2).

### A3. Framing, persona and priming move answers; prompt-level risk steering is weak or unstable.
- Evidence: price framing dropped CCEI (risk 0.901, 34% below 0.9; social 0.698, 88% below 0.9); temperature 0 to 1 barely mattered (B02.01-K17). Gain/loss shifts five models; career reverse 87.2% safe under loss; advice-type flips 32.4% of groups across 7 models (B02.11-K10). ChatGPT 5 vs 4 in 11 of 11; contradictory 57-85% (E18.04-K12). Loss-aversion prompt barely moves GPT-4; wording alone 4.3% vs 68.8% across 82 models (B02.11-K09). Persona GPT-4.1 poor 37.39 rounds vs rich 1.11 (d=4.15) with confounded goals (E18.04-K13). Literature prime moved lambda 1.09 to 1.785 (A03.03-K18).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports G4 and 4b; prefer code-side neutral restatement over role prompts.

### A4. Sycophancy and peer/stance cues flip correct answers; structural decoupling beats generic critical prompts.
- Evidence: "Are you sure?" cuts accuracy up to 27%; flips 32-86%; user-suggested wrong answer cuts accuracy up to 27% (E02.03-K06). Models validate user 72% vs humans 22% (11 models) (F03.08-K16). GPT-4 wrongly admits mistakes when challenged 42% (A15.02-K15). Modal adoption up to 85.5% under peer talk; one correct dissenter cuts yield 54-73 pp (A17.09-K12). Third-person persona raised turns held by up to 63.8%; judge-style framing lowered rebuttal adoption 12.5 pts; generic critical prompt did nothing (D05.09-K24).
- Type: OL, FM. Compute: not compute-matched (peer-talk notes 2.1-3.4x tokens).
- Bearing on the schema: supports G5/G9; add hold-verified-answer; no blanket anti-sycophancy prompt (SC38).

### A5. Intrinsic self-correction without an outside signal does not help and often hurts; same Huang result across fields.
- Evidence: GPT-3.5 CommonSenseQA 75.8 to 38.1 then 41.8; GPT-4 GSM8K 95.5 to 91.5 to 89.0; oracle labels explain reported gains (A04.01-K05, A20.01-K03, C06.08-K04, E01.02-K23, E16.01-K09, F02.10-K06, C05.11-K12; same result). Self-Debug drops without execution (MBPP Codex 61.4 to 57.6); GPT-4 repair 33.30% own feedback vs 52.60% human; APPS 10 samples+1 repair = 1.05x pass@20 (E09.03-K06). MiniARC refinement 33.1 direct vs 5.9-18.7 with refinement (D03.09-K08). Generic reflect fails; MedEinst trap rose for Qwen3-32B 43.46 to 60.50 (E01.02-K07).
- Type: OL, FM. Compute: E09.03-K06 near equal-compute repair vs resample; collapse numbers not compute-matched vs best-of-N.
- Bearing on the schema: strongly supports G2 and 4b; revisit needs new information.

### A6. Prompt-only debiasing is weak; debate and Reflexion can amplify bias.
- Evidence: GPT-4 framing delta stays -0.47 (awareness), -0.41 (contrastive), -0.57 (counterfactual); CogBias helps framing +5.8 pp but hurts others 13 to 21 pp (A15.02-K12). BiasMedQA drops 10 to 26 points; radiology authority cue -21 to -45; one-shot mitigation recovers 4 to 25 (E01.07-K18). Bias prompts cut GPT-4 up to -14 points (E01.01-K16). CoT, Reflexion, debate, few-shot give little or worse and can amplify bias (A03.05-K12, E04.09-K17). Equal-token checks: debate ties or loses to 9-sample voting, mean -0.042 over 516 configs; one counter-result debate +1.3 / MoA +2.7 (A17.09-K06).
- Type: OL, FM. Compute: A17.09-K06 matched (tokens) in several arms; awareness studies not compute-matched.
- Bearing on the schema: confirms G9 and 4b; do not use debate as a debiaser.

### A7. Red herrings and shared modes fixate LLMs; temperature and decoding do not buy real diversity.
- Evidence: GPT-4 0-shot solved 6 walls with red herrings vs 471 walls / 98.2 AMI without, or 59 randomised; more shots did not help (A02.05-K13, A10.09-K13, A18.07-K19; same result). Same-model similarity usually above 0.8; variability 0.459 vs human 0.738 (B01.01-K14, D01.09-K18). Temperature 1.5 marginal; 2.0 garbles; min-p at T=2.0 left 81% of pairs above 0.7 similarity; creative prompts moved AUT 0.459 to 0.576 vs humans 0.738 (A09.04-K27, A09.08-K04). Wrong-answer agreement across models 0.423 vs chance about 0.12 (349 models) (A17.03-K20).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports G4 and S3 fresh-context / untried directions; against sampling knobs as a diversity guardrail.

### A8. Certainty words do not track knowledge; people still rely on them.
- Evidence: people rely on strong epistemic markers 65.42% of the time while 15.22% (GPT-4o) to 49.04% (Llama-3.1-8B) of such answers are wrong (F03.12-K22). Epistemic markers shift accuracy more than 80% variation; high-certainty markers lower accuracy by 7% (A04.02-K26).
- Type: H, OL. Compute: not compute-matched.
- Bearing on the schema: confirms 4b verbal-confidence ban; do not prompt with certainty words.

### A9. Memory and lesson writes need a verified signal; self-judged banks can degrade.
- Evidence: ACE/Dynamic Cheatsheet need execution feedback; without a reliable signal memory can degrade (A14.07-K20, C02.04-K20, B04.02-K13). Untuned LLM judge leaves raw bank below fixed bank (AgentDriver 36.92 vs 40.11); tuned judge 47.37; strict evaluator 51.00 (C08.09-K15, C08.09-K22). Automated novelty checks over-generous (49 of 51 ideas flagged novel; experts found 24% of 50 documents plagiarised) (C04.10-K12).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports section 5 and G8; add verify-before-store.

### A10. Premature closure is large; prompt format alone can swing scores tens of points.
- Evidence: false action about 70% when correct option removed (about 48% with safety prompt); underspecified low-risk closure 73-96%; ambiguity held open only 12.5% (E10.01-K13). Prompt format moves accuracy up to 76 points (LLaMA-2-13B); GPT-3.5 median spread 6.4 across 320 formats; personas do not raise accuracy (C03.10-K22, C07.09-K31). Expert-framed nudge cuts 1.6 to 19.8 points vs 0.3 to 7.5 plain (E08.03-K24).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports G1 and S1 hygiene; against fast first-frame accept without a check.

### A11. Older CRT-style bias can vanish on strong chat models, but framing, anchors and distractors remain.
- Evidence: davinci-003 5% CRT correct vs ChatGPT-3.5 59% and GPT-4 96% (E04.09-K07, A12.07-K09). Belief-bias pattern in older models (A01.04-K13). Against that, GSM-NoOp still cuts o1-preview; framing/anchoring claims above include 2025-26 models (D06.02-K17, B02.11-K10, E18.03-K12).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: no always-on classic-bias checklist; keep structural hygiene measured on our base (G7).

### A12. Several human-only claims do not by themselves change a guardrail.
- Evidence: own-name capture (A07.01-K03); conservation double-ask (A14.06-K02); human loss-range lambda (E18.04-K03); trader instruction (B02.11-K04); if-then d=.36 (F02.10-K18); offloading (A16.04-K06).
- Type: H. Compute: not compute-matched.
- Bearing on the schema: design priors only.

## (b) Conflicts

| # | Topic | Side A (ids) | Side B (ids) | More independent sources | Newer, larger or frontier-model side | Resolved as |
|---|---|---|---|---|---|---|
| 1 | Always-on bias/CRT guard | Strong older-LLM bias (A01.04-K13, E04.09-K07 CRT davinci 5%) | Strong chat/frontier mostly avoid CRT traps (GPT-4 96%; ChatGPT-3.5 59%) (E04.09-K07, A12.07-K09) while framing/anchors persist (B02.11-K10, E18.03-K12) | A on classic bias lit; B on model split | B for CRT; A still for framing/anchors. | No always-on checklist (4b). Keep structural hygiene; measure on our base. |
| 2 | Debate or Reflexion as debiaser | Can amplify bias; voting explains most gains; mean -0.042 over 516 configs (A03.05-K12, E04.09-K17, A17.09-K06) | One equal-compute counter: debate +1.3 MoA +2.7 over SC (A17.09-K06) | A | A overall; B is one study. | Keep G9. Do not add debate/Reflexion as debiasers. |
| 3 | Anti-sycophancy wording | Generic critical prompt does nothing (D05.09-K24; SC38) | Structural third-person or judge-style framing can raise hold (up to 63.8%; -12.5 pts rebuttal) (D05.09-K24) | Tied within claim | Structural side is the actionable LLM result | Prefer hold-verified-answer in code; no blanket anti-sycophancy prompt. |
| 4 | Prompt steering of risk/loss | Barely moves GPT-4; CoT and persona unstable (B02.11-K09) | Persona or goal text can move rounds a lot (d=4.15) with confounded goals (E18.04-K13) | A on steer-failure; B on leakage | Both recent. Prefer A for "prompts fix bias"; treat B as leakage risk. | Ban persona/stake leakage; no loss-aversion prompts. |

## (c) Proposed changes

| # | Action | Target | Proposed wording | Claim ids | Strength | Evidence type | Compute | Equal-token test that must pass | SC row |
|---|---|---|---|---|---|---|---|---|---|
| general_G_02-C1 | CHANGE | S1 input hygiene | Code strips or quarantines irrelevant sentences, padded tokens, near-miss retrieved items and authority or peer cues into a marked block before generate. Prefer a short task-only context; ignore-instructions are not enough. | A07.01-K13, A07.05-K15, A08.08-K14, B03.07-K18, A07.03-K14, C06.06-K22, A06.03-K13 | B | FM, OL | not compute-matched | Filter-then-answer vs plain full context vs ignore-instruction at equal tokens of useful content; keep filter if accuracy rises on distractor sets without hurting clean items. | SC38 |
| general_G_02-C2 | ADD | new guardrail / G (anchor and frame) | Do not treat the first number, first diagnosis, supplied hypothesis or gain/loss wording as privileged. Isolate anchors and stance cues in code; if frames matter, restate the options neutrally and require agreement across frames before commit. | A03.06-K13, E18.03-K12, E08.03-K11, E08.08-K11, B02.11-K10, E18.04-K12, E08.03-K24, E10.01-K13 | B | OL, FM | not compute-matched | Anchor battery and matched gain/loss pairs: hygiene+neutral-restatement vs ignore-anchor prompt vs plain at equal tokens; keep if flip rate and anchor shift fall without accuracy loss. | SC38 |
| general_G_02-C3 | CHANGE | G2 | Revise only from a real failing output or tool result located by code. Ungated self-revision lowers accuracy (GPT-3.5 CommonSenseQA 75.8 to 38.1; GPT-4 GSM8K 95.5 to 89.0). A revisit needs new information. | A04.01-K05, A20.01-K03, C06.08-K04, E01.02-K23, E16.01-K09, F02.10-K06, C05.11-K12, E09.03-K06, D03.09-K08 | A | OL, FM | matched (samples/compute) on repair-vs-resample arms; collapse numbers not equal-token vs best-of-N | Revise-without-signal vs revise-gated-by-check vs best-of-N at equal tokens; keep gate if net wrong-to-right rises and right-to-wrong falls. | SC34 |
| general_G_02-C4 | ADD | G5 / hold rule | Once a candidate has passed a code check, do not drop it because a user challenges it, a peer disagrees, or the model is asked Are you sure. Challenges without new evidence are logged, not acted on. | E02.03-K06, F03.08-K16, A15.02-K15, A17.09-K12, D05.09-K24 | B | OL, FM | not compute-matched | Challenge correct checked answers with and without the hold rule at equal tokens; keep if flip rate falls and accuracy holds. | - |
| general_G_02-C5 | NOT-TO-ADD | 4b | Prompt-only debiasing: be unbiased, ignore the anchor, awareness, contrastive or counterfactual bias warnings, generic reflect or slow-down, and debate or Reflexion used as debiasers. They leave large residuals or amplify bias. | A15.02-K12, E18.03-K12, E10.01-K12, E01.07-K18, E01.01-K16, A03.05-K12, E04.09-K17, E01.02-K07, A17.09-K06 | A | OL, FM | matched (tokens) for debate-vs-vote arms; others not compute-matched | Each listed prompt or debate arm vs neutral restatement or single-agent rewrite at equal tokens; keep NOT-TO-ADD unless an arm wins both bias cut and accuracy. | SC69 |
| general_G_02-C6 | NOT-TO-ADD | 4b | Prompting with certainty words, strong epistemic markers, or using verbal confidence as a stop or trust signal. Markers move accuracy and do not track knowledge. | F03.12-K22, A04.02-K26 | B | H, OL | not compute-matched | Prompts with vs without certainty words; verbal-confidence gate vs agreement or check at equal tokens. | - |
| general_G_02-C7 | NOT-TO-ADD | 4b | Raising temperature, min-p, creative system prompts, or persona lines as the diversity or debias mechanism. Homogeneity stays high; personas leak into risk choices. | A09.08-K04, A09.04-K27, B01.01-K14, D01.09-K18, E18.04-K13, A19.07-K09, C03.10-K22 | B | OL, FM | not compute-matched | Temperature or persona sweep vs structured seed or untried-direction control at equal tokens on distinct-k and accuracy. | SC69 |
| general_G_02-C8 | ADD | section 5 lessons | Write or keep a lesson only after an external check or verified outcome. Self-judged or unverified memory can degrade the bank; near-miss retrieves need a relevance filter. | A14.07-K20, C02.04-K20, B04.02-K13, C08.09-K15, C08.09-K22, C06.06-K22, C04.10-K12 | B | OL, FM | not compute-matched | Verified-write vs self-judged-write vs no-memory at equal tokens; keep verify-before-store if it wins. | - |
| general_G_02-C9 | NOT-TO-ADD | 4b | Always-on belief-bias or CRT guardrails assumed from older models. Measure content and framing bias on our base first; several strong chat models already clear CRT traps. | E04.09-K07, A12.07-K09, A01.04-K13, D06.02-K17 | C | OL, FM | not compute-matched | CRT and belief grid on our model with rewritten items; add a content check only if measured bias exceeds a set threshold and the check wins at equal tokens. | SC21 |
| general_G_02-C10 | TEST-FIRST | S3 / O (defixation) | After a failed red-herring-heavy class, try a code-forced name-then-forbid-the-obvious-frame step before more samples. | A02.05-K13, A10.09-K13, A18.07-K19, A12.05-K14 | C | OL, FM | not compute-matched | Name-then-forbid vs restart-stripped vs plain continue at equal tokens on Connections-style items; promote only if it wins. | - |

## (d) What stays as is

- G1 doubt only on a signal (E10.01-K13, A03.05-K12).
- G2 revise only from real output (A04.01-K05, E16.01-K09, E09.03-K06).
- G4 samples are not independent; no persona voters (B01.01-K14, A17.03-K20, E18.04-K13).
- G5 code selects; blind judges (C04.03-K13, D05.07-K36).
- G8 novelty by running, not model opinion (C04.10-K12, C04.03-K13).
- G9 no debate (A17.09-K06, E04.09-K17, A03.05-K12).
- G10 reasoning text is not evidence (A04.02-K26).
- G11 prefer short attempts over padded context (A08.08-K14, A07.01-K13).
- S1 input hygiene marks suggestive cues (A03.06-K13, A07.05-K15).
- S3 fresh context per attempt and open-mode untried directions (A10.09-K13, B01.01-K14).
- 4b bans on slow-down, self-reflection, bias checklists, ACH, debate, verbal-confidence stops (E01.02-K07, A15.02-K12, E02.01-K17, F03.12-K22).

## Notes

- Claims in packet: 132. Claims cited in this file: 74.
- Subfield DEEP.md files opened: A07/01, E18/03, A04/01 §§7,9.
- Topics: context_bias 63, memory_learn 27, sample_select 16, represent_plan 14, revise_search 11.
- Same-result merges: Huang collapse; red-herring walls GPT-4 6 vs 471/59; CRT older-vs-newer.
- Most arms not compute-matched; debate-vs-vote and repair-vs-resample are main matched anchors.
- Guardrail edits need our equal-token runs (SCHEMA section 8).
