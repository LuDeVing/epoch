# Part logging: What every run logs

Packet: `logging.jsonl`. Claims read: 17 (17 established, 0 refuted). Fields covered: 10.
Current schema text for this part, in one or two sentences: Section 6 logs mode, path, tokens per state, transitions and triggers, doubt flips, operators tried, selector pick vs best candidate, and final result, so each element can be judged at equal tokens.

## (a) What the evidence says

### A1. Public resolve rates are inflated; held-out sets score about half or less.
- Evidence: SWE-Bench+: 32.67% of passed patches leaked; 12.47% fell to 3.97% after filtering; Lite 4.3% exact patch; PatchDiff 29.6%; 31.08% weak-test suspicious; Live 19.25% vs Verified 43.20%; Pro commercial 17.8% (E09.09-K18). Same result: Live 19.25% vs 43.20%; in-bench 22.96% vs new 18.89%; Pro public 43.6% vs commercial 17.8% (E09.09-K36).
- Type: FM, OL. Compute: not compute-matched. Bearing: beyond section 6; log split and public-to-private ratio.

### A2. Equal-budget controls erase most self-review gains; log an equal-token extra-sample arm.
- Evidence: GPT-4 self-repair at best 1.05x pass@20 on APPS; CRITIC without tool near self-consistency; Snell: sequential revisions beat equal-budget parallel on easy items; mix best on hard (up to 4x less compute than best-of-N); NoThinking 51.3 vs 28.9 on AMC23 at 700 tokens (A04.05-K33).
- Type: OL, FM. Compute: matched (budget); matched (tokens) for 700-token control. Bearing: supports section 6 and G7.

### A3. Scoring, format, seeds, small N and weak baselines make absolute numbers fragile.
- Evidence: raw-likelihood made models answer "valid" to everything; Wason without prior correction gave PaLM 2-L over 75 percent in every condition; ten runs inconsistent (A01.03-K41). Bias measures fragile to wording/repeats (E18.08-K24); Kraishan 5 items (p=.057); PROBE-SWE 40 items, CIs about 35 points wide; use 100+ items, paraphrases, 10+ repeats (E18.08-K31). Planner N of 20 to 40 with one seed cannot resolve few-point gaps (C12.07-K27). Tuned classical beat frontier LLM agents on autoresearch HPO; plain (1+1) elitist competitive with FunSearch/EoH/ReEvo (E07.08-K16).
- Type: OL, SIM, FM, LLM (era not stated). Compute: not compute-matched. Bearing: beyond section 6; log fixed grader, seeds, tuned baseline.

### A4. Long explanations raise acceptance without accuracy; short rationale helps offline coding only.
- Evidence: explanations do not beat confidence display; raise acceptance right or wrong (E13.01-K04). Accuracy 0.35 when explanation wrong (E13.01-K08). Rationale-then-code kappa 0.676 vs 0.592; vs-human 0.44-0.50 (E05.06-K08).
- Type: H, OL. Compute: not compute-matched. Bearing: supports G10; against long rationales as S8 input.

### A5. Embedding novelty metrics disagree with humans; style-neutralised gaps remain.
- Evidence: GPT-3 hull 0.186-0.266 vs crowd 0.294; cosine 0.51-0.56 (chance 0.5) vs structure graph 0.871 (E07.09-K16). Style-neutral rewrite kept 80% to 90% of the diversity gap (E07.09-K26; same result family).
- Type: OL, H. Compute: not compute-matched. Bearing: beyond it; forbid embedding-only distinctness.

### A6. Fault/diagnosis work lacks shared protocols, delay metrics and plant validation.
- Evidence: no LLM-agent study measures time-to-flag (E08.10-K24). No common TEP protocol (E08.10-K25). FailureSensorIQ 53.5% vs experts 60.2%; FactoryBench no model above 50% chance-corrected (E08.10-K27). ITBench gpt-4o pass@1 13.81% or 18.10%; OpenRCA 3.9-12.5% (C09.09-K12).
- Type: OL, FM, SIM. Compute: not compute-matched. Bearing: beyond it; log protocol id and sim-vs-real.

## (b) Conflicts

| # | Topic | Side A (ids) | Side B (ids) | More independent sources | Newer, larger or frontier-model side | Resolved as |
|---|---|---|---|---|---|---|
| 1 | Do rationales help measurement? | Hurt as evidence: accuracy 0.35 when wrong (E13.01-K04, E13.01-K08) | Help offline coding kappa 0.676 vs 0.592 (E05.06-K08) | A 2+2; B 3 | Both OL/H | Ban long rationales as S8 input; short rationale-then-code only offline |

## (c) Proposed changes

| # | Action | Target | Proposed wording | Claim ids | Strength | Evidence type | Compute | Equal-token test that must pass | SC row |
|---|---|---|---|---|---|---|---|---|---|
| logging-C1 | ADD | section 6 | Log eval split (public vs held-out/private), hidden-test flag, public-to-private ratio, answer-not-in-text check. | E09.09-K18, E09.09-K36 | B | FM, OL | not compute-matched | Public vs post-cutoff hidden-test at equal tokens; keep if private ≤ half of public. | SC10 |
| logging-C2 | ADD | section 6 | Fix format/scoring before compares. Log wording, grader, 3+ seeds, item count, spread; prefer 100+ items, 10+ repeats; log tuned non-LLM baseline. | A01.03-K41, C12.07-K27, E18.08-K24, E18.08-K31, E07.08-K16 | B | OL, FM, SIM | not compute-matched | Fixed vs varied wording, equal tokens, 3+ seeds; LLM vs tuned classical; keep if rankings flip. | SC02, SC16 |
| logging-C3 | ADD | section 6 | Every scaffold comparison logs an equal-token extra-sample arm and total tokens including setup. | A04.05-K33 | C | OL, FM | matched (budget); matched (tokens) for 700-token control | Scaffold vs equal-token best-of-N; keep if rankings change. | - |
| logging-C4 | ADD | section 6 | Do not feed long rationales into S8. Optionally log rationale length; short rationale-then-code offline only. | E13.01-K04, E13.01-K08, E05.06-K08 | B | H, OL | not compute-matched | Confidence vs short vs long rationale, equal tokens; keep if long raises wrong acceptance without accuracy. | - |
| logging-C5 | NOT-TO-ADD | 4b | Embedding-only cosine, centroid or hull scores as sole proof of distinctness. | E07.09-K16, E07.09-K26 | B | OL, H | not compute-matched | Embedding-only vs structure/style-neutral vs run-based (G8); stays out unless matches labels. | - |
| logging-C6 | ADD | section 6 | Fix one protocol id per suite. Tag sim vs real. Log time-to-flag on streamed detection. | E08.10-K24, E08.10-K25, E08.10-K27, C09.09-K12 | B | OL, FM, SIM | not compute-matched | Fixed vs mixed protocols; keep if unrankable without tag. | - |

## (d) What stays as is

- Equal-token purpose; mode, path, tokens, transitions, triggers (A04.05-K33, A01.03-K41).
- Doubt flips; operators tried; selector pick; final result (E13.01-K04, A04.05-K33, E09.09-K18).
- G7, G10, G3 held-out spirit (A04.05-K33, E13.01-K04, E09.09-K36).

## Notes

- Claims in packet: 17. Claims cited in this file: 17.
- Subfield DEEP.md files opened: `E09_.../09_llm_debugging` §7/§9; `A04_.../05_metacognitive_regulation` §7/§9.
- Only A04.05-K33 states matched budget/tokens. SC10→C1; SC02/SC16→C2.
