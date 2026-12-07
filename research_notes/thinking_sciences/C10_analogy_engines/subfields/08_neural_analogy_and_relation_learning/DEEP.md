# Neural analogy and relation learning: deep document

Scope: LISA (Hummel and Holyoak), DORA (Doumas et al. 2008), learning relations from examples, relational-bottleneck networks, and every LLM study found that tests relational analogy. Why it matters for our agent: background mostly. A few cheap scaffold tests come out of it (section 8).
Ids a01-d19 are evidence lines (evidence_a-d.jsonl); K01-K20 are claims (claims.jsonl). Status: [E] established, [S] single-source, [C] contested.

Honesty note. Hummel and Holyoak 1997 was opened (d14, d15). Doumas et al. 2008 was read only through a lecture-hosted copy and the 2007 conference version (c18, c19, d16). Hummel and Holyoak 2003 was not opened. All claims about LISA's working-memory limit come from the model authors' own simulations.

## 1. What it is

This subfield asks how a network, neural or simulated, can represent and learn relations such as "bigger than" or "chases", and then use them to see that two different situations share a structure (analogy).

Two lines of work meet here.

1. Symbolic-connectionist cognitive models. LISA (1997, 2003) maps analogies using roles bound to fillers by timing of firing. DORA (2008, 2022) learns the relational predicates from unlabelled examples, by comparing two things and keeping what they share.
2. Modern neural work. Networks trained to solve analogies (Hill et al. 2019), networks with a relational bottleneck (ESBN, CoRelNet, Abstractor), a Bayesian relation learner on word embeddings (BART), and the 2022-2026 question of whether large language models do real relational analogy or surface matching.

Core problem in both: relations must be separated from the objects that fill them, so a rule learned on some objects applies to new ones. Humans do this from a few examples. Standard neural nets do it badly outside their training range.

For our agent this is mostly background. We build a scaffold around a fixed model, not a trained network. What transfers: (a) behavioural facts about how LLMs fail on relation tasks, and (b) one human finding, compare-and-map, that we can test as a prompt step.

## 2. History and theories in depth

**Before 1997.** Gentner's structure-mapping engine (SME) maps relational structure symbolically. ACME (Holyoak and Thagard) mapped by constraint satisfaction. Both were symbol systems with no account of working-memory limits or of how relations are learned. See the other C10 documents.

**LISA, Hummel and Holyoak 1997 (a01, a26, d14, d15; opened d14, d15).**
- Representation is distributed over semantic units. Roles and fillers are bound by synchrony of firing, so one role unit can be bound to different fillers at different times.
- Hierarchy: semantic units, PO units (predicates and objects), RB units (role-filler bindings), P units (propositions).
- One analog is the driver (focus of attention); the other is the recipient (active memory). Propositions fire one at a time. Mapping connections are learned by Hebbian updating while the driver runs through its propositions.
- Working memory is limited by how many phases fit in an oscillation. The authors estimate four to six phases from neural recordings (Gray and Singer 1989). Simulations hold one proposition (one to three arguments) in the phase set at a time. The basic boys/dogs analogy fails under a realistic phase set.
- Scaling claim (d15): mapping memory grows with the square root of what ACME needs; SP units grow linearly with analog size; cross-analog links grow with the product of source and target propositions. On convergence analogs LISA gave the same correspondences as ACME.
- Limits of the paper: small qualitative simulations, no scaling curve, no human data fit to the capacity limit.

**LISA 2003 (a02).** Adds self-supervised schema induction. If a driver item has no recipient match, new units are recruited in the recipient and the missing part is inferred. This is analogical inference. Not opened; described via a07.

**LISA's later uses (a08, a21, a22; not opened).** Inhibition is the key parameter. Lower inhibition gives worse relational mapping and more featural errors. This was used to simulate frontal-lobe patients (Morrison 2004), older adults (Viskontas 2004) and children aged 3 to 14 (Morrison 2011). Young children succeed on simple mappings and fail when distractors or several relations are added; by 14 they succeed on all types. Capacity from secondary sources: 4 to 6 role bindings, or 2-3 propositions (Lu et al. 2012; c20); about three relations at once (Gentner and Forbus; c22, snippet).

**DORA, Doumas, Hummel and Sandhofer 2008 (a03, c18, c19, d16).**
- Starts from flat feature vectors of objects with no relational structure.
- Comparison: two objects are compared, the shared features are kept, and a new unit is recruited for them. That unit is a single-place predicate (for example "big").
- Mapping two role-filler sets then links single-place predicates into a multi-place relation. A multiplace relation is a linked set of single-place predicates.
- Fits infant and child data (Gentner and Namy 1999; Kotovsky and Gentner 1996: 4- and 6-year-olds improve with easy-to-hard ordered training without feedback). Predicts learning goes from predicate to relation, with a working-memory limit of about 2-2.5 role bindings early on.
- Open problems the authors list (c19): other relation types such as "chases", and how working memory changes in development. Not shown.
- 2007 conference version (d16) fits Smith, Rattermann and Sera (1988). 5-year-old children 67.3/61.4/53.5 (consistent/neutral/inconsistent); DORA age 4 75.1/73.8/57.5, age 5 87.6/86.5/81.5. Table partly garbled. Model "age" is the amount of value-dependent knowledge.

**DORA 2018, individual differences (a06, a07, a23).** One parameter, top-down lateral inhibition (0.4, 0.6, 0.8; SD 0.1; 100 runs per group), reproduces three child learning paths. Children: 71 usable of 80, aged 6-7, 8 sessions of 20 geometric analogies. Solution types (analogical / incomplete / associative, %): non-analogical children 21/21/58 vs model 25/17/58; transitional 56/28/16 vs 57/26/17; analogical 78/18/3 vs 77/17/6. The authors name their limits: random unstructured training, five transformation types, no data on how children used feedback, group parameters set by hand, high-knowledge group started with 300 prior trials.

**DORA 2022, the full theory (a18, b14-b16, d17).** Learns relations from pixel images of shapes and from game play, then transfers by analogy. DORA with tabular Q-learning learned Breakout (250 random games for unsupervised relation learning), then played Pong from first exposure using learned relations such as "moreX" and "moreY". DQNs and supervised nets matched humans on Breakout but did not transfer. Simulation 5, 100 runs per test: success in every run on cross-mapping, mapping similar predicates, mapping with no feature overlap, violating the n-ary restriction, and transitive generalisation to novel objects. Generalisation fails without the structured format (b15). All results are by the model authors.

**Human test of DORA, Doumas and Hummel 2013 (a04, a05; opened).** See section 3. One lab, small N, no independent replication found (d18, K20).

**Neural-net line.**
- Hill et al. 2019 (a14): nets learn cross-domain analogies only when trained with contrasting wrong answers that fit another relation (LABC). Training data matter more than architecture.
- Webb et al. 2020 (c12): context normalisation emphasises relations between objects and improves extrapolation.
- ESBN, Webb, Sinha and Cohen 2021 (a15, b17, c11): an LSTM with an external key-value memory kept apart from the input; it binds abstract variables to inputs (indirection).
- Relational bottleneck review, Webb et al. 2024 (a16, a25, b18, c13): ESBN, CoRelNet, Abstractor, PrediNet let downstream layers see only relations between inputs. The review links this to binding by synchrony (LISA), tensor products and episodic memory (hippocampus).
- Lu, Wu and Holyoak 2019 (a17): BART learns relations from 20 positive pairs on top of word embeddings.
- visiPAM, Webb et al. 2022 (a19): learned image part features plus a similarity-based mapping rule, zero-shot.

**LLM line (2023-2026).** Webb et al. 2023 claimed emergent analogy in GPT-3. Hodel and West 2023 and Lewis and Mitchell 2024 showed it fails on counterfactual variants. Webb et al. 2024/2025 replied that code execution restores human level. 2025-2026 studies test newer and reasoning models (section 6).

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Comparing and mapping two exemplars lets people discover a new relation (Exp 1) | Post-mapping accuracy Map 77% vs NoMap 48%, N=20 (10 per group), t(18)=3.84, p<.01. Transfer .83 vs .42, t(18)=4.16. 7 of 10 Map people mapped correctly; no NoMap person stated the rule. All and only correct mappers stated the rule | Doumas and Hummel 2013 (a04) | [S] one lab, no replication (K02, K20) |
| Mapping alone is not enough; naming differences first also needed (Exp 2) | N=64, 16 per cell. Post-mapping: mapped 68% vs not 55%, F(1,60)=11.6; difference-identification 67% vs 56%, F(1,60)=8.98. Transfer: map/no-map F=35.8, interaction F=7.72. Only DI plus Map above chance. Rule stated by 0 of 32 NoMap, 3 of 16 no-DI/Map, 14 of 16 DI/Map | Doumas and Hummel 2013 (a05) | [S] |
| DORA child learning paths from one inhibition parameter | Model within 1-4 points of children in all three groups (analogical 77/17/6 vs 78/18/3); 71 children aged 6-7; parameters set by hand | Doumas, Morrison, Richland 2018 (a06, a23) | [S] model authors' fit |
| LISA phase set | Four to six phases; one proposition (1-3 arguments) at a time; no human fit | Hummel and Holyoak 1997 (d14) | [S] |
| DORA transfers Breakout to Pong | 250 random Breakout games for relation learning; DQN and supervised nets near zero on Pong; humans and DORA transferred | Doumas et al. 2022 (a18, b14) | [S] same lab |
| GPT-3 beats students on new digit matrices | Generative OR 1.88, p=.005, CI [1.21, 2.91]; multiple choice OR 6.27, p=2.3e-8; N=40 humans; profile r(30)=.39; best human got every problem | Webb et al. 2023 (a09, b01, c01) | [C] fails on counterfactuals (K03) |
| GPT-3 beats students on letter strings | N=57; zero-generalisation OR 1.76, p=.0007, CI [1.27, 2.46]; both groups worse as generalisations added | Webb et al. 2023 (c02) | [C] |
| GPT-3 matches humans on verbal analogies | UCLA VAT N=57; Sternberg and Nigro N=20; semantic-distance effect OR 3.24, p=.0165; Jones et al. set (N=241 humans) GPT-3 slightly below | Webb et al. 2023 (a10, c03) | [C] |
| Students beat GPT-3 on story analogies | N=54, OR 0.37, p=.0003; 15 of 54 chose the analogous story every trial; GPT-3 above chance near (p=.0039), not far (p=.065) | Webb et al. 2023 (b02, c03) | [C] (K07) |
| GPT-4 improved on far story analogies | 72 problems via chat interface; near-perfect near; far p=.0039 | Webb et al. 2023 (a11, c24) | [C] preliminary |
| Counterfactual letter strings: humans flat, GPT falls | Lewis and Mitchell: humans .753 (N=136), GPT-3 .488, GPT-3.5 .350, GPT-4 .452 (order inferred from a shifted table). Hodel and West: N=121 humans flat; GPT-3 generative accuracy under 0.1 on four of six types on a synthetic alphabet | Lewis and Mitchell 2024 (a12, b05, c05); Hodel and West 2023 (b04, c04) | [E] 3 sources (K04) |
| Newer chat models no better than GPT-3 on originals | GPT-3.5 and GPT-4 slightly below GPT-3 on original problems in the replication | Lewis and Mitchell (b08, b06) | [E] (K06) |
| Digit matrices: moving the blank hurts GPT, symbol swap does not | Digits / alt-blank / symbols: humans .715/.771/.704; GPT-3.5 .813/.480/.790; GPT-4 .810/.477/.792 (labels shifted in PDF). Human N=1,550 digit items; 1,000 per variant | Lewis and Mitchell 2025 (b06) | [S] |
| Code execution closes the gap | N=99 (interval 1) and 97 (interval 2) humans. Humans vs GPT-4: P=8.9e-13. Humans vs GPT-4 + code: P=0.496. 46% of GPT-4 errors used a valid alternative rule vs 39% for humans | Webb et al. 2024/2025 (c06) | [S] (K05) |
| LLMs lose accuracy on symbol alphabets; adults and children do not | Adults (N=62) .88/.91/.89 (Latin/Greek/Symbol); children (N=41) .62/.66/.67; GPT-4o .85/.63/.48; Claude-3.5 .68/.62/.46; Llama-3.1 405B .79/.74/.27; Gemma-2 27B .60/.39/.14. 5 items per alphabet, ~54 runs per model | Stevenson et al. 2024 (b09, c07) | [S] (K08) |
| LLM error types differ | Wrong-rule errors 31.0% (GPT-3), 32.7% (GPT-4), 14.7% humans; completely wrong 7.7%, 2.7%, 12.5% | Lewis and Mitchell (a24) | [E] (K09) |
| Distractor sensitivity | Random-distractor and permuted-pair changes cost humans about 0.15, Claude 3 about 0.5, GPT-4 0.4-0.6 (all p<.001). Only-RHS: humans drop ~0.5; GPT-4 drops 0.8, Claude 3 0.5, Llama-405B 0.4 | Musker et al. 2025 (b11, b26, c08) | [E] with a24 (K09) |
| Answer-order bias in story analogies | GPT-4 89% (16/18) when story A correct vs 61% (11/18) when B correct; paraphrasing the target: GPT-4 86% to 72%, humans 78% to 70% | Lewis and Mitchell 2025 (b07, d13) | [C] (K07) |
| Balanced-order story analogies, newer models | 18 Gentner items x 100 runs. Humans .847; GPT-3 .75. Conventional prompt: gpt-4o-mini .70, gpt-4o .82, Llama-3.1-8B .65, Llama-3.1-70B .85. With self-written hints: .74, .89, .75, up to ~.92 for the largest | 2025 story-analogy study (d12) | [S] (cell pairing inferred) |
| ConceptARC 2023 baseline | Humans above 90% on 11 of 16 concepts, above 80% on all 16; GPT-4 below 30% on 15 of 16; Kaggle first place 21% of hidden ARC tasks; 480 test inputs, three tries | Moskvichev et al. 2023 (b13, c14) | out of date |
| ConceptARC 2026 | Text, pass@1: o3 medium 77.1%, low 68.3%, medium+tools 75.6%, low+tools 67.9%; Claude Sonnet 4 60.2% (55.0% with tools); Gemini 2.5 Pro 66.0% (60.4% with tools); humans 73.0% (480 tasks). Visual input far lower (o3 6.7%/5.6% without tools) | Beger et al. 2026 (d03) | [S] (K10, contested vs 2023) |
| Right answer, wrong rule | About 27% of o3 and Gemini correct-output rules unintended (Claude ~19%) vs ~7% for humans. In vision o3 stated the intended rule on 40.0% but got the grid on 29.2%; Claude 14.4 vs 6.9; Gemini 23.5 vs 5.8 | Beger et al. 2026 (d04) | [S] (K18) |
| Reasoning-era letter strings | Scrambled alphabet, 1,200 problems per configuration. Interval 1: GPT-5.4 high 99.17%, Kimi-K3 90.50%, DeepSeek-V4-Pro 80.67%, Qwen3.8-27B 64.33%, GLM-5.3 58.67%. Interval 2: 97.33%, 85.33%, 76.00%, 62.67%, 29.50%. GPT-5.4 low effort 89.33% at 9.1 s vs high 99.17% at 11.4 s. No token counts | Long, Xu, Parhi 2026 (d01, d02) | [S] (K16) |
| Symbol renaming hurts | GPT-5.2 ARC-AGI-1 pass 1: digits 77.2% vs symbols 63.2%; pass 2 80.8% vs 67.1%. ARC-AGI-2 pass 1 22.5% vs 16.81%; pass 2 23.47% vs 13.47%. Older: symbol names hurt ChatGPT and GPT-4 deduction and induction | Beger et al. 2026 App. R (d05); Tang et al. 2023 (d06) | [S] (K17) |
| Prompt encoding of Raven items | GPT-3 175B on Center: ordinal numbers 77.2% vs quasi-image 28.2% vs random naming 51.8% (chance 12.5%). Decomposition +2.8% for 175B; OPT 1.3B 47.2% to 72.0%; OPT 125M 22.2% to 45.6%; 87.8% 2x2Grid, 93.2% 3x3Grid | Hu et al. 2023 (b12, b25, c09) | [S] (K11) |
| Analogical prompting | About +4% average over baselines on GSM8K, MATH, Codeforces, BIG-Bench; best K=3-5 exemplars (GSM8K ~77-78%) | Yasunaga et al. 2024 (c10) | [C] (K12) |
| Critical test of analogical prompting | GPT-3.5 GSM8K/MATH: relevant 71.5/33.3; none 75.5/36.1; random-same 75.1/36.3; random-diff 76.3/34.1; random-bio 75.3/34.6. Example accuracy (relevant 0.54 and 0.41 vs random-same 0.30) drives results. Relevant won on BBH | Qin et al. 2024/2025 (d09, d10) | [S] |
| Two-stage analogical prompting on puzzles | modeLing: best baseline Llama-3.1-405B CoT 65.81%; GPT-4o 59.19%. Self-generated: GPT-4o 66.91% (+7.2), Llama-405B 67.65% (+1.8). Aya-23-35B exemplars: Llama-405B 71.32%, GPT-4o 65.44% | Inductive linguistic reasoning 2024 (d11) | [S] |
| Reasoning models on I-RAVEN-X | Arithmetic accuracy 80.5% to 63.0% (reasoning) vs 59.3% to 4.4% (LLMs) at larger ranges; 4.5k to 19k thinking tokens per item. With confounders plus smoothed distributions: o3-mini 17.0%, R1 22.8% vs chance 12.5% | Camposampiero et al. 2025 (d07, d08) | [S] (K19) |
| Relational-bottleneck nets | ESBN ~95%+ on four tasks with 98 of 100 objects withheld (same/different: ESBN+TCN 100.0, Transformer+TCN 72.3+-5.2, Transformer 56.1, LSTM 56.5, NTM 52.5); as few as 4 examples vs children under 20 vs thousands for standard nets | Webb et al. 2021, 2024 (b17, b18, c11, c13) | [E] 3 sources (K13); training, not prompting |
| LABC contrast training | Novel-domain transfer 83% vs 58%; novel target domain ~80% vs ~60%; extrapolation 93% vs 45%; source-blind shortcut model 97% normal vs 32% LABC; WReN .95 vs .72 | Hill et al. 2019 (a14) | [E] with c12, a15 |
| Context normalisation | Test error 42% lower than next best; 32% lower than Hill et al.; batch norm 70% higher; ~19,040 problems per region | Webb et al. 2020/2023 (c12) | [S] |
| BART relation learner | 79 relations, 10 types; Spearman .81 (range .65-.91) vs word2vec .34 (best earlier .41); UCLA VAT .84, equal to the human group (.84); 94% of test pairs new; ablations cut accuracy ~20% | Lu, Wu, Holyoak 2019 (a17) | [S] |
| visiPAM | 30% less error than a model trained on 37,330 problems, zero-shot animal part matching | Webb et al. 2022 (a19) | [S] |
| Mechanism in LLMs | Patching a correct first pair changes behaviour in up to 38.4% of wrong cases; patching at the linking token fixes up to 38.1% more; gains Llama-2-13B +49.8%, Gemma-7B +61.9%, Qwen2.5-14B +55.3% | Lee et al. 2025 (c15) | [S] preprint (K15) |

## 4. Mechanisms and models

Written so an engineer could build each one.

### 4.1 LISA binding by asynchrony
- Units: semantic features; PO units (one per predicate role or object); RB units (one per role-filler binding); P units (one per proposition).
- The driver analog fires one proposition at a time. The active RB units fire in sequence. When an RB unit fires, its role PO unit and its filler PO unit fire in the same time slice, so role and filler are bound by timing. Next slice, the next RB unit.
- Each PO unit passes activation to semantic units. The recipient analog thus receives an activation pattern over semantics, slice by slice, in binding order.
- Recipient units that share semantics become active. Mapping weights between driver and recipient units grow by a Hebbian rule: both units active in the same slice raises the weight.
- Capacity: only 4 to 6 slices fit before the cycle repeats. That is the working-memory limit. Inhibition between units keeps slices apart. Lower inhibition blurs bindings and raises surface-feature errors (the basis of the frontal-patient and child simulations).
- Retrieval: the same process, with the driver activating stored analogs.
- Inference (2003): where the driver has a unit the recipient lacks, recruit a new unit in the recipient and link it.
- Engineering reading: a bounded buffer of role-filler pairs processed serially, with mapping weights accumulating across passes. In text, a scaffold can mimic this by listing role-filler pairs and mapping one proposition at a time.

### 4.2 DORA predicate discovery (comparison and mapping)
1. Objects start as flat feature vectors (semantic units only).
2. Compare two objects: units active for both get extra activation, units active for one are suppressed. The overlap is the shared feature set.
3. Recruit a new PO unit connected to the shared features (a predicate such as "big"). Link it to the objects it applies to.
4. Refine over many comparisons: each new comparison keeps what survives across more items.
5. Build multi-place relations by mapping two role-filler sets onto each other. Predicates that co-occur across the mapped pair are linked into one relation. Binding is then by asynchrony as in LISA.
6. Simulation sizes (a07): 100 objects over a pool of 1000 semantic units, 2 to 6 items compared per trial, 800 to 1000 learning trials.
- Human version (Doumas and Hummel 2013): present two exemplars, have the person name how the parts differ, then map parts across the two. Relation discovery follows.
- Prompt reading: "List what differs between A and B. Pair each part of A with its counterpart in B. State what stays the same across the pairs." Untested on LLMs (K02, d19).

### 4.3 LABC contrast training (Hill et al. 2019)
- Build training so wrong answers are plausible under a different relation.
- The net must pick the answer matching the relation, not one sharing surface features.
- Not available to a scaffold. The idea gives a test design: probes whose wrong options fit another relation (U10).

### 4.4 ESBN (Webb, Sinha, Cohen 2021)
- A controller (LSTM) reads perceptual embeddings but does not write them into its own state.
- External memory holds pairs: key (perceptual embedding) and value (an abstract variable vector).
- At each step the controller emits a query; memory returns the value whose key best matches. The controller reasons over variables, not objects.
- Only relations among variables (same, different) pass through, so rules learned on a few objects apply to new ones. About 95% or better with 98 of 100 objects withheld.

### 4.5 CoRelNet and Abstractor
- CoRelNet: compute the pairwise similarity matrix of the inputs and give only that matrix to downstream layers.
- Abstractor: a Transformer variant where attention values are learned symbols and queries and keys come from the objects, so the output encodes relations among objects, not the objects.
- Shared principle: a bottleneck that hides object attributes from the reasoning layers.

### 4.6 BART (Lu, Wu, Holyoak 2019)
- Start from word embeddings. For each relation, learn a representation from about 20 positive pairs using Bayesian inference with empirical priors.
- To answer an analogy, score each candidate pair by how likely it is under the relation learned from the first pair. Ablations without the Bayesian stage or the priors lost about 20%.

### 4.7 visiPAM
- Extract part features with a learned encoder. Build graphs with node (part) and edge (relation) features.
- Match graphs with a similarity-based mapping rule from structure-mapping theory (node plus edge similarity). No task training.

### 4.8 Prompt-level levers found in the evidence
- Encoding: describe grid cells with ordinal numbers, not a pseudo-image (Hu et al.).
- Rule-then-execute: let the model write code that applies its stated rule (Webb 2024/2025).
- Analogical prompting: "recall three similar solved problems, then solve" (Yasunaga).
- Hints: a self-written hint step before answering a story analogy (d12).
- Hidden-state view (Lee et al.): the first pair's relation is carried through a linking token; failures often lack it or fail to apply it to new entities. This suggests, but does not show, that a restate-the-relation step may help.

## 5. What holds up

**Established.**
- Counterfactual weakness. Three groups (Hodel and West; Lewis and Mitchell; Stevenson et al.) find that humans keep accuracy when letter-string rules go to new alphabets and LLMs lose it. [E] K04.
- Newer chat models are not reliably better here. GPT-3.5 and GPT-4 do no better than GPT-3 on originals in the replication; on alternate-blank digit items they sit near .48 vs humans .77. [E] K06. Note d01: GPT-5.4 at high effort reached 99.17% on a scrambled alphabet, so the picture changes at the top end.
- LLM errors differ in kind: wrong-rule share about 31-33% vs 14.7%; distractor and permuted-pair changes hurt LLMs far more. [E] K09.
- Relational-bottleneck nets generalise outside training objects and contrast training helps. [E] K13. Trained models, not prompts.

**Contested.**
- Do LLMs do real analogy? Webb 2023: GPT-3 matches or beats humans on original forms. Hodel and West, Lewis and Mitchell: failure when surface form changes. Both can hold because the tasks differ. The open dispute is cause: execution (Webb 2024, code closes the gap) or abstraction (Lewis and Mitchell). One code-arm study only. [C] K03, K05.
- Story analogies and order. Webb: GPT-4 near-perfect. Lewis and Mitchell re-analysis: 89% vs 61% by answer position. The 2025 balanced-order design (d12) did not measure the bias. [C] K07.
- ConceptARC. 2023: GPT-4 under 30%. 2026: o3 77.1% vs humans 73.0%, but with unintended rules in about 27% of correct outputs vs 7% for humans, so the headline may overstate abstraction. [C] K10.
- Analogical prompting. +4% in the original paper; a critical test shows irrelevant self-generated examples do as well on maths, so the gain comes from example accuracy and format. Two-stage prompting still helped on puzzles. [C] K12.

**Moderators found.**
- Item type: digit items favour GPT (.81 vs .72 humans); alternate-blank favours humans (.77 vs .48).
- Alphabet type: LLM accuracy falls Latin to Greek to symbols (GPT-4o .85/.63/.48; Llama-405B .79/.74/.27). Humans do not.
- Interval size and number of permuted letters: accuracy falls as more letters are permuted (Lewis and Mitchell).
- Model strength (2026): GPT-5.4 99.17% down to GLM-5.3 58.67% (interval 1) and 29.50% (interval 2), below the earlier human interval-2 baseline of 51.5%.
- Reasoning effort: GPT-5.4 +10 points low to high (89.33% to 99.17%) for 2.3 s more per problem; longer latency across vendors did not track accuracy.
- Message history helped LLMs on average, but hurt some on symbols (Gemma-2 27B .40 with vs .20 without; GPT-4o .04 with vs .20 without).
- Prompt encoding: 28.2% to 77.2% for GPT-3 175B on the same Raven items. Small models gain most from decomposition.
- Example accuracy, not relevance, in analogical prompting.

**Interventions that worked.**
- Code execution (GPT-4, letter strings): gap to humans disappears (P=0.496). One study.
- Contrast training LABC: +25 points transfer, +48 on extrapolation. Training only.
- Context normalisation: 42% less error. Training only.
- Ordinal-number cell naming: +49 points over quasi-image on one Raven sub-task.
- Self-written hints on story analogies: gpt-4o .82 to .89 (cells inferred).
- Reasoning effort on the strongest model: +10 points.
- Difference naming plus mapping (humans): rule stated by 14 of 16 vs 0 of 32.

**Interventions that did not work.**
- Fresh-symbol renaming: GPT-5.2 77.2% to 63.2% (ARC-AGI-1), 22.5% to 16.81% (ARC-AGI-2). [S] K17. Earlier symbol replacement also hurt (d06).
- Python tools on text ConceptARC: o3 77.1% without vs 75.6% with; Claude 60.2% vs 55.0%; Gemini 66.0% vs 60.4%.
- Relevance of self-generated analogies on maths (d09).
- Chat tuning: GPT-3.5 and GPT-4 not better than GPT-3 on originals.
- Mapping alone without difference naming (humans): 55% vs 68%, near-chance transfer.

**Failed replications and absences.** No independent replication of Doumas and Hummel 2013 or of DORA's child predictions was found, under a limited search (index APIs rate-limited) (K20, d18). No independent repeat of Webb's code arm. No test of compare-and-map on LLMs (d19). DORA's 100-of-100 success rates are model-author results only.

## 6. Language models

**Timeline.**
1. GPT-3 (text-davinci-003), 2023. Zero-shot on new text tasks, matched or beat UCLA students on digit matrices (OR 1.88 generative, 6.27 multiple choice), letter strings (OR 1.76) and four-term verbal analogies. Lost on story analogies (OR 0.37). Difficulty pattern correlated with humans (r=.39 digits, r=.70 letter-string profile).
2. Counterfactual challenge, 2023-2024. Same rule, new alphabet or position: humans flat, GPT-3, 3.5, 4 at .35 to .49 vs humans .753. Hodel and West: GPT-3 below 0.1 generative accuracy on a synthetic alphabet for four task types.
3. Reply, 2024/2025. GPT-4 with code execution scored like humans on permuted alphabets. 46% of GPT-4's errors used a valid alternative rule. Reading: the model often finds a reasonable rule and executes badly.
4. Symbol alphabets, 2024. Adults and children keep their level; GPT-4o, Claude-3.5, Llama-405B, Gemma-2 fall, most on symbols. Children (41) beat several LLMs on symbols.
5. Semantic structure mapping, Musker 2025. GPT-4, Claude 3 and Llama-405B match humans on default conditions; GPT-3 does poorly (contrary to Webb 2023). Models are more hurt by distractors and permuted pairs. Humans use a right-hand-side shortcut that models use less.
6. Mechanism work, 2025-2026. Hidden-state patching suggests the relation is carried through a linking token and failures are failures to carry or apply it. Analogy appears abruptly during training. Early, unreplicated.
7. Reasoning-era models, 2026. GPT-5.4 at high effort reaches 99.17% and 97.33% on scrambled alphabets; GLM-5.3 29.50% at interval 2. The gap closes for the strongest model, not across models. o3 beats humans on ConceptARC text (77.1% vs 73.0%) but with more unintended rules (about 27% vs 7%). On I-RAVEN-X reasoning models degrade far less than LLMs on large ranges (63.0% vs 4.4% arithmetic), but under noisy relation evidence fall near chance (17.0% o3-mini, 22.8% R1 vs chance 12.5%), at 4.5k to 19k thinking tokens per item.

**What changed performance, by how much.**
- Problem format: up to 49 points (Hu et al.).
- Model generation and effort: about 10 points per effort tier (GPT-5.4); large differences across vendors.
- Code to apply the rule: removes a P=8.9e-13 gap (one study).
- Self-written hints: about +7 points on story analogies for gpt-4o (inferred cells).
- Analogical prompting: about +4% average (original); about 0 or negative on maths for relevance (critical test); +7.2 on puzzles for GPT-4o.
- Symbol renaming: -14 points (GPT-5.2, ARC-AGI-1).
- Tools on text ConceptARC: no gain.

**Limits of this literature.** Item counts are small (5 per alphabet in Stevenson). Several tables came out garbled in extraction (Lewis and Mitchell Table 2, b06, d09, d10, d12); direction is clear in the papers' text but cell pairing is inferred. No equal-token comparison exists for the reasoning-era result. Most studies use 2023-2024 models. Training-data contamination of the original letter strings is argued (Hodel and West) but not shown.

## 7. What our agent should take

Overall: this subfield is background. The established items are checks, not new operators. Anything that would change how the agent thinks is single-source and belongs in "Test first".

### Add now (established [E])

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| Surface-form check. On a rule or relation item, the agent restates the rule and applies it to a variant with different symbols or positions. Failure on the variant means the rule was not abstracted. Extends G3 | G3, S8 | [E] LLM accuracy drops on counterfactual forms while humans stay flat | a12, b04, b05, c04, c05, b09, c07 (K04) |
| Do not assume a stronger or newer model transfers relations better. Measure per model and item type before routing | S0 gate | [E] | b05, b06, b08 (K06) |
| Distractor and error-type logging. For analogy items add distractor and permuted-pair probes and log error type (wrong rule, wrong execution, wrong answer), not only correctness | logging, S0 | [E] | a24, b11, b26, c08, c25 (K09) |
| Keep far analogues out of routine problems. Nothing here contradicts the existing O7 note | O7 | [E] existing | O7 row |

Not added: relational-bottleneck nets (K13 is [E] but it is training, not scaffold).

### Test first (single-source or contested; nothing goes into SCHEMA.md until its test passes)

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| Rule-then-execute: state the rule in words, apply by code or stepwise, check on a perturbed example | S4/S8, tool use | [S] | c06 (K05), d04 (K18) |
| Compare-and-map: two worked examples, name how parts differ, pair parts across, then state the rule | O2/O3, S2 | [S] human-only | a04, a05 (K02), d18, d19 |
| Order-bias double check: run both answer orders, accept only on agreement | G (order bias), S7 | [C] | b07, d12, d13 (K07) |
| Encoding choice: present relational items indexed or decomposed, not image-like | O6 | [S] older models | b12, c09 (K11) |
| Recall-analogous-problem step; expect a small gain at most | O7 | [C] | c10, d09, d10, d11 (K12) |
| Self-written hint step for story and verbal analogies | O7, S2 | [S] | d12 |
| Verify the stated rule against all demonstrations and a held-out case (anti "right answer, wrong rule") | S8 | [S] | d03, d04 (K18) |
| Reasoning-effort tier per item type | S0, G12 | [S] | d01, d02 (K16) |

Marked as probably not to add (section 4b candidate, pending the test in UNKNOWNS U9): a fresh-symbol renaming step ([S] K17; d05, d06).

## 8. Concrete tests on our bench

All tests: both arms at equal tokens (count setup and output tokens, G7). Report accuracy, accuracy per 1,000 output tokens, and the original-minus-counterfactual gap. Use at least two base models (K06).

| # | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 | 100 scrambled-alphabet letter-string items (6 task types, 2 intervals) plus 100 matched originals | A plain at default effort; B state rule in words, apply, check one perturbed example | Accuracy; gap original minus scrambled; per 1,000 tokens | B closes part of the gap on weaker models; no change on a top model near ceiling |
| T2 | 100 digit-matrix items with alternate blank, 100 standard | A plain; B rule-then-code | Accuracy on alt-blank; error-type split | B recovers a large share of the .48 vs .77 gap if it is execution; if not, it is abstraction |
| T3 | 60 invented-relation items from two examples, 10 held-out cases per relation | A examples shown separately then answer; B list differences, map parts, state rule, answer | Test accuracy; rule-stated rate | B gains if compare-and-map transfers (humans 77% vs 48%); small or null on strong models |
| T4 | 100 story or verbal analogies, near and far | A single order; B both orders, accept on agreement else flag | Accuracy; A/B position gap (89% vs 61% baseline) | Gap shrinks under B; the far-analogy gain is smaller than it looks |
| T5 | 100 ConceptARC-style text items over 16 concepts | A plain; B rule in words, test on all demonstrations, then output | Accuracy; unintended-rule rate (about 27% vs 7%) | Unintended-rule rate falls; accuracy about flat |
| T6 | 100 ARC-style items, digit form vs symbol form | A digits; B fresh-symbol renaming (negative control) | Accuracy | B lower (about -14 points); confirms "not to add" |
| T7 | 100 relation items with contrastive distractors vs random distractors | same model, both sets | Accuracy gap; error type | Larger gap on contrastive distractors |
| T8 | 40 Rosetta-style puzzles | A CoT; B recall 3 analogous solved problems; C 3 extra plain worked examples (same tokens) | Accuracy | B beats A slightly; B may not beat C |
| T9 | 100 matrix items with noisy attribute evidence | A plain; B high reasoning effort | Accuracy; tokens | Both fall toward chance (d08); ceiling check only |

## 9. What does not transfer, and why

- LISA synchrony binding and DORA unit recruitment: mechanisms of a simulated network. We do not control a model's internal timing or units. The scaffold equivalent (explicit role-filler slots) is already in S1/S2.
- LISA's limit of 4 to 6 bindings: a model parameter set from neural recordings, never fitted to human data in the paper we read (d14). It is not a measured human limit or an LLM limit. Do not use it as a cap on the agent.
- Relational-bottleneck nets, LABC, context normalisation: gains come from training or architecture. Our plan is no training. The one carry-over idea, "restate as relations with fresh names", was tested directly (d05) and hurt.
- Human compare-and-map result: N=20 and N=64, one lab, adults in an artificial task, no replication. Humans had no prior knowledge of the relation; LLMs have seen far more relations. Treat as a hypothesis.
- DORA's Breakout-to-Pong transfer: a game-playing agent with its own learned relations, not an LLM prompt result.
- The GPT-3 and GPT-4 numbers: models and conditions are out of date; reasoning models behave differently (d01, d03).
- BART and visiPAM: need embeddings or a visual front-end.
- Mechanistic patching results (c15-c17): need hidden-state access. No scaffold lever.
- Training-time emergence of analogy in small Transformers (c16): not a lever.

## 10. Open questions

1. Is the counterfactual deficit about executing or abstracting a rule? One code arm exists; no "state the rule in words, then execute stepwise" arm.
2. Does compare-and-map help an LLM on a novel relation versus the same examples shown separately? Untested.
3. Do reasoning-era models close the gap at equal tokens? The 2026 study gives latency, not tokens, and shows large vendor differences.
4. How big is answer-order bias in story and verbal analogies for current reasoning models? Not measured since GPT-4.
5. Does a role-binding prompt (not mere renaming) help, given that simple symbol replacement hurts?
6. Does analogical prompting keep any gain on reasoning models, and does it beat equal numbers of plain worked examples?
7. Do mechanistic findings predict which scaffold steps help (a restate-the-relation step)?
8. Why do o3 and Gemini produce correct outputs from unintended rules about 27% of the time vs 7% for humans, and does a rule-check step reduce it?
9. Are the founding results solid? The 2003 and 2008 papers were not opened in full; there are no independent human data for LISA's capacity limit and no replication of Doumas and Hummel 2013 or DORA child predictions.
10. Is the Hodel and West contamination hypothesis (original letter-string tasks in training data) testable? Not tested.

## 11. Sources

[V] = opened and read this session. [M] = snippet or secondary citation only.

- [V] Hummel and Holyoak 1997, lecture-hosted full text (d14, d15): https://labs.psychology.illinois.edu/~jehummel/pubs/LISA1.pdf (original: https://doi.org/10.1037/0033-295x.104.3.427)
- [M] Hummel and Holyoak 2003 (a02): https://doi.org/10.1037/0033-295x.110.2.220
- [M] Doumas, Hummel and Sandhofer 2008 (a03): https://doi.org/10.1037/0033-295x.115.1.1 (PDF returned damaged)
- [V] Doumas et al. 2008, hosted copy (c18, c19): https://sites.socsci.uci.edu/~lpearl/courses/readings/DoumasEtAl2008.pdf (URL as recorded)
- [V] Doumas and Hummel 2007 conference paper (d16): https://labs.psychology.illinois.edu/~jehummel/pubs/f567-doumas.pdf
- [M] Hummel and Holyoak 2001, 2005 (a21); Knowlton et al. 2012 (a08); Morrison et al. 2011 (a22, https://doi.org/10.1111/j.1467-7687.2010.00999.x); Lu, Chen and Holyoak 2012 (c21); Gentner and Forbus 2011 (c22)
- [V] Doumas and Hummel 2013, PLoS ONE: https://pmc.ncbi.nlm.nih.gov/articles/PMC3692476/
- [V] Doumas, Morrison and Richland 2018: https://pmc.ncbi.nlm.nih.gov/articles/PMC6095010/
- [M] Livins, Spivey and Doumas 2015 (abstract only): https://pmc.ncbi.nlm.nih.gov/articles/PMC4321646/
- [V] Doumas, Puebla, Martin and Hummel 2022: https://arxiv.org/abs/1910.05065 and https://arxiv.org/abs/1806.01709
- [M] Replication searches (d18, d19): nothing found
- [V] Webb, Holyoak and Lu 2023: https://arxiv.org/abs/2212.09196
- [V] Hodel and West 2023: https://arxiv.org/abs/2308.16118 (a13 snippet; b04, c04 read)
- [V] Lewis and Mitchell 2024: https://arxiv.org/abs/2402.08955
- [V] Lewis and Mitchell 2025, robustness: https://arxiv.org/abs/2411.14215
- [V] Webb, Holyoak and Lu 2024/2025, reply: https://arxiv.org/abs/2404.13070
- [V] Stevenson, Pafford, van der Maas and Mitchell 2024: https://arxiv.org/abs/2411.02348
- [V] Musker, Duchnowski, Milliere and Pavlick 2025: https://arxiv.org/abs/2406.13803 and https://doi.org/10.1016/j.jml.2025.104676
- [V] Hu, Storks, Lewis and Chai 2023: https://arxiv.org/abs/2305.17626
- [V] Moskvichev, Odouard and Mitchell 2023, ConceptARC: https://arxiv.org/abs/2305.07141
- [V] Beger et al. 2026, ConceptARC rule analysis and Appendix R: https://arxiv.org/abs/2510.02125
- [V] Yasunaga et al. 2024, analogical prompting: https://arxiv.org/abs/2310.01714
- [V] Qin et al. 2024/2025, Relevant or Random: https://arxiv.org/abs/2404.12728
- [V] Inductive linguistic reasoning with LLMs 2024: https://arxiv.org/abs/2412.17819
- [V] Story-based analogies with LLMs 2025: https://arxiv.org/abs/2507.10957
- [V] Tang et al. 2023: https://arxiv.org/abs/2305.14825
- [V] Camposampiero et al. 2025, I-RAVEN-X: https://arxiv.org/abs/2510.17496
- [V] Long, Xu and Parhi 2026, alphabet-sequence analogy across LLMs: https://arxiv.org/abs/2611.35158 (id as recorded in d01, not rechecked)
- [V] Hill et al. 2019: https://arxiv.org/abs/1902.00120
- [V] Webb, Sinha and Cohen 2021 (ESBN): https://arxiv.org/abs/2012.14601
- [V] Webb et al. 2020/2023, context normalisation: https://arxiv.org/abs/2007.05059
- [V] Webb, Frankland, Altabaa et al. 2024, relational bottleneck: https://arxiv.org/abs/2309.06629
- [V] Lu, Wu and Holyoak 2019, BART: https://pmc.ncbi.nlm.nih.gov/articles/PMC6410800/
- [V] Webb, Fu, Bihl, Holyoak and Lu 2022, visiPAM: https://arxiv.org/abs/2209.15087
- [V] Lee et al. 2025, curious case of analogies: https://arxiv.org/abs/2511.20344
- [V] Minegishi et al. 2026: https://arxiv.org/abs/2602.01992
- [V] Xu, Zhang, Qiu and Huang 2026: https://arxiv.org/abs/2602.07794

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 3 established claims: 2 confirmed as written, 1 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **C10.08-K13** (reworded: the sources support less). ESBN reaches about 95% or better on all four tasks, but the 98-of-100 withheld regime applies only to same/different (m=95 for the other tasks); the 'as few as about 4 examples' result in the Webb et al. review is stated for ESBN, not for Abstractor and CoRelNet (which are only said to learn faster than Transformers). 42% (context normalization) and 83 vs 58 (LABC) match. Corrected claim: Architectures with a relational bottleneck or external binding generalise far outside the training objects: ESBN reaches about 95% or better on four tasks with up to 95 of 100 objects withheld (98 withheld in same/different); context normalisation cut test error by 42% relative to the next best method; contrastive (LABC) training lifts novel-domain transfer to 83% vs 58% with random distractors; ESBN can learn relational patterns from as few as about 4 examples, and Abstractor and CoRelNet learn faster than Transformers with better out-of-distribution generalisation. These are small trained models, not prompting.
- **C10.08-K06** (now single-source: only one opened source, code check).
