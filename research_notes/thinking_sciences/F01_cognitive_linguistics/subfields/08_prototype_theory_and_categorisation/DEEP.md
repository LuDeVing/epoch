# Prototype theory and categorisation: deep document

*Subfield F01.08 (cognitive linguistics). Built from evidence_a-d.jsonl (ids a01-a29, b01-b26, c01-c29, d01-d22), claims.jsonl (K01-K30) and critique.md in this folder. Status marks: [E] established (two or more independent sources), [S] single source, [C] contested. Source marks in section 11: [V] opened this run, [M] snippet or background only. Numbers below are from opened sources unless marked.*

## 1. What it is

Prototype theory says that many human categories are not defined by a checklist of necessary and sufficient features. They are graded. Some members are better examples than others. A robin is a better bird than a penguin. Category membership is decided by similarity to a central example, or by overlap with the other members.

Three ideas carry most of the theory.

1. **Typicality gradient.** Members differ in goodness of example. The gradient predicts speed, ratings, learning order and production order.
2. **Family resemblance.** No attribute needs to be shared by all members. An item is typical if it shares many attributes with many other members, and few with neighbouring categories (Rosch and Mervis 1975).
3. **Basic level.** One level of abstraction (chair, car, dog) is the most useful. It has high within-class similarity and low overlap with rivals. People name, verify and learn at this level first (Rosch et al. 1976).

A fourth strand is the fringe: whether membership itself is graded (Hampton 2007), and whether typicality effects prove a graded concept at all (Armstrong, Gleitman and Gleitman 1983; Lupyan 2013).

Why it matters for our agent. The agent sorts things into classes all the time: problem class (S0 gate), rule candidates (S2), which examples to show, what to store in memory, whether an item belongs to a category in a task. The research gives four practical lessons:

- Typicality can be computed from structure, so it need not be judged by a model.
- Language models know category boundaries better than gradients, and they are too generous at the fringe.
- Fast category calls drift toward the typical case, even for rule-defined categories.
- Prototype (summary) and exemplar (instance) representations each win somewhere; neither is safe alone.

## 2. History and theories in depth

Background items in this section that were not opened this run are marked (background) and are not used in any claim.

**Classical view (background).** Concepts are definitions: necessary and sufficient features. Membership is all or none. Wittgenstein's family resemblance argument (games have no common feature) was the philosophical attack (background).

**Rosch's programme (1973-1976).**
- Rosch and Mervis (1975) tested family resemblance directly [a01-a06, V]. Subjects listed attributes for items. Each attribute was weighted by how many category members had it. The score correlated with rated prototypicality (Spearman): furniture .88, vehicle .92, weapon .94, fruit .85, vegetable .84, clothing .91. A multidimensional scaling check (15 raters) gave .89 to .95 for distance from the centre. Category dominance in free listing also tracked typicality (.67 to .83). The paper also used artificial letter strings with no attribute common to all members. Items with higher family resemblance were learned faster, classified faster and rated more prototypical. A control set with no family structure showed no effect. Overlap with a contrast category lowered typicality and learning speed.
- Rosch et al. (1976) defined cue validity and the basic level [a07-a09, V]. The basic level was verified fastest (true pairs: basic 535 ms, superordinate 591, subordinate 659; read from a partly garbled table). Kindergarten children already sorted at basic level. Biological taxonomies behaved differently: tree, fish, bird already acted like basic level for these subjects.
- Rosch (1973) natural categories and the Heider/Dani colour work are the older roots (background, [M]).

**Formal answers and objections.**
- Zadeh fuzzy sets (1965) offered a logic for graded membership (background).
- Osherson and Smith (1981) raised three objections: robin and penguin are both certainly birds yet differ in typicality; typicality of a conjunction (red apple) is unbounded while membership is capped at 1; fuzzy min/max gives contradictions and tautologies a half truth value. Hampton (2007) answered with a single similarity variable and two transfer functions [a10-a12, b14, b15, V] (see section 4).
- Kamp and Partee (1995) proposed supervaluation. Hampton notes it handles logical form but cannot order items inside the borderline zone (why tomato and avocado are called fruit more often than pumpkin or olive) [a12].

**Competing accounts.**
- *Exemplar theory.* Medin and Schaffer (1978, background) and Nosofsky's generalized context model (1986, 1988) [a18, M]: classify by summed similarity to all stored instances, with attention weights on dimensions. Predicts frequency effects and sensitivity to exceptions.
- *Prototype vs exemplar fits.* Smith and Minda (2000) refit 30 data sets from the Medin-Schaffer 5-4 structure and found the exemplar advantage mostly comes from fitting extra accuracy on training items [b12, V]. Minda and Smith (2002) found a prototype model fit individual learners better in one experiment (N=16) [b13, V]. Nosofsky (2000) replied that many of the data sets cannot discriminate the models and that all-or-none exemplar memory is implausible [b20, d14, abstract only].
- *Theory-based and well-defined challenge.* Armstrong, Gleitman and Gleitman (1983) found graded typicality ratings even for odd number, even number, female, plane figure, and concluded typicality tasks cannot separate concept cores from identification procedures [a16, b18, M]. Larochelle et al. (2000, abstract) found that in well-defined categories dominance and familiarity, not typicality, explained verification time [d15, abstract only]. Lupyan (2013) then showed graded errors in rule-defined categories with 13 experiments [b16, b17, V].

**Cognitive linguistics side (background).** Lakoff (1987) used prototype effects and radial categories to argue that categories are built from idealised cognitive models. This links the theory to metaphor and frame semantics. These items were not opened this run [M].

**Model-based line (2020-2026).** Deep nets with prototype, exemplar or mixture category heads [b21]; prototype priors in semi-supervised learning [b22, d22]; language models tested against Rosch norms [a19, b01]; and LLM studies on membership, learning and memory (section 6).

## 3. Core findings with exact numbers

Status: [E] established, [S] single source, [C] contested. "Source" gives evidence ids.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Family resemblance predicts prototypicality | Spearman .84 to .94 across 6 superordinates (furniture .88, vehicle .92, weapon .94, fruit .85, vegetable .84, clothing .91). 400 students, 20 raters per list | a01, d01, d16 | [E] (K01: Rosch lab numbers re-check; Dry & Storms 2010 extend to 11 categories, abstract only) |
| Prototypes sit near the centre of similarity space | MDS distance vs family resemblance .89 to .95, 5 categories, 15 raters | a02 | [S] |
| Category dominance tracks typicality | .67 to .83 across 5 categories | a03 | [S] |
| Basic level: family resemblance holds, contrast overlap hurts | car .94, truck .84, airplane .88, chair .81, table .88, lamp .69. Prototypicality vs overlap with contrast classes: chairs r=-.67, cars r=-.86 | a04 | [S] |
| Artificial strings: gradient from structure alone | Symmetric set errors 2.8/4.4/5.5, RT 560/617/692 ms, rating 5.0/3.4/2.1 (high/med/low). Control set errors 6.5/6.4/6.7. 30 students, df 2,9 | a05, d01 | [S] tiny cells |
| Basic-level speed | True pairs RT: basic 535, super 591, sub 659 ms; 15 subjects per level | a08 | [E] with children and VLM data (K02) |
| Children sort at basic level first | Nearly all kindergarten and grade-1 children sorted basic sets taxonomically; about half for superordinate | a09 | [S] small samples |
| Biology differs: tree/fish/bird act as basic | t(7)=3.72 and 4.11, p<.01 | a07 | [S]; echoed in VLM data (64 vs 58%, 55 vs 51%) c08 |
| Membership is probabilistic at the fringe | 482 items, 17 categories: P(yes) follows cumulative normal of mean typicality | a10, b14 | [E] (K03) |
| Context or purpose does not remove vagueness | 100 students, 8 categories; correlation with typicality .94 or higher for biological and food. Technical context raised disagreement (21% vs 17% non-modal) | a13, a14 | [S] one lab (K04) |
| Borderline judgments are unstable within person | Retest after 4 weeks; 449 items/18 categories (Shani) or 482/17 (Hampton) | a15 | [E] but second-hand |
| Mushroom conjunction | 60% call mushroom a vegetable; 100% accept "fruit or vegetable" | b14 | [S] |
| Well-defined categories still give graded errors | Lupyan Exp 1: 90.2% correct, 600 ms, odds of error x1.24 per opposite-parity digit; 798 called odd 17.5%. Exp 2A N=193: 0.3% (400, 119), 2.8% (213), 3.5% (798), chi2(2)=80.97 | b16, b24, d06 | [E] (K05) |
| Belief in graded parity predicts errors | Exp 4 N=75: 31% said some odd numbers odder; error rise 9.5% vs 2%, p=.02 | b25 | [S] correlational |
| Typicality in well-defined categories is partly dominance/familiarity | Abstract-level only | d15, a17, a16 | [C] (K06) |
| Prototype vs exemplar fit (5-4 structure) | Additive prototype MAD .091, SSD .224, 83.8% accounted; context model better t(29)=6.48, 4.98 | b12, d06 | [C] (K07) |
| Prototype fit on individuals (N=16) | SSD .14 vs .17, F(1,56)=5.20, p<.05 | b13 | [C] |
| Real rock categories favour exemplars | Exemplar model fits far better (abstract only) | d18 | [C] |
| Prototype and exemplar codes coexist in the brain; location disputed | fMRI: vmPFC and hippocampus (Bowman 2020) vs visual and parietal (Blank & Bayer 2022) | d17, d19 | [C] (K28) |
| Prototype head fits human uncertainty (CIFAR-10H) | Cross-entropy: ResNet .88; prototype .55 to .84; mixture .72 and .45 (AllCNN); exemplar .74 and .57 | b21 | [S] images |
| Prototype prior helps simple clustered boundaries only | MNIST over 99% with prototype VAE; weaker edge on CIFAR-10 | b22 | [S] (K08) |

## 4. Mechanisms and models

Each model is written so it can be coded.

**4.1 Family resemblance score (Rosch and Mervis).**
1. Collect an attribute list per category member (from a model or a lexicon).
2. For each attribute, count how many members have it.
3. Score for item = sum over its attributes of that count.
4. Optional contrast term: subtract the same score computed against neighbour categories (Dry and Storms 2010: both common and distinctive features matter; common weigh more within a category, distinctive more for contrast).
5. Typical members = high within score and low contrast score. Rosch found contrast overlap r=-.67 (chairs) to -.86 (cars) with prototypicality.
Code needs only counting. This belongs in code, not in a model judgment (G5).

**4.2 Prototype classifier.** Prototype = mean vector of members (or per-dimension modal value). Classify by distance to nearest prototype. Multi-prototype variant: one centroid per sense or cluster. Sense-split BERT (multi-prototype) beat single-prototype: mean rho .473 vs .428 for BERT-Avg (b04). Singh et al. found about 25 centres optimal for accuracy on CIFAR-10 (b21). A one-image prototype is unstable: rho ranged -.247 to .469 (mean .094) across single-image choices, vs .242 for averaged images (c06, b06). Average over many members.

**4.3 Exemplar classifier (generalized context model).** Store every labelled instance. Similarity s(x,y) = exp(-c * distance), distance weighted by attention weights per dimension. Probability of category A = sum of similarities to A members divided by sum over all stored members (background, a18 for the idea). Exemplars handle exceptions and frequency; they cost memory and retrieval.

**4.4 Hampton threshold model (graded score to decision).** One latent variable: similarity to prototype, sim.
- Typicality T = t(sim), roughly linear.
- Membership M = m(sim), a cumulative normal with a person-specific threshold. Near 0, then a borderline zone, then near 1.
- Robin and penguin both have M=1 but different T because T keeps rising after the threshold.
Implementation: keep a score, a threshold and a band width. Decide outside the band. Inside the band, return a probability and trigger a check (a10, b14, b15). Keep three separate numbers: membership, typicality, and ideal-ness (a modified or ideal category has unbounded T; b15). Do not push graded labels through min/max logic (a11); write explicit combination rules in code.

**4.5 Mixed memory (exemplar plus schema).** DG-Mem stores solved exemplars and category-level IF-THEN schemas with utility re-weighting (Shapley). Gemini-3-Flash accuracy, MathVista/MMMU/MMMU-Pro: none 86.2/82.4/69.0; schema only 88.4/82.1/73.4; exemplar only 87.6/84.0/73.4; both 91.6/84.7/77.1. Removing the utility re-weighting cost 0.6, 0.7, 2.1 points (d08).

**4.6 Prototype-based demonstration choice.** Auto-CoT: cluster questions (Sentence-BERT plus k-means), take the question nearest each cluster centre as demonstration (c13). GA-ICL: choose demonstrations by closeness to learned class prototypes in latent space (d10).

**4.7 Rule statement then apply.** StrategyBench: state the rule behind the few-shot examples, then apply it. Rule plus chain of thought is more stable across categories than rule alone (d09). This is the generic form of "check the rule, not the look".

**4.8 Ensembling unlike scorers.** Typicality from BERT multi-prototype (.473) and WordNet information content (.467) combine to .547; the two methods' ranks correlate only .424 and the gain correlates -.555 with their similarity (a22, b04, c29). Unlike scorers add more.

## 5. What holds up

**Replications and extensions that held.**
- Family resemblance numbers re-check exactly in the Rosch paper (d01). A second lab (Dry & Storms 2010, 11 categories) finds that both common and distinctive features predict typicality (d16, abstract). No modern direct replication of the letter-string study was found (critique).
- Basic-level preference extends to vision-language models: 60% (Llama 3.2 Vision 11B) and 52% (Molmo 7B-D) basic-level labels over 28,250 outputs each; biological above non-biological (c08).
- Probabilistic membership at the fringe: McCloskey and Glucksberg data reanalysed by Hampton (482 items) and by Shani (449 items) agree on the fringe pattern (a10, a15).
- Graded errors in rule-defined categories: replicated within Lupyan's 13 experiments; were not removed by education (51% vs 91% degree held in US vs India samples with no accuracy difference), by country, or by a correct stated definition (b24).

**Failures, disputes and moderators.**
- Armstrong et al. (1983) typicality in well-defined categories is contested. Larochelle et al. (2000) found dominance and familiarity explain it (d15). Lupyan (2013) finds a robust performance signature but not proof of a graded concept (b16).
- Prototype vs exemplar: unresolved. Smith and Minda 2000 and Minda and Smith 2002 lean prototype; Nosofsky 2000 and 2022 lean exemplar (real rocks); neural localisation conflicts (Bowman 2020 vs Blank and Bayer 2022). Structure of the category and learning stage decide (K07, K28).
- Purpose and context did not reduce vagueness (Hampton, Dubois and Yeh 2006): a null that comes from one lab. Situational context does shift typicality in other work (Roth and Shoben 1983; Barsalou 1987, cited in a13, not opened).
- Typicality and frequency are entangled: dominance and production frequency confound ratings (a03, a17). Word frequency alone gives rho .323 and .296 on Morrow and Duffy norms but only .059 on Rosch norms (b05). Benchmark choice changes conclusions.
- Prototype advantage depends on boundary shape: strong for simple clustered boundaries, weak for complex overlapping ones (b22).

**Moderators in human data.** Category type (biological vs artifact; a07), category size (typicality effects appear in larger well-defined categories only; d15), learning stage (prototype early, exemplar later; d17, c11 text), individual differences (some people use both; d19), belief about gradedness (b25).

**Interventions.**
- Worked: forcing a rule-based procedure ("look only at the last digit") removed the typicality-driven parity error (b25, correlational). Averaging over many images stabilised prototypes (c06). Ensembling unlike scorers raised rho from about .47 to .55 (b04). Mixed exemplar-plus-schema memory raised accuracy by up to 4 points over exemplar-only (d08).
- Did not work: supplying a technical or pragmatic purpose (a13, a14); expert persona prompting for VLMs lowered both basic-level usage (Llama 60% to 54%, Molmo 52% to 49%) and VQA accuracy (Simple-Expert 56.90 vs Advanced-Expert 45.91; c08, c24); scaling alone (see section 6); iterating counterexample rounds past 1 or 2 (d07).

## 6. Language models

How the number depends on how you ask. Five ladders of measurement, from weakest to strongest.

| Measure | Result | Source |
|---|---|---|
| Embedding distance to category name (40+ models, 1,049 items, 34 categories) | BERT-large static rho .378 on Rosch 1973; most decoders under .15 (Llama 3 70B -.002, .099, .080 on the three sets); word2vec .527/.315/.286; GloVe .528/.289/.278. Cluster agreement AMI about .55 at peak layers (BERT-large .60) | c01, c02, d03, b08 |
| Embedding cosine to prototype, 27 categories, 8 LMs | Best MiniLM .429, GloVe-twitter .421; XLNet .094; mean .259 (SD .165). Size and recency do not predict. Vision models mean .0365; best pair AlexNet+MiniLM .4995 | a23, a24, c06, b06 |
| Sentence probability "An X is a Y" (2021 LMs, 565 items) | rho .24 to .41 (p<.001); less extreme than humans. Induction after confound removal .27 to .45 | a19, b01, b02, c04, d02 |
| Probe or ensemble (BERT) | Multi-prototype .473/.451/.386; BERT+WordNet .547/.531/.528 | a22, b04, c05 |
| Direct prompted rating (GPT-3.5, Feb 2023) | Dutch Pearson .58 / Spearman .56 (best earlier .37); English young .64/.63 (earlier .55); old .60/.58. Test-retest .86 Dutch, .84 English (human one-day retest .87). Birds weakest; instruments .92 | c03, d05, c22, c21 |

Take-away: how you ask decides the number (critique). Direct rating is best validated; internal geometry is weakest. No prompted-rating study of GPT-4-class or newer models was found (gap 6 stays open, d21).

**Scale and architecture.** In taxonomic verification rho rose with size; in induction there was almost no size effect (d02, correcting b03). Static word vectors and small encoders beat large decoders on typicality (c02). Peak clustering layers lose typicality (a26, c02). 23 open models: peak rho below .55 for moral categories, not fixed by scale, architecture or alignment (d12, c09).

**Frequency and population effects.** PopulationLM (Monte Carlo dropout populations): typicality correlation significant in nearly all categories; r-squared 10% to 25% in well-represented categories; category-level correlation with training frequency Pearson .98 (without tool and toy) or .70 (with). Single models overestimate cognitive effects (a21).

**Membership at the fringe.** Rane, Lake and Griffiths (2026): 708 questions, 563 humans (at least 20 per question), 20 samples per model per question, Sidak threshold 0.000072. At least one of seven models differed from humans on 312 of 708 questions. Models above humans: GPT-4o 17/22, Claude Sonnet 4.5 69/84, Gemini 2.5 69/69, Qwen3 129/133, Llama4 182/231, Grok 4 18/22. DeepSeek V3.1 10/19, not permissive. Top errors: words as vehicle (rank 1), vegetables as fruit (corn, string beans, peas, eggplant, pumpkin), potato and sweater as weapon (b09, b10, d04). Single prompt style (0 to 10 rating).

**Consistency.** GPT-3 concept structure changes with the elicitation task: Procrustes r2 vs human norms .89 (feature listing), .82 (triplet), .32 (pairwise); humans .96, .84, .72. Triplet vs pairwise for GPT-3 .25. Chain of thought raised triplet agreement to .91 to .97 but not pairwise. 2022 models, two domains (b11).

**Subordinate and exemplar generation.** Italian study: 187 concepts, 365 speakers. Llama-3.1-70B 82% valid exemplars, Mistral-7B 52%. Best typicality detection 73%. Human-model exemplar overlap below 25%. Better at basic than superordinate induction. Accuracy falls as category productivity grows (c07, c23).

**Learning categories in context.**
- Claude-v2 on classic category-learning tasks is exemplar-based after block 2; MSE .18 vs .05 for the meta-learned ERMI; BIC 39816.90 vs 38722.13 (Badham 2017 data) (c11).
- Xiong et al. (2026): in-context binary classification by 8 instruction-tuned models is best fit by a prototype (class-centroid) learner on final-layer features, better than exemplar, 1-NN, Bayesian and Kalman learners; descriptive only (c10).
- Xu et al. (2025, PNAS): concept vectors categorise at 90.64% (24 demos), 90.87% (48) and 92.37% (THINGS original) by prototype vs 87.46% and 88.63% by exemplar; FastText 77.86%; human noise ceiling for odd-one-out 67.67% (c12).
- These conflict only on the surface. Different tasks, models and measures (critique). Safe reading: it depends on task and model.

**Exceptions and generics.** LECAT: strengthening-over-base falls from 81.9% (Pythia-14M) to 51.3% (6.9B) and 49.7% (OLMo-3-32B); weakening-over-erroneous only 10.1% to 24.1%. In 68M TinyStories models, repetition-only data gave strengthening>base .03, exception data .46, curriculum .51, dependent contexts .62. Larger models over-prefer the bare generic (c15, c26).

**Event typicality.** CUES: of 28 LLM configurations only 4 gave significant results on both inference types and used chain of thought on larger models; only GPT-5.4 with CoT passed 80% consistency on both follow-ups (c14).

**Prompts that change level.** Expert prompts lower basic-level naming in VLMs (Llama 60% to 54%, Molmo 52% to 49%) and lower VQA accuracy (c08).

**Prototype-style prompting and memory.**
- Auto-CoT (GPT-3, text-davinci-002), Manual-CoT vs Auto-CoT: MultiArith 91.7/92.0; GSM8K 46.9/47.9; AddSub 81.3/84.8; AQuA 35.8/36.5; CSQA 73.5/74.4; Letter 59.0/59.7; Coin 97.2/99.9. Gains are small. Retrieval by similarity had higher unresolved-error rate (46.9% vs 25.8% random): errors cluster (c13).
- GA-ICL on Phi-14B, HaluEval Dialogue: perplexity 70.3, SA-ICL 72.0, AdaICL 71.4, top-k+Con-E 65.3, GA-ICL 75.9; Summarisation 60.3/59.0/62.1/61.9/65.4. Gains saturate near ten shots; lexical retrieval stays competitive on QA (d10). No random or boundary control.
- EICL: semantically similar examples with different emotion mislead; emotion-similar examples with soft labels beat plain retrieval on most metrics; weaker models gain less (d11).
- Counterexample game: 6,000 cycles over 20 concepts. Validity 69% at position 0, 42-50% at 1-2, 17-30% at 5-9. Opus judge accepts 60% vs 32% for 5 humans on 60 items; 96 of 108 disagreeing pairs were human reject / Opus accept. Definitions grew from 11 to 95 words; accuracy plateaued after 2 iterations; history vs no history 35.0% vs 36.0% (d07).

**Safety link.** Representation-level alignment to human typicality structure (ReSO) cut HarmBench attack success from 26.17% to 14.72% (8B), 22.48% to 13.33% (14B), 19.00% to 13.67% (32B). DPO left RSA fixed (range .003) and raised ASR from 24.5% to 36.6% on Qwen3-8B. The link is not monotone late in training. Training-level only (c09, c27, d13).

## 7. What our agent should take

Schema parts: G guardrail, S state, O operator, memory.

### Add now (established)

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| A1 | Never take a fast "is X a Y" call near the fringe as final. Treat borderline membership as a probability: repeat the call independently, and send low-agreement cases to a code check. Borderline calls are unstable inside one person across time and between people. | G (calibration, extends G3, G4); S4 trigger | [E] K03 | a10, a13, a15, b14 |
| A2 | For rule-defined categories (parity, triangle, "exactly one", set membership), verify by running the rule in code, not by looks. Graded errors survive education, country and a correct stated definition. | S4, S8; G3 | [E] K05 | b16, b17, b24, b25 |
| A3 | Do not read typicality or category fit from model fluency, probability or embedding distance. Compute graded scores in code from explicit features (family resemblance plus contrast) or ask for an explicit rating and check it. | G5 (code selects) | [E] K09, K10 | a19, a23, a25, c01, c06, d12 |
| A4 | Do not assume a bigger model gives better graded category judgments. Check on the model in use. | G7 (pay for itself) | [E] K09, K10 | b01, b03, d02, c02 |
| A5 | State the level of abstraction wanted (basic vs superordinate vs subordinate) in prompts that name classes. An "expert" persona shifts naming toward finer labels and lowered accuracy in VLMs. Do not add persona prompts. | S1, S2; G4 persona warning | [E] K02, K21 | a07, a08, a09, c07, c08, c24 |
| A6 | Do not hard-code one level of description or one representation. The right level is domain-dependent (biological vs artifact). | S2 | [E] K02 | a07, c08 |
| A7 | Keep three numbers apart: membership, typicality, ideal-ness. Combine graded labels by explicit code rules, never by model judgment of "A and not A". | G5; S7 | [S] argument from one paper, accepted as design | a11, b15 |

A7 is marked [S] because it rests on Hampton alone; it is cheap and consistent with G5, so it is listed here as design. It is not [E].

### Test first

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| T1 | Over-acceptance guard: a one-round counterexample step before accepting borderline membership. Cap at 1 to 2 rounds; later rounds invent phantom counterexamples. | G (over-acceptance); S7 | [S] K14, K23 | b09, b10, d04, d07 |
| T2 | Mixed memory: store solved exemplars and a category-level rule summary and use both. | memory | [S] K25 (human side [C] K07, K28) | d08, d17, d18, b12 |
| T3 | Demonstration selection: centroid-near vs random vs boundary examples at equal tokens. | O (example choice); S3 | [S] K18, K26 | c13, d10, d11, c10 |
| T4 | "State the rule, then apply" step for graded rule categories. | S2, S4 | [S] K29 | d09, b25 |
| T5 | Explicit typicality rating prompt for graded ranking inside a class (with repeat sampling, check weak categories such as birds). | O | [S] K11 | c03, d05, c22 |
| T6 | Cross-framing consistency check: same concept in several framings; disagreement triggers a code check. | G | [S] K15 | b11 |
| T7 | Exceptions check: probe known exceptions (penguin flies?) explicitly instead of relying on the generic. | S4 | [S] K19 | c15, c26 |
| T8 | Switch memory mode by stage: exemplars when few examples seen, summary when many. | memory | [C] K28 | d17, c11 |
| T9 | Basic-level naming of the problem class for analogy retrieval. | S0, S2, O7 | [S] none direct | c07, c08 (gap 9 open) |
| T10 | Multi-prototype memory: one summary per sense or sub-cluster, not one per class. | memory | [S] | b04, b21, c06 |
| T11 | Use an unlike second scorer (lexical or code-based) next to a model score for typicality or class ranking. | G4, G5 | [S] K12 | a22, b04, c29 |

## 8. Concrete tests on our bench

All tests: both arms at equal total tokens (setup, retries and judge calls counted, G7). Report plain pass rate with confidence interval. Log flips right-to-wrong and wrong-to-right (section 6 of SCHEMA).

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| B1 Over-acceptance | Mismatched membership questions on Rosch and Mervis categories (words as vehicle, corn as fruit, potato as weapon), with human labels from Rane et al. style probes; 100+ items | (a) plain answer; (b) answer plus one counterexample round; (c) answer plus 3 rounds. Same tokens by padding plain with independent resamples and majority vote | Over-acceptance rate (model yes where humans no); correct-rejection rate; false rejections of true members | (b) lowers over-acceptance; (c) no better or worse than (b) (phantom counterexamples). Effect size unknown; Opus judge accepts about 2x humans, so use human labels, not a model judge |
| B2 Rule check for graded rule categories | Parity of numbers with opposite-parity digits (798, 4,563,128), triangles (atypical shapes), "grandmother" style open-contest inference; 200 items | (a) plain; (b) forced "state the rule then apply by steps"; (c) code check (modulus) | Error rate on atypical instances vs typical | Plain error is higher for 798-like numbers (people: 3.5% vs 0.3%); code check reaches zero. LLM size unknown; (b) between. Likely to be small for current models; confirm with run |
| B3 Few-shot selection | Classification or reasoning tasks with labelled pool (e.g. the bench's existing item sets); 3 to 8 shots | (a) random demos; (b) centroid-near demos; (c) boundary demos; (d) top-k similar to the query | Accuracy at equal prompt tokens | Extends Auto-CoT. Expect (b) at least equal to (a); (d) may be worse on error clustering (46.9% vs 25.8% in Auto-CoT). Gains probably within a few points |
| B4 Memory form | A stream of solved problems of mixed classes, held-out later items | (a) exemplars only; (b) rule summary only; (c) both; (d) no memory. Token-matched memory size | Held-out accuracy, tokens | (c) beats (a) and (b) by 1 to 4 points (DG-Mem); (b) alone may go below (d) |
| B5 Typicality prompt vs norms | Rosch 1975 norms (10 categories, 565 items), plus 2 newer sets (Castro 2021 norms) and birds | (a) direct 1-7 rating, one sample; (b) mean of 5 samples; (c) rating plus code family-resemblance score ensemble | Spearman rho with human norms, per category, birds separate | (a) about .55 to .65; (b) higher stability; (c) higher than (a) if scorers unlike |
| B6 Framing consistency | 30 concepts, 3 elicitation framings (list features, odd-one-out, pairwise similarity) | single framing vs consistency-checked | Procrustes or rank agreement across framings | Frontier models likely better than GPT-3 (.32 pairwise vs human .72); unknown |
| B7 Exceptions | 100 generic-with-exception items (penguin flies, whales are fish, tomato as vegetable); half with explicit exception check | with vs without exception-check step | Accuracy on exceptions; accuracy on non-exception controls | Check helps exceptions; may hurt controls (false doubt, G1); measure both |
| B8 Level naming | Problem-class naming for analogy retrieval: name at basic, superordinate and subordinate level | three naming levels | Retrieval hit rate of the right helper problem at equal tokens | Basic level best; unknown size |

## 9. What does not transfer, and why

- **Reaction-time and speed findings** (basic-level 535 vs 591 vs 659 ms; typicality verification times) describe human processing efficiency. An LLM has no such cost structure. Only the content effects (which items are called members) carry over.
- **Human neural localisation** (vmPFC, hippocampus, parietal) is disputed (d17 vs d19) and the agent has no such structure. It cannot guide a scaffold.
- **Embedding-geometry typicality results** (c01, a23, d12) measure model internals. A scaffold around a closed API model never sees them. They only justify not using embedding distance as a typicality signal.
- **Training-level interventions** (ReSO, DPO, multi-centre heads, prototype VAEs) change weights. The agent changes none. They matter only as evidence that category geometry links to robustness, which argues for testing reframed inputs, not for any prompt.
- **Vision typicality** (mean rho .0365; CIFAR-10H heads) concerns images; our agent in text mode will miss the perceptual part of typicality (a24).
- **Letter-string and dot-pattern categories** are tiny artificial structures with cell sizes of 10 or 15 (a05, b13). They show a mechanism but not that natural-language problem classes follow it.
- **1970s US student norms** (Rosch 1973, 1975; McCloskey and Glucksberg 1978) are dated, English, and small in category count. Newer norms give different conclusions (b05).
- **Pre-2024 LLM numbers** (2021 LMs, GPT-3, GPT-3.5, Claude-v2) may not hold for current frontier models; most studies here did not test them.
- **Purpose-context null** (a13, a14) was found with university students and text scenarios; LLM prompt context may behave differently and has not been tested.
- **Cognitive-linguistic claims about metaphor and radial categories** (Lakoff) were not opened; nothing here supports a scaffold step based on them.

## 10. Open questions

1. Does centroid-near demo selection beat random or boundary demos at equal tokens on a current model (K26, gap 1)? Only related evidence: GA-ICL, EICL, Auto-CoT.
2. Does a rule-check step reduce graded errors on parity and triangle items for current LLM agents (gap 2)? StrategyBench is adjacent only.
3. Does a counterexample step reduce Rane-style over-acceptance at equal tokens, and at what round count (gap 3; K23)? Counterexample game tests definition repair, not membership.
4. How consistent are frontier models across elicitation framings (gap 4)? Only GPT-3 data.
5. Is there a modern direct replication of Rosch 1975 and of Hampton's context null (gap 5)? None found.
6. What prompted typicality rho do GPT-4-class and newer models reach, and which categories fail (gap 6)? Only GPT-3.5 data.
7. Does the prototype-vs-exemplar split in LLM in-context learning depend on model, size or task, and can a scaffold choose (gap 7)? Conflict between c10/c12 and c11 is unresolved.
8. What do the originals show (Armstrong 1983, Larochelle 2000, Nosofsky 2000, full text) (gap 8)? Abstracts only.
9. Does basic-level naming of problems improve analogy retrieval in agent memory (gap 9)? Nothing found.
10. Does typicality-weighted retrieval help agent memory (gap 10)? DG-Mem tests exemplar plus schema, not typicality.
11. Is the bird weakness in prompted typicality a visual-familiarity gap? It is an inference only (c22).
12. Search note: the arXiv export API, Semantic Scholar and OpenAlex returned HTTP 429 and WebSearch was exhausted during gap search (d21). Absence of studies is weak evidence of absence.

## 11. Sources

[V] opened this run; [M] snippet, abstract only, or background only.

**Founding studies**
- [V] Rosch and Mervis (1975) Family resemblances. http://matt.colorado.edu/teaching/categories/rm75.pdf (a01-a06, d01)
- [V] Rosch, Mervis, Gray, Johnson and Boyes-Braem (1976) Basic objects in natural categories. https://www.cns.nyu.edu/~msl/courses/2223/Readings/Rosch-CogPsych1976.pdf (a07-a09)
- [V] Hampton (2007) Typicality, graded membership and vagueness. https://openaccess.city.ac.uk/id/eprint/994/1/Hampton%20CogSci07.pdf and https://www.staff.city.ac.uk/hampton/PDF%20files/Vagueness%20cogsci07.pdf (a10-a12, b14, b15)
- [V] Hampton, Dubois and Yeh (2006) Effects of classification context. https://www.staff.city.ac.uk/hampton/PDF%20files/Hampton%20Dubois%20Yeh%20M&C%202006.pdf (a13, a14)
- [M] McCloskey and Glucksberg (1978) Natural categories (via a15; secondary descriptions)
- [M] Armstrong, Gleitman and Gleitman (1983) What some concepts might not be. https://www.sciencedirect.com/science/article/abs/pii/0010027783900124 (a16, b18; PDF returned 403)
- [M] Larochelle, Richard and Soulieres (2000) What some effects might not be. https://pubmed.ncbi.nlm.nih.gov/11131822/ (d15, a17, b19; abstract)
- [M] Nosofsky (1986, 1988) generalized context model. https://www.semanticscholar.org/paper/Similarity,-frequency,-and-category-Nosofsky/822f31d8bcb3f331ebefcd74cec6a97ad9ed7ec5 (a18)
- [V] Smith and Minda (2000) Thirty categorization results. http://languagelog.ldc.upenn.edu/myl/papers/SmithMinda2000.pdf (b12, d06)
- [V] Minda and Smith (2002). https://mindalab.com/wp-content/uploads/2019/02/minda-and-smith-2002-comparing-prototype-based-and-exemplar-based-accounts-of-category-learning-and-attentional-allocation.pdf (b13)
- [M] Nosofsky (2000) Exemplar representation without generalization? https://pubmed.ncbi.nlm.nih.gov/11185793/ (b20, d14; abstract)
- [V] Lupyan (2013) The difficulties of executing simple algorithms. http://sapir.psych.wisc.edu/papers/lupyan_2013.pdf (b16, b17, b24, b25, d06)
- [M] Dry and Storms (2010) Features of graded category structure. https://pubmed.ncbi.nlm.nih.gov/20053389/ (d16; abstract)
- [M] Bowman, Iwashita and Zeithamova (2020). https://pubmed.ncbi.nlm.nih.gov/33241999/ (d17; abstract)
- [M] Nosofsky, Meagher and Kumar (2022). https://pubmed.ncbi.nlm.nih.gov/35617221/ (d18; abstract)
- [M] Blank and Bayer (2022). https://pubmed.ncbi.nlm.nih.gov/36050393/ (d19; abstract)
- [M] Background only, not opened: Wittgenstein; Rosch 1973; Zadeh 1965; Osherson and Smith 1981; Kamp and Partee 1995; Medin and Schaffer 1978; Roth and Shoben 1983; Barsalou 1987; Lakoff 1987

**Model and LLM studies**
- [V] Misra, Ettinger and Rayz (2021). https://arxiv.org/abs/2105.02987 (a19, a20, b01-b03, c04, c28, d02)
- [V] Roberts, Moore, Wilenzick and Fisher (2023) PopulationLM. https://arxiv.org/abs/2308.08032 (a21)
- [V] Renner, Denis, Gilleron and Brunelliere (2023). https://arxiv.org/abs/2302.06942 (a22, b04, b05, c05, c29)
- [V] Vemuri, Shah and Varma (2024) / Castro et al. How well do deep learning models capture human concepts? https://arxiv.org/abs/2405.16128 (a23, a24, b06, b07, c06)
- [V] Shani et al. (2026, ICLR) From tokens to thoughts. https://arxiv.org/abs/2505.17117 (a25, a26, b08, c01, c02, d03)
- [V] Pino, Nascimento and Campos (2021). https://arxiv.org/abs/2107.03279 (a27, b23)
- [M] Heyman and Heyman (2019) (a28; second hand via Vemuri)
- [V] Heyman and Heyman (2024) ChatGPT typicality norming. https://pmc.ncbi.nlm.nih.gov/articles/PMC11289022/ (c03, c22, d05)
- [V] Rane, Lake and Griffiths (2026) Implausible category members. https://arxiv.org/pdf/2605.21683 (b09, b10, b26, d04)
- [V] Suresh et al. (2023) Conceptual structure coheres in humans but not LLMs. https://arxiv.org/pdf/2304.02754 (b11)
- [V] Singh, Peterson, Battleday and Griffiths (2020). https://arxiv.org/pdf/2007.08723 (b21)
- [V] Zhang, Nelson and Griffiths (2024). https://arxiv.org/pdf/2406.02268 (b22, d22)
- [V] Pedrotti et al. (2025) Subordinate categories in Italian. https://arxiv.org/abs/2505.21301 (c07, c23)
- [V] Sawyer, Roberts and Moore (2025) Basic categories in VLMs. https://arxiv.org/abs/2503.12530 (c08, c24)
- [V] Li, Teng, Wang and Hu (2026) Representational alignment. https://arxiv.org/abs/2609.04022 (c09, c27, d13)
- [V] Xiong et al. (2026) Reorganized geometry in ICL. https://arxiv.org/abs/2605.28854 (c10, c25)
- [V] Jagadish et al. (2024) Ecological priors from LLMs. https://arxiv.org/abs/2402.01821 (c11)
- [V] Xu et al. (2025, PNAS) Emergent human-like concepts. https://arxiv.org/abs/2501.12547 (c12)
- [V] Zhang et al. (2023) Auto-CoT. https://arxiv.org/abs/2210.03493 (c13)
- [V] Chi et al. (2026) CUES. https://arxiv.org/abs/2610.33239 (c14)
- [V] Mun, Sap and Elazar (2026) LECAT. https://arxiv.org/abs/2611.18419 (c15, c26)
- [M] Mirchandani et al. (2023) General pattern machines (c16); Heyman and Heyman 2019 (c17); Bhatia and Richie 2022 (c18); Upadhyay et al. 2022 (c19); Chronis and Erk 2020 (c20): all second hand, search placeholder URLs
- [V] Drucker and Mahowald (2026) The counterexample game. https://arxiv.org/pdf/2605.03936 (d07)
- [V] Wang et al. (2026) DG-Mem. https://arxiv.org/pdf/2608.23268 (d08)
- [V] Tan et al. (2026) StrategyBench. https://arxiv.org/pdf/2608.23475 (d09)
- [V] Vamshi, Bhatnagar and Yang (2026) GA-ICL. https://arxiv.org/pdf/2601.06196 (d10)
- [V] Ren et al. (2025) EICL. https://arxiv.org/pdf/2510.06600 (d11)
- [V] Li, Teng and Wang (2026) Moral indifference. https://arxiv.org/pdf/2603.15615 (d12)
- [V] Conde et al. (2025) Psycholinguistic word features. https://arxiv.org/pdf/2506.22439 (d20)
- [M] Search log for gaps (d21). https://arxiv.org/search/

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 5 established claims: 4 confirmed as written, 1 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **F01.08-K09** (now single-source: the sources are not independent). Numbers and wording match Misra et al. 2021 (rho 0.24-0.41 in Exp 1; scaling helps taxonomic verification but not induction), but all eight listed evidence lines are the same single paper.
- **F01.08-K03** (now single-source: only one opened source, code check).
- **F01.08-K05** (now single-source: only one opened source, code check).
