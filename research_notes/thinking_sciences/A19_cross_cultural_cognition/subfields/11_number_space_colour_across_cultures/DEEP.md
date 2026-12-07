# Number, space, colour across cultures: deep document

*Subfield A19.11. Role for our agent: background only. Evidence ids (a01-a25, b01-b29, c01-c26, d01-d15) are in evidence_a-d.jsonl; claim ids (A19.11-K01 to K31) are in claims.jsonl; checks and gaps are in critique.md. Overlaps A15 (linguistic relativity). Links only, not covered here: Developmental and cultural attention, WEIRD samples, Within-culture comparisons, Embodiment and image schemas, LLMs as cognitive subjects, Probability language.*

## 1. What it is

This subfield asks if the words and habits of a culture change how people count, locate things in space, and sort colours. It is the classic testing ground of linguistic relativity (Whorf).

Three domains:
- **Number.** Some languages have few or no exact number words (Pirahã, Munduruku). Do those speakers lack exact number thinking? Or is exact counting a learned tool that needs a word list and practice?
- **Space.** Some languages use body-based frames (left, right, in front). Others use absolute frames (north, uphill, east). Do speakers then remember and reason in those frames?
- **Colour.** Languages cut the colour space into different numbers of terms. Do the cuts follow universal perception, efficient communication, or culture? Does a name change discrimination?

Why it sits in this project: it is background. The three domains give three clean analogies for the agent.
1. Exact quantity needs an external tool (a count list, a tally). Without it you get approximate answers whose error grows with size.
2. A spatial answer depends on a reference frame. Frame use is often left unstated.
3. A category label can bias a judgement most when the underlying memory is uncertain.

The strong claim (language determines thought) is mostly out of favour. The weak claim (language is a tool that changes what is easy) has support, but effects are small and task-sensitive (b05, b17).

## 2. History and theories in depth

**Universalism in colour (1969 on).** Berlin and Kay (1969) had speakers of 20 languages pick focal and boundary chips for basic colour terms. They reported 11 basic categories and a fixed order in which terms appear, in 7 stages. Wikipedia notes they covered 20 languages directly and 78 more by second-hand data, and critics attacked the method (b20). The World Color Survey (WCS) extended this: about 25 speakers in each of 110 unwritten languages naming 330 Munsell chips. Kay and Regier (2003) found terms cluster in perceptual space more than chance. Regier, Kay and Khetarpal (2007) found real systems are better partitions of colour space than rotated versions. These three were not opened this run (a16-a18, memory only). Computational work agrees: 14 metrics over thousands of languages reproduce the basic vs secondary split (rho 0.96) (a13). Twomey et al. cluster the WCS into 15 categories: the 11 Berlin-Kay ones plus orange (8 languages), red-orange (3), light-brown (2) (a14).

**Whorfian revival.** Winawer et al. (2007, Russian blues): Russian speakers discriminate faster across the goluboy/siniy boundary, and the effect vanishes under verbal but not spatial interference. Only abstracts were read (a20, b19, d06). Roberson's Berinmo and Himba studies are the data modelled by Cibelli et al. (b18). Danilova et al. (2014) found no discrimination gain at the unique-green boundary (d07). Cibelli et al. (2016) reconciled the mixed record with a category-adjustment model: category effects grow as perceptual memory gets noisier (b17).

**Efficiency accounts of colour.** Zaslavsky, Kemp, Regier and Tishby (2018) showed colour names of 110 WCS languages plus English sit near the optimum of the information bottleneck (IB): lexicons trade complexity against accuracy, with one trade-off parameter explaining much variation (a15, b14). A rival usefulness account (Gibson et al. 2017): warm colours are named more efficiently because salient objects are warm (a19, b16, abstract only). Twomey et al. (2023): history constrains which efficient system a language moves to (b27). Carlsson, Dubhashi and Regier: neural agents need iterated learning plus communication to reach human-like efficient systems (b26).

**Number: the cognitive-technology view.** Gordon (2004): Pirahã speakers (7 people) match sets well to 3 and then with scalar error. Pica et al. (2004): Munduruku adults compare large sets approximately but fail exact arithmetic beyond about 4-5 (a21, memory). Frank, Everett, Fedorenko and Gibson (2008): performance depends on task; exact matching worked when sets stayed visible and parallel, failed when memory was needed (b06). English undergraduates under a verbal dual task looked like Pirahã in matching (Frank et al. 2012, via b07). Xu and Regier (2014): 25 numeral systems sit near an efficiency frontier of cost vs complexity (a03). Boni et al. (2022): Tsimane' children learn counting late, tied to schooling (d04). Pitt et al. (2022): in Tsimane' adults, the switch from exact to approximate matching sits at each person's own top count word (b09, d05). Awetí (2026) is a boundary test: a language with a count to 20 gave performance close to Portuguese controls (b10).

**Space.** Levinson (2003) and colleagues: languages use relative, intrinsic or absolute frames. Guugu Yimithirr and Tseltal speakers rotate memory arrays accordingly (a23, memory). Haun et al. (2006): the same rotation paradigm in humans and all great ape genera; human strategy varied by language, apes shared an inherited bias (b04, d08, abstract only). Boroditsky and Gaby (2010): Kuuk Thaayorre arrange time cards east to west (a24, memory). Li, Abarbanell, Gleitman and Papafragou (2011) failed to reproduce a strong geocentric effect in Tseltal once tasks had one correct answer (b01-b03). Their account: open tasks leave the instruction ambiguous, and listeners guess the frame their community prefers (a Gricean account).

**Mental number line.** Dehaene et al. (1993): SNARC. Small numbers answered faster with the left hand, large with the right, in left-to-right readers (a25, memory). 2026 studies show the effect is task-dependent (d13, d14).

**Current stance.** Wikipedia's review (tertiary): the strong deterministic form is out of favour; several headline findings failed independent replication, such as the Boroditsky grammatical-gender study (b05).

## 3. Core findings with exact numbers

Status: established = 2 or more independent opened sources agree; single = one opened source; contested = sources conflict; memory = not opened.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Pirahã non-verbal matching: fine to 3, scalar error above | 7 participants (6 men, 1 woman), 8 tasks; about 75% correct on simple line matching; CV about 0.15 above set size 3 | Gordon 2004 (a01, a02) | contested (task and training dependence: b06, b07, b10) |
| Pirahã number words are relative (few, fewer), not exact | 4 speakers in naming tasks; "hoi" (two) mixed with "many" above 2 | Frank et al. 2008 (b06) | single (opened via secondary page) |
| Verbal interference makes English adults act like Pirahã in matching | not recorded | Frank et al. 2012 via O'Shaughnessy et al. 2022 (b07) | single (secondary) |
| Munduruku use of "five" for five dots | 28% of the time | O'Shaughnessy et al. 2022 (b07) | single |
| Tsimane' children count late, tracking schooling | N=100, ages 4-11; count list at 3 or below at ages 4-5; 4+-Givers only around age 7. "3 to 4 times slower" not confirmed | Boni et al. 2022 (d04), b08 | single |
| Tsimane' adults switch to approximate matching at own top count word | N=30 (abstract only) | Pitt et al. 2022 (b09, d05) | single |
| Awetí (count to 20) match Portuguese controls on 13 tasks | 12 vs 12; no reliable group difference; some Bayes factors inconclusive | Silva Sinha et al. 2026 (b10, b11) | single |
| Dedicated comparatives help extent, not numerosity | N=16 bilinguals; extent less accurate in Pitjantjatjara; participants counted, which removes the numerosity test | Greenacre et al. 2024 (b12) | single |
| Numeral systems near efficient frontier | 25 languages | Xu and Regier 2014 (a03) | single |
| Tseltal: no geocentric advantage when task has one right answer | Exp 1 N=26: geo 76% vs ego 81%, F(1,24)=.25, p=.62; 96% (100/104) of utterances geocentric. Exp 4 (N=16): ego 77% vs geo 60% | Li et al. 2011 (b01-b03) | contested (vs Haun 2006, Levinson: abstracts or memory only) |
| Geocentric tasks get harder with more path legs | Exp 2: ego steady, geo drops | Li et al. 2011 (b03) | single |
| Colour naming near IB optimum | 110 WCS languages + English, 330 chips; IB cognitive-source model 74% improvement in one measure, 55% in gNID, vs RKK+ baseline | Zaslavsky et al. 2018 (a15, b14) | established (a13, a14, a19, b16 agree in direction) |
| Basic vs secondary term split | rho 0.96, 14 metrics | McCarthy et al. 2019 (a13) | single |
| Vocabulary history constrains the next system | evolved vocabularies explore a smaller part of the efficient space | Twomey et al. 2023 (b27) | single |
| Russian blues: faster across goluboy/siniy; gone with verbal interference | numbers not read | Winawer et al. 2007 (a20, b19, d06) | contested (Danilova 2014 found no boundary gain at unique green, d07) |
| Category adjustment: effects grow with memory uncertainty | Study 1: simultaneous vs delayed x 15 hues, bias larger delayed; model fits Berinmo and Himba | Cibelli et al. 2016 (b17, b18) | single |
| Pirahã cue-free image recognition | two-tone: US 72.5% vs Pirahã 22.5%; photographs 100% vs 90.3%; practice 100% vs 88.9% | Yoon et al. 2014 (b13) | single |
| SNARC depends on task | Turkish pre-registered (power for N=83, 97): weak reverse SNARC in parity, weak left-right in Go/No-go, none in magnitude; controlled learning 3 x n=28: birth order and location yes, age magnitude no | d13, d14 | contested |
| Text-only LMs align with human colour space | 18 terms; selectivity 0.73-0.78; RSA tau about 0.16-0.33 (max over layers); BERT-base 0.162 vs mini 0.077 | Abdou et al. 2021 (a05, a06, c07) | established |
| GPT-4 predicts human sensory judgements | pitch r .92, loudness .89 (GPT-3.5), colour .89 (CI .87-.91), consonants .57, taste .54, timbre .42; human split-half .90 (pitch), .46 (consonants) | Marjieh et al. 2023 (a07, b21, c06) | established |
| LLM colour naming vs humans (330 chips) | ARI English: GPT-4 .59, GPT-3.5 .50, GPT-3 .39; Russian .54, .50, .35; lab ceiling .73-.75; humans 103 English, 51 Russian | Marjieh et al. 2023 (a08, b22, c04) | established |
| GPT-4 splits Russian blues differently | dominant chips siniy 18 vs 29 human; goluboy 33 vs 26; turquoise 46 vs 15 | c05 | single |
| 39 LLMs and WCS colours | none matched English; best Gemini 2.0 and Gemma 3 27B instruct; Llama 3.3 70B inefficient; image input no gain; in iterated learning only Gemini 2.0 covered full human range | Imel and Zaslavsky 2026 (b24, b25, c01-c03) | single |
| VLM colour naming | 957 samples; 94-98% on prototypical colours, much lower otherwise; hue 57-74% of mutual information | Gomez-Villa et al. 2025 (a09, a10, c08, c09) | single |
| Japanese colour associations | over 10,000 humans; best GPT-4o median top-word accuracy about 50% vs 10% chance; discrimination r 0.32-0.73 | Fukushima et al. 2025 (d09) | single |
| LLM exact counting needs written counting | Llama-70B NAE 0.21 explicit vs 0.69 spontaneous, 1.03 mental, 1.32 forbid; GPT-4.1 0.02, GPT-5 0.05, Gemini 2.5 Pro 0.07, QwQ-32B 1.38 explicit; up to 100 items, 10 trials per numerosity; Llama 3B to 70B accuracy 0.10 to 0.24 | Hou et al. 2026 (c12, c13, d01-d03) | single (token budgets not matched) |
| Code-written counters | GPT-5 wrote 30 scripts; 11 (36%) valid; 10 perfect | c13, d02 | single |
| VLM numerosity | 94.94% at 1-4, 85.56% at 5-20, 52.15% at 20-100; chance 8.34%; 7 models, 10,800 images | NumerosityVLM 2026 (c16) | single |
| Number geometry in LLMs is log-like | hidden-state order Spearman above 0.9; sublinear | AlquBoj et al. 2025 (d12) | single |
| Quantifier use differs from humans | "most": humans 91-100% modal, thinking models 51-70%; 40 humans per language, 6 languages | c14, c15 | single |
| VLMs rarely state a frame | no frame stated: Qwen2.5-VL 7B 94.6%, Llama 3.2-V 100%, Gemma 3-V 99.8%, GPT-4o 99.3% | AlloEgo 2026 (c17) | established as weak spot (c19, c20, a11 agree) |
| Spatial benchmarks | ViewSpatial: InternVL2.5-8B 43.24, GPT-4o 34.98, random 26.33; What'sUp: best 41.9, human 100, chance 25 | c19, c20 | established |
| Text-only spatial: ego worse than allo | DeepSeek-V3.2 80.62 total, allo 88.74, ego 58.70 | SpatialText 2026 (c21) | single |
| Training-free frame conversion | allocentric +8 to +11 points (GPT-4o 39.81 to 50.79; Qwen2.5-VL-7B 32.92 to 41.25) | Allocentric Perceiver 2026 (c22) | single |
| Frame redirection | +1.7 to +3.3 points (8B embodied VLM); forced thinking: compatibility 40.0% to 83.8% | RoboSpatialBrain 2026 (d10) | single |
| Cross-linguistic numeral puzzles | LLMs fail unless operators explicit; o1-mini at ceiling with explicit symbols; 10 problems | Bhattacharya et al. 2025 (a12) | single |

## 4. Mechanisms and models

Written so an engineer could code them.

**4.1 Approximate number system with scalar variability.** Perceived quantity is a noisy value with standard deviation proportional to n (Weber fraction w, constant CV). Gordon's data give CV about 0.15 above set size 3 (a01). Two sets are told apart when |n1-n2| is large relative to n. Below about 3-4, a separate exact small-set system (subitising) works. Simulate: x ~ Normal(n, w*n); answer = round(x). Exact answers come only from a symbolic count list (a cultural tool). LLM mapping: an answer without a tally is an estimate whose error grows with n. Hou et al. show this in the forbid-counting condition (Llama-70B NAE 1.32) (d03). The NAE definition should be checked in the paper before reuse.

**4.2 Count list as external memory.** Exact number = a memorised ordered list plus a one-to-one pass over items. Pitt et al. model each person's switch from exact to approximate at their top count word (b09). Implement as: loop over items, increment a stored count, record it. The LLM equivalent is a written running tally or code. Written tally gave NAE 0.02-0.21 against 0.69-1.32 without (d01).

**4.3 Efficient communication (Xu and Regier).** Choose numeral system S to minimise cost C(S) (expected communicative error under approximate-number noise) at a given complexity K(S) (number of terms, recursion). Real systems lie near the Pareto frontier (a03). Use as a prior for how many exact categories a summary should carry.

**4.4 Information bottleneck colour model.** Encoder q(w|c) maps chip c to word w. Minimise I(C;W) - beta*I(W;U), where U is the speaker's meaning distribution (a cognitive source over colour space). Sweep beta to get the frontier. Real languages sit close to it; one beta explains much of the variation. Structural phase transitions appear as complexity rises (a15). Soft boundaries and inconsistently named regions fall out of the model (b15). Implement as Blahut-Arimoto style iteration over 330 chips.

**4.5 Category adjustment (Cibelli et al.).** Remembered value is a precision-weighted blend of the fine-grained memory trace and the category prototype. Weight on the category rises with trace noise. So name effects are larger after a delay, smaller with simultaneous display (b17). Posterior mean = (m/s_m^2 + c/s_c^2) / (1/s_m^2 + 1/s_c^2). Verbal interference removes the label from play (b18).

**4.6 Gricean frame choice (Li et al. 2011).** With an ambiguous instruction, the listener infers the speaker's likely frame from community convention. A task with a single correct answer removes the ambiguity, and the language effect shrinks (b01, b02). For prompts: an unstated frame is resolved by priors, not by the question.

**4.7 Iterated learning with communication.** Agent A teaches B on a sample of A's behaviour; B teaches C. Add communication pressure (a listener must decode). Efficient, human-like systems appear only with both (b26). Imel and Zaslavsky ran this with LLMs using pseudo-words: 4 large instruction-tuned models, start k in {2,3,4,5,6,14}, convergence near the bound after about 4 generations (c02).

**4.8 Alignment measures for LLMs.** RSA with Kendall tau between model similarity and CIELAB distances; linear map with a selectivity control (a05). Adjusted Rand index between partitions of 330 chips (a08). Pearson r on similarity ratings (a07). Reuse these to reproduce.

## 5. What holds up

**Holds up.**
- Colour naming across languages is structured and near efficient (a13, a14, a15, a19). Four sources, same direction. The size of the gain over baseline comes from one paper.
- Number words are a learned technology. Late counting in Tsimane' children tracks schooling (d04). Individual count range predicts the exact-to-approximate switch (b09). English adults under verbal load also lose exactness (b07).
- Spatial frame is a weak point of vision-language models (c17, c19, c20, a11).
- Text-only LLMs carry real colour and pitch structure (a05, a07).

**Failed or weakened.**
- Strong Tseltal geocentric reasoning did not reproduce under single-answer tasks (b01).
- Pirahã "no exact quantity" depends on task. Exact matching worked when sets stayed visible (b06). Awetí, with a count to 20, matched controls (b10); earlier sources said they counted only to 5 or 10, and the new paper corrects this.
- Boroditsky gender effects failed independent replication (b05, tertiary).
- Colour boundary discrimination gain not found at unique green (d07). Russian blues numbers not verified (d06).
- SNARC direction depends on task; a 2026 pre-registered Turkish study found weak and mixed effects (d13).
- So "language drives the Pirahã result" stays contested (K01, K02).

**Moderators.**
- Single right answer vs open-ended task (frame effect shrinks).
- Memory demand (colour category effect rises with delay; number failure appears when sets are hidden).
- Verbal interference (removes Russian blues, makes English adults Pirahã-like).
- Formal schooling (Tsimane').
- Individual count range inside one culture (b09).
- Model size and instruction tuning for LLMs (b24, a06).

**Interventions that worked.**
- Humans: none tested here beyond schooling.
- LLMs: writing the count (NAE 0.02-0.21 vs 0.69-1.32, d01); explicit operators in numeral puzzles (a12); converting the scene into the reference object's frame (+8 to +11 points, c22); a build-a-mental-map prompt on a text-only model (DeepSeek-V3.2 total 80.62, but no ablation, c21); instruction tuning and size for colour categories (b24); upsampling rare terms and many listeners for neural-agent lexicons (c11).

**Interventions that did not work.**
- Image input for colour categories (no gain, c01).
- Scale alone on What'sUp spatial prepositions (c20).
- Textbook-style frame prompt: allocentric score change +1.51, -0.36, -0.08, +0.84, +0.86 across Qwen, Llama, Gemma, GPT-4o mini, GPT-4o. Mixed (c18).
- CIELAB numeric input for colour naming hurt all models (c03).
- A multimodal GPT-4 gained nothing in colour accuracy over text-only (b21).

## 6. Language models

**Colour.**
- Text-only encoders align with CIELAB (selectivity 0.73-0.78; tau 0.16-0.33), more in larger models, partly from frequency and collocation (a05, a06).
- GPT-4 on 330 WCS chips: ARI .59 English, .54 Russian vs a lab ceiling of .73-.75. Newer models are more human-like (GPT-3 .39 to GPT-4 .59). It over-uses turquoise (46 chips vs 15) and splits the Russian blues differently (c05).
- 39 LLMs: none match English. Instruction tuning gives most of the alignment. Size does not guarantee it (Llama 3.3 70B inefficient). Iterated in-context learning drifts toward efficient WCS-like systems only in the strongest models (b24, c02).
- VLMs: 94-98% on prototypical colours, worse otherwise; a nine-language extension shows English and Chinese favoured (c08, a10).
- Non-English: only Russian (N=51) and Japanese (d09) have human data. No low-resource WCS tests (critique gap 5).
- Bilingual colour reference models: zh->zh 67.16 vs en+zh->zh 71.81; English 80.51 vs 79.73 (c10).

**Number.**
- No model counts spontaneously. Written counting works: GPT-4.1 NAE 0.02, GPT-5 0.05, Llama-70B 0.21; without it 0.69 to 1.32. Error grows with set size up to 100 (d01, d03). Llama accuracy 0.10 to 0.24 from 3B to 70B, gradual, no threshold (d02). Token budgets not matched.
- Code route: only 11 of 30 GPT-5 snippets valid (c13).
- VLM numerosity: 94.94%, 85.56%, 52.15% by range, chance 8.34% (c16). No human control.
- Hidden-state number geometry is compressed, log-like (d12). No LLM SNARC test exists.
- Every model differs significantly from humans on "most" (c14, c15).
- Numeral puzzles: implicit structure (French quatre-vingt-dix) not inferred (a12).
- No LLM study tests Pirahã or Munduruku-style tasks, or number words across languages (c26, d15). This is search coverage, not proof of absence.

**Space.**
- VLMs seldom state a frame (94.6-100%). Allocentric accuracy about 36-48% in earlier work. ViewSpatial zero-shot 32-43 vs random 26.33. What'sUp best 41.9 vs human 100 (c17, c19, c20).
- COMFORT, 109 languages: GPT-4o opposite-consistency not better than 30 random trials; models cannot accept multiple frames (a11).
- Text-only: ego 58.70 vs allo 88.74 for the best model (c21).
- Frame naming in the prompt: small gains (+1.7 to +3.3 on one 8B model); forced reasoning larger (d10). Fine-tuning: +46.24 points on ViewSpatial for a 3B model, but transfer to VSI-Bench only +0.93 (c19).
- No study of absolute frames from languages that use them (c26).

**Cross-language representation.** Adjusted RSA dissimilarity .874 (mBERT) and .922 (XLM-R) for socio-cultural words vs .924 and .977 for nature-motion; gap .0503 [.0470,.0537] (c23). Lower dissimilarity means more similar structure, so socio-cultural words, which include colour and numerals, converge more. No human data, no colour or number split.

## 7. What our agent should take

This is a background subfield. Little is both established and about reasoning schemas. Status: [E] established, [S] single-source, [C] contested.

### Add now (established)

Nothing here is an established finding that changes the schema. Two notes restate existing parts at no cost.
- **Exact quantities come from code, not the model's head.** Schema part: G5 (code selects) applied at S4 TEST. Verbal load and missing count words degrade human exactness [E: b07, b09, d04], but the Pirahã reading is [C]. For LLMs the explicit-counting result is [S] (c12, d01). So this is a wording note on G5, not a new element.
- **Do not trust an unstated frame in spatial questions.** Schema part: S1 UNDERSTAND (note which frame the question assumes). [E] that models rarely state a frame and do badly on allocentric tasks (c17, c19, c20, a11). The fix is not established, so only the observation is added.

### Test first

| Item | Schema part | Status | Evidence ids |
|---|---|---|---|
| Written tally or code tally for exact counts, vs mental count, at equal tokens | O2/O3 external tool; S4 | [S] | c12, d01, d02, d03, K15, K24 |
| Name the reference frame before spatial answers | S1/S2 | [S] | c17, c18, d10, d11, K18, K28 |
| Convert the scene to the object's frame in text before answering | S2 / O6 change representation | [S] | c22, c21, K19 |
| Mental-map-first prompt, ablated | S2 | [S] | c21 |
| Withhold or delay category labels in graded judgements | S8 / G3 | [C] | b17, a20, d07 |
| LLM judgements as similarity proxy only for pitch, loudness, colour (r .89-.92) | memory (class pass rates) | [E] numbers, [S] use | a07, b21, c06 |
| Declare exact vs approximate before answering a quantity | S0 GATE | [C] | a03, b07, K04 |

## 8. Concrete tests on our bench

All arms at equal tokens. Items held out from any tuning.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 tally | count items in a list or word problem, sizes 5, 10, 20, 50, 100; 10 items per size | plain vs written running count vs code tally | exact-match accuracy and NAE by size | explicit arms near zero NAE; plain error grows with size (Hou: 0.02-0.21 vs 0.69-1.32) |
| T2 frame naming | text spatial questions with ego, allo and ambiguous frames (SpatialText style); 100 items | plain vs "state the frame first" vs "build a map first" | accuracy by frame type | gain on ambiguous and egocentric items; small elsewhere (+1.7 to +3.3 for redirection, larger for forced reasoning) |
| T3 frame conversion | allocentric items | plain vs scene rewritten into reference-object frame by code | accuracy | +8 to +11 points (Allocentric Perceiver) |
| T4 path legs | route descriptions with 2 to 6 legs under one frame | plain vs frame-named | accuracy vs legs | gap grows with legs (Li et al.) |
| T5 label bias | graded comparisons with a category label cue, delayed vs simultaneous | plain vs label withheld | bias toward category prototype | larger bias when delayed |
| T6 colour similarity | similarity or naming against WCS and Marjieh data, English plus one non-English list | plain vs scaffold | ARI, Pearson r | no scaffold gain expected; sanity check |
| T7 exact vs approximate flag | quantity questions needing only an estimate vs exact | plain vs flag | accuracy and tokens | fewer tokens on estimates (no source gives a size; unknown) |

## 9. What does not transfer, and why

- **Pirahã and Munduruku results** are about humans lacking a count list. An LLM has all number words. The analogy is only about the external tally.
- **Sample sizes.** Number studies have N of 4 to 30; Bayes factors in Awetí were inconclusive. They cannot set quantitative targets.
- **Colour efficiency** concerns lexicon change over generations. Our agent does not evolve a lexicon.
- **Linguistic relativity.** An LLM has no perceptual system that language reshapes. Colour alignment is learned from text co-occurrence (a06).
- **SNARC** depends on reading direction and motor response. No analogue.
- **Human spatial frame effects** come from life in landscapes with cardinal directions, not from a sentence in a prompt.
- **Benchmarks** are almost all English. Non-English frame behaviour is unknown.
- **Human vs LLM comparisons** often lack a human baseline (c16, c21).

## 10. Open questions

- Does the tally gain survive at matched tokens? Hou et al. did not match budgets, and their numbers have no independent replication.
- Do models show a Pirahã-like scalar-variability curve when counting is blocked? Only error growth was shown, with no Weber fraction fit.
- Does frame naming help in non-English prompts or in languages with absolute frames?
- Do multilingual LLMs act differently across languages with different number and frame systems? No study found.
- Is there a category-boundary advantage in LLMs (Russian blues analogue)? No test.
- What are the real numbers in Winawer 2007, Haun 2006, Majid 2004 (abstracts or memory only)?
- Does an LLM show SNARC-like associations?
- Does the Imel and Zaslavsky result hold with a scaffold, matched tokens, and open models above 70B?
- Is "3 to 4 times slower" counting acquisition in Tsimane' right?

## 11. Sources

[V] opened (page or full text read); [M] snippet, abstract, or memory only.

**Number**
- [V] Gordon 2004, https://languagelog.ldc.upenn.edu/myl/llog/Gordon_Piraha.pdf (a01, a02)
- [V] Xu and Regier 2014, https://lclab.berkeley.edu/papers/number-2014.pdf (a03, a04)
- [M] Pica et al. 2004 (a21); Frank et al. 2008 original (a22); no URL opened
- [V] Frank et al. 2008 via https://en.wikipedia.org/wiki/Pirah%C3%A3_language (b06)
- [V] O'Shaughnessy, Gibson, Piantadosi 2022, https://pmc.ncbi.nlm.nih.gov/articles/PMC8678391/ (b07, b08)
- [M] Pitt, Gibson, Piantadosi 2022, https://pmc.ncbi.nlm.nih.gov/articles/PMC9096449/ (b09, d05)
- [V] Silva Sinha et al. 2026, https://pmc.ncbi.nlm.nih.gov/articles/PMC13128774/ (b10, b11)
- [V] Greenacre et al. 2024, https://pmc.ncbi.nlm.nih.gov/articles/PMC11428649/ (b12)
- [V] Yoon et al. 2014, https://pmc.ncbi.nlm.nih.gov/articles/PMC4238998/ (b13)
- [V] Boni et al. 2022, https://pmc.ncbi.nlm.nih.gov/articles/PMC9342773/ (d04)
- [M] Dehaene et al. 1993 (a25), no URL
- [V] Turkish SNARC study 2026, https://pmc.ncbi.nlm.nih.gov/articles/PMC13079831/ (d13)
- [M] Controlled-learning SNARC study 2026, https://pmc.ncbi.nlm.nih.gov/articles/PMC13800003/ (d14)

**Space**
- [V] Li et al. 2011, https://pmc.ncbi.nlm.nih.gov/articles/PMC3095761/ (b01-b03)
- [M] Haun et al. 2006, https://pmc.ncbi.nlm.nih.gov/articles/PMC1859970/ (b04, d08)
- [M] Levinson 2003; Majid et al. 2004 (a23); Boroditsky and Gaby 2010 (a24); no URL

**Colour**
- [M] Berlin and Kay 1969 (a16); Kay and Regier 2003 (a17); Regier et al. 2007 (a18); no URL
- [M] Gibson et al. 2017, https://pmc.ncbi.nlm.nih.gov/articles/PMC5635863/ (a19, b16)
- [M] Winawer et al. 2007, https://pmc.ncbi.nlm.nih.gov/articles/PMC1876524/ and https://www.pnas.org/doi/10.1073/pnas.0701644104 (a20, b19, d06)
- [M] Danilova et al. 2014, https://pmc.ncbi.nlm.nih.gov/articles/PMC4024295/ (d07)
- [V] Zaslavsky et al. 2018, https://arxiv.org/abs/1808.03353 (a15, b14); [M] PNAS version, https://pmc.ncbi.nlm.nih.gov/articles/PMC6077716/ (b15)
- [V] McCarthy et al. 2019, https://arxiv.org/pdf/1910.01531 (a13)
- [V] Twomey, Brainard, Plotkin 2023, https://arxiv.org/abs/2305.04345 (a14, b27)
- [V] Cibelli et al. 2016, https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0158725 (b17, b18)
- [V] Carlsson, Dubhashi, Regier, https://arxiv.org/abs/2305.10154 (b26)
- [V] Ranjan and Steinert-Threlkeld 2026, https://arxiv.org/abs/2602.02821 (b28)
- [V] Zhang et al. 2026, https://arxiv.org/abs/2604.25674 (b29, c11)

**Language models**
- [V] Abdou et al. 2021, https://arxiv.org/abs/2109.06129 (a05, a06, b23, c07, c25)
- [V] Marjieh et al. 2023, https://arxiv.org/abs/2302.01308 (a07, a08, b21, b22, c04-c06)
- [V] Gomez-Villa et al. 2025, https://arxiv.org/abs/2509.22524 (a09, a10, c08, c09)
- [V] Imel and Zaslavsky 2026, https://arxiv.org/abs/2509.08093 (b24, b25, c01-c03)
- [V] Monroe et al. 2018, https://arxiv.org/abs/1803.03917 (c10)
- [V] Fukushima et al. 2025, https://arxiv.org/abs/2411.02116 (d09)
- [V] Hou, Zorzi, Testolin 2025/2026, https://arxiv.org/abs/2512.04727 (c12, c13, d01-d03)
- [V] Bhattacharya et al. 2025, https://arxiv.org/pdf/2506.13886 (a12)
- [V] Quantification in multimodal LLMs 2025, https://arxiv.org/abs/2511.08126 (c14, c15)
- [V] NumerosityVLM 2026, https://arxiv.org/abs/2608.15425 (c16)
- [V] AlloEgo-VLM 2026, https://arxiv.org/abs/2608.15605 (c17, c18)
- [V] ViewSpatial-Bench, https://arxiv.org/abs/2505.21500 (c19)
- [V] What'sUp, https://arxiv.org/abs/2310.19785 (c20)
- [V] SpatialText 2026, https://arxiv.org/abs/2603.03002 (c21, d11)
- [V] Allocentric Perceiver 2026, https://arxiv.org/abs/2602.05789 (c22)
- [V] RoboSpatialBrain 2026, https://arxiv.org/abs/2606.31645 (d10)
- [V] Zhang et al. 2025 COMFORT, https://arxiv.org/pdf/2410.17385 (a11)
- [V] Where meanings converge, 81 languages, https://arxiv.org/abs/2610.30778 (c23)
- [V] Physical reasoning shaped by language 2026, https://arxiv.org/abs/2609.20666 (c24)
- [V] AlquBoj et al. 2025, https://arxiv.org/abs/2502.16147 (d12)
- [V] Search notes: https://arxiv.org/search/ and https://export.arxiv.org/api/query (c26, d15)

**Tertiary**
- [V] https://en.wikipedia.org/wiki/Linguistic_relativity (b05); https://en.wikipedia.org/wiki/Linguistic_relativity_and_the_color_naming_debate (b20)

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 2 established claims: 1 confirmed as written, 1 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **A19.11-K06** (now single-source: the sources are not independent). a15 and b14 are the same paper (Zaslavsky et al. 2018, arXiv 1808.03353); the 74%/55% figures (C-IB vs RKK+) and near-optimality rest on that single workshop paper, and McCarthy 2019 / Twomey 2023 do not test IB near-optimality.
- **A19.11-K09** (now single-source: only one opened source, code check).
- **A19.11-K10** (now single-source: only one opened source, code check).
- **A19.11-K11** (now single-source: only one opened source, code check).
