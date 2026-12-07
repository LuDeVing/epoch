# Part memory_03: Memory (chunk 3 of 4)

Packet: `memory_03.jsonl`. Claims read: 119 (119 established, 0 refuted). Fields covered: 9.
Current schema text for this part, in one or two sentences: Section 5 keeps one-line lessons by class, shown only after the first attempt and trusted only after helping on two problems; a code-held class record; and a planned subgoal library of solved subgoals offered by similarity.

## (a) What the evidence says

### A1. Ungated or unverified memory writes often fall below no-memory; a code or held-out check before commit is the main safety rule.
- Evidence: SkillsBench self-generated skills −8.1, −11.3, −11.5 pp; consolidating from ground-truth solutions took GPT-5.4 from 100% to 54% on 19 ARC problems; WebShop AWM 0.64 (8 examples) to 0.20 (128) (C02.07-K23). ASI verified skills 40.4% vs AWM 36.3% vs vanilla 32.7% (C02.07-K12). Add-all vs fixed vs strict: RegAgent 55.48 vs 67.53 vs 70.95; EHRAgent 13.05 vs 16.75 vs 38.50 (C08.02-K13). Frozen verified store beats add-all; only oracle-checked addition beat frozen (C08.03-K16). Unverified AWM and weak-evaluator add-all flat or declining (C08.10-K18). Skills degrade 15% of tasks across 8 models; 92 of 98 SWE skills no significant effect (C02.07-K16).
- Type: FM, OL. Compute: not compute-matched.
- Bearing on the schema: supports and hardens the two-problem trust rule; goes beyond it by requiring an execution check at write time.

### A2. Retrieving a few similar verified cases or distilled strategies raises agent success over no memory in many systems.
- Evidence: Typical gain 4 to 19 points across 7 independent agent papers (Memento +6.7 F1, ExpeL +19 ALFWorld / +15 retrieval-only, Sarukkai +16, ReasoningBank +8.3 WebArena, AWM +12.0, Agent KB +6.1 GAIA pass@1) (C08.01-K01). Reflexion: ALFWorld +22 in 12 trials, HotPotQA +20; reflection +8 over last-trajectory-only (N=100) (C02.04-K08). AWM 35.5% vs 23.5% BrowserGym; ReasoningBank 48.8 vs AWM 44.1 vs none 40.5 (C02.07-K13). Self-generated successes ALFWorld 73 to 89 (C08.05-K15, C08.01-K21). Equal-token payback unmeasured (C02.10-K06, C05.08-K12).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports lessons and the planned subgoal library; not yet [E] without an equal-token win.

### A3. Few retrieved items are best; stuffing more cases or premises hurts.
- Evidence: Memento peaks at K=4 (64.5 F1, 78.5 PM) vs K=1 63.6/77.9 and K=32 63.9/78.1 (C08.01-K02). ReasoningBank Shopping: k=0 39.0, k=1 49.7, k=4 44.4 (C08.05-K13, C08.09-K04). Same small-k pattern (C08.02-K08, C08.03-K07, C08.10-K08). Premises: Z3 12.4% at 256 vs 6.2% at 740; Lost in the Middle flattens past about 20 documents (C06.06-K02). Full-history append GPT-4o AIME 2024 6.7 vs baseline 20.0 (C10.05-K27, C08.01-K24). MATH500 peaks near 125 examples then declines (C08.01-K31).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: goes beyond current text; default to 1–4 short entries.

### A4. When full history fits, plain long context often beats structured agent memory stores.
- Evidence: Full context 72.90 J (26,031 tokens) vs Mem0 66.88, Mem0g 68.44; Hu 2026 Mem0 21.1 and Zep 24.0 vs GPT-4o-mini 42.3 and BM25 RAG 41.5; long-context GPT-5-mini 60.6 (C02.04-K11). MemoryAgentBench long-context 48.8–60.6 vs agentic 18.7–37.7; LongMemEval about a 30% drop (C08.02-K21, C02.04-K12).
- Type: FM, OL. Compute: not compute-matched.
- Bearing on the schema: goes against structured store as default when the transcript still fits.

### A5. Distilled entries often beat raw trajectories, but form is task-dependent; a callable is rarely needed.
- Evidence: ReasoningBank 48.8 vs Synapse raw 42.1 vs AWM 44.1 vs none 40.5; AWM Mind2Web 34.6 vs Synapse 30.6; curated Dynamic Cheatsheet beats raw/full-history (Sonnet AIME 2024 50.0 vs 26.7) (C10.05-K26, C08.05-K16). Insights vs retrieval: HotpotQA 36 vs 31, ALFWorld 50 vs 55 (C08.02-K10). Dedupe matches LLM induction 35.6 vs 35.5; verified text 39.0 vs callable 40.1; workflow calls in 18.5% of tasks (C03.03-K26). Counter: abstract workflows +4.0 step success on Mind2Web (C03.03-K26).
- Type: FM, OL. Compute: not compute-matched.
- Bearing on the schema: supports one-line lessons; subgoal library can start as verified text plus example.

### A6. Retrieval key quality dominates: task-similarity beats random; surface keys miss structure.
- Evidence: ExpeL ALFWorld task-similarity 59.0 vs reasoning-similarity 48.5 vs random 42.5 vs ReAct 40.0 (C02.04-K21, C08.01-K14, C08.03-K10, C08.05-K15). LongMemEval RAG 63.6 vs oracle 90.2 (C02.04-K21). Humans: reminded 52% surface+first-order vs 7% pure analogies (C08.01-K15); soundness vs retrieval r(52)=.15; surface .78 vs analogy .44 (C10.01-K02). Near analogies about 75%, far 34–45%, humans over 91% (C10.05-K10). BRIGHT nDCG@10 18.3 vs MTEB 59.0 (C10.05-K12, C08.05-K19). ArcMemo embedding retrieval dropped o3-mini 0.26 to 0.22 (C03.03-K29).
- Type: H, OL, FM. Compute: not compute-matched.
- Bearing on the schema: index by problem class or task text, not current reasoning.

### A7. Retrieved cases are copied, so wrong neighbours cause real harm.
- Evidence: Raw trajectory memory −26.1 points on items failed alone; topic-sharing distractor 63.1 vs 80.7 (C08.01-K07). PopQA right-to-wrong on 10%; GPT-4o MMLU-Pro Eng 53.2 to 44.0; random passages cut over 10 points (C08.01-K29). MTOP 84.5% outputs matched a retrieved prompt (C08.05-K12). Gold-in-the-middle drops over 20%; worst case below closed-book 56.1 vs oracle 88.3 (C08.05-K18, C06.06-K23, C10.04-K24). Random 1-shot can score below zero-shot (C08.03-K08).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: reinforces show-after-first-attempt; memory is a hint under G2/G10, never proof.

### A8. Untrimmed libraries and archives bloat and score below small capped stores.
- Evidence: Always-add below primitive-only; TroVE 16/38/8 tools vs CRAFT 282/181/525 at similar accuracy; use-count plus utility deletion cut memory about 4x at equal score (C03.03-K12). Go-Explore 2,839 cells vs 566 time-myopic; IGE 203.5 to 25.5 BabyAI (C07.08-K09). Glucose with LBD deletion 176 of 234 vs 132–153 older (C06.03-K04, C06.03-K05). Utility deletion cuts about 65–70% with small loss (C08.08-K07). Coarse keys: 96% of intents in one cell (C07.08-K03).
- Type: OL, FM, SIM. Compute: not compute-matched.
- Bearing on the schema: lessons and subgoal library need a size cap and use-based prune.

### A9. Aggressive consolidation or delete-by-decay hurts LLM memory; rank and cap instead.
- Evidence: Aggressive consolidation 48.4% vs raw RAG 78.4% LongMemEval; VSCode gains mainly from deduplication, not decay (C02.06-K12). Human spacing fits 162 points (r2 .971) but is unshown for LLM stores (C02.06-K03). Keep episodic records and distilled lessons separate; Soar has no forgetting/consolidation (C02.04-K07). No Soar-vs-LLM memory head-to-head (C02.04-K17).
- Type: H, OL, FM, TH. Compute: not compute-matched.
- Bearing on the schema: do not add decay-as-deletion; keep lessons vs class-record split.

### A10. Memory gains shrink with model strength and low task similarity; always-on retrieval can hurt.
- Evidence: Helpers help weaker models more (CodeLlama-13B +11.5 LOGO vs GPT-3.5 +1.3 Date; CRAFT GPT-3.5 +10.4 GQA vs GPT-4 +4.2) (C03.03-K10). Dynamic Cheatsheet can harm (GPT-4o MMLU-Pro Eng 53.2 to 44.0); Self-StreamICL +10.9 weak DDXPlus vs +1.9 strong CaseHOLD (C08.01-K19). ReMem gain correlates with similarity (r=0.717 Gemini 2.5 Flash, 0.563 Claude 3.7 Sonnet) (C08.02-K16, C08.03-K18). Adaptive retrieval +5.3 PopQA over always-retrieve; FLARE can drop past 50–60% retrieval steps (C08.05-K26, C10.05-K30).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: allow per-class on/off; skip memory when the class already solves well.

### A11. A verified lemma or method store helps modestly in-domain; selection quality is the bottleneck.
- Evidence: LEGO-Prover 50.4% vs 47.1% (+3.3); Conjecturing-Proving Loop 99% (2106/2123) vs 91% (1935) (C06.07-K05, C06.06-K24). Rango +47% relative (22.2 to 32.0); Hilbert tokens 4.0M to 2.3M (C06.04-K22). Perfect premises 50% vs 39% Flyspeck, 43.0 vs 33.3 LeanHammer (C06.06-K04). Magnushammer 59.5 vs BM25 30.6 (C06.06-K05). Cross-task lemma transfer weakly measured (C06.07-K15). Family-trained guidance often fails off-family (C06.01-K08).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: keep subgoal library [D] with verified admits; expect small equal-token margins.

### A12. Archives of prior attempts help long open-ended runs; many other packet claims have little bearing on section 5.
- Evidence: Stepping-stone archive fitness 0.91 vs 0.79; DGM SWE-bench 20.0% to 50.0% (C04.06-K08, C07.07-K11, C04.04-K20). Cell/key design is the main lever (C07.08-K02). Per-option summaries 50.2% vs 27.5% raw history (C07.09-K14). Off-part or thin for section 5: C03.01-K20, C04.05-K19, C05.03-K18, C05.11-K22, C07.06-K09, C08.02-K01, C08.06-K16, C08.09-K24, C09.02-K13, C06.09-K17.
- Type: mixed. Compute: not compute-matched.
- Bearing on the schema: archive-of-attempts fits the class record; several claims stay background only.

## (b) Conflicts

| # | Topic | Side A (ids) | Side B (ids) | More independent sources | Newer, larger or frontier-model side | Resolved as |
|---|---|---|---|---|---|---|
| 1 | Structured store vs full context | Structured stores lose when history fits (C02.04-K11, C08.02-K21) | Compact verified lessons help on agent streams (C08.01-K01, C02.04-K08) | A 4 head-to-head; B 7 on case gains | Disagreement rule favours A for long-context FM | Prefer full context when it fits; small verified store otherwise |
| 2 | Distilled lessons vs raw episodes | Distilled beats raw (C10.05-K26, C08.05-K16, C02.04-K08) | Raw wins some action tasks; ALFWorld insights 50 vs retrieval 55 (C08.02-K10); callable rarely needed (C03.03-K26) | both multi-source | Mixed FM; task-dependent | Default short lesson; raw verified episode only inside class |
| 3 | Forgetting / consolidation | Human spacing / decay (C02.06-K03) | Consolidation 48.4% vs raw RAG 78.4%; dedupe not decay (C02.06-K12) | A 3 human; B 2 LLM | Disagreement rule favours B for LLM memory | Rank and cap; do not delete by decay |
| 4 | Storing failures | Distilled failures help ReasoningBank 46.5 to 49.7 (C08.09-K26, C08.02-K12) | Raw failures hurt AWM 44.4 to 42.2 (C08.09-K26, C08.02-K12) | equal | Same recent papers | Failures only as short avoid-lessons |
| 5 | Retriever form | Trained or usefulness ranking beats similarity (C06.06-K05, C08.05-K07, C08.09-K01, C03.03-K29) | BM25 often beats dense; most gain is any relevant case (C08.05-K06, C06.06-K12, C08.09-K02) | both multi-source | Mixed; no single FM winner | Start with task-similarity or BM25; learned rerank TEST-FIRST |

## (c) Proposed changes

| # | Action | Target | Proposed wording | Claim ids | Strength | Evidence type | Compute | Equal-token test that must pass | SC row |
|---|---|---|---|---|---|---|---|---|---|
| memory_03-C1 | CHANGE | section 5 lessons | Lessons: one line each, by problem class. Write only after a code or held-out check. Show after the first attempt, never before. Trusted only after helping on two different problems. Never commit unverified model-written skills or ungated add-all memory. | C02.07-K23, C02.07-K12, C08.02-K13, C08.03-K16, C08.10-K18, C02.07-K16 | B | FM, OL | not compute-matched | Gated verified writes vs add-all vs no memory on a class stream, equal total tokens including write calls, vs best-of-N. Keep gated only if it beats both. | SC41 |
| memory_03-C2 | CHANGE | section 5 lessons | When lessons or cases are shown, offer at most 1 to 4 short entries (default 1), best match first. Do not dump the whole store. | C08.01-K02, C08.05-K13, C08.09-K04, C10.05-K27, C06.06-K02 | B | FM, OL | not compute-matched | Sweep k in {0,1,2,4,8} at equal context tokens vs plain sampling. Keep the smallest k that beats k=0 and does not lose to best-of-N. | SC41 |
| memory_03-C3 | CHANGE | section 5 subgoal library | Subgoal library [D]: admit only checked decompositions or verified text rules with one worked example. Cap size; prune by use-count and later utility. Start as in-prompt verified text, not a required callable. Offer by task or class similarity. | C03.03-K26, C03.03-K12, C05.08-K12, C06.07-K05, C02.10-K06, C08.08-K07 | B | FM, OL | not compute-matched | Verified capped library vs uncapped add-all vs verified resampling at equal tokens including build cost. Keep only if library beats resampling. | SC56, SC74 |
| memory_03-C4 | ADD | section 5 / S0 read | Prefer fitting history in context over a structured memory manager. Use the compact store when history does not fit or must be cheaper. Lookup may return no match; never force a weak top-1. | C02.04-K11, C08.02-K21, C02.04-K12 | B | FM, OL | not compute-matched | Full history vs structured store vs empty store at equal tokens when history fits. Keep structured store only where it wins or history cannot fit. | SC54 |
| memory_03-C5 | NOT-TO-ADD | 4b | Ungated add-all memory, unverified self-written skills, or LLM rewrite/consolidation of the store after each task. | C02.07-K23, C08.02-K13, C08.03-K16, C08.10-K18, C02.07-K16 | B | FM, OL | not compute-matched | Add-all or consolidating rewrite vs gated verified store vs no memory, equal tokens. Stays out unless add-all wins. | SC41 |
| memory_03-C6 | NOT-TO-ADD | 4b | Delete lessons by activation decay or aggressive consolidation. Rank and cap what is shown; dedupe; do not erase by decay. | C02.06-K12, C02.06-K03, C02.04-K07 | B | OL, FM, H | not compute-matched | Rank-and-cap vs delete-by-decay vs no memory, equal tokens. Stays out unless delete-by-decay wins. | - |
| memory_03-C7 | ADD | section 5 lessons / failures | Store failures only as short avoid-lessons attached to a class, never as retrievable raw failed trajectories. | C08.09-K26, C08.02-K12, C08.01-K07 | B | FM, OL | not compute-matched | Distilled avoid-lessons vs raw failure traces vs success-only store, equal tokens. Keep distilled failures only if they beat success-only without raising harm. | - |
| memory_03-C8 | ADD | section 5 / logging link | Index and retrieve by task or problem-class similarity, not by the current reasoning text. Log per retrieved entry whether the answer changed and in which direction. | C08.01-K14, C02.04-K21, C08.01-K29, C08.01-K07, C08.05-K12 | B | OL, FM, H | not compute-matched | Task-similarity key vs reasoning-text key vs random case, equal tokens, with harm log. Keep task key if it raises solve rate and cuts harm vs random. | SC41 |
| memory_03-C9 | TEST-FIRST | section 5 / S0 gate | Skip retrieval when top similarity is low or the class already solves well; tune a per-model gate. | C08.05-K26, C10.05-K30, C08.01-K19, C08.02-K16 | B | OL, FM | not compute-matched | Always-retrieve vs gated retrieve vs no memory, equal tokens. Adopt gate only if it beats always-retrieve. | SC54 |
| memory_03-C10 | TEST-FIRST | section 5 subgoal library | Add a cheap learned-utility or success-count rerank on top of similarity only after similarity alone is shown to help. | C08.09-K01, C08.09-K02, C08.05-K07, C08.09-K27 | B | OL, FM | not compute-matched | Similarity top-1 vs similarity plus utility top-1 vs best-of-N with verifier, equal tokens. Adopt utility layer only if it beats similarity and matches or beats best-of-N. | - |

## (d) What stays as is

- Lessons shown after the first attempt, never before (C08.05-K12, C08.01-K07, C02.04-K08).
- One-line lessons by problem class; trust after helping on two problems (C02.07-K12, C08.03-K16, C02.07-K06).
- Class record kept in code and read by S0 (C02.04-K07, C07.01-K14).
- Subgoal library remains planned [D]; equal-token win still unproven (C02.10-K06, C06.07-K05, C03.03-K26).
- Retrieved memory is not evidence (G10) (C08.01-K29, C08.01-K07).

## Notes

- Claims in packet: 119. Claims cited in this file: 94.
- Subfield DEEP.md files opened (section 7 only): `C02.../04_soar_other_memories_and_rl`, `C02.../06_act_r_declarative_memory`, `C02.../07_act_r_production_compilation`, `C03.../03_library_learning`, `C08.../01_the_4r_cycle`, `C08.../05_retrieval_and_similarity`.
- SCHEMA_CANDIDATES hits: SC41, SC54, SC56, SC74.
- No packet claim states a token-matched win for section 5 memory over best-of-N; equal-token payback unmeasured (C02.10-K06, C08.09-K27). Strength A not reached.
- Human-only analogy/retrieval numbers (C08.01-K15, C10.01-K02, C10.05-K10) support caution only.
- Chunk 3 only.
