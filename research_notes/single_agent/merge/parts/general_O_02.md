# Part general_O_02: Sample-select and verify operators (chunk)

Packet: `general_O_02.jsonl`. Claims read: 126 (126 established, 0 refuted). Fields covered: 51.
Current schema text for this part, in one or two sentences: O1-O8 are Polya-style moves at S6 or open mode. Sampling, selection and verification live in S3–S8 and G4, G5, G9, G11; 4b already bars debate and unaided self-reflection. This chunk is free-text operator evidence not mapped to one O id.

## (a) What the evidence says

### A1. Wide sampling plus a reliable external checker scales; majority vote and reward models plateau without one.
- Evidence: SWE-bench Lite 15.9% (1 sample) to 56% (250 samples) with unit tests (E17.04-K07). MATH Llama-3-8B: majority or reward-model selection 40.50% to 41.41% from 100 to 10,000 samples while coverage rose 82.9% to 98.44% (F03.04-K31, C01.08-K23; same result). GPT-4o ProofNet# 31.0% to 45.1% (50 samples, type-check); Llemma 7B BEq+ 4.11% to 40.54% (n=1 to 1000) (C06.09-K03). PlanSearch LiveCodeBench pass@200 Claude 3.5 Sonnet 55.6 to 77.0 with a checker (E17.04-K20).
- Type: OL, FM. Compute: not compute-matched for most curves; E17.04-K20 says compute-normalised plots agree with equal-attempt plots.
- Bearing on the schema: supports S3 many draws, S4 harvest, S7 code select, G5, G8.

### A2. Debate, critique and same-model self-repair do not beat sampling plus majority vote at matched response count.
- Evidence: GSM8K self-consistency 82.5/85.3/88.2 (3/6/9) vs debate 83.2/83.0; resampling at n=15 matched critique; code repair at equal budget 1.05x and 0.97x pass@k (E13.07-K08, B03.01-K20; same result). Multi-Persona won 0% vs CoT; ChatEval and AgentVerse about 15%; best case +0.85% (D01.09-K13). Du et al. gains shrink against self-consistency; token-matched 2026 FRAMES/MuSiQue single 0.418 vs debate 0.388 at 1000 tokens (F02.01-K05). Debate failure modes: modal adoption up to 85.5%, correct answers destabilised up to 70.0%, oracle gap up to 32.3 pp, at 2.1 to 3.4x self-correction tokens (A17.08-K23). Plain debate is a martingale (A16.05-K20). Same: A16.08-K24, A17.09-K18.
- Type: OL, FM. Compute: matched (calls) E13.07-K08, B03.01-K20; matched (tokens) F02.01-K05 2026 arm; else not.
- Bearing on the schema: supports G9 and 4b; do not add a debate operator.

### A3. Averaging several independent short samples cuts noise; self-consistency is the baseline arm.
- Evidence: CoT PaLM-540B GSM8K 17.9 to 56.9; self-consistency +17.9; SC 82.5/85.3/88.2 at 3/6/9 (C01.03-K15, B02.10-K07; same result). Sample-and-vote GSM8K +12 to +24%; SVAMP +11.0, AQuA +12.2, StrategyQA +6.4, ARC-c +3.9 (E18.10-K12). Forecasting Brier .1182 single vs .1140 mean of 10; diminishing returns after about 5 (E03.02-K24). 12-model LLM crowd Brier 0.20 vs human 0.19 (A17.04-K18, E02.03-K18, E02.09-K12, E18.10-K14; same result). Mean vs median barely differ (spread 0.0007 Brier) (E03.06-K06). Sampling consistency lifts GSM8K AUROC 54.8% to 92.7% (C03.09-K04, E03.10-K04; same result). Disagreement routing 61.3 to 75.8 (Qwen3-8B, cap 6) (E13.07-K21). Repeat noise 7-17% (E11.08-K13).
- Type: OL, FM. Compute: not compute-matched (linear sample cost); often match sample count, not tokens.
- Bearing on the schema: supports S3 parallel attempts, G4, G5, G11.

### A4. Within one question, shorter sampled chains are more often correct; short-m@k can match majority with fewer tokens.
- Evidence: GPQA-D 69.1 vs 57.6 LN-Super-49B; up to 34.5 points; short-m@k matches majority with up to 40% fewer tokens; gap holds in every difficulty tercile (easy 5.3k correct vs 11.1k wrong; hard 12.4k vs 16.8k) (C01.10-K07). Reflections take 16.8-47.8% of tokens for 1.4-3.5% accuracy; over 90% confirmatory; wrong-to-right under about 2% (C01.08-K21, E06.04-K10; same result).
- Type: FM, OL. Compute: matched (tokens) for short-m@k vs majority (C01.10-K07).
- Bearing on the schema: supports G11; argues against long verify-by-reflection.

### A5. Code-side expected-information probe selection beats letting the model pick the next question.
- Evidence: At equal GPT-4 tokens (about 4.6k), Pruned UoT 48.1/88.4/63.2 vs CoT-SC 32.6/37.6/42.5 (C03.01-K19). UoT +38.1% relative; BED-LLM +37.4 points on 20 Questions (C09.10-K19, E08.06-K20, E08.06-K11; same result). UoT GPT-4 closed-set 71.2/37.5/97.0/88.0/67.3 vs direct 50.5/30.5/91.3/72.3/43.7; ACTMED halves tests at equal accuracy (C09.07-K07). Random proposer reranked by information gain matches LLM proposer (6.55 vs 6.55 at 10 candidates) (C09.06-K18). Reasoning models pick best of own candidates in only 19-36% of turns; QuestBench near 40-50% vs depth-10 search 99.8% (C09.06-K23). Wrong heuristic costs at least 30% and sometimes over 250% extra queries (C09.10-K01, E08.06-K05). Zero-information questions 18.5% and 14.6% (C09.07-K10). Half-split needs single fault, linear chain, equal cost (E08.04-K04, E08.04-K05).
- Type: OL, FM, TH. Compute: matched (tokens) for C03.01-K19; else mostly not. Many EIG scores are LLM-simulated.
- Bearing on the schema: goes beyond O1-O8; supports G5 and S7. DEEP §7: add code-scored probes; TEST-FIRST vs thinking models.

### A6. One model's samples are homogeneous; temperature and persona are weak levers; conditioning on prior answers raises diversity.
- Evidence: Cross-model similarity 71-82%; temperature and creativity prompts help little; showing previous answers lifts diversity toward human level (C04.06-K10). Within-prompt similarity 0.82 across 42 models; 61.2% of pairs above 0.8 under min-p (A09.09-K10, A09.02-K21). "Be creative" raises originality .711 to .754 but not the diversity gap (B01.10-K12). Temperature is a weak lever; prompt structure raises diversity more (B01.01-K15). Persona 2.4 pp vs model 4.8 pp (E17.02-K05). Of 4000 seed ideas only about 200 non-duplicate (D07.02-K12). Behaviour descriptor must be goal-aligned or search slows (C04.06-K03).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports G4 and S3 open-mode history.

### A7. Verify and revise only with an outside signal; same-model re-check is confirmatory or harmful.
- Evidence: Without oracle GPT-3.5 CommonSenseQA 75.8 to 38.1; GPT-4 GSM8K 95.5 to 89.0; with oracle GPT-3.5 75.9 to 84.3 and GPT-4 95.5 to 97.5 (C01.08-K21, A07.09-K19, E01.05-K25, D06.08-K10; same result). Blocksworld GPT-4 40% none, 55% LLM verifier (38 of 45 invalid plans called valid), 88% sound verifier; Game of 24 self-critique 3% vs sound verifier 36-38% (A04.07-K26, C02.08-K08, E12.06-K26, F02.10-K05; same result). Unit-test self-debug up to +12; plain pass/fail can hurt Codex MBPP 61.4 to 57.6 (A20.05-K14). Model-only graph-colouring verifier accepted 2 of 100 optimal colorings (E10.01-K26). Factored CoVe precision 0.17 to 0.36; FactScore 63.7 to 71.4 (E02.03-K24). Checker false-pass: 11.3% flaky SWE-bench Lite suites (C01.08-K23). GSM-HARD CoT 20.1 vs PAL 61.5 (F02.08-K02).
- Type: OL, FM. Compute: not compute-matched for most; B03.01-K20 matched (calls).
- Bearing on the schema: supports G2, G5, S5, S8 and 4b.

### A8. Counterexample and opposite-test prompts raise rule discovery; ACH does not.
- Evidence: Counterexample prompts raised discovery from 42% to 56% across 11 LLMs; Think-in-Opposites helped in all 11 settings; Dual-Goal in 8 of 11 (D01.10-K07, E05.09-K20, E10.01-K10; same result). FalsifyBench strongest reasoning models 68-75% vs instruction-tuned 33-41%. Humans: opposites step 78.33% vs 38.33% vs 36.66% (N=180) (E10.01-K10). ACH training did not change preference for exonerating questions (E10.07-K10).
- Type: OL, FM, H. Compute: not compute-matched.
- Bearing on the schema: supports S7 counterexample search; ACH stays in 4b.

### A9. Formalise-then-solver helps on many logic benches but translation is the weak link.
- Evidence: GPT-4 ProofWriter 52.67 to 79.66, FOLIO 69.11 to 78.92, LogicalDeduction 71.33 to 87.63; PrOntoQA Logic-LM 83.20 below CoT 98.79; LINC did not beat CoT on FOLIO (McNemar p = .58) (A01.08-K09). Translation 96.67% yet final only 77.78 to 83.33; GPT-3.5 gained nothing (A01.03-K37). Z3 alone 97.6% invalid / 52.2% valid; as tiebreaker all 11 wrong overrides rejected valid syllogisms (A01.04-K24). Parse-then-check 100% on templated SemEval-2026 items (A01.08-K33). Logic-LM AR-LSAT 43.04 vs CoT 35.06 (D05.04-K13). Informalisation easier than formalisation (76% vs 25%; 62.3% vs 13.4%) (C06.09-K06).
- Type: OL. Compute: not compute-matched.
- Bearing on the schema: TEST-FIRST conditional operator only.

### A10. Top-1 lags top-k; models generate the right idea more often than they rank it first.
- Evidence: CPC top-1 29.2% vs top-10 59.1%; 52% vs 78.3% (E01.09-K15). Vote+prob recovers only part of the oracle gap (Phi-4 TruthQuest 49.0 to 57.3 vs oracle 82.9) (A02.04-K10). Augmented-view selection 8B 44.5% to 71.6% (C11.09-K12). Complementary methods: AlphaGeometry 25/30, Wu+AG 27/30, HAGeo 28/30 (E06.01-K21).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports S4 harvest and S7 code select over model ranking.

### A11. Layered aggregation sometimes beats a single model; free debate among mixed small models can hurt; format is unsettled.
- Evidence: MoA 65.1 vs GPT-4o 57.5; judge selection 0.929 vs single Opus; free multi-round debate among mixed small models up to -12 MMLU; MoA synthesis lost once (0.179) (A17.09-K10). Heterogeneous proposers beat copies in some reports (61.3 vs 56.7; 91% vs 82%) though one contradicts K12 (D01.09-K11). Ensembles help agents (SD 0.092) but not base GPT-4o (0.218 vs 0.210); 2026 tournament aggregation did not beat the best single (E02.09-K12, E17.06-K11).
- Type: OL, FM. Compute: not compute-matched; no one-team cross-format test (A17.09-K10).
- Bearing on the schema: mixing conflict open; G9 bars debate as default.

### A12. Several claims have little or no bearing on named operators for this agent.
- Evidence: Crow water tests (A18.10-K08); correspondence bias (A19.03-K03); RSA (C03.07-K03); delayed JOLs (A04.03-K02); pretesting (A05.03-K15); RL hint dosage (A05.09-K14, A05.09-K24); Reversal Curse (A06.08-K13); VLM congruency (A07.05-K12); noun-noun construals (A09.04-K05); case-study proposals (D07.08-K03); fallacy F1 (D05.09-K14); market-price edge (E03.08-K29); TMR (B04.04-K10); learning-progress curricula (C07.06-K06); Weitzman/Pandora (C12.10-K01).
- Type: H, TH, SIM, OL. Compute: not compute-matched.
- Bearing on the schema: do not force an operator from these.

## (b) Conflicts

| # | Topic | Side A (ids) | Side B (ids) | More independent sources | Newer, larger or frontier-model side | Resolved as |
|---|---|---|---|---|---|---|
| 1 | Debate or MoA vs sample-and-vote | Vote or single wins at matched calls/tokens (E13.07-K08, B03.01-K20, F02.01-K05, D01.09-K13, A16.05-K20) | MoA 65.1 vs 57.5; some hetero gains (A17.09-K10, D01.09-K11) | A (4+ fields) | A (2026 token-matched) | A for default; MoA open as format not debate |
| 2 | Formalise-then-solver | Gains on ProofWriter FOLIO LogicalDeduction (A01.08-K09, D05.04-K13) | PrOntoQA below CoT; weak translation; Z3 invalid bias (A01.08-K09, A01.03-K37, A01.04-K24) | A slightly | neither frontier-matched | open; only when translation is reliable |
| 3 | Mix models for diversity | Cross-model similarity 71-82%; persona weak (C04.06-K10, E17.02-K05) | Heterogeneous panels beat copies in some reports (D01.09-K11, A17.09-K10) | roughly equal | unsettled | open for open-mode; G4 for single-answer |
| 4 | Sampling consistency as confidence | GSM8K AUROC 54.8 to 92.7 (C03.09-K04, E03.10-K04) | Weak on open-ended MMLU (C03.09-K04) | equal | arithmetic clearer | domain-conditional |
| 5 | Aggregate many judgments | Aggregation approximates experts in two studies (E17.06-K11) | 2026 frontier tournament did not beat best single (E17.06-K11) | equal | B (2026 frontier) | prefer B by newer-frontier rule |

## (c) Proposed changes

| # | Action | Target | Proposed wording | Claim ids | Strength | Evidence type | Compute | Equal-token test that must pass | SC row |
|---|---|---|---|---|---|---|---|---|---|
| general_O_02-C1 | NOT-TO-ADD | 4b | Debate, multi-persona critique or same-model argue-to-agree as an operator. Prefer independent samples plus a code vote. If any debate arm is tested, log answer entropy and stop on collapse. | E13.07-K08, B03.01-K20, F02.01-K05, D01.09-K13, A17.08-K23, A16.05-K20, A16.08-K24 | A | OL, FM | matched (calls); matched (tokens) | Debate or critique vs N independent samples plus code vote vs plain sampling, equal total tokens. Keep 4b unless debate wins. | - |
| general_O_02-C2 | ADD | new operator / S3-S7 | Sample-then-check [S]: when a runnable check exists, draw many short independent attempts and let code select by the check. Without a check, majority is only a hint (G4) and plateaus. | E17.04-K07, E17.04-K20, C06.09-K03, F03.04-K31, C01.08-K23, A09.09-K24, E18.10-K12 | B | OL, FM | not compute-matched | N short samples plus verifier vs one long chain vs best-of-N without verifier, equal tokens. Keep if sample-then-check wins. | - |
| general_O_02-C3 | ADD | new operator / S7 | Probe by code score [S]: model proposes about 5 to 10 candidate probes; code scores by expected split or probability per cost over the live hypothesis list and picks one. Never ask the model which probe is best. | C09.07-K07, C09.06-K18, C09.06-K23, C09.10-K19, E08.06-K20, E08.06-K11, C03.01-K19, C09.10-K01, E08.04-K04, E08.04-K05 | B | OL, FM, TH | matched (tokens) for C03.01-K19; else not | Code-scored EIG or half-split vs model-picked probes vs CoT-SC, equal tokens on closed-set diagnosis. Keep if code score wins. | SC24 |
| general_O_02-C4 | NOT-TO-ADD | 4b | Same-model re-check, Wait-extend or reflection-as-verify with no tool, test or oracle. Revise only from code-located failing output or tool feedback (G2). | C01.08-K21, E06.04-K10, A07.09-K19, E01.05-K25, E10.01-K26, A04.07-K26, E12.06-K26, B03.01-K20 | A | OL, FM | matched (calls) | One pass vs forced re-check vs tool-checked revise vs N samples plus vote, equal tokens. Report right-to-wrong flips. | SC48, SC35 |
| general_O_02-C5 | CHANGE | G11 / S3 | Prefer several short independent attempts over one long chain. Within one item, shorter correct chains beat longer ones; short-m@k may match majority with fewer tokens. | C01.10-K07, C01.03-K15, E18.10-K12, E06.04-K10 | B | FM, OL | matched (tokens) | short-3@k vs majority vote vs one long chain, equal tokens. Keep if short arm ties or beats. | SC35 |
| general_O_02-C6 | ADD | S3 open mode | Diversify by conditioning [S]: in open mode, code may show prior answer directions and ask for an untried one. Do not use raw prior answers on single-answer items (G4). Temperature and persona are not diversity operators. | C04.06-K10, A09.09-K10, B01.01-K15, B01.10-K12, E17.02-K05, A09.02-K21 | B | OL, FM | not compute-matched | n temperature samples vs n sequential generations that see prior directions, equal tokens; measure distinct-approach count and solve rate. | SC73 |
| general_O_02-C7 | ADD | S7 / new operator | Falsify-test [S]: after a candidate rule, require one probe meant to break it. ACH matrices stay in 4b. | D01.10-K07, E05.09-K20, E10.01-K10, E10.07-K10 | B | OL, FM, H | not compute-matched | Dual-goal or opposite-test vs confirm-only vs ACH, equal tokens on 2-4-6 style tasks. Keep if falsify arm wins. | - |
| general_O_02-C8 | TEST-FIRST | new operator | Formalise-then-solver only when parse error rate is low and a held-out paraphrase check passes; treat solver-invalid as re-extract, not final answer. Fallback to sample-and-vote. | A01.08-K09, A01.03-K37, A01.04-K24, A01.08-K33, D05.04-K13, C06.09-K06 | C | OL | not compute-matched | FOL-to-solver vs CoT vs sample-and-vote, equal tokens; count translation failures separately. | - |
| general_O_02-C9 | NOT-TO-ADD | 4b | Temperature sweep, be-creative prompts or persona panels as the diversity operator. Prefer structure, prior-direction history or a goal-aligned behaviour axis. | B01.01-K15, B01.10-K12, C04.06-K10, E17.02-K05, A09.02-K21, C04.06-K03 | B | OL, FM | not compute-matched | Temperature or persona panel vs prior-direction diversify vs plain N samples, equal tokens. | SC69 |
| general_O_02-C10 | ADD | S8 / O-check | Factored check [S]: when verifying open claims, check atomic claims in separate calls. Prefer tool or execution feedback over fluent story consistency. | E02.03-K24, E11.01-K15, F02.08-K02, E10.01-K26 | B | OL | not compute-matched | Joint review-your-answer vs per-claim independent checks vs tool check, equal tokens; count wrong flips. | - |

## (d) What stays as is

- G9 and 4b debate row (E13.07-K08, F02.01-K05, D01.09-K13, A17.08-K23).
- G4 independence; agreement is a hint (C04.06-K10, E11.08-K13, C03.09-K04).
- G5 code selects; model judges are weak rankers (E01.09-K15, C09.06-K18, A09.02-K24).
- G2 revise from failing output; 4b unaided self-reflection (C01.08-K21, A07.09-K19, E10.01-K26).
- G11 short parallel attempts (C01.10-K07, E06.04-K10).
- S3 open-mode history; S4 harvest; S7 counterexample already [E] (C04.06-K10, E01.09-K15, D01.10-K07).
- O1-O8 unchanged; these are sample/verify patterns, not Polya moves. 4b ACH (E10.07-K10).

## Notes

- Claims in packet: 126. Claims cited: 96.
- DEEP.md §7: C09 probing, C01 overthinking, A17 disputes. SC: SC24, SC35, SC48, SC73, SC69.
- Many curves not token-matched; Strength A uses matched arms. A12 unused as decided changes. Chunk only.
