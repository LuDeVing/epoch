# Usage-based and connectionist models: deep document

*Subfield F01.10. Evidence files: evidence_a-d.jsonl (ids a01-a25, b01-b25, c01-c26, d01-d23). Claims: claims.jsonl (F01.10-K01 to K29). Cross-check: critique.md. Written 2026-12-07. Honest limit: the founding works (Elman 1990 and 1993, Tomasello 2003, MacWhinney, Bybee) were never opened. Their numbers come only from later papers that quote them.*

## 1. What it is

Usage-based theory says language is learned from use. A child hears many utterances, stores them, finds patterns, and builds constructions (form plus meaning pairs). Frequency of use drives what is learned. No innate grammar module is needed to start the process.

Connectionist models are the test bench for this view. A neural network sees text and learns to predict the next item. If it learns grammar from that alone, the usage-based claim gains support. If it does not, the nativist claim (built-in structure) gains support.

Modern language models are the largest such networks. So this subfield is now the same question asked at scale: what does next-word training on text give, and what does it not give?

Three questions run through this document.
1. Does next-word training alone give hierarchical structure? Partly. It depends on depth, data type and test (sections 3 and 5).
2. Does a model learn like a child? Mostly no. Word learning order, concreteness and length effects differ.
3. What does this mean for an agent built as a scaffold around a fixed model? Mainly cautions about trusting implicit structure, plus a few memory ideas to test (section 7).

Links to other subfields in this run (not covered here): Cognitive grammar and construction grammar; Embodiment and image schemas; LLMs as cognitive subjects; Evolution and convergence; Learning theory; Developmental and cultural attention; Link to variational methods.

## 2. History and theories in depth

**1986: the past-tense model.** Rumelhart and McClelland built a one-layer pattern associator over Wickelphone and Wickelfeature trigrams. It mapped English verb stems to past tense with no rules. Data: 506 verb types, 98 irregular, tested on training data only. Pinker and Prince (1988) attacked it. They estimated it chose the right past form for about 67% of stems. They also said the U-shaped learning curve came from the training schedule (irregulars first, then a flood of regulars), not from the model. [a01, a04, b10, d06]

**Answer 30 years later.** Kirov and Cotterell (2018) trained a modern attention encoder-decoder RNN on characters. It reached 98.9% on held-out regular verbs and 95.1% on all held-out verbs. The rule-based Minimal Generalization Learner scored 94.5% overall but 0.0% on held-out irregulars. The RNN got 28.6% on held-out irregulars, but that is 2 of 7 items. [a02, d06, K09]

**1990 to 1993: simple recurrent networks (Elman).** Elman (1990) showed that a network with context units, trained to predict the next element, builds structure in its hidden states. Elman (1993) said the network failed on complex sentences unless training started with simple input or memory grew over time ("starting small", linked to Newport's "less is more" for critical periods). Figures as quoted by Rohde and Plaut: 107,000 sentences, 75% complex, four staged corpora of 10,000 sentences (0, 25, 50, 75% complex), final error 0.177, mean cosine 0.852 (SD 0.259). The original was not opened. [a22, c24, d14, K23]

**1999: starting small fails.** Rohde and Plaut (1999) found that training on full-complexity input from the start beat staged input in all grammar classes (F(1,150)=53.8, p<.001). Limited memory gave no gain (0.027 vs 0.025). Staged input helped only when no semantic constraint linked clause and subclause. [d13, d14, K13, K25]

**Usage-based linguistics (Tomasello, Bybee, Goldberg, MacWhinney).** Tomasello (2003): children begin with item-based schemas ("more X", "X kick") and generalise slowly. Bybee: type frequency (how many different items fill a slot) drives productivity; token frequency (how often one item occurs) entrenches single items. MacWhinney's competition model: cues compete, and cue strength depends on how often the cue is available and how reliable it is. None of these was opened this session. [a23, K23]

**Poverty of the stimulus debate.** Nativists say child input lacks the evidence needed to pick hierarchical rules (the classic case is forming yes/no questions). Children aged 3 to 5 prefer the hierarchical rule and do not make linear errors (Crain and Nakayama 1987; Ambridge et al. 2008, as cited). Yedetore et al. tested whether models can learn this from child-scale text. [c03, c23]

**Scale era (2018 to 2026).** Targeted tests with minimal pairs (Marvin and Linzen 2018, BLiMP 2020) measure syntax in LMs. Data-efficiency tests (Zhang et al. 2021, Huebner et al. 2021) ask how much text is needed. The BabyLM challenge (2023, 2024, 2025) asks for the best model trained on 10M or 100M words, roughly what a child might hear. Counterfactual training (Kallini 2024, Misra and Mahowald 2024) removes or alters parts of the input to test what drives learning. Warstadt and Bowman (2022) argued that such simulations only count if data quantity, type and learner bias are close to a child's. Top LMs see about 1,000 times a child's data. [a20, b20, c04]

**Competing explanations.**
- Frequency explains it (usage-based): models track token frequency. Supported for word learning order and variable morphology.
- Abstraction from related items explains it: models generalise a rare construction from near ones. Supported by the AANN results.
- Architecture and inductive bias: depth, objective and tokenisation matter more than data type or order. Supported by Hu 2020, Mueller and Linzen 2023, BabyLM.
- Formal vs functional competence (Mahowald et al. 2023): LMs have formal competence and weaker functional competence. [a21]

## 3. Core findings with exact numbers

Status: established = two or more independent sources; single = one source; contested = sources disagree. Evidence ids in brackets.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| 1986 past-tense net got stems right | about 67% (Pinker and Prince estimate); 506 verbs, no held-out set | Kirov and Cotterell 2018 [a01, d06] | single |
| Modern RNN past tense | regular held-out 98.9; all held-out 95.1; irregular held-out 28.6 (2 of 7); rule learner 0.0 on irregulars | Kirov and Cotterell 2018 [a02, d06] | single |
| LSTM and Transformer on CHILDES do not pick the hierarchical question rule | 9.6M words (about 8.6M train); perplexity 5-gram 24.37, LSTM 20.05, Transformer 19.69; fully hierarchical choices 26% LSTM, 27% Transformer; 10 seeds; over 70% prefer a rule using linear order | Yedetore et al. 2023 [b01, c01, d01] | single (K01) |
| Same models trained on question pairs | random test full-question accuracy LSTM 0.68, Transformer 0.87; on rule-splitting items both act linear; train/val/test 10,870 / 1,360 / 1,358 | Yedetore et al. 2023 [b02, c02] | single |
| Hierarchical bias with child-directed speech and depth | CHILDES 5M words: main-auxiliary 0.73 (sd .04); Wikipedia 100M 0.20; Wikipedia+CHILDES 105M 0.27; C4 100M 0.60; C4+CHILDES 0.67; slope per layer 0.70, width 0.13, feed-forward 0.25; 5 seeds | Mueller and Linzen 2023 [b14, d11, d12] | established (K02) |
| Rare AANN construction learned | 70% vs chance 20%; 47% with all 2,448 AANNs removed (0.02% of 11.5M utterances); 4-gram 41%; GPT-2 XL 78%; Llama-2-7B 83%; holding out related constructions cuts likelihood 36.5% | Misra and Mahowald 2024 [a16, a17, d02] | single (K03) |
| AANN learned better with more varied fillers | direction only recorded; Bybee-style | Misra and Mahowald 2024 [b04, c09] | single |
| Word learning order tracks frequency in models | adjusted R2 0.91-0.94 models; 0.01 children (0.03 in another regression); 600+ CDI words; 4 models | Chang and Bergen 2022 [a14, d08] | single (K05) |
| No concreteness effect; longer words learned earlier in models | no significant concreteness effect in any of 4 models; word length effect negative in all 4 | Chang and Bergen 2022 [a15, c14] | single (K06) |
| Words in long utterances learned later (like children) | in BERT, BiLSTM, GPT-2; not unidirectional LSTM | Chang and Bergen 2022 [c22] | single |
| Architecture beats data size, barely | AIC -581 (drop data size) vs -574 (drop architecture); 1M, 5M, 14M, 42M tokens; 20 combos, 34 test suites; one structurally supervised model matched a sequence model on 100x data | Hu et al. 2020 [a08, d03] | single (K07) |
| Perplexity and syntax come apart | n-gram perplexity 240.21 / 158.60 / 125.58 / 106.09 at 1/5/14/42M tokens; architectures win on different circuits | Hu et al. 2020 [a24] | single (K08) |
| Long-distance agreement is weak in an LSTM LM | across prepositional phrase .57 (human .85); across object relative .50 (human .85); simple agreement .94 (human .96) | Marvin and Linzen 2018 [a09, d07] | single (K10) |
| BLiMP overall (corrected) | 5-gram 60.5, LSTM 68.9, Transformer-XL 68.7, GPT-2 80.1, human 88.6; 67 datasets of 1,000 pairs, 12 phenomena | Warstadt et al. 2020 [d04] | single |
| NPIs and islands barely improve with data | LSTM slope per doubling: NPIs 0.0078, islands 0.0036, vs anaphor agreement 0.0623 | Warstadt et al. 2020 [a12] | single (K11) |
| Small models on child-directed data | RoBERTa-base 30B words 81.1; same model on 5M words 59.2; BabyBERTa (about 8M params, 6,000x less data) near RoBERTa-base on grammar probes | Huebner et al. 2021 [a13] | single |
| BabyLM 2023 top result | ELC-BERT aggregate 0.74 vs Llama 2 0.71, RoBERTa-base 0.70, OPT-125M 0.60; 31 papers, 162 models | Warstadt et al. 2023 [a05, a06, c06, d05] | established (K14) |
| Curricula do not help | 13 of 31 teams (41.9%) used curricula; CLIMB won the negative-result award; 2025 mixed again | BabyLM 2023, 2025 [a07, c07, d15, d16] | established (K12) |
| Starting small fails | F(1,150)=53.8; divergence 0.122 complex vs 0.298 simple (F(1,22)=121.8); limited memory 0.027 vs 0.025 | Rohde and Plaut 1999 [d13, d14] | established (K13) |
| Frequency changes rule application | agreement near 96% at 10,000 occurrences; 59.91% at frequency 1; 62.5% when competing form 16x+ more frequent | Wei et al. 2021 [b12, d09] | single |
| Impossible languages are harder | GPT-2 small, 5 seeds; English lowest perplexity; WordHop worse than TokenHop | Kallini et al. 2024 [a19, b05] | single (K17) |
| No critical period in LMs | no age-of-exposure penalty without a plasticity regulariser | Constantinescu et al. 2024 [b17] | single (K21) |
| "Yes bias" is a prompt effect | 80 sentences originally; GPT-3.5 and GPT-4 beat humans with human-style coding; 43% of humans called one flawed sentence grammatical | Hu et al. 2024 [b21, c10] | established (K18) |
| ChatGPT fails the wug test | English acc@1 under 60% zero-shot vs human 87.64%; German best 88.94%; Tamil no correct output zero/one-shot | Weissweiler et al. 2023 [b06, c11] | single (K16) |
| GPT-4 productive morphology | trails humans by 43 (Turkish) and 51 (Finnish) points; OOD gap 40.8 and 48.9; 5-shot CoT <= 5-shot plain; 2 native speakers, 70 and 60 samples | Ismayilzada et al. 2025 [d19, d20] | single (K16, K24) |
| Frequent-but-wrong generalisation | GPT-J follows token frequency; humans type frequency; -ive about .66, -ous .61-.70 for the best model | Hofmann et al. 2024 [d21] | single (K27) |
| Form without meaning for constructions | probe 80%+ for comparative correlative form; no model above chance on meaning; BERT same-construction probe about 85% after 500 examples | Weissweiler 2022, 2023; Tayyar Madabushi 2020 [b13, b18, c18] | single (K15) |
| In-context grammar learning | Kalamang to English: Claude 2 44.7 chrF vs human 51.6; English to Kalamang 45.8 vs 57.0; 12 models; longest-common-substring retrieval beat embedding retrieval | Tanzer et al. 2024 [c15, c16] | single (K19) |
| Olympiad linguistic puzzles | 1,133 puzzles, 94 languages; mean exact match 20.8% over 12 models; best 46.3%; no-context baseline 12.0%; hard best 38.7% | Bean et al. 2024 [c17, c21] | single (K20) |
| Coverage-based demonstrations | up to +23 points (SMCalFlow-CS 50.3 to 73.5, Codex); GeoQuery easy +5.11, hard +10.72 | Levy et al. 2023; Xiao et al. 2025 [d22, d23] | established (K26) |
| Grounded learning from one child | 61 hours, 600,000 frames, 37,500 utterances; Labeled-S 61.6% (shuffled 26.7%, random features 38.0%, CLIP 66.7%, linear probe 81.6%); 64 novel categories 34.7% (chance 25%) | Vong et al. 2024 [d10, d17, d18] | established (K22) |

## 4. Mechanisms and models

**4.1 Pattern associator (1986).** Input: the stem as Wickelphone trigrams (each letter with its neighbours). Output: the past form as trigrams. One layer of weights, trained with the perceptron rule. No hidden layer. Weak: poor generalisation to novel stems, and the training order built the U-curve. [a01, a04]

**4.2 Simple recurrent network (Elman).** At each step, the input and a copy of the last hidden state feed a hidden layer. The output predicts the next token. Loss is prediction error. Hidden states come to encode grammatical class and structure. To implement: one recurrent layer, copy-back context units, truncated back-propagation. "Starting small" means beginning with simple sentences, or resetting the context every 3 to 4 words and then widening. Rohde and Plaut show it is not needed with ordinary initial weights. It mattered only when initial weights were tiny (+-0.001). [d13, d14]

**4.3 Encoder-decoder with attention (Kirov and Cotterell).** Characters in, characters out, attention over the encoder, no hand-built phonology, 100 epochs. Split train/dev/test by verb type, and compare with a rule learner on the held-out split. [a02]

**4.4 Next-word LM pipeline with minimal-pair scoring.** Train an LSTM (2 layers, hidden 800) or Transformer (4 layers) on one corpus. A model passes a pair if it gives the grammatical string higher probability. BLiMP has 67 datasets of 1,000 pairs. Yedetore et al. asked a sharper question: among 6 candidate questions, which rule does the model favour? [b01, d12, a11]

**4.5 Pre-train then fine-tune on ambiguous data (Mueller and Linzen).** T5-style denoising pre-training on a corpus (1M to 1B words), then fine-tuning on yes/no questions where both rules fit. Test on cases where only the hierarchical rule is right. Result depends on depth (slope 0.70 per layer). [d11]

**4.6 BabyBERTa and BabyLM tricks.** Small RoBERTa (about 8M parameters) that never predicts unmasked tokens, trained about 2 hours on 1 GPU on 5M words of child-directed speech. BabyLM winners: LTG-BERT or ELC-BERT with hundreds to 2,000+ epochs, shorter sequences, distillation from a teacher, data recombination (Contextualizer: 100M words recombined to match a 4B-word set). 2025: diffusion MLM, mixture of experts, teacher-in-the-loop RL, tokenisation changes. [a13, a06, a07, c20, d15, d16]

**4.7 Counterfactual corpus ablation (Misra and Mahowald; Kallini).** Detect a construction by regex (recall about 95%), remove all instances, retrain, test. Hold out related frequent constructions to find which supports generalisation. Alter word order to build "impossible" languages. Use 5 or more seeds. [a16, a17, a19]

**4.8 Exemplar analogy (generalised context model).** Predict a form by similarity-weighted votes from all stored examples. Hofmann et al. show this fits GPT-J on variable morphology better than a rule model. The weights follow token counts. [d21]

**4.9 Grounded CVCL (Vong).** Contrastive learning pairs headcam frames with the utterance said at that time. An image encoder and a text encoder; matching pairs are pulled together and mismatched pairs pushed apart. Evaluated by 4-way choice. [d17, d18]

**4.10 Coverage-based demonstration selection (Levy et al.).** Pick demonstrations that together cover every structure the target needs, instead of the k most similar. Greedy set cover over structure tokens. TopK-Div is a diversity-aware top-k. [d22, d23]

## 5. What holds up

**Holds up (two or more sources).**
- Starting small does not help in plain recurrent nets, and curricula gave no consistent gains in BabyLM 2023 or 2025. [K12, K13]
- Small, well-designed models on 10M to 100M words can beat much larger skylines on the BabyLM aggregate. Architecture, objective, epochs and teacher interaction win. [K14, K28]
- Hierarchical bias depends strongly on depth and on the training data type. Child-directed speech needs about 20x less text than Wikipedia for a similar effect in one setup. [K02]
- The "LLMs say yes to everything" claim is largely a prompt and metric artefact. Measure with string probability over minimal pairs, or a well-formed prompt. [K18]
- Coverage-diverse demonstrations help on hard and out-of-distribution items. [K26]
- One child's headcam gives word-referent mappings above chance, but poor transfer to new categories. [K22]

**Failures and contradictions.**
- Yedetore (models do not pick hierarchy from about 9.6M words) vs Mueller and Linzen (over 50% hierarchical from 5M words). Mostly explained by depth (2 to 4 layers vs up to 16), fine-tuning on ambiguous data, and test design. No single experiment varies all three. [critique]
- Chang and Bergen (frequency governs word learning) vs Misra and Mahowald (generalisation beyond frequency). Compatible only if frequency governs single words and abstraction governs constructions. That reconciliation is a guess.
- Constantinescu: no critical period in LMs, against claims that such effects follow from statistical learning alone. [K21]
- Type vs token frequency: Bybee predicts type frequency. Misra and Mahowald show a variability effect, but Hofmann et al. find GPT-J follows token frequency. Contested. [K04, K27]

**Moderators.**
- Frequency: rule application drops from near 96% to about 60% at low frequency, and when the wrong form is 16x more frequent. [b12]
- Task difficulty: diverse demonstrations help hard tasks (+10.72) more than easy ones (+5.11), and about +-1% on easy classification. [d23]
- Phenomenon: agreement rises steeply with data (0.0623 per doubling for anaphors); NPIs and islands do not (0.0078, 0.0036). [a12]
- Script and tokenisation: agglutinative languages and non-English BPE hurt; tokenisation was the highest-leverage factor in one Slovak replication. [d16, d19]
- Test design: random test sets hide the failure that rule-splitting items expose. [b02]

**Interventions that worked.** Depth. Child-directed data (for hierarchical bias in deep models). Many epochs on small data. Teacher distillation or interaction. Data recombination. Coverage-based example selection. Retrieval of similar sentences for low-resource translation. Few-shot examples for English wug. A short one-shot prompt for German wug (88.94%).

**Did not work.** Curricula. Starting small. More parameters (GPT-2 117M to 1558M all at 0.84 on BLiMP). Chain-of-thought on productive morphology. Mixing CHILDES into larger web corpora (0.27 and 0.67 vs 0.73). Multimodal data in BabyLM (baselines stayed strong). More data for NPIs and islands.

**Evidence quality.** Most claims rest on one paper counted across several lines. Nine claims were downgraded to single-source. Elman 1993, Tomasello, MacWhinney and Bybee were not opened.

## 6. Language models

**Small and mid-size models (2018 to 2023).**
- Agreement across clauses: .50 to .57 vs human .85 (LSTM, 2018). [a09]
- Overall BLiMP: LSTM 68.9, GPT-2 80.1, human 88.6. [d04]
- Question formation: 26 to 27% fully hierarchical choices in next-word-only models. [d01]
- Rare construction learned at 70% at BabyLM scale; Llama-2-7B 83%. [a16]
- Word learning order: frequency R2 0.91 to 0.94. [a14]

**What changed performance, and by how much.**
- Depth: slope 0.70 per layer vs 0.13 for width (fit on parameters). [d11]
- Data type: CHILDES 5M words 0.73 vs Wikipedia 100M 0.20. [d12]
- Training regime: 450+ epochs (Strict) and 2000+ (Strict-Small) for the winner; Strict beat Strict-Small by only a small margin despite 10x data. [a06]
- Architecture vs data: AIC 7 points apart. [d03]
- Parameter count: no effect on BLiMP from 117M to 1558M. [a12]
- Prompt framing: moved the "yes bias" finding from failure to success. [b21]

**Frontier and chat models (2023 to 2025).** Evidence is sparse and mostly negative on novel productivity.
- ChatGPT wug test, English under 60% acc@1 (human 87.64%); it exaggerates productive suffixes. [b06, c12]
- GPT-4 on Turkish and Finnish: 43 to 51 points behind humans; near zero for many-morpheme words; CoT no help. [d19, d20]
- Comparative correlative: encoders recognise the form and fail on meaning. [b13] (Encoders, not chat models.)
- LINGOLY: mean 20.8% over 12 models, best 46.3% (Claude Opus); easy items inflated by memorisation (baseline 12.0%). [c17, c21]
- Kalamang with a grammar book: Claude 2 44.7 chrF vs human 51.6; no context gives no usable translation. [c15]
- GPT-3.5 Turbo and GPT-4 beat humans on a grammaticality task once coded like the human data. [c10]
- Coverage-based demonstrations: Codex up to +23; open models up to 70B +5 to +11. [d22, d23]

**Missing.** No 2025 to 2026 frontier or reasoning-model results on BLiMP, wug or LINGOLY with equal-token controls. No test of explicit bracketing on hierarchical rules in a frontier model. These are the biggest gaps. [critique GAPS 1, 6]

## 7. What our agent should take

Schema parts: G = guardrails, S = states, O = operators, memory = section 5 of SCHEMA.md. Status: [E] established, [S] single-source, [C] contested. Honest summary: this subfield gives cautions more than mechanisms. Most proposals are untested on an agent.

### Add now (established)

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| Do not add curricula or easy-first ordering as a scaffold step. Add "curriculum / starting small" to section 4b. | 4b, S2 | [E] | K12, K13: a05, a07, c07, d13, d14, d15 |
| Elicit grammar or well-formedness judgments by forced choice or string probability, or a well-formed prompt, not a loose yes/no. Applies to any step where a model judges acceptability. | G5 | [E] | K18: b21, c10 |
| For hard or off-distribution items, choose examples for coverage of needed structures, not only nearest similarity. Established on semantic parsing only, so also test on our items (U2). | memory, S2 | [E] on parsing; [S] on our items | K26: d22, d23 |

### Test first

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| Explicit decomposition (bracket the clause, find the subject, then answer) beats a plain prompt on structure-sensitive items at equal tokens. | O3, S2 | [S], untested on frontier | K01: b01, c01, d01 |
| Retrieve near-analogue examples (related constructions), not only exact matches, for rare patterns. | memory | [S] | K03, K19: a16, c15, c16 |
| Vary the fillers in few-shot examples (type variety) vs repeat them, at equal tokens. | memory | [C] | K04, K27: b04, d21 |
| Verify form recognition and meaning application separately (a model may tag a construction yet misuse it). | G3, S4 | [S] | K15: b13 |
| Add a code-checked nonce-word step before trusting a morphological or rule answer. | S4, G3 | [S] | K16, K24: d19, d20 |
| Distrust the frequent-but-wrong pattern: probe competing nonce derivations, pick by code. | G5, G10 | [S] | K27: d21 |
| Use a no-context baseline to flag memorised puzzle items. | S0 | [S] | K20: c17, c21 |
| Do not read fluency or low perplexity as correctness. Consistent with existing G10. | G10 | [S] | K08: a24, a08 |
| Critic on real output (teacher feedback) at small scale. Already consistent with S5. | S5 | [S] | K28: d15 |

Not to take: see section 9.

## 8. Concrete tests on our bench

All tests: both arms use equal total tokens (count setup and retrieval). 3 seeds or sample runs per cell. Report the plain pass rate too (G12: search only where there is a foothold).

| # | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 | Structure-sensitive items: yes/no question formation with relative clauses, nested agreement across intervening clauses (about 200 generated items, half rule-splitting) | A plain prompt; B S2 explicit bracketing then answer; C plain with extra samples at same tokens, majority by code | Accuracy on rule-splitting items | B above A and C by 5+ points if the failure is real; no effect if frontier models already pass |
| T2 | Rare-construction acceptability (AANN-like; comparative correlative meaning) | A no examples; B exact-match examples; C near-analogue examples | Accuracy on held-out items; meaning-application accuracy separately from form identification | C > B > A; form-meaning gap visible |
| T3 | Few-shot rule induction on nonce morphology (invented root, rule from 5 examples) | A varied fillers; B repeated fillers | Exact match on novel roots | A above B if type variety matters; a null counts against K04 |
| T4 | Nonce inflection or derivation, Turkish/Finnish-style | A plain 5-shot; B plain plus code-checked nonce-root check; C CoT 5-shot | Exact match by morpheme count | C not above A (replicating d20); B above A only if the check catches errors |
| T5 | Hard compositional parsing items (SMCalFlow-style), 8 demonstrations from a pool | A nearest-neighbour; B coverage-based; C random | Exact match, split easy vs hard | B > A by 5+ on hard; about 0 on easy |
| T6 | Grammaticality on minimal pairs (BLiMP subset, NPI and island items) | A yes/no prompt; B forced choice between the two strings; C pairwise by model probability if available | Accuracy by phenomenon | B and C above A; NPI and island lowest in all arms |
| T7 | Competing nonce derivations (-ity vs -ness, variable patterns) | A plain; B 3 examples with distinct stems; C 3 tokens of one stem | Agreement with human type-frequency preference | B nearer humans than C if type variety works |
| T8 | Olympiad-style puzzles (LINGOLY-like), easy and hard | A plain; B full scaffold (S0 to S8) | Exact match vs no-context baseline | Gain only on items with a foothold (above no-context baseline) |
| T9 | Order of few-shot examples | A random; B easy-to-hard | Accuracy | No difference (replicates K12); a gain would reopen 4b |

## 9. What does not transfer, and why

- **Child-scale training results (BabyLM, CHILDES, Vong).** Our agent is a fixed pretrained model plus a scaffold. We do not train. Findings on data amount, epochs, architecture, objective and tokenisation are for model builders. They inform model choice only.
- **Curricula and starting small.** These failed even in their home setting. In-context order is a different mechanism and stays a test (T9).
- **Word learning order, concreteness, word length.** They describe learning during training, not behaviour at inference. [K05, K06]
- **Critical-period effects, impossible languages.** Properties of training dynamics. [K17, K21]
- **Past-tense debate.** Closed for regular verbs by 2018. The irregular result is 2 of 7 items. No agent action. [K09]
- **Vong grounded learning.** Our agent is text-only. [K22]
- **Child psycholinguistics.** Our bench has no child participants. Tomasello's item-based learning and MacWhinney's competition predictions have no matched LLM tests recorded.
- **Old-model numbers.** LSTMs and 4-layer Transformers (2018 to 2023) are weak guides for frontier models. Treat their failure rates as hypotheses to re-check (T1), not facts about the agent's model.
- **Counterfactual ablation.** Needs retraining. It cannot be done on the agent's model. Only in-context proxies are possible.

## 10. Open questions

1. Does explicit bracketing fix hierarchical errors in frontier models, or do they already pass? No study found.
2. One experiment that varies depth, test design and data filtering together would settle Yedetore vs Mueller and Linzen.
3. Do frontier LLMs generalise rare constructions from near analogues, and does putting analogues in context reproduce it?
4. What were Elman 1993's full results? Does any "start small" ordering matter in few-shot context? No evidence either way.
5. Does type frequency of fillers in few-shot examples help frontier models? Contested: Misra and Mahowald say yes in training; Hofmann et al. say no for GPT-J.
6. How do 2025 to 2026 frontier and reasoning models score on BLiMP, wug tests and LINGOLY at equal tokens?
7. Which predictions of Tomasello (2003) and the competition model are testable on an LLM?
8. Is the form-without-meaning failure still present in chat-scale models?
9. Why do LMs differ so strongly from children in word learning order, and does it matter for agent behaviour?
10. Is tokenisation the main source of the morphology failure on agglutinative languages? (Confound noted in d19, d16.)

## 11. Sources

[V] = opened and read as text this run; [M] = snippet only or not opened.

- [V] Kirov and Cotterell (2018) Recurrent neural networks in linguistic theory: revisiting Pinker and Prince. https://arxiv.org/abs/1807.04783 (a01-a04, b10, d06)
- [V] Marvin and Linzen (2018) Targeted syntactic evaluation of language models. https://arxiv.org/abs/1808.09031 (a09, a10, d07)
- [V] Warstadt et al. (2020) BLiMP. https://arxiv.org/abs/1912.00582 and https://aclanthology.org/2020.tacl-1.25/ (a11, a12, d04)
- [V] Hu, Gauthier, Qian, Wilcox and Levy (2020) A systematic assessment of syntactic generalization in neural language models. https://arxiv.org/abs/2005.03692 and https://aclanthology.org/2020.acl-main.158/ (a08, a24, d03)
- [V] Huebner, Sulem, Fisher and Roth (2021) BabyBERTa. https://aclanthology.org/2021.conll-1.49/ (a13, b16; c26 earlier snippet)
- [V] Chang and Bergen (2022) Word acquisition in neural language models. https://arxiv.org/abs/2110.02406 (a14, a15, b11, c13, c14, c22, d08)
- [V] Zhang, Warstadt, Li and Bowman (2021) When do you need billions of words of pretraining data? https://arxiv.org/abs/2011.04946 (b15)
- [V] Wei, Garrette, Linzen and Pavlick (2021) Frequency effects on syntactic rule learning in transformers. https://arxiv.org/abs/2109.07020 (b12, d09; partial)
- [V] Warstadt and Bowman (2022) What artificial neural networks can tell us about human language acquisition. https://arxiv.org/abs/2208.07998 (a20, b20, c04, c05)
- [V] Yedetore, Linzen, Frank and McCoy (2023) How poor is the stimulus? https://arxiv.org/abs/2301.11462 (b01, b02, c01-c03, c23, d01)
- [V] Mueller and Linzen (2023) How to plant trees in language models. https://arxiv.org/abs/2305.19905 and https://aclanthology.org/2023.acl-long.629.pdf (b14, d11, d12)
- [V] Misra and Mahowald (2024) Language models learn rare phenomena from less rare phenomena: the case of the missing AANNs. https://arxiv.org/abs/2403.19827 (a16, a17, b03, b04, c08, c09, d02)
- [V] Kallini, Papadimitriou, Futrell, Mahowald and Potts (2024) Mission: Impossible Language Models. https://arxiv.org/abs/2401.06416 (a19, a25, b05)
- [V] Constantinescu et al. (2024) Critical period effects in neural language models. https://arxiv.org/abs/2407.19325 (b17)
- [V] Weissweiler et al. (2022) The better your syntax, the better your semantics? https://arxiv.org/abs/2210.13181 (b13)
- [V] Weissweiler et al. (2023) Construction grammar provides unique insight into neural language models. https://arxiv.org/abs/2302.02178 (a18, b19, c18, c19)
- [V] Tayyar Madabushi et al. (2020) CxGBERT. https://arxiv.org/abs/2011.04134 (b18)
- [V] Weissweiler et al. (2023) Counting the bugs in ChatGPT's wugs. https://arxiv.org/abs/2310.15113 (b06, c11, c12)
- [V] Hu, Mahowald, Lupyan, Ivanova and Levy (2024) Language models align with human judgments on key grammatical constructions. https://arxiv.org/abs/2402.01676 (b21, c10)
- [V] Mahowald et al. (2023) Dissociating language and thought in large language models. https://arxiv.org/abs/2301.06627 (a21)
- [V] Warstadt et al. (2023) Findings of the BabyLM Challenge. https://aclanthology.org/2023.conll-babylm.1/ and https://arxiv.org/abs/2504.08165 (a05-a07, b07, b08, c06, c07, c20, d05)
- [V] Hu et al. (2024) Findings of the Second BabyLM Challenge. https://arxiv.org/abs/2412.05149 (b09)
- [V] BabyLM Team (2025) Findings of the Third BabyLM Challenge. https://aclanthology.org/2025.babylm-main.28.pdf (d15, d16)
- [V] Rohde and Plaut (1999) Language acquisition in the absence of explicit negative evidence: how important is starting small? https://www.cnbc.cmu.edu/~plaut/papers/pdf/RohdePlaut99 (d13, d14; b22 snippet)
- [V] Rohde and Plaut (2003) Connectionist models of language processing (review). https://ni.cmu.edu/~plaut/papers/pdf/RohdePlaut03CogStudies.pdf (b23)
- [V] Vong, Wang, Orhan and Lake (2024) Grounded language acquisition through the eyes and ears of a single child. https://gwern.net/doc/ai/nn/cnn/2024-vong.pdf (d10, d17, d18); DOI https://doi.org/10.1126/science.adi1374
- [V] Tanzer et al. (2024) A benchmark for learning to translate a new language from one grammar book. https://arxiv.org/abs/2309.16575 (c15, c16)
- [V] Bean et al. (2024) LINGOLY. https://arxiv.org/abs/2406.06196 (c17, c21)
- [V] Ismayilzada et al. (2025) Evaluating morphological compositional generalization in LLMs. https://arxiv.org/pdf/2410.12656 (d19, d20)
- [V] Hofmann, Weissweiler, Mortensen, Schuetze and Pierrehumbert (2024) Derivational morphology reveals analogical generalization in LLMs. https://arxiv.org/pdf/2411.07990 (d21)
- [V] Levy, Bogin and Berant (2023) Diverse demonstrations improve in-context compositional generalization. https://arxiv.org/pdf/2212.06800 (d22)
- [V] Xiao, Zhao and Huang (2025) The role of diversity in in-context learning. https://arxiv.org/pdf/2505.19426 (d23)
- [M] Elman (1990) Finding structure in time. https://doi.org/10.1207/s15516709cog1402_1 (a22; not opened, 403)
- [M] Elman (1993) Learning and development in neural networks: the importance of starting small. https://doi.org/10.1016/0010-0277(93)90058-4 (c24; numbers only as quoted in d14)
- [M] Tomasello (2003) Constructing a language; MacWhinney (competition model). https://doi.org/10.4159/9780674044982 (a23; not opened)
- [M] Rohde and Plaut snippet on starting small. https://eric.ed.gov/?id=EJ593692 (b22)
- [M] Griffiths-linked review of Rohde and Plaut. https://cocosci.princeton.edu/tom/papers/langped.pdf (b24)
- [M] Marcus (1999) and Rohde and Plaut reply on negative evidence. https://pubmed.ncbi.nlm.nih.gov/10585518/ (b25)
- [M] Rumelhart and McClelland (1986), Pinker and Prince (1988), Crain and Nakayama (1987), Ambridge et al. (2008), Hart and Risley (1995), Bybee: cited through the papers above only.

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 3 established claims: 2 confirmed as written, 1 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **F01.10-K02** (reworded: the sources support less). Mueller and Linzen Table 3 gives Wikipedia 100M main-auxiliary accuracy 0.27 (0.20 is Wikipedia+CHILDES), and Mueller does not cite or test Yedetore et al., so the claim that depth explains the disagreement is an inference not stated in either source. Corrected claim: Child-directed speech yields a hierarchical bias with far less data: in Mueller and Linzen, 5M words of CHILDES reaches 0.73 main-auxiliary accuracy vs 0.27 for 100M words of Wikipedia (over 50% hierarchical answers needs 5M CHILDES, 100M Simple Wikipedia or C4, 1B Wikipedia), but only for pretrained T5-style encoder-decoders fine-tuned on ambiguous data, where depth matters more than width; Yedetore et al., training small LSTMs and Transformers from scratch on 8.5M words of CHILDES, found linear rather than hierarchical generalization, and differences in pretraining/fine-tuning setup and possibly depth may account for the discrepancy.
- **F01.10-K13** (now single-source: only one opened source, code check).
- **F01.10-K14** (now single-source: only one opened source, code check).
- **F01.10-K18** (now single-source: only one opened source, code check).
- **F01.10-K22** (now single-source: only one opened source, code check).
