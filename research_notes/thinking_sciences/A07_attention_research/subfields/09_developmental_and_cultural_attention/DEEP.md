# Developmental and cultural attention: deep document

*Subfield A07.09. Focus: neuroconstructivist accounts (Karmiloff-Smith; Scerif), with the cultural-attention work (Masuda and Nisbett) and the LLM tests that borrow from both. Evidence ids (a01-a27, b01-b26, c01-c28, d01-d16) refer to evidence_a-d.jsonl in this folder. Claim ids (K01-K21) refer to claims.jsonl. Numbers were checked against full text where the source is marked [V] in section 11. Most founding human papers were abstract-only (see section 11).*

## 1. What it is

Neuroconstructivism is a theory of how cognition is built over development. It says that abilities are not given as finished modules. They emerge from the interaction of genes, brain, body and environment over time. A starting bias (for example, a pull toward salient items) is domain-relevant at birth and only becomes domain-specific through experience (a01, b01, b02).

Applied to attention, it makes four claims.

1. An attention "deficit" is a trajectory, not a broken part. The same label (inattentive) can come from different component failures: orienting, filtering, sustaining, inhibiting, disengaging (b04, b25).
2. Early small differences in low-level processing can cascade into large later differences. Attention is a hub that gates learning in other domains (a04, b09).
3. A normal score does not prove an intact component. Matching groups on one variable (mental age) can hide different mechanisms (a02, b01, b03).
4. Disorders lie on a continuum with typical development and should be studied across ages, not at one matched point (b03, b26).

The cultural half of the subfield asks a second question: do people from different cultures attend differently (focal object versus background context)? Masuda and Nisbett (2001) and Chua et al. (2005) are the founding human studies (a16, a17, d14). Later work treats these effects as debated (see the WEIRD-samples subfield).

Why this matters for our agent. We build one frozen language model with a thinking scaffold. We do not train it. Neuroconstructivism is mostly a theory of training-time change in a growing brain. So most of it does not transfer (section 9). What does transfer is methodological: diagnose failure by component and error type, not by a label; compare across a range of conditions, not a single matched point; track change over time on task; and demand held-out tests before believing a gain. The LLM studies that borrow these ideas (curricula, cultural framing, Stroop-type conflict, developmental benchmarks) give mostly null or model-specific results. Those nulls are useful: they say what not to add.

Out of scope here (covered elsewhere, links only): theory of mind, learning theory, evolution and convergence, WEIRD samples, number/space/colour across cultures, within-culture comparisons, LLMs as cognitive subjects, curiosity in RL training of LLMs, precision weighting and attention. See 00_FIELDS.md and the sibling subfields.

## 2. History and theories in depth

### 2.1 Roots

- Elman (1993) "starting small": a simple recurrent network learned a long-range grammar only if memory or input was restricted early. Not opened here (c27). Rohde and Plaut (1999) failed to replicate it with the same architecture and input: no benefit, and mostly harm, from reduced early capacity (b21, abstract-level only). Rafferty and Griffiths (b22) gave a principled reason: for an ideal Bayesian learner the best sample for a complex language is itself complex. Status: contested (K08).
- Critical periods: Achille, Rovere and Soatto (2019) showed that deep networks have them (c20). A brief low-level deficit early in training can permanently harm accuracy. Replicated with learning-rate caveats (c21, c22, c23).

### 2.2 Karmiloff-Smith and the neuroconstructivist programme

- Karmiloff-Smith (1998) set out the founding contrast with nativism (a01). Nativism looks for broken or intact modules. Neuroconstructivism looks for lower-level, indirect causes and treats modules as products of a process of modularisation. Four differences: indirect lower-level causes; modules emerge; innate starting points are domain-relevant but only become domain-specific; disorders form a continuum. Case studies: Williams syndrome, specific language impairment.
- Karmiloff-Smith (2009) challenged six assumptions: that better scores mean an intact module; that normal-range scores mean intact; that mental-age matching is valid; that intact modules are likely; that associations and dissociations are informative as usually read; that atypical children share the typical environment (a02, b01). Intelligence is a process, not a state.
- Thomas et al. (2009) gave the method: trajectory analysis (performance against age, across several ages) separates delay (shifted trajectory) from atypical development (different slope or shape). Best design: cross-sectional first, then longitudinal (b03).
- Sirois et al. (2008) systematised the framework: three mechanisms (competition, cooperation, chronotopy) give two processes (proactivity, progressive specialisation) (b02).
- Scerif and Karmiloff-Smith (2005) warned against simple genotype-to-phenotype mappings (a03).

### 2.3 Scerif and the attention programme

- Scerif (2010) reviewed attention trajectories: biases for salient input exist from infancy, and attention develops through the interplay of predispositions, genes and environment (a04).
- Scerif et al. (2005) tested oculomotor control in toddlers. Typical toddlers learn to reduce looks to peripheral cues that predict a reward on the opposite side, in step with age. Toddlers with fragile X (FXS) do not, and the age link is absent (b05).
- Cornish, Scerif and Karmiloff-Smith (2007) compared fragile X, Down and Williams syndromes: all get an "attention deficit" label, but the components (inhibitory control, orienting, selective and sustained attention) differ by syndrome and change with age (b04).
- Scerif et al. (2007) is the key distribution study: touch-screen search with 13 FXS boys and 13 mental-age-matched controls (a07, a08). Detail in section 3.
- Astle and Scerif (2011) and Astle, Nobre and Scerif (2012) linked attentional control to visual short-term memory capacity in children (b07, b08).
- Amso and Scerif (2015) gave the caudal-to-rostral account: visual cortex matures first, then parietal and temporal, then prefrontal. Better feedforward input drives top-down control. They do not use the word neuroconstructivism (a05, b09).
- Thomas et al. (2019) built the nearest formal models: connectionist networks with parameters for capacity, plasticity, noise and regressive events (a11, a27).

### 2.4 Cultural attention

- Masuda and Nisbett (2001): Japanese participants, after viewing underwater scenes, reported more contextual information and recognised old objects better in their original settings. Replicated with wildlife photographs. Abstract only; no numbers retrieved (a16, d14).
- Chua, Boland and Nisbett (2005): Americans fixated focal objects sooner and more; Chinese made more saccades to the background (a17). Abstract only. Later eye-tracking work finds smaller or inconsistent effects (stated in the abstract-level note; not opened).
- Developmental link: whether such styles are learned early is not covered by the sources opened here. The neuroconstructivist prediction would be that salience biases are shaped by environment over time. No LLM paper tests this directly.

### 2.5 Rival views

- Nativist modularity: disorders show intact and broken modules. The discriminating test is whether normal-range scores reflect the same mechanism, and trajectory analysis can check this (b26). No head-to-head experiment that settles the debate was found. A rationalist chapter argues that some cited evidence does not favour neuroconstructivism (a23, snippet only).
- Honest weaknesses of the programme: the theory is verbal and hard to falsify (a01, b02); the Down syndrome multi-level study found mostly null or weak effects (a12); sample sizes are small and groups heterogeneous (a07, a10, b06).

## 3. Core findings with exact numbers

Status key: replicated, single, contested, null, failed-replication. "Human" or "LLM" in the source column says the subject.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| FXS boys make different search errors from mental-age-matched controls despite similar speed | Total errors per run FXS 7.0 vs 2.38, F(1,24)=26.59, p<.001. Repeats per hit 0.491 vs 0.129, F(1,24)=7.79, p=.01. Similar-distractor touches 4.62 vs 2.15, F(1,24)=15.89, p=.001. N=13 per group. Baseline error difference (4.15 vs 0.77) held with baseline as covariate, F(1,23)=13.12 | a07 (Scerif 2007) [V] | single study, human |
| Both groups find fewer targets among target-similar distractors; groups differ in how they err, not in the similarity effect | Hits 6.9 (similar) vs 7.4 (dissimilar), Friedman chi2=13.09, p=.004. No heterogeneity effect, highest F=1.27, p=.267. Search path 7.76 vs 4.99 cm, t(24)=4.86, p<.001. Accuracy difference p=.048 did not survive correction | a08 [V] | single study |
| FXS children show no gap effect in orienting | TD-CA gap 0.24 s vs overlap 0.31 s (z=-2.93, p=.03). TD-MA 0.25 vs 0.34 s. FXS 0.28 vs 0.31 s (z=-1.28, p=.20). FXS gap effect falls with age r=-0.59 (CA, p=.010). 18 of 24 FXS children kept | a10, a26 [V] | single study; null is not proof of absence |
| Williams and Down syndromes have opposite sustained-attention profiles; time-on-task decline differs | Accuracy WS .75, DS .74, typical .83/.92/.95. Hit rate WS .36, DS .63. Group x half interaction F(4,137)=3.43, p=.013, partial eta2=.088. A-prime WS .66, DS .77. N: typical 99, WS 25, DS 18 | a09, a25 [V] | single study |
| Change over time on task predicts teacher-rated attention better than the mean | Reported across whole sample; ADHD-index WS 70.8, DS 70.6 vs 50.6-55.2 typical | a09, a25 | single study, correlational |
| FXS: auditory attention worse than visual; no gain from multimodal input; attention markers predict behaviour problems a year later | N=37 FXS (4-10 y) vs 74 TD | b06 (Scerif 2012) [V, abstract] | single study |
| Retro-cues and pre-cues both help children's visual short-term memory; retro-cue skill predicts span | 7-year-olds, 10-year-olds, adults. Cue benefit larger in adults; lasted nearly 3 s. Group n not in abstract | b08 [V, abstract] | single study, correlational |
| Younger age goes with broader training transfer, but largest effects at ages 7-10 | 34 studies. r=-.31 overall, -.37 controlling dose, -.53 typically developing only | b12 (via Wass review) [V] | meta-analytic, heterogeneous |
| Early training in 0-6 year olds shows narrow transfer | Wass 2011 n=21 (4 sessions, 77 min): flexibility, speed, sustained attention gained, no WM. Thorell 2009 WM group n=17 gained WM and CPT, none on Stroop or reasoning; inhibition group n=17 no transfer. Bergman Nutley 2011 WM n=24 gained WM only; reasoning n=25 gained reasoning only | b11 [V] | mostly failed to replicate far transfer |
| Poverty risk lowers infant sustained attention; attention predicts preschool control | N=1,292. Risk to attention beta=-.22. Attention to EF .16, effortful control .22, emotion regulation .13. Indirect effects of risk -.033, -.047, -.028 | b14 [V] | single cohort, small indirect effects |
| Down syndrome multi-level study: mostly null | N=84, mean age 2;3. SES did not predict language reliably; APOE e4 effect weak | a12 [V] | null |
| Dyslexia and delay models: early intervention fixes training-set fit but leaves a generalisation deficit | 14 parameters, four roles. Dyslexia model: 50% of weights fixed at zero plus decay. Language delay at 2: regression predicted 45% of persisting-delay cases (chance 50%), 81% of resolving cases; model 80% vs 54% | a11, a27 [V] | model |
| Williams syndrome comprehension-production gap reproduced by a self-organising map with impaired visual processing | WS n=67, TD n=1210, DS n=27, FXS n=15 | a13 [V] | model, cross-sectional parent report |
| Child-directed corpora and curricula do not reliably help small LMs | CLIMB: vanilla BLiMP 75.48, Supp 65.34, GLUE 70.47, MSGS 68.30 vs all-curricula combined 75.92, 63.68, 69.98, 71.30. BabyLM 2023: 13 teams (41.9%) tried curricula, mostly no consistent gain. BabyLM 2024: curriculum beta=-3.6, p=.055 | b16, b17, c16, c17, c18 [V] | failed replication, established |
| Opper et al.: simple-to-complex gives tiny gain inside noise | Overall random 68.21 vs simple-to-complex 68.77 (+0.56); complex-to-simple 66.72. 3 seeds | b19 [V] | null |
| Salhan et al.: language-specific curricula help in some languages and hurt in others | Japanese minimal pairs vanilla 61.21 vs MMM(upos) 87.31; Chinese 51.32 vs 58.79; German 68.78 vs 73.25; English Growing 71.13, Inwards 71.05 below vanilla 75.48 | b18 [V] | mixed |
| Child-directed speech does not beat Wikipedia for syntax | Models on child-directed language outperformed by Wikipedia models in most cases (English, French, German) | c19 [V] | failed generalisation of Huebner 2021 |
| No critical period for L2 in language models | 600M tokens per language, 6 epochs, de/fi to English: delaying L2 did not hurt; L1 collapses after training stops | b15, b23 [V] | single group |
| Critical periods in deep nets | Blur for first epochs; not removed within 40-60 epochs, final error up to about 3x. Up to ~20% accuracy drop for multisensory interference. Cyclic learning rate reduces the loss | c20, c22, c23 [V] | replicated with caveats |
| GPT-3.5 and GPT-4 more holistic than human norms on the Analysis-Holism Scale | AHS GPT-3.5 5.35 (SD .11), GPT-4 5.01 (SD .10), human norm 4.87 (SD .49, N=702), N=10 runs per model, p<.001 as printed. Triadic task .87 and .85 | c01, a18 [V] | single group, self-report |
| Prompt language (Chinese vs English) does not reliably shift LLM cultural style | 8 models, 30-60 items. Overall p: Exp1 .15, Exp2 .25, Exp3 1.0, Exp4 .917 (d about -0.004). Exp1 overall d=0.045. Language-sensitive models 2/8 (Exp1), 3/8 (Exp2). Effects sometimes opposite: kimi worse with Chinese prompts; gpt better (Exp4 p=.017, d=.213) | c03, c04, a19 [V] | failed replication |
| Framing beats language | Change-framing vs neutral d=-2.095, eta2=.54 | a19 [V] | single study |
| VLMs favour Western over East Asian images; pretraining mix lowers the gap | Western/East-Asian VQA accuracy ratio 1.50 to 1.17 (fine) and 1.29 to 1.16 (coarse) with Chinese prompts on a Baichuan2 base. ArtELingo 2.47 to 1.23 (opposite-valence), 1.82 to 1.16 (all) | c14 [V] | single group, dataset effect |
| Japanese captions more holistic, but confounded with image set | Holistic share on 1K COCO: GPT-4o 26.2%, GPT-4o-JP 35.5%, Gemma-3-27B 19.2%, Gemma-27B-JP 28.8%, VILA-JP-14B 24.0%. GPT-4o-JP on Japanese images 73.37%. Human check on 200 COCO captions: 17.75% holistic vs 29.0% by the GPT-4o judge. Back-translation shifts ratio about 13.21% | c15, a20, a24 [V] | single study, confounded |
| 12 of 13 VLMs show conflict adaptation (Stroop) | 13 VLMs; 30 CC, 120 CI, 120 IC, 360 II sequences per arrangement. Exception Qwen2.5-VL-72B (ceiling) | c05 [V] | single study |
| A localisable conflict feature group in one VLM | InternVL 3.5 4B layers 24-25. Ablation: CI errors 17.5% to 59.2% (3.38x); II errors 2.5% to 20.8% (8.33x) | c06 [V] | single model |
| 47 VLMs show congruency effects; larger models resolve conflict better | 4,410 tasks. Easy: .852 vs .567 (diff .285, t=13.981). Hard: .634 vs .297 (diff .337, t=10.023). Largest gaps .43-.45 | c07 [V] | single group, cross-sectional |
| CLIP and SigLIP follow the word, not the ink | CLIP word 97.8% vs ink about 20%; SigLIP-2 100% vs 5-6%; 23,338 images: word 99.5%, ink 15.9%. Pseudowords: about 78% ink-matching | c08 [V] | single study (encoders) |
| Text Stroop: models show much more word interference than humans; gap shrinks at 27B+ | 54 open-weight LLMs. Congruent .926 to incongruent .555 (models) vs .976 to .925 (humans). Word-as-answer .376 vs .042. In 9 models of 27B+: gap .043 [-.031, .142], not reliably non-zero. N-back false-alarm excess +.257 (stays .351 in large models). Scale slope .123 AUROC per tenfold parameters (CI .060-.187) | c09, c10 [V] | single study |
| Wagering is weak evidence of metacognition | 37 models always choose the same wager in the formal run; in the counterbalanced rerun 30 of 51 choose the same letter and 21 of 36 constant wagerers are explained by label | c10, critique | weak |
| Developmental benchmarks: accuracy drives human-likeness | DevBench 7 tasks. LEVANTE: N=1,547 children, six tasks, smallest models match younger children's errors; mean accuracy 46.9% bare vs 45.7% JSON; mental-rotation best 62.7% not significant (p about .183) | c11, c12, c13 [V] | single group |
| Prompt gains inconsistent across model size | Qwen 0.8B math 29.6% to 57.0% (CoT); InternVL 8B +12.7 pp but InternVL 2B -20.3 pp on matrix reasoning; stacked prompts 35.4% vs 43.4% best single phase | c13 [V] | single study |
| CogLM: LLM cognitive level by Piaget stage | 1,220 questions, 10 abilities, 207 human participants aged 6-20; advanced LLMs comparable to a 20-year-old | c24 [V] | benchmark claim |
| Lost in the middle | GPT-3.5 closed-book 56.1%, oracle 88.3%; mid-position accuracy can fall below closed-book; worst drop more than 20% | d01 [V] | replicated widely; 2023 models |
| Re-reading the question helps a little | davinci-003 Vanilla+RE2 +3.81 arithmetic, +2.51 commonsense, +1.85 symbolic; CoT+RE2 +2.22, +1.23, +5.25 | d02 [V] | single group |
| Prompt repetition helps non-reasoning calls only | 7 benchmarks; 47 of 70 tests significant wins (McNemar p<.1), 0 losses. NameIndex 21.33% to 97.33%. With reasoning: 5 wins, 1 loss, 22 neutral | d03 [V] | single group |
| Multi-turn loss is mostly unreliability | 200,000+ simulated conversations. Average drop -39%; aptitude about -16%; unreliability about +112%. Single-turn concatenation reaches 95.1% of baseline. Snowball recovers 15-20% | d04 [V] | single group |
| Easy-to-hard exemplar order gives no reliable gain | Many-shot: curriculum significant in 3 of 54 settings. CDS E2H 4.54 vs random 4.62 +/- 0.24 (Llama-2 7B, MATH). Order swings accuracy from near state of the art to near chance but no rule transfers (13% relative gain from entropy selection). ICCL: +9% instruction-tuned, -7.16% base | d06, d07, d08, d09 [V] | mostly null; one positive |
| Training-time curricula fail in post-training too | Easy-to-hard no robust gain across Llama 3.2-3B, Qwen3 0.6B-4B, Gemma2-9B, SFT and GRPO | d05 [V] | null |
| Self-repair is limited by diagnosis quality | GPT-4 own feedback 33.30% vs human feedback 52.60% (APPS) | d10 [V] | single group |
| Generic self-correction without an oracle hurts | GPT-3.5 CommonSenseQA 75.8 to 38.1; GPT-4 GSM8K 95.5 to 89.0 over two rounds. With oracle labels GPT-3.5 GSM8K 75.9 to 84.3 | d11 [V] | replicated in the schema (F07, F11, F12) |
| Automatic curriculum was the biggest gain in Voyager | 63 items in 160 iterations (3.3x). Random curriculum -93%; no self-verification -73%. Wooden tools "up to 15.3x" faster | c25, d12 [V] | established with caveat: not token-matched |
| OMNI: model-judged interesting tasks beat uniform sampling | Crafter and robotics; training-time RL | d13 [V] | training-time |
| GPT-3.5 as a developmental scaffold helped exploration but hallucinated affordances | 40 sessions per environment | c26 [V] | simulation |

## 4. Mechanisms and models

Each mechanism is stated so an engineer could implement or test it. Where a mechanism lives in a brain or a trained network and not in a prompt, this is marked.

### 4.1 Neuroconstructivist developmental mechanisms (training-time)

- Competition, cooperation, chronotopy (b02). Representations compete for resource, cooperate across regions, and change over time as timing shifts. Implementation: networks with local competition and staged growth. Not applicable to a frozen model.
- Parameterised disorder simulation (a11, a27). Train a small network with changed capacity, plasticity, noise, or pruning. Compare its trajectory with a healthy run. Practical recipe: change one parameter at a time, train to criterion, then test on held-out items. Result: early intervention fixes the trained set but leaves a generalisation gap. For us, the recipe is an ablation design, not a component.
- Critical periods (c20-c23). A deficit (blur) early in training, not removed within about 40-60 epochs, leaves a permanent loss. Depends on depth and on competition between sources. A cyclic learning rate reduces it (c23), so part of the effect is an optimisation artifact. Training-time only.
- Staged capacity ("starting small"). Restrict memory or input early and grow it. Failed to replicate (b21) and BabyLM curricula repeat the null (b16, b17, c17).

### 4.2 Component-wise attention diagnosis (human method, transferable by analogy)

- Measure each function separately: alerting, orienting, conflict (ANT; a14, a15, abstract only). Scores come from reaction-time subtractions, so reliability is limited (limit noted, not verified).
- Log error types, not just accuracy: repeats, distractor touches, misses, late decline (a07, a09). Recipe for an agent harness: classify each failed step as (1) wrong item selected from similar distractors, (2) repeat visit to an already-handled item, (3) captured by a salient but irrelevant cue, (4) dropped information over a long context, (5) decay with step number. Report a profile per item type.
- Trajectory comparison (b03): run each agent variant at several budgets or difficulty levels and compare curves, not one matched point.

### 4.3 Conflict and control in models (c05-c10)

- Congruency: the answer cued by the dominant feature (word) conflicts with the instructed feature (ink). Incongruent accuracy falls (.852 to .567 in VLMs; .926 to .555 in text LLMs).
- Conflict adaptation: after an incongruent trial the next incongruent trial is easier (12 of 13 VLMs). Measured as the log probability of the correct token. The author notes that context may simply clarify the task (c05).
- Localisable feature group: sparse-autoencoder features in layers 24-25 of one 4B model; ablation raises errors 3.38x and 8.33x (c06). Needs weights; not usable in an API-only agent.
- Feature competition: word directions are stronger and more separable than colour directions in CLIP embedding space; steering along word directions shifts preference, colour directions barely do (c08).
- Compute as control: larger models and more compute resolve more conflict (c07; c09 slope .123 AUROC per tenfold parameters).

### 4.4 Re-focus and position (d01-d04)

- Causal attention means early tokens cannot see later tokens. Repeating the prompt gives each token a view of all others (d03). For non-reasoning calls this is nearly free in generated tokens (the cost is prompt tokens).
- Position bias: items in the middle of a long context are used worst (d01).
- Implementation: put the question and key evidence at the end; restate the question after a long context; skip the restatement when the model reasons step by step (neutral in 22 of 28 tests).

### 4.5 Automatic curriculum in an agent loop (c25, d12, d13)

- Voyager: a proposer takes the agent's current state (inventory, progress, failures) and proposes the next task that is neither too easy nor too hard. A skill library and self-verification complete the loop. Ablations: random curriculum -93% items; no self-verification -73%.
- Mapping to the schema: next-subgoal selection from state, done in code where possible (G5), and a verify step (S8) that pays for itself (G7). No equal-token baseline exists (gap 9).

### 4.6 Culture measurement in models (c01-c04, c14, c15)

- Self-report scales (Analysis-Holism Scale) given to a model; process tests (triadic categorisation); image-description tests (holistic share = context mentioned first); VQA accuracy ratios by image culture.
- Mechanism claims: pretraining mix and model size set the style more than output language (a24, c14). Content of images confounds the language effect (c15).

## 5. What holds up

### 5.1 Replications and failed replications

- Starting small (Elman 1993): failed in the original setting (Rohde and Plaut 1999; abstract-level, original not opened). The pattern repeats in BabyLM 2023 (13 teams, 41.9%, mostly no gain), BabyLM 2024 (beta -3.6, p=.055: not significant, so say "no evidence it helps", not "hurts"), CLIMB (differences of 0.4 points inside likely noise, no seeds reported), Opper (+0.56, 3 seeds, overlapping SDs), Chobey (no better fit to human reading) (b16-b21, c16-c18). Status: established no reliable general gain (K07).
- Salhan et al. is the main boundary: curricula tied to a language's own structure helped some languages (Japanese 61.21 to 87.31) and hurt others (English Growing 71.13 vs 75.48). Language-specific, not universal (b18).
- Child-directed speech beating larger corpora (Huebner 2021): not generalised (Padovani 2025) (c19, c28).
- Cultural prompt-language effects in LLMs (Lu, Song and Zhang): failed in 8 models and 30-60 items per task (a19, c03). Original items withheld, so this is a conceptual replication; models were asked to justify answers, which the original did not require.
- Critical periods in networks: replicated in ResNet-18 with a cyclic learning rate reducing the loss (c23). Single-author preprint.
- LLM L2 critical period: no human-like period; contradicts Oba et al. (2023) on plasticity, unexplained (b15, b23).
- Human cognitive training: many replications failed; transfer is narrow (a06, b10, b11, b12). Age moderates (r=-.31) but not simply.
- Human cultural attention (Masuda and Nisbett; Chua et al.): founding studies seen only as abstracts here; later debate flagged but not opened. Do not treat any LLM test as "replicating a human cultural effect" until the human numbers are checked.

### 5.2 Moderators and boundary conditions

- Prompt framing beats prompt language (d=-2.095 vs d between -0.17 and 0.54 for language, a19). Model identity and task interact: language effects appear in 2 or 3 of 8 models, sometimes in the wrong direction (c04).
- Model size moderates conflict: the Stroop gap vs humans shrinks in models of 27B or more but its interval is wide (.043 [-.031, .142], n=9). The n-back excess stays (c09). Say "not reliably non-zero", not "vanishes".
- Reasoning moderates re-focus: prompt repetition wins 47 of 70 without reasoning; with reasoning 5 wins, 1 loss, 22 neutral (d03).
- Instruction tuning moderates demonstration order: +9% instruction-tuned, -7.16% base (d08).
- Image set confounds language in VLM cultural tests: 73.37% on Japanese images vs about 26% on COCO. The +47 points mix image set and language (critique correction 1).
- Judge model confounds style labels: GPT-4o judge 29.0% vs human 17.75% holistic on 200 captions (c15).
- Position: effect sizes come from 2023 models. Smaller in newer models; not re-measured (d01).
- Sample size and exclusions in human studies: 13 per group (a07), 18 of 24 kept (a10), heterogeneous syndromes, and a Bonferroni-corrected loss of some effects (a07, a26).

### 5.3 What worked and what did not

Worked (with limits):
- Restating the question or repeating the prompt on non-reasoning calls (d02, d03).
- Putting key evidence at the start or end of long contexts (d01).
- External or oracle diagnosis before repair (d10, d11).
- An automatic, state-based next-task proposer plus self-verification in a long-horizon agent (c25, d12, d13), not token-matched.
- Choosing demonstrations that span difficulty (d06), not ordering them.
- Using logs of error types and time-on-task, in human studies (a07, a09).

Did not work:
- Developmental curricula, ordering, child-directed corpora in small-LM pretraining (K07, K18).
- Prompt-language or persona to shift cultural attention (a19, c03).
- Generic self-review without an oracle (d11).
- Stacking prompt strategies (c13).
- Cognitive training with far transfer in children (K06).
- Verbal confidence or wagers as a control signal (c10).

## 6. Language models

### 6.1 Cultural cognitive style

- Self-report: GPT-3.5 (5.35) and GPT-4 (5.01) score above the human holism norm (4.87, N=702) on the AHS, with N=10 runs per model and robust to temperature (0, 0.5, 1, 1.5) and three prompt paraphrases. At temperature 0 the SD is zero. Value scales did not lean East or West (GPT-4 DSS 3.97 vs norm 4.0, p=.344) (c01, c02).
- Language manipulation: no overall effect (p .15 to 1.0), language-sensitive in 2 or 3 of 8 models, effect sizes d -0.17 to 0.54 where present, with kimi worse and gpt better under Chinese prompts (c03, c04). Items per task rose from 4-12 (original) to 30-60 and effects shrank. Lesson: small item sets inflate effects.
- VLMs: Japanese captions are more holistic (GPT-4o 26.2% to 35.5% in Japanese on COCO), but the largest jump (73.37%) comes with Japanese images (c15). Pretraining mix is the bigger lever: Chinese-heavy base cut the Western/East-Asian VQA ratio from 1.50 to 1.17, English prompts on a Chinese-heavy base from 3.45 to 2.71 (c14). A Japanese-trained 14B model (VILA-JP) behaved like English-biased models (a24).
- Net: "cultural attention" in LLMs is a property of model, prompt, task and image set, not a stable style. Contested (K12), single-source for VLMs (K13).

### 6.2 Conflict and capture

- Congruency effects are near universal (47 VLMs; 54 text LLMs; encoders). Gaps: .285 to .337 in VLMs; .371 in text LLMs vs .051 in humans.
- Instruction does not fix capture: contrastive encoders follow the word 97.8% to 100%; for generative VLMs prompt specificity changes interference magnitude but does not remove it (c08, as reported there).
- Scale helps: larger VLMs resolve more conflict (c07); the text Stroop gap is not reliably non-zero at 27B+ (c09).
- Dynamic control: conflict adaptation in 12 of 13 VLMs, with a localisable feature group (c05, c06).
- No study found that tests "name the target attribute first" (gap 2, open).

### 6.3 Developmental benchmarks

- DevBench: human-likeness tracks accuracy, then log parameters, then log training images (c11). Training trajectories differ from child development (OpenCLIP-H: similarity rises on some tasks, flat on one, falls on THINGS).
- LEVANTE: smaller models match younger children's errors; all models near chance on mental rotation; the best prompt trick gave 62.7% not significant (c12, c13).
- CogLM: advanced LLMs reach levels comparable to a 20-year-old on Piagetian text tasks, driven by parameter size and optimisation objective (c24).
- Prompt effects flip sign by size: Qwen 0.8B math +27.4 points (29.6 to 57.0) vs InternVL 2B -20.3 pp (c13).

### 6.4 Curricula

- Pretraining: no reliable gain (K07). Post-training: no robust gain from easy-to-hard in SFT or GRPO (d05).
- In context: many-shot curriculum 3 of 54 significant; E2H 4.54 vs random 4.62; ICCL +9% instruction-tuned and -7.16% base; order swings from near chance to near best with no transferable rule (d06-d09).
- Agent loops: automatic curriculum is large in Voyager (-93% when random) and OMNI (c25, d13). The difference between ordering fixed items (null) and choosing the next task from the agent's state (large) is the main contrast in this subfield. The ordering result is about static lists. The Voyager result is about adaptive choice, and it is not token-matched.

### 6.5 Re-focus, position, drift

- Prompt repetition: 47 of 70 wins, 0 losses without reasoning; no benefit with reasoning (d03).
- Re-reading: +1.23 to +5.25 average on davinci-003; mixed on ChatGPT (d02).
- Lost in the middle: mid-position can fall below closed-book (56.1%) (d01).
- Multi-turn: -39% average, driven by unreliability (+112%) more than aptitude (-16%); snowballing recovers 15-20% of the loss (d04).

### 6.6 Repair

- Same-model diagnosis 33.30% vs human 52.60% (GPT-4, APPS). Generic review can collapse accuracy (CommonSenseQA 75.8 to 38.1). With oracle labels, gains exist (d10, d11). Consistent with schema G2, G3, G10.

## 7. What our agent should take

Status codes: [E] established, [S] single-source, [C] contested. Schema parts: G guardrail, S state, O operator, memory.

### Add now (established)

| Item | Schema part | Status | Evidence ids |
|---|---|---|---|
| Log error types and time-course, not only accuracy and not only the mean: wrong item among similar distractors, repeat visit, capture by a salient cue, long-context drop, decline with step number. Report profiles per item type. | Section 6 logging; supports G2, G3 | [E] as method (human error-type work is single-source, K03/K04; unreliability result d04 is single-source). Logging itself costs no tokens | a07, a09, b04, b25, d04, K01 |
| Compare agent variants across a range of budgets or difficulty (trajectory), not one matched point. A single matched score can hide different error profiles. | Bench design (G7) | [E] | a02, b03, b26, K02 |
| Do not add curriculum ordering or "start simple" staging to exemplars or prompts. | Section 4b "not to add" | [E] | b16-b20, c16-c18, d05-d09, K07 |
| Do not add culture, persona or prompt-language steering for cognitive style. | G4 (no persona voters); 4b | [E] that language effect is not reliable; the underlying style claim is [C] | a19, c01-c04, K12 |
| Keep an external check in any repair loop; do not rely on generic self-review. | G2, G3, G10; O (repair) | [E] | d10, d11, K19 |
| Place key evidence at the start or end; restate the question after long context on non-reasoning calls only. | memory / context layout | [E] for non-reasoning calls (d03: 47 of 70 wins, 0 losses). Neutral with reasoning | d01, d02, d03, K05, K21 |
| Treat training or tuning gains as task-specific; test on held-out task types before keeping any component. | G3, G7 | [E] | a06, b10, b11, b12, K06 |
| Do not use stated confidence or wagers to decide a control step; use code checks. | G5, G10 | [E] (also in schema 4b) | c10, c09 |
| Select the next subgoal from current state (not random) in long-horizon work, and keep a verify step. Already covered by S-state and O flow; this is extra support, with the caveat that no baseline had equal tokens. | O (next-task selection), S8 | [E] with caveat | c25, d12, d13, K11 |

### Test first

| Item | Schema part | Status | Evidence ids |
|---|---|---|---|
| Component-named diagnosis (orient, filter, sustain, inhibit) before repair versus a generic "pay attention" prompt versus no repair, at equal tokens, with an external check. | O (repair) / G2 | [S] analogy only; gap 1 open | a07, b04, d10, d11, K01, K19 |
| "Name the target attribute first" probe to reduce capture by a salient cue (Stroop-type). | G (guard against capture) | [S]; no study found | c07, c08, c09, K14, K15 |
| Re-focus step (restate the question after the context) in reasoning mode and long-context tasks on current models. | memory / O | [E] for non-reasoning, [C] for reasoning (22 of 28 neutral) | d01-d04, K05 |
| Per-segment accuracy slope over long runs as a predictor of failure, and a trigger for restating state. | G (state tracking) / memory | [S] human only | a09, a25, d04, K04, K20 |
| Visited-set guard in agent search loops to cut repeat visits. | S-state monitoring | [S] human analogy; no LLM source | a07, a08, K03 |
| Measure spread across repeated runs (unreliability), not only the mean, when comparing schema variants. | Bench method | [S] | d04, K20 |
| Equal-token comparison of self-chosen next subgoal vs random vs fixed-order subgoal. | O / S planning | [E] direction, size unknown at equal tokens | c25, d12, d13, K11 |
| Demonstration set spanning difficulty (not ordered) versus random demonstrations. | memory (exemplars) | [S] | d06, d08 |
| Hold image set fixed in multimodal tests of cultural framing before drawing conclusions. | none (only if the agent is multimodal) | [S] | c14, c15, K13 |

## 8. Concrete tests on our bench

All tests use both arms at equal total tokens (prompt plus generated), the same items, the same model, at least 3 seeds, and report mean, spread, and error-type counts. A result counts only if it holds on held-out items (G3). Model sizes: run at least a small and a large model, because prompt effects flip sign by size (c13).

| # | Item type | Arms (equal tokens) | Metric | Expected effect |
|---|---|---|---|---|
| T1 | Items where a first attempt fails a check (code, ARC, brain-teasers) | (a) component-named diagnosis then repair; (b) generic "pay attention and fix" prompt; (c) no repair, extra sample instead; all with the same external check | Repair success rate; fraction of repairs that break a correct answer | Small or none vs (b); (a) and (b) likely both below (c) without an oracle (d11) |
| T2 | Stroop-type conflict probes (text and, if multimodal, image): ink vs word, flanker, distractor-laden QA | (a) plain; (b) "name the target attribute first, then answer"; (c) mask or remove the dominant cue in the input | Incongruent accuracy; word-as-answer rate; gap vs congruent | (b) modest at best; (c) large; gap smaller at 27B+ |
| T3 | Long-context QA with the relevant item at start, middle, end (10/20/30 documents) | (a) question first; (b) question last; (c) question restated after context; run with and without reasoning | Accuracy by position | (c) large without reasoning, near zero with reasoning (d03) |
| T4 | Long agent runs (30+ steps) with state | (a) no monitoring; (b) per-segment accuracy slope trigger restating state; (c) restating on a fixed schedule (control; violates G1, used only as a control) | Final success; slope-failure correlation (AUROC) | Slope predicts failure better than the mean; trigger gives a small gain |
| T5 | Search loops over many similar items (document lookup, grid search) | (a) plain; (b) code-kept visited set injected in the prompt | Repeat-visit rate; distractor visits; success | Repeats fall sharply; success gain small |
| T6 | Few-shot tasks (classification, math) | (a) random exemplars; (b) easy-to-hard order; (c) hard-to-easy; (d) span-difficulty random set | Accuracy | (b)=(a) within noise; (d) possibly better |
| T7 | Long-horizon open tasks (game, tool-use sandbox) | (a) next subgoal proposed from state; (b) random subgoal; (c) fixed script of equal tokens | Items or subgoals completed per token | (a) > (b) large; (a) vs (c) unknown |
| T8 | Repeated-run stability across schema variants | Same schema, 10 runs per item | Run-to-run spread; best-minus-worst gap | Report with every result; check that gains are not lower unreliability only |
| T9 | Multimodal only: captions of matched image content under language A vs B | Language only varies, image set fixed | Holistic share by non-same-family coder and human check on 200 | Effect near zero to small once images are fixed |
| T10 | Trajectory test | Each arm at three budgets (for example 1x, 2x, 4x tokens) | Accuracy curve and error-type profile | Reveals crossing curves hidden by one matched point |

## 9. What does not transfer, and why

- Developmental stage machines and critical periods. Our model is frozen. Staged exposure does not make an LLM lose plasticity (b15). Schema 4b already warns against stage machines (a01 note).
- Neural mechanisms (competition, cooperation, chronotopy, caudal-to-rostral maturation). They are training-time or brain-level; no scaffold component corresponds (b02, b09).
- Curricula of any form in pretraining or post-training. We do not train; and they fail anyway (K07). The one adaptive success (Voyager, OMNI) is about task selection, which the schema already treats as search.
- Human syndrome results (FXS, WS, DS). Small, heterogeneous groups; the mechanism is not an LLM mechanism. They give method ideas only (error types, time-course).
- Sparse-autoencoder conflict features (c06). Needs weights; our agent is API-only.
- Cultural style steering. Language and persona prompts do not reliably shift LLM style; pretraining mix does, and we cannot change it (c14, a24).
- Poverty and SES effects on attention (b14). No agent analogue.
- Child-like training data (c19). Not testable on a frozen model.
- Self-report scales (AHS) as attention measures. They test answers to questions, not selection (a18).
- Using "developmentally human-like" as a goal. Smaller models look more child-like (c12); that is not better attention.

## 10. Open questions

1. Does naming components before repair help beyond a generic prompt? No direct test exists (gap 1).
2. Does "name the target attribute first" close the Stroop word-capture gap, and does it hold across model sizes? Not tested anywhere found (gap 2).
3. Does the retro-cue style re-focus step help in reasoning mode on current models? Gains are neutral in 22 of 28 reasoning tests (d03).
4. Does time-on-task slope predict agent failure better than mean accuracy? Closest study is on unreliability across runs (d04), not slope (gap 4).
5. Do FXS-style repeat visits exist in agent search loops, and does a visited-set guard fix them? No source (gap 7).
6. Is the Western-focal versus East Asian-context gap in VLMs real once image set is fixed? Not re-examined (gap 6).
7. Do the unopened founding papers (Elman 1993, Rueda 2004, Masuda and Nisbett 2001 full text) match the second-hand numbers? Only abstracts were available (gap 8).
8. Is the Voyager curriculum gain real at equal tokens and against an equally good non-LLM proposer? (gap 9).
9. Why does the CommonSenseQA collapse under review (75.8 to 38.1) happen, and how much is prompt wording (d11)?
10. How much of the cultural-style result in LLMs depends on judge model and prompt wording versus the model itself (c15 shows judge disagreement of 29.0% vs 17.75%)?
11. Does the position effect still matter for current long-context models? Numbers are from 2023 models (d01).

## 11. Sources

[V] opened (full text or enough text to read the numbers used) and [M] snippet or abstract only. Evidence ids are in brackets.

Founding and reviews (neuroconstructivism)
- [M] Karmiloff-Smith (1998) Development itself is the key to understanding developmental disorders. https://europepmc.org/search?query=Development%20itself%20is%20the%20key%20to%20understanding%20developmental%20disorders [a01]
- [M] Karmiloff-Smith (2009) Nativism versus neuroconstructivism. https://pubmed.ncbi.nlm.nih.gov/19209990/ [a02, b01] (abstract page read)
- [M] Scerif and Karmiloff-Smith (2005) The dawn of cognitive genetics? https://europepmc.org/search?query=The%20dawn%20of%20cognitive%20genetics?%20Crucial%20developmental%20caveats [a03]
- [M] Scerif (2010) Attention trajectories, mechanisms and outcomes. https://onlinelibrary.wiley.com/doi/10.1111/j.1467-7687.2010.01013.x [a04]
- [V] Amso and Scerif (2015) The attentive brain. https://pmc.ncbi.nlm.nih.gov/articles/PMC4885514/ [a05, a06, b09, b10, b24] (first 100,000 of about 208,000 characters)
- [M] Sirois et al. (2008) Precis of Neuroconstructivism. https://pubmed.ncbi.nlm.nih.gov/18578929/ [b02]
- [M] Thomas et al. (2009) Using developmental trajectories. https://pubmed.ncbi.nlm.nih.gov/19252129/ [b03, b26]
- [M] Rival chapter on neuroconstructivism vs nativism. https://academic.oup.com/book/57984/chapter/476483365/chapter-pdf/58684844/workid-ukukac0011869-book-part-23.pdf [a23]

Primary human studies
- [V] Scerif et al. (2007) Fragile X attentional control. https://pmc.ncbi.nlm.nih.gov/articles/PMC2613507/ [a07, a08]
- [V] Shalev et al. (2019) Williams and Down syndrome sustained attention. https://pmc.ncbi.nlm.nih.gov/articles/PMC6891877/ [a09, a25]
- [V] Chernenok et al. (2019) Orienting in FXS. https://pmc.ncbi.nlm.nih.gov/articles/PMC6635477/ [a10, a26]
- [V] Thomas et al. (2019) Computational modeling of interventions. https://pmc.ncbi.nlm.nih.gov/articles/PMC6776073/ [a11, a27]
- [V] Thomas et al. (2020) Individual differences in Down syndrome. https://pmc.ncbi.nlm.nih.gov/articles/PMC7438975/ [a12]
- [V] D'Souza et al. (2026) Williams syndrome comprehension-production gap. https://pmc.ncbi.nlm.nih.gov/articles/PMC12781623/ [a13]
- [M] Cornish, Scerif and Karmiloff-Smith (2007) Syndrome-specific trajectories. https://pubmed.ncbi.nlm.nih.gov/17710820/ [b04, b25]
- [M] Scerif et al. (2005) To look or not to look. https://pubmed.ncbi.nlm.nih.gov/15829080/ [b05]
- [M] Scerif et al. (2012) Attention across modalities, fragile X. https://pubmed.ncbi.nlm.nih.gov/22211574/ [b06]
- [M] Astle and Scerif (2011) Attention and VSTM. https://pubmed.ncbi.nlm.nih.gov/21185321/ [b07]
- [M] Astle, Nobre and Scerif (2012) Attentional control constrains VSTM. https://pubmed.ncbi.nlm.nih.gov/20680889/ [b08]
- [V] Wass (2015) Applying cognitive training to executive functions. https://pmc.ncbi.nlm.nih.gov/articles/PMC4270409/ [b11, b12, b13]
- [V] Brandes-Aitken et al. (2019) Sustained attention in infancy. https://pmc.ncbi.nlm.nih.gov/articles/PMC6528818/ [b14]
- [M] Rueda et al. (2004) Development of attentional networks. https://europepmc.org/search?query=Development%20of%20attentional%20networks%20in%20childhood [a14]
- [M] Rueda et al. (2005) Training, maturation, genetic influences. https://europepmc.org/article/MED/16192352 [d15]
- [M] Fan et al. (2002) Attention Network Test. https://europepmc.org/search?query=Testing%20the%20efficiency%20and%20independence%20of%20attentional%20networks [a15]
- [M] Masuda and Nisbett (2001). https://europepmc.org/article/MED/11708567 [a16, d14]
- [M] Chua, Boland and Nisbett (2005). https://pmc.ncbi.nlm.nih.gov/articles/PMC1194960/ [a17]

Models and replication of "starting small"
- [M] Rohde and Plaut (1999). https://www.sciencedirect.com/science/article/abs/pii/S0010027799000311 [b21]
- [V] Rafferty and Griffiths (2010). https://cocosci.princeton.edu/tom/papers/langped.pdf [b22]
- [M] Elman (1993) Starting small (no URL; not opened) [c27]
- [M] Huebner et al. (2021) BabyBERTa (described via Padovani) [c28]
- [V] Achille, Rovere, Soatto (2019). https://arxiv.org/abs/1711.08856 [c20]
- [V] Kleinman et al. (2024). https://arxiv.org/abs/2308.12221 [c21]
- [V] Kleinman et al. (2023). https://arxiv.org/abs/2210.04643 [c22]
- [V] Pawlak (2025). https://arxiv.org/abs/2510.09687 [c23]

Language-model studies
- [V] Constantinescu et al. (2025). https://arxiv.org/abs/2407.19325 [b15, b23]
- [V] Warstadt et al. (2023) BabyLM findings. https://arxiv.org/abs/2504.08165 [b16, c16]
- [M] Warstadt et al. (2023) BabyLM, ACL Anthology. https://aclanthology.org/2023.conll-babylm.1/ [a22]
- [V] Hu et al. (2024) Second BabyLM. https://arxiv.org/abs/2412.05149 [c17]
- [V] Martinez et al. (2023) CLIMB. https://arxiv.org/abs/2311.08886 [b17, c18]
- [V] Salhan et al. (2024). https://arxiv.org/abs/2410.22886 [b18]
- [V] Opper et al. (2023). https://arxiv.org/abs/2311.00128 [b19]
- [V] Chobey et al. (2023). https://arxiv.org/abs/2311.18761 [a21, b20]
- [V] Padovani et al. (2025). https://arxiv.org/abs/2505.23689 [c19]
- [V] Jin et al. (2023). https://arxiv.org/abs/2308.14242 [a18, c01, c02]
- [V] Sun and Wang (2025). https://arxiv.org/abs/2510.05869 [a19, c03, c04]
- [V] Sabir et al. (2025). https://arxiv.org/abs/2507.00700 [a20, a24, c15]
- [V] Ananthram et al. (2025). https://arxiv.org/abs/2406.11665 [c14]
- [V] Hu (2025) Conflict adaptation in VLMs. https://arxiv.org/abs/2510.24804 [c05, c06]
- [V] Wang et al. (2026) Increasing computation resolves conflicts. https://arxiv.org/abs/2505.18969 [c07]
- [V] Teker et al. (2026) Feature competition. https://arxiv.org/abs/2610.12650 [c08]
- [V] Hou et al. (2026) CogBattery. https://arxiv.org/abs/2607.24999 [c09, c10]
- [V] Tan et al. (2024) DevBench. https://arxiv.org/abs/2406.10215 [c11]
- [V] Tan et al. (2026) LEVANTE-bench. https://arxiv.org/abs/2606.05497 [c12, c13]
- [V] Wang et al. (2025) CogLM. https://arxiv.org/abs/2408.09150 [c24]
- [V] Wang et al. (2023) Voyager. https://arxiv.org/abs/2305.16291 [c25, d12]
- [V] Celik et al. (2023) Developmental scaffolding. https://arxiv.org/abs/2309.00904 [c26]
- [V] Liu et al. (2023) Lost in the middle. https://arxiv.org/abs/2307.03172 [d01]
- [V] Xu et al. (2023) Re-reading (RE2). https://arxiv.org/abs/2309.06275 [d02]
- [V] Leviathan et al. (2025) Prompt repetition. https://arxiv.org/abs/2512.14982 [d03]
- [V] Laban et al. (2025) Lost in multi-turn conversation. https://arxiv.org/abs/2505.06120 [d04]
- [V] Mordig et al. (2026) Rethinking easy-to-hard. https://arxiv.org/abs/2603.27226 [d05]
- [V] Vu et al. (2024) Curriculum demonstration selection. https://arxiv.org/abs/2411.18126 [d06]
- [V] Baek et al. (2024) Revisiting ICL with long context. https://arxiv.org/abs/2412.16926 [d07]
- [V] Liu et al. (2024) ICCL. https://arxiv.org/abs/2402.10738 [d08]
- [V] Lu et al. (2022) Fantastically ordered prompts. https://arxiv.org/abs/2104.08786 [d09]
- [V] Olausson et al. (2024) Is self-repair a silver bullet. https://arxiv.org/abs/2306.09896 [d10]
- [V] Huang et al. (2024) LLMs cannot self-correct yet. https://arxiv.org/abs/2310.01798 [d11]
- [V] Zhang et al. (2023) OMNI. https://arxiv.org/abs/2306.01711 [d13]
- Search log (no URL) [d16]

Note on status: the b-file entries marked opened:true for PubMed pages were abstract pages only; they are marked [M] here for that reason.

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 11 established claims: 6 confirmed as written, 5 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **A07.09-K02** (reworded: the sources support less). Thomas 2009 compares matching with trajectories and argues for trajectories, but does not call mental-age matching simply weak; Chernenok 2019 (a10/a26 are the same paper, b03/b26 the same paper) uses MA matching and does not evaluate it, so support rests on one paper. Corrected claim: Mental-age matching has limitations as a control; studying trajectories across several ages can distinguish different types of delay from atypical development (Thomas et al. 2009).
- **A07.09-K05** (reworded: the sources support less). Numbers all match (Astle 2012, Leviathan 2025 47/70, 21.33->97.33, 5/1/22; RE2 averages +1.23 to +5.25), but the LLM analogue is mis-described: prompt repetition duplicates the whole prompt, and the paper cites prior work that repeating only the question gives no gains; RE2 gains are davinci-003 averages with some ChatGPT drops. Corrected claim: Attentional control constrains visual short-term memory in children; retro-cue skill predicted span while uncued memory did not. LLM analogue: repeating the whole prompt (not just the question) helps non-reasoning calls (47 of 70 benchmark-model wins, 0 losses; Gemini 2.0 Flash-Lite NameIndex 21.33% to 97.33%) but is about neutral with step-by-step reasoning (5 wins, 1 loss, 22 neutral); re-reading the question gives average gains of about +1 to +5 points for text-davinci-003 on reasoning sets, with a few drops for ChatGPT.
- **A07.09-K14** (reworded: the sources support less). Numbers match Hu 2025 and Wang 2025 (47 VLMs), but the feature-group ablation (3.38x, 8.33x) was done in one model (InternVL 3.5 4B) using transcoder supernodes, and conflict adaptation was tested only in VLMs, so the claim is wider than the evidence. Corrected claim: VLMs show Stroop/flanker congruency effects (47 VLMs across seven conflict paradigms), and 12 of 13 open VLMs show conflict adaptation on a sequential Stroop task (the exception, Qwen2.5-VL-72B, was at ceiling); in one model, InternVL 3.5 4B, ablating a conflict-modulated feature group in layers 24-25 raised errors 3.38x on CI trials (17.5% to 59.2%) and 8.33x on II trials (2.5% to 20.8%).
- **A07.09-K16** (reworded: the sources support less). Numbers verified (Qwen 0.8B math 29.6 to 57.0 with CoT; InternVL 8B +12.7 vs 2B -20.3 pp), but DevBench reports a correlation not that accuracy drives human-likeness, and LEVANTE groups children by IRT ability, not age, with the match holding only for math, sentence understanding and theory of mind. Corrected claim: Developmental benchmarks (DevBench, LEVANTE-bench, CogLM) show human-likeness correlates with accuracy, and on some tasks (math, sentence understanding, theory of mind) the smallest models match the error patterns of lower-ability (often younger) children; prompt-engineering gains are inconsistent (Qwen 0.8B math 29.6% to 57.0% with CoT, while the same expert-prompt framing raised InternVL 8B matrix reasoning by 12.7 pp but cut InternVL 2B by 20.3 pp).
- **A07.09-K21** (reworded: the sources support less). Lost in the Middle numbers are right (56.1% closed-book; mid positions below it at 20 docs, and below the 16K closed-book 56.0% at 30 docs), but the paper found placing the query before and after the documents does not fix the multi-document QA middle drop, and prompt repetition was never tested on position effects, so advice to restate the question is not supported. Corrected claim: Position matters in long context: relevant information in the middle can drop accuracy below the no-document baseline (GPT-3.5-Turbo 56.1% closed-book), so important items should be placed at the start or end (e.g. by reranking); query-aware contextualization (query before and after) did not remove the middle-position drop in multi-document QA.
