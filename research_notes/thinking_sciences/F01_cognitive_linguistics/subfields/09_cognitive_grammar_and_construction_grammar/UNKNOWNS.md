# Cognitive grammar and construction grammar: what we don't know and should test
*Candidates for the schema that are not established. Nothing here goes into SCHEMA.md until its test passes. Source: DEEP.md, claims.jsonl, critique.md in this folder.*

## Test before adding

| ID | What we don't know | If it works, we add | Schema part | Evidence so far | Test (arms at equal tokens; items; metric) | Add if | Priority |
|---|---|---|---|---|---|---|---|
| F01.09-U1 | Does a "list candidate constructions, state each meaning, then choose" step raise accuracy on look-alike forms? | Gated reading step for unusual phrasing | S1, O3 | K13, K19 untested; K03 plain CoT lowered GPT-4o 0.58 to 0.43-0.46 (single-source) | Arms: direct, CoT, candidate step. 99 CxNLI-Distinction items, 5+ seeds. Metric: accuracy, McNemar on paired items | Gain at least +8 points over direct, CI excludes 0, loss under 2 points on the 435 easy items | High |
| F01.09-U2 | How does a 2026 frontier model, with and without extended thinking, score on the distinction set? | Nothing directly; decides whether any step is needed | S0 | K02: GPT-4o 0.58, o1 0.46 vs human 0.83 (2025 models only) | Direct vs extended thinking at matched tokens, 99 items, 5 seeds | If direct score is at least 0.78, close the topic; else run U1 | High |
| F01.09-U3 | Is the o1 drop a prompt-sensitivity or subset artefact? | Rule: bench items scored over several paraphrases | G7 (bench method) | K16 contested; o1 ran on unstated subset; Zhou saw 4.55 to 74.46 by wording | 5 paraphrases, one reasoning and one non-reasoning model, 99 items. Metric: range and SD of accuracy | SD across paraphrases over 8 points: add multi-paraphrase scoring to bench | High |
| F01.09-U4 | Does a verb-swap consistency check catch caused-motion misreads? | Code-run consistency check on odd phrasing | S1, G3 | K05: Mixtral 69.75%, GPT-4 57.07% (2024 models, single-source) | 100 caused-motion sentences. Arms: direct, direct plus verb-swap check, CoT. Metric: YY accuracy | YY up at least 8 points, or check flags at least 70% of errors with under 20% false flags | Med |
| F01.09-U5 | Are distinction errors mostly frequent-reading errors, and does a step cut that share? | A "check the rarer reading" prompt line | G4, S3 | K17 established as a bias (two papers); no intervention tested | Distinction items where the rare reading is correct; baseline vs U1 step. Metric: share of errors equal to the frequent reading | Share drops by a third or more, accuracy not lower | Med |
| F01.09-U6 | Does constructional misreading cause real task errors (instructions, legal, clinical text)? | Targeted check for those domains | S1, S8 | K20: none; only the Scivetti authors' argument | 50 clauses with depictive/resultative-type ambiguity; plain vs U1 step; human-judged correctness | Plain error rate at least 15% and step cuts it by a third | Med |
| F01.09-U7 | Does a memory of solved construction pairs transfer to unseen distinction pairs? | Memory entries of construction rules | memory | K04: ICL and fine-tuning gave +1 to +6 on distinction (evidence against) | No memory, 3 pairs, 3 pairs plus rule text; held-out pairs from same and other families | Gain at least +8 points on held-out pairs (expect none) | Low |
| F01.09-U8 | Does graded (1 to 7) judgment beat binary on alternations? | Graded output for alternation judgments | S1 | K12: Spearman 0.73 for best model (2020 models, single-source) | Hawkins 2020 dative pairs; binary vs graded; Spearman to human verb bias | Graded rho at least 0.1 above binary-derived rho | Low |
| F01.09-U9 | Do varied neighbouring frames help the model use a rare frame more than repeated copies? | Neighbour-example rule for rare forms | S2 | K07: single-source, small models trained from scratch | Rare constructions (AANN, let-alone, much-less); no example vs 3 varied neighbours vs 3 identical copies; accuracy | Varied beats identical by at least 5 points | Low |
| F01.09-U10 | Can token-probability evidence flag hard construction pairs for an API-only agent? | A top-k logprob diagnostic | S8 | K06, K18: single-source, masked LM only, labels corrected after review | "so ... that" set; local encoder or API logprobs vs direct prompt, on pre-registered labels | Beats direct prompt by at least 10 points on hard pairs | Low |
| F01.09-U11 | Does constructional bleeding degrade non-English agent output? | Language-specific check | G4 | K14: probability only, 39 models, 7 languages | Generate in 3 languages; native raters score naturalness; plain vs "write natively" prompt | Bleeding in at least 10% of outputs and prompt cuts it by half | Low |

## Open questions we cannot test on our bench yet
- Langacker's construal, profiling and perspective (figure-ground in passives): no LLM test exists. Unblocked by writing a minimal-pair benchmark with human judgments, or by locating CxMP (Oba and Sugawara 2026).
- Exact human effect sizes of Bencini and Goldberg 2000, Kaschak and Glenberg 2000, Johnson and Goldberg 2013: primary papers returned 403. Needs library access. This changes the strength of the human baseline, not the schema.
- Why German natives sort by verb (instructions, typology, or earlier experiment): needs a pre-registered replication that does not exist.
- Corpus frequency of the entrenched vs rare reading: no counts reported; needed to test entrenchment as the cause of distinction failure.
- Whether the 98.2% affinity result holds without post-hoc label correction: needs a pre-registered split.
- Real-task harm in legal or clinical text: needs a labelled set under different vocabulary (result clause, attributive vs predicative).

## Order to run
1. F01.09-U2 (frontier baseline): one cheap pass; shows whether the gap still exists on current models. If closed, the rest drops.
2. F01.09-U3 (prompt-wording variance): cheap, and fixes the bench method before any other score is read; needed to interpret every other row.
3. F01.09-U1 (candidate-readings step vs CoT at equal tokens): the only test of a new scaffold element; run only if U2 shows a gap.
