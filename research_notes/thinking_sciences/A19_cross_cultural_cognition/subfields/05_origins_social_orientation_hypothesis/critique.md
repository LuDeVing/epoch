# A19.05 Social orientation hypothesis: cross-check and critique

Note: the earlier run's critique.md, claims.jsonl and evidence_d.jsonl were not on disk. Evidence a/b/c (80 lines) were kept. claims.jsonl (17 claims, K01-K17) and this file were written now. No evidence_d exists.

## Re-opened numbers (10 checked)
Confirmed against full text this session:
1. Oyserman & Lee prime effect mean d = .53 (as cited in Varnum 2010, PMC page). Confirmed.
2. Individual-level r = .11 (Na et al., cited in Varnum 2010). Confirmed.
3. Santos 2017: practices B = .02, t(142.03) = 13.54, R2m = .12; values B = .03, t(191.88) = 9.76, R2m = .12. Confirmed.
4. Santos development R2m = .58 practices, .35 values; pathogen .03/.02. Confirmed.
5. Talhelm & Dong 2024: N = 196 (188 thought task); holistic B = 0.28, r = .15; nepotism $24 vs $50 US-Singapore. Confirmed.
6. Talhelm & Dong: difference about two-thirds of UK-Japan self-inflation gap. Confirmed.
7. Jin 2023: TCT holistic share 0.87 (GPT-3.5, SD .06), 0.85 (GPT-4, SD .05); GPT-4 interdependence p = .07. Confirmed.
8. Sun & Wang 2025: framing d = -2.095, eta2 = .542; language d = 0.045 (p = .150); model origin d = 0.169 (p = .0089); only 3 of 8 models shifted by language. Confirmed.
9. Talhelm 2018 Starbucks: gamma = -0.42, P = .010, city-level r = .79; wheat about 10% more alone on weekdays. Confirmed (8,964 count not re-found by text search).
10. Original Talhelm 2014 N = 1,162 (via Hu & Yuan): not re-opened.

## Corrections
- b22 and c22 say "78 countries ... from memory". The paper says 77 countries, 51 years. Use 77.
- a28 and the lagged-model number differ: development R2m .58/.35 is the main model; .48/.43 is the lagged practice model. Not a conflict, but do not mix them.
- a22 mixes the farm-pair effect sizes with Uskul's descriptive percentages (75/60/68). Treat the percentages as secondary, not from the 2024 study's own test.
- b19, b20, b21, b24, b25, c22, c23 duplicate or restate opened lines (a01, a13, etc.) and carry opened:false. Do not count them as independent sources.
- c12 duplicates a29: both are only the Lu et al. abstract/description. Lu's exact numbers were never read.

## Contradictions between sources
- Lu 2025 (Chinese prompt gives interdependent, holistic output) vs Sun & Wang 2025 (language effect minimal) vs Hu 2026 (origin and language often act opposite to humans). Unresolved.
- Jin 2023: GPT is holistic on process tasks but unclear on value tasks; Atari 2023: GPT sits with the most analytic WEIRD groups on triads. These disagree on the triad task (0.85-0.87 holistic vs analytic placement). Scoring and item sets differ.
- Guntuku 2024: rice areas use fewer "we" words, opposite to the interdependence prediction.
- Rice theory: Talhelm 2018, 2020, Guntuku 2024 support it; Ruan 2014 and Hu & Yuan 2015 undercut it. Talhelm & Dong 2024 effects are smaller than East-West gaps.
- Frontier: self-selection (Kitayama, Bazzi, cosmopolitan study) vs adaptation; not separable in most designs.

## Weak spots
- The founding paper is a short review with no effect sizes and three unpublished sources.
- Individual-level correlation is r = .11, so the "orientation drives style" mechanism is weakly supported at the person level.
- Most frontier and rice evidence is correlational; only Bazzi (identification strategies) and Talhelm & Dong (quasi-random, N = 196) get close to causal.
- Priming evidence is mostly Western samples.
- Many LLM studies use single temperature 0, survey items, and a few prompts. Sun & Wang show wording alone dominates.
- Only snippets: Lu 2025 (abstract), Karinshak 2024, Varnum 2024 historical LLMs, Chen 2024 simulators, Oyserman 2002 meta-analysis, Grossmann & Varnum 2011.

## GAPS
1. Does an agent's analytic/holistic output shift reliably with an independent vs interdependent self-framing in the prompt, at equal tokens, once item wording is held fixed (paraphrase control)?
2. What exactly did Lu et al. 2025 measure (items, N, effect sizes), and does it survive the Sun & Wang wording control?
3. Does a stepwise "infer the context, then answer" operator (pragmatic chain of thought) beat persona prompting on culture-sensitive items, and at what token cost?
4. Does the weak individual-level link (r = .11) have an LLM analogue: do persona-level self-construal scores predict triad choices within one model?
5. Is there a replication of Oyserman & Lee d = .53 priming with non-Western samples or with LLM "participants"?
6. What are the effect sizes and N in Kitayama's Hokkaido studies, so frontier effects can be compared to rice effects (d vs r)?
7. Does choosing analytic vs holistic mode per task (rather than a fixed default) improve accuracy on tasks known to favour one style, such as field-dependence or attribution?
8. Do the rice-wheat and frontier results hold in independent preregistered replications outside China and the US?
9. Do historical or time-period LLMs (Varnum et al. 2024) reproduce the Santos rise in individualism, and what is the measured fit?
10. How does default LLM individualism change with newer models and non-English training mixes (post-2025), beyond the Claude/GPT/Gemini set in Venkata 2026?

## Gap search results
Search was limited: arXiv, OpenAlex and Semantic Scholar APIs returned HTTP 429 (shared rate limit), Nature and PNAS pages were blocked. 6 WebSearch calls used. Evidence is in evidence_d.jsonl (d01-d17; 11 opened).

1. Self-framing shifts output at equal tokens with paraphrase control: STILL OPEN. No LLM study found (d15). Human priming is weak (d05-d09).
2. What Lu 2025 measured: PARTLY CLOSED. Scales and N per measure now known (d01: 4 scales x 100, attribution 1,200 per language from 12 vignettes). Effect sizes and whether the prompt arm survives wording control stay open (d02, d04).
3. Context-inference step vs persona prompting at token cost: OPEN. Nasim 2026 (2604.17718) found but unreadable (d16).
4. LLM analogue of r = .11: OPEN, no study (d15).
5. Replication of Oyserman & Lee d = .53: CLOSED for humans as "weak": UK N = 82 and 132 null (d05, d06); Chinese students weak and inconsistent (d08, d09). No LLM replication. New tension: benchmark mean d = .34 vs .53 (d07).
6. Kitayama Hokkaido effect sizes: PARTLY CLOSED. Ishii 2014 gives N and r (.27 to .64) but comparisons involving Hokkaido were equivocal and Study 2 was under-powered (d10-d12). The 2006 N and d are still unread (d13). Not on the same scale as rice d.
7. Per-task analytic/holistic mode switching: OPEN, no source reached.
8. Preregistered, independent rice and frontier replications: OPEN. Only same-network Japan and India tests found (d16, unopened).
9. Historical LLMs: CLOSED as "not tested". Varnum 2024 is an opinion piece (d14, unopened; 403).
10. Newer models and non-English mixes post-2025: OPEN. Sun and Wang model-level reversals (Kimi vs GPT, d03) are the only new datum.

Changes to claims.jsonl: K03 downgraded to contested; K04, K14, K16 got evidence; K19-K23 added.
