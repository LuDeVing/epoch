# Critique: F01.11 Embodiment and image schemas (cross-check)

Note: the run notes said an earlier critique.md, claims.jsonl and a partial evidence_d.jsonl existed. None were on disk, so both files were written fresh here. No evidence_d.jsonl exists; evidence_a/b/c (83 lines) were kept unchanged.

## Numbers re-opened this session (full text or PDF)
1. Wicke and Wachowiak 2024 (arXiv 2402.00956): GPT-4 average Spearman 0.61, Llama-2 13b 0.31, 70b 0.38, GPT-3 base nearly always "4", GPT-4 closest to humans for 70% of schemas, mean answer gap 0.39 points; pseudo-visual GPT-4 0.82/0.83; GPT-4-vision 0.57/0.56; IDEFICS about 0. CONFIRMED.
2. Morey et al. 2022 (Springer page): 18 labs, 1,492 recruited, 214 excluded, 1,278 analysed, 35,706 trials, native English d=0.0036, F=0.121, p=.728. CONFIRMED.
3. Zwaan and Pecher 2012 (PLOS): shape 57 ms t(175)=3.80 BF01=.02; 70 ms t(175)=4.07 BF01=.01; colour median 157 ms t(151)=3.91. CONFIRMED.
4. Steen et al. 2014 (PMC): Exp 4 N=1,026 after exclusions (1,205 completed); Wald p=.64, .28, .91, .69. CONFIRMED.
5. Olivier and Bouraoui 2025 (arXiv 2509.03644): table 91.00 / SymbCoT 93.00 / VERUS-LM 88.67 / Logic-LM 87.63 / GPT4-CoT 75.25 / GPT4 71.33, others from Callewaert et al. 2025. CONFIRMED.
6. Chlapanis et al. 2026 (arXiv 2605.08837): rating best r=0.76 vs ceiling 0.87; 93 shared words 78.4% vs 31.8%; clamping +5.3/+4.7/+9.4%. CONFIRMED (the 0.760 value is Claude Sonnet 4.6).
7. Thomas 2026 (PMC): N=368, 864 vs 920 ms, F(1,364)=65.44, partial eta2=.15; auditory load 90 ms vs 29 ms; visual load similar. CONFIRMED (the finding is auditory-load specific; b14 should not be read as all load types).
8. Xu et al. 2025 (PMC12454144): F(2,1704)=729.72, eta2=.46; B=0.99, t(16)=6.16. CONFIRMED.
9. CORRECTION: Xu et al. 2025 counts of model-human distributions not below human-human are 16/28 non-sensorimotor, 4/20 sensory, 2/18 motor. Evidence lines b27 had 4/24 and 2/20. The corrected values are used in claim K12.
10. Huang and Tse 2015, Winter 2022, Cai 2025, Chen 2026: not re-opened; kept as recorded.

## Contradictions between sources
- ACE: Winter 2022 meta-analysis d=.129 (p=.007) versus Morey 2022 d=0.0036. Likely publication bias in the older pool; Winter's pool predates the multi-lab test.
- Cai 2025 finds ACE cells in Chinese, but with 20 critical sentences, one test at p=.042, and effects that flip by axis and animacy. Treat as exploratory.
- Motor gap: Xu 2025 (GPT-3.5/4, PaLM, Gemini) says motor ratings are worst; Chen 2026 says six frontier models are at the human baseline on 9 of 11 Lancaster dimensions, and a new Chinese set shows the same. Likely a model-generation effect, and possibly different scoring; not resolved.
- Lee 2025 says multimodal models gain little; Xu says visual training helps visual dimensions. Compatible only if the gain is confined to visual dimensions.
- Beast/virus: original 74% vs 56% (N=485) against four nulls (N up to 1,026). The reading effect (b08) suggests the text, not the metaphor, drives the result.

## Weak spots
- Olivier and Bouraoui: one dataset, GPT-4 only, and a solver does the reasoning. Logic-LM, which has no image-schema layer, scores 87.63, so the schema contribution is at most about 3 points and is untested. SymbCoT is higher.
- Xu 2025 appears twice in the evidence (a22-a24, b27-b29 and the earlier preprint c05-c07). Count it as ONE lineage when scoring independence.
- Wicke and Wachowiak is the only LLM reproduction of the classic schema studies; the human data were not re-read from the original papers (a03-a05, c19-c21 opened:false).
- Chlapanis 2026 is a single, recent, non-peer-reviewed preprint; the SAE result covers only Gemma 3 4B and 12B.
- Kramer 2025 reports bar charts only; Prystawski gain is 0.13 on a 4-point scale.

## Seen only in snippets or unopened
a11 (Morey cited via another paper; now covered by b12), a21, a26, a27, c19-c23, a03-a05 originals.

## What the evidence says for the agent
Image schemas have no strong direct measured benefit as a prompt or scaffold device. The one positive test (Embodied-LM) is confounded by the solver. Behavioural embodiment effects mostly replicate poorly (ACE, beast/virus, up-is-good) or are small (orientation). The schema should not add an image-schema operator (consistent with SCHEMA.md section 4b); the only plausible hook is a spatial-predicate representation for constraint puzzles (O4), pending an ablation.

## GAPS
1. Does the image-schema predicate set add anything beyond a generic solver translation? Run Embodied-LM with generic versus image-schema predicates on the same LogicalDeduction and other puzzle sets at equal tokens.
2. Does any current frontier model (the one we use) show the motor-dimension gap on Lancaster norms, as in Xu 2025, or no gap, as in Chen 2026?
3. Does asking for emotion and internal-state properties of an abstract concept (Chlapanis gap) improve answers on abstract reasoning items at equal tokens?
4. Is there any LLM study on action-sentence or orientation effects (simulation) that links to answer quality, not only to norms?
5. What is the effect of image-schema labelling (container, path, force) as an intermediate step on commonsense or spatial benchmarks (for example StepGame, bAbI-spatial) for strong models?
6. Do metaphor-framing prompts shift LLM policy answers (beast versus virus) at all, and by how much against human 74% vs 56%?
7. Are the Olivier and Bouraoui results reproduced by an independent group, and with open models?
8. Do the original Gibbs 1994 and Beitel 2001 human numbers hold in modern large-sample online replications (the reference norm for LLM comparison is N=24 to 27)?
9. Does the Liu and Lupyan four-mechanism account predict which LLM schema mappings come from text statistics alone?
10. Are there robotics or embodied-agent studies (not text) where image-schema representations measurably improve planning versus plain language plans?

## Gap search results (gap searcher, evidence_d.jsonl d01-d17)

Budget note: 5 of 6 WebSearch calls used (the 6th was refused: shared budget exhausted). arXiv export, Semantic Scholar and OpenAlex were rate-limited after a few calls, so citation chasing for gaps 7 and 9 was incomplete.

1. Image-schema predicates vs generic solver translation: STAYED OPEN. Olivier and Bouraoui re-read (d09): GPT-4 only, no generic-predicate ablation. Generic LLM+ASP pipelines get gains of the same size (d08: DeepSeek StepGame 31.3 to 87.7; d07: Map+ASP 100%). Claim K15 now contested; new K22.
2. Motor gap on current frontier models: PARTLY ADDRESSED, still open. Lee 2025 (d13) tests 21 models incl. GPT-4.1, Gemini-2.5, LLaMA-4 on six perceptual modalities only (top r 0.58-0.65, below human agreement on auditory, haptic, visual). No opened source tests the motor effectors on today's frontier. Must be run directly on our model.
3. Emotion and internal-state property prompt on abstract reasoning: STAYED OPEN. No study found that tests it at equal tokens.
4. LLM study of simulation effects linked to answer quality: PARTLY CLOSED. Jones, Trott and Bergen 2024 (d01-d04) test implied shape, colour, orientation, size, volume in multimodal models (shape and colour yes; others no; GPT-2 text similarity does not reproduce the human effect). Link to answer quality only through the tiny Fig-QA effect (d15, r 0.022-0.073). No ACE test on LLMs found. New K21.
5. Image-schema labels as intermediate step on StepGame, bAbI-spatial: CLOSED NEGATIVE for what exists. No such study found; generic CoT/ToT and ASP already reach 85-100% for GPT-4 (d07), so headroom for a schema-label step is small. New K22.
6. Metaphor framing of LLM policy answers: STAYED OPEN. The 2026 paper that a search summary said measured this (Hu et al., d05) only uses beast/virus as an illustration; its real results concern training-data misalignment (K24). Correct this when citing.
7. Independent reproduction of Olivier and Bouraoui: STAYED OPEN. No reproduction found; the Blue Sky paper (d10) has no experiments. Citation lists could not be fully pulled (rate limits).
8. Modern large-sample human replication of Gibbs 1994 / Beitel 2001: STAYED OPEN. Search found none (d14, snippet only). K25.
9. Liu and Lupyan mechanisms vs LLM mappings: STAYED OPEN. No direct LLM test found; the Jones result (d03) that text-only GPT-2 misses the orientation effect is the closest indirect hint; counter-mapping phrases in text (d16, snippet) predict model mixed behaviour.
10. Robotics studies with image-schema benefits: CLOSED NEGATIVE. Only a position paper (d10) and a symbolic robot paper without baselines (d11); a 2026 audit of language in embodied agents (d12) does not mention image schemas.

Net effect on the agent: nothing here supports adding an image-schema operator. If anything is tested, it is a spatial-predicate translation step for puzzles, against a generic-predicate control and generic CoT at equal tokens.
