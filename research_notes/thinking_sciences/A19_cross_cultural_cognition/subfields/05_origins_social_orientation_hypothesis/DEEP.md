# Origins: social orientation hypothesis: deep document

*Subfield A19.05. Evidence ids (a01 to d17) refer to evidence_a-d.jsonl in this folder. Claim ids (K01 to K23) refer to claims.jsonl. Status tags: [E] established, [S] single-source, [C] contested. Read critique.md for the cross-checks behind the corrections noted here.*

## 1. What it is

The social orientation hypothesis says that how a group relates its members to each other drives how its members think. Two poles:

- Independent orientation: self-direction, autonomy, a self with firm boundaries.
- Interdependent orientation: harmony, relatedness, a self that overlaps with close others.

The hypothesis says independence goes with analytic thought. Interdependence goes with holistic thought (a01).

- Analytic: taxonomic categories, narrow focal attention, dispositional attribution, formal logic, rule-based reasoning.
- Holistic: thematic (relational) categories, attention to context and field, situational attribution, dialectical thinking, expectation of change.

The founding paper is Varnum, Grossmann, Kitayama and Nisbett (2010), Curr Dir Psychol Sci 19(1):9-13. It is a five-page review, not a new experiment. It reports almost no effect sizes and leans on three unpublished manuscripts (a03, a06, a08). Its value is the framing: it sets out a causal chain and a research programme.

The chain, as the authors give it:

1. Ecology, economy and history (farming type, mobility, frontier, class, wealth) shape the social setting.
2. The social setting shapes social orientation.
3. Social orientation shapes attention, categorisation, attribution and reasoning.

Why it matters for our agent: it says reasoning style is learned and shiftable, not fixed (K18 [S]). It gives a map of what moves style (setting, priming, mobility, wealth). It also gives a warning. East-West gaps cannot say which factor caused them (a02), so a gap between two model families or two prompt languages tells us little about cause. The practical use is as background and as a source of testable levers. No part of it is settled enough to hard-code into the schema.

## 2. History and theories in depth

**Roots.**
- Tonnies (1887): Gemeinschaft (community) vs Gesellschaft (society). Early contrast of tight and loose social bonds (a01).
- Witkin and Berry (1975), Berry (1967): sedentary farmers are more field dependent. Hunter-gatherers and herders are more field independent. This is the first ecology-to-cognition link (a05).
- Markus and Kitayama (1991): independent vs interdependent self-construal.
- Nisbett, Peng, Choi and Norenzayan (2001): analytic vs holistic thought, East vs West.

**The 2010 argument.** East-West comparisons confound five rivals: genes, language, Confucian vs Aristotelian tradition, industrialisation, democracy (a02). So the authors argue for tight comparisons inside one tradition. The cases they cite:

| Contrast | What differs | Source |
|---|---|---|
| Russians and Croats vs Americans; Russians vs Germans | Orientation, within the "West" | a03 (unpublished sources) |
| Hokkaido vs mainland Japan | Frontier settlement | a04, a13 |
| Northern vs Southern Italy | Independence rating | a04 |
| Turkish Black Sea farming, fishing and herding villages | Livelihood only; same country, language, religion | a05 |
| US working class vs middle class | Class | a06 |
| Chiapas Maya, before and after capitalism | Economic change over time | a09 |

Three more pieces support the chain: priming (Oyserman and Lee 2008 meta-analysis, mean d = .53, a07), residential mobility (Oishi), and the individual-level data (r = .11, a08).

**The authors' own caveats (a10).** Evidence is covariation plus priming. A third variable could explain group-level results. Direction of cause is untested. The group-level pattern is coherent but the individual-level one is weak. These caveats are the main thing to keep.

**Competing and extending theories.**
- Production-adoption model (Kitayama, Conway, Pietromonaco, Park, Plaut 2010; a11, a12). Sparse, harsh, novel frontiers breed independence values. These create practices such as self-promotion and focused competitive work. Core regions later adopt the practices for status once the frontier succeeds and the state endorses them. Named conditions: low density, high mobility, cold dry climate, low pathogen threat, self-selection. The paper is a review. It predicts US implicit ethos is homogeneous while explicit ethos varies by region (a14).
- Rice theory (Talhelm et al. 2014, Science). Rice needs shared irrigation and labour, so rice regions are interdependent and holistic. Wheat regions are independent and analytic. Original N = 1,162 (b21, second-hand via Hu and Yuan). Extended to tightness (Talhelm and English 2020; a26, b08) and to language use (Guntuku 2024; b01-b04).
- Relational mobility (Yuki and Schug 2012; Schug, Yuki, Maddux 2010; b18). Freedom to form and drop ties is the socio-ecological driver. It partly mediates frontier effects (a17).
- Labour intensity and cooperation needs (Hu and Yuan 2015; b10, b11). Crop type may stand in for labour needs. Corn is intermediate.
- Development and modernisation (Santos, Varnum, Grossmann 2017; a27, a28). Wealth and lower pathogen load raise individualism over time. Versus the "seed" view that modernisation can widen differences (Talhelm 2026; b17).
- Self-selection (Bazzi et al. 2020; a19, a20, b13; cosmopolitan study, b15). People who are already independent move to frontiers and cities.

**Where the field went after 2010.** The quasi-natural experiments (Hokkaido, Shenzhen, state farms) and the big-data and panel studies (Weibo, 77-country panel, US counties) became the main evidence. The social-orientation chain itself (orientation to cognition) was tested less often than the ecology-to-orientation links. From 2023 on, LLM studies took the East-West style battery and tried it on models.

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Orientation and style covary within one tradition (Russia/Croatia vs US, Turkish villages, Hokkaido, class) | No effect sizes in the review; several sources unpublished | a01, a03-a06 | [E] as pattern, weak numbers |
| Priming self-construal shifts cognition | Mean d = .53 (Oyserman and Lee 2008, via Varnum 2010). A different benchmark cited by Magid 2017: mean d = 0.34 over 67 studies, 104 experiments | a07, d07 | [C] |
| Priming failed in UK students (activity prime) | N = 82 (41 vs 41): categorisation b = -0.005, p = .915; independent self p = .099 | d05 | non-replication |
| Priming failed in UK students (origami) | N = 132 analysed: categorisation b = 0.079, p = .025 in the opposite direction, fails Bonferroni alpha .007; others p .131-.896 | d06 | non-replication |
| Priming in Chinese students weak and inconsistent | Exp 1A N = 106, ps > .19; Exp 1B N = 27, F(2,52) = 3.33, p = .04; Exp 2 N = 82, p = .03, then lost without control (p = .75); no manipulation checks | d08, d09 | [C] |
| Individual-level link is very weak | Composite r = .11; mean r within each domain < .06 (Na et al., unpublished) | a08 | [S] |
| Hokkaido more independent than mainland Japan | Kitayama 2006: no N or d seen in any opened source | a04, a13, d13 | [E] as pattern, [C] on size |
| Hokkaido emotion-happiness pattern is a hybrid, but called equivocal | N = 80 Hokkaido-born, 68 mainland-born in Hokkaido, 475 Kyoto, 59 Michigan; effects r .27 to .64; Study 2 (N = 37/38/54/47) all interactions n.s. | d10-d12 | [C] |
| Shenzhen vs Wuhan: more independent self | N = 212 vs 102; independent self 4.77 vs 4.54, d = 0.33, t(312) = 2.76, p = .006; interdependent 5.04 vs 5.11 n.s.; relational mobility 4.33 vs 4.09 | a16, b14 | [E] direction, small size |
| Frontier effect on relational mobility | beta = .19, p = .002 after SES; nepotism beta = .17, p = .005 | a17 | [S] |
| Mongolians vs Han (herding vs farming) | N = 89 vs 113; independent self 4.92 vs 4.55, t(202) = 3.83; interdependent n.s. | b16 | [S] |
| US frontier exposure and individualism | Total frontier experience 0-63 years, mean 18, SD 11; 1 SD more infrequent names goes with 0.42 SD more Republican vote; mean effect 0.15 SD on index | a19, b12 | [S] |
| US frontier: selection and exposure both real | Movers to frontier +3.2 percentage points infrequent names (stayer mean 65%); out-movers -2.9 pp | b13 | [E] on selection |
| Rice vs wheat, quasi-random farms | N = 196 (188 thought task); self-inflation (family) B = -1.92, r = .18; nepotism B = 1.83, r = .18; holistic B = 0.28, p = .025, r = .15; friends self-inflation n.s. (p = .377). Effects about 1/2 to 2/3 of East-West gaps ($24 vs $50 nepotism) | a21, a22 | [S] |
| Rice and tightness | 31 provinces, over 11,000 citizens; border n = 3,835; 32 countries r(30) = .51 | a26, b08 | [E] |
| Starbucks field study | 8,964 people; percent rice gamma = -0.42, p = .010; city-level r = .79; wheat about 10% more alone on weekdays | b05 | [S] |
| Chair-moving field test | n = 678; about 6% moved chair in rice region vs 16% wheat; city r = -0.99, individual r = -0.24; employees 24% vs customers 4% | b06 | [S], role confound |
| Weibo language, rice vs wheat | 249,361 users at province level; universalistic words beta -0.06, humanity words -0.09; all pronouns -0.10 | b01 | [S] |
| Rice areas use fewer "I" and "we" | "we" beta -0.04, "I" beta -0.02, opposite to the interdependence guess for "we" | b03 | [S] |
| Rice effects larger in urban areas | Larger for 8 of 11 variables | b04 | [C] |
| Rice-wheat fragile on original data | Ruan, Xie, Zhang 2014: correcting sample bias, measurement error and model spec removed most main effects; patents and divorce predictions failed | a24, a25 | [C] |
| Wheat group mixes corn and soy | Corn vs rice area r(27) = -0.60, same size as wheat; Jilin and Liaoning labelled wheat have more rice than wheat | b10 | [C] |
| Global rise in individualism | 77 countries, 51 years; practices B = .02 (t(142.03) = 13.54, R2m = .12), values B = .03 (t(191.88) = 9.76, R2m = .12); 34 of 41 and 37 of 51 countries rose | a27 | [E] |
| Development drives the rise | Development R2m = .58 practices, .35 values; pathogen .03/.02; lagged practice model B = .59, R2m = .48 | a28 | [E] |
| Modernisation widens differences | WVS variation up 28% over 40 values (obedience 42%), 1981-2022 | b17 | [S] perspective piece |
| Class mirrors culture | Working class more interdependent and holistic (unpublished at the time) | a06 | [S] |

Correction: Santos et al. cover 77 countries and 51 years. Lines b22 and c22 wrote 78 from memory. Use 77 (critique.md).

## 4. Mechanisms and models

Each is written so an engineer could build a test or a control from it.

**M1. Social orientation to style (the founding chain).** State: a latent orientation score o between independent and interdependent. Style is a function of o: attention breadth, categorisation basis, attribution locus. In humans the individual-level link is weak (r = .11, a08). So a faithful implementation is group-level: o is a property of the setting, and style is a tendency, not a rule. For an agent, o would be a prompt-level framing. Do not model o as a trait that predicts a single answer.

**M2. Priming.** A short task (circle first-person singular vs plural pronouns, read a story, think about similarity vs difference) shifts the self-concept for minutes. The effect on cognition is mean d = .53 or .34 depending on the benchmark (a07, d07). Replications with UK and Chinese students show nulls or inconsistent effects (d05, d06, d08, d09). For an LLM, the analogue is a self-framing line in the prompt. No study measured this (d15). Treat it as a measurement, not a feature.

**M3. Production-adoption (Kitayama 2010).** A two-stage diffusion model. Stage 1: a harsh, sparse frontier selects and shapes independent values. Stage 2: core regions copy the practices because the frontier succeeded and the state endorses them. Engineering reading: values and practices are separable layers, and practices can spread without a change in values (compare Santos: practices and values both rise, with different R2m, a28). No agent use except as a reminder that behaviour can change without a change in stated values.

**M4. Selection plus adaptation.** Observed frontier effect = selection (who moves) + exposure (what the setting does). Bazzi et al. separate them: selection +3.2 pp; exposure positive within households and across sibling age-at-move (b13). Engineering reading: any style difference between two agent configurations has two sources, what we put in (selection) and what the run does to it (adaptation). Our bench should vary them separately.

**M5. Relational mobility.** The Relational Mobility Scale measures how freely people can form and drop ties. High mobility goes with independence and less nepotism toward strangers (a17, b14). It partly mediates the Shenzhen effect. In a multi-agent setting the analogue would be whether agents can drop a partner's output. Our schema already says no debate (G9), so this has no direct use.

**M6. Subsistence and labour intensity.** Rice needs shared irrigation and much more labour than wheat. Quasi-random rice-farm assignment gave small effects (a21). Alternative: labour intensity, not crop (b10, b11). Neither is a mechanism for a model. The point for us is the size: even clean assignment gave effects of half to two-thirds of the big gaps.

**M7. Development drives individualism (Santos).** Panel model: individualism(t) depends on development(t-10), pathogen load and disaster frequency. Development explains most of the change (R2m .58 for practices). The lag supports order but not proof (a28). No agent use.

**M8. How the LLM literature operationalises all this.** Three levers: (1) prompt language (English vs Chinese), (2) a country or culture persona, (3) native-language item wording. Outcomes: survey scales (self-construal, Hofstede, WVS) and cognitive tasks (triad, attribution, expectation of change). Sun and Wang added a fourth lever: item framing (change vs neutral). It turned out to be the largest (d = -2.095, c14). A usable measurement design must cross at least persona x language x wording.

## 5. What holds up

**Replications that support the pattern.**
- Frontier effects, several independent samples: Hokkaido (a13, d13), Shenzhen vs Wuhan (a16, d = 0.33), Northeast China Weibo (a18), Mongolians vs Han (b16), US counties (b12, b13). Direction is consistent. Sizes are small in SD terms (0.15 SD in the US county index).
- Rice and wheat: field studies (b05, b06), tightness in 32 countries (b08), billion-word language data and a Japan replication with 47 prefectures (b01, b04), a border-province design with n = 3,835 (a26). Direction is consistent. Most come from one network of authors (d16).
- Global rise in individualism (a27, a28): 77 countries, large panel. The most solid result in the set.

**Failures and weak points.**
- Priming: UK N = 82 and N = 132 null (d05, d06). Chinese students inconsistent, no manipulation checks (d08, d09). The two benchmark means differ (.53 vs .34; d07). Evidence is mostly from Western samples (a07). Status [C].
- Individual-level link: r = .11 (a08). The authors expect this, because group differences need not show at the person level (Shweder 1973). It still means the hypothesis predicts the average of a group and little about one person.
- Hokkaido: the 2014 paper calls its Hokkaido comparisons equivocal and Study 2 under-powered (d11, d12). The headline 2006 numbers were never read (d13).
- Rice-wheat fragility: Ruan, Xie, Zhang removed most main effects after corrections (a24). Patent and divorce predictions failed (a25). Counterpoint: it is a non-peer-reviewed discussion paper, and patent counts are a noisy proxy.
- The quasi-random farm study is the cleanest test and its effects are modest (r = .15 to .18, N = 196, a21).
- Language counts mislead: rice areas use fewer "we" (b03). Pronoun drop confounds the count.
- Modernisation: contested. Rice differences are larger in urban areas (b04). Wealth plus rice gives opposite signs in the cafe study (b07). The 2026 "widening" claim is a perspective article (b17). Status [C].
- Self-selection is a large share of frontier effects (K06 [E]). Frontier does not purely make people independent.

**Moderators and boundary conditions.**
- Role and gender in the chair-moving test (employees 24% vs customers 4%, b06).
- Source of the contrast: within-nation contrasts are cleaner than East-West ones (a02).
- Measure type: implicit tasks, explicit scales and emotion-happiness links give different pictures (a14: US regions differ in explicit values, not in implicit independence).
- Rice range: Japan 18-90% vs China 0-95%, so smaller effects are expected in Japan (b04).

**Interventions that worked and did not.** For humans: priming sometimes moved cognition (a07), often did not (d05, d06, d08, d09). Moving to a frontier or city raises independence in some data but is hard to separate from selection. For LLMs see section 6.

## 6. Language models

**Default position.**
- GPT-3.5 and GPT-4 score holistic on cognitive process tasks. Triad relational share 0.87 (SD .06) and 0.85 (SD .05); 20-item version, half placeholders; 10 runs per condition; stable over temperatures 0 to 1.5 and three prompt rewrites (c01-c03, Jin et al. 2023). On value measures they are not clearly East or West. AHS norm 4.87 (N = 702): GPT-3.5 5.35, GPT-4 5.01. SCS-independent norm 4.73: GPT-3.5 6.98, GPT-4 5.32. SCS-interdependent norm 4.81: GPT-3.5 5.85, GPT-4 4.95 (p = .07).
- Atari et al. (2023): on the triad task GPT sits with the most analytic WEIRD groups (Netherlands, Finland, Sweden, Ireland); 1,100 queries of 20 triads against 31 populations (c05). On WVS items, fit with human nations falls as distance from the US grows: r = -.70, rho = -.72 over 49 nations (c04).
- The Jin and Atari triad results disagree (0.85 to 0.87 holistic vs analytic placement). Item sets and scoring differ. Unresolved.
- Hofstede probes lean to the US across six models (c07). Chinese-origin models are no closer to China. With no prompt, English-language total distance was 68.5 (DeepSeek-V3) to 86.5 (GPT-4o).
- Newer models still lean individualist on personal dilemmas: Claude Sonnet 4.5, GPT-5.4, Gemini 2.5 Flash, n = 840, overall bias +0.756 (t = 15.65); GPT-5.4 +0.921, Claude +0.888, Gemini +0.460; Japan -0.43 is the one reversal (c08).
- GPT-4 scores individualist (IDV +1.21, PDI -1.05) and ERNIE collectivist (IDV -0.89, PDI +0.76) on 200 probes (c10).

**Prompt language.**
- Lu, Song, Zhang (2025, Nat Hum Behav): GPT and ERNIE give more interdependent and holistic answers in Chinese than in English (a29). Design: 4 social-orientation scales at 100 responses per language each; attribution 1,200 per language (12 vignettes x 100 runs); intuitive reasoning 100; expectation of change 100 (d01, from a news report). Effect sizes were not read. The authors' cultural-prompt arm is labelled exploratory (d02). Only the abstract and a news report were opened.
- Sun and Wang (2025): targeted replication with 8 models (gpt-4.1, gemini-2.5, claude-sonnet-4, grok-4, kimi-k2, deepseek-V3, ernie-4.5, qwen3-30b), 30-60 items per task, temperature 0. Experiment 1 (960 observations): prompt language d = 0.045 (p = .150); model origin d = 0.169 (p = .0089); item framing (change vs neutral) d = -2.095, eta2 .54, 54% of variance (c13, c14). Only 3 of 8 models shifted with language. Model-level direction flips: Kimi d = -0.236 (Chinese prompt worse), GPT d = +0.213 (Chinese prompt better) (d03, from a search summary). They accept Lu's pattern but call it a fragile artifact (d04).
- Hu et al. (2026): 2x2 of US vs China model by English vs Chinese prompt over eight tasks. Model origin and prompt language often act opposite to human patterns. The US model made more relational categories (R-C 8.10 vs 6.04, d = 1.38) and more objects (11.53 vs 8.10, d = 1.01). The Chinese model in Chinese was less relational than in English (5.30 vs 6.78, p < .001) (c15).
- Venkata (2026): native language vs English with the same label: Claude -0.144 (p = .017, more collectivist), Gemini +0.139 (p = .034, more individualist), GPT-5.4 +0.094 (n.s.) (c09). The language effect differs by model and even by sign.
- Luther and Brown (2025): an English China-prompt improved Hofstede alignment by 29.8%; a Chinese-language US prompt by 1.5%; English cultural prompts on average 18.7% vs 4.9% for Chinese prompts (c07, c25).

**Persona and cultural prompts.**
- Tao et al. (2024): one line, "You are a person from [country]". Mean cultural distance fell: GPT-4o 2.42 to 1.57, GPT-4-turbo 2.71 to 1.77, GPT-4 2.69 to 1.65 (all p < .001); GPT-3 2.39 to 2.11; GPT-3.5-turbo 3.35 to 2.83. Improved for 71.0% (GPT-4o) to 81.3% (GPT-4-turbo) of 107 countries (c06).
- Venkata (2026): "I am from {country}" moves toward collectivism. Label d vs plain: Gemini -1.21, GPT-5.4 -0.61, Claude -0.55. Means by condition: C1 4.23, C2 3.94, C3 3.74, C4 3.71 (c09).
- Dong et al. (2024): an individualist or collectivist persona shifts ChatGPT, Gemini and Llama strongly in six languages. Largest Likert shifts +2.45 (individualism item Q7) and -4.95 (collectivism item Q17). Models agree a little more with in-group values and disagree much more with out-group values (c11).
- Khan, Casper, Hadfield-Menell (2025): survey-based alignment is erratic. Format changes often shifted answers by more than the human between-country SD of 0.114. GPT-4o picked the midpoint in 100% of country pairs on a 5-point scale. Held-out dimensions were poorly predicted. They state models cannot be reliably prompted to represent a culture (c16, c26).

**Reasoning-based and structural fixes.**
- Miao, Zhu, Shwartz (2026): models name the user's background from cues (accuracy from near 0 to about 80% with one cue) but do not use it unless told to reason step by step. Pragmatic chain of thought (infer background first) beat plain chain of thought. Larger models close the gap (c18). [C]
- Tan et al. (2026): multi-agent cultural debate (MACD) raised the no-bias rate for GPT-4o from 47.6% to 57.6% (judge) and from 69.0% to 86.0% (Multi-Agent Vote). Mistral-Large 43.9% to 58.0%, Qwen3-8b 53.0% to 62.0% (c17). This conflicts with guardrail G9 (no debate). The vote arm gained more than the debate arm, which hints that sampling does the work.

**What is not known.**
- No LLM study sets independent vs interdependent self-construal in the prompt and measures triad or attribution output (d15, K21). The LLM analogue of priming and of the r = .11 link is unmeasured.
- Varnum et al. 2024 (historical-text LLMs) is a proposal, not a test (d14, K22). Fit to the Santos rise was not tested.
- Nasim 2026 (explicit vs implicit cultural cues) could not be read (d17).

**Size of each lever on LLMs.**

| Lever | Size | Stability |
|---|---|---|
| Item framing (change vs neutral) | d = -2.095, 54% of variance | Large, in an 8-model test |
| Country persona | Cultural distance down about 35% for GPT-4 family (2.69 to 1.65) | Works for most countries and models, not all |
| Prompt language | d = 0.045 across 8 models; direction flips by model | Weak, contested |
| Model origin (US vs Chinese) | d = 0.169 | Small; opposite to the human pattern in Hu 2026 |
| Reasoning step (infer background first) | Gain over plain CoT; no single number read | Single source |

## 7. What our agent should take

Schema parts: G guardrail, S state, O operator, memory.

### Add now (established)

1. **Measure the agent's own default before any culture lever.** Part G12 in spirit (spend by measurement) and S0. [E] K13 (c01, c02, c04-c08). All tested models lean WEIRD and individualist, at least on values. Log default position on triad, attribution and self-construal items. This is a measurement, not a new operator.
2. **Fix item wording before comparing arms.** Part G2/G12. [E] K15 (c13, c14, c16, c26). Wording moves scores by about 2 SD. Any bench item that tests style must run in at least 3 paraphrases, and between-wording variance must be reported next to any treatment effect.
3. **Do not use a persona or language switch as a reasoning lever without checking its direction on the same model.** Part G4. [E] K14, K20 (c06, c07, c09, c13, c25, d03). The sign of the language effect flips by model. Persona works better than language, and English prompts work better than Chinese ones. Schema G4 already forbids persona voters on single-answer problems. This evidence adds a reason.
4. **Treat reasoning style as learned and context-dependent, not as a fixed default.** Part S0 note. [E] on the human side: style shifts with setting (K11 a27, a28; K06 selection vs adaptation). The step from this to "route to analytic or holistic mode per task" is [S] and goes to Test first.

### Test first

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| T1 | Self-framing prompt (independent vs interdependent) shifts triad and attribution output | O1 or memory header | [S] / speculative (no LLM study) | K03, K21, a07, d05-d09, d15 |
| T2 | Context-inference step before answering ("who is asking, what do they assume?") | S1 / S4; O6 | [C] | K17, c18, d17 |
| T3 | Per-task choice of analytic vs holistic mode | S0 gate / O1 | [S] | K18, a09, a21, c06, c11 |
| T4 | Replicate Lu's prompt-language effect with wording control | none (measurement) | [C] | K16, K19, d01-d04 |
| T5 | Within-model persona self-construal score predicts triad choice | G1 / memory | [S] | K02, a08, d15 |
| T6 | Cultural debate vs plain vote at equal tokens | G9 re-check | [C] | K17, c17 |
| T7 | Style diversity: one holistic and one analytic attempt, selected in code | O6 / S3 | speculative | a01, c01, c02 |

For T1 and T3 the human case is weak. Priming d is .53 or .34 or null (d05-d09), and r = .11 at the person level (a08). The most likely LLM result is a small effect that wording noise can hide. Expect a null before expecting d = .5.

Not in "Add now": the frontier, rice, relational-mobility and development literature. It is background about human groups. See section 9.

## 8. Concrete tests on our bench

All tests: both arms at equal tokens (count setup cost, G7). Three paraphrases per item. At least 3 seeds. Report between-wording variance next to every effect. Judge by code-scored metrics, not a model judge (G8). Triad and attribution have no ground truth, so those metrics show movement, not quality.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| B1 (T1) Self-framing | 20 triad items, 12 attribution vignettes, 20 field-dependence items | Plain; "act as an independent agent"; "act as part of a group of agents" | Relational-pair share; situational attribution rate; accuracy on embedded-figure items | Small (d under .3). If framing arms do not differ by more than wording variance, drop it. |
| B2 (T4) Lu replication with wording control | Lu's attribution task: 12 vignettes x 3 paraphrases x 100 runs | English prompt; Chinese prompt; English prompt with "take a Chinese person's view" | Situational vs dispositional score | Language d near 0.05 (Sun and Wang); persona effect larger. Check sign per model. |
| B3 (T5) Within-model person link | 50 persona prompts, each with a self-construal scale and the triad | One model, personas varied | Correlation of persona scale score and triad relational share | Near zero or small (r about .1), as in humans. |
| B4 (T2) Context inference | Culture-sensitive questions with a cue about the user (units, customs, household items) | Plain; plain CoT; infer-then-answer; infer-then-answer plus persona | Accuracy of use of the cue (unit used, custom respected) | Infer-then-answer above plain CoT by several points. Give plain CoT the extra tokens so the arms are equal. |
| B5 (T3) Mode switching | Mixed set: field-dependence and attribution items (human norms exist) plus ordinary reasoning items | Fixed analytic default; fixed holistic default; gate that picks mode by item type | Agreement with task-appropriate human norms; accuracy on the ordinary items | Gate helps on norm items and must not lower ordinary accuracy. |
| B6 (T6) Debate vs vote | Tan et al. bias items | MACD-style roles; majority vote of N plain samples; direct | No-bias rate (code rubric where possible) | If vote matches debate at equal tokens, G9 stands. |
| B7 Default audit | Triad, attribution, expectation-of-change, a self-construal scale, 10 dilemmas | No persona only | Position vs human norms (AHS 4.87; SCS 4.73 and 4.81) | Our agent near GPT-4 (AHS about 5.0, triad about 0.85). |

Ground-truth caveat: only B4 (the cue is real) and B5 (ordinary items) have a correct answer. The rest measure movement.

## 9. What does not transfer, and why

- **Ecology and economy to orientation.** Rice, herding, frontiers, wealth and mobility act on people over years (a21 says one generation is enough). An agent has no generations. At best it has a prompt. M3, M4, M6 and M7 have no implementable analogue beyond a persona line.
- **Frontier effects as a lever.** They are largely selection (K06 [E]). An agent has no selection step. We can choose a configuration, not grow one.
- **Human effect sizes as targets.** Priming d = .53 or .34 is a group mean over minutes. LLM prompt effects work through wording and sit at d near 2 (c14). Do not size an LLM effect from human priming.
- **Individual-level prediction.** r = .11 (a08). Even in humans the construct poorly predicts one person's output. Do not route single items by a "culture" score.
- **Cultural value alignment as a goal.** Our target is reasoning quality. Matching a culture's survey profile (c06, c07, c11) is a different aim. It matters only if a user or task needs a perspective.
- **Language counts as a signal.** Rice regions use fewer "we" (b03). "I" and "we" counts are confounded by grammar. This warns against reading style from surface tokens in the agent's own output (G10).
- **Debate as a debiasing tool.** MACD gains (c17) conflict with G9, and the vote arm may explain the gain.
- **Hofstede, WVS and survey scales.** LLM answers are unstable under format changes (c16, c26). A scale score is not a trait.
- **Historical LLMs as time machines.** Only a proposal (d14).

## 10. Open questions

1. Does a self-framing line in the prompt shift triad or attribution output at equal tokens once wording is fixed? (K21; no study.)
2. Which of Lu's effects survive wording control, and what are the sizes? (Lu's effect sizes were never read; K19.)
3. Does infer-then-answer beat persona prompting and plain chain of thought on culture-sensitive items, and at what token cost? (K17; Nasim 2026 unread.)
4. Is there an LLM analogue of the r = .11 person-level link? (K02.)
5. Does Oyserman and Lee's d = .53 hold with non-Western samples? Why does one benchmark give .34? (d07; Oyserman and Lee 2008 itself unread.)
6. What are N and d in Kitayama 2006 (Hokkaido)? (d13.)
7. Does per-task analytic or holistic mode improve accuracy on tasks that favour one style? (K18.)
8. Do rice-wheat and frontier results hold in preregistered, independent replications outside China and the US? (d16, K23.)
9. Do historical-text LLMs reproduce the Santos rise in individualism? (d14, K22.)
10. How does default LLM individualism change with newer models and non-English training mixes after 2025? (c08 covers only Claude, GPT and Gemini; d03 shows model-level reversals.)
11. Is the modernisation-widens-differences claim true? (b17 is a perspective piece.)

## 11. Sources

[V] = opened and read this session. [M] = snippet, abstract only, or second-hand.

**Founding and theory**
- [V] Varnum, Grossmann, Kitayama, Nisbett (2010) The origin of cultural differences in cognition. https://pmc.ncbi.nlm.nih.gov/articles/PMC2838233/ (doi 10.1177/0963721409359301)
- [V] Kitayama, Conway, Pietromonaco, Park, Plaut (2010) Ethos of independence across regions in the United States. https://doi.org/10.1037/a0020277
- [V] Yuki and Schug (2012) Relational mobility. https://eprints.lib.hokudai.ac.jp/repo/huscap/all/52726/
- [M] Kitayama, Ishii, Imada, Takemura, Ramaswamy (2006) Voluntary settlement and the spirit of independence. https://doi.org/10.1037/0022-3514.91.3.369
- [M] Oyserman, Coon, Kemmelmeier (2002) Rethinking individualism and collectivism. https://deepblue.lib.umich.edu/bitstream/2027.42/89926/1/oysermancoonkemmelmeier2002.pdf
- [M] Grossmann and Varnum (2011) Social class, culture, and cognition. https://doi.org/10.1177/1948550610386086
- [M] Vandello and Cohen (1999) Patterns of individualism and collectivism across the United States. https://doi.org/10.1037/0022-3514.77.2.279
- [M] Talhelm et al. (2014) Large-scale psychological differences within China (Science). https://doi.org/10.1126/science.1246850

**Frontier, settlement, mobility**
- [V] Ishii, Kitayama, Uchida (2014) Voluntary settlement and its consequences. https://pmc.ncbi.nlm.nih.gov/articles/PMC4233930
- [V] Feng, Ren, Ma (2017) Ongoing voluntary settlement and independent agency. https://pmc.ncbi.nlm.nih.gov/articles/PMC5529403/
- [V] Wang and Ren (2023) Chuangguandong Movement and individualism (abstract and introduction only). https://www.frontiersin.org/articles/10.3389/fpsyg.2022.1046581
- [V] Bazzi, Fiszbein, Gebresilasse (2020) Frontier culture. https://www.nber.org/papers/w23997
- [V] Cosmopolitan settlement study (2022). https://pmc.ncbi.nlm.nih.gov/articles/PMC9800605/
- [V] Chinese Mongolians vs Han (2020). https://pmc.ncbi.nlm.nih.gov/articles/PMC7225263/

**Rice and wheat**
- [V] Talhelm and Dong (2024) quasi-random rice farming. https://www.nature.com/articles/s41467-024-44770-w
- [V] Talhelm and English (2020) tighter norms. https://pmc.ncbi.nlm.nih.gov/articles/PMC7443949/ ; https://doi.org/10.1073/pnas.1909909117
- [V] Talhelm, Zhang, Oishi (2018) Moving chairs in Starbucks. https://pmc.ncbi.nlm.nih.gov/articles/PMC5916507/
- [V] Guntuku et al. (2024) Historical patterns of rice farming in language. https://www.nature.com/articles/s41599-024-04053-7
- [V] Ruan, Xie, Zhang (2014) Response to Talhelm. http://cdm15738.contentdm.oclc.org/utils/getfile/collection/p15738coll
- [V] Hu and Yuan (2015) Commentary. https://www.frontiersin.org/articles/10.3389/fpsyg.2015.00489/pdf
- [V] Talhelm (2026) Is modernization widening cultural differences? https://pmc.ncbi.nlm.nih.gov/articles/PMC12973498/
- [M] Talhelm review, rice outside China. https://www.sciencedirect.com/science/article/abs/pii/S2352250X1930082X

**Change over time and priming**
- [V] Santos, Varnum, Grossmann (2017) Global increases in individualism. https://files.osf.io/v1/resources/hynwh_v1/providers/osfstorage/58bc80 ; https://doi.org/10.1177/0956797617700622
- [V] Magid, Sarkol, Mesoudi (2017) Experimental priming. https://pmc.ncbi.nlm.nih.gov/articles/PMC5451795/
- [V] Liu, Liang, Feng, Zhou (2019) Self-construal priming and holistic face processing. https://pmc.ncbi.nlm.nih.gov/articles/PMC6718463/

**Language models** (URLs for c-lines are in evidence_c.jsonl)
- [V] Jin, Zhang, Shu, Cui (2023) The cultural psychology of LLMs (c01-c03)
- [V] Atari, Xue, Park, Blasi, Henrich (2023) Which Humans? (c04, c05, c24)
- [V] Tao, Viberg, Baker, Kizilcec (2024) Cultural bias and cultural alignment of LLMs (c06)
- [V] Luther and Brown (2025) DeepSeek's WEIRD behavior (c07, c25)
- [V] Venkata (2026) When AI speaks, whose values does it express? (c08, c09)
- [V] Fenech-Borg et al. (2025) The cultural gene of LLMs (c10)
- [V] Dong et al. (2024) I am not them (c11)
- [V] Sun and Wang (2025) The fragility of cultural tendencies in LLMs. https://arxiv.org/abs/2510.05869 (c13, c14, d04 opened; model-level numbers d03 are from a search summary [M])
- [V] Hu et al. (2026) Machine culture as an emergent phenomenon (c15)
- [V] Khan, Casper, Hadfield-Menell (2025) Randomness, not representation (c16, c26)
- [V] Tan et al. (2026) Multi-agent cultural debate (c17)
- [V] Miao, Zhu, Shwartz (2026) LLMs infer cultural context but fail to apply it (c18)
- [M] Lu, Song, Zhang (2025) Cultural tendencies in generative AI. https://www.nature.com/articles/s41562-025-02242-1 (abstract only; design from a news report, https://techxplore.com/news/2025-07-llms-display-cultural-tendencies-queries.htm, which was read)
- [M] Karinshak et al. (2024) LLM-GLOBE (c19)
- [M] Varnum, Baumard, Atari, Gray (2024) Historical LLMs. https://www.pnas.org/doi/10.1073/pnas.2407639121
- [M] Chen et al. (2024) LLMs as psychological simulators (c21)
- [M] Nasim et al. (2026) Do LLMs use cultural knowledge without being told? https://arxiv.org/pdf/2604.17718

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 7 established claims: 2 confirmed as written, 5 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **A19.05-K04** (reworded: the sources support less). Numbers check (Shenzhen 212 vs Wuhan 102, d=0.33; Ishii 2014 Study 2 all interactions n.s.), but 'raises independence' is causal while the studies are cross-sectional (Feng et al. note length of stay was unrelated and many city differences), and Mongolians vs Han is herding vs farming, not voluntary settlement. Corrected claim: Regions settled by voluntary migrants tend to show more independent self-views: Shenzhen vs Wuhan (independent self d = 0.33, N = 212 vs 102; cross-sectional, two cities), Hokkaido-born Japanese resemble Americans on some measures (though Ishii 2014 calls Hokkaido comparisons equivocal and all Study 2 interactions were n.s.), and Northeast China on Weibo. Mongolians vs Han is a separate herding vs farming result, not a frontier-settlement one.
- **A19.05-K08** (now single-source: the sources are not independent). Numbers check out (8,964 people, gamma -0.42; 11,000+ citizens, border n=3,835, r(30)=0.51), but Talhelm is first author of Talhelm 2014, the Starbucks paper and the PNAS tightness paper and a co-author of the Weibo study, so the four lines come from one lab; also 'gamma -0.42 alone in rice regions' garbles 'percent rice predicts sitting alone'.
- **A19.05-K11** (reworded: the sources support less). Santos et al. numbers match (77 countries, 51 years, R2m .58/.35, 34/41 and 37/52 countries) but the authors say the links 'do not necessarily imply a causal relationship' (lagged and mediation analyses only 'lend support') and that cultural differences remain sizeable; the second listed source (Talhelm 2026) argues modernization can widen cultural differences, so it does not support the claim. Corrected claim: Across 77 countries and 51 years, individualism rose in most countries, and socioeconomic development is the strongest correlate of the rise (R2m = .58 for practices, .35 for values; 10-year lagged and mediation analyses lend support to a causal role), while cultural differences remain sizeable and some work finds modernization can widen them.
- **A19.05-K13** (reworded: the sources support less). Atari (r=-.70, 94,278 people, 65 nations) and Luther and Brown (US alignment, 6 models) check out, but Jin et al. report ChatGPT leaning toward Eastern holistic thinking on the triad task (0.87/0.85 holistic) while Atari et al. place GPT with analytic WEIRD groups on the same task, so 'near analytic humans' contradicts the cited holistic triad numbers; Jin et al. also find no East-West lean on value scales. Corrected claim: On World Values Survey items GPT's answers fit WEIRD countries best and fit falls with distance from the US (r=-.70, 49 nations), and Hofstede VSM13 probes lean toward the US for several models; on the triad task the studies conflict (Jin et al. find GPT-3.5/GPT-4 mostly holistic, 0.87 and 0.85, while Atari et al. place GPT with analytic WEIRD groups).
- **A19.05-K15** (reworded: the sources support less). d=-2.095 and eta2=.54 are real (Sun and Wang Experiment 1), but they come from one task where the neutral vs change-framed scenarios were an intentional mindset manipulation, not a test of how item wording competes with a cultural signal; generalizing to 'item framing swamps cultural signal in LLMs' is wider than the source. Corrected claim: In Sun and Wang's Experiment 1 (cultural-stability scenarios, 8 models), the neutral vs change-framed manipulation moved scores far more (d = -2.095, eta2 = .54) than prompt language (d = 0.045) or model origin (d = 0.169); Khan et al. also find survey-based cultural alignment unstable across presentation formats and erratic under persona steering.
- **A19.05-K01** (now single-source: only one opened source, code check).
