# Part none_02: Untied claims (chunk 02)

Packet: `none_02.jsonl`. Claims read: 147 (145 established, 2 refuted). Fields covered: 10.
Current schema text for this part, in one or two sentences: Untied claims have no dedicated schema section. Per MERGE_PROMPT, skim them for new parts, new guardrails, or section 4b "Not to add" entries; most land as confirmations of G4, G7, G9, O6 caution, logging, and 4b.

## (a) What the evidence says

### A1. Under matched compute, multi-agent debate and adding agents rarely beat a single agent plus vote.
- Evidence: no method wins more than 20% of 36 settings; majority voting 0.7691 beats debate T=2/3/5 (0.7377/0.7112/0.7050) and single 0.7205 (Qwen2.5-7B, 5 agents) (A16.05-K05). Across 5 methods, 9 benchmarks, 4 models, no method had a win rate above 20% vs CoT (A17.09-K07). GPT-4.1 groups lose about 8% odds per member (OR 0.92); negative returns when single-agent baseline exceeds 45% (beta=-0.236); error amplification 4.4x to 17.2x; token-matched (4,800 tokens) in Kim; single agent best at 500-5k thinking tokens but beaten at 100 tokens (A17.07-K13).
- Type: FM, OL. Compute: matched (compute) for A16.05-K05; matched (tokens) for A17.07-K13 Kim arm; not compute-matched for the win-rate surveys.
- Bearing on the schema: supports G9, section 1, and 4b debate; goes against adding a debate operator.

### A2. Persona, emotional, cultural, and openness prompts do not reliably raise task accuracy.
- Evidence: independent replication finds no reliable emotional-prompt gain (+1%, chi2=0.11, p=.74); recomputed original averages 4.42% on BIG-Bench and 2.58% overall (A13.09-K08). Adding a persona generally does not improve accuracy over no-persona (162 roles, 4 families, 2,410 MMLU questions); domain-matched coefficient about 0.004 (A13.09-K11). Openness did not track creativity in LLMs (tau .03); openness hardest to steer (rho .47 for one model) (B01.10-K15). Models skew Western; cultural prompting shrinks distance (e.g. GPT-4o 2.42 to 1.57; GPT-4 2.69 to 1.65) but leaves residual bias and fails for 19-29% of countries (A19.04-K17, A19.01-K15, A19.09-K15). Local-language prompting is unreliable (Egypt mixed; China +15.2% plus cultural +7.5% still incomplete; nationality lift 51% to 70% sign agreement) (A19.10-K07). Persona-based simulated citizens differ from real surveys by 23 to 41 points (A17.11-K14).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports G4 (no persona voters) and a 4b ban on persona or emotional framing for accuracy; no new state.

### A3. Temperature is a weak creativity lever; scaffolded divergent steps should beat it.
- Evidence: temperature has a weak link to novelty and a moderate link to incoherence; benefits only for weaker models and costs stability (B01.10-K13). LLM average originality on AUT matches or beats the human average, but few responses reach the human top 10% (0.28%) with no improvement across 18 to 24 months (B01.10-K11). LLMs beat average humans on divergent thinking (Hedges g 0.5-2.6) but top humans still exceed best LLM outputs (B01.01-K19).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports G7 and open-mode many-draws-then-code-select over temperature knobs; 4b candidate.

### A4. Self-drawn or visualised external state often fails in LLMs; verify before use.
- Evidence: VoT state visualisation accuracy only 24-26% in navigation and tiling; ring task GPT-4 CoT 52.5% vs VoT 49.5% (N=200); self-drawn ASCII fell below text-only in all base models; generated ASCII correct only 12-50% (A16.06-K18). Human gesture production helps comprehension (meta d = .91 production, overall d = .61) and beats observing (d .91 vs .54) (A16.06-K01, A16.06-K02), but no LLM study tested gesture-like help for the model's own reasoning (A16.06-K13). Gesture-prohibition accuracy effects lack preregistered replication (equal accuracy .91 vs .91) (A16.06-K26). Physical manipulation does not reliably raise lab solution rates (word fluency F(2,78)=1.94, p=.146; matchstick interactive vs static .91 vs .94) (A16.03-K21).
- Type: FM, OL, H. Compute: not compute-matched.
- Bearing on the schema: goes beyond current O6 text; attach a verify-or-skip rule, not a new operator.

### A5. Working-memory practice does not raise fluid reasoning; change the scaffold, not capacity.
- Evidence: far transfer to Gf is small and shrinks with active controls: Gf g=0.16 (Soveri), 0.11 after control analysis, 0.11 [-0.02,0.24] (Sala and Gobet), nonverbal 0.05 treated vs 0.20 untreated (Melby-Lervag 2016) (A13.05-K02). Melby-Lervag 2016 g=0.05 [-0.02,0.13], k=67; Lawlor-Savage 2016 null BF 39.97:1 (A13.03-K09). Near transfer only: n-back g=0.62, other WM g=0.24 (A13.05-K01). Jaeggi 2008 (trained d=0.65 vs control d=0.25) rests on small passive cells n=7 to 11 (A13.05-K03); several replications null (Redick 2013 power >.99; Pahor active-control B=0.07, p=.50) (A13.05-K06). Meta nonverbal g=0.05 vs treated controls (A13.02-K11).
- Type: H. Compute: not compute-matched (human training).
- Bearing on the schema: supports no-training design and G7 equal-token hygiene; NOT-TO-ADD a warm-up practice stage for far transfer.

### A6. LLM benchmarks show a strong positive manifold; use PC1 as a covariate, not a new ability module.
- Evidence: dominant first factor 75% (156 models), about 80% PC1 (77 open), 79.3% (metabench, >5000 models), 90% PC1 on a 5-benchmark core falling to 77% by 2024 (A13.01-K08). Strong positive manifold 65-90%; CogBattery PC1 39%, 27% after removing size (A13.10-K14). Human group c is weaker (first factor about 43-44%; meta mean inter-task r 0.27; AVE about 30%) (A17.07-K01, A17.07-K02, A17.08-K01, A17.08-K02).
- Type: OL, FM, H. Compute: not compute-matched.
- Bearing on the schema: no new part; eval hygiene for S0/S9 class records.

### A7. Sparse item sets and multi-item equal-token controls cut evaluation cost and false scaffold wins.
- Evidence: tinyBenchmarks 100 items per scenario about 2% average estimation error; metabench under 3% of items for 1.24% RMSE per benchmark (0.58% on the total) (A13.01-K19). Report Spearman rho plus RMSE; mean predictor can hit lowest RMSE (1.19 on ENEM) with rho 0 (A13.07-K17). Jaeggi-style small cells and one test inflate gains (A13.05-K03). Built answers generalise weakly: seq2seq 96.9% token but 45.3% full-answer when a rule was omitted; Qwen2-VL 72.71 in distribution vs 31.96 on RAVEN (A13.08-K21). Empirical SE LLM studies: of 18 with artifacts only 5 ran and none fully reproduced; GPT-4 replications ran as-is in only 30% of modules (A20.10-K13).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: strengthens section 6 logging and G3/G7 eval practice; no new state.

### A8. Failed replications close several human design metaphors (ACE, infant helper preference, incubation cues, camel-humps).
- Evidence: ACE 18-lab N=1,278 effect on log lift-off about 0 [-0.006, 0.004] vs 155-170 ms originals (A16.01-K01, A16.07-K08). ManyBabies 4 helper preference 49.34%, BF01 8.40 (A14.08-K08); lab effect and possible publication bias (34.1% of 138 estimates from one lab) (A14.08-K09). Infant implicit false-belief fragile; Sefo and 160-infant replications null (A17.12-K03, A14.05-K02, A14.06-K28). TMR sleep cueing: Beijamini 2021 p=.99; Konkoly 2026 cued 30% vs uncued 22%, main effect null (B01.09-K24). "Camel has two humps" aptitude claim retracted (A20.07-K07, refuted). Hindu-children situational-attribution web claim refuted (A19.03-K21).
- Type: H. Compute: not compute-matched.
- Bearing on the schema: supports 4b incubation; NOT-TO-ADD embodied priming or innate-helper rules.

### A9. Theory-of-mind and belief probes are wording-fragile; static scores are not functional ToM.
- Evidence: GPT-4 75% on 40 Kosinski items (CI 66-84) but transparent bag and similar alterations flip answers (A17.12-K07). BigToM backward belief: humans 82/72%, GPT-4 0-shot .53 false-belief, many models below chance (A14.05-K13). In repeated games essentially no LLM matched a tabular frequency-count baseline on regret; ToMBench best LLM 75.3 vs humans 85.4 (A14.05-K20).
- Type: OL, FM, H. Compute: not compute-matched.
- Bearing on the schema: supports S1 input hygiene and G10; no ToM module.

### A10. Attention maps and human complexity metrics are weak scaffold levers.
- Evidence: SHAP focus matched eye tracking in at most 22% of Java methods; 27% of 211 wrong programs traced to 5 patterns (A20.02-K16). Human-model attention alignment significant in at most 22% of methods vs 85% between two models; does not predict summary quality (A20.03-K12). McCabe/Cognitive Complexity AUROC 0.63 vs 0.86 for a shadow model (A20.03-K13).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: NOT-TO-ADD attention-map routing.

### A11. Thin background that does not force schema change.
- Evidence: Carroll three-stratum taxonomy unsettled vs Horn (A13.01-K02). WM-Gf latent .74-.96 not load-proved (A13.04-K09). Framing effects small-medium in humans (d 0.31 to 0.60) and modest LLM loss aversion (pooled lambda 1.26) (A15.01-K02, A15.01-K15). Frontier multimodal near chance on IntPhys 2 (49-57.5% vs humans 96.44%) (A14.08-K15). Insight labels about 56% of correct solves and also 22.7% of incorrect (B01.04-K01). WM-creativity r = .083 to .17 (B01.08-K02). Training-only results (EIG DPO, QLoRA towers, execution-trace fine-tune) are outside the scaffold (A14.04-K16, A14.08-K20, A20.07-K20, A18.11-K13).
- Type: H, OL, FM, TH. Compute: not compute-matched.
- Bearing on the schema: no forced change; honest non-transfer.

## (b) Conflicts

| # | Topic | Side A (ids) | Side B (ids) | More independent sources | Newer, larger or frontier-model side | Resolved as |
|---|---|---|---|---|---|---|
| 1 | WM training far transfer to Gf | Small positive n-back effects in Au-style scopes (A13.03-K09 cites Au 2015) | Active-control metas near zero: g=0.05 k=67; Gf 0.11; replications null (A13.05-K02, A13.03-K09, A13.05-K06, A13.02-K11) | Side B (up to 6 independent sources on K02) | Prefer larger active-control metas and null replications (disagreement rule) | no far transfer; no warm-up stage |
| 2 | Externalisation helps or hurts | Human gesture production d=.91 / .61 (A16.06-K01, A16.06-K02) | LLM VoT/ASCII often below text-only; ASCII correct 12-50% (A16.06-K18) | Side B has more LLM sources (4) | Prefer 2024-26 LLM failures for our text agent | verify-or-skip; TEST-FIRST typed grids only |
| 3 | Multi-agent vs single | Single beaten at 100 thinking tokens (A17.07-K13) | Single best at 500-5k and 4,800-token match; debate win rate under 20% (A17.07-K13, A16.05-K05, A17.09-K07) | Side B | Prefer matched higher-budget and multi-benchmark LLM results | keep G9; single default |

## (c) Proposed changes

| # | Action | Target | Proposed wording | Claim ids | Strength | Evidence type | Compute | Equal-token test that must pass | SC row |
|---|---|---|---|---|---|---|---|---|---|
| none_02-C1 | NOT-TO-ADD | 4b / G9 | Debate or multi-agent discussion as an operator. Under matched compute it rarely beats vote or CoT (vote 0.7691 vs best debate 0.7377); adding agents often hurts when the single baseline is already strong. | A16.05-K05, A17.09-K07, A17.07-K13 | A | FM, OL | matched (tokens) for A17.07-K13; matched (compute) for A16.05-K05 | Single scaffold vs debate vs self-consistency at equal thinking tokens on our suites; stays out unless debate wins. | - |
| none_02-C2 | NOT-TO-ADD | 4b / G4 | Persona, emotional, cultural, or openness prompts as accuracy or creativity tools. Personas do not beat no-persona on MMLU; emotional gain +1% null; openness tau .03. | A13.09-K11, A13.09-K08, B01.10-K15, A19.04-K17, A19.09-K15, A17.11-K14 | B | OL, FM | not compute-matched | Plain vs persona vs emotional vs cultural wrapper at equal tokens on accuracy and AUT/DAT; stays out unless a wrapper wins. | - |
| none_02-C3 | NOT-TO-ADD | 4b | Temperature sweeps or "be creative" sampling as the diversity mechanism. Temperature is a weak novelty lever and can raise incoherence. | B01.10-K13, B01.10-K11, B01.01-K19 | B | OL, FM | not compute-matched | Structured open-mode draws plus code select vs temperature sweep at equal tokens; stays out unless temperature wins unique-passing ideas. | - |
| none_02-C4 | NOT-TO-ADD | 4b / G7 | A pre-task warm-up or WM-practice stage meant to raise general reasoning. Human far transfer is about g=0.05 to 0.11 with active controls. | A13.05-K02, A13.03-K09, A13.05-K06, A13.02-K11, A13.05-K03 | B | H | not compute-matched | Warm-up drills then item vs plain vs equal-token neutral prefix on held-out reasoning; stays out unless warm-up wins. | - |
| none_02-C5 | CHANGE | O6 | Any change-representation that writes a grid, table or ASCII state must be code-checked against the input before use, and skipped when the task reduces to symbolic computation (VoT 24-26% state accuracy; ASCII 12-50% correct). | A16.06-K18, A16.06-K26, A16.03-K21 | B | FM, OL, H | not compute-matched | Verified typed state vs silent CoT vs best-of-N text at equal tokens on spatial items; keep verify-or-skip if verified state wins and unchecked state loses. | - |
| none_02-C6 | ADD | section 6 logging | Log seeds, model versions and temperature for every run; re-run a sample and report spread. Artifact-bearing SE LLM studies rarely fully reproduce. | A20.10-K13 | C | OL, FM | not compute-matched | Same scaffold twice with logged seeds vs unlogged; keep if logged re-runs show the spread the owner needs for G7 decisions. | - |
| none_02-C7 | NOT-TO-ADD | 4b | Embodied-priming (ACE), infant helper-preference, or unreplicated innate-competence claims as design bases. Large replications are null. | A16.01-K01, A16.07-K08, A14.08-K08, A14.08-K09, A17.12-K03, B01.09-K24 | B | H | not compute-matched | No agent arm required; stays out unless a future equal-token study shows a transferable mechanism. | - |
| none_02-C8 | NOT-TO-ADD | 4b | Attention-map or eye-tracking-alignment routing inside the scaffold. Human-model attention agreement is at most about 22% of methods and does not predict quality. | A20.02-K16, A20.03-K12, A20.03-K13 | B | OL, FM | not compute-matched | Attention-routed reading vs uniform reading at equal tokens; stays out unless routing wins. | - |
| none_02-C9 | ADD | G7 / section 6 eval | When comparing schema arms, prefer sparse IRT-selected item sets where validated, several items per claim, held-out rule types, and report rho with RMSE against a mean baseline. | A13.01-K19, A13.07-K17, A13.05-K03, A13.08-K21 | B | OL, FM | not compute-matched | Full battery vs 100-item sparse set for the same two arms; keep sparse protocol if arm ranking agrees within about 2% error. | - |
| none_02-C10 | TEST-FIRST | O6 | Forced typed externalisation (grid or table) as an optional O6 child on spatial or state-tracking items only, after the verify rule in none_02-C5. | A16.06-K01, A16.06-K02, A16.06-K18 | C | H, FM | not compute-matched | Typed grid vs silent CoT vs best-of-N at equal tokens; add only if grid beats both on spatial items and not on arithmetic-reducible ones. | - |

## (d) What stays as is

- G9 and 4b no debate (A16.05-K05, A17.09-K07, A17.07-K13).
- G4 no persona voters on single-answer problems (A13.09-K11, B01.10-K15).
- G7 pay-for-itself and equal-token rule (A13.05-K03, A13.03-K09).
- G3 unfitted / held-out checks (A13.08-K21).
- G10 reasoning text is not evidence; fragile ToM wording (A17.12-K07, A14.05-K20).
- 4b incubation-by-distraction (B01.09-K24).
- O6 as optional representation change without mandatory drawing (A16.06-K18, A16.06-K26).
- No training / frozen weights (A13.05-K01, A14.04-K16, A20.07-K20).
- Section 1 single program-run agent (A17.07-K13).

## Notes

- Claims in packet: 147. Claims cited in this file: 63.
- Subfield DEEP.md files opened: `A16_.../05_distributed_cognition` §7 and §9; `A16_.../06_gesture_and_thinking` §7 and §9; `B01_.../10_individual_differences_and_stimulation` §7 and §9; `A13_.../05_working_memory_training_transfer` §7 and §9.
- Most of A15, A18, A19, B02 and large parts of A14 are human-only, comparative, or cultural background with no scaffold lever. Two refuted rows (A19.03-K21, A20.07-K07) are cite-bans only. No new schema part is warranted from this chunk; the actionable residue is 4b bans, an O6 verify-or-skip caution, and logging/eval hygiene. SCHEMA_CANDIDATES had no row match for the top claim ids searched.
