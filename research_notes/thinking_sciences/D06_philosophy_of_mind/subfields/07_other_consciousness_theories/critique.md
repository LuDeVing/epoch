# D06.07 Other consciousness theories: critique (cross-check)

Checked 2026-12-07. Sources re-opened this session: Binder et al. 2024 (arXiv 2410.13787), Berg et al. 2025 (arXiv 2510.24797), Cogitate 2025 (PMC12137136), Li 2025 (arXiv 2506.22516), Kadavath 2022 (arXiv 2207.05221; abstract and figure text only). Note: the earlier-run note said critique and claims existed; they did not, so both were written now. No evidence_d.jsonl existed.

## Corrections made
1. c09 says the "+17%" headline gap is "for GPT-4o". Wrong. The paper (line "when M1 is Llama-3-70B and M2 is GPT-4o ... +17%") means Llama as M1: 48.5% vs 31.8% (16.7 points). GPT-4o as M1 gets 49.4% vs 36.6% (12.8 points). a17 is right. Claim K12 uses the corrected figures.
2. a17 says GPT-3.5 "failed" the self advantage. The paper gives a small but significant +0.8% (p=0.002); 37.5% is GPT-3.5's own self-prediction accuracy. Wording corrected in K12.
3. b02 gives fMRI searchlight "about 75% posterior, about 60% PFC" and a08 says orientation was "35% in prefrontal ROIs". Source: 35% is MEG orientation accuracy (above chance, possible leakage), not a share of ROIs; fMRI orientation searchlight is about 45% in posterior and not decodable in PFC. a08 reads ambiguously; treat the paper text as authoritative.
4. Confirmed unchanged: Cogitate 194/657 and 123/655 responsive electrodes, 25 duration-tracking posterior electrodes, 8 of 53 (15%), 0/655 onset+offset (BF01>3), BF01 5.11-8.65, 1.94e4 and 3.05, N=256, 583/576 electrodes (29 patients; a note elsewhere says 28, minor). Berg: Table 2 percentages, 0.96 vs 0.16, p=7.7e-16, t=8.06, TruthfulQA 0.44 vs 0.20, t(816)=6.76, 28 of 29, cosine 0.657/0.628/0.587/0.603 with 9,591 pairs, Perez 90-95%. Binder: 48.5/31.8/49.4/36.6/35.2/32.6. Li: 13/19/12 stimuli, 80% rule, Holm. Kadavath: P(True)>0.5 filter claim.
5. c10 "controls 0% for most": correct, with Claude 4 Opus zero-shot 100% and history elevated (authors explain it as bypassing the disclaimer behaviour).

## Contradictions and tensions
- Cogitate supports neither theory fully, yet Lamme-style RPT and Butlin both treat it as indirect. Recurrence vs workspace is not decided by it.
- Berg: experience claims rise when deception/roleplay features are suppressed and truthfulness also rises. That is read by the authors as honesty; a trained-in disclaimer account predicts the same. Not resolved.
- Binder shows privileged self-prediction on easy tasks; Lindsey (c12) shows about 20% introspective detection. Both are narrow; neither shows reliable reporting of internal reasoning.
- Lamme says recurrent loops are sufficient; Butlin note algorithmic (shared-weight) recurrence is cheap in AI, and the unfolding argument says this cannot matter for input-output. Contested.

## Weak spots
- Most of the "theory" evidence is single-paper (Cogitate counted once). Independence in claims K01-K04 is therefore 1.
- Lamme masking, TMS and figure-ground numbers were not read in primary papers (a02, a14, b20 are summaries or metadata). Lau and Passingham 2006 and Lau and Rosenthal 2011 (HOT evidence) were not opened (a13, b19). The HOT evidence base is thus thin here.
- Seen only in snippets: a15 (PCI, 0.31 threshold unverified), b21 (Tononi 2025 Nat Neurosci), b22 (pseudoscience letters), a13, a14, b19, b20.
- Lindsey 2025 read only to character 100,000 of about 403,000.
- Kadavath re-opened at abstract/figure level only, not every table.
- No direct LLM test of HOT or RPT predictions with measured effect on task performance exists in the gathered evidence; all LLM items are self-knowledge, introspection or self-report studies, or IIT proxies.
- Li (2025) uses PCA to 4 nodes; Phi on this reduction is a weak proxy.

## GAPS
1. Does a metacognitive monitor (HOT-2 analogue, graded confidence on the agent's own draft) improve accuracy at equal tokens over best-of-N, on reasoning benchmarks? Look for 2023-2026 studies of self-evaluation or confidence-gated answering with measured accuracy and abstention.
2. Do looped or self-revising agents (RPT analogue) beat an unrolled chain of fresh calls at equal tokens, and by how much? Any measured loop-depth vs accuracy curves.
3. How reliable is LLM self-report of reasoning (introspection) beyond Binder and Lindsey: replications on other model families, failure rates on hard tasks, effect of RLHF?
4. Which primary HOT evidence replicates (Lau and Passingham 2006 relative blindsight; Lau and Rosenthal 2011), and what do failed replications and the 2020-2025 metacognition-at-matched-performance literature show?
5. Primary RPT data: do Fahrenfort 2007 and Lamme 1998-2001 effects replicate, with what sample sizes, and how do the later no-report paradigms change them?
6. Are there published measurements of Phi or perturbational complexity in artificial networks (not LLM hidden-state proxies), and do they predict any behaviour or capability?
7. Do self-referential prompts ('focus on focus') change task accuracy or calibration, not just experience claims? A direct test would show if such loops help or harm reasoning.
8. Results of the second adversarial collaboration (IIT vs neurorepresentationalism vs active inference) once data appear, and any Cogitate follow-ups or re-analyses.
9. Attention-schema theory (Graziano) LLM or agent tests with measured results: it is the one other theory with a build-ready design.
10. Do Butlin-style indicator scorings of recent frontier models (2024-2026) exist with numbers, and do any scores track capability?

## Gap search results (2026-12-07, gap searcher; evidence_d.jsonl d01-d22; WebSearch budget ran out after 2 calls, so arXiv/PMC full texts were opened directly)

CLOSED
- Gap 1 (self-evaluation vs best-of-N): closed in the negative for prompted self-review and positive for log-prob confidence. Prompted revision without external signal lowers accuracy (d01; claim K18). Debate does not beat voting (d02; K19). Internal token confidence beats majority vote at the same sample count and saves 43-79% tokens (d03; K20); verbal self-rated confidence stays overconfident (d04). Remaining caveat: none of these compare at strictly equal tokens against best-of-N.
- Gap 3 (introspection reliability): closed. Song et al. 2025 found no privileged self-access in 21 open models (d08); Binder's result is now contested (K12). Chain-of-thought text is unfaithful (d09, d10; K26).
- Gap 4 (HOT primary evidence): Lau and Passingham 2006 read (d11) with exact numbers; Peters and Lau 2015 (d12) is the main boundary condition. No direct failed replication of the 2006 fMRI was found; Lau and Rosenthal 2011 and Rounis 2010 were not opened.
- Gap 9 (attention schema): two non-LLM artificial tests found (d17, d18; K24). No LLM test.

PARTLY CLOSED
- Gap 2 (loop vs fresh calls at equal tokens): loop-depth curves found (d05, d06, d07; K21) but no equal-token comparison against an unrolled chain of fresh calls. Still open as an experiment for us.
- Gap 5 (RPT primary data): Fahrenfort 2012 (d13) and Sligte 2008 (d14) read; Fahrenfort 2007 and Lamme 1998-2001 not opened (d15 metadata only). No-report paradigm effect on RPT numbers not read.
- Gap 8 (second adversarial collaboration): only protocols and Cogitate re-analyses found (d21, d22; K27). No results.
- Gap 10 (indicator scorings): Butlin 2025 TiCS is a method paper with no model scores (d20); one direct HOT-3 test on open models (d19; K25). No scores for frontier models with numbers found.

STILL OPEN
- Gap 6 (Phi in trained artificial networks): only animats (d16; K23). No measurement on trained neural nets that predicts behaviour was found; search tools were rate-limited.
- Gap 7 (self-referential prompts and task accuracy): no study found beyond Berg 2025 TruthfulQA (K14). The nearest evidence is d01 (prompted self-review lowers accuracy) and d07 (forced continued thinking helps reasoning-trained models); neither tests a 'focus on focus' prompt.

Caveats on this pass: DeepConf, s1, and 2026 papers are preprints; d01 table text was extracted from PDF columns and the Table 7 pairing was inferred from row order; d09 and d04 read at abstract/intro level; Fahrenfort 2012 effect sizes not extracted.
