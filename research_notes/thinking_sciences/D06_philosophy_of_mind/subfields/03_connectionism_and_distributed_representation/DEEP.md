# Connectionism and distributed representation: deep document

*Subfield D06.03. Evidence: evidence_a-d.jsonl (ids a01-a25, b01-b25, c01-c25, d01-d26), claims K01-K26 in claims.jsonl, cross-check in critique.md. Status marks follow SCHEMA.md: [E] established (two or more independent sources), [S] single source, [C] contested. "V" means the page or PDF text was opened; "M" means snippet or secondhand only.*

Read this first. This subfield is background. It describes the kind of system our agent runs on: a network whose knowledge sits in learned weights and whose concepts are patterns of activation, not symbols. Most of the evidence therefore does not give a schema element directly. It tells us what the model is good at, where it fails, and why the scaffold must check instead of trust. Only five claims map to a schema part (K05, K08, K09, K15, K19 in claims.jsonl, plus K21, K22, K23 added later). Nothing here has an equal-token result on our bench yet.

---

## 1. What it is

Connectionism models thought as the activity of many simple units joined by weighted links. The key ideas:

- **Distributed representation.** A concept is not one unit. It is a pattern across many units, and each unit takes part in many concepts. Similar concepts get similar patterns, so the network generalises by similarity and degrades gracefully when units are lost (Hinton 1986, a23, not opened).
- **Learning by weight change.** Knowledge is stored in connection strengths, adjusted by error (the delta rule, then backpropagation: Rumelhart, Hinton, Williams 1986, a21, image scan not read).
- **No explicit rules.** Rule-like behaviour is meant to emerge from the weights. The founding demonstration was the Rumelhart and McClelland (1986) past-tense net (a05).
- **Smolensky's position (1988, a07, a08, a25, V).** The "subsymbolic paradigm": units stand for subconceptual features. The mind's intuitive processor is a dynamical system with no complete exact description at the conceptual level. Symbolic rules are approximations valid only in limited domains. Smolensky calls this a formulation, not a consensus of all connectionists.
- **The opposing view.** Fodor and Pylyshyn (1988, a11, b16, M) argue thought is productive and systematic (if you can think "John loves Mary" you can think "Mary loves John"). So mental representations need combinatorial structure that plain nets lack. Marcus (2001, b17, M) pushes the same line: no variables, no generalisation outside the training space.

Why it matters to us: a large language model is a connectionist system at scale. The old debate is now an empirical question about our own substrate. Where the 1980s critics predicted failure (systematic recombination, deep exact procedures, rule-like generalisation), measured failures exist. Where connectionists predicted success (graded generalisation, learned structure, implicit algorithms), measured successes exist, including algorithms found inside weights. The practical lesson for a scaffold is stable: trust fluent output only where the check says so (G3, G10), and use structure (decomposition, code, external memory) at the places where distributed nets are weak.

---

## 2. History and theories in depth

### 2.1 Founding period (1986-1990)

- **Parallel Distributed Processing volumes (1986).** Rumelhart and McClelland's past-tense chapter (a05; not opened, so every number below comes from critics or later reviews). A two-layer pattern associator maps a stem to a past form. Input and output use "Wickelfeatures" (context-sensitive phoneme triples reduced to 460 features each; 45,325 possible Wickelphones reduced to 460; a01, a04). That gives 460 x 460 = 211,600 connections. Training is about 200 cycles over 420 stem-past pairs, about 80,000 trials (a01). Three training phases (d25, secondary): Phase 1, 10 high-frequency verbs (2 regular, 8 irregular), 10 epochs. Phase 2, 410 medium-frequency verbs (334 regular, 76 irregular), 190 epochs. Phase 3, 86 low-frequency verbs used only for test.
- **Claimed result.** One mechanism learns regulars and irregulars, overregularises ("goed"), and shows a U-shaped curve like children.
- **Backprop and hidden representations.** Rumelhart, Hinton, Williams (1986, a21) show hidden units forming internal codes (family trees, symmetry detection). Not read (scan).
- **Hinton 1986 (a23, M):** distributed codes give shared features, generalisation and graceful degradation.
- **Elman 1990 (a22, M):** a simple recurrent net trained to predict the next word forms hidden-state clusters (nouns vs verbs, animate vs inanimate) without labels.
- **McCloskey and Cohen 1989 (a20, M):** backprop nets that learn new arithmetic facts abruptly lose old ones. This is "catastrophic interference", a property of shared weights.

### 2.2 The critique wave (1988-2001)

- **Fodor and Pylyshyn 1988 (M).** Systematicity and productivity argue for constituent structure. Connectionism is acceptable only as an implementation of a classical architecture.
- **Pinker and Prince 1988 (V, a01-a04, a24).** A 70-page audit of the past-tense net. Seven failures: cannot represent some words, cannot learn many rules, can learn rules found in no human language, cannot explain regularities, cannot explain regular-irregular differences, fails at the task, and gives the wrong account of two developmental phenomena. Main numbers in section 3.
- **Smolensky 1988 (V).** Reply on the level of description: conceptual rules are approximations of a subsymbolic system (a07, a08, a25). He later offered tensor-product binding (Smolensky 1990) as a way for a distributed code to carry role-filler structure.
- **Marcus et al. 1999 (V, a09).** Seven-month-old infants hear 3-word sentences of one pattern (ABA or ABB) and look longer at the other pattern with new words. Exp 1: 16 infants, 2-minute familiarisation, 15 of 16 preferred inconsistent items; mean looking 6.3 s consistent vs 9.0 s inconsistent. Exp 2 (phonetically matched words): 5.6 vs 8.5 s. Exp 3 (ABB vs AAB, controls for reduplication): 16 of 16; 6.4 vs 7.35 s. Taken as evidence for abstract rules that simple recurrent nets cannot learn from transition statistics. Seidenberg and Elman (1999, a10, M) replied that nets with other input codes also discriminate the sentences; Marcus answered that those nets got attested examples or built-in structure. Not settled.
- **Marcus 2001, The Algebraic Mind (M).** Eliminative connectionism lacks variable binding.

### 2.3 Revival and the new debate (2010-2026)

- **Word vectors (Mikolov et al. 2013, a14, d24).** Learned distributed word vectors show linear relations (king - man + woman near queen). Table 5 totals on the Semantic-Syntactic set (3-epoch rows, 300-d, 783M words): CBOW 15.5 semantic / 53.1 syntactic / 36.1 total; Skip-gram 50.0 / 55.9 / 53.3. One-epoch rows: CBOW 13.8/49.9/33.6; Skip-gram 45.6/52.2/49.2. Best Table 6 totals on 6B words 50.8 to 65.6; older neural LMs 1.8 to 12.7 total (a14). Note: critique item 2 and d24 settle that the 15.5/53.1/36.1 and 50.0/55.9/53.3 rows are 3-epoch rows.
- **Systematicity tests on trained nets** (SCAN 2018, COGS 2020, PCFG SET 2020, MLC 2023). See sections 3 and 5.
- **Mechanistic interpretability** (2022-2025). Superposition, sparse autoencoders, circles and helices, linear representations, function vectors. See sections 3, 4 and 6.
- **Frontier-model failure and recovery** (2023-2025). Faith and Fate, Hanoi collapse and rebuttal, multi-turn degradation. See section 6.

### 2.4 Where the theories stand

| Question | Connectionist answer | Classical answer | State now |
|---|---|---|---|
| Can distributed nets generalise systematically? | Yes with the right training (MLC 2023) | No without structure (F&P, Marcus) | **[C]**: both are true; it depends on training distribution (critique) |
| Past tense: one mechanism or two? | Single associative memory | Words and rules (dual) | **[C]** (a06, both camps as authors); no result settles it |
| Is the symbolic level real? | An approximation of a subsymbolic system (Smolensky) | The real level | **[C]**; empirically, scaffolds that add structure (decomposition) work (K21) |
| Do nets learn algorithms? | Yes: Fourier addition, helix addition, circles | Only memorised matches | **[E]** that they can in small settings (K11, K14, d22); **[S]** that frontier LLMs do it systematically |

---

## 3. Core findings with exact numbers

Status uses the SCHEMA marks. "Source" gives evidence ids; all are opened (V) unless noted.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| 1986 past-tense net fails novel stems | 72 novel regular stems: 24/72 (33%) strong wrong response; 20/72 (28%) seriously wrong; 6 stems with no response above threshold 0.2 (jump, pump, soak, warm, trail, glare) | a02, d01 (Pinker and Prince, from RM's own outputs) | **[S]** (RM paper not opened) |
| 1986 U-shape came from the training schedule | Phase 1: 10 verbs (2 regular). Phase 2: 420 verbs (336 regular), 190 epochs. Children's verbs about 50% regular; parents' speech 43% | a03, a24, d25 | **[E]** that the 1986 curve was a schedule artefact (a03, d25, b03); later nets got U-shapes with fixed vocabularies (Plunkett and Marchman 1991, secondhand d26) |
| Modern RNN learns past tense | All verbs test 95.1%; regular 98.9%; irregular 28.6% (train 97.6%); rule baseline 94.5 all, 100 regular, 0 irregular; 1986 net about 67% of stems (stem-level estimate, not like for like) | b01, c05, d02, b25 | **[S]** |
| RNN vs humans on nonce verbs | Spearman rho 0.48 (regular-type, n=58) and 0.45 (irregular-type, n=74); rule learner 0.35 and 0.36 | b02 | **[S]** |
| ChatGPT wug test | English acc@5 58.4 (long zero-shot) to 82.8 (short one-shot); rule-based baselines 94.6-100; human annotator 87.64; often returns a real word | d14 (gpt-3.5-turbo-0613, 2023) | **[S]** |
| SCAN: random vs systematic split | Random 80/20: 99.8% best LSTM. Add-jump: 1.2% best single config, 0.08% overall-best. Length split: 13.8% best-overall, 20.8% best single, 60.2% with oracle length | a12, b04, c01, d03 | **[E]** (stable across 5 runs; replicated by COGS and PCFG SET) |
| SCAN data coverage | 1% of commands: about 5%; 2%: about 54%; 4%: about 93% (Exp 2, not random split) | b04, d03, critique item 4 | **[S]** |
| SCAN add-jump with composed examples | 8 composed commands 38.3%; 16: 77.8%; 32: 88.4% | b18 | **[S]** |
| COGS | In distribution 96-99%; generalisation 16-35%; seed SD about 6-8 points; 90.3% of depth errors were end-of-sequence too early; active-to-passive near 100% (transformers); 24,155 training examples | c02 | **[E]** with PCFG SET |
| PCFG SET (3 runs) | Task: LSTM 0.79, ConvS2S 0.85, Transformer 0.92. Systematicity 0.53/0.56/0.72. Productivity 0.30/0.31/0.50. Substitutivity (equal) 0.80/0.95/0.98; (primitive) 0.60/0.58/0.90. Overgeneralisation 0.68/0.79/0.88. Localism 0.46/0.59/0.54 | b06, b19, c03 | **[E]** that no model wins all five tests |
| Meta-learning gives human-like systematicity | Humans 80.7% exact match; MLC 82.4%; longer outputs MLC 77.8% vs humans 72.5%; MLC errors one-to-one 56.3% vs people 24.4%; MLC error under 1% on SCAN add-jump and COGS lexical splits; open-ended task: 65.0% exact match to human responses | b05, b24, d04 | **[S]** |
| LLMs match sub-graphs | 3-digit x 3-digit multiplication: ChatGPT 55%, GPT-4 59% (2023, zero-shot, no tools); 82.3% of correct 4x2-digit answers contain a computation-graph error | b07, c04, d05 | **[S]** |
| Embedding analogies overstated | Without excluding input words, nearest neighbour is b in 93% and a' in 5%; reversing analogy direction lowers accuracy by 0.11; ADD accuracy ranges .13 to .90 across categories | b09, c07, d07 | **[E]** (with Merullo d23) |
| LMs implement additive updates only for one-to-one relations | Top-1: world capitals 21.3%, uppercase 53.5%, past tense 7.8%; capital rank from about 10th to 3rd (world), 17th to 4th (US states) | d23 | **[S]** |
| Superposition | Toy: n=20 features in m=5 dims; dense data keeps m features; sparse data packs more (antipodal pairs, triangles, pentagons, tetrahedra); phase changes. Capacity theory: polysemanticity rises with kurtosis and sparsity | a15, b10, c08, c09, b23 | **[E]** in toys; **[S]** for real LLMs (Engels) |
| Circles in LLMs | Weekdays (49 prompts): Llama 3 8B 29/49, Mistral 7B 31/49, GPT-2 8/49. Months (144): Llama 143/144, Mistral 125/144, GPT-2 10/144. GPT-2 has the circle but cannot use it | a17, b11, c13, d09 | **[S]** (one paper) |
| Helix addition | Addition accuracy: GPT-J 80.5%, Pythia-6.9B 77.2%, Llama 3.1 8B 98.0%; periods 2, 5, 10, 100 | d22 | **[S]** |
| Fourier algorithm in a small transformer | P=113, one layer, 5 key frequencies, 20 significant components; 3 phases (memorise, circuit, cleanup); needs weight decay | b12, b20, c11, d08 | **[S]** (single task) |
| Othello board state | Illegal top-1 moves: 0.01% (synthetic data), 5.17% (championship), 93.29% (untrained). Nonlinear probe error 1.7-11.3% by layer (synthetic), 9.4-12.8% (championship), about 25.5-26.4% (random net) | c10, d10 | **[S]** |
| Linear readouts of concepts | Truth (LLaMA-2-13B), space and time (Llama-2, six datasets), function vectors. GPT-J, 6 tasks, FV added: 76.2 +/- 13.8% (shuffled labels) vs 32.3 +/- 12.8%; zero-shot 40.0 +/- 16.7% vs 6.2 +/- 4.3% | c12, c14, c15, c16, d15 | **[E]** that many concepts are linearly readable and steerable in open models |
| Task vectors from ICL | Patched vector keeps about 80-90% of regular ICL accuracy; no-demo baseline 10-20%; antonyms 0.08 / 0.90 / 0.98 (baseline / patched / regular); 18 tasks | d16 | **[S]** |
| SAEs find features | Beat neurons, PCA, ICA on small Pythia (150 features per method); gain shrinks in later layers; 16M-latent k-sparse SAE on GPT-4 activations, 40B tokens | a16, c19 | **[C]** |
| SAE metrics weak | Pythia-6.9b fuzzing AUC: trained 0.79, control 0.50, randomised 0.87, step-0 0.88. Pythia-70m: 0.58 / 0.48 / 0.50. SAE probes did not beat logistic regression on 113 datasets in four regimes | b13, b14, b21, b22, c20, c21, d06 | **[E]** (two independent groups) |
| Catastrophic interference | EWC keeps old permuted-MNIST tasks near single-task level; Atari sequences too | a19, b15, c22; McCloskey and Cohen not opened | **[S]** (one opened source for the fix) |
| Prompt structure repairs SCAN | Code-davinci-002 SCAN length: standard 16.7, CoT 16.2, least-to-most 99.7; text-davinci-002 6.0 / 0.0 / 76.0 (100-command subset); code-davinci-001 0.4 / 0.0 / 60.7 | d12 | **[E]** with d13 |
| Prompt retrieval repairs COGS | 99.2% generalisation with 0.4% of training data (97.8% before a post-processing fix); CFQ MCD1 (500 items): vanilla 80.8, CoT + self-consistency 87.2, dynamic least-to-most 94.4 | d13 | **[E]** with d12 |
| Reasoning collapse on long exact procedures | Tower of Hanoi: near-perfect N=5, collapse about N=8-10; algorithm in prompt does not move the collapse (64k token cap on Claude 3.7). Rebuttal: token need about 10*(2^N - 1) + C, max N 12-13 at 64k; asking for a program restores accuracy (no numbers) | d18, d19 | **[C]** |
| Multiplication is an optimisation trap | Implicit-CoT 2-layer model 100% on 4x4; standard fine-tuning under 1% (also a 12-layer 8-head model); auxiliary running-sum loss gives 99% | d17 | **[S]** |
| Multi-turn loss | Average performance about 90% to 65% (39% average drop; 15 models; 200k+ simulated conversations). GPT-4o: full 93.0, concat 90.9, sharded 59.1, recap 76.6, snowball 65.3. GPT-4o-mini: 86.8 / 84.4 / 50.4 / 66.5 / 61.8 | d20 | **[S]** |
| Eval variance | Variance with K resamples = Var(K=1) x (1 + 2/K)/3 in the paper's example: K=2 cuts a third, K=4 cuts a half. Clustered SE up to 3.05x naive (RACE-H); MGSM 1.10x | d21 | **[S]** (theory) |
| Tensor-product decomposition of RNNs | Digit autoencoder: bidirectional roles substitution accuracy over 0.99 (5 runs); left-to-right 0.87; right-to-left 0.11. Sentence encoders normalised MSE with bag-of-words roles: InferSent 0.19, Skip-thought 0.45, SST 0.27, SPINN 0.25 | b08, c06 | **[S]** |

---

## 4. Mechanisms and models

Each item is written so an engineer can rebuild it or its test.

### 4.1 Pattern associator (Rumelhart and McClelland 1986)
- Input vector x (stem encoded as 460 binary Wickelfeatures). Output vector y (past form, 460 units). One weight matrix W, 460 x 460.
- Training: show a stem, compute y = step/sigmoid(Wx), compare with the target, update by the delta rule: W += lr * (target - y) * x^T.
- Decode the output pattern to the nearest word by a thresholded readout (threshold 0.2 in the audit, a02).
- Failure mechanism (Pinker and Prince): the code decides what can be generalised. Wickelfeatures cannot tell some strings apart and cannot express a rule like "copy the stem", so the net needs enough seen examples per sound pattern. Train/test mismatch shows as the 24/72 wrong responses.
- Test to copy: hold out stems and score exact-form output, report regulars and irregulars separately (Kirov and Cotterell: aggregate accuracy hides the 28.6% irregular score).

### 4.2 Simple recurrent network (Elman 1990)
- Hidden state h_t = f(W_in x_t + W_rec h_{t-1}); output predicts x_{t+1}. Clustering the hidden states by word gives grammatical categories. Not opened; treat as background.

### 4.3 Sequence-to-sequence systematicity test (SCAN, COGS, PCFG SET)
- Build a small grammar of commands with primitives (jump, walk, turn left) and modifiers (twice, after, around). Make a split in which one primitive appears only alone (add-jump) or test outputs are longer than training outputs (length).
- Train a seq2seq net. Report exact-match on the held-out split. Report seed variance (COGS SD about 6-8 points).
- To run it on a prompted LLM: put exemplars in context, test only on new compositions. Zhou et al. (d12) used 14 exemplars with a decompose-then-solve prompt.

### 4.4 Meta-learning for compositionality (MLC, Lake and Baroni 2023)
- Train a standard transformer on many episodes. Each episode is a small task with a fresh invented vocabulary. The episode gives a few study examples and asks queries needing composition. The net learns how to compose from study examples, not any one mapping.
- Output: 82.4% on human-like systematic items. The key ingredient is the training distribution, not a new architecture. In-context analogue for a frozen model: many small tasks as exemplars (untested as such; d12/d13 test related prompt structure).

### 4.5 Least-to-most and dynamic least-to-most prompting (d12, d13)
- Stage 1: the model rewrites a hard command as a list of easier sub-commands, using few-shot examples. Stage 2: solve sub-commands in order, each time seeing earlier answers.
- Dynamic version: retrieve 1-3 exemplars per input by similarity to the test input, build a compact prompt, decompose, solve. Pool size matters: 15 random exemplars degraded results (d13).

### 4.6 Superposition (Elhage et al. 2022)
- Model: x in R^n sparse (each feature present with probability 1 - S). Hidden h = Wx (m < n). Reconstruct x' = ReLU(W^T h + b). Loss weighted by feature importance.
- Result: with S near 0 (dense), the net keeps m orthogonal features. As S rises, it adds features in non-orthogonal geometries (pairs, triangles, pentagons, tetrahedra). Interference is the cost; ReLU plus bias suppresses small off-target activations. Phase diagram over sparsity and importance.
- Engineer's reading: a neuron is a mix, so read directions, not units. A SAE tries to recover directions.

### 4.7 Sparse autoencoder (SAE)
- Encode activation a: f = ReLU(W_e (a - b_d) + b_e); decode a' = W_d f + b_d; loss = ||a - a'||^2 + lambda * ||f||_1 (or top-k, Gao et al. 2024: k-sparse, 16M latents, 40B tokens).
- Check: the Heap et al. result means the same auto-interpretability score arises from random weights. Always include a random-network control (AUC 0.50 control, 0.87 random vs 0.79 trained in Pythia-6.9b).

### 4.8 Probes and steering
- Linear probe: logistic regression on layer activations. Difference-in-means probe (Marks and Tegmark): mean(true) - mean(false), more causal than fitted probes in their tests.
- Activation addition (Turner et al.): add (activation of "Love") minus (activation of "Hate") at a chosen layer, with a coefficient.
- Function vector (Todd et al.): average outputs of a few attention heads over ICL prompts; add that vector at layer about L/3 to a zero-shot prompt. Hendel et al.: the same idea as a "task vector" patched at a middle layer.
- Park et al.: define a causal inner product so that probing and steering directions agree.
- Weight-level access is required for all of these. Our agent calls a frozen API, so none can be used directly.

### 4.9 Circles and helices
- Days and months: the SAE finds a 2-d plane where points sit on a circle; intervening on the plane changes modular-arithmetic answers (Engels, d09).
- Addition: numbers are stored as a generalised helix with periods T = [2, 5, 10, 100] plus a linear component; addition is a rotation of helices (the "Clock" algorithm, d22).
- Fourier modular addition: embeddings contain sin and cos at 5 key frequencies for P=113; MLP computes products; unembedding picks the sum (Nanda, d08).

### 4.10 Tensor product representation (Smolensky 1990)
- Bind a role vector r_i and a filler vector f_i by outer product; superpose: T = sum_i f_i (x) r_i. Unbind with the role's dual vector. TPDN fits a TPR to an RNN's hidden state and measures substitution accuracy by plugging it into the frozen decoder (McCoy et al., b08).

### 4.11 Elastic weight consolidation (EWC)
- After task A, compute the Fisher information diagonal F. For task B, loss = L_B + (lambda/2) sum_i F_i (theta_i - theta_A,i)^2. Weights important to A are held near their old values (b15, c22).

---

## 5. What holds up

### 5.1 Replications and extensions

- **Past-tense critique.** Pinker and Prince's counts re-read and confirmed (d01). Kirov and Cotterell (2018) re-ran the question with a modern RNN. All verbs 95.1%; regulars 98.9%; irregulars 28.6%. The simple "the 1986 net was too weak" reading is partly true (the net's regulars are far better) but it does not close the question: a rule baseline matched the overall number (94.5%) and the net still scores low on irregular items. So the corrected statement is "modern nets do much better on regulars; irregular generalisation remains weak" (critique item 1). **[S]** because one group ran it.
- **Systematicity failure.** SCAN (Lake and Baroni 2018), COGS (Kim and Linzen 2020) and PCFG SET (Hupkes et al. 2020) agree: near-perfect in distribution, low on systematic splits. Three independent groups, different tasks. **[E]**.
- **Failure is training-regime dependent.** Meta-learning (82.4%), more composed examples (8: 38.3%, 16: 77.8%, 32: 88.4%), and prompt decomposition (SCAN 99.7%, COGS 99.2%) all remove the failure. So the claim "distributed nets cannot compose" is false; the claim "compose when training or prompt does not show composed cases" is supported. **[E]**.
- **Embedding analogies.** Linzen (2016) shows the demo is partly neighbourhood structure (93% return b). Merullo et al. (2024) find additive updates in LMs only for one-to-one relations (capitals 21.3%, past tense 7.8% top-1). Linear structure is real but weaker than the slogan. **[E]**.
- **SAE usefulness.** Cunningham (2023) positive; Heap (2025) and Kantamneni (2025) negative on different questions (the metric; downstream probing). Net reading: SAE scores are weak evidence. **[E]** for the weakness; **[C]** for any value.

### 5.2 Failed or disputed replications

- Infant rule learning (Marcus 1999) was met by Seidenberg and Elman's nets (a10, M). The reply has not been opened here and was countered by Marcus. **[C]**.
- Hanoi collapse (d18) is disputed (d19): output-length limits and unsolvable instances explain part. The rebuttal is a short comment, unnumbered and co-written with an LLM. **[C]**.
- The Todd function-vector result has no prompt-text baseline (d15), so "vector beats prompt" is untested.
- Past-tense dual-route debate: Pinker et al. (2002, a06) cite patient data (Alzheimer's patients worse on irregulars; Parkinson's patients worse on regulars). Connectionists dispute the reading. No result decides. **[C]**.

### 5.3 Boundary conditions and moderators

- **Data coverage.** SCAN with 1% / 2% / 4% of commands: about 5% / 54% / 93% (b04). Add-jump rises with composed examples (b18).
- **Seed.** COGS SD about 6-8 points (c02). A scaffold effect of that size cannot be seen in single runs.
- **Architecture.** Transformer beats LSTM and ConvS2S on systematicity (0.72 vs 0.53, 0.56) and productivity (0.50 vs 0.30, 0.31); no model wins all five tests (b06).
- **Frequency.** Substitutivity falls when the synonym is a rare primitive: 0.60 / 0.58 / 0.90 vs 0.80 / 0.95 / 0.98 for equally distributed (b19).
- **Probe class.** Othello-GPT board state read by a nonlinear probe (1.7-11.3% error) much better than linear (c10). Reading depends on the tool.
- **Model scale.** Weekday circle: Llama 3 8B 29/49 vs GPT-2 8/49 (b11).
- **Order of training data.** The 1986 U-curve came from the data schedule (a03). Similar caution applies to any "phase" seen in agent logs.
- **Regime of use.** Multi-turn input drops performance 39% (d20) even with temperature 0, so unreliability, not just aptitude.

### 5.4 Interventions that worked

| Intervention | Effect | Where | Evidence |
|---|---|---|---|
| Decompose-then-solve prompt | SCAN length 16.7 to 99.7 (code-davinci-002) | Frozen LLM | d12 |
| Dynamic exemplar retrieval + decomposition | COGS 99.2; CFQ MCD1 80.8 to 94.4 | Frozen LLM | d13 |
| Meta-learning on task family | 82.4% vs humans 80.7% | Trained net | b05 |
| More composed examples in training | add-jump 1.2 to 88.4 (32 examples) | Trained net | b18 |
| Auxiliary running-sum loss | 4x4 multiplication to 99% | Small trained net | d17 |
| Restate all earlier user information | GPT-4o 59.1 to 65.3 (snowball); 76.6 with recap | Frozen LLM | d20 |
| Program instead of move list (disputed) | Hanoi accuracy restored per a preliminary comment | Frozen LLM | d19 |
| EWC | Old tasks kept near single-task level | Trained net | b15 |
| Latent adversarial training | Backdoors removed; robustness up | Trained net | c23 (numbers not recorded) |

### 5.5 Interventions that did not work

- Standard prompting and chain-of-thought on SCAN length: 16.7 and 16.2 (d12).
- Giving the algorithm in the prompt did not move the Hanoi collapse point (d18).
- Standard fine-tuning for 4x4 multiplication: under 1%, even in a 12-layer 8-head model (d17).
- Temperature 0 did not fix multi-turn unreliability (d20).
- SAE probes did not beat logistic regression on average across 113 datasets (b13).
- Multi-task training did not change the past-tense numbers (b25: same 95.1 / 28.6).
- Small exemplar pool (15 random) in dynamic least-to-most degrades (d13).

---

## 6. Language models

How LLMs behave on tasks that test the connectionist claims, and what changed their behaviour.

**Compositional generalisation.**
- Trained seq2seq nets (2018-2020): near-perfect in distribution, poor on systematic splits (section 3). Transformers beat LSTMs but not on every test.
- Frozen LLMs (2022): standard prompting 16.7% and CoT 16.2% on SCAN length; least-to-most 99.7% (code-davinci-002). Weaker models gain less (text-davinci-002 76.0% on 100-command subset, code-davinci-001 60.7%). COGS reaches 99.2% with dynamic exemplars (d13). The cause of the old failure was the training regime and the missing decomposition, not an architectural wall. Tested only on 2022 Codex models. No 2025-2026 reasoning-model SCAN or COGS numbers were found (GAPS 1, open).

**Multi-step exact computation.**
- 2023 models without tools: ChatGPT 55%, GPT-4 59% on 3x3 multiplication, near zero with depth, and 82.3% of correct 4x2 answers contain a graph error (d05). This looks like sub-graph matching.
- Bai et al. (2025) show a small trained model can do 4x4 multiplication at 100% with implicit CoT while ordinary fine-tuning gets under 1%. The failure is optimisation, not capacity, and an explicit intermediate state (running sum) fixes it (d17). So explicit intermediate state is the lever.
- Reasoning models (2025) collapse on long exact procedures about N=8-10 in Hanoi (d18); a rebuttal attributes much to output-length limits and says a program-writing prompt restores accuracy (d19). Not settled. No equal-token frontier multiplication result with code or scratch trace (GAPS 2, open).

**Internal representations (open 6-8B models).**
- Linear: truth (LLaMA-2-13B), space and time (Llama-2), function vectors (GPT-J 76.2 vs 32.3 with shuffled labels).
- Nonlinear or geometric: circles for days (Llama 3 8B 29/49), months (143/144); helices for numbers (Llama 3.1 8B 98.0% addition). GPT-2 has the structure but cannot use it.
- Algorithmic: Fourier modular addition (P=113).
- Additive relation updates only for one-to-one relations (d23).
- SAEs: positive on small Pythia models, but metrics do not separate trained from random (0.87 vs 0.79 AUC), and probes do not beat the baseline.
- Hosted-API models (our case) cannot be steered or probed this way. Interpretability results are background, not tools.

**Language and morphology.** ChatGPT (2023) on nonce-word inflection: English acc@5 58.4-82.8 against 94.6-100 for rule learners; often returns a real word (d14). No irregular-only breakdown.

**Context and memory.** Instruction split over turns costs 39% on average (about 90% to 65%); the dominant loss is unreliability from early assumptions (d20). Recap (restating all information) and snowball (restating each turn) recover part (GPT-4o 59.1 to 76.6 / 65.3; the paper's snowball recovery is 15-20% of the lost accuracy). External memory was not tested. This is not strict catastrophic interference (a weight effect) but the nearest agent-level analogue.

**What changed behaviour, ranked by measured size.**
1. Prompt structure (decomposition): +83 points on SCAN length (d12).
2. Training on task families (MLC) and more composed examples: +87 points (1.2 to 88.4 with 32 composed examples).
3. Explicit intermediate state (running sum or code): 1% to 99-100% on small trained models.
4. Restating information across turns: +6 to +17 points on GPT-4o.
5. Variance: seed SD 6-8 points can erase scaffold gains in small tests.

---

## 7. What our agent should take

The subfield is mostly background (it describes the model). Items below are the places where it points at a schema part. Status: [E] established, [S] single source, [C] contested. Evidence ids from evidence_*.jsonl; claim ids from claims.jsonl.

### Add now (established)

| # | Take | Schema part | Status | Evidence | Why |
|---|---|---|---|---|---|
| T1 | A pass on an in-distribution or visibly similar item is no evidence of general success. Generalisation must be tested on held-out compositions, new combinations of known parts. | G3 | [E] | a12, c01, c02, b06, d03, K05, K06 | Near-perfect random-split scores (99.8%) sat beside 1.2% on new compositions across three groups. This already matches G3; the new support is stronger numbers. |
| T2 | Report hard subsets separately in any benchmark of the scaffold (irregular, rare, deep, longer than seen). Aggregates hide them. | G7 (evaluation) | [E] | b01, d02, a12, b19 | 95.1% overall vs 28.6% on irregulars; substitutivity 0.80 equal vs 0.60 rare primitive. |
| T3 | Judge arms on 3+ samples per item, paired by item, with clustered errors. A seed SD of 6-8 points can swamp a scaffold effect. | G7 | [E] for the variance; [S] for the formulas | c02, d21, K06, K24 | Needed to make every test below readable. K=4 halves variance in Miller's example. |
| T4 | When a task needs a long exact trace, do the computation in code rather than in prose. Do not trust a correct final answer without checking intermediate steps. | G2, G10 | [S] but consistent with G10 | b07, d05, d17, d19, K08 | 82.3% of correct 4x2 answers had a graph error; explicit state fixes small models. Hanoi cause disputed, so the code route is a design choice, not a measured frontier gain. |
| T5 | Do not accept similarity-based analogy as proof. O7 mappings are checked by code with input terms excluded. | O7 | [E] | b09, c07, d07, d23, K09, K25 | 93% of nearest neighbours are the input word; additive updates work only for one-to-one relations. |
| T6 | A fancy added representation must beat the plain baseline at equal cost. SAE scores did not separate trained from random; SAE probes did not beat logistic regression. | G7 | [E] | b13, b14, c20, c21, d06, K15 | Parallel to our rule that every schema element pays for itself. |

### Test first (not yet added)

| # | Take | Schema part | Status | Evidence | What blocks adding |
|---|---|---|---|---|---|
| T7 | Decompose-then-solve step with retrieved exemplars for held-out compositional items (an in-context version of MLC plus least-to-most). | O3 (and S3) | [S] for frozen current models; [E] for 2022 Codex | d12, d13, K21 | Only 2022 models measured; token cost at equal budget unknown. |
| T8 | Restate the full current state at each step instead of relying on earlier turns (recap/snowball). | S1/S5 (state line), memory | [S] | d20, K23 | One paper, simulated users; scaffold already uses fresh contexts, so effect may already be captured. |
| T9 | External note store versus in-context history on long sessions (agent analogue of interference). | memory | [S] | a19, b15, d20, K17 | No measured agent-level result; EWC is a weight-level fix. |
| T10 | A short in-context "task summary" before a task, as a prompt analogue of a function vector. | S2 or S1 | [S]; untested | c16, d15, d16, K12, K26 | No prompt-text control exists in the vector papers. |
| T11 | Code-checked intermediate state versus final-answer-only checking at equal tokens, on deep tasks. | S4, G10 | [S] | d17, d19, b07, K08, K22 | Frontier equal-token result missing. |
| T12 | Per-item sampling K = 4-6 as default for scaffold comparisons. | G7 | [S] | d21, K24 | Cost; needed anyway. |
| T13 | Check any "phase" or "stage" seen in agent logs against the order of prompts. | S9 (look back) | [E] as a warning | a03, a24, K02 | Only a caution, no measured agent effect. |
| T14 | Dedicated check for date and calendar arithmetic in the scaffold (circular features, helices). | S4 | [S]; weak link | b11, d22, K11 | Helix and circle evidence is on 6-8B open models and not on calendar tasks. |

---

## 8. Concrete tests on our bench

All tests use both arms at equal total tokens (setup counted, per G7), the same items, 4-6 samples per item, paired differences with clustered errors (d21). "Plain" means the plain model with no scaffold.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| B1 Held-out composition | Items built from known parts with new combinations (a SCAN-like or COGS-like synthetic set plus our own puzzles with a new combination), versus random-split items of the same family | Plain; plain + decompose-then-solve (O3); decompose + retrieved exemplars | Exact-match on held-out compositions; the gap between random-split and held-out accuracy | Decomposition raises held-out accuracy by 10 or more points on weaker models; the gap closes. On a strong 2026 model the gap may already be small (unmeasured). |
| B2 In-context MLC | Held-out composition with invented vocabularies | Plain few-shot (k exemplars) vs exemplars drawn from many different small task families (same token count) | Held-out exact match | Several task families beat one family by a few points; the gain should come from variety. |
| B3 Deep exact procedure | Long multiplication (4x4, 5x5), long Hanoi (N=8-12), long counting | Plain reasoning; reasoning with program execution; reasoning with code-checked intermediate state | Final accuracy; fraction of correct answers with an error in the trace | Code arms win at larger sizes; plain wins or ties at small sizes (G11). |
| B4 Multi-turn restatement | Tasks sharded over turns (as Laban et al.) | Plain history; recap of all prior information; scaffold state line; external note store | Accuracy against single-turn upper bound | Restatement recovers 6-17 points (d20); external store at least matches it. |
| B5 Hard-subset reporting | Existing bench items split into hard and easy subsets (rare, deep, long) | Same arms as in other tests | Accuracy per subset | Aggregate gains hide subset losses; this is measured per subset, no new arm. |
| B6 Analogy mapping | Analogy items (O7) with distractors that are near neighbours of the input | Similarity-based mapping vs mapping with a code-checked step excluding input terms | Correct mapping rate | Code-checked mapping wins on many-to-many relations. |
| B7 Task summary | In-context task items (antonym, country-capital, conflicting tasks) | Zero-shot; one-line task summary; shuffled-label exemplars; full exemplars | Accuracy | Summary closes part of the zero-shot to few-shot gap (unmeasured). |
| B8 Seed variance | Any test above | Repeat the same arm 10 times on 100 items | SD of arm mean, and rank stability of arms | Establishes how many samples per item are needed; expected SD 3-8 points on small sets. |
| B9 Calendar arithmetic | Weekday and month arithmetic (mod 7, mod 12) with large offsets | Plain; code-computed; plain with written step | Accuracy | Plain is mostly right on current frontier models; code is not needed. This test checks that. |

---

## 9. What does not transfer, and why

- **Weight-level interventions** (function vectors, activation addition, representation engineering, SAEs, EWC, MLC training, auxiliary losses). Our agent calls a frozen API model. We cannot steer, probe or train. Only the prompt-level analogues can be tried.
- **Small synthetic grammars** (SCAN, COGS, PCFG SET). They isolate composition but are tiny. 99% on SCAN with prompts does not predict real-world composition.
- **2018-2023 models.** SCAN and COGS trained nets, Faith and Fate (ChatGPT, GPT-4 without tools), and Codex-era prompting results are not frontier reasoning models with tools.
- **Toy superposition.** Synthetic independent features; real features are correlated, and only one paper shows a real-LLM structure (circles, Engels).
- **Probing and steering numbers on 6-8B open models.** Not shown on frontier models.
- **Human developmental data** (child past-tense errors, infant rule learning). They test whether nets match children, not whether scaffolds help.
- **Past-tense debate.** The rule-versus-memory question has no schema content. The one lesson is T2: report irregular and rare subsets.
- **Catastrophic interference.** A weight-update property. A frozen model has none. The nearest analogue (context overwriting) is measured only by Laban et al., and is a different mechanism.
- **Adversarial link (K20).** Superposition and adversarial vulnerability is a theory link; latent adversarial training is a training-time method.

---

## 10. Open questions

1. Do 2025-2026 frontier and reasoning models, with and without tools, still fail SCAN add-jump, COGS and depth splits? What are the accuracies? (GAPS 1)
2. How much of multiplication decay is removed by code or scratch trace at equal tokens in current models? (GAPS 2)
3. Does placing compositional exemplars from many small tasks in the prompt improve held-out composition for a frozen model, and at what token cost? (GAPS 3)
4. How many samples per item make scaffold arms rank stably when seed SD is 6-8 points? (GAPS 4)
5. Does a prompt-level task summary substitute for a function vector? (GAPS 5)
6. What did Rumelhart and McClelland 1986 report for test performance, and what did Plunkett and Marchman 1991 and Hare and Elman report for the U-shape with fixed vocabulary? (GAPS 6)
7. Is the rule/storage split visible in LLMs on nonce irregular words? (GAPS 7)
8. Do the linear-analogy structures in LLM hidden states hold beyond one-to-one relations? (GAPS 8)
9. Do circular and helical features occur in frontier models and affect calendar or date arithmetic? (GAPS 9)
10. Does an external memory store reduce context-overwrite loss in multi-turn agents at equal tokens? (GAPS 10)
11. Can SAE or any interpretability metric be validated against a random-network control as a standard? (Heap)
12. Does the Fodor and Pylyshyn argument predict anything beyond what the empirical failure of unstructured prompts already shows?

---

## 11. Sources

[V] = opened this run (page or PDF text read). [M] = snippet, abstract or secondhand only.

**Founding and critique**
- [M] Rumelhart and McClelland (1986), On learning the past tenses of English verbs. https://web.stanford.edu/class/psych209/Readings/ (a05)
- [V] Pinker and Prince (1988), On language and connectionism. http://www.cs.ox.ac.uk/ieg/e-library/sources/pinker_conn.pdf (a01-a04, a24, d01)
- [V] Pinker, Ullman, McClelland, Patterson (2002), The past and future of the past tense. https://sites.socsci.uci.edu/~lpearl/courses/readings/PinkerUllmanMcClellandPatterson-Past%20Tense.pdf (a06)
- [V] Smolensky (1988), On the proper treatment of connectionism. https://home.csulb.edu/~cwallis/382/readings/482/smolensky.proper.treat.pdf (a07, a08, a25)
- [M] Fodor and Pylyshyn (1988), Connectionism and cognitive architecture. https://doi.org/10.1016/0010-0277(88)90031-5 (a11, b16)
- [M] Marcus (2001), The Algebraic Mind. https://doi.org/10.7551/mitpress/1187.001.0001 (b17, c24)
- [V] Marcus, Vijayan, Bandi Rao, Vishton (1999), Rule learning by seven-month-old infants. https://archive.illc.uva.nl/LaCo/CLAS/clc14/papers/marcus_etal98science.pdf (a09)
- [M] Seidenberg and Elman (1999), Elman (1999), replies in Science. https://www.science.org/doi/10.1126/science.283.5398.77 (a10)
- [V] Marcus (2018), Deep learning: a critical appraisal. https://arxiv.org/abs/1801.00631 (a13)
- [M] Rumelhart, Hinton, Williams (1986), Learning representations by back-propagating errors. https://www.cs.toronto.edu/~hinton/absps/naturebp.pdf (a21; image scan)
- [M] Elman (1990), Finding structure in time. https://crl.ucsd.edu/~elman/Papers/fsit.pdf (a22)
- [M] Hinton (1986), Learning distributed representations of concepts. https://www.cogsci.ucsd.edu/~ajyu/Teaching/Cogs202_sp12/Readings/hinton86.pdf (a23)
- [M] McCloskey and Cohen (1989), Catastrophic interference. https://doi.org/10.1016/S0079-7421(08)60536-8 (a20)
- [V] Thomas and McClelland (2008), chapter on connectionist models. https://stanford.edu/~jlmcc/papers/ThomasMcCIPCambEncy.pdf (d25)
- [V] Rogers, Rakison, McClelland (2004), U-shaped curves in PDP networks. https://stanford.edu/~jlmcc/papers/RogersRakisonMcCIP.pdf (d26)

**Language and systematicity**
- [V] Kirov and Cotterell (2018), RNNs in linguistic theory. https://arxiv.org/abs/1807.04783 (b01-b03, b25, c05, d02)
- [V] Lake and Baroni (2018), Generalization without systematicity. https://arxiv.org/abs/1711.00350 (a12, b04, b18, c01, d03)
- [V] Lake and Baroni (2023), Human-like systematic generalization through a meta-learning neural network. https://www.nature.com/articles/s41586-023-06668-3 (b05, b24, d04; c25 superseded)
- [V] Kim and Linzen (2020), COGS. https://arxiv.org/abs/2010.05465 (c02)
- [V] Hupkes et al. (2020), Compositionality decomposed. https://arxiv.org/abs/1908.08351 (b06, b19, c03)
- [V] McCoy, Linzen, Dunbar, Smolensky (2019), RNNs implicitly implement tensor-product representations. https://arxiv.org/abs/1812.08718 (b08, c06)
- [V] Zhou et al. (2023), Least-to-most prompting. https://arxiv.org/abs/2205.10625 (d12)
- [V] Drozdov et al. (2022), Compositional semantic parsing with LLMs. https://arxiv.org/abs/2209.15003 (d13)
- [V] Weissweiler et al. (2023), Counting the bugs in ChatGPT's wugs. https://arxiv.org/abs/2310.15113 (d14)
- [V] Dziri et al. (2023), Faith and Fate. https://arxiv.org/abs/2305.18654 (b07, c04, d05)

**Embeddings and analogy**
- [V] Mikolov et al. (2013), Efficient estimation of word representations. https://arxiv.org/abs/1301.3781 (a14, d11, d24)
- [V] Linzen (2016), Issues in evaluating semantic spaces using word analogies. https://arxiv.org/abs/1606.07736 (b09, c07, d07)
- [V] Merullo, Eickhoff, Pavlick (2024), LMs implement simple word2vec-style vector arithmetic. https://arxiv.org/abs/2305.16130 (d23)

**Representation, interpretability**
- [V] Elhage et al. (2022), Toy models of superposition. https://transformer-circuits.pub/2022/toy_model/index.html and https://arxiv.org/abs/2209.10652 (a15, b10, b23, c08)
- [V] Scherlis et al. (2022), Polysemanticity and capacity. https://arxiv.org/abs/2210.01892 (c09)
- [V] Cunningham et al. (2023), Sparse autoencoders. https://arxiv.org/abs/2309.08600 (a16)
- [V] Gao et al. (2024), Scaling and evaluating sparse autoencoders. https://arxiv.org/abs/2406.04093 (c19)
- [V] Heap et al. (2025), Automated interpretability metrics do not distinguish trained and random transformers. https://arxiv.org/abs/2501.17727 (b14, b22, c20, d06)
- [V] Kantamneni et al. (2025), Are SAEs useful? https://arxiv.org/abs/2502.16681 (b13, b21, c21)
- [V] Engels et al. (2024/2025), Not all language model features are one-dimensionally linear. https://arxiv.org/abs/2405.14860 (a17, b11, c13, d09)
- [V] Kantamneni and Tegmark (2025), Language models use trigonometry to do addition. https://arxiv.org/abs/2502.00873 (d22)
- [V] Li et al. (2023), Emergent world representations (Othello-GPT). https://arxiv.org/abs/2210.13382 (c10, d10)
- [V] Nanda et al. (2023), Progress measures for grokking. https://arxiv.org/abs/2301.05217 (b12, b20, c11, d08)
- [V] Park, Choe, Veitch (2023), The linear representation hypothesis. https://arxiv.org/abs/2311.03658 (a18, c12)
- [V] Marks and Tegmark (2024), The geometry of truth. https://arxiv.org/abs/2310.06824 (c14)
- [V] Gurnee and Tegmark (2024), Language models represent space and time. https://arxiv.org/abs/2310.02207 (c15)
- [V] Todd et al. (2024), Function vectors in LLMs. https://arxiv.org/abs/2310.15213 (c16, d15)
- [V] Hendel, Geva, Globerson (2023), In-context learning creates task vectors. https://arxiv.org/abs/2310.15916 (d16)
- [V] Turner et al. (2024), Activation addition. https://arxiv.org/abs/2308.10248 (c17)
- [V] Zou et al. (2023), Representation engineering. https://arxiv.org/abs/2310.01405 (c18)
- [V] Casper et al. (2025), Latent adversarial training. https://arxiv.org/abs/2403.05030 (c23)
- [V] Kirkpatrick et al. (2017), Overcoming catastrophic forgetting. https://arxiv.org/abs/1612.00796 (a19, b15, c22)

**Frontier-model behaviour and method**
- [V] Bai et al. (2025), Why can't transformers learn multiplication? https://arxiv.org/abs/2510.00184 (d17)
- [V] Shojaee et al. (2025), The illusion of thinking. https://arxiv.org/abs/2506.06941 (d18)
- [V] Lawsen (2025), The illusion of the illusion of thinking. https://arxiv.org/abs/2506.09250 (d19)
- [V] Laban et al. (2025), LLMs get lost in multi-turn conversation. https://arxiv.org/abs/2505.06120 (d20)
- [V] Miller (2024), Adding error bars to evals. https://arxiv.org/abs/2411.00640 (d21)

*Independence note.* Several lines are one paper counted more than once (Elhage a15/b10/c08/b23; Engels a17/b11/c13; Heap b14/c20/b22; Kantamneni b13/b21/c21; Lake and Baroni 2018 a12/b04/b18/c01). The status marks above count papers, not lines. Tests recorded for the numbers: ten were re-opened and confirmed in critique.md (d01-d10).

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 8 established claims: 7 confirmed as written, 1 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **D06.03-K21** (reworded: the sources support less). Numbers verified (SCAN length 99.7 vs 16.7 standard vs 16.2 CoT with 14 exemplars; dynamic L2M 99.2% on COGS), but the inference that Lake and Baroni's trained-net failure is 'a training-regime effect removable by prompt structure' is not shown: a pretrained frozen Codex model differs from the trained-from-scratch nets, and both papers are the same Google team. Corrected claim: A frozen code-davinci-002 with a decompose-then-solve prompt and 14 exemplars gets SCAN length split to 99.7% (standard prompting 16.7%, CoT 16.2%), and dynamic least-to-most with retrieved exemplars reaches 99.2% on COGS (Zhou et al. 2023; Drozdov et al. 2022, same research group). So the SCAN/COGS failure of trained-from-scratch nets does not carry over to a large pretrained LLM with structured prompting; this does not show the original failure was only a training-regime effect. Tested only on 2022 Codex models.
- **D06.03-K05** (now single-source: only one opened source, code check).
