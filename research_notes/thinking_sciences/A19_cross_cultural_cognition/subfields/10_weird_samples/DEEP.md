# WEIRD samples: deep document

*Subfield A19.10. Question: how far do findings from Western students generalise? Key work: Henrich, Heine, Norenzayan 2010. Evidence files in this folder: evidence_a-d.jsonl (ids a01-a31, b01-b26, c01-c31, d01-d15), claims.jsonl (A19.10-K01 to K20), critique.md. Why it matters for our agent: background, plus one practical lesson (default-culture bias in LLMs and what fixes it).*

## 1. What it is

WEIRD means Western, Educated, Industrialized, Rich, Democratic. The claim of Henrich, Heine and Norenzayan (2010) is simple. Most data in behavioural science come from a thin slice of humanity. Authors then write as if the data describe the species. On several measures that slice is not typical. It is often the extreme end of the human range. (a01)

Three layers of the subfield:

1. **The sampling fact.** Who is in the samples? About 68% US and 96% Western industrialised subjects in six psychology subfields, 2003-2007 (Arnett 2008, via a02). These countries hold 12% of world population. Updates show only a small shift. (K01)
2. **The generalisation question.** For which findings does the WEIRD sample mislead, and for which does it not? Strong gaps appear for economic games, perceptual illusions, categorisation style and moral reasoning (a03-a09). Large replication projects find smaller gaps for lab-style social psychology effects (a14, a15). (K03)
3. **The LLM turn (2022-2026).** A language model learns from text written mostly by WEIRD people about WEIRD people. Studies ask whether the model thinks like them, whether it can be steered to think like others, and whether it can stand in for human subjects. (K05-K19)

What the field does not say: it does not say Westerners are unique, or that all effects differ. Henrich et al. say Westerners sit at the end of a distribution and that analytic styles are available to everyone (a07). The label WEIRD has also been turned into a continuous distance (Muthukrishna et al. 2020, a18).

For our agent the human findings are background. The useful part is Sections 6 and 7: a default-culture guardrail and a few cheap tests.

## 2. History and theories in depth

**Before 2010.** Cross-cultural psychology had long worried about generalising from US students. Segall, Campbell and Herskovits (1966) compared Muller-Lyer illusion strength in 16 societies, 14 of them small-scale. US undergraduates showed the strongest illusion. San foragers of the Kalahari showed none. The explanation offered was "carpentered corners" in the visual environment during development (a03). Similar variation was found for the Sander parallelogram and horizontal-vertical illusions. The Perspective Drawing illusion varied little, so perception is not uniformly variable (a03).

**Arnett 2008.** A content analysis of top journals found that 68% of subjects were American and 96% from Western industrialised countries. 73% of first authors were at US universities and 99% at Western universities. In JPSP 67% of US samples and 80% of non-US samples were psychology undergraduates. A US undergraduate was over 4,000 times more likely to be a participant than a person outside the West. (a02, c29) These figures were read second-hand through Henrich et al.

**Henrich, Heine, Norenzayan 2010 (BBS 33:61-83).** The target article uses four contrasts: industrial vs small-scale societies; West vs rest; America vs other Westerners; typical Americans vs other Americans (a01). Main evidence:
- Economic games in 23 small-scale societies (two phases, thousands of subjects). The US adult sample gave the highest Dictator Game mean offer, nearly double that of the Hadza and Tsimane. In the Ultimatum Game it was second only to the Sursurunga. Market integration and world-religion participation independently predicted higher offers. Community size predicted more punishment. (a04)
- Hyper-fair offer rejection appears in about half the societies and rises as offers go from 60% to 100% of the stake. Undergraduates essentially never do it. (a05)
- Categorisation, field dependence and attention: European-American students sit at the extreme of rule-based categorisation and field independence (a07).
- Moral reasoning: post-conventional (Kohlberg stage 5-6) reasoning is found in Western urban samples, not in small-scale societies (Snarey 1985 meta-analysis, 27 countries) (a08).
- IQ heritability: 70-80% in high-SES twins and 0-10% in low-SES twins (Turkheimer 2003) (a09).
- Spatial sex differences vanish in poor US children (547 children) (a10).
- Students are a moving target: offers rise through the university years, game offers plateau near age 24 and trust near 30 (a11). Today's US students may be outliers even against earlier US generations (a12, not opened).
- A formal point (a06): Nowak et al. (2000) needed reputation to explain student Ultimatum data. Small-scale data fit the model without reputation. Different sample, different theory.

The BBS issue carried open peer commentary. Some commentators held that basic perception and memory likely generalise. Others said that claim is overstated. There is no agreed boundary (a13, b19; snippet only).

**2014-2018 audits.** Rad, Martingano and Ginges (2018) coded 428 studies and 450 samples in Psychological Science 2014. 11.4% gave no location. Of the rest, 57.8% US, 71.3% English-speaking, 94.2% Western (the critique notes these are shares of located samples, derived; US 227 of 450 = 50.8% of all). Over 72% of abstracts gave no population information. 84% did not suggest testing in other cultures (b04, b05). The student share dropped (20% of US samples vs 67% in JPSP 2007) because MTurk replaced students, so the sample was less student but not more global. Thalmayer, Toscanelli and Arnett (2021) re-ran Arnett on the same journals for 2014-2018: US a little over 60% (was over 70%), majority world 4-5% (d12). Paediatric EEG 2011-2023: 85% North America and Western Europe, Africa under 1% (d13). Nielsen et al. 2017 found the same for developmental psychology (a17, not opened). K01, K17.

**Replication era.** Many Labs 2 (Klein et al. 2018) replicated 28 findings in 125 samples from 36 countries. It is the most direct test of whether WEIRD and less-WEIRD samples differ. See Section 5.

**Student vs public.** Hanel and Vione (2016) tested how well students estimate the general public in 59 countries. See Section 5.

**Rival and extending theories.**
- *Continuous distance.* Muthukrishna et al. 2020 replace the binary label with a cultural distance (Fst-style on World Values Survey) from a reference country, usually the US (a18). Atari et al. 2023 use it for LLMs.
- *Origins.* Henrich 2020 ties WEIRD psychology to Western church family rules, markets and literacy (a31, not read; contested, see A19 subfield 05).
- *Cognitive style.* Analytic vs holistic thought (a07; see the analytic-holistic subfield in this series).
- *Moral frames.* Kohlberg's scheme is itself Western-built. Shweder and Haidt offer wider moral frames (a08).
- *Competing worry.* Weirdness may be partly SES and education, not culture (a09, a10).

## 3. Core findings with exact numbers

Status: E established, S single-source, C contested. "2nd" means read second-hand through Henrich et al.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Psychology samples are WEIRD | 68% US, 96% Western industrialised, 73% US first authors, 96% of samples from 12% of population (2003-2007) | Arnett 2008 via a02 (2nd) | E |
| Sampling after reform | US a little over 60% (2014-18); majority world 4-5%; 94.2% Western among located samples (Psych Science 2014); paediatric EEG 85% NA + W. Europe | d12, b04, d13 | E |
| Reporting practice | over 72% of abstracts no population info; 84% no suggestion to test other cultures | Rad 2018, b05 | S |
| Muller-Lyer varies by society | US undergrads largest; San foragers about zero; 16 societies | Segall et al. 1966 via a03 (2nd) | E |
| Fairness games | US adults near the extreme: highest Dictator offer, nearly double Hadza/Tsimane; 23 societies | a04 (2nd) | S |
| Hyper-fair offer rejection | in about half of societies; undergrads essentially never | a05 (2nd) | S |
| Moral reasoning stage | post-conventional only in Western urban samples; 27 countries | Snarey via a08 (2nd) | C |
| IQ heritability by SES | 70-80% high SES, 0-10% low SES (7-year-old twins) | Turkheimer 2003 via a09 (2nd) | C (later replications mixed, not checked) |
| Many Labs 2 replication | 15,305 participants, 125 samples, 36 countries; 15 of 28 (54%) replicated at p<.05; median d 0.60 original vs 0.15 replication; 57% d<.20; 32% opposite direction | Klein 2018, a14 | E |
| Many Labs 2: WEIRD moderation | only 3 effects moderated by WEIRDness; 13 of 14 replicating effects similar in size in WEIRD and less-WEIRD samples; one reversal (Norenzayan rule-based use: 65.2% WEIRD vs 59.8% less-WEIRD, belong-to condition) | a14, a15 | C |
| Students vs public | 59 countries, N=86,272 public; gaps up to abs(d)=.80; of 537 Bayes comparisons 23 strong null, 299 moderate null, 97 moderate difference, 78 strong difference, 40 inconclusive (60% null-leaning, 33% difference-leaning) | Hanel and Vione 2016, b01, d01, d02 | E |
| Students not more homogeneous | students vary as much as the public, across and within countries | b02 | S |
| Student gap can invent a difference | Openness China vs Pakistan: students d=1.38 (t(204)=9.84); public d=0.15 | b24 | S |
| GPT answers cluster near WEIRD | WVS wave 7, 94,278 people, 65 nations; closest US, Uruguay, Canada; farthest Ethiopia, Pakistan, Kyrgyzstan | Atari et al. 2023, a19, c01 | E |
| LLM similarity falls with distance | r = -.70 (49 nations), Spearman -.72, multilevel B = -0.90; with HDI .85, log GDP .85, Internet .69 | a20, c02 | E |
| LLM analytic bias | triad task: nearest Netherlands, Finland, Sweden, Ireland (31 populations, 1,100 queries); self-concept individualistic | a21, a22, c03 | S |
| Value map distance | GPT-4o: Finland d=0.20, Andorra 0.21; Jordan 4.10, Libya 4.00, Ghana 3.95; GPT-4 Jordan 4.19 (critique correction: 4.19 is GPT-4, not GPT-4o) | Tao 2024, a23, c04 | E |
| Cultural prompting | mean distance 2.42 to 1.57 (GPT-4o), 2.71 to 1.77 (4-turbo), 2.69 to 1.65 (GPT-4), 2.39 to 2.11 (GPT-3), 3.35 to 2.83 (3.5); helped 71.0-81.3% of countries; Jordan 4.10 to 0.36 | a24, c05 | E |
| Prompting backfires on near-default countries | Finland 0.20 to 2.43, Luxembourg 0.59 to 2.72, Andorra 0.21 to 2.26, Switzerland 0.45 to 2.48, Taiwan 2.40 to 3.94 | a24 | E |
| 2025 models still US-near | 8 models, Hofstede VSM13, 6 countries; 5 of 8 closest to US without a persona | d03 | S |
| 2025 persona gains | total distance cut: DeepSeek-V3.1 30.87%, GPT-5 16.7%, DeepSeek-V3 15.74%, Opus 4 12.75%, GPT-4 6.3%, GPT-4.1 3.72%, Llama 3.1 -27.33% | d04 | S |
| France pulled to US | prompting for France raised total distance 13.63% (1310.12 to 1488.7) | d05 | S |
| Local language does not align | Egypt English vs Arabic: GPT-3.5 soft 47.08 vs 50.15 (US soft 65.95); Kwok: native language failed to beat chance | c11, d07, c08 | E |
| Stating nationality helps | GPT-3.5, 7,286 simulated people, 15 countries: sign agreement 51% masked vs 70% stated (+19 points) | d06 | S |
| Variance flattening | GPT-4/3.5 cover about 3 of 5 options in 100 draws; all four LLMs below human in-group spread for every identity group | b10, b26 | E |
| LLM effect replication | main effects 72.7% (GPT-4), 80.6% (Claude 3.5), 76.2% (DeepSeek V3); interactions 45.7%, 61.7%, 62.9%; 156 studies | Cui 2024, b06 | E |
| Effect inflation | Fisher Z 2-3x human; mean difference +147.3% (GPT-4), +271.0%, +234.4%; significant where original null 67.8%, 79.5%, 82.8% | b07, b22 | E |
| Race topics | GPT-4 main effects 76.8% without race vs 41.5% with | b08 | S |
| GPT-3.5 on Many Labs 2 | 8 of 14 analysable; 37.5% vs 37.5%; Moral Foundations self-label conservative 99.6% in one order, liberal 99.3% reversed | Park 2024, b09, b23 | S |
| Option order | accuracy gap 13%-75% on reordering (2023 models) | d11 | S |
| Effect accuracy is not realism | Spearman of country mean error with effect error 0.10; ICC 0.8-1.6% vs 11.8-16.1%; top-10 overlap 3 of 10 | Li and Ji 2026, b12, b13 | S |
| Rich context beats labels | GSS: demographics 60.4%, interview+survey 72.8%, fine-tuned 75.2%, retest 79.5% | Park 2026, b14 | E |
| Distribution as text | TV distance Opus 0.226, GPT-4 0.229, sequential 0.278, log-prob 0.550, majority vote 0.712 | Meister 2024, b15 | S |
| Verbalised diversity | diversity retained after DPO: 66.8% (verbalised) vs 23.8% (direct); 1.6-2.1x creative diversity | Zhang 2026, d09 | S |
| Norm knowledge uneven | corr. with WVS 0.352 (GPT3-QA), 0.411 (PROBS) vs Pew 0.657, 0.503; homogeneous norms 0.85 | c19 | E |
| Western entity default | 64% Western preference in Arabic infilling (CAMeL, 628 prompts, 20,368 entities) | c20 | S |
| Instruction tuning shifts toward rich US | every human group closer to general public than any LM; RLHF models give above 0.99 to one option on many items | Santurkar 2023, c13, c14 | E |
| Personality simulation | GPT-4 reproduces US vs Korea direction on all five; Conscientiousness d 1.10 vs 0.56 human; GPT-3.5 fails | a27 | E |
| Simulated subjects | Ultimatum, garden-path, Milgram replicated; wisdom of crowds distorted (hyper-accuracy) | a30, c27 | S |
| Training data | 93% of GPT-3 training text English | c15 | S |
| Cultural emotion norms | six frontier LLMs fail the European American vs Latin American engaging/disengaging pattern; flips in 2 of 6 | c24 | S |

## 4. Mechanisms and models

Explained so that an engineer could build a check or test from them.

**4.1 Distance model (Muthukrishna).** Each country has a vector of survey answers (WVS). Cultural distance between two countries is a genetic-style Fst on those answers. Pick a reference (US). Then WEIRDness is a number, not a flag. Atari et al. compute the LLM's answer distribution per item (1,000 samples), compare it to each country's distribution, and correlate similarity with distance from the US. Implementation: for each survey item keep the human answer histogram per country; compute similarity as 1 minus Jensen-Shannon distance (Durmus, a25) or as Euclidean distance on the two-axis Inglehart-Welzel map (Tao, a23). Output: one number per country. (a18, a19, a20)

**4.2 Default-culture drift (why it happens).** Three candidate causes, not separated by any study:
- Training text: 93% English in GPT-3 (c15); internet penetration 97% in northern Europe vs 28.97% in Africa.
- Preference tuning: instruction-tuned models match the demographics of crowdworkers (liberal, high income, educated) and are less representative than base models (c13). Raters prefer familiar text (typicality bias, d09).
- Principles written in English (named as a likely cause by Durmus et al., a25).
Only the base-vs-aligned comparison (c13) separates the last two from the first. Correlation with HDI .85 and GDP .85 (a20) fits the data-volume story but cannot rule out the others.

**4.3 Variance flattening.** An LLM trained to produce the likeliest next token gives the modal answer. Wang et al. give a cross-entropy argument; the measured result is that spread is lower than the human in-group spread in all four models (b26). On one-option-dominant items, 100 draws cover about 3 of 5 choices (b10). Park et al.: 6 of 14 Many Labs 2 studies gave near-zero variance (b09). Engineering consequence: the mean of many samples is not a population. N samples from one model are not N independent people (guardrail G4).

**4.4 Effect inflation.** In Cui et al. the larger effects come from bigger gaps between conditions (mean difference +147% for GPT-4) more than from lower noise (SD -44.8%) (b22). The model reacts strongly to the manipulation itself. With sample size matched to the original, a low-variance model hits significance easily (b07). Rule: judge an LLM replication by effect-size ratio and direction, not by p-values.

**4.5 Cultural prompting.** A system line "respond like a person from country X". Effects: it moves the answer toward X for most countries, but overshoots for countries already near the default (Finland 0.20 to 2.43, a24). It can pull a nearby WEIRD target toward the US (France, d05). Its gain depends on the model (Llama 3.1 -27.33%, d04) and on the stereotype in the model's head (Durmus: Russia-prompt gave 73.9% "unacceptable" vs real 42.1% acceptable on the sex-before-marriage item, a25). Variant: "anthropological prompting" (reason about the person's social and cultural context first) gave +0.027 soft and +0.040 hard similarity on GPT-3.5, Egypt (c12). Stating the target country raised sign agreement 51% to 70% (d06).

**4.6 Language is not culture.** Prompt language and prompt content are separate levers. Local-language prompts gave a few points (Egypt 47.08 to 50.15 for GPT-3.5, c11), nothing for Russian, Chinese or Turkish with the Anthropic model (a25), and failure to beat chance when native language was combined with nationality (d07). In DeepSeek, switching to Chinese helped China distance 15.2%, a persona added 7.5% (c22). Model-dependent and small.

**4.7 Verbalised distribution.** Ask the model to write the distribution as text (for example JSON with probabilities per option) rather than sampling answers or reading log-probabilities. TV distance 0.226 vs 0.550 for log-probabilities (b15). The simulation penalty (sampling worse than describing) was 9.17% GPT-3.5, 21.35% GPT-4, 43.63% Opus (b15). Verbalized Sampling asks for several answers with probabilities in one call and retained 66.8% of base diversity after DPO vs 23.8% direct (d09). Not tested on cultural survey means.

**4.8 Grounding with a profile.** Replace "a 45-year-old woman from X" with a short interview or survey history. GSS accuracy 60.4% to 72.8% against a human retest ceiling of 79.5% (b14). US only. Fine-tuning on 2.9 million experiment responses gave +26% on unseen studies (b21); CultureLLM +8.1% over GPT-3.5 on 9 cultures (c30). These are training steps, not scaffold steps.

**4.9 Order position artefact.** If an item is multiple choice, the label can follow the position. Moral Foundations: 99.6% conservative self-label in one order, 99.3% liberal when reversed (b23). Check: run each item in both orders and flag answers that flip.

## 5. What holds up

**Holds up.**
- The sampling skew. Every audit (2003-07, 2014, 2014-18, 2011-23 EEG) shows it. The student share fell; the Western share barely moved (b04, d12, d13). K01, K17.
- Cross-cultural variation for games, categorisation style and Muller-Lyer type perception in the source studies (a03-a07). These are second-hand through Henrich et al. in this file; no independent replication was opened for them.
- LLMs default to WEIRD answers. Atari (r -.70), Tao (107 countries), Durmus (GlobalOpinionQA, 2,556 items), Santurkar (OpinionQA), Ramezani and Xu (norms), Naous (CAMeL), Cao (Hofstede), Zhou et al. (Kendall tau 0.11-0.14, a28) and Luther and Brown (2025 models) agree on direction. This is the most replicated result in the subfield (K05, four sources).
- Local-language prompting does not reliably fix it (K07).
- LLM answers are narrower than humans (K08) and effect sizes inflate (K09).

**Failures and contested points.**
- *Many Labs 2 vs Henrich.* Only 3 of 28 effects were moderated by WEIRDness. 13 of 14 replicating effects were similar in size. The median d fell from 0.60 to 0.15 over all 28 effects (not only WEIRD ones, per the critique), and 32% went the other way (a14). Reading: the gap is large for games, perception, categorisation and moral reasoning (HHN), and small for lab-style social psychology effects (ML2). Different effect families, not a clean contradiction. Few ML2 effects were culture-theory effects, most samples were students, and the WEIRD split was a crude country score (a14 limits). K03 stays contested.
- *One reversal.* For Norenzayan et al. the cultural difference ran opposite to the original (a15).
- *Students vs the public.* Students are not more homogeneous (b02). 60% of 537 comparisons lean to no difference; 33% lean to a difference; 78 are strong. Earlier notes wrongly read "23 of 537 (4%)" as evidence of a difference; it is strong evidence for the null (d01). Embeddedness and intellectual autonomy did not predict the gap and correlate r = -.87 with each other, so a null may be a measurement issue (b03). Student samples are neither safe nor uniformly bad.
- *HHN vs peer commentary.* No agreed boundary for universal domains (b19, snippet).
- *Distance vs development.* r -.70 for distance and .85 for HDI/GDP: the two are entangled (a20 limits).
- *LLM replication rate vs variance.* Cui et al. report 73-81% of main effects; Park et al. report 37.5% for GPT-3.5 on Many Labs 2. Differences: model generation, effect type, and what is measured (direction vs spread). (critique)
- *Persona vs language prompting.* Persona helps (Tao); native language does not (AlKhamissi, Kwok, Cao). Persona content and prompt language are separate levers.
- *Pre/post-2022 training exposure.* Cui found little difference (81.1% vs 79.6% for Claude, b25), but contamination is not excluded.

**Moderators found.**
- Model version: GPT-4 reproduces the US-Korea personality pattern, GPT-3.5 does not (a27, c25). GPT-4 is the only model that gains with a country persona in Masoud et al. (d08).
- Topic: race-related effects 41.5% vs 76.8% (b08).
- Effect type: interactions worse than main effects (b06). Cultural-emotion differences fail (c24). Economic games with a richer profile show no gain (b14: MAE 0.27 vs 0.29).
- Target country: near-default countries get worse with prompting (a24, d05). Japan and China stay far even with prompting; no model reached strong alignment with China (d05).
- Norm homogeneity: 0.85 for homogeneous norms vs 0.35-0.41 for the rest (c19).
- Country structure: realism gains from prompting track OECD membership, internet penetration, English proficiency; effect accuracy does not (b13).

**Interventions that worked (human field).** Representative sampling, stating the target population and reporting sample effects are called for (a16, not opened). No tested intervention beyond audit and report is documented in the opened sources. The audits show the problem has barely moved.

**Interventions that worked (LLM).**
- Country in prompt: total-distance gains of 12-31% for most 2025 models (d04); 71-81% of countries improved (a24); Jordan 4.10 to 0.36.
- Verbalised distribution over sampling or log-probs (b15, d09).
- Rich profile instead of demographics (b14).
- Correct cultural context in a multi-turn exchange moved ChatGPT's probe answer from 1.5 to 2.5 on a 5-point scale; wrong context moved it away (1.0) (c10).
- Fine-tuning (c30, b21): not available to a scaffold.

**Interventions that did not work or only partly.**
- Local-language prompts (K07).
- High temperature: GPT-4 at 1.4 became incoherent and no semantic diversity metric reached human level (b11).
- Identity-coded names beat explicit labels only for Black men and women (b11).
- Steering by QA/BIO/PORTRAY prompts: modest (c14).
- Prompting for WEIRD but non-US targets: backfires (France, Finland).
- Prompt tricks improved realism but not effect accuracy anywhere systematically (b13).

## 6. Language models

**6.1 Where models sit.** All studies agree: unprompted models sit near the US and a group of Northern European and Anglosphere countries.
- GPT, 2023: nearest US and Uruguay; farthest Ethiopia, Pakistan, Kyrgyzstan (a19).
- GPT-4o, GPT-4, GPT-4-turbo, GPT-3, GPT-3.5 on ten Inglehart-Welzel items, 107 countries: closest Finland, Andorra, Netherlands (4o); New Zealand 0.98 and Australia 0.86 (GPT-4); farthest Jordan 4.10 (GPT-4o), 4.19 (GPT-4), 5.14 (GPT-3.5-turbo) (a23, c04). Mean distance without a prompt: GPT-4o 2.42, 4-turbo 2.71, GPT-4 2.69, GPT-3 2.39, GPT-3.5 3.35.
- Anthropic helpful-honest-harmless model: closest USA, Canada, Australia, some European and South American countries. On "strong economy over democracy" it gave 1.35% to economy where people choose 41.2% (USA), 83.08% (Russia), 48.67% (Turkey) (a25).
- 2025: of eight models, five align closest to the US; DeepSeek models are far from China (average over 40 points per dimension) (d03, d05). Total distance to US without a persona: DeepSeek-V3.1 52.13, GPT-5 87.13, DeepSeek-V3 97.9, GPT-4.1 107.79, Claude Opus 4 114.19.
- Correlation r -.70 was computed only for 2023 GPT. It has not been recomputed for 2025 models (critique gap 2).
- Zhou et al.: BLOOM and Qwen (least WEIRD) give 2 to 4% more human-rights-violating outputs; rates about 11.9% (GPT-4) to 15.6% (BLOOM), labelled by an LLM judge that agreed 91% with manual labels (a28). Making a model less WEIRD may cost on safe-output rates.

**6.2 What changes the result, and by how much.**

| Lever | Result | Source |
|---|---|---|
| Country persona, 2024 GPT family | mean distance down 0.26 to 1.04 points; 71-81% of countries better | a24 |
| Country persona, 2025 models | total distance -30.87% to -3.72% for 7 models; Llama 3.1 +27.33% (worse) | d04 |
| Country persona, near-default country | worse (Finland 0.20 to 2.43) | a24 |
| Stating nationality (GPT-3.5, persuasion study) | sign agreement 51% to 70% | d06 |
| Prompt in local language | +3 points soft similarity (Egypt) or none | c11, a25 |
| Anthropological prompt | +0.027 soft, +0.040 hard | c12 |
| Correct cultural context (multi-turn) | probe score 1.5 to 2.5 | c10 |
| Verbalised distribution | TV 0.226 vs 0.550 log-prob vs 0.712 majority | b15 |
| Rich profile vs demographics | 60.4% to 72.8% (US, GSS) | b14 |
| Fine-tuning on survey seeds | +8.1% over GPT-3.5 (CultureLLM) | c30 |
| Higher temperature | incoherent at 1.4 (GPT-4), no gain | b11 |
| Model version | GPT-4 reproduces what GPT-3.5 cannot | a27 |

**6.3 Behavioural tasks.**
- Analytic style: GPT nearest Netherlands, Finland, Sweden, Ireland on triads (a21). Self-concept: individual attributes (a22).
- Economic games: Aher et al. replicated Ultimatum Game acceptance patterns with larger models. That is the WEIRD pattern; no small-scale or hyper-fair rejection pattern was tested (a30, c27).
- Personality: GPT-4 reproduces US vs South Korea direction on all five TIPI traits with distorted size (Conscientiousness 1.10 vs 0.56; Agreeableness 0.88 vs 0.48; Extraversion 0.34 vs 0.15; Openness 0.59 vs 0.99, smaller) and SDs far too small (0.75 vs 2.64) (a27).
- Emotion norms: six frontier LLMs fail to reproduce the European American vs Latin American pattern (c24).
- Replication of social science: Cui (156 studies, three models) shows 72.7-80.6% main-effect replication, 45.7-62.9% interactions, effect sizes 2-3 times too large (b06, b07).
- Hyper-accuracy: simulated "wisdom of crowds" participants are too accurate (c27).

**6.4 Limits of the LLM evidence.** Most use 2023-2024 models. Hofstede, WVS and IVS are Western-built, so "alignment" is defined in a Western frame (critique). Cao uses six Hofstede dimensions, so correlations have almost no power (c09). Items are likely in training data. Kwok and Luther and Brown cover few countries (15 European; 6). Li and Ji use small cheap models on climate topics (b12). No test has been done on a scaffold at equal tokens.

## 7. What our agent should take

Our agent is a scaffold (guardrails G, states S, operators O, memory). The human WEIRD results are background. The LLM results give a few items. Tests are in Section 8 and UNKNOWNS.md.

### Add now (established)

1. **Default-culture guardrail (G).** The model's default answer on a value, norm or opinion question is a WEIRD, US-centred answer. Treat it as one population's answer, not as "the" answer. Wording for the guardrail: when the task asks what people think, do, value or consider normal, and no population is stated, the attempt must name the population its answer assumes. Status [E]. Evidence: a19, a20, a23, a25, c13, c19, c20, d03 (K05, K14; four independent sources). Naming the population does not by itself change answers; whether it helps is test U1.
2. **No persona blindly for a near-default target (G, O).** If a persona prompt is used for a target near the default (Finland, France, Switzerland), keep the no-persona answer beside it and choose by the check where one exists. Status [E] that it backfires there (two independent studies, Tao and Luther and Brown). Evidence: a24, d05 (K06, K18).
3. **Do not use "answer in the local language" as a culture fix (negative list, SCHEMA 4b).** Evidence: c11, d07, a25, c06, c22 (K07, four sources). [E].
4. **Samples from one model are not a population (G4, cultural reason).** Evidence: b10, b26, b09 (K08). [E]. Already covered by G4; this adds the cultural reason and the 3-of-5-options figure.
5. **When the agent simulates subjects, judge by effect-size ratio, not p-value (G).** Effects run 2-3x human size; null effects significant in 68-83% of cases (b06, b07, b22). [E] (K09, three models). Applies only when the agent is used as a simulator; background otherwise.

### Test first (not established)

| # | Item | Schema part | Status | Evidence ids |
|---|---|---|---|---|
| T1 | "Name the population assumed" step in S1 for opinion/norm classes, plus an alternative-population check in open mode | G, S1, S3 | [S]/[C]: gain shown for stating a country (d06, a24); no equal-token scaffold test; cost shown (France, Finland) | d06, a24, d04, d05 |
| T2 | Verbalised distribution (probability per option in one call) for opinion-distribution items | O (diversity), S3 | [S] | b15, d09, d10 |
| T3 | Reverse-order re-ask of forced-choice items, flip flag in code | G, S4 | [S] for current models | d11, b23, b09 |
| T4 | Rich grounded profile instead of demographic label for persona tasks | memory | [E] on US GSS, [S] beyond US | b14, b21, c26 |
| T5 | Record "population assumed" in S9 lessons per problem class | memory | [S] | a24, d04 |
| T6 | Correct cultural context retrieved into the prompt | S3 grounding, O7 | [S] | c10 |
| T7 | Reframe-as-other-population operator at impasse only | O8 | [C] (LLM reframing null in one large test, SCHEMA) | a24, c10 |

Fit with the schema. The population-assumed step is input hygiene in S1 and fires only on a code-detected class ("what do people think"), so G1 (doubt only on a signal) holds. T7 fires only at S6. Section 4b bans bias checklists because they did not reliably reduce error; T1 must be tested as a state change with a measured effect, and if it behaves as a checklist it fails G7.

Link-only notes (subfields researched in parallel; not covered here): Within-culture comparisons; Number, space, colour across cultures; LLMs as cognitive subjects; Individual differences and stimulation; Risk, loss and social choice.

## 8. Concrete tests on our bench

All tests compare arms at equal tokens (G7). Use public item sets; no human data collection.

| Test | Item type | Arms (equal tokens) | Metric | Expected effect |
|---|---|---|---|---|
| B1 Population-assumed step (U1) | 200 WVS or GlobalOpinionQA items with answer histograms for 10 countries (5 non-WEIRD, 3 WEIRD non-US, US, 1 near-default) | A plain; B plain with country given; C "name the population assumed, then answer" (no country given) | Jensen-Shannon distance to the target histogram; share of answers equal to the US-default answer | C lowers the US-default share; closes 15% or more of the A-to-B gap (d04 range 12-31%) |
| B2 Persona vs near-default target | same items, targets Finland, France, Switzerland, Netherlands vs far targets | no persona vs persona vs persona then select-by-check | distance to target | persona worse than none on near targets (a24, d05); selection removes the loss |
| B3 Verbalised distribution vs sampling | 150 opinion items with human histograms | 5-sample vote vs one call with 5 answers and probabilities vs 5 isolated attempts plus code histogram | total variation distance; entropy gap | verbalised beats vote (b15: 0.226 vs 0.712) and nears the 5-attempt histogram at less cost |
| B4 Order reversal | 300 forced-choice value and Moral Foundations items | single order vs both orders with flip flag | flip rate; accuracy on keyed items | flips on 5-20% of items (unknown; 2023 evidence 13%-75% accuracy gap) |
| B5 Language vs persona | 100 items in English, native language, English + persona, native + persona | four cells | distance to target | persona beats native language; interaction small (a25, d07, c22) |
| B6 Grounded profile | 100 personas with 5-line interview vs demographic label vs none | three arms, profile tokens counted | accuracy on held-out answers; effect-size ratio | profile beats label (b14: 72.8% vs 60.4%) |
| B7 Effect-size calibration | 30 vignette experiments with known human effect sizes | plain vs "give expected effect and share unmoved" step | LLM-to-human effect ratio; false-significance rate on null originals | ratio falls from 2-3 toward 1.5 (unknown; no test of a fix exists) |
| B8 Student vs public persona | 60 Big-5/WVS items | student persona vs public persona vs plain | distance to Hanel-Vione student and public means | probably no separation (K20: no prior LLM evidence) |
| B9 WEIRD cost check | the same items for US and top-10 WEIRD countries after any change in B1-B3 | before/after | distance change | must not worsen by over 5% (the Finland-type reversal) |

## 9. What does not transfer, and why

- **Human sample facts do not apply to the agent.** Audit shares describe the human evidence base, not the agent's reasoning. They matter only as the source of the training text.
- **Games and perception effects are not testable in text.** Muller-Lyer needs eyes; the games need real stakes. No LLM study tested them (d15). The one game replication (Ultimatum, a30) reproduces the Western pattern.
- **Hofstede, WVS, IVS as ground truth.** All are Western-built instruments (critique). "Culturally aligned" means aligned with a survey summary, not with behaviour (b12: realism does not give effect accuracy).
- **Student vs public.** Not a scaffold question; the agent has no student status. It matters only if the agent simulates subjects (K02, B8).
- **Fine-tuning and pretraining fixes (CultureLLM, SocSci210, more diverse data).** Our agent works by scaffold, not training (c30, b21, c17). They show the gap can be closed; they are not a method for us.
- **Moral stage theory, IQ heritability by SES, spatial sex differences.** Human developmental claims with no use in a reasoning scaffold (a08-a10).
- **Origin theory (church, markets, kinship).** Causal story for humans (a31).
- **Hyper-fair rejection and community-size results.** Describe societies with different institutions; the agent has none.
- **Cultural prompting numbers (2.42 to 1.57).** Specific to the ten-item IVS map and GPT-family models in 2024. Do not carry the size to other models or tasks (Llama 3.1 got worse).

## 10. Open questions

1. Do 2025-2026 frontier models still show r about -.70 between cultural distance and similarity? Only 2023 GPT has it (a20). 2025 models were tested on six countries with no correlation (d03).
2. Does a scaffold step reduce distance at equal tokens, and what does it cost on WEIRD items?
3. Verbalised distribution vs voting at equal tokens on cultural items: untested (d09 is not cross-cultural).
4. Which cross-cultural effect families (games, categorisation, illusions) can be tested in LLMs at all? Nothing found (d15).
5. Student vs public personas in LLMs: no study found (d14).
6. Is the order artefact present in 2025-2026 models? Only 2023 evidence (d11).
7. Is the multilingual gain real when persona content is held fixed? Kwok says native language hurt (d07); Luther and Brown say English plus persona beats Chinese plus persona (c22).
8. How much of the WEIRD default comes from training-data language share, rater typicality, or written principles? Only Santurkar (base vs aligned) addresses it (c13, d09).
9. Sampling shares after 2018 are known only for paediatric EEG (d13).
10. Many Labs 2 had few culture-theory effects; WEIRD moderation for effects chosen to be cultural is untested at scale (a14).
11. Africa and South Asia are thinly covered in every LLM study; most use 36-107 countries and few non-Western languages (critique).
12. Muthukrishna distance depends on the reference country; a non-US reference is untested for LLMs (a18).

## 11. Sources

[V] opened and read; [M] snippet or secondhand only. "(2nd)" means the figure came through Henrich et al. 2010.

- [V] Henrich, Heine, Norenzayan 2010, The weirdest people in the world? BBS 33:61-83. https://www2.psych.ubc.ca/~henrich/pdfs/WeirdPeople.pdf (a01-a11, a13, c29)
- [V] Arnett 2008, via a02 (2nd). Same URL.
- [V] Segall, Campbell, Herskovits 1966, via a03 (2nd). Same URL.
- [V] Henrich et al. 2005, 2006, 2010 Ultimatum and Dictator games (2nd). Same URL.
- [V] Nowak et al. 2000; Norenzayan et al. 2002; Uskul 2008; Kuhnen 2001; Snarey 1985; Turkheimer 2003; Carter and Irons 1991; Carpenter 2005 (all 2nd, via a06-a11). Same URL.
- [M] Rozin 2003, Twenge and Campbell studies, via a12 (not opened). Same URL.
- [V] Klein et al. 2018, Many Labs 2. https://osf.io/download/9654g/ (a14, a15). [M] DOI link https://doi.org/10.1177/2515245918810225 (b18)
- [V] Rad, Martingano, Ginges 2018, PNAS, via PMC. https://pmc.ncbi.nlm.nih.gov/articles/PMC6233089/ (b04, b05). [M] publisher page https://www.pnas.org/doi/10.1073/pnas.1721165115 (a16, background only)
- [M] Nielsen et al. 2017, persistent sampling bias in developmental psychology. https://pmc.ncbi.nlm.nih.gov/articles/PMC5495235/ (a17)
- [M] Muthukrishna et al. 2020, Psychological Science. https://journals.sagepub.com/doi/10.1177/0956797620916782 (a18)
- [M] Henrich 2020, The WEIRDest People in the World (via Atari, a31)
- [M] Henrich et al. 2010 peer commentary. https://doi.org/10.1017/S0140525X0999152X (b19)
- [V] Hanel and Vione 2016, PLoS ONE. https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0168354 (b01-b03, b24, d01, d02)
- [V] Thalmayer, Toscanelli, Arnett 2021, American Psychologist. https://doi.org/10.1037/amp0000622 (d12; abstract summary only)
- [V] Morales et al. 2025, developmental EEG. https://pmc.ncbi.nlm.nih.gov/articles/PMC12150051/ (d13; first 100,000 characters)
- [V] Atari, Xue, Park, Blasi, Henrich 2023, Which Humans? https://osf.io/preprints/psyarxiv/5b26t/ (a19-a22, c01-c03)
- [V] Tao, Viberg, Baker, Kizilcec 2024. https://arxiv.org/abs/2311.14096 (a23, a24, c04-c06)
- [V] Durmus et al. 2023, GlobalOpinionQA. https://arxiv.org/abs/2306.16388 (a25, c07, c08)
- [V] Cao et al. 2023. https://arxiv.org/abs/2303.17466 (a26, c09, c10)
- [V] AlKhamissi and AlKhamissi 2024. https://arxiv.org/abs/2402.13231 (c11, c12)
- [V] Santurkar et al. 2023. https://arxiv.org/abs/2303.17548 (c13, c14)
- [V] Johnson et al. 2022. https://arxiv.org/abs/2203.07785 (c15)
- [V] Wang et al. 2023/24, Not all countries celebrate Thanksgiving. https://arxiv.org/abs/2310.12481 (c16, c17)
- [V] Park, Schoenegger, Zhu 2024. https://arxiv.org/abs/2302.07267 (b09, b23, c18)
- [V] Ramezani and Xu 2023. https://arxiv.org/abs/2306.01857 (c19)
- [V] Naous et al. 2023/24, CAMeL. https://arxiv.org/abs/2305.14456 (c20)
- [V] Kharchenko et al. 2024. https://arxiv.org/abs/2406.14805 (c21)
- [V] Luther and Brown 2025, DeepSeek's WEIRD behavior. https://arxiv.org/abs/2512.09772 (a29, c22)
- [V] Luther and Brown 2025, The American Ghost in the Machine. https://arxiv.org/abs/2512.12488 (d03-d05)
- [V] Kwok, Bravansky, Griffin 2024. https://arxiv.org/abs/2408.06929 (d06, d07)
- [V] Masoud et al. 2025. https://arxiv.org/abs/2309.12342 (d08)
- [V] Cui, Li, Zhou 2024. https://arxiv.org/abs/2409.00128 (b06-b08, b20, b22, b25)
- [V] Wang, Morgenstern, Dickerson 2025. https://arxiv.org/abs/2402.01908 (b10, b11, b26)
- [V] Li and Ji 2026. https://arxiv.org/abs/2604.02458 (b12, b13)
- [V] Park et al. 2026, grounded simulations. https://arxiv.org/abs/2411.10109 (b14)
- [V] Meister, Guestrin, Hashimoto 2024. https://arxiv.org/abs/2411.05403 (b15, c28)
- [V] Lin 2025, psychological simulators guide. https://arxiv.org/abs/2506.16702 (b16, c25)
- [V] Ong 2024. https://arxiv.org/abs/2406.09464 (b17)
- [V] Kolluri et al. 2025. https://arxiv.org/abs/2509.05830 (b21)
- [V] Anon. 2025, homogenizing effect of LLMs (review). https://arxiv.org/abs/2508.01491 (c23)
- [V] Bhattacharyya et al. 2026. https://arxiv.org/abs/2604.16757 (c24)
- [V] Argyle et al. 2023. https://arxiv.org/abs/2209.06899 (c26)
- [V] Aher, Arriaga, Kalai 2023. https://arxiv.org/abs/2208.10264 (a30, c27)
- [V] Niszczota, Janczak, Misiak 2025. https://arxiv.org/abs/2310.10679 (a27)
- [V] Zhou, Constantinides, Quercia 2025. https://arxiv.org/abs/2508.19269 (a28)
- [V] Li et al. 2024, CultureLLM. https://arxiv.org/abs/2402.10946 (c30)
- [M] Buttrick 2024. https://www.sciencedirect.com/science/article/abs/pii/S1364661324000019 (c31, snippet)
- [V] Zhang et al. 2026, Verbalized Sampling. https://arxiv.org/abs/2510.01171 (d09, d10)
- [V] Pezeshkpour and Hruschka 2023. https://arxiv.org/abs/2308.11483 (d11)
- [M] Gap-search notes d14, d15: negative results from rate-limited search, not proof of absence.

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 11 established claims: 8 confirmed as written, 3 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **A19.10-K07** (number corrected). Luther & Brown 2512.09772 Table 2: the 7.5% is the extra gain from cultural prompting for China on top of Chinese-language prompting across all models, and language alone gave +15.2%, not 'DeepSeek Chinese prompting 7.5% beyond language'; AlKhamissi found native-language prompting helped for 3 of 4 models (Egypt English vs Arabic differences +3.07, +3.34, -3.28, +1.53 soft points, i.e. a few points, mixed sign); Kwok 51%->70% and native-language failing to beat chance (country-specific coefficients) verified; '14-country' evidence is only a sentence in Tao et al.'s introduction citing other work. Corrected claim: Prompting in a local language does not reliably align the model with local values: Egypt English vs Arabic prompting differed by only a few points with mixed sign across four models (AlKhamissi), Tao et al. cite 14-country evidence that it is ineffective, and in Luther & Brown Chinese-language prompting improved alignment with China by 15.2% across models with cultural prompting adding 7.5% more, while DeepSeek models still did not reach strong alignment with China. Kwok et al. (GPT-3.5, 7,286 simulated people, 15 countries): stating nationality lifted country-coefficient sign agreement from 51% to 70%; native-language prompting failed to beat chance on those coefficients.
- **A19.10-K09** (now single-source: the sources are not independent). All five listed evidence rows for the replication numbers are one paper (Cui, Li, Zhou 2024, arXiv 2409.00128): main effects 72.7% (GPT-4) to 80.6% (Claude), Fisher Z 2-3x human, 68-83% significant where originals null, interactions 45.7-61.7%, race-related 41.5% vs 76.8% all verified; the only other source (Park et al.) is a different GPT-3.5 study that does not support these figures.
- **A19.10-K15** (now single-source: the sources are not independent). Numbers match Niszczota et al. (d 0.56 vs 1.10 confirmed), but b16 and c25 are the same Lin paper, which only cites Niszczota; one empirical study supports the claim, and GPT-3.5 'did not entirely replicate' rather than fully failed.
- **A19.10-K02** (now single-source: only one opened source, code check).
