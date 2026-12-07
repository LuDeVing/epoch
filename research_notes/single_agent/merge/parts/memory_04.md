# Part memory_04: Memory (chunk 4 of 4)

Packet: `memory_04.jsonl`. Claims read: 119 (118 established, 1 established-in-trained-models/untested-for-prompting, 0 refuted). Fields covered: 27.
Current schema text for this part, in one or two sentences: Section 5 holds lessons (one line by problem class, shown after the first attempt, trusted after help on two different problems) [S]; a code-held class record of pass rate, agreement accuracy, and operator solves [D]; and a planned subgoal library of reusable rules or helpers offered by similarity [D].

## (a) What the evidence says

### A1. Admit curated, outcome-checked memory only; add-all and unchecked self-written stores lower success.
- Evidence: add-all fell vs a small fixed store in 4 of 4 agents (RegAgent 67.5 to 55.5; AgentDriver 40.1 to 32.3; CIC-IoT 71.5 to 59.9); strict filtering raised scores (70.95, 51.0, 85.4); Dynamic Cheatsheet full-history 26.7 vs 50.0 (D05.06-K19). Same RegAgent family: verified-only 70.95 vs add-all 55.5 vs fixed 67.5 (E04.07-K20; same once). Full-history 6.7% on GPT-4o AIME 2024 (baseline 20.0%, DC-RS 40.0%); SkillsBench curated +18.2 to +24.8 pp, self-generated -8.1 to -11.5; ungated Dynamic Cheatsheet 0.136 vs ReAct 0.429 WebShop (E16.05-K15). Outcome admission helps; model-grade or add-all hurts; RSEA no-gate 100% in-sample vs 66.7% test (E16.05-K20). Skill libraries help only when curated/verified/small; agent-written skills -8.1 to -11.5 (F02.10-K12; same SkillsBench once). Without held-out regression gate accuracy fell 0.33 vs 0.43 no-evolve; 37% proposals rejected; OpsHarness needs inner+outer gates (E08.02-K17, E08.02-K26; same OpsHarness once).
- Type: FM, OL. Compute: not compute-matched.
- Bearing on the schema: goes beyond current trust rule; supports a write gate and small store.

### A2. Verified skill or subgoal libraries raise long-horizon and repeat-structure success when structure repeats.
- Evidence: DreamCoder list tasks 3.7% to 79.6%, search 235 s to 40 s; LILO +33.14 REGEX, +2.26 CLEVR, +20.42 LOGO; OOPS 1000x (C11.07-K08). Voyager 63 unique items, 3.3x best baseline, plateaus without skill library; Generative Agents TrueSkill 29.89 full vs 21.21 none (D06.09-K10, D06.05-K26; same family once). Hierarchical libraries 42 vs 21% success (E04.07-K17; Voyager once). Buffer of Thoughts Game of 24 3.0 to 82.4, Checkmate-in-One 36.4 to 86.4; Dynamic Cheatsheet AIME 23.3 to 50.0; AWM +12.0 WebArena (E16.05-K14); AWM 35.5 vs 23.5 (E08.07-K13; same AWM once). Transfer small and positive: ExpeL HotpotQA to FEVER 58 to 70; EvoSkill +5.3; MSCE mean +3.93; ReasoningBank +4.6 / +2.2 / +4.7 (E16.05-K16).
- Type: FM, OL, SIM. Compute: not compute-matched (DreamCoder search-time is wall-time, not equal-token).
- Bearing on the schema: supports planned subgoal library [D] as verified helpers, not raw dumps.

### A3. Few retrieved items beat many; first good case carries most of the gain.
- Evidence: ReasoningBank WebArena-Shopping 0 items 39.0, 1 item 49.7, 2 46.5, 3 45.5, 4 44.4; SkillsBench 1 skill +18.0, 2-3 +19.0, 4 or more +10.1 pp; compact +19.0 vs comprehensive +0.7; equal-token rich-vs-small cap untested (E16.05-K23). Memento: K=0 59.9 F1, K=4 64.5, K=32 63.9; OOD +4.7 to +9.6 (E11.05-K13). Case-based fallacy classifier: small sets best, more cases hurt (D07.08-K18).
- Type: FM, OL. Compute: not compute-matched (no equal-token k-sweep in E16.05-K23).
- Bearing on the schema: retrieve a short top set, not the whole store.

### A4. Key memory by problem class or skill label, not surface similarity alone.
- Evidence: skill labels +11.6 over CoT on MATH (42.2 to 53.88), +3.5 over topic-based; Buffer of Thoughts Game of 24 82.4; AIME curated abstract 50.0 vs raw similarity 43.3 vs baseline 23.3 (Claude 3.5 Sonnet 2024; n=30; instruction-only 36.7) (E06.05-K12). Similarity wins mainly on near-duplicates (MathQA 69.5 vs 42.5); similarity demos propagate mistakes (46.9% vs 25.8%) (E06.06-K13). Irrelevant exemplars fall below no-example (GSM8K 11.0 vs 15.4) (E06.06-K07).
- Type: FM, OL. Compute: not compute-matched.
- Bearing on the schema: supports lessons by problem class; weakens surface-only "offered by similarity".

### A5. Class record must hold strength (k of n), shrink thin rates, and supply rates in code; model-recalled priors fail.
- Evidence: James-Stein total squared error .022 vs .077 (ratio 3.5) on 18 baseball players (D02.03-K06). Prior needs explicit strength (Carnap lambda, ESS, pseudo-counts) (D02.03-K07). Model-recalled base rates track field similarity (Spearman 0.87-0.94) and run against the true prior (-0.84 to -0.90); recalled priors inconsistent (2-4% stated, 10-30% used) (D02.03-K13). Less-is-more crossover: TTB beats regression at 20 training cases, reverses at 100; LLM-feature knee near 100 positives (E18.02-K02).
- Type: H, TH, OL, FM. Compute: not compute-matched.
- Bearing on the schema: sharpens class record [D] beyond bare pass rate.

### A6. Keep revised beliefs and candidate sets in an external code ledger, not only in the prompt or weights.
- Evidence: weight edits leave implied facts unchanged (0.97 to 0.01 when it should change); in-context/external beats ROME by 10 to 29 points; MeLLo 85-91 on MQuAKE-T (D02.06-K13). BeliefBank raises consistency about 72.5% to about 96% and F1 69.3 to 85.8 (D02.08-K04). Prompt-listed candidates 6.4 vs 7.24 questions but in-context tracking is unreliable; ledger in code (E08.04-K09). Conversation-only facts vanished at first compaction in 106 of 108; no method exceeds 28% on multi-hop stale overwrite (F02.09-K26). MemGPT GPT-4 retrieval 32.1 to 92.5, yet MemoryAgentBench MemGPT 28.3 vs plain long context 42.3 (F02.09-K06).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports code-held stores; managed memory is task-specific vs full context.

### A7. Lessons from failures help when gated by an external check; ungated failure dumps can hurt.
- Evidence: Reflexion/ExpeL feedback helps when unit tests exist (D05.05-K25). ExpeL ALFWorld 'put' 50 to 83 with ADD/EDIT/UPVOTE/DOWNVOTE; Hypotheses-to-Theories +10 to 30 over CoT (D03.04-K15). Reflexion +22 ALFWorld, +20 HotpotQA; ExpeL insights+retrieval 59.0 vs ReAct 40.0 (E08.07-K14). Failures +3.2 pp ReasoningBank (46.5 to 49.7) but AWM 44.4 to 42.2 with failures; self-authored skills -8.1 to -11.5; AWM 40.8 vs 41.7 no-memory on Claude-3.7-sonnet (E04.06-K15).
- Type: FM, OL. Compute: not compute-matched.
- Bearing on the schema: supports post-attempt lessons with a verifier; forbids ungated failure dumps.

### A8. Structured summaries and notebooks help some tasks; raw history or LLM summaries can lose on coding and recall.
- Evidence: sufficient-stat summary beats raw history for Gemini Flash MAB few-shot (50.2 vs 27.5) but raw better for fine-tuning (65.6); SWE-bench Verified summary 53.8 vs mask 54.8 and +13-15% length (C12.07-K10). Bandit prompts need summarised history; Flash 27.7 to 32.2, Pro 45.5 to 59.6 (E14.02-K10). Notebook largest scaffold gain (Claude 3.5 up to 56.1%) (E10.06-K15). Mem0 57.68 vs full context 92.85 GPT-5-mini; other study: memory with over 90% fewer tokens competitive, adversarial 77.64 vs 52.94 (D06.09-K23).
- Type: FM, OL. Compute: not compute-matched.
- Bearing on the schema: short notes plus searchable log beat one fixed summary policy.

### A9. Graph memory helps temporal or multi-hop at matched tokens, with high build cost; flat wins single-hop.
- Evidence: HippoRAG 2Wiki R@5 89.5 vs 68.2; token-matched RAG erases overall graph edge (69.33 vs 69.01) while temporal remains (36.71 vs 50.60) (E15.03-K14). Gains about 2-3 overall and about 14 on temporal at matched tokens (E15.03-K18; same once). Build: 9.2M input and 3.0M output tokens to index 11,656 passages (E15.03-K19).
- Type: FM. Compute: matched (tokens) on query comparison.
- Bearing on the schema: optional retrieval form; route by query type if added.

### A10. Human expertise, CTA, and bias-education claims have thin transfer to agent memory.
- Evidence: structured-position edge large, random residual small (meta r = .41, trim-and-fill r = .29) (E16.05-K01, E04.07-K01); STM-only chunking fails (E16.05-K04). CTA meta SMD 1.36 / 2.06 with high heterogeneity (E04.06-K02); rare events undersampled (E04.06-K08). "Be careful" and bias checklists fail or give modest LLM gains (E01.05-K03, E01.05-K04, E01.05-K12); already in 4b. Cognitive Workspace: no evidence (F02.08-K11). Position papers only (E10.05-K14). Mentorship human-only (E15.05-K08).
- Type: H, TH, OL. Compute: not compute-matched.
- Bearing on the schema: no new memory elements from these.

### A11. Many packet claims are off-part or weak for section 5.
- Evidence: DDx scores (E01.03-K16); LogiQA (D05.04-K15); Embers (D05.06-K08); Vending-Bench (E17.04-K14, E17.06-K16); legal retrieval (E11.05-K11); bio search cost (E07.07-K22); Turing-completeness (D03.10-K05); trained Countdown traces (D03.07-K22); prototypes (F01.08-K17); construction NLI (F01.09-K04); team cognition r=.29 (F02.04-K15); BAS vs ECE (F03.10-K13); source popularity (F03.08-K22).
- Type: mixed. Compute: n/a.
- Bearing on the schema: no change forced.

## (b) Conflicts

| # | Topic | Side A (ids) | Side B (ids) | More independent sources | Newer, larger or frontier-model side | Resolved as |
|---|---|---|---|---|---|---|
| 1 | Managed memory vs full long context | Memory competitive with far fewer tokens; adversarial 77.64 vs 52.94 (D06.09-K23 Terranova; D06.09-K14; F02.09-K06 MemGPT gains) | Mem0 57.68 vs full context 92.85 GPT-5-mini; MemoryAgentBench MemGPT 28.3 vs plain 42.3 (D06.09-K23 Pollertlam; F02.09-K06) | Tied | Prefer 2025-2026 full-context win for raw recall; prefer token-cut papers for long sessions | open: short notes plus searchable raw log; do not replace full context when it fits |
| 2 | Failure-derived lessons | ReasoningBank +3.2 pp; Reflexion/ExpeL with external signals (E04.06-K15, D05.05-K25, D03.04-K15, E08.07-K14) | AWM 44.4 to 42.2 with failures; self-authored skills -8.1 to -11.5 (E04.06-K15, E16.05-K15, F02.10-K12) | Side A on verified reflection | Both FM; favour gated failure lessons only | admit failure lessons only with outcome gate |
| 3 | Code summary vs raw history | Sufficient stats beat raw for in-context MAB (50.2 vs 27.5) (C12.07-K10, E14.02-K10) | Fine-tuning prefers raw (65.6); SWE-bench summary 53.8 vs mask 54.8 (C12.07-K10) | Same claim family | Frontier coding favours B | open by task: counts for bandits; raw or mask for coding |
| 4 | Graph vs flat retrieval | Graph helps temporal/multi-hop (~14 points temporal at matched tokens) (E15.03-K14, E15.03-K18) | Flat wins single-hop; overall edge erased at matched tokens (69.33 vs 69.01); high build cost (E15.03-K14, E15.03-K19) | Graph 3-4 sources | Matched-token overall null favours conditional use | route by query type; default flat |

## (c) Proposed changes

| # | Action | Target | Proposed wording | Claim ids | Strength | Evidence type | Compute | Equal-token test that must pass | SC row |
|---|---|---|---|---|---|---|---|---|---|
| memory_04-C1 | CHANGE | section 5 lessons | "Lessons stay one line by problem class and appear only after the first attempt. Admit a lesson only when an outcome check on held-out or different-problem cases shows gain (keep the two-problem trust rule as that check). Never add-all. Never trust unchecked self-written skills. Prune entries whose reuse success is low." | D05.06-K19, E04.07-K20, E16.05-K15, E16.05-K20, F02.10-K12, E08.02-K17, E08.02-K26, D05.05-K25, D03.04-K15 | B | FM, OL | not compute-matched | Arms: no memory; add-all; model-graded admit; held-out outcome gate. Equal total tokens including memory block. Keep the gate if it beats no-memory and never falls below no-memory on the target model. | SC41 |
| memory_04-C2 | ADD | section 5 lessons / retrieval | "Show at most 1 to 3 short retrieved lessons or templates per step. Cap the memory block. Prefer compact class-keyed entries over long history dumps." | E16.05-K23, E11.05-K13, D05.06-K19, E16.05-K15, D07.08-K18 | B | FM, OL | not compute-matched | Top-1 vs top-3 vs top-8 vs full history at equal token budget on a stream with repeated structure; keep 1-3 only if accuracy holds and tokens do not rise. | SC41 |
| memory_04-C3 | CHANGE | section 5 class record | "Class record stores k of n (or ESS) beside every rate, shrinks thin per-class rates toward a pooled mean, and is read by code at S0. Never ask the model to recall the base rate." | D02.03-K06, D02.03-K07, D02.03-K13, E18.02-K02 | B | H, TH, OL, FM | not compute-matched | Gate with (k,n) shrunk rates vs bare rate vs model-recalled prior at equal tokens on classes with n under 10; keep (k,n) if Brier or accuracy-per-token wins. | SC28 |
| memory_04-C4 | CHANGE | section 5 subgoal library | "Subgoal library stays [D]: store verified or compressed reusable helpers (rules or programs), keyed by problem class or skill label, offered only on structural match. Do not dump raw trajectories. Keep off until it beats no-library and raw-history at equal tokens." | C11.07-K08, D06.09-K10, E16.05-K14, E16.05-K16, E04.07-K17, E08.07-K13, E06.05-K12, F02.10-K12 | B | FM, OL, SIM | not compute-matched | No library vs raw trajectories vs verified class-keyed helpers at equal tokens on a family with shared subroutines; keep helpers only if they win accuracy per token and do not fall below no-library. | SC56 |
| memory_04-C5 | ADD | section 5 / S9 write path | "Every memory write passes a regression gate: no accuracy drop on source cases and none on a held-out set stratified by problem family. Reject writes that fail either gate." | E08.02-K17, E08.02-K26, E16.05-K20, D05.06-K19 | B | FM, OL | not compute-matched | Write with inner gate, outer gate, and no gate over a multi-window stream at equal tokens; keep gates if held-out accuracy stays at or above no-evolve. | SC41 |
| memory_04-C6 | NOT-TO-ADD | 4b | "Add-all episode memory, unchecked self-authored skill files, or a growing ungated cheatsheet as the default store." | D05.06-K19, E16.05-K15, E16.05-K20, F02.10-K12, E04.07-K20, E08.02-K17 | B | FM, OL | not compute-matched | Add-all vs gated vs none at equal tokens; keep NOT-TO-ADD unless add-all beats both on held-out accuracy without raising tokens. | SC41 |
| memory_04-C7 | NOT-TO-ADD | 4b | "Bias-name checklists, 'be careful' lines, or a single composite bias score stored as memory guidance." | E01.05-K03, E01.05-K04, E01.05-K12, E04.09-K05, E04.09-K28 | B | H, OL, FM | not compute-matched | Awareness or checklist prompt vs baseline at equal tokens on BiasMedQA-style items; keep NOT-TO-ADD unless the checklist beats baseline. | - |
| memory_04-C8 | TEST-FIRST | section 5 retrieval form | "Optional router: flat retrieval by default; graph path only for temporal or comparison multi-hop when build-plus-query tokens still win." | E15.03-K14, E15.03-K18, E15.03-K19 | B | FM | matched (tokens) on query comparison | Flat vs graph vs routed at equal total tokens including build amortised; keep router only if it beats flat overall without harming single-hop. | - |

## (d) What stays as is

- Lessons keyed by problem class and shown after the first attempt (E06.05-K12, D07.05-K10, E01.07-K10).
- Lesson trust after help on two different problems (D05.06-K19, E16.05-K20, D05.05-K25).
- Class record held in code and read by S0 (D02.03-K13, D02.03-K07).
- Subgoal library remains planned [D], not required (C11.07-K08, F02.10-K12, E16.05-K14).
- 4b against slow-down prompts and bias checklists (E01.05-K03, E01.05-K04, E01.05-K12).

## Notes

- Claims in packet: 119. Claims cited in this file: 70.
- Subfield DEEP.md files opened: E16_chess_and_game_expertise/05_chunks_and_templates; D05_critical_thinking_research/06_generalisability_and_transfer; E08_troubleshooting_and_fault_diagnosis/02_expert_novice_differences; D06_philosophy_of_mind/09_extended_and_situated_mind; D02_epistemology_and_bayesian_epistemology/03_the_problem_of_the_priors.
- Caveats: almost no equal-token scaffold tests in this chunk; many agent numbers are one lab per system; Voyager/ExpeL/AWM/RegAgent families recur across ids (counted once per study where noted); D03.07-K22 is trained-only; Cognitive Workspace is no evidence (F02.08-K11); Game of 24 jumps partly from reused Python solvers (E16.05-K14); AIME abstract-memory cell uses only 30 questions (E06.05-K12).
