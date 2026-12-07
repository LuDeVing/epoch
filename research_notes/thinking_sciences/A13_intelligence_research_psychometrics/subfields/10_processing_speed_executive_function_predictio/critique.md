# A13.10 critique (cross-check)

Scope: evidence_a/b/c (76 lines). evidence_d.jsonl did not exist; none added. The earlier critique.md and claims.jsonl were absent from disk, so they were rebuilt this session (claims K01-K17).

## Corrections made (sources re-opened this session: PDF/HTML text)
1. de Langis 2025 (arXiv 2504.02789): flanker (0.471/0.910; 0.638/0.985) and WCST accuracies (.29/.49/.53/.50) confirmed. The healthy-adult WCST rows are .52, .51, .77 (three groups, ambiguous). b13 says "about 0.70-0.80": this is wrong; use a16's .52-.77.
2. Hao 2025 (arXiv 2505.22112): inhibitory-control impairment 4.80 to 1.70 categories and NPE 3.50 to 20.10 confirmed. The human 4.73 value sits in a table row whose label is garbled in the PDF text (printed as STA-VI); treat the human baseline as 4.73 but check the table.
3. Hu and Lewis 2025 (2412.18120): 90.08/90.08/84.75 and 79.83/80.17/71.67 confirmed.
4. Hou 2026 CogBattery (2607.24999): Stroop .926 to .555 vs .976 to .925, word-capture .376 vs .042 confirmed.
5. Hedge 2018 (PMC5990556): flanker RT cost ICC .40 and .57, SNARC effect .22 (0-.49) confirmed. Stroop error cost is .58 and .72 in one table; b02 gives .48/.44 (it may be a different measure). Treat b02 Stroop error-cost ICC as unverified.
6. Rouder 2023 (PMC10728261): "8 times" and the r table confirmed (Pettigrew .03, Hedge -.05).
7. Davies 2016 (PMC4879186): SNP h2 31/5/11/21% confirmed from abstract; sample sizes not re-found by regex (formatting).
8. Schubert 2020 (PMC7151009): indirect beta -.24, direct -.09 (p=.26), 72%, reverse mediation -.05 (p=.257) confirmed.
9. Not re-opened: a01-a04 (Karhadkar 2026), c15 (de Varda PNAS), c19, c24. These stay as recorded by the earlier agents (opened:true there).

## Contradictions between sources
- Hao 2025 (frontier VLM WCST at human level with CoT text) and Li 2025 (LLMs beat humans on WCST) vs de Langis 2025 (open 8-72B text models far below humans) and Centaur (perseveration). Difference: model size, chain-of-thought, text vs image, and prompt style. Not a true conflict, but a boundary condition.
- Gong 2024 says n-back decline is human-like; Hu and Lewis 2025 show much of it is task-set error. Rather than WM capacity, the cost is interference/instruction handling.
- Speed theory of aging (Salthouse; Schubert 2020 RT mediation) vs Schubert diffusion result that drift rate does not mediate; so "speed" is not one construct.
- Inhibition as a separable ability (Friedman/Miyake) vs near-zero correlations and low reliability (Hedge, Rouder, Rey-Mermet, Loffler).

## Weak spots
- Karhadkar 2026: two waves only; US twin sample; PS from three paper-and-pencil tasks.
- Heritability .85-.88 is twin-based; SNP h2 for RT is 11%, so the "missing heritability" gap is large.
- LLM executive-function tests use small open models (6-8B up to 72B) and prompts differ across papers; no common token budget.
- CogBattery, NeuroCognition and Wang 2026 are very new; small human samples (N=11 pilot).
- Reddy 2025 critique is weak; not used for any claim.

## Only seen in snippets (opened:false)
a05, a07, a10, b05-b09, c23, c26 (Miyake 2000, Hedge-based reliability reviews, Salthouse 1996, Karr 2018, Rey-Mermet 2018 x2, Friedman 2008/2017, Oh and Schuler 2023, Stroop feature competition). Their numbers are second-hand.

## Why this subfield is background only
Few claims connect to schema parts. Most useful: K06/K07 (interference without reasoning), K08 (set-shift log), K10 (n-back/curriculum), K12 (stale-value interference).

## GAPS
1. Does a short explicit "rule then lure" check beat plain chain-of-thought on conflict items (Stroop/flanker analogues) at equal tokens for a current frontier model?
2. Does a running feedback/rule log reduce perseverative errors in WCST-style tasks and in tool-using agents at equal tokens (and does it matter for frontier models that already pass)?
3. How much does proactive interference (stale values in context) hurt multi-step agent tasks, and does tagging or deleting stale values restore accuracy (Wang and Sun 2025 replication on current models)?
4. Does a stop rule that follows estimated difficulty improve accuracy per token compared with fixed budgets, given that reasoning length tracks human RT across items but not within items?
5. Is the LLM positive manifold (one general factor 65-90%) stable once token budget is held constant, or does "speed/efficiency" separate as a second factor?
6. What is the true reliability (test-retest, across prompts and seeds) of LLM cognitive-battery scores, given human difference-score reliability is so low?
7. Are Hao 2025 and Li 2025 WCST results for frontier models reproducible with other vendors' models and without role-play prompts, and what is their token cost?
8. Do cross-lagged results (EF predicts later speed, not reverse) have any analogue in agents, for example whether scaffolded control raises later efficiency?
9. Which WCST human norm (de Langis table rows .52/.51/.77) is the correct comparison group?

## Gap search results (gap searcher; evidence_d.jsonl d01-d19, all opened this session)
Search note: the shared WebSearch budget was spent; one search was made, then arXiv PDFs were read directly. Semantic Scholar, OpenAlex and the arXiv API were rate-limited (HTTP 429).

1. Rule-then-lure versus plain CoT at equal tokens (frontier): STAYS OPEN. No paper found. Nearest: Neurocognition RAPM text multiple choice improves with reasoning turned off (p=.021, 4 models) and pattern hints do nothing (d19). Flanker repair by reasoning is already in K07.
2. Running feedback log in WCST-style tasks: PARTLY CLOSED (weak). Per-turn automatic notes: WCST image hard p=.052, easy p=.14, 10 models, 3 runs; no effect on SWM (d07). Frontier models already at .76-.86 on text (d05), so the log matters for weaker ones. Not tested at equal tokens; not tested for tool-using agents. K19 added.
3. Proactive interference and stale values: PARTLY CLOSED. Wang and Sun full text read (d01-d04): forget or "outdated" tags fail (under 10 points); CoT does not help; a fake-completed-turn reset helps partly. Deleting stale values was not tested; no 2026-model replication found. Claim K12 stays single-source (one paper, now with fuller detail); K18 added.
4. Difficulty-following stop rule: PARTLY CLOSED. Adaptive stopping beats fixed budgets (d14-d18, K21) but all difficulty signals come from model confidence, answer agreement or sampled length, none from human RT. The human-RT-following version stays open.
5. LLM positive manifold at fixed token budget: STAYS OPEN. CogBattery: PC1 39% (27% after removing size), second dimension unstable; 3 of 54 models used thinking, no token matching (d10, d11). Benchmark EFA 156 LLMs: one factor 75% (d09).
6. LLM test-retest reliability: PARTLY CLOSED. Single-run spread is large (SWM sd .24-.38, d08); split-form reliability .87-.999 at temperature 0 (d10). No cross-prompt, cross-seed reliability coefficient for LLM batteries found. K20 added.
7. Hao and Li WCST reproducibility: MOSTLY CLOSED. Three vendors in Hao, more in Li, and ten 2025-26 models in Neurocognition (7 reach the human band on text; d05, d13). Role-play was not used in the plain tasks. Token cost is only reported as a 4k thinking cap in Neurocognition; no cost comparison.
8. Cross-lagged EF to speed analogue in agents: STAYS OPEN. No study found; only note-taking (d07) is a loose analogue.
9. WCST human norm: CLOSED enough. Use .77 (Barcelo 1997; 58.9 errors over 252 trials); .52/.51 rows unlabelled in the extraction, so the group identity is not recovered (d12). K22 added.

Claim changes: K08 (more evidence, still contested), K12 (more detail, still single-source), K14, K10, K13, K07 (evidence added); K18-K22 new.
