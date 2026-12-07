# Critique and cross-check: B01.10 Individual differences and stimulation

## Re-opened sources (numbers confirmed)
1. Gerwig 2021 (PMC8167550): 112 studies, k=849 of 1,293, N=34,610, r=.25 [.21,.30], trim-and-fill .27; fluency .20, originality .31, composite .37 (not robust), be-creative+originality .34; age beta .01; all-male .34, all-female .17; Kim 2005 r=.174. All confirmed.
2. Karwowski 2021 (PMC8162535): 30 studies, 117 effects, N=21,748, r=.16 [.12,.19], science .19, arts .09, everyday .06, Egger p=.37, corrected about .21. Confirmed. Note: the forest plot shows aggregate .18 but the multilevel estimate is .16.
3. Chrysikou 2021 (Crossref abstract): 246 participants, 4 experiments, 12 montages, 1.5 mA, 20 min; only cathodal left ventrolateral PFC raised fluency; no originality effect. Confirmed.
4. Wenger and Kenett (PMC13010328): AUT .711 vs .696, FF .603 vs .637, DAT .801 vs .753, effect sizes .1/.52/.77; variability .459 baseline vs human .699; "very creative" .754. Confirmed.
5. Doshi and Hauser 2024: N=293 writers; novelty +5.4% (b=.207, p=.021) and +8.1% (b=.311, p<.001); low-DAT writers +6.3% and +10.7% novelty, usefulness +5.5% and +11.5%. Confirmed.
6. Chen and Ding 2023 (arXiv PDF): GPT-4 DAT 89.1, above 96.1% of humans; GPT-3.5 80.8. Confirmed.
7. Sun 2024 (arXiv PDF): 467 humans, five LLMs at 46th percentile, Claude and GPT-4 52nd, GPT-3.5 37th; divergent 55th, problem solving 59th, writing 25th; 10 responses equal 8 to 10 humans. Confirmed.
8. Haase 2025 (arXiv abstract): 14 LLMs, 0.28% of responses in human top 10%, no gain over 18 to 24 months. Confirmed.
9. Not re-opened (PMC bot-check blocked): Jauk 2013 numbers, Weiss 2020 numbers, Pena 2022. They stay as recorded; marked as taken from earlier reading.

## Corrections and inconsistencies
- a03 lists "Authors not verified"; it is Karwowski et al. 2021, the same paper as b09. a01 and b01 are also the same paper (Gerwig). These count as ONE source each in the claims.
- Sun 2024 gives GPT-3.5 as 37th percentile in the Results but 38th in the Discussion. The error is internal to the paper.
- a02 says Kim's overall r about .17 vs a04's note; a01 text says Kim .235/.201 below/above 120 as subgroup values. Gerwig quotes .174 overall. Consistent.
- a28 and b28 are syntheses, not primary sources; they are not counted as independent evidence.
- b22 and a22/c17 (Nath 2024) are different papers; a22 had no author; it is Nath, Dayan, Stevenson. Counted once.
- a23 gives two different r values (.55 and .52) for different pooling; do not quote one without the other.
- a15 and a16 give author names "from memory"; treat as unverified.

## Contradictions between sources
- IQ threshold: Jauk 2013 (breakpoints 86, 104, 119.6 n.s.), Chiang 2026 (about 102), Chinese Raven study (109 and 117) vs Weiss 2020 and Kim 2005 (no break). Method dependence, not a clean refutation. Status: contested.
- tDCS meta-analyses disagree on divergent thinking (Chen 2026 no, 2025 preprint yes, Chan 2025 only left lateral frontal anodal).
- Chrysikou 2017 hypofrontal story (cathodal left PFC helps) vs Chrysikou 2021b (anodal left PFC raised appropriateness, lowered novelty): same lab, opposite signs depending on task.
- LLM vs human: Hubert 2024 g=2.61 (AUT originality) vs Koivisto 2023 g=0.70 with fluency matching, vs Wenger effect .1. Effect size depends on fluency control and scoring.
- Latent-variable IQ-creativity r about .40 to .51 vs raw meta-analytic .17 to .25.

## Weak spots
- tDCS primary studies are tiny (7 to 22 per cell), many unreplicated; the only large multi-montage test (N=246) found one effect, on fluency only.
- Three tDCS meta-analyses (b11, b12, b13) and the persona and steering preprints (b17, b25, b26) were seen only in snippets.
- LLM creativity measures use embedding or LLM-judge scoring (Ocsai, GPT-4); validity for real value is untested.
- Human individual-difference results (IQ, openness) have no direct agent counterpart; the transfer is by analogy only. The best agent-relevant findings are in the LLM sections (homogeneity, sampling, generate-vs-select).
- Many LLM studies use different model generations; Haase shows no progress over time, so older results may or may not transfer.

## GAPS
1. Does a scaffold that separates idea generation from idea selection (as tDCS findings suggest) raise unique high-originality ideas per token versus single-pass prompting at equal tokens?
2. Which creativity metric (fluency, originality, human-top-decile share) best predicts real usefulness of agent ideas, and how much do scaffold rankings flip with the scoring rule (Gerwig: .20 vs .31 vs .37)?
3. Does a memory of earlier ideas, or conditioning on diverse anchors, close the LLM homogeneity gap better than "be more creative" prompts (which moved diversity only .459 to .55 vs humans .70)?
4. Is there a ceiling or break in how much a scaffold helps as base model ability rises (the threshold question applied to models)?
5. Do persona or openness prompts ever help on non-AUT tasks (science ideation, RAT), given openness did not track creativity in LLMs (tau .03)?
6. Are the 2025 and 2026 tDCS meta-analyses reproducible; what are their actual pooled effect sizes and heterogeneity (only snippets seen)?
7. Doshi and Hauser found low-creativity writers gain most from AI ideas; does a weak agent gain most from self-generated prior ideas, and does diversity fall?
8. How well do LLM-judge originality scores track blind expert ratings of agent ideas (scoring validity)?
9. Does temperature interact with scaffolds (higher temperature inside a select-and-critique loop) at equal tokens, where Sun and Peeperkorn tested temperature alone?
10. Do the representation-steering results (CreativityNeuro, openness features) have a prompt-only equivalent, and what do they cost in rule-following?

## Gap search results
Evidence in evidence_d.jsonl (d01 to d15). WebSearch budget was exhausted and the arXiv, OpenAlex and Semantic Scholar APIs rate-limited, so sources were reached by direct arXiv PDF, Europe PMC and Crossref. Claims K21 to K27 added; K09 reworded.

1. Generate vs select at equal tokens: stays OPEN. No equal-token test found. Related: Si 2024 (d01, d02) shows single-prompt generation plateaus at about 200 unique ideas of 4000, and a human re-rank beat the LLM ranker (5.81 vs 5.64 novelty). Nova (d05) claims 3.4x unique ideas, judged by LLM only.
2. Metric vs usefulness: PARTLY CLOSED. Si 2025 (d04) shows rated novelty/excitement does not predict executed quality (AI ideas dropped 1.05 to 1.98 points, human about 0 to 0.63; ranking flipped, n.s., N=43). Ranking flips by scoring rule remain untested for fluency vs originality vs top-decile in agents.
3. Memory or anchors vs "be creative": CLOSED for writing and short answers. In-context regeneration matched 8 human authors; system prompt marginal (d06). Verbalized Sampling 1.6 to 2.1x diversity (d07). Not tested on research-ideation outcomes.
4. Ceiling with model ability: OPEN and contested. Verbalized Sampling gain grows with model size 1.5 to 2x (d07); NoveltyBench baseline diversity falls with size (d06).
5. Persona or openness on non-AUT tasks: PARTLY CLOSED (negative). Only generic "be unique" system prompts were measured and they were marginal (d06); no direct persona/openness test on science ideation or RAT found.
6. 2025 and 2026 tDCS meta-analyses: PARTLY CLOSED. Chan 2025 abstract opened: 145 studies, N=8,399, only left lateral frontal anodal promotes creativity (p<.01) (d09, d10). Correction: the bioRxiv preprint is Chan, not Chen, and its abstract does not claim both divergent and convergent gains. Chen preprint (34 studies, 97 effects, N=1,574) reported both; the 2026 journal abstract could not be opened (d11). No pooled g or I2 seen: still open.
7. Weak agent gains most from own prior ideas: OPEN. Only the human-side analogue (Padmakumar, d13) found; alignment tuning drives the homogeneity.
8. LLM-judge vs expert validity: CLOSED (negative). Best LLM evaluator 53.3% vs expert agreement 56.1%, GPT-4o pairwise 45.0% (d03); Hivemind shows judge calibration drops on near-equal answers (d08).
9. Temperature x scaffold at equal tokens: OPEN. Peeperkorn tested temperature alone (d12); Verbalized Sampling is orthogonal to top-p and min-p (d07) but no select-and-critique loop was crossed with temperature.
10. Steering vs prompt-only equivalent and rule-following cost: OPEN. b26 turned out to be a Big Five steering paper (arXiv 2601.02978, d15) with no creativity or rule-following cost reported.

Corrections to earlier files: b12 attribution (Chan not Chen) and the "both divergent and convergent" statement; b26 description (Big Five SAE steering, not a creativity-targeted feature). Padmakumar (d13) and Mohammadi (d14) were read at abstract level only.
