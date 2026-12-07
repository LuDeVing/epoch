# Part memory_02: Memory (chunk 2 of 4)

Packet: `memory_02.jsonl`. Claims read: 119 (119 established, 0 refuted). Fields covered: 17.
Current schema text for this part, in one or two sentences: Section 5 keeps one-line lessons by problem class, shown only after the first attempt and trusted after helping on two different problems [S]; a code-held class record for S0 [D]; and a planned subgoal library of solved subgoals offered by similarity [D].

## (a) What the evidence says

### A1. An add-everything lesson store is worse than a small fixed or gated store.
- Evidence: add-all RegAgent 55.48 (4100 records) vs fixed 67.53 (100); AgentDriver 32.32 vs 40.11; CIC-IoT 59.90 vs 71.50; EHRAgent 13.05 vs 16.75 (B04.02-K23, C02.03-K11; same B05.03-K22, B05.10-K12). Strict outcome-checked addition gains 3 to 22 points; add-all lowers accuracy 3 to 12 points below a fixed small memory (B05.03-K22). MemTrapBench: frameworks fell below no-memory; trap case 31.05% vs 94.39% trap-free and 92.29% no memory (A17.10-K28). Dynamic Cheatsheet GPT-4o AIME 2024: baseline 20.0%, full-history 6.7%, curated 40.0% (B04.02-K23).
- Type: FM, OL. Compute: not compute-matched (tokens often unequal across store sizes).
- Bearing on the schema: goes beyond current text; schema has no write gate or size cap.

### A2. Distilled strategies and curated routines beat raw trajectory reuse on many agent tasks.
- Evidence: WebArena Gemini-2.5-flash: none 40.5, raw 42.1, workflows 44.1, distilled strategies 48.8 (A11.04-K31, A11.07-K13; same A11.07-K22, A11.04-K13). Game of 24 GPT-4o: baseline 10, raw 6, curated code-based 93 to 99 (A11.04-K31). AWM abstract workflows +5.0 element accuracy and +4.0 step success vs concrete examples on Mind2Web (A11.03-K24). ExpeL insights vs retrieve: HotpotQA 36% vs 31%, ALFWorld 50% vs 55%, WebShop 37% vs 38% (A11.07-K13; same B04.09-K16). ReasoningBank 1 experience 49.7 vs 4 experiences 44.4 (A11.07-K22, B04.10-K25).
- Type: FM, OL. Compute: not compute-matched (authors' own in-family benchmarks).
- Bearing on the schema: supports short lessons; prefers distilled form over raw dumps.

### A3. Experience memory without weight updates raises accuracy when content is reusable and checked.
- Evidence: Reflexion HumanEval 91% vs 80% GPT-4; ReasoningBank +8.3 on WebArena (40.5 to 48.8) and 55.1 vs about 42 for no-memory best-of-5 on Shopping; Dynamic Cheatsheet AIME 2024 23.3 to 50.0 with empty-prompt arm 36.7; majority vote of 3 no gain; GPT-4o-mini 16.7 to 13.3 (A14.07-K18; same B04.10-K15, B05.03-K18, B05.06-K16). ExpeL HotpotQA 28.0 to 39.0, ALFWorld 40 to 59; Memento +6.7 F1 at K=4 (A11.03-K15). AWM WebArena 23.5 to 35.5 verified (A20.06-K16). Gains shrink where the model already knows the class (A20.06-K26).
- Type: FM, OL. Compute: Shopping vs best-of-5 (calls); most others not compute-matched.
- Bearing on the schema: supports lessons [S]; warns empty-prompt confounds and weak-model harm.

### A4. Plain embedding top-1 follows surface wording; structure-aware keys and rerank help.
- Evidence: reminding literal 0.56, surface 0.53, analogy 0.12, relations-only 0.09; GPT-4 far analogy vs surface distractor 29.1% vs 50 random (A11.03-K02). Paraphrase hard tier Hit@1 0.0%, Hit@10 21.0 to 55.4%; in 95 to 99.8% of misses the winner is more lexically similar (A11.03-K07). Structure vs BGE exact match: 0.5B 27.6 vs 34.3; 72B 72.8 vs 74.4 (A11.03-K09). ExpeL ALFWorld task-similarity key 59.0 vs reasoning-step 48.5 vs random 42.5; no equal-token structural vs embedding key inside the loop (A11.03-K15). Rerank recovers 5.4 to 63.3% of the math gap; lexical reranker hurts (A11.03-K08). cAST RepoEval Pass@1 57.9 vs 51.2 (A20.02-K18).
- Type: H, OL, FM. Compute: A11.03-K09 geometry arm same 3x5 budget (matched steps); else not compute-matched.
- Bearing on the schema: goes against "offered by similarity" if that means embedding top-1 alone.

### A5. Inject few library entries; more items after the first often hurt.
- Evidence: ReasoningBank best at 49.7, falling to 45.5 with 3 and 44.4 with 4; Memento peaks at K=4 F1 64.5, plateau to K=32 at 63.9 (B04.10-K25). ARISE object 51.9 at K=10 vs 71.7 at K=3; 1,000 irrelevant skills cut recall 73.6% to 27.4% (B05.08-K24). 4+ skills +5.9 vs +18.6 for 2-3; SkillsBench comprehensive docs +0.7 to -2.9 (C02.03-K11, C02.03-K14). Looser match raised hits 46 to 64% and cut accuracy 85.5 to 77.0 (C02.03-K25).
- Type: FM, OL. Compute: not compute-matched.
- Bearing on the schema: needs an inject cap and preconditioned reuse.

### A6. Whole-store rewrite and forced consolidation destroy information; keep source-linked raw episodes.
- Evidence: GPT-5.4 on a 19-problem ARC slice 100% without memory fell to about 53% with consolidation (B03.06-K21); 33-task mean 58.5 to 38.5 by epoch 10; tau-bench rules 0.65 vs experience 0.88 (B04.08-K21). ACE rewrite 18,282 to 122 tokens, accuracy 66.7 to 57.1 (C02.03-K11, B04.09-K14). RecMem without raw tier 81.10 to 51.88 (B04.01-K33). Rebuild-from-raw 59.9% vs 49.0% stored abstractions over 9 settings (B05.10-K20). Task-dependent: AWM wins Mind2Web; ExpeL insights lose on ALFWorld 50 vs 55 (B04.09-K16, B04.09-K23).
- Type: FM. Compute: not compute-matched.
- Bearing on the schema: dual store (rules plus archive) is missing.

### A7. Utility-based deletion can match or beat add-only at smaller size; forget-by-default is risky.
- Evidence: history-based deletion EHRAgent 38.67 to 42.06 (1012 to 784); CIC-IoT 85.40 to 89.60; AgentDriver 51.00 to 51.81; Mem0 over 90% fewer tokens at near full-context accuracy (B04.02-K12). Under high load, forget ablations cut quality up to 93.7%; ConsolidationBench FORGET destroyed 74% of load-bearing clusters (B04.03-K16). In-context forget prompts fail (under 10 points at 100 updates; negative for gpt-4.1-mini) (B04.03-K23). MemCon 10.9 to 24.1% fewer input tokens with later-block gains (B03.06-K11).
- Type: FM, OL. Compute: not compute-matched.
- Bearing on the schema: prefer demotion or delete-by-utility over forget prompts.

### A8. Long context is not usable working memory; notes beat dumping history.
- Evidence: about half of 17 long-context models keep satisfactory RULER at 32K (A13.05-K16). LongMemEval GPT-4o 0.870 to 0.606; Llama 3.1 70B 0.710 to 0.454 (A16.04-K14). Generative Agents full 29.89 vs no memory/planning/reflection 21.21; MATM ALFWorld 0.4708 to 0.6431 with reranker (A16.05-K12). ClashEval bias 0.157-0.313; MERIT ignore rate 45-53% (A16.04-K22, A17.10-K28).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports notes and class record over history dump.

### A9. Prioritised replay helps in some RL settings and loses in others; uniform control is required.
- Evidence: PER raised DQN median 48% to 106% on 49 Atari games, beat uniform on 41 of 49 (B05.04-K09, B05.03-K03). Priority worse than uniform in several deep-RL settings; Yoo 2026 naive replay fell 0.83 and 1.82 pp below no-replay at 4B (B05.04-K10). Larger buffers can hurt (B05.03-K20). Simulated one-step Dyna can mislead; short branched rollouts from real states are safer (B05.03-K11).
- Type: SIM, OL, FM. Compute: not compute-matched for LLM agents; Atari is training-time.
- Bearing on the schema: no priority-only default in section 5 without a uniform arm.

### A10. Human sleep, offloading and expertise findings are design priors, not LLM proof.
- Evidence: correct solutions remembered better one week later 57.7% vs 35.4% (B01.03-K06). Sleep x expectancy fragile (Wamsley interaction p=.38, .33) (B04.03-K02, B04.03-K22). TMR g=0.29 [0.21,0.38] over 91 experiments (B04.04-K01). Working-memory training SMD 0.335 without fluid-intelligence transfer (A13.01-K05). Offloading speeds tasks but harms later surprise memory (A16.04-K07). Chess skill without search does not test out-of-domain transfer (A10.06-K15).
- Type: H, SIM. Compute: not compute-matched.
- Bearing on the schema: thin for direct edits; write-time relevance tags are cheap priors only (B04.03-K03).

### A11. Maker strength and training-only results bound what a frozen scaffold can claim.
- Evidence: LATM GPT-3.5 as tool maker made 0 of 5 valid tools on hard tasks; GPT-4-made tools lifted GPT-3.5 (C02.03-K29, C02.03-K16). Voyager-style artifacts do not reliably compose (A18.10-K20). Offline SFT on correction traces fails on MATH (deltas -14.2 to +1.8) (C01.06-K09). Search-trace training helps Countdown 51.27% vs 25.73% but is training-only (C01.07-K13). Rule fine-tunes: 0.977 in-distribution to 0.06-0.09 on -In-Center (A13.06-K11).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: library authoring needs a strong checked writer; training gains are not scaffold proof.

### A12. Several tagged claims have little bearing on section 5 as written.
- Evidence: ToM ledgers (A14.05-K09, A17.10-K20); region/persona memory (A19.06-K13, A19.06-K17, A19.10-K12); spatial probes (A15.06-K10); multi-agent blame 14.2% step-level (A19.03-K17); tiny-N pigeon insight (A18.07-K04); SR/eigenoptions (B05.02-K01, B05.08-K01); sleep-time compute single-source (B01.09-K14).
- Type: mixed. Compute: not compute-matched.
- Bearing on the schema: no change from these alone.

## (b) Conflicts

| # | Topic | Side A (ids) | Side B (ids) | More independent sources | Newer, larger or frontier-model side | Resolved as |
|---|---|---|---|---|---|---|
| 1 | Distilled rules vs raw cases | Distilled wins WebArena 48.8 vs raw 42.1; Game of 24 curated 93-99 vs raw 6 (A11.04-K31, A11.07-K13, A11.07-K22, A11.03-K24) | Insights lose ALFWorld 50 vs 55; rebuild-from-raw 59.9 vs 49.0; consolidation regresses ARC 100 to about 53 (B04.09-K16, B05.10-K20, B03.06-K21, B04.08-K21) | A on web/math stores (4-5); B on regression (2-3) | Both 2025-2026 frontier. Applied newer-and-larger rule: keep both stores | Dual store. Task-type routing open |
| 2 | Consolidation / whole-store rewrite | MemCon cuts tokens 10.9 to 24.1%; ACE incremental merge +10.6% (B03.06-K11, B04.09-K14) | Forced rewrite collapses; GPT-5.4 consolidation harms; agent-gated beats forced (B03.06-K21, B04.08-K21, C02.03-K11) | B clearer harm on frontier (2-3) | Applied newer-and-larger rule toward B for free rewrite | Ban unaided whole-store rewrite. Checked merge TEST-FIRST |
| 3 | Prioritised vs uniform replay | PER beats uniform on 41 of 49 Atari (B05.04-K09, B05.03-K03) | Priority worse than uniform in several deep-RL and 2026 LLM settings (B05.04-K10, B05.03-K20) | A classic RL; B newer counters (3) | Applied newer-and-larger rule toward B for LLM default | Open. Always include uniform control |
| 4 | Embedding vs structure keys | Task-similarity key 59.0 vs reasoning-step 48.5 on ALFWorld (A11.03-K15) | Structure beats BGE; Hit@1 0.0 on paraphrases; surface distractors beat far analogies (A11.03-K09, A11.03-K07, A11.03-K02) | B has 3-4 sources (H+LLM) | Structure for lookup; embedding for wide recall. Gains shrink at 72B | Wide recall then structure pick; embedding top-1 alone banned |

## (c) Proposed changes

| # | Action | Target | Proposed wording | Claim ids | Strength | Evidence type | Compute | Equal-token test that must pass | SC row |
|---|---|---|---|---|---|---|---|---|---|
| memory_02-C1 | CHANGE | section 5 lessons | Admit a lesson only after a verified outcome check. Never append every episode. Cap the live store; a small fixed or gated store beats add-all. Trusted still requires help on two different problems. | B04.02-K23, B05.03-K22, C02.03-K11, A17.10-K28, A20.06-K16, A14.07-K18 | B | FM, OL | not compute-matched | Multi-episode stream: add-all vs outcome-gated vs fixed small seed vs no memory, equal total tokens; baselines plain sampling and best-of-N. Keep gate if it wins or ties best baseline at smaller or equal size. | SC41 |
| memory_02-C2 | ADD | section 5 | Keep two stores: short distilled lessons or workflows, and a source-linked raw-episode archive. Never replace the archive by unaided whole-store rewrite. Rules point to source episodes. | B04.09-K23, B04.01-K33, B04.08-K21, B03.06-K21, B05.10-K20, B04.09-K16 | B | FM | not compute-matched | Rules-only vs raw-only vs rules-plus-archive vs free rewrite, equal tokens, on detail questions and held-out class solve rate. Keep dual store if it beats rules-only and rewrite on detail without losing class solve rate. | - |
| memory_02-C3 | CHANGE | section 5 subgoal library | Offer entries by structure-aware lookup: write relation or goal tags at store time; retrieve a short list then pick by shared structure. Embedding or lexical top-1 is never the only key. Lookup may return no match. | A11.03-K02, A11.03-K07, A11.03-K08, A11.03-K09, A11.03-K15, C02.03-K25 | B | H, OL, FM | matched (steps) for A11.03-K09 geometry; else not | Embedding top-1 vs top-10 then structure pick vs relation-tag key, same K and equal tokens. Keep structure path if Hit@1 or solve rate beats embedding top-1 without extra no-analogue errors. | SC55 |
| memory_02-C4 | ADD | section 5 lessons | Inject at most 1 to 4 short entries per step (start with 1 to 3). Each reuse must pass a precondition check. Log hit rate and wrong-application rate. | B04.10-K25, B05.08-K24, C02.03-K11, C02.03-K14, C02.03-K25, A11.07-K22 | B | FM, OL | not compute-matched | Inject K in {0,1,2,4,8} with and without precondition check, equal tokens. Keep smallest K matching best larger-K arm; keep check if it cuts wrong-application without losing accuracy. | SC41 |
| memory_02-C5 | ADD | section 5 | Prefer delete-by-utility or demotion (hide but keep source) over unbounded growth. Do not rely on in-context forget instructions. Utility from verified outcomes only. | B04.02-K12, B04.02-K23, B04.03-K16, B04.03-K23, B03.06-K11, B05.10-K12 | B | FM, OL | not compute-matched | Add-only vs delete-by-utility vs demotion vs forget-note, equal tokens; report accuracy and store size. Keep utility deletion or demotion if it matches add-only at a clearly smaller store. | - |
| memory_02-C6 | CHANGE | section 5 subgoal library | Store verified abstracted workflows or short parameterised routines from checked successes, not raw trajectories alone. Callable code optional. Admit only after a check. | A11.04-K31, A11.03-K24, A11.04-K13, A20.06-K16, A20.06-K15, A14.07-K18 | B | FM, OL | not compute-matched | Raw vs abstracted workflows vs distilled strategies vs none, equal K and tokens on held-out same-family plus different-class leakage. Keep abstraction if it beats raw and none without harming out-of-class. | SC56 |
| memory_02-C7 | ADD | section 5 lessons | Before committing a new lesson or merge, run a small regression set of previously solved class items (about 1 to 5). Reject or demote if old items break. | B04.08-K21, B04.08-K04, B04.09-K10, B03.06-K21, A11.04-K13 | B | FM, SIM | not compute-matched | Commit-always vs regress-then-commit vs raw-append, equal tokens including check cost. Keep gate if old-item hold rate rises without wiping new-class gains vs plain sampling. | - |
| memory_02-C8 | NOT-TO-ADD | 4b | Unaided whole-context memory rewrite; priority-only lesson replay without a uniform control; sleep-expectancy or TMR as required machinery; persona or region memory as the main store; training-only search-trace or correction fine-tunes as scaffold proof. | B03.06-K21, B04.08-K21, B05.04-K10, B04.03-K02, B04.04-K01, A19.06-K17, C01.06-K09, C01.07-K13 | B | FM, H, OL | not compute-matched | Each banned idea vs gated dual-store baseline at equal tokens. Ban stands unless the arm wins without regressing old items. | SC74 |
| memory_02-C9 | TEST-FIRST | section 5 | Structure-keyed retrieval inside the loop at equal tokens; read-time rebuild from raw cases vs stored abstractions; offline sleep-time digest only when later queries are predictable from context. | A11.03-K15, B05.10-K20, B01.09-K14, B05.05-K13, B04.02-K03 | C | FM, H | not compute-matched | Each idea vs gated lessons at equal tokens vs plain sampling and best-of-N. Promote only if it wins on held-out classes. | SC55 |

## (d) What stays as is

- Lessons shown after the first attempt, never before (A10.09-K14, B01.10-K18).
- Trust a lesson only after it helps on two different problems (no packet claim refutes it; C02.03-K01 analogy only).
- Class record held in code and read by S0 (A14.10-K17, A17.10-K20).
- Subgoal library remains [D] until equal-token wins are measured (A18.10-K20, A11.04-K13).

## Notes

- Claims in packet: 119. Claims cited in this file: 84.
- Subfield DEEP.md files opened: `A11_.../03_analogical_access` §7; `B04_.../02_synaptic_homeostasis_downselection` §§7,9; `B04_.../08_complementary_learning_systems` §7; `B04_.../09_gist_extraction_by_overlapping_replay` §§7,9; `B05_.../04_prioritised_memory_access` §7; `C02_.../03_soar_chunking` §7.
- Almost no claim states an equal-token win on a frontier reasoning model for memory on/off; Strength stays B or C until our run.
- Headline gains often use authors' own benchmarks (A11.04-K13, A11.04-K31). Same Xiong numbers recur across B04/B05/C02; counted once.
- Human sleep, TMR and SHY do not justify required machinery.
- Off-part or thin: A10.06-K15, A14.05-K09, A15.06-K10, A18.07-K04, A19.03-K17, A19.06-K13, A19.06-K17, A19.10-K12, B01.09-K14, B02.10-K11, B03.02-K09, B03.09-K12, B05.02-K01, B05.08-K01, B05.08-K09, C01.06-K09.
