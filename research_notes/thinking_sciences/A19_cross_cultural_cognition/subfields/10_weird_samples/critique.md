# A19.10 WEIRD samples: cross-check and critique

Checker run 2026-12-07. Earlier notes said claims.jsonl and critique.md existed; they were not on disk, so both were written now. No evidence_d.jsonl was found. Scratch PDFs under D:/research_scratch/A19.10/ were used to re-open sources.

## Numbers re-opened (10 checks)
1. Arnett via Henrich et al. 2010 (a02, a29): 68% US, 96% Western industrialised, 73% US first authors, 12% of world population. Confirmed in the PDF text.
2. Atari et al. 2023 (a19, a20, c02): 94,278 people, 65 nations, r = -.70 p<.001, PC1+PC2 34.3%, .85/.85/.69 correlates. Confirmed.
3. Tao et al. 2024 (a23, c04): GPT-4o Jordan d=4.10, GPT-4 Jordan 4.19. CORRECTION: c04 reads as if 4.19 were GPT-4o; 4.19 belongs to GPT-4. a23 is right.
4. Tao et al. cultural prompting (a24, c05): 2.42 to 1.57, 71.0-80.4%, Jordan 4.10 to 0.36, Finland 0.20 to 2.43. Confirmed.
5. Many Labs 2 (a14): 15,305 participants, 54% replicated, median d 0.60 vs 0.15, 57% d<.20, 32% opposite. Confirmed. Detail added: the sample spans 36 countries and territories; the 0.60/0.15 medians are over all 28 effects, not only WEIRD samples (a14 wording "in WEIRD samples" is loose).
6. Cui et al. 2024 (b06-b08, b22): 72.7/80.6/76.2% main effects, 45.7% GPT-4 interactions, 76.8% vs 41.5% race, +147.3% mean difference, +271.0%, 67.8% and 79.5% significant where original null. Confirmed. Note: GPT-4 interaction significance 51.9% on original nulls (not the 60.9% in b25, which is the overall rate); both appear in the paper for different quantities.
7. Park et al. (b09, b23): 37.5%/37.5% vs 50%, 99.6% vs 99.3% (N=1,030 and 1,023 runs). Confirmed.
8. Li & Ji 2026 (b12, b13): 59,508, 62 countries, rho 0.10 (CI 0.01-0.19), ICC 11.8-16.1%, Chile/China/Portugal. Confirmed.
9. Hanel & Vione 2016 (b01, b24): 86,272 from 60 countries, t(204)=9.84, d=1.38 confirmed. The 23 of 537 count was not found by text search this session; treat as single-source and unverified in detail.
10. Rad et al. 2018 (b04, b05): 51 studies (11.41%) with no location, US 227 (50.8%), over 72% of abstracts no population info confirmed. The 57.8% US and 94.2% Western shares were not located in the page text; they plausibly are shares of located samples (227/393 = 57.8%). Treat as derived, not quoted.

## Contradictions and tensions
- Many Labs 2 (13 of 14 replicating effects similar in WEIRD and less WEIRD samples) sits against Henrich et al.'s claim of large WEIRD gaps. Resolution: the gap is largest for games, perception, categorisation and moral reasoning (HHN), small for lab-style social psychology effects (ML2). Different effect families, not a clean contradiction.
- Hanel & Vione (students similar to public in most comparisons) vs HHN (students are the extreme). They test different things: student-vs-public within a country vs WEIRD-vs-other across countries.
- Cui et al. (LLMs replicate 73-81% of effects) vs Wang et al. and Park et al. (LLMs flatten variance, GPT-3.5 replicates 37.5%). Differences: model generation (GPT-3.5 vs GPT-4/Claude 3.5), effect type, and measure (direction vs spread).
- Cultural prompting helps in Tao et al. but local-language prompting does not in AlKhamissi and Cao et al. Prompt content (persona) and prompt language are separate levers.

## Weak spots
- Most LLM evidence uses 2023-2024 models and survey items likely in training data. Cui et al. found little pre/post-2022 difference, but contamination is not excluded.
- Cao et al. use n=6 Hofstede dimensions: no real power. Treat as weak.
- Hofstede, WVS and IVS are themselves Western-built instruments; "alignment" depends on that framing.
- Seen only in snippets or not re-read: a12, a16, a17, a18, a31, b18, b19, c31; also Rad shares above.
- Nothing here tests a scaffold at equal tokens. All agent_test items are proposals.
- Important cultures with little data: Africa, South Asia; most surveys cover 36-107 countries with few non-Western languages.

## GAPS
1. Does a scaffold step ("state which population this answer assumes, then check an alternative") reduce distance to non-WEIRD survey means at equal tokens, and does it hurt WEIRD-country accuracy (the Finland 0.20 to 2.43 reversal)?
2. Do 2025-2026 frontier models (GPT-5, Claude 4+, Gemini 2.5+) still show r about -.70 between cultural distance and similarity, or has it shrunk? Atari and Tao used 2023-2024 models.
3. Does explicit verbalised distribution output (Meister) fix variance flattening better than multi-sample voting at equal tokens, across cultures?
4. Which effect families replicate in LLMs when the original was cross-cultural (games, categorisation, Muller-Lyer), rather than WEIRD lab effects? No LLM study tested these directly.
5. Does the 4% student-vs-public result (Hanel and Vione) hold for LLM student personas vs general-public personas?
6. Is order-position artefact (Park: 99.6% vs 99.3%) still present in current models, and does a reverse-order check at equal tokens remove it?
7. Is multilingual prompting gain real once content is held constant (native-language vs translated persona)? Evidence conflicts across AlKhamissi, Cao, Luther and Brown.
8. How much of "WEIRD bias" is training-data language share (93% English in GPT-3, Johnson) vs RLHF raters? Only base vs aligned comparison (Santurkar) addresses this.
9. Do Rad et al. sampling shares (US 50.8%, 94.2% Western) hold for 2020-2026 psychology journals after open-science reforms?
10. What is the verified count behind Hanel and Vione's 23 of 537 Bayes-factor result?

## Gap search results (run 2026-12-07, gap searcher)
Evidence in evidence_d.jsonl (d01-d15). Search APIs (arXiv, Semantic Scholar, OpenAlex) were rate-limited, so coverage is partial.

**Correction found:** Hanel and Vione's "23 of 537" (4%) is strong evidence for the NULL (students similar to public), not for a difference. Full split: 23 strong null, 299 moderate null, 97 moderate difference, 78 strong difference, 40 inconclusive. K02 and b01/b24 rewritten accordingly (d01, d02).

1. Scaffold step at equal tokens: PARTLY CLOSED, still open for the exact test. Luther and Brown 2025 (8 models) show country prompting helps 7 of 8 but is model-dependent (Llama 3.1 -27%) and pulls France toward the US; Kwok et al. show stating nationality raises agreement 51% to 70%. No equal-token scaffold test, no WEIRD-accuracy penalty measured except Finland (Tao).
2. 2025-26 models: PARTLY CLOSED. GPT-5, Claude Opus 4, DeepSeek-V3.1 still sit closest to the US (5 of 8). No r vs cultural distance recomputed, so the -.70 figure is not re-tested.
3. Verbalised distribution vs voting at equal tokens: OPEN. Verbalized Sampling (2026) supports verbalising at fixed compute but not on cultural survey means.
4. Cross-cultural effect families in LLMs: OPEN (nothing found; search limited).
5. Student vs public personas: OPEN (nothing found).
6. Order artefact in current models: OPEN. Only 2023 evidence (13%-75% gaps; GPT-4 more stable).
7. Native-language vs content: MOSTLY CLOSED for 2023-24 models. Kwok et al. hold nationality constant: native language hurt, country statement helped. Not tested on 2025 models.
8. Data share vs RLHF raters: PARTLY CLOSED. Verbalized Sampling shows rater typicality bias drives mode collapse (diversity retained after DPO 23.8% direct vs 66.8% VS); not a cultural-value decomposition.
9. Sampling shares after reforms: CLOSED. Thalmayer 2021: US a little over 60%, majority world 4-5%; paediatric EEG 2025: 85% NA plus W. Europe.
10. 23 of 537: CLOSED (count verified, meaning corrected).
