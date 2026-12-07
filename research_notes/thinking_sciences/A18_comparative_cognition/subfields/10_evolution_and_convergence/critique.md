# A18.10 Evolution and convergence: cross-check critique

Cross-checker run 2026-12-07. Inputs: evidence_a (25 lines), evidence_b (25), evidence_c (28). No evidence_d file existed. claims.jsonl (22 claims, A18.10-K01 to K22) and this file were missing despite the resume note, so both were written fresh.

## Re-checks of key numbers (against Europe PMC abstracts and full text this session)
1. Olkowicz 2016 (a19/b02): "twice as many neurons as primate brains of the same mass"; corvid/parrot forebrains equal or exceed larger primate brains. Confirmed from abstract.
2. Pika 2020 (b04/b05): 754 tests, 8 ravens, 4 sibling groups; full-null chi2=17.265, df=9, P=0.045; age x scale chi2=2.417, df=4, P=0.660. Confirmed in full text (PMC7728792).
3. Pika 2020 headline: abstract says subadult ravens look "very similar" to adult apes in quantities, causality, social learning, communication and theory of mind. Confirmed. It is not a claim of equality on every scale; space was weak.
4. Jelbert 2014 (a14/c25): crows preferred water over sand, sinking over floating, solid over hollow, high over low water; failed tube width and U-tube; "rivalling 5-7 year old children". Pass/fail pattern confirmed (4 of 6). The percentages (76.3, 88.0, 89.0, 86.8) are not in the abstract; they were taken from full text earlier and not re-opened.
5. Kabadayi 2016 (b06/b25): ravens, NC crows and jackdaws indistinguishable from great apes on the cylinder task; absolute and relative brain volume predict within birds. Confirmed.
6. MacLean 2014 (b07): 567 individuals, 36 species, absolute brain volume best predictor. Confirmed.
7. Hennefield 2018 (a15/b14): not re-found in Europe PMC; numbers kept from the earlier opened read.
8. Amodio 2021 (a17): not re-found in Europe PMC; kept.
9. CheeseBench, Animal-AI, Shen 2025, Geerts 2026: could not re-open; arXiv API returned 429 (shared daily budget used up). They stay as read earlier (opened:true in the evidence), with no independent re-check this run.
10. a20 (Gunturkun 2024) pallial neuron counts (raven 1.2 billion) versus a19 whole-brain raven 2.17 billion: not a conflict (pallium versus whole brain), but a reader could mistake it.

Corrections: none to the numbers that could be re-checked. Small fixes to note: a12 and b08 are the same paper, a15 and b14 the same paper, a19 and b02 the same paper, a14 and c25 the same paper, a08 and b11 the same paper. They must not count as independent sources; the claims use that rule (so some "independent_sources: 2" counts rest on a primary plus a later citing review). a15 says "over 32 experiments" while b14 says five articles; the unit is unclear. The a20 source field has a text-encoding fault (broken characters in the author names); fix when the files are merged.

## Contradictions between sources
- Jays: Clayton/Dally/Emery (a03-a07) report cache protection from watchers and experience projection; Amodio 2021 (a17) found no effect in five experiments, including replications. The original N is 6-8 birds. This is the central contested claim of the whole field.
- Aesop task: Jelbert (a14) reads it as partial causal understanding; Ghirlanda and Lind and Hennefield (a15, a16, b24) reanalysed the data and find preference plus trial-and-error learning. Both fit the data.
- Episodic-like memory: jays pass what-where-when (a08/b11) but children given the same design pass by location memory alone (b12).
- Brain size: MacLean (b07) says absolute volume predicts self-control; Kabadayi (b06/b25) show corvids match apes at much smaller volume. Olkowicz (b02) offers neuron density as the reconcile.
- Pika 2020 reports no social vs physical split in ravens, while it cites that the original ape/child battery failed to confirm such a split (b22), so the scale structure is itself doubtful.

## Weak spots
- Almost all founding corvid studies are 6-8 birds from one or two labs (Cambridge, Vienna, Auckland). No ManyBirds-style multi-site test of the key claims exists in our evidence (ManyPrimates, b16, is the only model).
- LLM evidence is thin and indirect. The only direct animal-task LLM test is CheeseBench (7B-72B open models, rodent tasks, 15 trials per environment, about +-25 point CI). No LLM was tested on Aesop, cylinder, caching or raven batteries (c26).
- Many LLM results are small open models. Findings on frontier scaffolded agents are absent.
- Convergence at the neural level (a21, a22) was read from abstracts only. Behavioural convergence is where the strength lies, and it is the part with N of 6-8.
- Platonic/brain-alignment convergence (c15-c17) is a different sense of "convergence" and is correlational. Do not use it to support the corvid-ape thesis.

## Seen only in snippets or abstracts
a01, a08-a11, a12/a13, a21, a22, a24, b20 (PDF blocked), c26-c28.

## GAPS
1. Has anyone run Amodio-style or Ostojic-style jay replications at larger N or multi-site since 2021, and did the observer-effect survive? (decides how much weight "mind-reading" labels get)
2. Do LLMs show the same partial profile as crows on the Aesop water-displacement tests (pass water/sand, fail U-tube) when given text or image versions with and without trial feedback?
3. Does an LLM agent with external memory (scaffold) close the CheeseBench working-memory and radial-arm-maze gap (5% vs 70%), or does it hit the same limit as in-context history?
4. Does more context history or chain-of-thought really hurt on frontier models in animal-style tasks (CheeseBench ablation was a 7B VLM only)?
5. Is there a quantified test of "experience projection" in agents: does an agent that stored its own past exploitation (memory) behave differently from a naive one at equal tokens?
6. What are the full-text numbers for Hennefield 2018 (32 experiments vs five articles) and Amodio 2021 (all five experiments), so the replication line can be cited exactly?
7. Do ManyPrimates or ManyBirds-style multi-site corvid data exist (2022-2026) that test the cylinder task or the Pika battery in new birds?
8. Are there newer neuron-count or cortex-like-circuit results (2021-2026) that test the pallial convergence claim beyond Stacho 2020 and Nieder 2020, with numbers?
9. Do transitive-inference LLM results (Geerts 2026) show symbolic distance and terminal-item effects in scaffolded agents the way in-weights models do, and does a number-line prompt help at equal tokens?
10. Which LLM-vs-animal comparison method is sound enough (Ying 2025 critique) to use as an internal agent test, given the human-validated-label and rule-use problems?

## Gap search results (gap searcher, 2026-12-07)
Evidence written to evidence_d.jsonl (d01-d20). arXiv and Semantic Scholar APIs were rate-limited; Europe PMC full text, WebFetch and 4 of 6 WebSearch calls were used.

1. Jay replications since 2021: CLOSED (negative). No larger-N or multi-site follow-up found in Europe PMC (2021-2026). Amodio 2021 (d01-d04) stands: 5 experiments, 7-9 birds, 0 effects, plus an unpublished third failure. Miller 2026 (d05) still cites the 2001 experience-projection result with no replication. Weight on "mind-reading" labels should stay low.
2. LLM on Aesop tests: OPEN. No study found (d19). Search was limited by rate limits.
3. Scaffold memory vs CheeseBench RAM gap: PARTLY CLOSED. CheeseBench v2 (d12, d13) shows frontier models close the gap in context (Opus 4.7 100%, Opus 4.6 90%, GPT-4.1 0%; about 10 trials). External memory was not tested, only a 500-character notes field. Correction to K14: v1 headline numbers were revised.
4. Context/CoT hurts on frontier models: OPEN. Ablations are still 7B only, single runs, +-25 points, with 31.1 vs 46.7 for the same default (d13). Treat K15 as weak.
5. Experience projection in agents: PARTLY CLOSED. No direct test, but Dixit 2026 (d14) and Ban 2026 (d15) show self-written memory can be harmful or empty of capability. New claim K24.
6. Exact numbers: CLOSED. Hennefield 2018: five articles, 33 experiments (d11). Amodio 2021 all five experiments with test statistics (d02-d04).
7. ManyBirds/ManyPrimates corvid data: OPEN for cognition. ManyBirds neophobia exists (d06); Loyant 2025 (d07) says cylinder task has validity and reliability problems and calls for collaboration. K04 moved to contested.
8. Newer neuron/pallial results: PARTLY CLOSED. Strockens 2022 and Kverkova 2022 add numbers (d09, d10, abstract only). No new circuit-level test beyond Stacho 2020 and Nieder 2020 found.
9. Transitive inference in scaffolded agents: OPEN. Geerts forced yes/no with zero thinking (d16); earlier IEEE paper only seen as a snippet (d17).
10. Sound LLM-vs-animal method: PARTLY CLOSED. Ying 2025 numbers confirmed (d18: 117 participants, 69.7% mean agreement, Social support 45%). Use objective-outcome tasks plus same-format human or animal data; avoid label-based social benchmarks.

Claims changed: K04 to contested; K06 rewritten with exact numbers; K09 unit fixed (33 experiments); K14 to contested and rewritten; K15 weakened; new K23-K26.
