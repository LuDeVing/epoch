# Cross-language domains: deep document

*Subfield A15.07. Scope: colour, space, time, number, numeral classifiers, grammatical gender and tense, as tests of whether the language you speak shapes how you think. Evidence ids (a01..d19) point to evidence_a-d.jsonl. Claim ids (A15.07-K01..K22) point to claims.jsonl. Status tags: [E] established, [S] single-source, [C] contested.*

*Overall verdict for our agent: background only. Most human effects are small, conditional, or failed to replicate. The useful parts are two LLM-side findings: forced verbalisation hurts perceptual and pattern tasks (K17), and telling a model which spatial frame to use did not help (K15).*

## 1. What it is

The Sapir-Whorf (linguistic relativity) question: does the language you speak change what you perceive, remember, or decide? Two versions exist.
- Strong (determinism): language fixes thought. Almost nobody defends this now.
- Weak (relativity): language biases thought a little, in some tasks, under some conditions.

Five test domains, each with a classic study:
1. Colour. Do colour words change discrimination and memory? (Brown and Lenneberg 1954; Berlin and Kay 1969; Winawer et al. 2007.)
2. Space. Do absolute ("north") vs relative ("left") frames in a language change spatial memory? (Levinson; Pederson et al. 1998.)
3. Time. Do vertical vs horizontal time metaphors change time reasoning? (Boroditsky 2001.)
4. Number. Can people without number words handle exact quantity? (Gordon 2004; Frank et al. 2008.)
5. Grammar. Does grammatical gender or future-tense marking change object description or saving? (Boroditsky et al. 2003; Chen 2013.)

Why a thinking-schema project looks at it. An LLM is a language system. If language shapes thought, then the language of the prompt, the verbalisation of a step, or the frame stated in text might change answers. The honest finding is that human evidence is thin, so we use it as a source of testable hypotheses, not of design rules.

Two kinds of effect matter for the agent:
- Online effects: language acts during the task and vanishes when the language system is busy. The verbal-interference result is the clearest case (a05, d06).
- Offline or structural effects: language reshapes perception for good. The evidence for these is weak (d11).

## 2. History and theories in depth

**1954, Brown and Lenneberg.** English speakers recalled and recognised Munsell chips. Colours that were easier to name were remembered better. Lenneberg and Roberts (1953) added that Zuni has one word for yellow and orange and that Zuni speakers had more trouble with those colours (a01, secondary source only). Problem: focal colours are both easy to name and perceptually special, so naming ease and perception are confounded (K01).

**1969, Berlin and Kay.** Eleven basic colour categories; terms are added in a fixed order (black/white, red, green or yellow, blue, brown, then purple/pink/orange/grey). Wikipedia summary: 20 languages elicited directly, 78 more by translation (a02, b24; primary text not opened). This was the universalist counter-move: naming is not arbitrary.

**1972, Rosch Heider (Dani).** Dani, with two colour terms, were said to remember focal colours as well as English speakers. Roberson, Davies and Davidoff (2000) tried to replicate with Berinmo (5 basic terms) and found no focal advantage once response bias was controlled (a08, snippet only). Roberson et al. (2005) then reported that Himba categorical perception follows Himba boundaries (a09; 31 Himba named colours, basic terms covered 86.2% of stimuli vs 89.2% for Berinmo).

**1999 to 2006, revision.** After the World Color Survey (WCS, 110 languages) and Yele Dnye (3 basic terms by Levinson's criteria), the strict seven-stage sequence was replaced by three partition rules (black/white, warm/cool, red) plus a general rule (a03). Kay and Regier (2006) argued Berinmo boundaries are typical of WCS languages, and said two questions must be kept apart: is naming arbitrary (no), and does naming affect cognition (maybe) (a10).

**2006, Gilbert, Regier, Kay, Ivry.** The category effect on colour discrimination appeared only in the right visual field (left hemisphere, the language side). Verbal working memory load removed it; a spatial load did not (a07).

**2007, Winawer et al., Russian blues.** Russian forces a choice between siniy (dark blue) and goluboy (light blue). Russian speakers discriminated across that boundary faster, and the advantage vanished under verbal interference (a04, a05, d06). It became the flagship result for "online" language effects. Later work weakened it (section 5).

**2001, Boroditsky, time.** Mandarin uses vertical time words (shang/xia). English speakers were primed faster by horizontal spatial primes; Mandarin speakers were faster after vertical primes on temporal questions (a15, d07). This is the most replication-challenged result in the file (section 5).

**1998 to 2006, space.** Pederson et al. (1998) and Levinson et al. (2002) reported that speakers of absolute-frame languages (Tzeltal, Guugu Yimithirr) solve rotation tasks in the absolute frame, Dutch speakers in the relative frame. Li and Gleitman (2002) argued this was a task effect. Haun et al. (2006) extended it to children and all great ape genera, and concluded that spatial cognition varies with language and culture while great apes show a default that culture can override (a22, a23). Originals not opened.

**2004 to 2008, number.** Gordon (2004): Piraha (one-two-many system) were poor above three and had a constant coefficient of variation, a signature of analogue magnitude. Frank et al. (2008) retested: Piraha matched large sets perfectly when matching could be done directly and failed when memory was required. Conclusion: number words act as a cognitive technology for exact, remembered quantity (a24, a25). Pitt, Gibson and Piantadosi (2022) extend this: exact large numbers need the verbal count range (d18, snippet).

**2003 to 2019, gender.** Boroditsky et al. (2003) found German and Spanish speakers describe the same object with adjectives biased by grammatical gender. Mickan et al. (2014) failed to replicate it. Samuel, Cole and Eacott (2019) reviewed the whole field (b08).

**2013 to 2018, tense and saving.** Chen (2013): speakers of languages with strong future-time marking save less. Roberts, Winters and Chen (2015) controlled for shared language history. Thoma and Tytus (2018) found the prediction failed in five languages (b05, a34).

**Competing theories.**
- Universalism: perception and cognition are shared, naming follows perception. Supported by compression and universals (K02).
- Weak relativity as online labelling: language is a tool used when the task invites it, removed by verbal load (a05, a07).
- Bayesian category adjustment (Cibelli et al. 2016): categories bias memory more when perceptual memory is uncertain (b01).
- Cultural-cognitive rival: writing direction, not metaphor, explains left-to-right time (b14).
- Efficient communication: colour categories are near-optimal compressions shaped by use (a11, a12, a13).

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Colour naming is constrained by universals | Berlin-Kay partition vs corpus metrics: Goodman-Kruskal gamma 0.96 over 2,491 languages; 14 metrics | McCarthy 2019 (c14) | [E] |
| Languages compress colour space near-optimally | information-bottleneck fit on WCS; exact figures not in abstract | Zaslavsky 2018, Regier 2007 (a11, a12) | [E] |
| Warm colours are communicated better than cool across 110 WCS languages | 110 languages; plus Tsimane', Spanish, English data | Gibson 2017 (a13) | [E] |
| Russian blues: cross-boundary advantage, near colours only | Russian no load 1164 vs 1288 ms; spatial load 1162 vs 1270; verbal load 1325 vs 1260; English 900 vs 914. N=21 per group | Winawer 2007 (d06) | [C] |
| Verbal interference cancels the advantage | 124 ms vs -64 ms; t(20)=2.93, p=.0082; category x interference F(2,40)=5.3, p=.009 | Winawer 2007 (d06, a05) | [C] single lab, small N |
| Colour effect only in right visual field | advantage right field only; removed by verbal load, not spatial load | Gilbert 2006 (a07) | [C] not in Winawer text (d06) |
| Russian blues re-test | no advantage at sinij/goluboj; advantage at goluboj/zelenyj; boundary shifts with lightness context; 2 experiments | Martinovic 2020 (a06, d12) | [C] |
| Early EEG response to blue/green tracks luminance, not category | Exp 1 N=27, BF10=0.301; Exp 2 N=36, BF10 warm 0.134, cool 0.436; Exp 3 N=25 (preregistered), hue BF10=0.197 | Martinovic 2026 (d11) | [S] |
| Memory bias follows language categories (Bayesian model) | Study 1 N=20, 19 hues, 5 trials per hue; swapping the category model between languages worsens fit | Cibelli 2016 (b01, b02) | [E] |
| Himba and Berinmo show own-language categorical perception | basic terms cover 86.2% (Himba, 31 speakers) vs 89.2% (Berinmo); 22 / 24 / 12 Himba in the three experiments | Roberson 2005 (a09) | [C] Kay and Regier 2006 reply (a10) |
| English speakers faster on time questions after horizontal primes | 2128 vs 2300 ms; F(1,25)=13.76, p<.01; N=26 English, 20 Mandarin | Boroditsky 2001 Exp 1 (d07) | [C] |
| Mandarin vertical bias tracks age of English acquisition | N=25, bias 54 ms; r=.47 (p<.01) with age; r=.12 with years of exposure | Boroditsky 2001 Exp 2 (d08) | [C] |
| 90-trial training with vertical terms moves English speakers | N=70 English undergraduates | Boroditsky 2001 Exp 3 (d08) | [C] |
| Mandarin vertical time mapping in a non-linguistic task | N=59 English + 75 Mandarin; vertical interaction F(1,128)=4.01, p<.05; Exp 2 N=377 | Fuhrman 2011 (d09, d10, b13) | [C] |
| Failed replications of Boroditsky 2001 | Chen: 3 or 4 attempts; January and Kako: 6 attempts; Chen corpus count about 36% of Mandarin time metaphors vertical | Chen 2007, January and Kako 2007 (a17, a18, b15-b17) | [C] |
| Time direction follows writing direction | English left-to-right t(56)=7.96 by items; Hebrew opposite | Fuhrman and Boroditsky 2010; Fuhrman 2011 (a20, b14) | [E] |
| Spatial frame covaries with language (Tzeltal, Guugu Yimithirr, Dutch) | percentages not opened | Levinson 2002; Pederson 1998 (a22) | [C] |
| Piraha poor beyond 3, constant coefficient of variation | sample not in abstract | Gordon 2004 (a24) | [E] pattern, [C] cause |
| Piraha match large sets when direct matching allowed, fail with memory | accuracy figures not read | Frank 2008 (a25) | [E] |
| Grammatical gender and thought: weak and task-dependent | 43 studies, N=5,895, 158 samples: 32% support, 24% mixed, 43% no support; without the N=1,029 study 38/28/34 | Samuel 2019 (b08) | [E] counts not re-verified (d17) |
| Gender support depends on task | sex-assignment 66% support; animate targets 100% vs inanimate 33%; voice-choice 69% (two-gender languages) | Samuel 2019 (b09) | [S] |
| Gender effect on adjectives vanishes when meaning is controlled | MI(A;G) 0.2-0.5 before control; about 1e-3 to 1e-5 after; 5 languages | Stanczak 2024 (a27, b12) | [E] |
| Embeddings: lemmatising removes gender signal | classifier beats baseline by up to 30 points with inflected contexts; at baseline with lemmas; 9 languages | Kann 2019 (a26, b11) | [E] |
| Strong future-tense languages save less | 39% to 57% less likely to report saving; coefficient 0.453 original vs 0.458 re-test; strictest control logit 0.28, SE 0.15, p=.066; PGLS 0.91, p=.03 in one version | Roberts 2015 (b05, b06) | [C] |
| Savings track phylogeny | r=0.091, p=.009; phylogenetic vs geographic distance r=0.376 | Roberts 2015 (b07) | [E] |
| Tense effect failed in five languages | Chinese, German, Danish, Spanish, English; three studies; persisted under controls | Thoma and Tytus 2018 (a34) | [C] |

Caveats. Many 1954-2008 lines were read only as abstracts or Wikipedia summaries, so sample sizes are missing (a01, a02, a19-a25). The Samuel 2019 counts could not be re-opened (d17). Winawer, the MMLU-ProX table and Martinovic 2026 were read through a summarising fetch.

## 4. Mechanisms and models

### 4.1 Verbal-interference model of colour effects (online labelling)
On a discrimination trial, the label retrieved for each stimulus adds a category signal to the perceptual signal. Near a category boundary the label difference helps. If the language system is busy (digit rehearsal), the label is not available and the advantage drops. A spatial load does not remove it.
Engineer's version:
```
decision = perceptual_distance(a,b) + w * [label(a) != label(b)]
w = w0 if label channel free else ~0
```
Winawer numbers: advantage 124 ms free, 109 ms spatial load, -64 ms verbal load (a05, d06).

### 4.2 Bayesian category adjustment (Cibelli et al. 2016)
Memory of a stimulus is a weighted blend of a noisy fine-grained trace and the category prototype. The weight on the prototype grows as trace noise grows. One free noise parameter is fitted per group; language-specific naming models fit own-language data better than swapped models (b01, b02, b04).
`estimate = (trace/s_trace + prototype/s_cat) / (1/s_trace + 1/s_cat)`
Prediction: language effects are bigger when information is uncertain or degraded.

### 4.3 Efficient compression (Zaslavsky 2018; Regier 2007)
Languages choose category systems that trade complexity (number of categories) against communicative accuracy. Information bottleneck: minimise `I(M;W) - beta * I(W;U)`, where M is meaning, W word, U the listener's reconstruction. Real colour systems lie near the optimal frontier (a11, a12). Baronchelli et al. (2010) show that the human just-noticeable difference alone is enough, in an agent-based naming game, to produce the universal tendencies (a14). For the agent: category systems are shaped by use and cost, not arbitrary.

### 4.4 Reference-frame representation (space)
Three frames: absolute (fixed compass), relative (viewer-centred), intrinsic (object-centred). A statement like "left of the car" is ambiguous until the frame is fixed. LLM and VLM spatial failures are mostly frame failures (c09, d01). Engineer's version: represent every spatial relation as a tuple (relation, relatum, frame, origin) and convert in code, never by the model's mental rotation.

### 4.5 Space-time metaphor
Time is read from a spatial axis. Axis choice depends on language (Mandarin vertical), writing direction (left-right), and short training (Boroditsky Exp 3; Hendricks and Boroditsky 2017, snippet c22). Candidate mechanisms: priming of a spatial schema (a15) or a task-level key mapping (d09). Fuhrman 2011 shows the vertical mapping in a non-linguistic key task (d09).

### 4.6 Approximate vs exact number
The approximate number system gives noisy magnitudes with constant coefficient of variation. Exact number above about 3 needs a learned count routine ("cognitive technology"). Without it, memory-based matching fails but direct one-to-one matching works (a24, a25). Engineer's version: LLM counting of large sets needs an external exact routine (code).

### 4.7 Grammatical-feature sharing in LLMs
Sparse autoencoders on Llama-3-8B and Aya-23-8B, layer 16, 23 Universal Dependencies languages: number, gender and tense features are shared across languages. Overlap is up to 50% for gender; 40.6% is shared between singular number and masculine gender; ablating all multilingual features leaves 61% against 64% (c17, d03). No link to accuracy gaps was measured (K18).

### 4.8 Verbal overshadowing in LLMs (Liu et al. 2025)
Human basis: describing a robber hurt recognition, 38% vs 64% (Schooler and Engstler-Schooler 1990, cited in d15). LLM test: forced chain of thought on tasks where verbalising hurts people. Implementation: zero-shot and CoT arms on the same item; compare accuracy (d15).

## 5. What holds up

**Holds up.**
- Colour naming universals and compression (K02): five independent sources (a02, a10-a12, c14).
- Memory shows a language-category bias that grows with uncertainty (b01, b02); the Bayesian model fits three data sets.
- Writing direction shapes the horizontal time axis (a20, b14).
- Gender effects vanish once the noun's meaning is controlled (a27, b12, a26).
- Word embeddings carry gender-adjective associations only through overt gender marks (a26, b11).
- Number words matter for exact memory-based quantity, not for approximate quantity (a24, a25).

**Failed or weak.**
- Boroditsky 2001 vertical time: Chen (2007) failed to replicate (3 or 4 attempts, depending on source); January and Kako (2007) failed 6 times. Fuhrman 2011 and training studies support a weaker, task-dependent effect (K05).
- Russian blues: Martinovic 2020 found no advantage at sinij/goluboj and a context-dependent boundary; Martinovic 2026 EEG (N 27/36/25, one preregistered) found luminance, not category, drives the early response; an Italian-blues preprint is null (d12). No preregistered behavioural study with N above 100 was found (K20).
- Grammatical gender: Mickan et al. (2014) failed to replicate Boroditsky 2003 (b10); 43% of 158 samples show no support (b08).
- Future tense and saving: the effect size survives controls (0.453 vs 0.458) but significance does not (p=.066); a five-language test failed (a34, b05). Both statements are true; quote both.
- Boroditsky's bilingual result: bias tracked age of acquisition (r=.47), not exposure (r=.12), with N=25 (d08).

**Moderators that appear in the data.**
- Task type: sex-assignment 66% support, lower elsewhere (b09).
- Animacy: 100% support for animate targets vs 33% for inanimate (b09).
- Verbal load: removes the colour category advantage (a05, a07, b03).
- Visual field: right only in Gilbert 2006 (a07). Not tested in the Winawer 2007 text (d06).
- Colour distance: the Winawer effect is for near colours only (d06).
- Lightness and frequency context: shifts the boundary (a06).
- Phylogeny and geography: confound savings and tense (b07).

**Interventions that worked.** Short training with above/below time words moved English speakers toward the Mandarin pattern (d08; 90-trial training, N=70). Teaching vertical metaphors changed later non-linguistic representation (c22, snippet). Verbal load removed the colour advantage (a05).

**Interventions that did not work.** Telling a VLM the frame did not raise accuracy for non-default frames (d01). Chain of thought did not help perception-like tasks (d15). Controlling for noun meaning removed the gender effect (a27).

**Disagreements between sources.** Chen 2007 replication count (3 vs 4 vs 6; b15, b17, a17, a18). Samuel 2019 (32% vs 38%, depending on the large study). Roberts 2015 (effect size kept, significance lost). Babel reversed Chinese chain: 76.5% in the text, 76.8% in the appendix (a32, b19); cite as "about 76.5-76.8".

## 6. Language models

All LLM colour studies are correlational probes. None tests whether the language effect changes agent answers.

**Colour representation without grounding.**
- Abdou et al. 2021 (a28, b21, c01, c02): BERT, RoBERTa, ELECTRA colour-term embeddings align with CIELAB. 330 Munsell chips, 51 term annotations each, 18 terms. RSA Kendall tau about 0.19-0.26 in context settings (up to 0.33 for one no-context run); fastText baseline 0.23; PMI baselines 0.11-0.17; permuted control n.s. Warm colours align better than cool; blue and green clusters rank worst. A controlled sentence template raises selectivity.
- Loyola et al. 2023 (c03): about 1 million colour descriptions; alignment falls as descriptions become abstract or subjective.
- Mukherjee et al. 2024 (a29): GPT-4 colour-concept associations for 71 colours, mean r(69)=.67 vs human split-half .93; best for peaked concepts (5 fruits r=.80, equal to an image method at .79).
- Loyola et al. 2026 (a30): in multilingual LMs alignment peaks in middle layers and collapses toward the output. Warm/cool probe: Mistral-7B 96.7% at layer 6, Llama-3.1-8B 95.0% at layer 4, Qwen2.5-7B 90.8% at layer 2 (chance 50%).
- Color Names in VLMs 2025 (c12, c13): 5-6 VLMs on the Berlin-Kay 330 chips: 94-98% agreement with human focal colours (111 saturated chips), 70-83% on all 330; 21 shared terms; constrained models (over 88% in common terms) vs expansive (under 60%).
- Maharjan and Cangelosi 2026 (a31): Jina-CLIP v2, light/dark blue boundary moves to higher lightness under a Russian frame; English-French boundaries overlap. A Russian-blues analogue in one VLM.
- McCarthy 2019 (c14): 2,491 languages; gamma 0.96.
- Monroe et al. 2018 (c15): neural speaker on English and Mandarin colour games recovers each language's system; bilingual pragmatic informativeness about 71.8-72.9%.
- NeLLCom-Lex 2026 (c16): agents in referential games develop non-convex categories; convexity human 0.54 vs 0.18 after plain RL.

**Gender.**
- Kann 2019 (a26): lemmatised contexts take the classifier to baseline. Stanczak 2024 (a27): causal MI minuscule after control.
- Mihaylov and Shtedritski 2024 (c04): Mistral-7B and Llama2-7B describe gendered nouns; per-language classifier F1 0.52-0.68 (Czech 0.52, German 0.60, French 0.63, Greek 0.68); leave-one-language-out 0.45-0.64. LLMs show a gender-adjective bias, partly through gender marks (K09, K14).

**Prompt language and reasoning.**
- Babel, Wang et al. 2025 (a32, b19, b20, c07): Chinese-English causal chains, 400 samples (50 per condition). Qwen1.5-1.8B: forward 91.0 En vs 91.2 Zh; reversed or paraphrased 88.5 En vs 76.5-76.8 Zh. Llama-3.2-3B: 27.0 En vs 56.8 Zh (direction reversed). Qwen1.5-14B: 96.8 vs 96.0; 72B: 95.5 vs 92.2; paraphrased 14B 97.5 both; 32B non-monotonic (90.5 En, one domain at 46.0). SVCCA: EN vs ZH original 0.73, EN forward vs reversed 0.64, ZH forward vs reversed about 0.46. The gap closes with scale.
- MMLU-ProX (d04): 29 languages, 36 LLMs, 11,829 questions per language. Qwen3-235B thinking: English 80.7, French 80.6, Swahili 70.8, Wolof 36.9. Non-thinking: English 73.5, Wolof 26.6. DeepSeek-R1 beats V3 by 4.7 on average (Wolof +11.3, Yoruba +9.3). Gap up to 24.3%. The gap is a resource gap; reasoning mode shrinks it.

**Space.**
- COMFORT (c09, c10, d01, d02): 9 VLMs, 109 languages. GPT-4o with explicit frame: egocentric 78.3 (+4.6), intrinsic 53.4 (-1.9), addressee 49.1 (-5.7), aggregate 60.3 (-1.0). XComposer2 85.6 (-7.0) / 51.0 / 53.2; MiniCPM-V 72.4 / 49.9 / 52.9; LLaVA-1.5-13B egocentric 51.6 (-15.0). Aggregate change -1.0 to -6.0 for 7 of 9 models. Models keep the English convention across languages (Tamil intrinsic 52.0, Hausa 54.0, English 50.9); near-random in under-resourced languages (Konkani, Kurdish, Amharic).
- SpatialText 2026 (c11): text-only LLMs do well on explicit and allocentric facts and fail at egocentric perspective transformation. Per-model numbers not read.

**Time and tense.**
- Goli et al. (d14): GPT-3.5 and GPT-4 in 22 languages (10 weak future marking): larger-later 22% (GPT-3.5), 16% (GPT-4); chain of thought raises GPT-4 to 34.5%. Malay 37.2% / 29%, Russian 6.6% / 4.9%. Direction matches future-tense theory; GPT-3.5 is lexicographic; rank order depends on elicitation (K22).
- Temporal preferences (c18): 12 LMs; reasoning models shift to later options under future-oriented prompts; none manipulable by location.
- Discrete Minds (c19): Llama-8B accuracy 79.7 (easy) to 16.3 (hard); Llama-70B 91.3 to 40.1; reasoning DLlama-70B 87.9 to 94.3.
- Year-pair similarity (d19): LLMs follow Weber-Fechner compression; not a metaphor test.

**Verbalisation.** Liu et al. 2025 (d15), artificial grammar, zero-shot to CoT: GPT-4o 87.5 to 64.4; Claude 3 Opus 70.7 to 62.7; Gemini 1.5 Pro 68.0 to 61.95; Llama 3.1 70B 65.9 to 57.1; Claude 3.5 Sonnet 65.9 to 67.7 (n.s.); o1-preview 57.7 vs GPT-4o zero-shot 94.0 on a subset. Face recognition (chance 20%): GPT-4o 64.0 to 51.2; Claude 3 Opus 44.0 to 29.6; Gemini 66.0 to 54.6; Claude 3.5 Sonnet 97.8 to 94.8. No harm on logic (GPT-4o MNLI 53.2 to 93.9, CoT helped) or spatial intuition (p>=.28). Older models only.

**Feature sharing.** Brinkmann 2025: see 4.7. Wang et al. 2026 (b23, d05): 196 concepts, 81 languages, two multilingual models; sociocultural meaning aligns more than nature and motion meaning; less related languages differ more.

**Not found.** No LLM study of Piraha-style approximate number, numeral classifiers, Guugu Yimithirr frames, or space-time metaphors (c25, d16, K19). Search-negative, not proof.

## 7. What our agent should take

### Add now (established)
1. **Do not trust inflection cues as evidence of meaning** (G). [E] K09; a26, a27, b11, b12, c05, c06. A gender or number mark in text is a surface cue. Where a check depends on an inflected term, compare against a lemmatised or neutral form. Cheap, code-side.
2. **Exact large quantities are computed by code, not by the model** (G5, code selects). [E] K07, K11; a24, a25. Exact large-number handling needs an external routine in humans too. Fits the existing rule; no new SCHEMA.md element.
3. **Do not read text-only colour judgements as grounded** (memory note). [E] K11; a28, c01, c03, a29. Alignment with perceptual space is modest (tau about 0.26) and falls with subjectivity. Where a task needs a real colour value, use a lookup or measured input.
4. **Do not add a prompt-language heuristic** (G7). [E for the absence of support] K10, K13, K22. The human savings-tense link is contested; LLM prompt-language effects are resource gaps.
5. **Do not add a Whorf-style design element.** Nothing in section 4b changes. Established cross-language effects are universals (no action) or conditional human results.

### Test first
1. **No forced verbalisation on perceptual or pattern-learning steps** (G). [S] K17; d15, d06. Strongest LLM analogue of the Winawer verbal-interference result. Older models only. UNKNOWNS U1.
2. **Prompt-language switch at equal tokens for small models** (S0). [S] K13; a32, b19, b20, d04. Gap closes by 14B and in frontier models is a resource gap. Only worth testing if we run small models. U2.
3. **Do not rely on an explicit "use frame X" statement for spatial questions** (S0 / O6). [S] K15; d01, d02, c09. Negative result; an explicit-frame step must be tested before use, with code-side frame conversion as the alternative. U3, U4.
4. **Naming near category boundaries helps only near the boundary** (O6). [C] K03; d06. The Winawer effect is near-colour only. U5.
5. **Uncertainty raises category pull** (memory). [S] b01, b04. A noisy trace leans on prototypes. Test whether degraded input raises prototype answers. U6.
6. **Time-direction framing** (S0). [S] K16, K22; c18, d14. Future-oriented prompts shift reasoning-model patience. Check whether framing words change an agent's choices. U7.

## 8. Concrete tests on our bench

All tests: both arms at equal total tokens; same items; fixed seeds; paired comparison; 95% bootstrap CI.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 Verbal overshadowing | artificial-grammar classification (study 20 strings, classify 20 new), rule-induction puzzles, texture or face matching if a VLM is used | A: direct answer. B: forced step-by-step explanation | accuracy | B lower than A by 5 to 20 points on pattern items (GPT-4o 87.5 to 64.4 in d15); no drop on logic items |
| T2 Prompt language | BICAUSE-style reversed and paraphrased causal chains in two languages; MMLU-ProX subset | A: English prompt. B: second-language prompt | accuracy gap | under 2 points at 14B+; up to 12 points at 1.8B-3B |
| T3 Explicit frame (text only) | spatial puzzles with ambiguous left/right/front/back | A: plain. B: "use the object's frame". C: code-converted tuple (relation, relatum, frame) | accuracy per frame | B near A (COMFORT: -1.9 to -5.7); C above both if frame ambiguity is the failure |
| T4 Frame conversion in code | same items | A: model mental rotation. B: code-side transform | accuracy | B higher on non-egocentric items |
| T5 Boundary naming | graded categories near a threshold | A: label then judge. B: judge without label | accuracy near boundary vs far | label helps only near the boundary (Winawer: near yes, far no) |
| T6 Degraded input and category pull | items with noisy numeric or colour input | A: clean. B: noisy | share of answers equal to prototype | share rises with noise (Cibelli) |
| T7 Temporal framing | intertemporal choices with future vs present framing words | A: neutral. B: future-framed | share larger-later | B higher in reasoning models (c18) |
| T8 Gender cue | adjective or role choice for inflected nouns | A: original. B: lemmatised | bias rate | B near baseline (a26) |

Report setup cost and tokens in every arm (G7). A test passes only if it clears the "Add if" rule in UNKNOWNS.md.

## 9. What does not transfer, and why

- **Human perceptual effects (Russian blues, Himba, Berinmo).** They depend on a visual system and reaction times. The agent has no such system. Even in humans the early response tracks luminance (d11).
- **Time metaphors.** Replication failures (K05); the agent has no spatial time axis.
- **Piraha and number.** The mapping needs an approximate number system; the model has tokens. No LLM study found (K19).
- **Grammatical gender.** The signal is carried by overt marks (K09); no agent step depends on it except bias control.
- **Tense and saving.** Contested in humans and confounded with culture and phylogeny (b07). The LLM study (d14) uses old models and its effect depends on elicitation.
- **Prompt-language lever.** For frontier models the gap is resource-driven (d04). A language switch is not a thinking tool.
- **Efficient-compression models.** Useful theory, not an agent operation.
- **Sample sizes.** Most human cores are N 20-70 per cell. A design rule built on them would be fragile.

## 10. Open questions

1. Does prompt language change accuracy at equal tokens on reversed or paraphrased chains at 14B and above? (Partly closed: only a resource gap seen.)
2. Does a text-only explicit-frame statement help current LLMs? COMFORT says no for VLMs; SpatialText per-model numbers not found.
3. Original effect sizes: Boroditsky 2001 full tables; Samuel 2019 counts; Hendricks and Boroditsky 2017 (not found).
4. Is there any preregistered Russian blues replication with N above 100? None found.
5. Do multilingual feature-sharing results predict accuracy gaps? Not tested.
6. Do LLMs show Piraha-like approximate number behaviour or classifier effects? No study found.
7. Does verbal overshadowing hold in current reasoning models? Liu et al. used older ones.
8. Berlin-Kay 1969 and WCS primary counts have not been opened (Wikipedia only).
9. Do LLM colour boundaries shift with prompt language across several models? Only one VLM tested (a31).

## 11. Sources

[V] opened this session (per the opened flag in the evidence files), [M] snippet or summary only.

- [V] Brown and Lenneberg 1954, via Wikipedia: https://en.wikipedia.org/wiki/Linguistic_relativity_and_the_color_naming_debate (a01, a03, b24)
- [V] Berlin and Kay 1969, via Wikipedia: https://en.wikipedia.org/wiki/Basic_Color_Terms:_Their_Universality_and_Evolution (a02)
- [V] Winawer et al. 2007: http://lera.ucsd.edu/papers/pnas-2007.pdf ; https://pmc.ncbi.nlm.nih.gov/articles/PMC1876524/ (a04, a05, d06). [M] b26: https://doi.org/10.1073/pnas.0701644104
- [V] Martinovic, Paramei, MacInnes 2020: https://pubmed.ncbi.nlm.nih.gov/32276236/ (a06, d12). [M] b27
- [V] Gilbert et al. 2006: https://pubmed.ncbi.nlm.nih.gov/16387848/ (a07)
- [M] Roberson, Davies, Davidoff 2000: https://psycnet.apa.org/doiLanding?doi=10.1037%2F0096-3445.129.3.369 (a08)
- [V] Roberson et al. 2005: http://research.gold.ac.uk/5673/1/PSY_davidoff-robertson-color-categor (a09)
- [V] Kay and Regier 2006: https://lclab.berkeley.edu/papers/berinmo-cognition-in-press.pdf (a10)
- [V] Regier, Kay, Khetarpal 2007: https://pubmed.ncbi.nlm.nih.gov/17229840/ (a11)
- [V] Zaslavsky et al. 2018: https://pubmed.ncbi.nlm.nih.gov/30021851/ (a12)
- [V] Gibson et al. 2017: https://pubmed.ncbi.nlm.nih.gov/28923921/ (a13)
- [V] Baronchelli et al. 2010: https://arxiv.org/pdf/0908.0775 (a14)
- [V] Boroditsky 2001: http://lera.ucsd.edu/papers/mandarin.pdf (a15, a16, d07, d08)
- [V] Chen 2007: https://pubmed.ncbi.nlm.nih.gov/17070793/ (a17). [M] b15: https://doi.org/10.1016/j.cognition.2006.09.012
- [V] January and Kako 2007: https://pubmed.ncbi.nlm.nih.gov/16914131/ (a18). [M] b16: https://doi.org/10.1016/j.cognition.2006.09.011 ; [M] b17: https://www.researchgate.net/publication/258901641
- [V] Fuhrman et al. 2011: https://pubmed.ncbi.nlm.nih.gov/21884222/ ; https://doi.org/10.1111/j.1551-6709.2011.01193.x ; https://lera.ucsd.edu/papers/mandarin-time-3D.pdf (a19, b13, b14, d09, d10). [M] c21
- [V] Fuhrman and Boroditsky 2010: https://pubmed.ncbi.nlm.nih.gov/21564254/ (a20)
- [V] Casasanto and Boroditsky 2008: https://pubmed.ncbi.nlm.nih.gov/17509553/ (a21)
- [V] Levinson et al. 2002: https://pubmed.ncbi.nlm.nih.gov/12175571/ (a22)
- [V] Haun et al. 2006: https://pubmed.ncbi.nlm.nih.gov/17079489/ (a23)
- [V] Gordon 2004: https://pubmed.ncbi.nlm.nih.gov/15319490/ (a24)
- [V] Frank et al. 2008: https://pubmed.ncbi.nlm.nih.gov/18547557/ (a25)
- [V] Kann 2019: https://arxiv.org/abs/1910.09729 (a26, b11, c05)
- [V] Stanczak et al. 2024: https://arxiv.org/abs/2311.18567 (a27, b12, c06)
- [V] Abdou et al. 2021: https://arxiv.org/abs/2109.06129 ; https://aclanthology.org/2021.conll-1.9/ (a28, b21, b22, c01, c02)
- [V] Mukherjee et al. 2024: https://arxiv.org/abs/2406.17781 (a29)
- [V] Loyola et al. 2026: https://arxiv.org/pdf/2610.18331 (a30); Loyola et al. 2023: https://arxiv.org/abs/2311.13105 (c03)
- [V] Maharjan and Cangelosi 2026: https://escholarship.org/uc/item/3r30c3b5 (a31)
- [V] Wang et al. 2025, Babel: https://arxiv.org/abs/2506.16151 (a32, b19, b20, c07, c08)
- [V] Chakraborty et al. 2026, M2B: https://arxiv.org/abs/2608.12333 (a33)
- [V] Thoma and Tytus 2018: https://pubmed.ncbi.nlm.nih.gov/28833400/ (a34)
- [V] Cibelli et al. 2016: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0158 (b01-b04)
- [V] Roberts, Winters, Chen 2015: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0132 (b05-b07)
- [V] Samuel, Cole, Eacott 2019: https://doi.org/10.3758/s13423-019-01652-3 (b08-b10). [M] d17: https://pubmed.ncbi.nlm.nih.gov/31429058/
- [V] Yang 2025: https://www.scitepress.org/Papers/2025/139685/139685.pdf (b18)
- [V] Wang, Qin, Liu 2026: https://arxiv.org/abs/2610.30778 (b23, d05)
- [V] Wikipedia, Linguistic relativity: https://en.wikipedia.org/wiki/Linguistic_relativity (b25)
- [V] Mihaylov and Shtedritski 2024: https://arxiv.org/abs/2407.09704 (c04). [M] c20
- [V] Zhang et al. 2025, COMFORT: https://arxiv.org/abs/2410.17385 ; https://arxiv.org/html/2410.17385v2 (c09, c10, d01, d02)
- [V] SpatialText 2026: https://arxiv.org/abs/2603.03002 (c11)
- [V] Color Names in VLMs 2025: https://arxiv.org/abs/2509.22524 (c12, c13)
- [V] McCarthy et al. 2019: https://arxiv.org/abs/1910.01531 (c14)
- [V] Monroe et al. 2018: https://arxiv.org/abs/1803.03917 (c15)
- [V] NeLLCom-Lex follow-up 2026: https://arxiv.org/abs/2604.25674 (c16)
- [V] Brinkmann et al. 2025: https://arxiv.org/abs/2501.06346 (c17, d03)
- [V] Temporal Preferences in LMs 2025: https://arxiv.org/abs/2509.09704 (c18)
- [V] Wang et al. 2025, Discrete Minds: https://arxiv.org/abs/2506.05790 (c19)
- [M] Hendricks and Boroditsky 2017: https://onlinelibrary.wiley.com/doi/full/10.1111/tops.12279 (c22)
- [M] Chen 2013, Roberts 2015, Thoma 2018 search summary: https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.01 (c23)
- [M] Paik 2021; Bender and Koller 2020; Piantadosi and Hill 2022 (c24)
- [M] Search sweep for numeral classifiers and Piraha in LLMs (c25)
- [M] AlloEgo-VLM 2026: https://arxiv.org/pdf/2608.15605 (c26)
- [V] MMLU-ProX: https://arxiv.org/abs/2503.10497 (d04)
- [V] Martinovic et al. 2026 EEG: https://pmc.ncbi.nlm.nih.gov/articles/PMC13273331/ (d11)
- [M] Gu, Zheng, Swerts 2019: https://pmc.ncbi.nlm.nih.gov/articles/PMC6916330/ (d13)
- [V] Goli et al.: https://arxiv.org/pdf/2305.02531 (d14)
- [V] Liu et al. 2025, Mind your step (by step): https://arxiv.org/html/2410.21333v1 (d15)
- [M] Piraha and LLM search (arXiv 2607.05838): https://arxiv.org/pdf/2607.05838 (d16)
- [M] Pitt, Gibson, Piantadosi 2022: https://colala.berkeley.edu/papers/pitt2022exact.pdf (d18)
- [M] Time Awareness: https://arxiv.org/html/2507.15851 (d19)

Note: lines a08, b15-b17, b26, b27, c20-c26, d13, d16-d19 carry opened:false in the jsonl and are marked [M]. Several [V] lines (Winawer, MMLU-ProX, Martinovic 2026) were read through a summarising fetch and not re-checked against the PDF.

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 8 established claims: 5 confirmed as written, 3 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **A15.07-K02** (reworded: the sources support less). McCarthy 2019 (2,491 languages) reports gamma=0.96 between its 14 corpus metrics and the Berlin-Kay basic/secondary partition, not a match of language partitions to the sequence; 'strongly constrained' is stronger than sources, which (Kay and Regier 2006) say naming is constrained yet differences still correlate with cognition; Regier-lab papers (3 of 6 sources) are not independent; Zaslavsky PubMed page not loadable. Corrected claim: Colour naming across languages shows strong universal tendencies: Berlin-Kay's basic-term ordering is supported computationally (McCarthy et al. 2019: corpus-based metrics track the basic/secondary partition at gamma 0.96 over 2,491 languages), and WCS category systems are modelled as near-optimal partitions or compressions of colour space (Regier, Kay, Khetarpal 2007; Zaslavsky et al. 2018, same research group); universals constrain but do not fully fix naming, and naming differences still correlate with colour cognition (Kay and Regier 2006).
- **A15.07-K03** (number corrected). Winawer 2007 Table 1: category advantage is +124 ms without interference but -64 ms (a non-significant reversal, p=.076) with verbal load, not +64 ms; Gilbert 2006 PubMed page not loadable (right-field claim rests on Winawer's footnote citing it). Corrected claim: Language effects on colour discrimination are real but small, reported as strongest in the right visual field (Gilbert et al. 2006), and they vanish under verbal interference (Russian blues: category advantage +124 ms with no load, +108 ms with spatial load, -64 ms, a non-significant reversal, with verbal load; 21 speakers per group; Winawer 2007 itself did not test visual field). Martinovic 2026 EEG finds early responses track luminance, not category.
- **A15.07-K07** (reworded: the sources support less). Neither listed source covers Mundurucu (Pica 2004 not cited); Gordon 2004 says numerical cognition is clearly affected by lacking a counting system, with performance above three remarkably poor though analog-like (constant CV). Corrected claim: Pirahã, who lack number words, handle quantities above three only poorly but with constant coefficient of variation suggestive of analog estimation (Gordon 2004), and a retest (Frank et al. 2008) found exact matching perfect when direct but inaccurate when memory was needed, so number words are a cognitive technology for tracking exact cardinality; Mundurucu evidence needs its own citation (Pica et al. 2004).
- **A15.07-K01** (now single-source: only one opened source, code check).
