# Probability language: deep document

*Subfield E02.08. Words of estimative probability (WEPs): "likely", "unlikely", "almost certain" and the lexicons built around them. Built from evidence_a-d.jsonl (ids a01-a30, b01-b28, c01-c27, d01-d19), claims.jsonl (E02.08-K01 to K29) and critique.md in this folder. Items marked [V] were opened and read; [M] were seen only as snippets or cited secondhand. Related subfields run in parallel (only linked here, not covered): Cognitive bias in analysis, Analysis tools, Sensemaking in defence and safety, LLMs as cognitive subjects, Precision weighting and attention, Testimony and trust, Dialogue types.*

## 1. What it is

Intelligence reports have to say how sure the writer is. Most say it in words: "probably", "unlikely", "almost certain". These words are WEPs. The problem is old and simple. A writer picks a word with a number in mind. The reader picks a number from the word. The two numbers often differ a lot. The reader then acts on the wrong number.

Three questions run through the field.

1. **Agreement.** Do writers and readers attach the same number to a word? (Mostly no, across people and across contexts.)
2. **Fixes.** Does a standard lexicon, a linked table, a tooltip, a bracketed number, or numbers alone fix it? (Brackets and numbers help. Lexicons and tables help little.)
3. **Information loss.** Does turning a number into a word cost accuracy, reasoning ability, or sound decisions? (Yes, in every test found.)

For a language-model agent the same questions come back in new forms.

- Does the model use words the way people do? (Partly. Order yes, absolute values no.)
- Do its own hedge words carry information about whether it is right? (By default, almost none.)
- When it reads a hedged claim from a tool, a document, or another agent, does it read the speaker's confidence or its own belief? (A mix. It leans on its own belief.)
- Should it write words, numbers, or both, in its final output and in its internal steps?

The practical output format question is the heart of why this subfield matters for the schema: what the agent writes as its confidence, and what code does with it.

## 2. History and theories in depth

### 2.1 Kent 1964 [V a01-a04, b01-b03]

Sherman Kent, of the CIA's Board of National Estimates, wrote "Words of Estimative Probability" in 1964. He had written an estimate saying a Soviet move was "a serious possibility". Later he asked the board members what they had meant. Kent himself meant about 65:35 in favour of an attack. Board members had in mind odds from about 20:80 to 80:20. The same word covered nearly the whole scale.

Kent's answer was a fixed table of words with number bands:

| Word | Central value | Give or take |
|---|---|---|
| certain | 100% | none |
| almost certain | 93% | about 6 |
| probable | 75% | about 12 |
| chances about even | 50% | about 10 |
| probably not | 30% | about 10 |
| almost certainly not | 7% | about 5 |
| impossible | 0% | none |

He also said "unlikely" means about one chance in four. He noted "possible" is used for low probability (below 40, 30 or 20 percent) and "remotely possible" below about 5 percent. His "three-legged horse in a ten-horse race" example shows "possible" is true of nearly everything, so it says nothing. He recorded a project that used "firm" for something under 100 percent; on cross-examination it meant 90-95 percent.

Kent's study was qualitative. No sample size or systematic survey. His table was a proposal, not a measurement.

### 2.2 Early surveys: Wark, Wallsten, Heuer

- **Wark 1964** [M a30]: 240 US analysts and 63 consumers rated estimative terms. Reported through Dhami and Mandel 2021: consumers gave lower numbers. Not opened.
- **Wallsten, Budescu, Rapoport, Zwick and Forsyth 1986** [M b15]: the base of the "membership function" view of what words mean. Not quantified here. Belem et al. (2024) report their human results agree with it, including word order and context effects.
- **Heuer 1999, Psychology of Intelligence Analysis, ch. 1** [V a05]: 23 NATO military officers each gave a percentage for sentences like "It is highly unlikely that...". Consensus only for "better than even"; wide spread on the others. Two analysts of the same article: one meant a 30% chance a ceasefire would break, the other 80%. Heuer and a colleague each said "probably" about opposite claims, both meaning at least 51%. Heuer's phrase: words are "empty shells" that readers fill from prior belief. (The N=23 comes from a figure.)
- **Bruine de Bruin et al. 2000** [M b14]: the "50-50 blip" (people who say 50 when they mean "I don't know"). Linked to lower numeracy and youth. Seen only through Mandel and Irwin 2021.

### 2.3 The modern human literature

- **Budescu, Broomell and Por 2009** [M a29, b13]: putting the number range next to the word improves consistency (40% with brackets vs 27% with a linked table, as reported by Wintle 2019). Publisher page not opened.
- **Mandel 2015a and Mellers et al. 2017**, via Dhami and Mandel 2021 [V a07]: the number read from a word depends on context. In Mandel (17 analysts, 40 students), "will not" is read near 0% for a success but about 10% for a failure. In Mellers (596 forecasters and students), the spread of the mean reading of "almost certain" across five topics was 20 points for superforecasters and 39 points for undergraduates.
- **Friedman and Zeckhauser 2012**, via Dhami and Mandel [V a06]: 18% of 379 declassified National Intelligence Estimates (1964-1994) gave no probability assessment, and only 4% used numbers.
- **Friedman, Lerner and Zeckhauser 2017** [V a09, secondhand]: 407 US national security officials. Numbers did not raise risk-taking or overconfidence, and increased willingness to gather more information.
- **Friedman, Baker, Mellers, Tetlock, Zeckhauser 2018** [V a27]: "The Value of Precision in Probability Assessment", 888,328 forecasts from a forecasting tournament. Binning forecasts into word-sized bins always lost accuracy. Robust to extreme probabilities, short horizons, scoring rule and forecaster traits. (Exact Brier numbers were not on the page read.)
- **Fagen-Ulmschneider 2015** [V a14, b04]: 123 respondents, 2,091 answers, 17 phrases, from one social-media post. Medians (middle 50%): almost certain 95 (90-98); highly likely 90 (80-95); probable 70 (60-75); about even 50 (50-50); unlikely 20 (10-30); improbable 10 (5-22.5); almost no chance 2 (1-5). 85.8% of answers ended in 0 or 5. Widest spread (IQR 20): "we believe", "we doubt", "unlikely". Medians stayed close to the older studies. This table is the human benchmark used by most LLM papers.
- **Dhami and Mandel 2021** [V a06-a09]: review. Policy lexicons do not match how people read the words. UK "highly unlikely" is 10-20%; the median best estimate in Mandel's Canadian analysts-plus-students sample was 8-10%. US "likely" is 55-75%; the median best estimate was 75-80%. 26 UK analysts used 18 different terms; "unlikely" was used by 58% for a 10-40% range. Hybrid-format compliance was 28-54% over 25 countries (Budescu 2014, via the review). They recommend numbers (points or ranges) over lexicons.
- **Wintle, Fraser, Wills, Nicholson, Fidler 2019** [V a10, a11, b05-b08]: see section 3.
- **Mandel and Irwin 2021** [V a12, a13, b09-b12]: see section 3.
- **Mandel, Wallsten and Budescu 2021** [M a28]: review of numerically bounded linguistic probability schemes. Not read.

### 2.4 Standards and practice

Intelligence Community Directive 203 (ICD 203), UK PHIA yardstick, and NATO scales all pair words with number bands (for example ICD 203: almost no chance, very unlikely, unlikely, roughly even chance, likely, very likely, almost certain, with bands). Dhami and Mandel show the policy bands and the public readings diverge. Outside intelligence, the US National Weather Service used verbal expressions for 99.9% of probabilistic forecasts in tweets (Lenhardt 2020, [M b27]). Climate reports use IPCC descriptor tables (used as a reference in d02).

### 2.5 Competing theories of what a word is

1. **Fixed-number view (Kent).** A word is a label for a number band. Fix the table and teach it. Evidence against: readers do not use the table (Wintle: about half never open it, and those who do gain little).
2. **Membership-function view (Wallsten et al. 1986).** A word is a fuzzy region. People differ and context moves it. The honest output is a distribution, not a point.
3. **Empty-shell view (Heuer).** The reader supplies the number from prior belief about the event. LLM evidence supports this: the model reads hedges higher when it believes the statement is true (Belem 2024).
4. **Pragmatic view.** Words are chosen to do other jobs: soften, avoid blame, signal who is speaking. Mandel and Irwin show the verbal format also makes people retreat to "50-50". In LLM-human trust studies, wording changes reliance (Kim 2024, Zhou 2024).
5. **Cost-of-words view (d13, Bodenberger and Thommes 2025).** Even after a person correctly translates words to numbers, they price a lottery lower when odds were given in words. The words carry an extra effect beyond the number.

## 3. Core findings with exact numbers

Status key: **E** established (two or more independent sources), **S** single source, **C** contested or weakened, **U** unresolved. Ids refer to evidence lines.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Same word spans the whole scale | Kent's own meaning 65:35; board range 20:80 to 80:20 for "serious possibility" | Kent 1964 [a01, b01] | E |
| Officers agree only on "better than even" | NATO officers N=23; opposite claims both "probably" at 51%+; ceasefire 30% vs 80% | Heuer 1999 [a05] | E |
| Population medians stable across decades | 123 people, 17 phrases: almost certain 95, probable 70, unlikely 20, almost no chance 2 | Fagen-Ulmschneider 2015 [b04] vs Wark/NATO | E |
| Analysts use many terms for one range | 26 UK analysts, 18 terms; "unlikely" used by 58% for a 10-40% range | Dhami and Mandel 2021 [a06] | S (secondhand) |
| Declassified estimates rarely gave numbers | 379 NIEs 1964-1994: 18% no probability at all; 4% used numbers | Friedman and Zeckhauser 2012 [a06] | S (secondhand) |
| Policy lexicons and readings diverge | UK "highly unlikely" 10-20% vs median 8-10%; US "likely" 55-75% vs median 75-80% | Dhami and Mandel 2021 [a08] | E (with Wintle) |
| Context shifts word meaning | "will not": about 0% for a success, about 10% for a failure; "almost certain" spread across 5 topics 20 pts (superforecasters) to 39 pts (undergraduates) | Mandel 2015a; Mellers 2017 [a07] | E |
| Brackets help; tables and tooltips barely do (overlap with ICD 203 ranges) | N=924 of 4,122 pool (22%): Control 32%, Table 39%, Tooltip 40%, Brackets 66% (cells 236/231/225/232) | Wintle 2019 [a10, b05] | E |
| Same experiment, best estimate inside the ICD range | Control 59%, Tooltip 65%, Table 64%, Brackets 82% | Wintle 2019 [b05] | E |
| Re-analysis of Wintle with a different overlap measure | Brackets 81.73%, table 60.10%, tooltip 60.46%, control 51.12%; best estimate in range 83.36/66.50/67.71/59.74 | Mandel and Irwin 2021 [b09] | E |
| Readers rarely use the aids | Table opened by 109 of 230 (47%), 2 of 8 items; tooltip used by 91 of 200 (46%). Active users: table 44% overlap, tooltip 49%, vs brackets 66% | Wintle 2019 [b06] | E |
| Numeracy helps a little, age hurts a little | numeracy r=0.25 (0.17-0.33); age r=-0.12 | Wintle 2019 [b07] | E |
| Same pattern in the second study | numeracy .20, verbal reasoning .18, open-minded thinking .18 | Mandel and Irwin 2021 [b12] | E |
| "Unlikely" is the worst term; "even chance" read well | SD of best estimate: very unlikely 21.1, unlikely 20.7, likely 13.0, very likely 12.9 | Wintle 2019 [a11] | E |
| Numbers alone agree with scheme as well as words+numbers | Best estimates in NATO range: verbal 39.9%, combined 69.0%, numeric 69.2%; N=1,202 (34 dropped) | Mandel and Irwin 2021 [b10, a12] | S |
| Verbal format interaction | Format x probability level F(2,1190)=34.33, eta-squared .055 | Mandel and Irwin 2021 [a12] | S |
| Verbal 50-50 blip | Zero-spread 50-50: verbal 11.0% vs 0.3% in each other format (about 37x); loose criterion 37.2% / 9.0% / 5.8% | Mandel and Irwin 2021 [b11, a12] | S (numeracy link not replicated there) |
| Words make estimates less extreme | punitive extremity: verbal 12.05 vs numeric 16.60, p=.041 | Mandel and Irwin 2021 [a13] | S |
| Reviewing the scheme beforehand does not help | Proportion agreeing .64 vs .55 with review in the reviewed-table contrast, F(1,896)=7.96, p=.005, eta2=.009; in the verbal condition reviewing linked to worse agreement | Mandel and Irwin 2021 [a13, b12] | S (see section 5 on direction) |
| Binning loses accuracy | 888,328 forecasts; coarser bins always lost | Friedman et al. 2018 [a27] | E |
| Words cannot be combined | people computed averages and products more accurately from numbers than words | Mandel, Dhami, Tran, Irwin 2020 (submitted) [a09] | S |
| Quantifying did not make officials reckless | N=407 US national security officials | Friedman, Lerner, Zeckhauser 2017 [a09] | S |
| Words lower willingness to pay even when translated correctly | 200 UK (Prolific); after matching, 13.9 pence lower at "about as likely as not" (EV 100p), 23.5 pence lower at "likely" (EV 150p) | Bodenberger and Thommes 2025 [d13] | S (working paper) |
| LLM word maps match humans at extremes, diverge in the middle | GPT-3.5 and GPT-4 differ from humans on 11 and 12 of 17 words; matched: almost certain (AMD 0, p=.83), highly likely (p=.29), about even (p=.56) | Tang, Shen, Kejriwal 2024 [a17, b20, c03] | S |
| Mid words differ most | GPT-4 "probable" AMD 10 (RBC .49), "likely" 15, "we doubt" 10, "unlikely" 10; GPT-3.5 "probable" 5 | Tang et al. 2024 [c03] | S |
| Language changes the map | "we doubt": English vs Chinese AMD 65 (GPT-3.5, p<.01), 40 (GPT-4) | Tang et al. 2024 [a18, c04] | S |
| More word options, more consistency | 5 vs 3 options, t(179)=6.48, p<.01, d=.673 | Tang et al. 2024 [a18, b21] | S |
| Chain-of-thought no better on statistical-to-word tasks | gains only for empirical consistency: d=-0.358, -0.268, -0.234 (see limits) | Tang et al. 2024 [b21, c05] | S |
| LLMs read a speaker's hedge near the crowd mode | PA (non-verifiable): human mode 27.6; individual human 17.6 (63.8%); Gemini 25.4 (92.0%); GPT-4 24.4 (88.4%); Llama3-70B 23.6 (85.5%); Mixtral 8x7B 21.8; ChatGPT 19.7; GPT-4o 18.9; OLMo-7B 11.1 (40.2%); Gemma-2B 8.1 (29.3%). MAE: GPT-4 4.64, Gemini 4.09, OLMo 21.41 (random 25; human individual 8.91) | Belem et al. 2024 [a19, b16, c12] | S |
| Belief bias in reading hedges | top 6 LLMs: 7.0 points lower for false statements; "possible" 49.5-point gap vs 5.7 for "uncertain"; second set of 400 ARC statements: gaps 5.87 (OLMo) to 17.26 (Llama3-70B); verifiable-statement PA drop: GPT-4 -2.3, GPT-4o -3.7, Llama3-70B -4.1, Llama3-8B -7.7; humans -0.9 | Belem et al. 2024 [a20, b18, c13] | S |
| Belief bias survives temperature 1 | PA still falls non-verifiable to verifiable for all models | Belem et al. 2024 [c14] | S |
| Order kept across 19 models | anchors (impossible, even chance, certain) recovered with near-zero variance; "possible" most variable (LLM mean about 51 vs human about 37) | Petridis et al. 2026 [a24, b22, c06] | S (preprint) |
| LLMs read negative words higher than humans do | Wilcoxon over 19 models p<.01, both prompts; negative-minus-positive inflation about 2.1 points (paired t p about .05; median 0.9, Wilcoxon p=.067); not significant under explanation | Petridis et al. 2026 [a24, b23] | C (authors call it marginal and not robust) |
| Explanation narrows the polarity gap | 13 of 19 models, Wilcoxon p=.006; within-model variance lower for 13 of 19; but cross-model divergence rises; one trace inverted the scale ("90% chance" for impossible) | Petridis et al. 2026 [b23, c08] | S |
| Number-word-number round trip fails for some models | 4 of 19 (GPT-5.4 nano, Qwen-14B, Mistral-7B, Llama3-8B) no better than constant baseline 25; MARE: gpt-5.4 nano 26.8, llama3_8b 27.0, mistral_7b 27.7, qwen_14b 26.3, gemma4_8b 20.7, gpt_4o_mini 12.8, claude_haiku_4_5 15.0, claude_opus_4_5 6.6, gpt_4o 7.1, gpt_5.5 4.5; Gemma4 26B 7.61 vs 20.69 for 8B | Petridis et al. 2026 [a24, c09, b23] | S (preprint) |
| Number to word: consistent but miscalibrated | likelihood calibration GPT-5.4 0.96, Qwen3-32B 0.78, Qwen3-4B 0.70; uncertainty: none above 0.40 (GPT-5.4 0.37, Gemma3-4B 0.07); only 4 models used every likelihood descriptor; none used all uncertainty descriptors; all nine overstate likelihood vs IPCC/Spiegelhalter tables (GPT-5.4 abs error 0.08, others 0.24-0.41) | Cerda-Mardini et al. 2026 [d01-d03] | S (preprint, simulated Beta inputs) |
| Giving exact numbers cuts context sensitivity, not miscalibration | no gain from mode or prior size for any model | Cerda-Mardini et al. 2026 [d02] | S |
| Order transfers across models, absolute values do not | two models (Llama-3.1-8B, Qwen2.5-14B) had no reliable prospect-theory fit | Wang et al. 2026 [d08, d09] | S |
| LLMs rarely hedge by default | 5% of answers carry any epistemic marker; strengtheners 20% vs weakeners 14%; certainty-marked answers 53% correct (chance 25%); 47% error rate in high-confidence responses | Zhou, Hwang, Ren, Sap 2024 [a21] | E |
| Default hedges near-useless for correctness | gpt-5 SimpleQA AUROC: default 0.528, hedge-when-unsure prompt (LC+) 0.723; gpt-5-nano 0.694 to 0.797 (verbal numeric confidence 0.842); claude-3-5-haiku 0.545 to 0.714; llama-4-maverick 0.497 to 0.573 | Tao et al. 2025 [c16, a26] | E |
| Faithfulness of hedges is near chance | cMFG vanilla 0.51-0.57; uncertainty prompt 0.51-0.70 (mostly 0.53-0.59); best 0.63 (GPT-4), 0.70 (Gemini Ultra); punt rate 1% | Yona, Aharoni, Geva 2024 [a22, c18, d12] | E |
| Fine-tuning for faithful hedging works but with a cost | OLMo2 13B cMFG PopQA/NQ/TriviaQA: vanilla 0.52/0.53/0.53; prompted 0.58/0.60/0.59; FUT-interweave 0.78/0.76/0.77; numeric 0.81/0.78/0.78; lenient accuracy PopQA 23.6% to 21.9% | Eikema et al. 2025 [c17] | S |
| Hedge words placed in the prompt change accuracy | strengtheners 40% vs weakeners 47% average accuracy; one template 14% vs best 56% on a dataset | Zhou, Jurafsky, Hashimoto 2023 [c19] | S |
| Verbalised confidence beats token probability for RLHF models | ChatGPT TriviaQA ECE: label prob 0.140; verbalised 0.068 (top-1), 0.054 (top-4); GPT-4: 0.078 vs 0.024; TruthfulQA ECE 0.451 vs 0.125 (optimised linguistic map) | Tian et al. 2023 [c22] | E |
| Human lookup tables fail on model hedges | GPT-4o GSM8K AUROC 0.41 with human table vs about 0.6 with fitted VOCAL; "very likely" = 0.355 for GPT-4o vs 0.853 human; "almost certain" 0.677 vs 0.92; SciQ: verbal beats entropy by 4.7 AUROC and semantic entropy by 5.6 | Duan et al. 2026 [a25, c10, c11] | E |
| A small trained mapper beats LLM-prompted mappers | MSE 50.68 vs 183-385; latency 1.32 s vs 551-678 s | Tao et al. 2025 [a26, c15] | S |
| Mapper beats embedding or LLM mapper in another test | similarity MAE 0.075; encoder 0.152; LLM mapper 0.183 | Terranova et al. 2026 [d10] | S |
| Reasoning models rarely say low confidence | fewer than 5% of responses below 0.5 confidence (Qwen3-8B, Gemma4-E2B, OLMo3-7B) | Wang et al. 2026 [d06] | S |
| Training a confidence head helps | DCPO on MinervaMath: ECE 29.05 to 8.83, AUROC 63.57 to 76.00 | Wang et al. 2026 [d07] | S (training, not usable) |
| Humans trust hedges differently by wording | agree rate: control 80.9%, first-person uncertain 74.8%, general uncertain 77.6%, no-AI 58.4% (N=404 kept of 656) | Kim et al. 2024 [c20] | S |
| Human confidence gap on default explanations | human AUC 0.589/0.602/0.592 vs model AUC 0.751/0.746/0.781 | Steyvers et al. 2025 [a23] | S |
| WEP premises break Bayesian reasoning | GPT-4 right on 8.7% of backward WEP premises; 193 of 200 numeric premises (96.5%) verbalised with no ambiguity | Schrader et al. 2024 (QUITE) [b24] | S |
| Small encoders near chance on WEP tasks | zero-shot GPT-2 45.6, RoBERTa 53.2 on WEP-UNLI; humans 97.0/93.5/89.5 | Sileo and Moens 2023 [a15, b19] (rows garbled) | S |
| Source framing moves LLM probabilities a little | stated-minus-reported gap +2.0 to +8.9 pts in 13 of 15 configurations; endpoint (5% or 95%) share in direct elicitation 25.2-42.0%, cut to 4.3-14.4% with 5-candidate weighted elicitation | Jhang 2026 [d04, d05] | S |
| Vague intensity words barely move model actions | baseline state eta-squared 0.782 vs word 0.079 (6,620 runs) | Tabach 2026 [c23] | S (out of scope: not probability words) |

## 4. Mechanisms and models

Each model is described so that an engineer can implement it.

### 4.1 Word as a fuzzy region (membership function)

- Represent a word w as a distribution over probability, p(x | w, reader, context). Not a point.
- Estimate it by asking many readers (or many samples from one model) "what percent does this word mean?" and storing the quantiles. Fagen-Ulmschneider medians are one such table.
- Spread is large for "unlikely", "we doubt", "we believe", "possible" (Wintle SDs 20.7-21.1 for unlikely terms vs 12.9-13.0 for likely terms). It is small for "almost certain", "impossible" and "even chance".
- Rule for code: a word is safe only when its spread is small. Prefer a number or a range for anything in the 5-45% band.

### 4.2 Context shift

- Meaning = base meaning + shift(frame, severity, base rate, topic). Examples: failure frame raises low-word readings ("will not" about 10% vs about 0%); topic changes "almost certain" by 20-39 points across five topics.
- In LLMs the shift is driven by the model's belief in the claim: hedge readings move down about 7 points on false statements, and "possible" moves 49.5 points (Belem). Implementation of the human-style fix: pass the number with the word, not the word alone. Giving exact numbers cut context variation in Cerda-Mardini [d02] but did not fix calibration.

### 4.3 Bracketed-number format (the one fix that works)

- Output: `likely (60-80%), best estimate 70%`. The bracket is the machine-readable part. The word is a label.
- Why it works: the reader no longer has to recall a table. About half of readers never open a table or tooltip (47% and 46%), so lookups fail at the human interface.
- Mandel and Irwin add: numbers alone are as good as words+numbers (69.2% vs 69.0% in range), so the word may be redundant. Wintle tested only word+bracket vs word alone. Both agree the number does the work.

### 4.4 Information loss by binning

- Map a forecast f in [0,1] to the nearest of k word bins and score. Accuracy (Brier) always dropped as k fell (Friedman 2018, 888,328 forecasts).
- Implementation for the agent: keep f at full precision through every compute step. Convert to a word only in the last display step, from f, by code. Never from word to f.

### 4.5 Words as premises (compositional failure)

- Words cannot be multiplied or averaged. People computed averages and products more accurately from numbers than words (Mandel et al. 2020). GPT-4 got 8.7% right on backward WEP premises (QUITE).
- Work-around tested: parse words to numbers via a fixed table, then compute with a probabilistic program (ProbLog, 7B model about on par with GPT-4). Caution: mapping words to matched numbers did not preserve decisions in Bodenberger and Thommes [d13] (humans price lower even after correct translation). So "convert first" fixes arithmetic but not necessarily decisions.

### 4.6 Faithful confidence (cMFG)

- Faithfulness = how well the decisiveness of the wording tracks the model's own confidence in the claim. Measured by cMFG; 0.5 is the worst case (random).
- Intrinsic confidence is estimated by consistency over samples. Decisiveness is rated by an LLM judge against human perceived probability.
- Vanilla models score 0.51-0.57. Prompting gets 0.53-0.70. Fine-tuning gets 0.73-0.81 (OLMo2 13B). The faithful signal exists in the model but the default wording does not read it out.

### 4.7 Calibration map (the model-specific word table)

- Collect hedged outputs from the agent on a labelled dev set. Compute accuracy per hedge word, per task type.
- Fit a map word -> probability (VOCAL, isotonic regression, or a small trained mapper). Results: isotonic lifted ECE to an average 0.0281 vs 0.1314 vanilla (GPT-4o on GSM-Hard, GSM8K, MedQA); a trained mapper reaches MSE 50.68.
- Map is model-specific (Duan) and task- and context-specific (Ulmer, d16). Refit when the model or task type changes.

### 4.8 Verbal numeric confidence vs token probability

- For RLHF models, ask for a numeric probability (or phrase, then map) instead of reading token logits. ChatGPT ECE 0.054-0.068 verbal vs 0.140 for token. Top-4 sampled guesses with probabilities did best.
- Guard against gaming: a constant 50% gets low ECE. Always report a discrimination metric (AUROC) next to ECE.

### 4.9 Elicitation to avoid endpoint collapse

- Direct elicitation of a probability put 25.2-42.0% of answers at 5% or 95%. Asking for five candidate estimates and weighting cut that to 4.3-14.4% and cut directional movement by about 43% to 68% [d05]. That task was belief updating on NLI pairs, not the 50-50 blip.

## 5. What holds up

### 5.1 Replicated or multi-source

1. **Words are read very differently by different people and in different contexts.** Kent (1964), Heuer (1999), Wark (1964, secondhand), Wallsten (1986, secondhand), Fagen-Ulmschneider (2015), Wintle (2019), Mandel and Irwin (2021), Dhami and Mandel (2021). Medians of the 2015 survey sit near older studies. Stable at population level, unstable at individual level. [E]
2. **Brackets beat tables and tooltips.** Wintle (2019) found it; Mandel and Irwin (2021) re-analysed the same data with a different measure and found the same ordering (brackets 81.7% overlap vs 51.1% control). Budescu 2009 (not opened) found a similar gain (40% vs 27%). Always quote the measure: 66% vs 32% (Wintle) and 81.7% vs 51.1% (re-analysis) are different measures of the same data. [E]
3. **Coarsening loses accuracy.** Friedman 2018 (888,328 forecasts) plus the Mandel et al. 2020 arithmetic result. [E]
4. **Quantification did not make officials reckless.** Friedman, Lerner and Zeckhauser 2017 (N=407). One study, but it removes the common objection. [S treated as E-like; counted E only with Dhami and Mandel's review]
5. **LLMs do not hedge spontaneously and their hedges are weakly informative.** Zhou 2024 (5% hedged; 53% correct when certain), Yona 2024 (cMFG 0.51-0.57), Tao 2025 (AUROC about 0.5), Eikema 2025 (cMFG 0.52-0.53). Four independent teams. [E]
6. **Human tables do not transfer to a given model.** Duan 2026, Tao 2025, Terranova 2026, Ulmer 2026, Wang 2026 (order transfers, values do not). [E]
7. **Verbalised confidence can beat token logits for RLHF models.** Tian 2023 (and Duan 2026 on SciQ). Weaker on broader benchmarks. [E]

### 5.2 Single-source results (need replication)

- Numbers alone equal words+numbers (Mandel and Irwin 2021, N=1,202).
- The 50-50 blip: 11.0% vs 0.3% (same paper). The numeracy link reported by Bruine de Bruin 2000 was not replicated in Mandel and Irwin.
- Reviewing the scheme beforehand did not help; it may have hurt in the verbal condition. Effect size small (eta2=.009).
- Every LLM-vs-human comparison (Tang, Belem, Petridis, Cerda-Mardini). No LLM claim has an independent replication.
- Words lower willingness to pay (Bodenberger and Thommes, N=200, working paper).

### 5.3 Weakened or contradicted

- **Petridis negative-word inflation (2.1 points).** Paired t about .05, Wilcoxon p=.067 on the median 0.9, not significant under the explanation prompt. Authors call it marginal and not robust. Treat as weak.
- **c08 "variance fell for 13 of 19 models"** is a variance claim. The polarity-gap claim (13 of 19, p=.006) is separate. Do not merge them.
- **"Explanation fixes mapping."** Variance fell within models but divergence between models rose, and some traces inverted the scale. No clear gain from chain-of-thought on Tang's tasks either.
- **"Reviewing the lexicon first helps readers."** It did not in Mandel and Irwin; direction was negative in the verbal condition.
- **Human tables for confidence signals.** The GSM8K AUROC of 0.41 means the human table was worse than chance for GPT-4o on math, though it worked on SciQ. A table that works on one task can hurt on another.
- **GPT-3.5 vs GPT-4.** GPT-3.5 is closer to the human word map (Tang), while GPT-4 and Llama3-70B are closest to the crowd mode in Belem. Different tasks (own estimate vs reading a speaker's hedge), so they do not conflict.

### 5.4 Moderators

- **Numeracy** raises agreement (r=.20-.25); verbal reasoning .18; open-minded thinking .18. Age lowers it (r=-.12). No effect of politics, gender or education in the sources read.
- **Word polarity and level.** Low words (unlikely, improbable, we doubt) vary most. High words (almost certain, highly likely) and "about even" match best. LLMs match at anchors and diverge in the middle.
- **Language.** "We doubt" shifts 40-65 points between English and Chinese (Tang).
- **Context and truth.** Belief about truth moves LLM readings 5.9-17.3 points (Belem).
- **Temperature.** Higher temperature lowers consistency and slightly raises calibration (Cerda-Mardini). Belief bias remains at T=1.
- **Number of word options.** Five options gave higher consistency than three (d=.673).
- **Model size.** Small models (Gemma-2B, OLMo-7B, Llama3-8B, Qwen-14B, Mistral-7B) fail round-trip tests and read hedges poorly (PA 8.1 and 11.1). Larger models do better (claude_opus_4_5 MARE 6.6, gpt_5.5 4.5 vs 26-28 for small ones). Vocabulary size sets a floor on MARE of about 25 / vocabulary size.

### 5.5 Interventions that worked and did not

| Intervention | Result |
|---|---|
| Bracketed numeric range next to the word | Worked (82% in range vs 59% control) |
| Linked table, tooltip | Little (64-65% vs 59%); about half never used them |
| Numbers only | As good as words+numbers (S) |
| Reviewing the scheme first | No help (S) |
| Telling the LLM to hedge when unsure (LC+) | Worked partly (AUROC 0.528 to 0.723 for gpt-5; much less for llama-4-maverick, 0.497 to 0.573) |
| Generic "express uncertainty" prompt | Small (cMFG up to 0.63-0.70) |
| Fine-tuning for faithful hedging | Worked (cMFG 0.52 to 0.78) at a small accuracy cost |
| Giving exact numbers next to the task | Reduced context variation, no calibration gain (S) |
| Explanation first | Mixed |
| Fitting a model-specific word map | Worked (AUROC 0.41 to about 0.6; ECE 0.1314 to 0.0281 with isotonic) |
| Weighted multi-estimate elicitation | Cut endpoint answers from 25-42% to 4-14% (different task) |

## 6. Language models

All results below are single-source unless the status column in section 3 says E. Most LLM studies are 2024-2026 preprints.

**6.1 Reading words (word to number).**
- Tang 2024 (GPT-3.5, GPT-4; 17 words, 15 samples per condition vs 123 humans): match at extremes and "about even", diverge on 11 and 12 of 17 words. GPT-3.5 closer than GPT-4.
- Belem 2024 (10 LLMs, 14 expressions): large models read a speaker's hedge as the crowd mode does (GPT-4 88.4%, Gemini 92.0% of mode PA; single humans 63.8%). Small models fail (OLMo-7B 40.2%, Gemma-2B 29.3%).
- Petridis 2026 (19 models, 11 words): order kept; anchors recovered; "possible" most variable (LLM mean about 51 vs human about 37); LLMs read "unlikely" and "improbable" too high.
- Maloney 2024 [M b25, c25]: reported to agree with Belem. Not read.

**6.2 Writing words (number to word).**
- Cerda-Mardini 2026: consistent on repeat, but poorly matched, especially for uncertainty (no model above 0.40). Models use a narrow middle band of words. All nine overstate likelihood.
- Round-trip (Petridis): 4 of 19 models no better than the constant baseline.

**6.3 Belief bias.** The model reads the speaker's hedge through its own belief about the claim (Belem; 7.0 points lower for false, 49.5 for "possible"). Humans show about 0.9 on the verifiable-statement drop. This predicts that an agent reading a hedged claim in a tool report will under-read or over-read it depending on whether the agent thinks the claim is true.

**6.4 Own hedging.**
- Default: only 5% of answers carry a marker. Strengtheners 20% vs weakeners 14%. 53% right when certain (Zhou 2024).
- Faithfulness near chance by default; prompts give small gains; fine-tuning gives large gains (Yona, Eikema).
- AUROC of default hedges about 0.5. LC+ prompt improves it (gpt-5: 0.528 to 0.723).
- Reasoning models: fewer than 5% of confidences below 0.5 (Wang 2026). Reasoning does not cure overconfidence. Gani 2026 [c24, only front matter read] reports reasoning models still struggle with faithful confidence expression.

**6.5 Calibration of numbers vs words.**
- Tian 2023: verbal numbers and phrases better than logits for RLHF models (ChatGPT ECE 0.054-0.068 vs 0.140).
- Duan 2026: verbal uncertainty beat entropy on SciQ but not on broader benchmarks; human tables fail on GSM8K (0.41).
- Terranova 2026: calibration differs by language (English better than Japanese, q=4.16e-07, and others). Free-form ECE 0.537 for mean token probability vs 0.490 for linguistic confidence.

**6.6 Reliance by human readers.**
- Hedge wording changes human agreement (80.9% to 74.8% for first-person uncertainty, Kim 2024).
- Humans trust plain statements as much as confident ones (about 90% reliance on strengtheners and plain statements; about 10% on weakeners, Zhou 2024). Humans learn to calibrate reliance in about 20 rounds when the model is calibrated.
- Matched, calibrated explanations narrow the human-model confidence gap (Steyvers 2025: human AUC about 0.59 vs model AUC about 0.75-0.78 on default explanations).

**6.7 Using words in prompts.**
- Zhou, Jurafsky, Hashimoto 2023: certainty words in the prompt lower accuracy (strengtheners 40% vs weakeners 47%; range one template 14% vs best 56%). Mostly pre-GPT-4 models.

**6.8 Reasoning with words.**
- QUITE: GPT-4 right on 8.7% of backward WEP premises. A neuro-symbolic parser did about as well as GPT-4 at 7B.
- Sileo and Moens: pre-ChatGPT small encoders near chance on WEP tasks; fine-tuning in-domain reached 84-98% but cross-task transfer was limited (97.8 / 81.6 / 61.2 for the 1-hop model). Human baseline from two researchers.

**6.9 Multi-agent and source framing.**
- Jhang 2026: reported-vs-stated framing moves probability by only 2.0-8.9 points in 13 of 15 configurations, while the claim's direction moves it 16.1-28.9. Hedge words in the reported claim were not tested.
- Jamshidi 2026 [d17]: a multi-agent hallucination paper (6 agents, 5 rounds, hallucination 0.118 to 0.072 with a defence) does not test wording. Recorded as a missing test.

**6.10 What is not known (LLMs).** No independent replication of any LLM-vs-human word map result. No test with trained analysts or LLM-analyst pairs (2026 review [M d19] pointer only). No test of banning words. No test of an ICD 203 lexicon in the system prompt. No test of whether using ICD words changes the agent's own downstream accuracy.

## 7. What our agent should take

Schema parts used: **G** guardrails G1-G12, **S** states S0-S9, **O** operators O1-O8, **memory** (SCHEMA section 5). The schema has no operator for calibration and no named slot for the final-output format. Where the table says "output format" it means a code-side formatter at S8/S9 (final answer assembly). Where it says "calibration table" it means a memory item (per-model, per-task-class map). Neither exists in SCHEMA 0.2. Both need a decision to add.

### Add now (established)

| # | Take | Schema part | Status | Evidence ids |
|---|---|---|---|---|
| 1 | In the final answer, give any confidence as a number or numeric range first. A word may follow as a label, never alone. Words alone are the worst format for reader agreement. | output format (S8/S9 formatter, code) | [E] for brackets help; [S] for numbers-only equal | a10, b05, b09, a12, b10, a13 |
| 2 | Do not use a tooltip or linked lexicon as the fix. If a word is shown, put the range in brackets right next to it. | output format | [E] | a10, b06, b09 |
| 3 | Keep confidence at full numeric precision through every compute and select step. Convert to a word only at display, by code, from the number. Never go word to number inside reasoning. | G5 (code selects and normalises), S7 | [E] | a27, a09, b24, d09 |
| 4 | Do not rank, vote or combine on hedge words. They are not combinable and carry little signal by default. Use counted agreement and code checks. | G4, G5, G10 | [E] | a21, a22, c16, c18, b24 |
| 5 | Do not use a human word-to-number table (Fagen-Ulmschneider, ICD 203, Kent) as the map for the agent's own hedges or confidence. Fit the agent's own map on a dev set, per model and per task class, and refit when either changes. | memory (calibration table) | [E] | a25, c10, c11, a26, c15, d08, d10, d16 |
| 6 | If a confidence number is needed, elicit a verbal number (and possibly top-k guesses with numbers) and fit it with isotonic regression; do not read token logits for RLHF models. Always report AUROC next to ECE (ECE can be gamed by a constant). | G (calibration), memory | [E] | c22, c11, a25 |
| 7 | Do not rely on explanation-first or reasoning to fix the word-number map or overconfidence. Reasoning models put under 5% of confidences below 0.5; mapping errors can invert. Calibrate in code after the fact. | G10, G11 | [E] | a24, b23, c08, b21, d06, d15 |
| 8 | Expect default hedging to be rare and weak. Do not treat the absence of hedges as high confidence, and do not treat a hedge word as evidence of error. Judge by checks (G3). | G2, G3, G10 | [E] | a21, a22, c16, c18 |
| 9 | When a number must go back into text for a human, bracket it. When a human-facing word is needed, prefer the five-to-seven option scale with the range shown (more options gave higher consistency, d=.673). | output format | [E] for brackets; [S] for 5 vs 3 options | a10, b21 |

### Test first (not yet established; see UNKNOWNS.md)

| # | Idea | Schema part | Status | Evidence ids |
|---|---|---|---|---|
| T1 | Numbers-only final field (no word) vs word+bracket for a simulated reader's decisions at equal tokens. | output format | [S] | a12, b10, d13 |
| T2 | Prompt-supplied lexicon (ICD 203 words with ranges in the system prompt) and its effect on the agent's hedge faithfulness. | output format, G | [S] | d11, d12, c16 |
| T3 | "Hedge when unsure" (LC+-style) prompt at S8 to raise AUROC of the agent's own hedges. | G (calibration) | [S]/[E] for the effect in other models | c16, a26, c18 |
| T4 | Round trip (number to word to number) for our model; if it fails the constant baseline, ban word output for that model. | memory | [S] | a24, c09, b23 |
| T5 | Source tagging: carry source and hedge as separate fields when a claim moves between agents or tool reports; test whether the model's belief bias moves its update. | S1 input hygiene | [S] | a20, b18, d04 |
| T6 | Belief-bias guard: when reading a hedged claim, code strips the claim and gives the model only the hedge word and speaker, then compares. | S1 | [S] | a20, c13 |
| T7 | Weighted multi-estimate elicitation (five candidates) to cut endpoint answers. | G (calibration) | [S] | d04, d05 |
| T8 | Banning vague words ("possible", "unlikely") in the agent's output. | output format | [U] | a04, b03, K29 |
| T9 | Fixed word-to-number conversion before compute steps that read words from tools. | O: compute / S4 | [C]: arithmetic gain, decision loss | b24, d09, d13 |
| T10 | Hedge words in scaffold prompts (strengtheners vs weakeners) change accuracy. Keep scaffold prompts free of certainty words until tested. | G (prompt wording) | [S] | c19 |

## 8. Concrete tests on our bench

General rule: both arms at equal total tokens (same cap per item, setup cost counted, G7). Items need known truth, so use bench items with a single checkable answer (ARC grid items, BRAINTEASER multiple choice) plus a held-out set of factual questions with known answers if calibration is the target. A reader simulator is a second model call (blind to arm and to the truth) that reads the output and makes a decision.

| # | Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|---|
| B1 | Output format | Factual and BRAINTEASER items, answer plus confidence; reader simulator picks "trust or retry" | (a) word only, (b) ICD word + range in brackets, (c) numeric probability + range only | reader decision accuracy; reader-vs-agent Brier; tokens | (b) and (c) beat (a); (b) about equals (c) (Mandel and Irwin); gain of the same order as 59% to 82% in range |
| B2 | Own hedge calibration | 300 factual items | (a) default prompt, (b) hedge-when-unsure (LC+), (c) numeric confidence prompt | AUROC of hedge or confidence vs correctness; ECE; accuracy | default AUROC about 0.5; LC+ rises about 0.1-0.2; numeric highest (Tao: 0.842 vs 0.797 vs 0.694 in a small model) |
| B3 | Fit own map | Dev 150 items, test 150 items | (a) human table, (b) fitted isotonic or per-word accuracy table | AUROC and ECE on test | (b) beats (a); the human table may fall below chance on math-like items (0.41) |
| B4 | Round trip | 11-17 words x 30 samples | number to word to number | MARE; compare to constant baseline 25 | frontier model passes; small models fail |
| B5 | Belief bias | 60 true and 60 false statements, hedged with one word each | agent reads hedge and gives number | mean number: false minus true | gap about 7 points (Belem); "possible" up to 49 points |
| B6 | Source tagging | multi-step items where a tool returns a hedged claim | (a) text passes through, (b) code splits into source, hedge word, claim as fields, claim withheld from the reader step | final accuracy; shift in number | (b) lowers belief-bias shift; effect on accuracy unknown |
| B7 | Binning in compute | forecasts or probability items | (a) full precision through steps, (b) binned to 7 words then re-expanded | Brier | (a) better; loss grows with coarser bins |
| B8 | 50-50 blip | 100 items, word-only prompt vs number prompt | share of answers at exactly 50 or "even" | share | word-only higher, blip about 11% vs 0.3% in humans; unknown in LLMs |
| B9 | Prompt words | scaffold prompt with strengthener vs weakener vs neutral | accuracy | about 7 points between strengtheners and weakeners in older models; may be near zero in current ones |
| B10 | Lexicon in prompt | Agent outputs hedges with and without ICD 203 table in system prompt | AUROC of hedges; share using only lexicon words; accuracy | modest gain at best (generic prompts gave cMFG 0.63-0.70) |

## 9. What does not transfer, and why

- **Trained human analyst conclusions.** All modern human experiments are online panels (Wintle: 22% response rate; Mandel and Irwin: Qualtrics panel; Bodenberger and Thommes: Prolific). Heuer's N=23 comes from a figure. Trained analysts were last tested at scale in Wark 1964 and Mandel's small samples. Whether panels match analysts is untested.
- **The human reader bottleneck.** Half of readers never open a lexicon (47%, 46%). An LLM reader will follow a system prompt every time. The tooltip and table failures may not apply to a model reader, and a model's lookup behaviour is untested.
- **Numeracy and age moderators.** r=.18-.25 and -.12 are reader-side and do not apply to the agent.
- **The 50-50 blip.** It reflects human "I don't know" behaviour. LLMs may show a different artefact (endpoint clustering at 5% and 95%, round numbers, a narrow middle band of words) rather than 50.
- **Word-based willingness to pay.** Behavioural economics results (13.9 and 23.5 pence) concern human risk attitude, not accuracy of an agent.
- **ICD 203 itself.** Designed for a reader community with different roles; the bands are not tied to calibration of a model's hedges. Using them as the agent's own map is unjustified (K09, K17).
- **Training-based fixes.** Fine-tuning for faithful hedging (cMFG 0.78), DCPO and CalibSFT (ECE 29.05 to 8.83) are not available; the agent is a scaffold.
- **Human lookup tables on model hedges.** Fail across tasks (AUROC 0.41 on GSM8K).
- **Simulated-data and synthetic results.** Cerda-Mardini used simulated Beta inputs. Tabach used a vague-intensity task, not probability words. Sileo and Moens used synthetic templates and small pre-ChatGPT models.
- **Single 123-person survey as truth.** Most LLM-vs-human comparisons use the 2015 web survey (selection bias unquantified). Agreement with it is not agreement with analysts.
- **Preprints.** Duan, Petridis, Gani, Tabach, Cerda-Mardini, Jhang, Wang, Terranova, Ulmer have no peer review seen.

## 10. Open questions

1. Does a numbers-first format improve the agent's own downstream accuracy (not only reader agreement)? Only humans were measured (d13, d14: lower prices with words, working paper).
2. Is the word-to-accuracy map for our model stable within a task family and across them? Theory says refit per task (d16). How many dev items are needed (Duan: 100-500 samples lifted AUROC about 0.52 to 0.60)?
3. Does chain-of-thought before the probability help or hurt current frontier models? Evidence is mixed (b21, b23, d06, d15).
4. How do trained analysts, and analyst-LLM pairs, use ICD 203 today? One 2026 review pointer only [d19].
5. Does a prompt-supplied lexicon restore calibration? Generic prompts give small gains; a fixed lexicon is untested.
6. How big is the prior-belief bias when the agent reads other agents' hedged claims? Only an indirect proxy (d04).
7. Does converting words to numbers inside the reasoning chain preserve decisions (not only arithmetic)? d09 and d13 say not fully.
8. Does banning "possible" and "unlikely" (Kent and Mandel advice) reduce spread in agent output? No test.
9. Do framing and severity effects, shown in humans, appear in LLM word meaning? Context sensitivity of calibration shown (d02, d16); severity claim is secondhand (d18).
10. Is there a 50-50 blip, or an endpoint or round-number artefact, in LLM numeric answers under word-only prompts? Hints only (d03, d05, d15).
11. Will the word to number gap (Petridis, Belem) shrink in the newest models? gpt_5.5 MARE 4.5 vs gpt_4o 7.1 suggests yes for round trip.
12. Do ICD-style words change a reader model's decisions in a way the numbers alone do not (the d13 effect in LLM readers)?

## 11. Sources

Marks: [V] opened and read this series; [M] snippet or secondhand only.

**Human studies and reviews**
- [V] Kent (1964) Words of Estimative Probability. CIA Studies in Intelligence. https://www.cia.gov/resources/csi/static/Words-of-Estimative-Probability.pdf (a01-a04, b01-b03)
- [V] Heuer (1999) Psychology of Intelligence Analysis, ch. 1. https://www.cia.gov/resources/csi/static/Pyschology-of-Intelligence-Analysis.pdf (a05)
- [V] Dhami and Mandel (2021) Words or numbers? Communicating probability in intelligence analysis (preprint). https://osf.io/preprints/psyarxiv/zkvcf (a06-a09); published version [M] https://doi.org/10.1037/amp0000637 (c27)
- [V] Wintle, Fraser, Wills, Nicholson, Fidler (2019) Verbal probabilities: Very likely to be somewhat more confusing than numbers. PLOS ONE. https://doi.org/10.1371/journal.pone.0213522 (a10, a11, b05-b08)
- [V] Mandel and Irwin (2021) Facilitating sender-receiver agreement in communicated probabilities: Is it best to use words, numbers or both? Judgment and Decision Making 16(2). https://doi.org/10.1017/S1930297500008603 ; copy https://www.sas.upenn.edu/~baron/journal/20/200930/jdm200930.pdf (a12, a13, b10-b12, b28)
- [V] Mandel and Irwin (2021) On measuring agreement with numeric intervals (re-analysis of Wintle). https://pmc.ncbi.nlm.nih.gov/articles/PMC7971511/ (b09)
- [V] Fagen-Ulmschneider (2015) Perception of Probability Words. https://waf.cs.illinois.edu/visualizations/Perception-of-Probability-Words/ and https://raw.githubusercontent.com/wadefagen/datasets/master/ (a14, b04)
- [V] Friedman, Baker, Mellers, Tetlock, Zeckhauser (2018) The Value of Precision in Probability Assessment. International Studies Quarterly. https://academic.oup.com/isq/article/62/2/410/4996105 (a27)
- [V] Bodenberger and Thommes (2025) Words or numbers? How framing probabilities in words affects decisions. https://arxiv.org/abs/2502.06241 (d13, d14)
- [M] Mandel, Wallsten, Budescu (2021) Numerically bounded linguistic probability schemes. https://doi.org/10.1029/2020EF001526 (a28)
- [M] Budescu, Broomell, Por (2009) Improving communication of uncertainty in the reports of the IPCC. https://doi.org/10.1111/j.1467-9280.2009.02284.x (a29, b13)
- [M] Wark (1964) The Definition of Some Estimative Expressions. CIA Studies in Intelligence. https://www.cia.gov/resources/csi/ (a30)
- [M] Bruine de Bruin et al. (2000) Verbal and numerical expressions of probability: "It's a fifty-fifty chance". https://doi.org/10.1006/obhd.2000.2893 (b14)
- [M] Wallsten, Budescu, Rapoport, Zwick, Forsyth (1986) Measuring the vague meanings of probability terms. https://doi.org/10.1037/0096-3445.115.4.348 (b15)
- [M] Lenhardt et al. (2020) US National Weather Service tweets. https://doi.org/10.1175/WCAS-D-19-0092.1 (b27)
- [M] Intelligence and National Security (2026) review on promoting and evaluating... https://www.tandfonline.com/doi/full/10.1080/02684527.2026.2635695 (d19)

**LLM and AI studies**
- [V] Sileo and Moens (2023) Probing neural language models for understanding of words of estimative probability. https://arxiv.org/abs/2211.03358 (a15, a16, b19, c01, c02; table rows garbled, do not quote per-task numbers)
- [V] Tang, Shen, Kejriwal (2024) An Evaluation of Estimative Uncertainty in Large Language Models. https://arxiv.org/abs/2405.15185 (a17, a18, b20, b21, c03-c05)
- [V] Belem, Kelly, Steyvers, Singh, Smyth (2024) Perceptions of Linguistic Uncertainty by Language Models and Humans. https://arxiv.org/abs/2407.15814 (a19, a20, b16-b18, c12-c14)
- [V] Zhou, Hwang, Ren, Sap (2024) Relying on the Unreliable: The Impact of Language Models' Reluctance to Express Uncertainty. https://arxiv.org/abs/2401.06730 (a21)
- [V] Zhou, Jurafsky, Hashimoto (2023) Navigating the Grey Area: How Expressions of Uncertainty and Overconfidence Affect Language Models. https://arxiv.org/abs/2302.13439 (c19)
- [V] Yona, Aharoni, Geva (2024) Can Large Language Models Faithfully Express Their Intrinsic Uncertainty in Words? https://arxiv.org/abs/2405.16908 (a22, c18, d12)
- [V] Steyvers et al. (2025) What Large Language Models Know and What People Think They Know. https://arxiv.org/abs/2401.13835 (a23, c21)
- [V] Kim, Liao, Vorvoreanu, Ballard, Vaughan (2024) "I'm Not Sure, But...": Examining the Impact of LLMs' Uncertainty Expression on User Reliance and Trust. https://arxiv.org/abs/2405.00623 (c20)
- [V] Tian et al. (2023) Just Ask for Calibration. https://arxiv.org/abs/2305.14975 (c22)
- [V] Petridis, Pelechrinis, Obradovic (2026) How Unlikely Is "Unlikely"? https://arxiv.org/abs/2608.26327 (a24, b22, b23, c06-c09, d15)
- [V] Duan, Liu, Liu, Xu, Chen (2026) "very likely" Means "uncertain"? https://arxiv.org/abs/2610.00083 (a25, c10, c11)
- [V] Tao et al. (2025) Can Large Language Models Express Uncertainty Like Human? https://arxiv.org/abs/2509.24202 (a26, c15, c16)
- [V] Eikema et al. (2025) Teaching language models to faithfully express their uncertainty. https://arxiv.org/abs/2510.12587 (c17); Vogel et al. (2022) meta-analysis of verbal probability phrases, secondhand from that paper [M c26]
- [V] Schrader et al. (2024) QUITE: Quantifying Uncertainty in Natural Language Text in Bayesian Reasoning Scenarios. https://arxiv.org/abs/2410.10449 (b24)
- [V] Tabach (2026) Does slightly mean somewhat? Vague intensity words in LLM agents. https://arxiv.org/abs/2605.21827 (c23)
- [V] Gani, Meskin, Liu, Cohan (2026) Quantifying faithful confidence. https://arxiv.org/abs/2606.03969 (c24; front matter only, treat as [M] for numbers)
- [V] Cerda-Mardini, Chandar, Madathil (2026) Consistent but Miscalibrated. https://arxiv.org/abs/2607.03882 (d01-d03); [M] Jackson et al. (2025) severity claim as cited there (d18)
- [V] Jhang (2026) Hearsay or Fact? https://arxiv.org/abs/2610.27745 (d04, d05)
- [V] Wang et al. (2026) On the pitfalls of verbalized confidence priors. https://arxiv.org/abs/2609.32470 (d06, d07)
- [V] Wang et al. (2026) Rethinking Prospect Theory for LLMs. https://arxiv.org/abs/2508.08992 (d08, d09)
- [V] Terranova, Birch, Ross (2026) Internal, verbalised and perceived confidence. https://arxiv.org/abs/2611.37283 (d10, d11)
- [V] Ulmer, Lorson, Titov, Hardmeier (2026) Anthropomimetic uncertainty. https://arxiv.org/abs/2507.10587 (d16)
- [V] Jamshidi (2026) Collective hallucination in multi-agent LLMs. https://arxiv.org/abs/2606.07941 (d17)
- [M] Maloney, Dal Martello, Fei, Ma (2024) A comparison of human and GPT-4 use of probabilistic phrases. https://doi.org/10.1038/s41598-024-56740-5 (b25, c25)
- [M] Yona et al. via Belem (b26) is the same paper as above.

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 15 established claims: 5 confirmed as written, 10 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **E02.08-K02** (reworded: the sources support less). Fagen-Ulmschneider's page (author's own conclusion: changed very little) rests on an informal social-media convenience sample (123, mostly undergraduates), compares only to Kent's scale and a NATO study (no Wark comparison on the page), notes Improbable/Unlikely mismatches with Kent, and b04/a14 are the same author; Dhami and Mandel does not test stability. Corrected claim: An informal 2015 survey of 123 mostly student respondents (Fagen-Ulmschneider) found medians for most probability words near Kent's 1964 scale and older NATO-era findings, with exceptions such as improbable and unlikely (about 10-20% vs Kent's ~50% group); the author concludes perceptions have changed little since the 1950s, but this is one convenience sample, not a stability test.
- **E02.08-K04** (now single-source: the sources are not independent). Wintle et al. (924 participants) and Mandel and Irwin (a reanalysis of the same data) are one dataset; Bodenberger and Thommes tested verbal vs numeric framing, not words with bracketed numbers; ~46-47% used the table link/tooltip at least once (Wintle), and tooltip/table gains were small but nonzero (overlap 39-40% vs 32% control).
- **E02.08-K09** (reworded: the sources support less). Dhami and Mandel show US and UK lexicon terms do not map onto the prescribed ranges (UK 'highly unlikely' 10-20% vs 8-10%; US 'likely' 55-75% vs 75-80%) and Wintle confirms 'unlikely' is the least consistent ICD 203 term, but Wintle also found context-free readings matched ICD 203 'reasonably well', and NATO's lexicon was not tested in either source. Corrected claim: ICD 203 and the UK PHIA lexicon only partly match how people read the words: several terms fall outside the prescribed numeric ranges (e.g. UK 'highly unlikely', US 'likely'), agreement is weakest for 'unlikely' and 'likely', and 'unlikely' is the least consistent term in Wintle et al.; the NATO lexicon was not tested in the sources reviewed.
- **E02.08-K14** (reworded: the sources support less). Petridis et al. confirm explanation lowers within-model variance but raises cross-model disagreement; scale inversion is one traced trial (and an occasional behaviour that appears inconsistently across trials), not 'some models invert the scale'; Wang et al.'s under-5%-below-0.5 holds for three small models (Qwen3-8B, Gemma4-E2B, OLMo3-7B, 0.61-4.9%) giving numeric math-problem confidence, not verbal probability words from reasoning models in general; Tang et al. abstract does not mention chain of thought. Corrected claim: Asking models to explain before mapping probability words to numbers does not reliably fix the mapping (Petridis et al. 2026, 19 models): within-model variance falls for most models but cross-model disagreement rises, and in at least one traced trial a model inverted the scale (answering 90% for an impossible event) or defaulted to 50%. Separately, three small reasoning models (Qwen3-8B, Gemma4-E2B, OLMo3-7B) put fewer than 5% of numeric confidences on math problems below 0.5 (Wang et al. 2026).
- **E02.08-K15** (reworded: the sources support less). Numbers match Zhou et al. (5% of base-prompt answers have any epistemic marker; 20% vs 14% strengtheners vs weakeners is the average over prompted templates excluding the base prompt, not unprompted behaviour; 53% of certainty-marked generations correct, random 25%; MMLU multiple choice, 2023-era models); Yona et al. independently find models give no hedging in vanilla mode and are poor at faithful uncertainty. Corrected claim: In MMLU-style multiple-choice tests of 2023-era models (Zhou et al. 2024), only 5% of answers under the base prompt carried any epistemic marker; when prompted to express confidence, models used strengtheners more than weakeners (20% vs 14% on average) and only 53% of certainty-marked answers were correct (random 25%); Yona et al. likewise found no hedging in vanilla mode and poor faithfulness of expressed uncertainty.
- **E02.08-K16** (number corrected). Tao et al. Table 3 gives gpt-5 SimpleQA AUROC LC 0.504, LC+ 0.528, VNC (verbalised numeric) 0.723; the claim pairs 0.528 with 0.723 as if LC to LC+, misreading columns. Corrected claim: Default hedges carry almost no signal about correctness (AUROC near 0.5; gpt-5 SimpleQA 0.504). Telling the model to hedge when uncertain helps modestly or unevenly (gpt-5 0.504 to 0.528; claude-3-5-haiku 0.545 to 0.714; gpt-5-nano 0.694 to 0.797); verbalised numeric confidence for gpt-5 reaches 0.723; fine-tuning Qwen3-8B with LoRA on 200 SimpleQA questions is reported to improve further.
- **E02.08-K17** (reworded: the sources support less). Duan (GPT-4o GSM8K 0.41 to about 0.6; very likely 0.355 vs 0.853), Wang (order stable, absolute values differ) and Ulmer (calibration varies by context and subject) verified, but Tao's mapper (MSE 50.68 vs 183-385) is trained on human annotations and is compared with LLM-prompted mappers, not with a human word-to-number table, so it is not evidence that a model-specific map beats the human table. Corrected claim: Human-derived word-to-number tables do not transfer to a given model's own hedges: a model-specific fitted map (VOCAL) beat the human table (GPT-4o GSM8K AUROC 0.41, below chance, vs about 0.6); separately, a DistilRoBERTa mapper trained on human hedge annotations beat LLM-prompted mappers (MSE 50.68 vs 183-385). The ordering of words transfers across models but absolute values do not (Wang), and word calibration varies by context and subject for the same model (Ulmer).
- **E02.08-K22** (reworded: the sources support less). QUITE says GPT-4 solves 8.7% of all WEP-premise cases (evidential/explaining-away backward reasoning fails for all models except ProbLog-FT), not 8.7% of backward premises specifically; Sileo and Moens zero-shot numbers (GPT-2 45.6, RoBERTa 53.2, RoBERTa-MNLI 54.6, chance 50) are for small encoders/GPT-2, and Wang et al. support the lossless-conversion caveat. Corrected claim: LLMs fail at Bayesian reasoning with words of estimative probability as premises: GPT-4 reached the correct answer in only 8.7% of all WEP-premise cases in QUITE, and all models except the neuro-symbolic ProbLog-FT fail on backward (evidential, explaining-away) reasoning; off-the-shelf GPT-2 and RoBERTa models score near chance on WEP-UNLI (45.6-54.6, chance 50). Mapping words to matched numbers does not give the same decisions (Wang et al.), so converting words first is not proven lossless.
- **E02.08-K23** (now single-source: the sources are not independent). Gani et al. (2026) abstract directly supports the claim for reasoning models, but Yona et al. (2024, listed twice) tested only GPT-3.5/GPT-4/Gemini non-reasoning models, so only one source speaks to reasoning models.
- **E02.08-K27** (now single-source: the sources are not independent). Yona et al. supports it (best prompted cMFG 0.63 GPT-4-Turbo, 0.70 Gemini Ultra, baseline 0.5; most models 0.51-0.59), but Terranova et al. does not test whether uncertainty prompts improve faithfulness, so only one source backs the claim.
- **E02.08-K03** (now single-source: only one opened source, code check).
