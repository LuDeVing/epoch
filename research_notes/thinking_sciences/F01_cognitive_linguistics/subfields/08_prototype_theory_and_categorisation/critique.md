# Critique: F01.08 Prototype theory and categorisation (cross-check)

Note: the earlier paused run's claims.jsonl, critique.md and evidence_d.jsonl were NOT on disk when this run started (only evidence_a/b/c). All three were written now. evidence_d.jsonl (d01-d06) holds the cross-check lines.

## Re-opened sources (10+ numbers)
Opened full text and compared: Rosch & Mervis 1975 (family resemblance r values, letter-string table), Misra et al. 2021, Shani et al. 2025, Rane et al. 2026, Vemuri et al. 2024, Heyman & Heyman 2024 (PMC table), Smith & Minda 2000, Lupyan 2013, Jagadish et al. 2024, Xu et al. 2025.

## Corrections made
1. Misra 2021 scale claim (b03): rise with model size holds for taxonomic verification only. In the induction experiment there was almost no size effect. Claim K09 states both.
2. Heyman & Heyman 2024 birds row (c22): the flattened table reads .19 .27 .43 | .42 .40 .53 | .46 .36. English-young birds are most likely Pearson .42 / Spearman .40 with prior best .53, not ".40/.53". Column assignment is inferred from a flattened table. Birds are still the weak category.
3. Rane et al. 2026: added the missing headline number (312 of 708 questions differ for at least one of seven models at Sidak 0.000072).
4. K01 downgraded to single-source: all family-resemblance numbers are from one paper (they re-check exactly).
5. All other re-opened numbers matched (a01, a02, a04, a05, a23, a24, a25, b09, b12, b16, b24, b25, c03 mean row, c11, c12).

## Contradictions between sources
- Typicality in LMs: a19/a20 and c04 give 0.24-0.41 (2021 sentence probabilities); c05 gets 0.47-0.55 with probes; c03 gets 0.58-0.64 by prompting; c01 gets under 0.15 for decoders by embedding distance. These are different measurements, not conflicts. Best summary: how you ask decides the number.
- b03 mentions a "rho = 0.82" for a related analysis in a search summary; not found in the paper text. Treat as noise.
- Prototype vs exemplar: Smith & Minda (b12) say the exemplar advantage is small and comes from fitting training items; Nosofsky (b20) objects (abstract level only). Unresolved.
- c10/c12 say LLM in-context behaviour is prototype-like, while c11 says Claude-v2 is exemplar-based after block 2. Different tasks and measures; the safest reading is that it depends on task and model.
- Prediction of agent behaviour: Heyman (c03) used a single GPT-3.5 version; Rane (b09) uses 2025 frontier models and finds over-permissiveness. These test different things (ratings vs membership at the fringe).

## Weak spots
- Many LLM studies use embedding or probability measures, not the prompted behaviour our agent shows.
- Armstrong et al. 1983, Larochelle et al. 2000, Nosofsky 1986/2000, McCloskey & Glucksberg 1978 were seen only in snippets (opened:false: a15-a18, b18-b20, c16-c20).
- No study found that tests a prototype-based scaffold step on an agent except Auto-CoT (c13, 2023, GPT-3 only, tiny gains of 0.3 to 3.5 points).
- Several 2026 entries (b09, c09, c10, c14, c15) are single recent preprints without replication.
- Hampton, Dubois & Yeh (a13/a14) is a single lab.
- No failed replication of Rosch 1975 itself was found; the family-resemblance result has been widely extended but only indirect (artifact-category) tests were opened.

## Only seen in snippets
a15, a16, a17, a18, a28, b18, b19, b20, c16-c20.

## GAPS
1. Does a prototype-centroid choice of few-shot examples beat random or boundary examples at equal tokens on a current model (extends Auto-CoT, c13)?
2. Does an explicit "check the rule, not the look" step (after Lupyan 2013) reduce graded errors on parity/triangle-type rule categories in current LLM agents?
3. Does a counter-example or exception step reduce LLM over-acceptance of category membership (Rane 2026: 312/708) at equal tokens?
4. How consistent are current frontier models across elicitation framings for the same concept (extends Suresh 2023, GPT-3 only)?
5. Is there any direct replication of Rosch 1975 family-resemblance results with modern samples, and of the Hampton context result?
6. Prompted typicality ratings of current frontier models vs human norms (Heyman used GPT-3.5 only): what is rho now, and which categories fail?
7. Does the prototype-vs-exemplar split in LLM in-context learning (c10, c11, c12) depend on model, size or task, and can a scaffold choose the better strategy?
8. What do the original Armstrong 1983, Larochelle 2000 and Nosofsky 2000 papers show with exact numbers (still only abstract level)?
9. Do basic-level prompts (naming the problem at basic level) improve analogy retrieval in an agent memory?
10. Is there any study of typicality or prototype use inside agent memory or retrieval systems, 2024-2026?

## Gap search results
Constraints: WebSearch budget was exhausted, and the arXiv API, Semantic Scholar and OpenAlex returned HTTP 429. Work was done through arxiv.org search pages, PubMed E-utilities, Europe PMC and PDFs (evidence d07-d22).

1. Prototype-centroid example selection at equal tokens: STAYS OPEN. Related only: GA-ICL (d10) beats top-k on hallucination detection, E-ICL (d11) shows semantic similarity can mislead. No random/boundary/centroid comparison at equal tokens found. Claim K26.
2. "Check the rule, not the look" step: STAYS OPEN. Closest is StrategyBench (d09): rule statement helps as a constraint, not always above CoT. Larochelle 2000 (d15) also weakens the premise that well-defined categories show typicality (dominance and familiarity explain it).
3. Counterexample step against over-acceptance: PARTLY CLOSED (evidence for caution). d07 shows counterexamples are valid 69% at round 0 but 17-30% by round 5-9, and an LLM judge accepts about twice as many as humans. Effect on Rane-style membership over-acceptance at equal tokens still untested. Claims K23, K24.
4. Cross-framing consistency of frontier models: STAYS OPEN (no 2025-2026 study found beyond Suresh 2023).
5. Direct replication of Rosch 1975 and Hampton context result: PARTLY CLOSED. Dry & Storms 2010 (d16) test family resemblance and polymorphous models in 11 categories, finding common and distinctive features both matter. No direct modern replication of Rosch letter-string study and no replication of Hampton's context result found. K01 raised to two sources.
6. Prompted typicality rho for current frontier models: STAYS OPEN. Adjacent: d12 (open-model internals below 0.55), d20 (psycholinguistic norms, affect better than sensory). No typicality-specific frontier result found.
7. Prototype vs exemplar by model, size, task: PARTLY CLOSED on the human side (d17-d19, d22: both coexist, task and stage decide; exemplar wins on real rocks). For LLMs no new study. DG-Mem (d08) shows keeping both beats either. K25, K28.
8. Originals (Armstrong 1983, Larochelle 2000, Nosofsky 2000): PARTLY CLOSED. Larochelle and Nosofsky abstracts read via PubMed (d14, d15); numbers still absent. Armstrong 1983 abstract not available on PubMed or ScienceDirect (403). Full texts remain unread.
9. Basic-level prompts for analogy retrieval: STAYS OPEN (nothing found beyond c07/c23 style studies).
10. Typicality inside agent memory or retrieval: PARTLY CLOSED. DG-Mem (d08) has exemplar plus category-schema memory with exact ablations; no typicality-weighted retrieval study found.

Corrections: K06 reworded (Larochelle found dominance, not typicality, explains verification times in well-defined categories). K07 now cites human evidence of coexistence. New claims K23-K30 added.
