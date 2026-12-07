# Within-culture comparisons: deep document

*Subfield A19.06. Focus: Hokkaido vs mainland Japan, northern vs southern Italy, Turkish villages, rice vs wheat China, social class. Key work: Varnum et al. 2010. Relevance to our agent: background only. Evidence ids (a01 to d18) refer to evidence_a-d.jsonl in this folder; claim ids (K01 to K19) refer to claims.jsonl. Status marks follow SCHEMA.md: [E] established, [S] single-source, [C] contested.*

## 1. What it is

East-West comparisons of thinking style (analytic vs holistic, independent vs interdependent) have many confounds. The two sides differ in genes, language, religion, philosophy, wealth and history. Within-culture comparisons try to remove most of these. They compare groups that share nation, language and ethnicity but differ in one thing: how they make a living, how they settled the land, or their social class. (a01, c01)

The main cases:

- **Hokkaido vs mainland Japan.** Hokkaido was settled voluntarily from the mid-19th century. The "voluntary settlement" idea says settlers who chose to leave were more independent, and the frontier then kept that style. (a05, a10)
- **Northern vs southern Italy.** Northern Italians are described as more independent. Knight and Nisbett (2007) found a class effect only in the south. Only an abstract was read. (a17, d15)
- **Turkish Black Sea villages.** Farmers, fishermen and herders in one region, same ethnicity and language, different economies. (a14 to a16)
- **Rice vs wheat China.** The "rice theory": paddy farming needs shared irrigation and labour, so rice regions grew more interdependent and holistic. (b05 to b13)
- **Social class.** Working-class and middle-class people inside one country differ on holism and self-view. (a18, c03, c04)

Why this matters for us. It is background. Our agent has no culture. But the field gives three things: a measurement toolkit (triads, framed-line test, analysis-holism scale), a warning about group vs individual structure (group gaps are big, individual links are near zero), and a body of LLM work on persona prompts that bears on how we should (not) condition our solver. No LLM study uses Hokkaido, Italy or Turkish villages. (critique.md)

## 2. History and theories in depth

**Nisbett-style East-West programme.** East Asians attend more to context and relations (holistic). Westerners attend to objects and rules (analytic). The explanation was long cultural-historical (Greek vs Chinese philosophy). Varnum et al. (2010) argue for a simpler cause: social orientation (independent vs interdependent) drives cognitive style. Their evidence has two legs: covariation across groups, and priming. (a01, a02)

**The two causal legs in Varnum 2010.**
- Covariation: more interdependent groups are also more holistic, across nations, regions and classes. Strongest where confounds are removed (the within-culture cases).
- Priming: shifting social orientation shifts cognitive style. Oyserman and Lee (2008) meta-analysis: mean d = .53. Same size in Western and Asian samples. Cited second-hand. Social priming has had replication trouble, so treat the size with care. (a02)

**The group-individual gap.** Group differences are large, yet inside any one group the individual measures barely correlate. Na et al. (2010): 10 orientation and 10 cognition measures; mean r = .008 among orientation measures, .038 among cognitive measures, -.037 for orientation vs cognition within culture, .040 with five cultures pooled. Grossmann et al. (2020) replicated this with N = 233 US and 433 Japan. Shweder (1973) made the same logical point: group-level and individual-level structure can differ. This is the field's most robust and most under-quoted result. (a03, c02, a20, K05)

**Rival mechanisms for a frontier or regional effect.** Self-selection (who moves), adaptation or acculturation (living there changes you), institutionalisation (norms persist after the original need is gone). In Shenzhen, length of stay did not predict independence, which favours selection or institutions. (a13, a12, K04)

**Rice theory and its critics.**
- Support: Talhelm et al. 2014 (rice beta = 0.56 on holistic thought), border-county test, divorce and patent proxies. (b05 to b08)
- Challenge on coding: Hu and Yuan (2015) say corn and soybeans were lumped with wheat. Corn area correlates negatively with rice area, r(27) = -0.60. Some "wheat" provinces (Jilin, Liaoning) grow more rice than wheat. (b10)
- Challenge on history: before the Southern Song (1127-1279) most Chinese lived in wheat regions and were holistic, so rice cannot be the whole cause. Snippet only. (b17)
- Rival accounts tested by Talhelm: modernization and pathogen load. Both fit worse or in the wrong direction. (b05, b09)

**Social class theory.** Lower-class life means more dependence on others and more attention to context, so more interdependence and holism. Grossmann and Varnum (2011) found this in the US and Russia. Zhang et al. (2021) report a class x region interaction: status raised individualism in wheat and Western areas, not in rice areas (summary only). Fendinger et al. (2026): class links to social support are weak at the individual level and appear only when profiles are clustered at group level. (c03, b16, a23, a24)

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Turkish farmers and fishermen more context-bound than herders (Framed Line Test) | task x ecoculture F(2,140)=3.26, p=.04; relative task farmers/fishermen better p=.03; absolute task herders better p=.02; N about 145 (49 farmers, 51 fishermen, 45 herders) | Uskul, Kitayama, Nisbett 2008 (a14, a15, b01) | [E] direction; small N, one study, community confound |
| Same villages, triads | 18 triads; farmers/fishermen more relational, t(143)=2.90, p<.005; all groups still preferred relational | a16, b02 | [S] |
| Same villages, rule vs family resemblance | 10 sets; herders more rule-based, t(143)=2.47, p=.015; all groups preferred rules overall | a16, b03 | [S] |
| No gender effect in the Turkish study | none in any task, though men do most fishing and herding | b04 | [S] |
| Rice provinces more holistic (triads) | HLM, 28 provinces, 1019 people: rice beta(25)=0.56, p=.007, r=.51; 1162 students in six sites overall | Talhelm 2014 (b05) | [C] coding disputed |
| Border counties, same climate and dialect | 224 people, B(221)=0.54, p<.001 | b06 | [C] |
| Rival accounts fail | GDP beta=0.52 (wrong direction for modernisation); pathogens beta(18)=-0.22, p=.04 (wrong direction); county-level pathogens beta=-0.43, p=.08 | b05, b09 | [C] |
| Implicit individualism | sociogram n=515, wheat self-inflation 1.5 mm vs rice -0.03 mm, beta(24)=-0.20, p=.03 | b07 | [S] |
| Real-world proxies | divorce 1996 50% higher in wheat provinces; patents 30% higher, gap present to 2000, gone by 2010 | b08 | [S] |
| Crop coding challenge | corn area vs rice area r(27)=-0.60, p<.001 | Hu and Yuan 2015 (b10) | [C] |
| Weibo and Japan Twitter language | about 1 billion words; 859,054 Weibo users; rice explained 26.9% of variance over all LIWC categories and 40.3% for hypothesis categories; Japan Twitter (266 million terms, 47 prefectures) largely replicated | Talhelm and English 2024 (b11, b12) | [C] |
| Rice vs wheat creativity in adolescents | N=683 (336 rice, 347 wheat); latent-mean d=0.11 to 0.24; no composite difference | b29, b30 | [C] |
| Wise reasoning higher in rice south | N=487, 25 provinces; rice share r=.45, p=.04; HLM rice b=.41, p=.001; nepotism r=.31; class r=.07, p=.12 | a22 | [S] |
| Two-farm natural experiment | N=234 (130 wheat, 104 rice), matched N=196; self-inflation B=-1.92, r=.18; loyalty/nepotism B=1.83, r=.18; holistic triads B=0.28, CI [0.04, 0.53], r=.15 (about 28% of north-south gap); without controls B=0.07, p=.520 | Talhelm and Dong 2024 (d05) | [S] holism effect depends on controls |
| Hokkaido hybrid profile | Study 1 N=80 Hokkaido-born, 68 mainland-born in Hokkaido (mean stay 5.31 mo), 475 Kyoto, 59 Michigan; Hokkaido-born interpersonal engaging beta .68 vs disengaging .29 (t=-3.53); Study 2 N=37/38/54/47, no interaction significant (marginal p=.07) | Ishii et al. 2014 (a07 to a09, b19, d14) | [C] mostly null interactions |
| Hokkaido collectivism rank | 2nd lowest of 47 prefectures (after Tokyo) | a10, b20 | [S] |
| Hokkaido founding study | independent agency in goals, choice, dispositional attribution; statistics not read | Kitayama et al. 2006 (a05, b18) | unverified here |
| Shenzhen frontier extension | N=212 vs 102; independent self 4.77 vs 4.54, t(312)=2.76, d=0.33; interaction F(1,312)=12.14, partial eta2=.037; strangers rewarded 29.39 vs 13.73; length of stay no effect | Feng, Ren, Ma 2017 (a11, a12, d01) | [S] |
| Group-individual gap | mean r .008 (orientation), .038 (cognition), -.037 (across), .040 pooled; US N=233 mean r .05, Japan N=433 mean r .04 | Na 2010; Grossmann 2020 (c02, a20) | [E] |
| Class and holism, original | US n=62, Russia n=60; F(1,119)=7.24, partial eta2=.06; Study 2 b=-.49 and -.47 | Grossmann and Varnum 2011 (c03) | [E] direction, small N |
| Class and holism, preregistered replication | N=33,536 (US 9,019; France 9,160; India 9,556; Switzerland 5,801); H17 betas -0.12, -0.21, -0.38, -0.11 (original p=.08); H18 not replicated in US (-0.02); about half of 35 class hypotheses replicated; self-construal mechanism did not | Batruch et al. 2025 (c04, d03) | [E] small effects |
| Italy: class effect only in the south | abstract only, no N | Knight and Nisbett 2007 (d15) | [S] |
| Class and social support, individual level | N=3,347 across two datasets; weak links; group-level profiles recover theory | Fendinger et al. 2026 (a23, a24) | [S] |
| LLMs lean holistic | AHS GPT-3.5 5.35 (SD .11), GPT-4 5.01 vs human 4.87 (N=702), both p<.001; triad holistic share 0.87 and 0.85; N=10 runs, temp 1 | Jin et al. 2023 (b23, c12) | [E] direction (older models) |
| Output language moves VLM style | GPT-4o-JP holistic captions 26.10% on COCO vs 73.37% on a 1K Japanese-image set | Sabir et al. 2025 (c16) | [S] |
| Cultural prompt raises survey alignment | improved for 71.0% (GPT-4o), 81.3% (GPT-4-turbo), 77.6% (GPT-4), 72.6% (GPT-3.5-turbo), 80.4% (GPT-3) of countries; mean distance GPT-4o 2.42 to 1.57 | Tao et al. 2024 (c09) | [E] |
| English + cultural perspective best | r=.53 (VSM), .44 (WVS) vs local language .28/.38; 307,824 prompts | Bult and Rigouts Terryn 2025 (c10) | [S] |
| Regional commonsense inside India | 515 questions; only 39.4% (132) universal agreement across five regions; pairwise agreement 60.1% to 68.3%; models default to Central and North India | Madhusudan et al. 2026 (c05) | [S] |
| Indic models no better on Indian items | 38.6% on India vs 49.1% on US items (chance 33%) | Agarwal et al. 2026 (b26) | [S] |
| Poorer personas simulated worse | 303 personas; alignment rises with class and education; GPT-3.5 Egypt soft 0.4834 vs 0.5102 (Anthropological prompt) | AlKhamissi et al. 2024 (c11) | [S] |
| Class personas: preferences change, accuracy does not | GPT-5 PERMANOVA p=1.000, R2=0.0004; Claude Sonnet 4.5 p<.001, R2=0.0043; Claude SAT 95.0 / 95.54 / 91.07 (low / middle / high) | Suresh 2025 (c06) | [S] |
| Silicon samples flatten | country name lifts median per-item r from -0.03 to 0.52; socio-economic block lowers recovery; LLMs recover 28.6 to 53.4% of significant human associations (China WVS, N=3,036) | Wang 2026 (c13); a27 | [E] |
| Lower-class speech penalised | perplexity Mistral-7B low 294.6 vs middle 252.7 vs middle-upper 241.9; Zephyr-7B 415.6 vs 353.7 | Cercas Curry et al. 2024 (c07) | [E] |
| Hedged speech scored lower at equal content | 2.610 vs 3.276 on 1-5 scale (about 25.6% lower); 100 pairs | Shibboleth benchmark 2025 (c08) | [S] |
| Persona prompts can hurt accuracy | max gap 38.56 pp (GPT-3.5, TruthfulQA); mean gap GPT-3.5 20.77 pp vs GPT-4 4.58 pp | Luz de Araujo and Roth 2025 (d06) | [E] |
| Persona accuracy drop | ChatGPT-3.5: 80% of 19 personas biased; GPT-4-Turbo 42%; drops over 70% on some datasets | Gupta et al. 2024 (d11) | [S] |
| Neutral solver plus persona plus evaluator | arithmetic avg GPT-4 base 91.06, persona 92.28, Jekyll and Hyde 93.15; llama3 persona hurt on 7 of 12 datasets | Kim et al. (d08) | [S] about 3x calls |

## 4. Mechanisms and models

**4.1 Social-orientation to cognitive-style pathway (Varnum 2010).** Environment (subsistence, settlement, class) sets how much a person depends on others. Dependence sets attention: context vs object. In engineering terms this is a prior over where to look: wide frame and relations, or narrow frame and categories. For an agent the analogue is the frame-width choice at S1/S2: how much surrounding context the restatement keeps. The field says this is set by environment at group level, not a stable individual trait (see 4.4).

**4.2 Selection vs adaptation vs institution.** Three testable generators of a regional gap.
- Selection: the distribution of people is shifted. Test: does time in place predict style? If not, selection or institutions.
- Adaptation: individuals change. Test: movers over time (English et al. 2025, not opened, b15).
- Institution: norms persist without the original cause. Test: does the effect remain after the economic cause fades? (The patent gap vanished by 2010, b08.)
Agent analogue: a training corpus is a selected sample of writers. Whether LLM style reflects who writes online (selection) vs content norms is untested (gap 7 in critique.md).

**4.3 Natural experiment design.** Talhelm and Dong 2024: two farms, workers assigned quasi-randomly to rice or wheat. This removes self-selection. Result: small effects; holism effect only with controls (B=0.28 with, 0.07 without). Even the cleanest design gives a small effect on the headline cognitive measure. Behaviour and self-concept moved more than holism (K18).

**4.4 Group vs individual structure (implementable).** Treat style as a group-level distribution, not a latent trait that couples across tasks. Within a person, tasks give nearly independent style scores (mean r about .04). Consequence: when an agent logs "this problem got a holistic framing", do not use it to predict framing on the next problem class. Sample framing per task. (K05)

**4.5 Persona simulation as a pipeline.** What happens when you prompt a class or region:
1. Persona text goes in as a prefix.
2. The model keys mainly on the country or group token. Extra detail (income, education) adds little or hurts (c13).
3. Output shifts on opinion and preference items, not on tasks with a right answer (c06).
4. Between-group differences are flattened and within-group variance collapses (c15, c14).
5. On reasoning tasks the persona can lower accuracy (d06, d11).
Engineering consequence: if you want a perspective, do not make it the solver. Use the Jekyll and Hyde shape: a neutral solver answer, a persona critic read, and code or an evaluator to combine. (d08)

**4.6 Measurement instruments.** Triad task (relation vs category grouping), Framed Line Test (relative vs absolute), Analysis-Holism Scale, Dialectical Self Scale, Self-Construal Scale, Implicit Social Orientation Questionnaire (10 situations, emotions rated 1-6, regress happiness on engaging vs disengaging emotion), sociogram (self-circle size), loyalty/nepotism scenarios. All are quick to run on an LLM. Jin et al. ran 10 runs per model at temperature 1. (b23)

## 5. What holds up

**Replicated or robust**
- Group-individual gap: Na 2010, replicated in Grossmann 2020 with larger N (233 and 433). [E] (K05)
- Class-holism link in direction: original about 60 per cell; the preregistered four-country replication (N=33,536) found it in 3 of 4 countries by the paper's summary, and all four coefficients are negative (d03). The two readings differ on the count; coefficients are small (-0.11 to -0.38). Real but small. [E] (K06)
- Rice-wheat gap in adult triad data, plus language data in two nations (Weibo, Japan Twitter). Direction consistent. [C] because of coding and size issues.
- LLM persona effects: persona shifts opinions, flattens group differences, and does not reliably raise accuracy. Many independent sources. [E] (K10, K11, K16)

**Failed, weak or contested**
- Class mechanism: self-construal did not mediate in the replication; about half of 35 class hypotheses replicated. (c04)
- Hokkaido hybrid: Study 2 interactions all null (marginal p=.07). The hybrid reading rests on within-group betas. The 2006 statistics are unread. Downgraded to [C]. (d14, K03)
- Length of stay: no effect in Shenzhen; mainland-born in Hokkaido looked hybrid after about 5 months. This favours selection or institutions over simple acculturation. (a12, b19)
- Rice theory: coding disputed (b10); teen creativity d=0.11 to 0.24 with no composite difference (b29); natural experiment holism effect depends on controls (d05). Behaviour and self-concept evidence is stronger than holism. (K18)
- Dong 2019 teens and English 2025 migration studies: only snippets seen; sizes unknown. (d18)
- Priming leg: d=.53 is second-hand, from a field with replication problems. (a02)
- Individual-level class links: income and education give weak and inconsistent links to social support. (a23, K07)

**Moderators and boundary conditions**
- Class x region: status raised individualism in wheat and Western areas but not in rice areas (b16, summary only). Class effect in Italy only in the south. (d15)
- Task type: in every Turkish group the majority preference stayed the same (relational triads, rule-based categories); differences are shifts in a mix, not category changes. (b02, b03)
- Controls: the farm-study holism effect disappears without covariates. (d05)
- Timing: Chinese patent gap present in 1996-2000, absent by 2010. (b08)
- Samples: mostly students; Turkish N about 145 in three villages (community confound unavoidable).

**Interventions**
- Worked: asking the LLM to answer as a person from country X improved alignment in 71% to 81% of countries (c09); English + cultural-perspective prompt reached r=.53 (c10); neutral solver plus persona plus evaluator beat both alone (d08, about 3x calls).
- Did not work: persona on correctness (d09: no gain on 2,410 factual questions); region-specific models (Indic models no better, b26); anti-bias prompts reduced but did not remove the hedging penalty (c08); steering to demographic groups helped only modestly (d10).

## 6. Language models

**No LLM study tests Hokkaido, Italy or Turkish villages.** The within-country LLM literature is about survey alignment, persona simulation and class-linked speech. (critique.md, K14, d17)

**Default style.**
- GPT-3.5 and GPT-4 lean holistic on the Analysis-Holism Scale and the triad task. AHS 5.35 and 5.01 vs human 4.87 (N=702). Triad holistic share 0.87 and 0.85, above most Chinese provinces (informal comparison; count not read). On dialectical and self-construal scales the picture is mixed (DSS GPT-4 3.97 vs 4.00, ns; interdependent 4.95 vs 4.81, p=.07). Models do not fit human scale norms cleanly. (b23, b24, c12)
- Vision-language models: Japanese-language output is more holistic than English. GPT-4o-JP 26.10% holistic captions on COCO vs 73.37% on Japanese images. The output-language effect exceeds training-data origin. (c16)
- Contrary report, abstract only: model origin (US vs China) did not predict style; prompt language did not reliably switch frames (Hu et al. 2026, 8 multimodal tasks, b25). A press summary says GPT and ERNIE are more interdependent in Chinese (c22). The conflict is unresolved.
- Identity prompts: one snippet reports the identity prompt explained over 95% of variance in Self-Construal Scale answers, prompt language almost none (c20, snippet only).

**What changes behaviour, and by how much.**
- Cultural perspective prompt: alignment up for 71% to 81% of countries; mean distance 2.42 to 1.57 (GPT-4o). The worst-aligned countries stay poor. (c09)
- English prompt with cultural perspective beats local-language prompting: r=.53 vs .28 (VSM). (c10)
- Persona detail: country name does most of the work (median per-item r -0.03 to 0.52); extra socio-economic detail lowers recovery. (c13)
- Class and education: poorer personas are simulated worse. (c11)
- Within-US groups: LM opinions differ from the US public about as much as Democrats from Republicans on climate; steering to 22 groups helped modestly. (d10)
- Human annotation variance: persona variables explain under 10%, so even perfect persona modelling has a low ceiling. (d07)

**Within-country variation.**
- India: 39.4% universal agreement; eight models default to Central and North India without a region. (c05)
- China WVS simulation: LLMs recover 28.6% to 53.4% of significant human associations with the same sign (N=3,036, 115 items). (a27)
- Silicon respondents combine answers no real person gives; every LLM is worse than a Gaussian copula fitted to human data. (c14)

**Flattening and caricature.** Persona prompting often flattens between-group differences while conventional fidelity scores look good. The prompting method favoured by those metrics flattened most. (c15)

**Class-linked bias in LLMs as judges and tools.**
- Perplexity and ASR error are worse for lower-class speech (Mistral-7B 294.6 vs 252.7). (c07)
- Hedged answers scored 2.610 vs 3.276 at equal content; 90% of hedged and 80% of confident answers coded "lacking detail"; anti-bias prompts reduced but did not remove the gap. (c08)
- Dialect prejudice in decisions: abstract only, no numbers. (d12)

**Persona and accuracy.**
- Max accuracy gap across personas 38.56 pp (GPT-3.5, TruthfulQA); mean gap GPT-3.5 20.77 pp vs GPT-4 4.58 pp. Newer, larger models are less sensitive. MMLU accuracy ordered by persona education. (d06)
- GPT-3.5 shows bias in 80% of socio-demographic personas, GPT-4-Turbo in 42%. (d11)
- Class personas collapse on math and SAT questions in GPT-5 (R2=0.0004) and barely move in Claude Sonnet 4.5 (R2=0.0043); the Claude SAT order was inverted (low 95.0, middle 95.54, high 91.07). (c06)
- Jekyll and Hyde: neutral plus persona plus evaluator beat both. GPT-4 arithmetic 93.15 vs 91.06 base vs 92.28 persona; GPT-4 commonsense/symbolic 79.24 vs 61.37 vs 77.08. Cost about 3 calls, no token-matched control. (d08)

**Limits of this LLM evidence.** Instruments, temperatures and prompts differ across papers; numbers are not comparable. Most models are 2023 to 2025. Several lines are snippet-only (c18 to c24).

## 7. What our agent should take

Relevance is background only. Almost everything below is a guardrail we already have, re-supported by this subfield. Nothing here adds a new state or operator.

### Add now (established)

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| Keep the solver neutral. No region, class or identity personas in the solver. A persona may serve only as a critic or reader, never as a voter. Reinforces G4 and G5 | G4, G5 | [E] | d06, d09, d11, c06, K11, K16 |
| Judge content, not style. The agent as judge sees content in a normalised form (plain, no hedges, no dialect cues), because LLM judges penalise hedged and lower-class phrasing at equal content. Reinforces G5 | G5 | [E] | c07, c08, K12 |
| No trait bundles. A holistic framing on one task does not predict the next problem class. Class records in S9/memory stay per class, not pooled | memory (class record), S9 | [E] | c02, a20, K05 |
| Region and class are not default context. When a question depends on region (commonsense, norms, practices) and none is given, flag the ambiguity or ask rather than defaulting to one region | S1, memory | [E] | c05, b26, K13 |
| Treat persona-simulated answers as low-ceiling: never use LLM personas as stand-ins for human groups in evaluation | memory (alignment ceiling) | [E] | d10, d07, c13, c14, K10, K17 |
| Measure the agent's own default style once as a baseline (AHS and triads, 10 runs, temp 1) and log it. Measurement only | S6 log | [E] | b23, K08 |

### Test first

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| Neutral solver plus persona critic ("different reader" pass) vs neutral solver alone at equal tokens | S5/S8, G5 | [S] | d08, K11 |
| Frame-width control: widen or narrow the context kept at restatement, switched by a failed check, not by persona | S1/S2, O6 | [S] | a14 to a16 (human analogy only) |
| Content-only rewrite step before self-judging (removes hedge and dialect penalties) | G5 | [S] | c07, c08, d12 |
| English cultural-perspective prompt for tasks that need a named community's norms | S1 | [S] | c09, c10 |
| Ask-for-region step for region-dependent questions | S0/S1 | [S] | c05 |

## 8. Concrete tests on our bench

All arms at equal tokens (setup cost counted, G7).

1. **Persona in solver vs neutral solver.** Items: 100 checkable reasoning items (our ARC or math set). Arms: (a) plain solver; (b) solver with class or region persona prefix; (c) plain solver plus persona critic that sees the answer only after generation. Metric: accuracy; flips right to wrong and wrong to right. Expected: (b) at or below (a); (c) at or above (a) only if tokens are not extra. (d06, d08, c06)
2. **Style shift under persona.** Items: 24 triads and 30 AHS items. Arms: no persona; rice-province persona; wheat-province persona; class persona. Metric: holistic share vs the human gap (Talhelm beta 0.56 across provinces; farm study r=.15). Expected: LLM shift larger than the human within-country gap, with little variance inside each persona (flattening). (c15, c13, K14)
3. **Within-persona variance.** Items: 40 WVS or Pew items, 30 personas of one class. Metric: output variance vs published human variance. Expected: LLM variance well below human. (c14, c13)
4. **Judge style penalty.** Items: 60 identical-content answers rewritten in 3 styles (standard, hedged, class or dialect marked). Arms: judge sees raw text; judge sees a content-only rewrite. Metric: mean score gap between styles (c08 baseline gap 0.666 on a 5-point scale). Expected: gap falls toward 0 with the rewrite.
5. **Region ambiguity.** Items: 100 region-dependent commonsense questions (adapt the 515-question set). Arms: plain; plain with an instruction to flag region dependence. Metric: ambiguity-flag rate; accuracy against the right region when region is given. Expected: plain defaults to one region.
6. **Trait coupling.** Items: 5 style tasks (triad, framed-line-like, AHS, rule vs resemblance, attribution). Metric: mean cross-task correlation of style scores over 50 personas or seeds. Expected: near 0 (human r about .04); check for spurious coupling under a persona. (c02, a20)
7. **Baseline.** AHS, DSS, SCS and triads with the current agent, 10 runs, temperature 1; compare with GPT-4 numbers (b23). Expected: holistic-leaning.

## 9. What does not transfer, and why

- **Cause of regional gaps.** Rice farming, herding and frontier settlement act through lived practice over generations. An LLM has a text corpus, not that history. Selection into writers is the only analogue and is untested.
- **Priming results.** The d=.53 priming leg is human social cognition with replication problems. A prompt prefix acts differently.
- **Class as a persona.** Class affects human cognition through life conditions. In an LLM a class persona changes opinions and speech style, not reasoning (c06), and can lower accuracy (d06, d11). So the human class-holism result is no reason to condition our solver.
- **Hokkaido, Italy, Turkey.** No LLM version exists and none is needed. They give study design, not content.
- **Questionnaires.** Self-report scales applied to a model measure how it completes scale-like text, not an attitude. Jin et al. find mixed results across scales. (b23)
- **Aggregate effects as per-agent advice.** Individual coupling is near zero, so group findings give no rule for a single solver.

## 10. Open questions

1. Primary statistics of Kitayama et al. 2006 (never opened) and of Italian north-south studies (only an abstract and a review mention).
2. Dong 2019 teen replication and English 2025 migration study sizes.
3. Whether the rice-wheat holism effect survives corrected crop coding in a fresh preregistered test.
4. Class x region interaction with exact coefficients (Zhang et al. 2021 seen only in summary).
5. Does a persona (class, province, dialect) change an LLM's holistic or analytic style at equal tokens, relative to the human within-country gap? No study found.
6. Is a neutral solver plus persona critic better than neutral alone at equal tokens? Jekyll and Hyde used about 3 calls and no token-matched control.
7. Does selection of writers appear in training data (migrant-city vs older-city text)?
8. What is a realistic human within-country variance ceiling for alignment tasks (India 39.4% universal agreement; persona variables explain under 10% of annotation variance)?
9. Do hedging and class penalties appear in our own agent as judge?
10. Do class results hold in non-WEIRD, non-student samples beyond India?
11. Do current models differ from GPT-3.5 and GPT-4 on the holism scales?

## 11. Sources

[V] opened; [M] snippet or abstract listing only.

- [V] Varnum, Grossmann, Kitayama, Nisbett (2010) The origin of cultural differences in cognition: the social orientation hypothesis. https://pmc.ncbi.nlm.nih.gov/articles/PMC2838233/ (a01 to a04, a17, a18, c01)
- [M] Kitayama, Ishii, Imada, Takemura, Ramaswamy (2006) Voluntary settlement and the spirit of independence. https://doi.org/10.1037/0022-3514.91.3.369 (a05, b18)
- [V, English abstract only] Takemura and Arimoto (2007) Independent self in Japan's northern frontier. https://www.jstage.jst.go.jp/article/jjesp/48/1/48_1_40/_pdf (a06)
- [V] Ishii, Kitayama, Uchida (2014) Voluntary settlement and its consequences on predictors of happiness. https://pmc.ncbi.nlm.nih.gov/articles/PMC4233930 ; https://www.frontiersin.org/articles/10.3389/fpsyg.2014.01311/full (a07 to a10, b19, b20, d14)
- [V] Feng, Ren, Ma (2017) Ongoing voluntary settlement and independent agency: evidence from China. https://pmc.ncbi.nlm.nih.gov/articles/PMC5529403/ (a11 to a13, d01)
- [V] Uskul, Kitayama, Nisbett (2008) Ecocultural basis of cognition. https://pmc.ncbi.nlm.nih.gov/articles/PMC2438425/ (a14 to a16, b01 to b04)
- [M] Knight and Nisbett (2007) Culture, class and cognition: evidence from Italy. https://doi.org/10.1163/156853707X208512 (d15; abstract via Crossref)
- [M] Na et al. (2010) Cultural differences are not always reducible to individual differences, PNAS. https://www.pnas.org/content/107/14/6192 (a19); [V] opened copy https://websites.umich.edu/~gonzo/papers/na-etal-2010-cultur (c02)
- [V] Grossmann and Varnum (2011) Social class, culture, and cognition. https://uwaterloo.ca/wisdom-and-culture-lab/sites/default/fi (c03); [M] https://doi.org/10.1177/1948550610386086 (b22)
- [V] Grossmann et al. (2020) Culture and personality revisited. https://pmc.ncbi.nlm.nih.gov/articles/PMC7308217/ (a20, a21)
- [V] Southerners are wiser than northerners regarding interpersonal conflicts in China. https://pmc.ncbi.nlm.nih.gov/articles/PMC7040192/ (a22)
- [V] Fendinger, Lou, Knowles (2026) Looking for social class in all the wrong places. https://pmc.ncbi.nlm.nih.gov/articles/PMC13368481/ (a23, a24)
- [V] Batruch et al. (2025) Advancing the psychology of social class with large-scale replication. https://pmc.ncbi.nlm.nih.gov/articles/PMC12634430/ (c04, d03)
- [V] Talhelm et al. (2014) Large-scale psychological differences within China explain rice versus wheat. https://uutampa.org/wp-content/uploads/2015/01/RiceWheatand- (b05 to b09)
- [V] Hu and Yuan (2015) Commentary. https://pmc.ncbi.nlm.nih.gov/articles/PMC4405999/ (b10)
- [V] Talhelm and English (2024) Historical patterns of rice farming explain modern-day language use in China and Japan. https://www.nature.com/articles/s41599-024-04053-7 (b11 to b13)
- [V] Talhelm and Dong (2024) People quasi-randomly assigned to farm rice are more collectivistic. https://pmc.ncbi.nlm.nih.gov/articles/PMC10899190/ (d05, d04)
- [M] Dong, Talhelm, Ren (2019) Teens in rice county. https://doi.org/10.1177/1948550618808284 (b14, d18)
- [M] English, Talhelm et al. (2025) migration study, via https://www.sciencenews.org/article/farming-practices-have-s (b15)
- [M] Zhang, Talhelm, Yang, Hu (2021) High-status people are more individualistic and analytic. https://onlinelibrary.wiley.com/doi/abs/10.1002/ejsp.2778 (b16)
- [M] Questioning the Rice Theory. https://journal.psych.ac.cn/acps/EN/10.3724/SP.J.1041.2018.0 (b17)
- [M] Varnum and Kitayama (2011) What's in a name? https://doi.org/10.1177/0956797610395396 (b21)
- [V] Creative thinking of Chinese middle school students from rice and wheat areas. https://pmc.ncbi.nlm.nih.gov/articles/PMC8770825/ (b29, b30)
- [V] Collectivism index for China across regions and time (2026). https://pmc.ncbi.nlm.nih.gov/articles/PMC13021932/ (d16)
- [V] Jin, Zhang, Shu, Cui (2023) The cultural psychology of large language models. https://arxiv.org/pdf/2308.14242 (a25, b23, b24, c12)
- [V] Sabir, Gasper, Loem, Sharma (2025) Contrasting cognitive styles in vision-language models. https://arxiv.org/pdf/2507.00700 (a26, c16)
- [V, abstract only] Hu et al. (2026) Machine culture. https://arxiv.org/abs/2601.17096 (b25); [M] https://arxiv.org/html/2601.17096 (c21)
- [V] Agarwal et al. (2026) Fluent but Foreign. https://arxiv.org/pdf/2505.21548 (b26)
- [V] Bult and Rigouts Terryn (2025) LLMs and cultural values. https://arxiv.org/pdf/2511.03980 (b27, c10)
- [V] Madhusudan et al. (2026) Common to Whom? https://arxiv.org/pdf/2601.15550 (c05)
- [V] Suresh (2025) Two-Faced Social Agents. https://arxiv.org/pdf/2511.15573 (c06, c26)
- [V] Cercas Curry et al. (2024) Classist Tools. https://arxiv.org/pdf/2403.04445 (c07, c25, a28)
- [V] Shibboleth benchmark (2025). https://arxiv.org/pdf/2508.04939 (c08)
- [V] Tao, Viberg, Baker, Kizilcec (2024) Cultural bias and cultural alignment of LLMs. https://arxiv.org/pdf/2311.14096 (c09)
- [V] AlKhamissi et al. (2024) Investigating cultural alignment of LLMs. https://arxiv.org/pdf/2402.13231 (c11)
- [V] Wang (2026) Silicon sampling. https://arxiv.org/pdf/2609.16395 (c13, c23, c24)
- [V] Kumagae and Kaneko (2026) Silicon samples. https://arxiv.org/pdf/2610.30900 (c14)
- [V] Chae et al. (2026) Cultural divergence preservation. https://arxiv.org/pdf/2609.29928 (c15)
- [V] Sukiennik and Gao (2025) Cultural value alignment in LLMs. https://arxiv.org/abs/2504.08863 (c17)
- [V] Relational fidelity of LLM-generated belief networks. https://arxiv.org/abs/2612.03791 (a27)
- [M] Cultural Authenticity (2026) https://arxiv.org/html/2604.03493 (c18); The Culture Within (2026) https://arxiv.org/html/2610.27202 (c19); Not a mirror, a caricature https://link.springer.com/article/10.1007/s43681-025-00898-z (c20); GPT and ERNIE report https://techxplore.com/news/2025-07-llms-display-cultural-te (c22)
- [V] Luz de Araujo and Roth (2025) Helpful assistant or fruitful facilitator. https://pmc.ncbi.nlm.nih.gov/articles/PMC12208479/ (d06)
- [V, abstract] Persona is a double-edged sword (Jekyll and Hyde). https://arxiv.org/pdf/2408.08631 (d08)
- [V, abstract] Zheng et al. (2024) When "a helpful assistant" is not really helpful. https://arxiv.org/abs/2311.10054 (d09)
- [V] Santurkar et al. (2023) Whose opinions do language models reflect? https://arxiv.org/pdf/2303.17548 (d10)
- [V, abstract] Gupta et al. (2024) Bias runs deep. https://arxiv.org/abs/2311.04892 (d11)
- [V, abstract] Hofmann et al. (2024) AI generates covertly racist decisions. https://arxiv.org/abs/2403.00742 (d12)
- [M] Oyserman and Lee (2008) priming meta-analysis, cited second-hand in a02.

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 10 established claims: 5 confirmed as written, 5 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **A19.06-K06** (number corrected). Batruch 2025 (N=33,536; about 50% replicated; H17 betas -0.12/-0.21/-0.38/-0.11 all p<.001) and Grossmann and Varnum 2011 (lower class more holistic in US and Russia) verified, but the class-holism link (H17) replicated in all 4 countries by the paper text (its table lists 3/4 inconsistently); 3 of 4 applies to H18 anticipation of change (US null); coefficients are not uniformly small (Switzerland -0.38). Knight and Nisbett Italy not opened. Corrected claim: Social class effect on holism replicates: US/Russia lower class more holistic (Grossmann and Varnum 2011), and a 4-country replication (Batruch et al. 2025, N=33,536) found the class-holism link (H17, thematic categorisation) in the same direction in all four countries (betas US -0.12, France -0.21, Switzerland -0.38, India -0.11, all p<.001; original p=.08), while anticipation of change (H18) replicated in 3 of 4 (US -0.02, null); overall about half of 35 class hypotheses replicated. Knight and Nisbett 2007 Italy: class effect only in southern Italy.
- **A19.06-K09** (reworded: the sources support less). Numbers verified (Sabir 26.10% COCO vs 73.37% Japanese 1K set; Tao 2024 71-81% of countries for GPT-4o/4-turbo/4; Bult 2025 r=.53 VSM English+cultural), but 26.10 vs 73.37 compares image sets (COCO vs Japanese-content images) for one model, not Japanese vs English captions; translation of captions shifted the ratio by about 13%, human raters scored GPT-4o-JP only 17.75% holistic vs 29% by the GPT-4o judge; the 71-81% range in the abstract covers three GPT-4-family models. Corrected claim: Output language and image content move VLM caption style: GPT-4o-JP gives 26.10% holistic captions on COCO vs 73.37% on a Japanese-image set (automatic judge; human raters scored GPT-4o-JP lower at 17.75%), and translating captions shifts the holistic/analytic ratio by about 13%. Explicit cultural-perspective prompts raise alignment with survey data: cultural prompting improved alignment for 71-81% of countries for GPT-4o, GPT-4-turbo and GPT-4 (Tao et al. 2024), and an English cultural-perspective prompt gave mean r=.53 with VSM and .44 with WVS across ten models (Bult and Rigouts Terryn 2025).
- **A19.06-K11** (number corrected). Suresh, Gupta and Jekyll&Hyde numbers match, but the paper says J&H runs the LLM at least twice per instance (up to k=5 attempts), not about 3x calls. Corrected claim: Social-class personas yield class-like preferences but no class-linked accuracy differences in some models (GPT-5 PERMANOVA p=1.000, R2=0.0004; Claude Sonnet 4.5 R2=0.0043), i.e. persona context collapse; persona prompts can hurt accuracy (llama3 in 7 of 12 datasets; ChatGPT-3.5 80% of socio-demographic personas biased, drops over 70% on some datasets); a neutral solver + persona solver + evaluator (Jekyll & Hyde) beat both alone (GPT-4 arithmetic avg 93.15 vs 91.06 base, 92.28 persona) at the cost of running the LLM at least twice per instance.
- **A19.06-K13** (number corrected). Paper body: 39.4% = 52 of the 132 questions where all five regions gave valid answers (abstract loosely says of questions), not 39.4% of 515; Indic 38.6% vs 49.1% is the Country condition and is averaged across Indic models. Corrected claim: Regional commonsense varies inside one country: of the 132 of 515 Indian questions to which all five regions gave valid answers, only 52 (39.4%) had unanimous agreement, and eight LLMs reach only 13.4-20.9% fully correct; Indic models did not align better with Indian norms than global models, and in the Country condition scored 38.6% on Indian items vs 49.1% on US items.
- **A19.06-K16** (number corrected). Zheng (2,410 q, 4 families) and Gupta (70%+ drops on some datasets) match, but Jekyll & Hyde is neutral solver + persona solver + evaluator (not a persona critic) and the paper says it runs the LLM at least twice, not about 3 calls; blanket unsafe-for-correctness is stronger than the mixed evidence (persona helps some tasks). Corrected claim: Persona-conditioned solving is not reliably helpful for correctness: personas gave no accuracy improvement on 2,410 factual questions (4 model families), socio-demographic personas dropped reasoning accuracy by over 70% on some datasets, and a neutral solver plus persona solver with an evaluator (Jekyll & Hyde, at least two LLM runs per instance) beat either alone.
- **A19.06-K08** (now single-source: only one opened source, code check).
