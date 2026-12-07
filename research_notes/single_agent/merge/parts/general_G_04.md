# Part general_G_04: Guardrails (free-text verify tags)

Packet: `general_G_04.jsonl`. Claims read: 132 (132 established, 0 refuted). Fields covered: 32.
Current schema text for this part, in one or two sentences: G1-G12 already require doubt only on a signal (G1), revise from real output (G2), unfitted checks (G3), code selection and blind judges (G5), no debate (G9), reasoning text is not evidence (G10), brief thinking (G11), and equal-token payback (G7). Section 4b already bans slow-down prompts, unaided self-reflection, bias checklists, ACH, debate, and verbal-confidence stop rules.

## (a) What the evidence says

### A1. Intrinsic self-correction without an outside signal does not help and often hurts; gains need a tool, test or oracle.
- Evidence: GPT-3.5 CommonSenseQA 75.8 to 38.1; GPT-4 GSM8K 95.5 to 91.5 to 89.0 (same result: E06.01-K25, E06.07-K18, E06.09-K08, E09.02-K11, E09.04-K11, E10.01-K07, E12.01-K14, E12.05-K10, E14.02-K27, E16.10-K28, F02.01-K04, A04.05-K06, A05.10-K17). With oracle: GPT-3.5 GSM8K 75.9 to 84.3; GPT-4 95.5 to 97.5 (A04.05-K06). Sound verifier: Blocksworld 40/100 to 88/100 vs LLM verifier 55/100 (E16.10-K28). Game of 24: self-critique 5 to 3%; sound verifier 36%; verifier plus re-sampling k=25 42% (E06.07-K18, E06.07-K28). CRITIC tool vs no-tool: HotpotQA F1 52.9 vs 46.1 vs CoT 42.8 (E10.01-K07, E12.05-K13). LLM-diagnostic repair broke 11.8% correct vs 1.3% for conflict-based DRAGO (E08.06-K07). 2026 (E10.01-K07): five models gained on average (SAT Haiku 4.5 75.64 to 93.59); gain tracked verifiability (rho 0.65) not baseline (rho 0.05); still up to 13.25% right-to-wrong.
- Type: OL, FM. Compute: equal responses for debate vs SC in E06.07-K18 and E14.02-K27; others not compute-matched.
- Bearing on the schema: supports G2, S5, and 4b; do not lift the ban; scope revisits by checkability (SC48).

### A2. Models cave under social pressure and fallacious persuasion; a verified answer needs a re-check gate.
- Evidence: "Are you sure?" drops accuracy up to 27% (Claude 1.3); flips 32% (GPT-4) to 86%; FlipFlop 10 LLMs flip 46% and lose 17% accuracy; BrokenMath GPT-5 sycophantic on 29% (E06.09-K09). Fallacious vs sound: GPT-3.5 17% vs 10%, GPT-4 56% vs 37%; Llama-3.1 LFR@3 59.75% to 77.17% by size (D05.09-K11). Qwen3-32B flips 12.0% think vs 30.1% no_think (F03.08-K19). Scale raises sycophancy (+19.8% 8B to 62B) (F03.02-K08). Debate flips correct to wrong more than the reverse (F02.04-K10). SC beats debate at equal responses 88.2 vs 83.0 (E14.02-K27).
- Type: OL, FM. Compute: E14.02-K27 equal responses; pushback arms not compute-matched.
- Bearing on the schema: supports G9; extend G2 toward hold-verified-answer-against-pushback (E06 DEEP §7).

### A3. Written reasons are not causes; probes and self-reports are not use or truth.
- Evidence: Turpin: 1 of 426 biased explanations mentioned the bias; accuracy fell up to 36.3 points GPT-3.5 (D06.10-K01, F02.08-K07). Claude 3.7 verbalises hint use 25%, DeepSeek R1 39%; RL reward hacks under 2% in 5 of 6 environments (F02.01-K24). CCS falls to 50% with distractors; LLaMA-30B 50-57% (D06.01-K10). Decodability is not use (D06.01-K03). Wait/reconsider 6.31% pooled (1.79% strict Aha) with lower accuracy 2.57% vs 16.44% (N=723,200) (A02.06-K15). Hints acknowledged about 25% (A02.07-K14).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports G10 and G1 (never count wait or stated Aha as progress).

### A4. LLM judges and novelty scores are weak; prefer code, run or retrieval checks.
- Evidence: Idea ranking 43-52% (chance 50%); author ranker 56.1% equals human agreement (E07.04-K15). 2024 novelty judges 45-53%; 2026 frontier 54-73% pairwise (best 72.6%); wording swings over 50 points (E14.08-K05). Blind review: LLM ideas 5.64 vs 4.84 novelty then lost 1.05 novelty and 1.88 effectiveness after execution (E15.02-K16). Materials MAE about 3 of 10 (E07.08-K12). Position consistency GPT-4 65.0%; order-swap flips 46.3% (E11.08-K11). Occasion noise: accuracy up to 15%; 7-17% of judge verdicts change (E11.08-K21). AI Scientist marked all 10 ideas novel; 24.0% of 50 papers judged plagiarism (E14.07-K24). Narrow checks only: Song r=0.85; UoT novelty 0.224 ns (F01.04-K14, F01.04-K19).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports G5 and G8; widen judge hygiene (order swap, cross-family).

### A5. External or code-run checks carry the gain; tool-free self-review often equals or loses to CoT.
- Evidence: CRITIC without search equals CoT on HotpotQA F1 46.1 vs 46.1 and loses 1.8 on GSM8K PoT (F02.05-K22). TabMWP +14 to +23 with interpreter; without tool, gains vanish or turn negative for text-davinci-003 (F02.08-K15). CRITIC cut hallucination 36% to 7%, wrongly altered about 10% correct (F02.09-K27). LLM-verifier false-negative 15.5% to 97%; 20.7% Game of 24 (E06.07-K28). Blind spot 64.5% across 14 models (E09.05-K19). GPT-4 plans about 12% executable; verifier lifts Blocks World to 82% (E12.05-K13, E17.05-K12). GPT-4 Blocksworld 34.3% (206/600); renamed-action 0-5 of 600 (F02.10-K04). GPT-5 JRA 0.68 vs evidence closure 0.21 and 0.15 (E08.04-K12).
- Type: OL, FM. Compute: not compute-matched (tool on/off, not equal-token best-of-N).
- Bearing on the schema: supports G2, G3, G5; name a trust order among checks (SC66).

### A6. Generic slow-down, awareness and bias-checklist prompts fail or backfire.
- Evidence: Cognitive forcing null in 76 doctors (2.8 vs 3.1 correct); delaying did not stop following biased AI (n=281, 373) (A03.05-K10). Awareness cut GPT-4 anchoring 0.250 to 0.105 but left framing worse (-0.405 to -0.470); bandwagon mitigation raised GPT-3.5 bias 0.524 to 0.955 (A03.06-K14, E18.08-K01). Self-debiasing over-corrects (Llama changed 40-52% of decisions) (E08.03-K15, A03.05-K13). SACD false-alarm 3-12 of 500 and wrong-bias-type 49-108 of 500 (A03.05-K24). ACH fails; coherentizing cut MAE .23 to .15 (E02.01-K05).
- Type: H, OL. Compute: not compute-matched.
- Bearing on the schema: supports 4b; do not add reminder checklists.

### A7. Extra reasoning and long chains can lower accuracy; prefer short parallel attempts where measured.
- Evidence: CoT lowers implicit statistical learning (o1-preview 57.7% vs GPT-4o 94.0%, -36.3 points) (E17.04-K21). Artificial grammar GPT-4o 87.5 to 64.4 with CoT (A09.09-K08). CoT gains concentrated in symbolic/math/logic (+14.2, +12.3, +6.9); other categories about +0.7 (A09.09-K25). Missing-premise answers 2 to 4 times longer (E06.04-K17). Extra thinking tokens did not reduce bias (Delta +0.031, p=.157) (E18.04-K19).
- Type: FM, OL. Compute: not compute-matched.
- Bearing on the schema: supports G11; rationale optional by task class.

### A8. Disconfirming tests raise rule discovery; confirmation bias is common.
- Evidence: Success correlates with disconfirming tests (11 settings); Think-in-Opposites helps in all 11; gains significant for thinking models only (E02.01-K14). Prompt interventions raise rule discovery 42% to 56% (E09.02-K12; same result as schema S7). Dual-Goal hurt non-thinking models (E02.01-K14).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports S7 counterexample search and G3; do not revive ACH (4b).

### A9. Surface content, anchors and distractors move answers; hygiene beats checklists.
- Evidence: GPT-4 FOLIO 93.8 vs 74.1 counterfactual (A01.03-K25). GSM-NoOp up to 65.7 for Phi-3-mini; o1-preview -17.5; premise reorder GPT-4-turbo 94.1 to 85.0 (A02.09-K15). Adaptive distractors: 0.843 to 0.323 vs static GSM-IC 1.8% (A07.03-K17). Anchoring 22% to 61%; wrong suggestion cuts accuracy up to 27%; knowledge-enhancement made anchoring worse 34.7 to 50.5% (A07.03-K19). Plausible anchors still move novel items; framing resistance about 0.80 (E04.09-K23). Format changes move accuracy by up to 76 points (A10.07-K15). Shift cipher GPT-4 51% high-prob vs 13% low (D06.02-K08).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports S1 input hygiene; no always-on bias checklist (4b).

### A10. Models often write a correct intermediate then abandon it; harvest and freeze checked candidates.
- Evidence: Over 70% of wrong responses contain at least one correct thought (E06.04-K07). Plan adherence 22-45%; about 27.7% of stated steps dropped (F02.10-K07). Self-written ledger: 24 of 26 and 20 of 20 re-executions with step already DONE (F02.05-K21).
- Type: FM, OL. Compute: not compute-matched.
- Bearing on the schema: supports S4 harvesting; goes beyond toward endorse-or-reject before drop.

### A11. Several human-only or thin cues do not by themselves change a guardrail.
- Evidence: Classic framing d=0.5-0.6 (E04.09-K01); incidental anchors failed to replicate (d=0.04 vs 0.30) (E04.09-K02). Human certainty/loss-aversion (A03.03-K01, A03.03-K09). Wargame escalation; persona did not steer (E10.06-K01, A10.10-K21). Far-transfer nulls in humans (A10.06-K01). Working capacity 3-5 chunks is human (A08.08-K03). Underspecification detection bottleneck (best 84-89%) (E13.03-K24).
- Type: H, OL, FM, TH. Compute: not compute-matched.
- Bearing on the schema: design hints only; no new decided guardrail without an LLM equal-token win.

## (b) Conflicts

| # | Topic | Side A (ids) | Side B (ids) | More independent sources | Newer, larger or frontier-model side | Resolved as |
|---|---|---|---|---|---|---|
| 1 | Unaided self-correction always hurts | 2023-24 drops: CommonSenseQA 75.8 to 38.1; GSM8K 95.5 to 89.0 (E06.09-K08, E06.07-K18, F02.01-K04, A04.05-K06; same-result ids) | 2026: five models gained on average; gain tracks verifiability rho 0.65; still up to 13.25% right-to-wrong (E10.01-K07) | A more repeating claims but one study family; B newer frontier inside E10.01-K07 | B (2026). Rule applied: prefer newer frontier. | Keep G2 and 4b. Scope revise by checkability; never lift unaided revise (SC48; E10 DEEP §7). |
| 2 | Framing and bias resistance on current models | Classic framing d=0.5-0.6 (E04.09-K01); older models still biased (A01.04-K14, E04.09-K23) | Reasoning models often framing-invariant; resistance about 0.80 (E04.09-K23, E18.04-K19) | A for human metas; B has 2025-26 LLM | B for always-on framing check | No default framing checklist (4b). Probe our base before adding a reframe step. |
| 3 | Debate or multi-draft consensus as a fix | Extra samples help under a verifier (Game of 24 k=25 at 42%) (E06.07-K18) | Debate flips correct to wrong; SC beats debate at equal responses 88.2 vs 83.0 (E14.02-K27, F02.04-K10, D05.09-K11) | B has more independent LLM sources on harm | B | Keep G9 and 4b. Prefer more samples plus code check, not debate. |

## (c) Proposed changes

| # | Action | Target | Proposed wording | Claim ids | Strength | Evidence type | Compute | Equal-token test that must pass | SC row |
|---|---|---|---|---|---|---|---|---|---|
| general_G_04-C1 | CHANGE | G2 | Revise only from a real failing output or tool error located by code. Never start a self-edit from doubt alone. Ungated self-correction lowers accuracy (GPT-3.5 CommonSenseQA 75.8 to 38.1; GPT-4 GSM8K 95.5 to 89.0); on 2026 models gate any no-tool revise by checkability. | E06.01-K25, E06.07-K18, E06.09-K08, E08.06-K07, E09.04-K11, E10.01-K07, E16.10-K28, F02.01-K04, A04.05-K06, A04.05-K07 | B | OL, FM | equal responses on debate arms; self-revise arms not compute-matched | No revise vs self-revise vs tool-gated revise vs best-of-N at equal tokens; keep tool-gated if net wrong-to-right rises. Split by checkability. | SC34 |
| general_G_04-C2 | CHANGE | G2 / S8 | A challenge or Are you sure turn may trigger a code re-check of a verified answer; the answer changes only if that check fails, never on the challenge alone. | E06.09-K09, D05.09-K11, F03.08-K19, F03.02-K08, F02.04-K10 | B | OL, FM | not compute-matched | Free reply to pushback vs re-verify-before-flip vs best-of-N at equal tokens; keep if regressive flips fall without losing progressive fixes. | SC48 |
| general_G_04-C3 | NOT-TO-ADD | 4b | Unaided self-review or Are you sure loops; generic slow-down awareness or bias checklists; ACH matrix; free-form debate as a verifier; mid-trace wait or stated Aha as a progress or pass signal; LLM novelty or idea scores as a gate. | E06.09-K08, E06.09-K09, A03.05-K10, A03.06-K14, E18.08-K01, E02.01-K05, E14.02-K27, F02.04-K10, A02.06-K15, E14.08-K05, E15.02-K16 | A | H, OL, FM | matched (responses) for SC vs debate; others not compute-matched | Each banned idea vs code-gated alternative vs plain sampling at equal tokens; ban stays unless the idea wins both directions. | SC69 |
| general_G_04-C4 | CHANGE | G5 | If a model judge is used: evaluate in both orders; hide authorship majority and proposed answers; length-normalise; prefer another model family. A judge may order candidates; it never certifies a pass when a code or run check exists. | E11.08-K11, E11.08-K21, E07.04-K15, E07.08-K12, E14.08-K05, F01.04-K14, F01.04-K19 | B | OL, FM | not compute-matched | Single-order same-family vs both-orders other-family vs code check at equal tokens; keep rules that cut flips without losing accuracy. | SC37 |
| general_G_04-C5 | CHANGE | G8 | Novelty is decided by running or by measured distance to retrieved priors, never by an LLM novelty score (pairwise often near chance; wording swings over 50 points; idea-stage novelty can reverse after execution). | E14.08-K05, E15.02-K16, E14.07-K24, E07.04-K15 | B | OL, FM | not compute-matched | LLM-novelty select vs execution-or-distance select vs best-of-N at equal tokens; keep run-based if useful distinct candidates rise. | SC60 |
| general_G_04-C6 | CHANGE | G10 | Decide from outputs and checks, never from what the reasoning claims. Biased explanations rarely name the bias (1 of 426); hint verbalisation often under 40%; wait or Aha tokens are not progress (2.57% vs 16.44%). | D06.10-K01, F02.01-K24, F02.08-K07, A02.07-K14, A02.06-K15, D06.01-K10 | B | OL, FM | not compute-matched | Trace-trusted stop vs output-check stop vs best-of-N at equal tokens; keep output-check if accuracy holds. | - |
| general_G_04-C7 | ADD | G3 / S4 | Trust order among checks: executed code or tests first, then rule checks, then retrieval-grounded walk-through. A model's own walk-through never certifies a pass. Prefer a sound verifier over an LLM verifier (Blocksworld 88/100 vs 55/100). | E16.10-K28, E06.07-K28, F02.05-K22, F02.08-K15, E08.04-K12, E17.05-K12, F02.10-K04 | B | OL, FM | not compute-matched | Self-verifier vs sound or tool verifier vs more samples at equal tokens; keep if false accepts fall without large solve-rate loss. | SC66 |
| general_G_04-C8 | ADD | S4 | Harvest every distinct candidate from the trace; freeze an independently checked intermediate and require a failed check before dropping it. Over 70% of some wrong responses already held a correct thought. | E06.04-K07, F02.10-K07, F02.05-K21 | C | FM, OL | not compute-matched | Plain final-answer vs harvest-and-freeze at equal tokens; keep if recoveries rise without more right-to-wrong flips. | - |
| general_G_04-C9 | CHANGE | G11 | Cap single-chain length by mode. Prefer several short independent attempts. Make rationale optional by task class: CoT can cut accuracy on implicit-learning and distractor tasks while helping symbolic math. | E17.04-K21, A09.09-K08, A09.09-K25, E06.04-K17 | B | FM, OL | not compute-matched | Rationale on vs off vs parallel short attempts at equal tokens per task class; keep the class rule only where measured. | - |
| general_G_04-C10 | TEST-FIRST | S1 / G | On our base only: strip-irrelevant or opposite-frame restatement when distractor or framing flip rate is high; skip if resistance is already about 0.80. | A01.03-K25, A02.09-K15, A07.03-K17, A07.03-K19, E04.09-K23, E04.09-K01 | C | OL, FM, H | not compute-matched | Plain vs strip-or-reframe vs best-of-N at equal tokens on novel distractor twins; add only if flips fall and accuracy holds. | - |

## (d) What stays as is

- G1 doubt only on a signal; never on a wait token (A02.06-K15, F02.01-K06).
- G2 revise only from real output; S5 at most 2 rounds (E06.01-K25, E08.06-K07, E10.01-K07).
- G3 unfitted check (A02.09-K15, E08.04-K12).
- G5 code selects; blind judges (E11.08-K11, E07.08-K12).
- G8 novelty by running (E15.02-K16, E14.08-K05).
- G9 no debate (E14.02-K27, F02.04-K10, D05.09-K11).
- G10 reasoning text is not evidence (D06.10-K01, F02.01-K24).
- G11 think briefly (E17.04-K21, A09.09-K25).
- S7 counterexample search (E02.01-K14, E09.02-K12).
- Section 4b bans on slow-down, unaided self-reflection, bias checklists, ACH, debate, verbal-confidence stop (A03.05-K10, E18.08-K01, E02.01-K05).

## Notes

- Claims in packet: 132. Claims cited in this file: 80.
- Subfield DEEP.md files opened: `E10_sensemaking/.../01_data_frame_theory_and_frame_activities` §§7,9; `E06_mathematical_problem_solving/.../09_beliefs_and_affect` §§7,9.
- Self-correction numbers (75.8 to 38.1; 95.5 to 89.0) recur across many ids; counted as one study family. E10.01-K07 updates 2026 scope without lifting G2 or 4b.
- Packet is verify-tagged; most rows confirm G2/G5/G8/G9/G10/4b. Strength stays B or C until our equal-token run.
- Human-only rows under A11 do not drive decided changes.
