# Critique and cross-check, E18.07 Behavioural finance and game theory

Note: the task said critique.md and claims.jsonl already existed. They did not (only evidence_a/b/c were present, no evidence_d). They were written in this run.

## Numbers re-opened and confirmed (source text read this session)
1. Chen et al. 2023 (a/b/c CCEI): 0.998/0.997/0.997/0.999 GPT vs 0.980/0.985/0.967/0.963 humans, literature mean 0.918 (range 0.81-0.99). Confirmed.
2. Yee and Koh 2026: loss aversion 1.12 to 3.00 (d=1.82), herding 0.61 to 0.90 (d=1.95), human lambda 2.25. Confirmed.
3. Henning et al. 2025: MSE Claude-3.5-Sonnet 0.536, GPT-4o 0.789, Gemini 3.103, Mistral 5.694, Grok-2 17.325, humans 429.8. Confirmed.
4. Akata et al.: overall score 0.697/0.814/0.730/0.839/0.854; 1224 games split; GPT-4 vs Claude 2 d=0.20; PD d=0.33. Confirmed.
5. Odean 1998 counts 13,883 / 79,658 / 11,930 / 110,348. Confirmed.
6. Barber and Odean 2000: 66,465 households, 11.4 vs 18.5 vs 17.9 percent. Confirmed.
7. Bouwmeester et al. 2017: 3,596 participants, 10.37 compliant-only figure present. Confirmed (0.37 ITT present).
8. Lopez-Lira and Tang: Sharpe 6.54, 3.68, 2.33, 1.22; 2.97 for GPT-4. Confirmed.

## Corrections
- Yee and Koh sample size: b23 says 24,000 agent-scenario pairs, c19 says 19,200. Paper: 19,200 in main analyses, 24,000 including an additional set. Use 19,200 for the main claims.
- Odean PGR/PLR values (0.148, 0.098) were computed from counts, not copied from a printed table; treat as derived.

## Contradictions between sources
- Disposition effect: human data show it strongly (Odean), LLMs show the opposite or none (Malberg: about -0.8; Yee and Koh baseline ratio 0.06). Direction of bias is model and measure dependent.
- Herding: Yee and Koh baseline 0.61 vs Fin-Bias 70-96 percent depending on model and prompt; different constructs, not comparable.
- Cooperation: Affonso shows large generation drift; Akata shows GPT-4 never forgives. Older studies (Phelps, Lore) are on retired models.
- Fairness theory: Rabin vs Fehr-Schmidt predict different things; evidence a04 only calibrates the latter.

## Weak spots
- Most LLM studies are on one or two model versions at temperature 0.7-1 with 10-100 samples; versions are retired.
- Mei et al. (PNAS) lines a20 and c24 were not opened there, but b20 was opened via PMC. a22 (BSV 1998), a21 and a23 are snippet-only or empty; Pluribus, Diplomacy lines unopened.
- Lookahead contamination for finance LLM studies.
- Relevance to the schema is background only; no G/S/O change is supported strongly.

## GAPS
1. Does a separate "act from stated belief" step improve game play at equal tokens for current models (ring-network 0.95 vs 0.70 gap)?
2. Does social chain-of-thought (predict partner first) generalise beyond Akata's repeated games to other frontier models?
3. Is the unforgiving-GPT-4 pattern still present in 2026 models (Claude, GPT-5 class)? Affonso suggests drift.
4. Does time or token pressure on an LLM change cooperation, given the human intuition effect largely failed to replicate?
5. How stable is LLM disposition effect and loss aversion across prompts, temperature and model version in unified protocols?
6. Do LLM investor biases predict anything in agent decision tasks (sunk cost, churn) at equal tokens?
7. Verified numbers for Mei et al. (PNAS) behavioural Turing test and Engel meta-regression applicability to LLMs.
8. Behavioural finance replications: post-1998 failed replications of disposition effect and overconfidence trading (Barber-Odean) in other markets.
9. Pluribus and Diplomacy-style results: does equilibrium search help LLM agents (Consensus Game follow-ups)?
10. Does stake size or framing change LLM fairness choices as it does in humans (Rabin stylised fact C)?

## Gap search results (evidence_d.jsonl, d01-d21)
Limits of this pass: the arXiv search API, Semantic Scholar and OpenAlex were rate-limited (HTTP 429), and the shared WebSearch budget ran out after two queries. Sources were found by those two searches and by following references in opened papers. Gaps that needed fresh searches stay open.

1. CLOSED NO / OPEN. Act-from-belief step at equal tokens: no study found that tests it. d19 shows the opposite in markets: stated forecasts drive actions tightly. d05 shows rationale content tracks choices (correlational). Still open.
2. OPEN. Social chain-of-thought beyond Akata: no follow-up found. d03 says Akata's GPT-4 robustness results do not carry to GPT-4o.
3. MOSTLY CLOSED. Unforgiving-GPT pattern: GPT-4o still GRIM at T=0 (d01), but Claude, Llama, GPT-5, Gemini differ (d01, d04), and the stopping-probability defection result does not hold (d03). In anonymous one-shot games all modern models defect (d07).
4. PARTLY. No test of time or token pressure on LLM cooperation. Closest: survival pressure lowers cooperation by about -10 to -45 points (d08, table layout uncertain). Not the same manipulation. Open.
5. PARTLY. No unified protocol study varying temperature, prompt and version. Evidence of instability: disposition effect present in d19, absent in earlier claims; Llama 3.1 vs 3.3 MSE 113.8 vs 0.05 (d19); CogBias runs only T=0 (d21). Open for a direct test.
6. PARTLY. Sunk cost absent in gpt-oss-120B (d20). Churn not tested. Open for churn.
7. CLOSED. Mei et al. numbers verified from PMC text (d11). Engel meta-regression applicability to LLMs is still untested.
8. CLOSED for the disposition effect and trading cost: Taiwan replication (d13, d14), December and goal-frame reversals and belief-revision challenge (d15, secondary). Overconfidence trading evidence is still from one author group (d12). No explicit failed replication found.
9. PARTLY. Consensus Game: gains over majority vote on GSM8K are within noise (d16). Cicero and Pluribus read only through summaries (d17, d18). No LLM-only follow-up found. Open.
10. PARTLY. Stake size changes LLM play with model-specific direction (d09, d10); no LLM ultimatum stake-size study found. Open for fairness.

Contradiction logged: d01/d04 contradict the generalised reading of Akata's unforgiving GPT-4 (K07 now contested). K16 upgraded to established. K01 upgraded to established (Taiwan replication, shares an author with the original).
