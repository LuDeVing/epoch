# Part general_O_03: Operators (general chunk 3 of 3)

Packet: `general_O_03.jsonl`. Claims read: 125 (125 established, 0 refuted). Fields covered: 45.
Current schema text for this part, in one or two sentences: Section 4 lists operators O1-O8 used only at S6 or in open mode under G1; code grows a capped tree and scores children by tests. Section 4b already bans unstructured self-reflection, debate (via G9), incubation by distraction, and related failed prompts.

## (a) What the evidence says

### A1. At matched budget, many short samples plus a check or vote beat one long chain, and often beat MCTS or tree search.
- Evidence: parallel sampling plus vote up to 20-22% higher at 16K; GSM8K 1.5B +10.1 vs -11.8 for extending one chain (C01.10-K08). Self-consistency PaLM-540B GSM8K 56.5 to 74.4 at about 40x generation cost; Blocksworld 5 samples generally worse than CoT (C01.01-K07). Compute-matched MCTS loses to REBASE (about 7x less compute than sampling plus voting at equal accuracy) and underperforms beam and best-of-N (C05.03-K09). ARC-AGI equal generations: Pass@2 sampling 15.0/18.6 vs MCTS 9.0/14.0 for GPT-4o/DeepSeek-V3 at 128; code average rank sampling 3.5 vs MCTS 4.2 (C05.04-K10). Cheap samples with a check beat one long thought except code pass@1; two low-effort o1 runs 27.3% at USD 800 vs one high-effort 29.1% at about USD 1,400 (A20.06-K27). Game of 24 critique+verifier 36-38% vs sampling k=25 42% with the same verifier (F02.05-K12). RAP/ToT vs CoT headlines are large but not token-matched (E04.01-K12; B05.02-K19 RAP Blocksworld 0.26-0.42 vs CoT 0.00).
- Type: OL, FM. Compute: matched (tokens) for C01.10-K08 and C05.03-K09; matched (generations) for C05.04-K10; not compute-matched for C01.01-K07 and E04.01-K12.
- Bearing on the schema: supports G7, G11, G12 and capped S6 tree; against default MCTS as an operator.

### A2. Ungrounded reflect or Self-Refine does not beat fresh resampling; critique helps only with an external signal.
- Evidence: plain reflect hurt GPT-3.5 CommonsenseQA 75.8 to 41.8 and GPT-4 GSM8K 95.5 to 89.0; MacGyver divergent-then-convergent +6.5; self-reflection cut infeasible by 9.7 (A10.01-K17). Path Discovery 27 to 38 of 56 with triggered divergence; Self-Refine worse for Sonnet 4.6 (A10.09-K12). Equal-token free-text reflect-and-repair does not reliably beat more fresh attempts; LATS reflection +0.05 EM (C06.03-K26). Critique helps with oracle labels (GPT-4 HotpotQA 49 to 59), given error location, code execution, or trained critics (E02.06-K03). Diagnosis bottleneck: human feedback GPT-4 repair 33.30 to 52.60%; Tyen finding 52.87 but repair works once located (A20.05-K08). Specific feedback beats generic beats none (code opt 27.5, 26.0, 24.8) (E09.09-K25).
- Type: OL, FM. Compute: matched (tokens) framed for C06.03-K26; others not compute-matched.
- Bearing on the schema: supports G2, S5, and 4b; no ungrounded critique operator.

### A3. Temperature and "be creative" are weak variation levers; prompt structure matters more.
- Evidence: temperature novelty coefficient 0.308 with incoherence cost; helps mid models unstably, not GPT-4 (A09.09-K11). Persona plus short plan, in-context regeneration, and verbalized sampling raise distinctness; temperature, paraphrase and "be creative" give little; not equal-token compared in one study (A09.09-K23). Across 25 models, pairwise similarity exceeds 0.8 in 79% of cases at top-p 0.9, T=1, and still typically exceeds 0.8 under min-p 0.1 at T=2 (E05.01-K15). Context-aware avoidance: GPT-4o many-ideas diversity 0.679 vs independent one-idea 0.452; random personas 0.757, random constraints 0.735 (E07.09-K22). Homogeneous across-model similarity 71-82% (E02.03-K14); critique-critique raised diversity most among tested passes (E05.01-K14).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: do not treat temperature as an operator; structured divergence only after equal-token win.

### A4. Code must summarise history and count yields; raw-history LLMs explore poorly and learn with confirmatory bias.
- Evidence: GPT-4 basic bandit suffix failure in more than 60 percent of replicates; Gemini-1.5 Pro 45.5 raw to 60.0 summary to 59.6 algorithm-guided vs 90.6 UCB (B02.08-K14). Spontaneous exploration absent in 2023-24 LLMs without scaffolds (C03.10-K20). Confirmatory rate .483 vs .166; alpha+ 0.87 vs alpha- 0.10 (50 runs); 2026 fits learning rates 0.09-0.33 with near-ceiling inverse temperature (A18.08-K05). Same result: positive 0.87 vs negative 0.10 when the model chooses (C02.05-K13). TRIPLE sequential halving beat uniform by 15% and UCB by 5-6% at budget 150 (C12.08-K21).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports code-held operator records at S6; model must not estimate yield from the raw transcript alone.

### A5. LLM propose plus symbolic tool beats either alone on rigid tasks; always-formalise is mixed on reasoning models.
- Evidence: Thor 39.0 to 57.0 on PISA (union only 48.8); Baldur+Thor 65.7 vs Thor 58.0; Cobblestone 48 vs 30 (C06.04-K03). Same result: Thor 57.0% vs LM 39.0% vs Sledgehammer 25.7%; Magnushammer 59.5% vs 38.3% (D03.03-K04). ASP: bAbI 80.34 to 99.99; MultiLogicNMR 59.0/52.9 to 90.5/81.0 (D03.04-K07). Formalising underperformed in 12 of 16 reasoning-model pairs on constraint tasks; FOLIO LINC 72.5% vs CoT 75.3% (C06.09-K11). Debugger: Claude 3.7 Sonnet 37.2 to 48.4; weaker models little gain or harm (E09.03-K05). Trace LDB +9.1 GPT-3.5, +2.4 GPT-4; zero-shot trace CoT can hurt -7.8 average (E09.04-K14). Training-free tool-call gating can suppress needed calls (Llama-3.1-8B 79.5 to 31.2) (F02.08-K17).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports gated tool offload; not always-on formalise.

### A6. Multi-agent debate usually loses to self-consistency or solo revision at matched budget.
- Evidence: Medprompt beat all debate protocols on MedQA (best about 61%); debate beat CoT in about 15% of 36 configurations (D04.04-K14). Equal calls: GSM8K SC 85.3 vs debate 83.2 (6 responses); 88.2 vs 83.0 (9) (F02.08-K06). Peer debate costs 2.1-3.4x tokens and scored below self-correction in all 6 cells (E17.08-K26). Matched multi-agent: +80.8% to -70.0%; negative returns when single agent already exceeds about 45% (F02.02-K19). Original Du/Liang gains (67.0 to 81.8; 77.0 to 85.0) are not equal-token (E02.03-K02); disagreement intensity is a hyperparameter (E02.03-K04, D04.04-K16).
- Type: OL, FM. Compute: matched (calls) for F02.08-K06; matched (tokens) claimed for E17.08-K26 and F02.02-K19; not compute-matched for E02.03-K02.
- Bearing on the schema: supports G9; no debate operator.

### A7. Code-scored information-gain probes beat free question asking on diagnosis and 20-questions tasks.
- Evidence: BED-LLM Animals GPT-4o 45 to 93; UoT average +38.1% success; DPO on EIG pairs 56.7 to 68.9 (C12.02-K10). Equal tokens: GPT-4 UoT beat CoT-SC k=33 (48.1 vs 32.6 on 20Q; 63.2 vs 42.5 troubleshooting); n=3 runs (C12.07-K13). Entropy / split-in-half / most-probable-singleton similar DynamicHS savings (50/52/52%) (C09.04-K14). Direct diagnosis helps when conflicts are hard (C09.05-K08). Some faults need source beyond telemetry (GPT-5 JRA 0.00 Hard TrainTicket) (C09.07-K20).
- Type: OL, FM, SIM. Compute: matched (tokens) for C12.07-K13; others not compute-matched.
- Bearing on the schema: candidate probe operator scored in code (SC24); TEST-FIRST.

### A8. Stated rules help only when correct and checked; induction and transduction cover different items.
- Evidence: instruct-minus-base +0.178 for rules vs -0.024 for examples (A11.07-K08). GPT-4-turbo 30% to 96% with the true instruction; hypothesis vs ICL success r=0.0013 (A11.07-K20). Bayesian NL hypotheses Number Game R^2=0.95; logical concepts R^2=0.81 (A11.07-K10). ARC induction-only and transduction-only about 40% each; ensemble 56.75% (2 tries) (A13.02-K07). Search-program then score beats asking for the final object (D07.09-K12). Copilot 47.6% verbatim; about 60% of the rest after rewording (A20.09-K06).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports G3 held-out check of stated rules; against trusting self-stated rules as operators.

### A9. LLM imagination and rollouts are unreliable; gated second passes help math more than puzzles.
- Evidence: best next-state accuracy about 60%; humans 80% vs GPT-4 49% on a matched subset; plan alignment 50-65% without retrieval, 85-95% with tutorials (E04.01-K16). WebDreamer 17.6 to 23.6; real search still better on Shopping 28.1 vs 20.8 (E04.01-K17). RAP/WebDreamer beat reactive CoT in some settings (B05.02-K19). Spontaneous aha shifts 6.31% pooled and usually lower accuracy; forced reconsider +8.41 pp math, +0.45 pp crosswords (B04.06-K17). Gated second passes +7.7 to +8.4 pp math, almost none on crosswords or Rush Hour (C04.09-K15). Scratchpad and propose-then-fit help when code scores: polynomial 8.8% to 20.1%; LaSR 66 to 72 of 100 vs 59 (D06.09-K03, C04.10-K07).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: against a general simulate-world operator; externalise state only with a check.

### A10. Human incubation gains are small; many other packet claims are thin for single-agent operators.
- Evidence: break gains about d=0.2 to 0.3 (B01.09-K01, C04.09-K01); grow with preparation and shrink with demanding fillers (B01.09-K02); remote cues help humans but not most LLMs (B01.09-K17). SimToM gains fail to transfer (MMToM-QA GPT-4 48.0 to 52.5) while perspective filters help on ToM benches (A14.05-K08, A18.06-K14). ACH null (E10.01-K16). Cultural prompting, SPIES, lead-user, morphological analysis, and hidden-profile share-all are human or multi-agent niche (A19.10-K06, E18.08-K09, E14.08-K10, E17.02-K11, F02.04-K04, F02.04-K29).
- Type: H, OL, FM. Compute: not compute-matched.
- Bearing on the schema: keep incubation in 4b; do not force new O rows from thin niche claims.

## (b) Conflicts

| # | Topic | Side A (ids) | Side B (ids) | More independent sources | Newer, larger or frontier-model side | Resolved as |
|---|---|---|---|---|---|---|
| 1 | Debate as an operator | Original debate gains: E02.03-K02 (67.0 to 81.8) | Equal-budget nulls: D04.04-K14, F02.08-K06, E17.08-K26, F02.02-K19 | B more across studies | Rule applied; favoured matched-budget side (B) | keep G9 |
| 2 | Tree/MCTS vs sampling | Large ToT/RAP vs CoT: E04.01-K12, B05.02-K19 | Equal-budget MCTS loses: C05.03-K09, C05.04-K10; F02.05-K12 | B has matched-compute LLM tests | Rule applied; favoured equal-budget side (B) | tree only at S6 vs best-of-N |
| 3 | Incubation / rest | Small human gains: B01.09-K01, C04.09-K01, B01.09-K02 | 4b nulls; remote cues fail LLMs: B01.09-K17 | A more human; B stronger for LLM transfer | Rule applied; favoured LLM-transfer side (B) | keep in 4b |
| 4 | Always formalise | Tool hybrids: C06.04-K03, D03.03-K04, D03.04-K07 | Underperformed in 12 of 16 reasoning-model pairs: C06.09-K11 | A slightly more on hybrids | Rule applied; favoured gated tool use | open on routing |
| 5 | SimToM / perspective filter | ToM bench jumps: A18.06-K14 | Transfer failures: A14.05-K08 | about equal | Mixed; no equal-token frontier test | open; TEST-FIRST only |

## (c) Proposed changes

| # | Action | Target | Proposed wording | Claim ids | Strength | Evidence type | Compute | Equal-token test that must pass | SC row |
|---|---|---|---|---|---|---|---|---|---|
| general_O_03-C1 | NOT-TO-ADD | 4b | Do not add default MCTS or unbounded tree search as an operator. Any S6 expansion must beat repeated sampling plus the same checker at equal tokens. | C05.03-K09, C05.04-K10, C01.10-K08, F02.05-K12, E04.01-K12 | A | OL, FM | matched (tokens) | MCTS or tree vs best-of-N with the same checker on ARC/math/code at equal tokens; stays out unless tree wins by a stated margin. | SC20 |
| general_O_03-C2 | NOT-TO-ADD | 4b | Do not use temperature, paraphrase, or "be creative" prompts as the variation operator. | A09.09-K11, A09.09-K23, E05.01-K15, E05.01-K14, E07.09-K22 | B | OL, FM | not compute-matched | Temperature vs persona-plus-plan vs verbalized sampling vs context-aware avoidance vs best-of-N, equal tokens, meaning-based dedup; keep only arms that raise distinct valid answers without accuracy loss. | SC69 |
| general_O_03-C3 | NOT-TO-ADD | 4b | Confirm: free-text reflect-and-repair or Self-Refine without a new external signal does not enter as an operator. Fresh resampling is the control. | A10.01-K17, A10.09-K12, C06.03-K26, E02.06-K03, E09.09-K25 | A | OL, FM | matched (tokens) | Plain reflection vs triggered divergence vs resample-more, equal tokens; reflection stays out unless it beats resample. | SC52 |
| general_O_03-C4 | NOT-TO-ADD | 4b | Confirm G9: no multi-agent debate, peer panel, or rival-persona debate operator. | D04.04-K14, F02.08-K06, E17.08-K26, F02.02-K19, E02.03-K02 | A | OL, FM | matched (calls) | Debate vs SC vs solo critique at equal total tokens; debate stays out unless it wins accuracy and cost. | - |
| general_O_03-C5 | ADD | O / S6 | At operator choice, code feeds summary statistics (yield per operator, counts). The model does not estimate yields from raw history alone. | B02.08-K14, C03.10-K20, A18.08-K05, C02.05-K13, C12.08-K21 | B | OL, FM | not compute-matched | Code-summary yields vs raw-history choice vs uniform pick at equal tokens; keep if summary raises solve rate. | - |
| general_O_03-C6 | ADD | new operator / S4 | When a class has an exact solver, checker, or debugger, prefer LLM propose then tool execute. Gate by item type in code; do not prompt-gate tool calls. | C06.04-K03, D03.03-K04, D03.04-K07, C06.09-K11, F02.08-K17, E09.03-K05 | B | OL, FM | not compute-matched | Tool-offload vs always-text vs always-tool at equal tokens on logic, proof, and code; keep if gated tool wins checkable strata. | - |
| general_O_03-C7 | CHANGE | O catalogue note / G2 | Any critique, diagnose, or revise operator must cite a code-located failing output, tool result, or held-out check. Diagnosis may take more budget than repair. | A20.05-K08, E02.06-K03, E09.09-K25, E09.04-K14, A10.01-K17 | B | OL, FM | not compute-matched | Located-feedback revise vs generic improve-this vs resample, equal tokens; keep located-feedback only if it beats both. | - |
| general_O_03-C8 | TEST-FIRST | new operator | Structured variation at impasse or open mode: persona-plus-short-plan, verbalized sampling, or list-covered-then-avoid; never temperature alone. | A09.09-K23, E07.09-K22, E05.01-K14, A10.09-K12 | B | OL, FM | not compute-matched | Each structured arm vs best-of-N at equal tokens on open and fixation tasks; add only if coverage and score both rise. | SC69 |
| general_O_03-C9 | TEST-FIRST | new operator | Information-gain probe: model proposes candidate tests; code scores expected information gain and picks one. | C12.02-K10, C12.07-K13, C09.04-K14, C09.05-K08 | B | OL, FM | matched (tokens) | EIG probes vs free questions vs CoT-SC at equal tokens on 20Q and diagnosis; keep if probes-to-resolution fall and accuracy rises. | SC24 |
| general_O_03-C10 | NOT-TO-ADD | 4b | Confirm: no incubation, rest, nap, or distractor-break operator. Fresh context retry covers the useful machine form. | B01.09-K01, B01.09-K02, C04.09-K01, B01.09-K17 | B | H, OL | not compute-matched | Continue vs neutral side task vs fresh restart at equal tokens; rest stays out unless it beats fresh restart. | - |

## (d) What stays as is

- Operators fire only at S6 or open mode under G1 (A10.01-K17, C04.09-K15, E04.01-K10).
- Tree caps and code scoring of children (C05.03-K09, C05.04-K10; SC20).
- G7 equal-token pay-for-itself (C01.10-K08, F02.05-K12, C06.03-K26).
- G9 no debate (D04.04-K14, F02.08-K06, E17.08-K26).
- G2 revise from real failing output; 4b ban on unstructured self-reflection (A20.05-K08, E02.06-K03, A10.01-K17).
- G11 prefer several short attempts over one long chain (C01.10-K08, A20.06-K27).
- O1-O8 names unchanged by this chunk.
- Status marks stay [S] or [D] until our equal-token runs pass (SCHEMA section 8).

## Notes

- Claims in packet: 125. Claims cited in this file: 70.
- Subfield DEEP.md files opened: C05.03 monte_carlo_tree_search (sec 7, 9); D04.04 pragma_dialectics (sec 7, 9); B01.09 incubation_sleep_mood (sec 7, 9).
- Mixed general-O chunk: many claims reinforce G2/G7/G9/G11 and 4b rather than rewrite O1-O8. Strongest adds are code-fed operator yields and gated tool offload. B04.06-K17 lists independent_sources 1 despite established status; treated cautiously.
