# Motivation and test performance: what we don't know and should test
*Candidates for the schema that are not established. Nothing here goes into SCHEMA.md until its test passes. Source: DEEP.md, claims.jsonl, critique.md in this folder.*
## Test before adding
| ID | What we don't know | If it works, we add | Schema part | Evidence so far | Test (arms at equal tokens; items; metric) | Add if | Priority |
|---|---|---|---|---|---|---|---|
| A13.09-U1 | Does verify-before-stop or forced continuation raise success in long agent runs? | Stop guard: no stop accepted without a passing check | S8, G6 | K21, d12, d13; single-source, open-weight models | Plain stop vs verify-before-stop vs forced continuation; 40+ long tasks; success and coverage | Gain of 5+ pp success, CI excludes 0, at equal tokens | High |
| A13.09-U2 | Do "impossible" claims in compacted memory cause early stops on our agent? | Tag failure claims as "unproven" at compaction | memory, S9 | K21, d12; single-source | Compaction plain vs tagged; long tasks; coverage and stop bursts | Coverage up 5+ pp, or stop bursts down 25% | High |
| A13.09-U3 | Does any stakes, tip or "this is a test" line change accuracy on our target model? | Nothing expected; confirms the ban in section 4b | G1 | K09, K20, d08; o4-mini only for reasoning; older models otherwise | Plain vs 3 lines; 25 trials per item; 200 items; paired CI | Add a line only if gain is 2+ pp, CI excludes 0, and it holds on held-out items | Med |
| A13.09-U4 | Does a logged engagement flag (no parseable answer, format failure, stop before first check) predict accuracy? | Engagement flags in the run log; filter before scoring | S9, bench | K04, K05, a10, a11; human-only; K22 warns tokens fail | 1,000 runs; flag; compare accuracy of flagged vs unflagged at matched difficulty | Flagged accuracy lower by 10+ pp and flag precision at least 80% | Med |
| A13.09-U5 | Does answer-position entropy detect disengaged or degenerate runs without false alarms? | Entropy as a diagnostic in logs | S9 | K23, d04, d05; instructed sandbagging only, small models | Honest vs low-effort vs sandbag prompts; 2,000 items; entropy, same-letter rate, false-positive rate | AUC at least 0.8 with false-positive rate under 5% on honest runs | Low |
| A13.09-U6 | Does answer rate decay late in a long single-context batch? | Fresh context per item or per chunk | S3, S9 | b11 (human 96% to 64%); no LLM curve; human analogy | 100-item batch in one context vs fresh per item; attempt rate and accuracy per half | Second-half attempt rate or accuracy lower by 5+ pp in single context | Med |
| A13.09-U7 | Does announcing payoffs improve accuracy at equal coverage? | One canonical payoff line where an abstain option exists | G6 | K24, d14; single-source, factual QA | None vs payoff line; abstain-allowed QA; accuracy at equal coverage | Accuracy at equal coverage up 2+ pp (otherwise record only the false-answer shift) | Low |
| A13.09-U8 | Does an "emotion" wording gain survive when chosen on dev and scored on held-out? | Nothing expected | G1 | K07 contested, K08; 2023 models | 11 stimuli; best on dev; held-out test; 25 trials | Held-out gain of 2+ pp, CI excludes 0 | Low |
| A13.09-U9 | Does a motivation or curiosity module beat memory alone? | A drive module in memory | memory | K17, d17; no ablation; single-source | Memory-only vs memory+drive vs plain; recurring tasks | Drive arm beats memory-only by 5+ pp at equal tokens | Low |
| A13.09-U10 | Does telling the model an unsupported answer is penalised change accuracy at equal tokens (loss framing)? | A penalty line in S8 | S8, G3 | d14, d15, a15 (loss framing no extra effect, human); no equal-token test | Plain vs penalty line; 200 items; accuracy and unsupported-answer rate | Unsupported-answer rate down 20% with accuracy not lower | Low |
| A13.09-U11 | Does evaluation awareness cause spontaneous underperformance in non-instructed frontier models? | Strip evaluation cues in S1 input hygiene | S1, G1 | K15, d01-d03; detection high, loss only with written consequence or optimised prompt | Same items with and without test cues, 25 trials; accuracy | Drop of 3+ pp, CI excludes 0 | Med |

## Open questions we cannot test on our bench yet
- Frontier 2025-2026 reasoning models (Claude, Gemini 2.5/3, o3): unblock by running U3 and U11 on whichever models the bench can call.
- Spontaneous low-interest underperformance base rate: no known measurement; needs a large benchmark with and without test cues across models (U11).
- Per-step answer-rate curves in agents (Gneezy analogue): needs step-level logging in the harness (U6).
- Corrected meta-analysis of incentives on IQ with a preregistered bias model: needs an outside source; not testable here.
- Liu et al. 2012 value (0.68 vs 0.41 SD) and Segal 2012: paywalled; need the full texts.
- System card base rates for evaluation awareness (Anthropic 2026, Google 2025, OpenAI 2026): not opened; open them.
- False-positive rates of position-entropy and below-chance detectors: needs honest and disengaged runs on larger models (U5).

## Order to run
1. A13.09-U1 (stop guard): largest measured gap (32.4% to 67.0% coverage in one model), cheap, directly changes S8.
2. A13.09-U2 (tag failure claims at compaction): same harness as U1, nearly free to add, tests the mechanism found in d12.
3. A13.09-U3 (stakes, tip and test lines): one shared 25-trial design also covers U8 and U11; settles whether any motivation wording belongs.
