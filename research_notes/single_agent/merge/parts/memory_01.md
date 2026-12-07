# Part memory_01: Memory (chunk 1 of 4)

Packet: `memory_01.jsonl`. Claims read: 119 (119 established, 0 refuted). Fields covered: 10.
Current schema text for this part, in one or two sentences: Section 5 keeps one-line lessons by problem class, shown after the first attempt and trusted after help on two problems; a class record in code for S0; and a planned subgoal library offered by similarity.

## (a) What the evidence says

### A1. Ungated add-all memory and unfiltered model-written skills hurt; verified admission helps.
- Evidence: add-all and coarse LLM-judge filters let errors accumulate; strict selection let AgentDriver close and pass an error-free gap after about 2000 executions (A02.03-K29). Dynamic Cheatsheet Sonnet AIME 2024 23.3 to 50.0 curated vs 26.7 append-everything; GPT-4o 20.0 to 6.7 under append-everything (A02.03-K32). Self-generated skills fell 8.1 to 11.5 pp below no skills; unfiltered skills also hurt (-1.2 pp text, -4.1 pp code) (A05.02-K16). Gated pool 72%, 10 points above ungated best; family-scoped skills 0.816 vs 0.713 global (A05.02-K34). Four GPT-4o-mini agents: add-all below fixed memory (EHRAgent 13.05 vs 16.75) while strict evaluator scored above (38.50; RegAgent 70.95 vs 67.53) (A06.03-K08; same A08.03-K20). Experience-following: RegAgent 55.48 vs 70.95; AgentDriver 32.32 vs 51.00; Evo-Memory ExpRAG 0.59 to 0.25 with failures stored (A06.11-K05). Unfiltered libraries worse than a small verified one (A10.03-K20). Snowballed hallucinations in 95% of failed cases; length bias A=13.18 propagates (A07.03-K20).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports the two-problem trust gate; goes beyond it (require a code or held-out check; ban append-all).

### A2. Curated libraries raise pass rate when tasks share structure; random or forced retrieval can fall below no memory.
- Evidence: curated procedural skills 33.9% to 50.5% (+16.6 pp, 87 tasks, 18 configs, 9,396 trajectories); partial replication +24.7 to +36.0 pp (A02.03-K11). LEGO-Prover verified lemmas +3.3 (50.4 vs 47.1) (A02.03-K32). ALFWorld ExpeL: ReAct 40.0, random 42.5, task-similarity 59.0; TravelPlanner GPT-4o 12.88 no memory to 6.72 random and 8.25-8.95 similarity; Dynamic Cheatsheet hurt GPT-4o GPQA 57.1 to 55.1 (A06.11-K03). Voyager diamond pickaxe 19 vs 36 iterations without library; AWM +24.6% Mind2Web, +51.1% WebArena; self-generated ALFWorld 73 to 89 (A08.03-K14). AWM +12.0 WebArena; BoT Game of 24 82.4% vs ToT 74.0% (A10.03-K17). Gain vs task similarity r=0.717 / 0.563; BabyAI Gemini memory below no-memory (0.56 vs 0.61) (A06.11-K12). Behavior handbook cut reasoning tokens up to 46% at matched or better accuracy; MC2 MATH-500 85.13 vs 78.93 CoT-SC (A04.04-K18).
- Type: OL, FM. Compute: A04.04-K18 matched (accuracy at fewer or equal tokens); others not compute-matched.
- Bearing on the schema: supports planned subgoal library [D]; needs similarity threshold and verified admits.

### A3. Compact, few, scoped entries beat long dumps; collisions and cue overload are real.
- Evidence: compact +19.0, standard +21.5, detailed +14.5, comprehensive +0.7 pp; 4 or more skills +10.1 vs +18.0 to +19.0 for 1 to 3 (A05.02-K17). At stream position 200, 52% of BFCL-Miss and 46% of BFCL-Base retrieve opposite-workflow memory (A02.03-K16). Cue overload in dense retrievers and RAG with related distractors (A06.02-K07). GPT-4 fan accuracy 0.991 to 0.915 at list size 32 (A06.04-K03). Hard distractors cut Llama2 from 0.5642 to 0.4068/0.3815/0.3626 with 1/2/4 ADORE distractors; retrieval caused 73% of 240 reviewed failures (A06.01-K20; same A06.04-K08). Memento K=0 59.9/72.2, K=4 64.5/78.5 best, K=32 63.9/78.1 (A06.11-K08). Best top-k is model-dependent; some peak below k=5 then fall under no-retrieval (A06.04-K27). Store used conditions only (A02.03-K02).
- Type: OL, FM, H. Compute: not compute-matched.
- Bearing on the schema: supports one-line lessons; goes beyond it (cap shown entries at 1 to 3; unique scoped keys).

### A4. Same-key supersession and proactive interference collapse latest-value recall; overwrite or hide in code.
- Evidence: latest-value accuracy falls roughly log-linearly as superseded values accumulate (A06.03-K01; same A06.04-K04, 46 keys, 3 to 400 updates, about 35 models). PI worse than RI: Cohen d=1.73 across 39 models; earliest-state near 98-100% while latest collapses (A06.04-K16; same A07.08-K22). Of 9,753 PI errors: 56.1% same-key intrusions, 42.5% retrieval failures, 0.2% hallucinated absent values; another study reports growing hallucination share at high load (A06.03-K02). Outdated knowledge: 23-54% outdated responses, accuracy drop 6-31%; best model 55.2% on STALE (A06.03-K12; same A06.05-K21: GPT-4o-mini 8.7%). Keyed memory 92.9% vs 70.4% current-value; 70.3% of prompts expose a stale value (A06.10-K16). Same-slot conflicts cut update uptake (-0.32, -0.48 vs unrelated) (A06.04-K18).
- Type: FM, OL. Compute: not compute-matched.
- Bearing on the schema: goes beyond current text (no supersession rule today).

### A5. Reasoning-class models are hurt by full worked traces; short distilled notes remove the harm.
- Evidence: one retrieved CoT demo cost about 6 to 16 AIME-2025 points and three cost up to 35; GPQA Diamond 1 to 8 points; short insights removed the harm (R1-Distill-14B AIME 50.0 to 60.0) (A08.03-K18). Qwen2.5-72B-Instruct GSM8K: 8-shot 95.75, zero-shot-fixed 95.83; static examples about no gain for small reasoning models on AIME 2025 (A05.01-K03). Worked-example help fades then reverses as expertise rises (A05.01-K02). Older weaker models still gain: GSM8K 17.9 to 56.9 PaLM 540B; 15.4 to 48.5 text-davinci-002 (A08.03-K08). Gated model-written cases can replace human ones: Reinforced ICL plateaus near 25 examples about 5 points above ground-truth ICL on MATH500 (A05.01-K20).
- Type: FM, OL. Compute: not compute-matched.
- Bearing on the schema: supports show-after-first-attempt and one-line lessons; goes against full traces in the library for reasoning models.

### A6. Retrieval keys and write form decide what is usable later.
- Evidence: ExpeL task similarity 59.0 vs reasoning-step 48.5; Skill-KNN Spider 78.3 vs 74.6; EPR beat BM25 about 6 to 11 points (A06.11-K04; same A06.11-K23). Parametric memory cue-direction locked: GPT-3 reverse 0.0% vs 96.7% same direction (A06.01-K12). Rare tokens beat semantic similarity for entities: BM25 72.0 vs DPR 49.7 (A06.02-K10). Hybrid needed; BM25 collapses (-89%) under synonym substitution (A06.02-K12). Short notes drop aspect, hedges and dates (A06.07-K15); summaries omitted central details 51.6% and 60% had a hallucinated addition (A06.10-K22). Reflection or linked notes beat raw-trace memory (A06.07-K16); write-time linking helps multi-hop (A06.07-K17).
- Type: OL, FM, H. Compute: not compute-matched.
- Bearing on the schema: goes beyond "offered by similarity" (prefer usefulness keys; keep source wording or gist-plus-source).

### A7. Class record and calibration belong in code from graded outcomes, not prompt-only confidence.
- Evidence: 8 graded outcomes in context barely raised AUROC for GPT 4.1 and Sonnet 3.5 (A03.07-K09). Finetuning on about 1,000 graded examples beats prompting; LoRA+Prompt AUROC 80.0/85.1/70.2 vs zero-shot 56.9/66.2/47.1 (A04.02-K18; related A03.07-K22). Overconfidence facets weakly correlate (cross-task r about 0.1) (A03.07-K05). Zero-shot mastery prediction poor: AUC 0.512-0.559 (A05.08-K05). Extended BKT ~DKT on average; logistic with good features leads DKT on 4 of 9 datasets (A05.08-K03). Question text beats bare ids for transfer (A05.08-K08).
- Type: H, OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports class record kept in code and read by S0.

### A8. Position, history length and latent constraints degrade use of stored material.
- Evidence: middle-of-context can drop below closed-book (GPT-3.5 56.1% vs oracle 88.3%); accuracy falls 0.92 to 0.68 at 3,000 tokens (A07.03-K18; same A07.09-K21). Observation masking (last 10 turns) cut cost about 51 to 57% with solve rate equal within CIs in most setups; Gemini 2.5 Flash thinking fell 40.4 to 36.4 masked and 31.4 summarised (A08.02-K15). Prospective memory fails more as context grows (up to 73 points lost) (A07.08-K20). Multi-turn: 39 percent average drop over 200k simulated conversations (A08.06-K20). Agents copy similar retrieved records (A07.03-K21).
- Type: OL, FM. Compute: A08.02-K15 roughly outcome-matched at lower cost; others not compute-matched.
- Bearing on the schema: supports few carefully placed lessons; trim old tool history in code.

### A9. Several human memory effects are design priors only until equal-token agent tests exist.
- Evidence: spacing reliable for verbal recall (d = 1.1) but lag rule mixed (A05.04-K03); LLM Markov spacing 100-400 steps on small synthetic tasks (A05.04-K21). Retrieval practice beats restudy on delayed tests (d about 0.8-1.2) with 2026 Prolific nulls (A06.07-K01); no Roediger-style LLM agent experiment found (A05.03-K31). Publication-bias correction can shrink testing-effect means near zero (A05.03-K27). Near transfer g=0.80 or 0.44-0.46 (A05.05-K10). Context reinstatement small (d=.28) (A06.01-K03). Chess chunks: masters about 92% game vs about 19% random (A10.06-K06); digit span 7 to about 79 domain-bound (A10.03-K09).
- Type: H, SIM. Compute: not compute-matched.
- Bearing on the schema: no decided change; spacing and test-before-trust stay TEST-FIRST.

### A10. Gist-plus-lookup and self-built verified libraries are plausible; learned retrieval adds little over similarity.
- Evidence: ReadAgent gist extends context 3.5x to 20x; QuALITY 86.16% to 87.17% vs 85.83% full text (A06.05-K11; same A08.08-K20). Self-generated exemplars can tie or beat retrieved ones by model strength (A08.03-K13). Memento Q-learned 85.44 vs 84.85 similarity (A06.11-K11). Irrelevant demos fall to 11.0 while invalid but relevant CoT keeps about 81 percent of CoT accuracy (A05.01-K06). Stored examples must be self-contained (A05.01-K05).
- Type: OL, FM, H. Compute: not compute-matched.
- Bearing on the schema: supports self-built verified library; learned bandit retrieval is not first.

## (b) Conflicts

| # | Topic | Side A (ids) | Side B (ids) | More independent sources | Newer, larger or frontier-model side | Resolved as |
|---|---|---|---|---|---|---|
| 1 | Similarity case retrieval helps vs hurts | Usually beats no/random: ALFWorld 59.0 vs 40.0/42.5; curated skills +16.6 pp (A06.11-K03, A02.03-K11, A08.03-K14) | Can fall below no memory: TravelPlanner 12.88 to 8.25-8.95; GPQA 57.1 to 55.1; BabyAI 0.56 vs 0.61; failures stored 0.59 to 0.25 (A06.11-K03, A06.11-K12, A06.11-K05) | A (5 sources on K03) | Newer 2025-2026 papers favour conditional help. Applied newer-and-larger rule toward gated similarity with skip | Verified similarity only when near enough; else skip. Threshold open |
| 2 | Full worked traces in context | Large CoT gains on older weak models: GSM8K 17.9 to 56.9; 15.4 to 48.5 (A08.03-K08) | Reasoning models lose 6 to 35 AIME points on full demos; short insights remove harm (A08.03-K18, A05.01-K03) | Tied at 2 sources each | B is newer frontier/reasoning (2025). Applied newer-and-larger rule toward B | Distilled notes not full traces for reasoning models |
| 3 | PI error mix under many updates | Same-key intrusions 56.1%, retrieval failures 42.5%, hallucinations 0.2% (A06.03-K02, 2026) | Growing hallucinated-value share at highest loads (A06.03-K02, 2025) | Tied inside one claim | 2026 54-model study larger/newer | Prefer intrusion/miss logging; hallucination share open by load |
| 4 | Stereotype retention in transmission chains | ChatGPT-3 retained stereotype-consistent and threat content (A06.05-K24) | Toxicity decays in other multi-turn LLM chains (A06.05-K24) | Tied | Mixed 2023 vs 2025 | Open; no stereotype filter from this packet alone |

## (c) Proposed changes

| # | Action | Target | Proposed wording | Claim ids | Strength | Evidence type | Compute | Equal-token test that must pass | SC row |
|---|---|---|---|---|---|---|---|---|---|
| memory_01-C1 | CHANGE | section 5 lessons | Admit a lesson only after a code or held-out with/without check on something the answer was not fitted to. Never append every run. Ban ungated model-written skills. Trust still requires help on two different problems. | A02.03-K29, A02.03-K32, A05.02-K16, A05.02-K34, A06.03-K08, A06.11-K05, A08.03-K20, A10.03-K20, A07.03-K20 | B | OL, FM | not compute-matched | Arms: no lessons, add-all, LLM-judge gate, code/held-out gate, equal tokens on 100+ items. Keep code gate if it beats add-all and ties or beats no-lessons without raising repeated errors. | SC41 |
| memory_01-C2 | CHANGE | section 5 lessons | Keep lessons to one compact line by problem class. Show at most 1 to 3 after the first attempt. Scope each lesson to its class and trigger facts; do not apply across classes. | A05.02-K17, A05.02-K34, A02.03-K16, A02.03-K02, A05.01-K05 | B | OL, FM | not compute-matched | One-line vs paragraph vs 4+ lessons, and scoped vs global apply, equal tokens. Keep compact scoped form if pass rate wins or ties with fewer tokens. | SC41 |
| memory_01-C3 | CHANGE | section 5 subgoal library | Subgoal library entries are verified solved subgoals stored as short distilled rules or helper notes, not raw traces. Offer by similarity with small k (about 1 to 4, tuned on a held-out split). Skip lookup when no near match. For reasoning-class models prefer notes over full CoT demos. | A02.03-K11, A02.03-K32, A06.11-K03, A06.11-K08, A06.11-K12, A08.03-K14, A08.03-K18, A08.03-K20, A04.04-K18, A10.03-K17 | A | OL, FM | matched (tokens) for A04.04-K18; others not compute-matched | No library vs random verified vs similarity verified vs raw-trace library, equal tokens, templated vs new-structure splits. Keep if similarity-verified beats no library and random, and distilled notes beat raw traces on a reasoning model. | SC74 |
| memory_01-C4 | ADD | section 5 | Same-key updates replace or hide superseded values in code. Do not leave conflicting versions in the working retrieve set. Log stale-answer rate. | A06.03-K01, A06.03-K12, A06.04-K04, A06.04-K16, A06.04-K18, A06.10-K16, A06.05-K21 | B | FM, OL | not compute-matched | Append-only vs replace-in-code vs hide-with-archive on a same-key update stream at equal tokens. Keep replace or hide if latest-value accuracy rises and stale answers fall. | - |
| memory_01-C5 | ADD | section 5 | Retrieval uses unique diagnostic keys (task or skill description plus class). Cap rivals per key. Drop near-miss distractors that fail a distraction check. Prefer hybrid lexical plus semantic routing for ids and names. | A06.02-K07, A06.01-K07, A06.01-K20, A06.04-K08, A06.02-K10, A06.02-K12, A06.11-K04, A06.11-K23 | B | OL, FM, H | not compute-matched | Unique-key plus distractor-drop vs plain top-k similarity, equal tokens and equal k. Keep if accuracy rises without losing hit rate on rare entities. | SC54 |
| memory_01-C6 | CHANGE | section 5 class record | Keep the class record in code: plain pass rate, agreement-right rate, operators that solved, and a per-class mapping fit from graded outcomes. Do not trust prompt-only confidence or prompted mastery estimates. | A03.07-K09, A03.07-K22, A04.02-K18, A05.08-K05, A05.08-K03, A04.04-K18 | B | OL, FM, H | not compute-matched | Prompted confidence vs code-fit per-class map from about 1000 labelled runs, equal tokens at decision time. Keep the code map if calibration or routing accuracy wins. | - |
| memory_01-C7 | NOT-TO-ADD | 4b | Append-all experience memory; unfiltered self-authored skill pools; always-on full CoT or whole-library dumps for reasoning models; learned or bandit retrieval before a plain verified similarity library works. | A02.03-K32, A05.02-K16, A06.11-K05, A08.03-K18, A06.11-K11, A06.04-K27 | B | OL, FM | not compute-matched | Each banned idea vs verified compact library at equal tokens. Ban stands unless the idea wins pass rate without raising repeated errors. | SC41 |
| memory_01-C8 | TEST-FIRST | section 5 lessons | Spaced re-show of stored lessons, and a regenerate-before-reread check on delayed items. | A05.04-K03, A05.04-K21, A06.07-K01, A05.03-K31 | C | H, SIM | not compute-matched | Spaced re-checks vs massed vs none, and regenerate-before-read vs reread, equal tokens on delayed held-out items. Adopt only if delayed pass rate rises. | - |

## (d) What stays as is

- Lessons shown after the first attempt, never before (A05.01-K02, A05.01-K03, A08.03-K18).
- One-line lesson form by problem class (A05.02-K17).
- Two-problem trust before a lesson is trusted (direction matches A02.03-K29, A05.02-K34).
- Class record kept in code and read by S0 (A03.07-K09, A04.02-K18, A05.08-K05).
- Subgoal library remains planned [D], offered by similarity, not promoted to [E] until our equal-token test (A06.11-K03, A02.03-K11).

## Notes

- Claims in packet: 119. Claims cited in this file: 77.
- Subfield DEEP.md files opened: A02/03_impasse_chunking; A05/02_expertise_reversal; A06/11_CBR; A06/03_interference; A08/03_worked_examples (section 7 only).
- Chunk 1 of 4. Many A06/A07 findings are human-only priors; large library gains often sit on templated tasks. Packet ids absent from SCHEMA_CANDIDATES; SC by topic (SC41, SC54, SC74). Few claims are token-matched; A04.04-K18 supports strength A on memory_01-C3.
