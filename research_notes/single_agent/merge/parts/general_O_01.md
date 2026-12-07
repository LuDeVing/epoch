# Part general_O_01: Operators (chunk 1)

Packet: `general_O_01.jsonl`. Claims read: 126 (126 established, 0 refuted). Fields covered: 56.
Current schema text for this part, in one or two sentences: Section 4 lists eight S6/open-mode operators (O1-O8) with tree caps still [D]; operators never run outside S6 or open mode (G1). Section 4b already bans slow-down prompts, unaided self-reflection, bias checklists, ACH, debate, incubation, creativity training prompts, and verbal-confidence stop rules.

## (a) What the evidence says

### A1. Several short independent attempts, with a short restart cutoff, beat one long chain at the same tokens.
- Evidence: shorter chains are more often right within one question; short-1@k cuts thinking tokens up to 40 percent (C05.11-K13). Best fixed restart cutoff is far below the median; logistics.d cutoff 16 mean cost 1,861 vs 307,550 at 128,000; LLM search best fixed cutoff 12 to 24 iterations (C05.11-K03). Luby within a log factor of best fixed; LLM loop 1.1 to 1.8 times best cutoff at unit 5 (up to 2.8 at unit 1); Huang 2007 Luby unit 32 solved 180 vs 178 best fixed vs 127 no restarts (C05.11-K04). Early wrong prefixes anchor later steps; GPT-3.5 kept its first answer 74.7% of the time (A02.06-K37).
- Type: FM, OL, SIM. Compute: C05.11-K13 equal tokens for short vs long; others not compute-matched.
- Bearing on the schema: supports G11 and a restart rule at attempt boundaries; no named restart in O1-O8 today. Matches SC35.

### A2. Code-side early stop on agreement or calibrated confidence saves samples at near-equal accuracy.
- Evidence: at budget 5/10, P(True) cut cost 41%/46% vs plain self-consistency; BrowseComp 54.5 with 3.87 attempts vs 47.5 for 10-sample SC (A04.03-K15). CISC needs over 40% fewer paths; P(True) SC needs 18.6 samples to match CISC at 10 (46% saving); Adaptive-Consistency cuts samples up to 7.9x with under 0.1% accuracy loss; DeepConf online cuts tokens up to 84.7% at 97.9% accuracy (B02.10-K08). Agreement among a few samples is a cheap competence signal; Sonata uses self-consistency as the difficulty label (C07.06-K21). GSM8K AUROC GPT-3.5 54.8% one verbalised answer vs 92.7% with 5-sample consistency; 5-dataset average 56.4% to 73.0% (A04.03-K08).
- Type: OL, FM. Compute: cost savings reported; not always equal-token accuracy arms.
- Bearing on the schema: supports a code stop rule tied to G12/G4; goes against using verbal confidence alone (already 4b).

### A3. Spreading attempts over distinct named approaches beats same-prompt sampling at equal call count on non-reasoning models.
- Evidence: TTS-Uniform lifts GPT-4.1-mini AIME 2024 Acc@32 from 60.0 (SC) to 73.3 and GPT-4o-mini AIME 2025 from 3.3 to 23.3 at the same sample count; DIV-SE (5 approach prompts) lifts GPT-4 Graph Coloring from 15 (CoT) and 23 (SC-10) to 97; gains vanish where the model cannot follow the approach; both use majority vote, not a verifier; gain smaller for stronger GPT-4.1-mini than GPT-4o-mini (E06.01-K28).
- Type: OL, FM. Compute: matched sample/call count, not stated as equal tokens.
- Bearing on the schema: supports using O1-O8 as diversifiers under code selection; does not license model-chosen strategy voting (G4, SC46).

### A4. Debate does not beat majority vote or self-consistency at equal compute.
- Evidence: GSM8K 9 responses SC 88.2 vs debate 83.0; only about 15% of 36 configs beat CoT significantly (E02.03-K03). Debate is a martingale in expected correctness; majority captures most gain; debate often hurts on CommonsenseQA (F03.08-K09). Qwen2.5-7B mean over 7 benchmarks 0.7691 majority vs 0.7377 decentralized debate at T=2; debate can flip correct to incorrect (A17.01-K11).
- Type: OL, FM. Compute: equal compute or equal-sample comparisons stated.
- Bearing on the schema: supports G9 and 4b; do not add a debate operator.

### A5. Unaided self-revision and heavy reflect-retry loops fail or lose to plain retry at counted cost.
- Evidence: GPT-3.5 CommonSenseQA 75.8 to 38.1 without external feedback; HotpotQA 26 to 49 with oracle labels vs 26 to 25 without (A04.03-K14, A16.04-K33). HumanEval: no significant accuracy gap between retry-with-temperature and the best agent, while Reflexion and LDB cost over 50% more and LATS over 50x; Olausson 2024 self-repair at equal tokens marginal or none; 15 samples with a sound verifier matched every feedback style about 40% (C08.01-K26). Repair with GPT-4 own explanations 33.30% vs 52.60% with human ones; true mistake location lifts wrong traces 18 to 44 points vs random location 5 to 21 (C08.01-K27).
- Type: OL, FM. Compute: C08.01-K26 equal-token / counted-cost; others mixed.
- Bearing on the schema: supports G2 and 4b unstructured self-reflection ban; S5 must stay on code-located failure.

### A6. Prompt-only debiasing, persona, and Bayesian-reasoning operators do not reliably fix judgment biases.
- Evidence: of 38 forecasting prompts none beat noise after correction in the preregistered mixed model; Bayesian-reasoning prompts made Brier worse (+.03); personas and news worse than baseline (E03.02-K16). Knowledge enhancement raised Llama-3.1-8B anchoring 34.7% to 50.5%; Anti-DP 34.7% to 24.7%; dual anchors help only when they bracket the truth; CoT and ignore-anchor leave anchoring (E11.08-K15, E04.09-K15, A03.05-K15). Generic warnings and CoT often backfire; no equal-token accuracy study for the better bias-specific steps (E04.09-K24, E18.04-K14). SACD cut bias scores 0.3805 to 0.1570 but task accuracy at equal tokens was not reported (E18.04-K21).
- Type: OL, FM. Compute: not compute-matched for accuracy.
- Bearing on the schema: widen 4b; do not add a generic debias or persona operator.

### A7. Offloading exact steps to a tool, code interpreter or physics engine beats chain-of-thought on those classes.
- Evidence: CoT gain average 14.2 symbolic, 12.3 math, 6.9 logic vs near zero elsewhere (56.8 vs 56.1); a symbolic solver beats CoT (A15.09-K28). External physics engine: GPT-3 175B few-shot 38.2 to 84.2 vs CoT 42.8 and SC 46.9 (C03.08-K08). PhysAgent +18.4% on GPT-4o; LLMPhy about 77-80 on TraySim vs 32.1 intuition-only and 72.0 Best-of-K (C03.08-K14). PAL on GSM-Hard 61.5% vs CoT 20.1; PAL about 15 points above PaLM-540B CoT on GSM8K (72.0 vs 56.9) (D06.05-K07).
- Type: OL, FM. Compute: C03.08-K14 compares above Best-of-K; others not compute-matched.
- Bearing on the schema: supports a new tool-execute operator (or S4 tool mode), not a prompt-only O.

### A8. Reframe and forced reconsideration should fire on a signal, not on a schedule.
- Evidence: in 44 structure tasks nobody reframed; reframing followed surprise, conflict and failed explanation; wrong LLM answers show 418% more thought switches; one model changed 98.7% of answers when asked to revise (E10.01-K02). Spontaneous mid-trace shifts rare and harmful (about 6-8% of traces; 2.57% correct with shift vs 16.44% without); forced pass 2 helps math (0.322 to 0.406) and high-entropy items (+8.09 pp) far more than low-entropy (+3.07 pp); not token-matched (A18.07-K18). Human candle-problem: those who hit an impasse solved less often (1/15 vs 7/19) (A09.09-K05). Decoy walls: GPT-4 solved 6 original vs 59 randomised vs 471 with red herrings removed of 494 (A02.06-K20, B01.04-K13).
- Type: H, OL, FM. Compute: mostly not compute-matched.
- Bearing on the schema: supports G1 and O8 only at S6; against always-reframe. Human A09.09-K05 conflicts with LLM trigger evidence (see conflicts).

### A9. Off-the-shelf LLMs explore poorly from raw history; code must hold counts and force untried options.
- Evidence: GPT-4 basic prompt had suffix failure in over 60% of replicates; UCB with external summary 90.6 to 96.4% win rate vs raw-history 27.7 to 45.5% (B02.02-K13, C12.10-K05, E14.03-K11). Schema S3 already tracks directions tried in open mode.
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports code-held exploration state; model-as-bandit is a Not-to-add (SC53).

### A10. Difficulty-gated effort and example use save tokens for small and mid models.
- Evidence: skill-based examples cost small models about 4% on easy MATH (cells down to -10.3 points); AdaptMI gains up to 3.6% and AdaptMI+ 6%; DiffAdapt up to 22.4% fewer tokens at comparable or improved accuracy; cascades up to +12% accuracy and 20% lower cost; frontier adaptive-gate evidence missing (A08.05-K08). DiffAdapt up to 22.4% fewer tokens; oracle Easy/Normal/Hard +7.2% over best fixed on Qwen3-4B; Sonata 20-60% fewer thinking tokens at about equal accuracy (C07.06-K19).
- Type: OL, FM. Compute: token savings reported; frontier gate missing.
- Bearing on the schema: supports G12 spend-by-difficulty more than a new O; gate any example-retrieval operator.

### A11. Decomposition and representation operators help when attributes or hops can be split.
- Evidence: GPT-4 Raven arithmetic-rule 27.1% to 73.6% per-attribute (A13.06-K06). Self-ask 2-hop 79.6% vs 45.7% CoT (A15.09-K10). Least-to-Most SCAN 99%+ vs 16% CoT; Plan-and-Solve math 76.7 vs 70.4 (D07.09-K06). Object-based ARC simplest GPT-4 13/50 to 23/50 (A13.02-K03). Abstraction/analogy prompts not found tested on a reasoning model; Plan-Execute was (A02.04-K35).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports O3 and O6; keep [S] until equal-token win.

### A12. Large slices of the packet are memory, selection math, or weak for a new operator.
- Evidence: memory and premise selection (A06.01-K11, A06.01-K26, C06.06-K01, C06.06-K07, C06.03-K29, E16.05-K21); vote/SP aggregation (A17.01-K05, A17.01-K14, A17.03-K16); diverge scoring and curricula (A09.08-K07, A09.09-K14, A07.09-K11, C05.03-K26). Untrained advisor hurt GPT-4.1 mini RuleArena 64.8 to 52.0 (E15.05-K12).
- Type: mixed. Compute: mixed or not compute-matched.
- Bearing on the schema: defer memory and S7 aggregation; trained advisor is TEST-FIRST only.

## (b) Conflicts

| # | Topic | Side A (ids) | Side B (ids) | More independent sources | Newer, larger or frontier-model side | Resolved as |
|---|---|---|---|---|---|---|
| 1 | When may reframe or forced re-solve fire? | Trigger only (failed check, surprise, high entropy): E10.01-K02, A18.07-K18 | Human insight without impasse; impasse solvers did worse: A09.09-K05 | A on LLM evidence | A (2025-2026 LLM). Rule applied: prefer frontier LLM over human candle study. | A for the agent; keep G1. B does not license schedule reframe. |
| 2 | Can a prompt debias operator enter the catalogue? | Generic/persona/Bayes prompts fail or backfire: E03.02-K16, E11.08-K15, E04.09-K24, E18.04-K14 | Targeted rewrite cuts bias scores (SACD, DeFrame) without equal-token accuracy: E18.04-K21, E18.08-K16 | A | A for accuracy-relevant ops. Rule applied. | NOT-TO-ADD generic debias; targeted rewrite stays TEST-FIRST until accuracy wins at equal tokens. |
| 3 | Vote vs debate as an operator | Majority or SC wins: E02.03-K03, F03.08-K09, A17.01-K11 | Rare tuned debate wins in some configs (about 15% of 36): E02.03-K03 | A | A | Vote; no debate operator. |

## (c) Proposed changes

| # | Action | Target | Proposed wording | Claim ids | Strength | Evidence type | Compute | Equal-token test that must pass | SC row |
|---|---|---|---|---|---|---|---|---|---|
| general_O_01-C1 | ADD | new operator / tree rules | Restart (attempt boundary): when an attempt hits a short class cutoff well below median solved length, code starts a fresh attempt; use a Luby schedule when the hazard is unknown. Never extend one chain past the cap. Mark [S]. | C05.11-K03, C05.11-K04, C05.11-K13, A02.06-K37 | B | FM, OL, SIM | matched (tokens) on short vs long (C05.11-K13); others not compute-matched | One long attempt vs k short vs Luby unit near median solved length; equal total tokens; keep Restart if short or Luby raise solve rate on hard checkable items. | SC35 |
| general_O_01-C2 | ADD | new operator (code stop) | Early-stop: code stops further samples when agreement or a calibrated confidence rule says further draws are unlikely to change the answer; agreement remains a hint not a pass (G4). Mark [S]. | A04.03-K15, B02.10-K08, C07.06-K21, A04.03-K08 | B | OL, FM | not compute-matched (cost-saving arms) | Fixed-N sampling vs early-stop on agreement or P(True); equal mean tokens; keep if accuracy within noise and tokens fall. | - |
| general_O_01-C3 | ADD | O catalogue / S3 open and S6 | Named-approach diversification: when diversifying attempts, assign distinct unused operators (O1-O8) across attempts; code selects; the model does not vote for a strategy. Mark [S]. | E06.01-K28 | B | OL, FM | matched (calls/samples), not tokens | k attempts with distinct operators vs k plain samples; majority and verifier selection; equal tokens; keep if named split wins on non-ceiling items. | SC46 |
| general_O_01-C4 | ADD | new operator | Tool-execute: for symbolic, arithmetic or physics steps, the model writes a call or program; code runs it and returns the result. Prefer this over long CoT on those classes. Mark [S]. | A15.09-K28, C03.08-K08, C03.08-K14, D06.05-K07 | B | OL, FM | C03.08-K14 above Best-of-K; others not compute-matched | Code-exec or simulator vs CoT vs best-of-N at equal tokens on symbolic and physics items; keep if tool arm wins. | - |
| general_O_01-C5 | NOT-TO-ADD | 4b | Debate or multi-agent argument as an operator. At equal compute, majority vote or self-consistency captures the gain; debate can flip right answers wrong. | E02.03-K03, F03.08-K09, A17.01-K11 | A | OL, FM | matched (compute/samples) | k-sample vote vs k-agent debate at equal tokens; keep NOT-TO-ADD if debate loses or ties. | - |
| general_O_01-C6 | NOT-TO-ADD | 4b | Generic debias, persona, Bayesian-reasoning, ignore-anchor, or slow-and-careful prompts as operators. They fail or backfire; anchoring fixes are inconsistent. | E03.02-K16, E11.08-K15, E04.09-K15, E04.09-K24, A03.05-K15, E18.04-K14 | B | OL, FM | not compute-matched | Any candidate debias prompt vs plain at equal tokens with multiple-comparison correction; keep NOT-TO-ADD if no accuracy win. | - |
| general_O_01-C7 | NOT-TO-ADD | 4b | Always-on or schedule-based reframe or forced reconsideration. Reframe fires only after a failed check, conflict, surprise or high-entropy signal (G1). | E10.01-K02, A18.07-K18 | B | H, OL, FM | not compute-matched | Always-reframe-every-k vs trigger-only vs never at equal tokens; keep NOT-TO-ADD if always-on loses or flips right to wrong. | - |
| general_O_01-C8 | NOT-TO-ADD | 4b | Model-as-bandit exploration from raw history, and untrained advisor or unaided reflect-retry loops. Exploration needs code-held counts or means; revision needs an outside failure signal. | B02.02-K13, C12.10-K05, E14.03-K11, E15.05-K12, A04.03-K14, C08.01-K26, C08.01-K27 | B | OL, FM | C08.01-K26 counted cost; others not compute-matched | Raw-history explore vs external summary; unaided reflect vs check-located revise vs plain retry; equal tokens. Keep NOT-TO-ADD if raw or unaided lose. | SC53 |
| general_O_01-C9 | CHANGE | O8 / O6 | At trigger: name the surface or decoy features driving the current reading, then write one alternate framing or representation that avoids them. Status stays [S]. | A02.06-K20, B01.04-K13, A02.06-K09, A02.06-K32 | B | OL, FM, H | not compute-matched | Decoy-laden items: k distinct framings vs k plain samples at equal tokens; keep if framing arm raises solve rate. | - |
| general_O_01-C10 | TEST-FIRST | new operator | Trained or hindsight advisor stage that proposes edits the main model may accept. Untrained advisors can hurt; equal-token vs self-revision still needed. | E15.05-K12 | C | FM | not compute-matched | Trained advisor vs prompted advisor vs same tokens on self-revision; keep only if trained advisor wins accuracy at equal tokens. | - |

## (d) What stays as is

- Operators remain S6/open-mode only (G1); no first-pass operator menu (E10.01-K02, A18.07-K18).
- G9 and 4b debate ban stay (E02.03-K03, F03.08-K09, A17.01-K11).
- 4b unaided self-reflection and bias-checklist bans stay (A04.03-K14, E04.09-K24, E03.02-K16).
- G2/S5 revise-from-real-output stays (C08.01-K27, A16.04-K33).
- G11 prefer short parallel attempts stays (C05.11-K13).
- O3 Decompose and O6 Change representation stay [S] pending equal-token tests (A13.06-K06, A15.09-K10, A13.02-K03).
- Tree depth/width caps stay [D] until measured (C05.03-K26 width sensitivity).
- Verbal-confidence stop stays banned (A04.03-K08 vs consistency).

## Notes

- Claims in packet: 126. Claims cited in this file: 59.
- Subfield DEEP.md files opened: `C05/.../11_anytime_search_and_restarts` section 7; `E10/.../01_data_frame_theory_and_frame_activities` section 7.
- Chunk only; later chunks may cover verify-side operators. Memory/aggregation deferred. Strength A only on debate NOT-TO-ADD. Restart and tool-execute stay [S] until equal-token win.
