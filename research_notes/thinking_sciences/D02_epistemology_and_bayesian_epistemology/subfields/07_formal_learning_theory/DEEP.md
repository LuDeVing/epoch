# Formal learning theory: deep document

*Subfield D02.07. Key works: Gold (1967), Angluin (1980), Kelly (1996), Kleinberg and Mullainathan (2024). Relevance to our agent: background only. Ids a01-d19 refer to evidence_a-d.jsonl in this folder. Ids K01-K30 refer to claims.jsonl.*

*Honest summary: this is a theory field. Almost nothing in it has been measured on language models. No number in sections 3 and 6 tests "convergence to the truth" itself. The nearest empirical work is rule induction with a checker, and that gives the only design lessons.*

## 1. What it is

Formal learning theory asks: given a stream of evidence, can a procedure settle on the right answer, and under what conditions? It treats inquiry as a game between a method and the world. The method sees data one item at a time and guesses after each. Success is a property of the whole infinite run, not of one guess.

Four ideas matter.

- **Identification in the limit** (Gold 1967). The learner sees an endless stream from a target in a known class and guesses after each item. It succeeds if from some finite time on every guess is right. It need not know when it has converged. [a01, a05, K01]
- **Presentations.** "Text" means positive examples only. "Informant" means positive and negative examples. A class can be learnable from one and not the other. [a02]
- **Mind changes (retractions).** The number of times a learner switches its answer. Kelly's school treats this as the cost to minimise. [a06, a10, K04]
- **Generation in the limit** (Kleinberg and Mullainathan 2024). A weaker goal: do not name the target, only output new valid items from it. This grew into a large 2024-2026 literature because it resembles what a language model does. [a11, K05]

The field also covers how reliable methods relate to Bayesian updating (Earman's conjecture) and what "simple" means for truth-finding (Ockham). [a07, a09]

Why it is background for us. Our agent works on one item with a finite token budget. The theory is about infinite streams. A limit guarantee says nothing about the first 20 examples (section 9).

## 2. History and theories in depth

### 2.1 Gold 1967 (primary text not opened; read through secondary sources)

Gold, "Language identification in the limit", Information and Control 10(5), 447-474. [a26, d17: [M]]

- Setup: a class of languages is known. One is the target. The learner sees text or an informant.
- Negative result: no class that contains all finite languages and at least one infinite language is identifiable from text. So regular, context-free and context-sensitive languages are not learnable from positive text alone. [a02, K01]
- Positive result: with an informant, all context-sensitive languages become identifiable (Pullum's summary). [a02]
- Toy case: the class "all strings except one" is identifiable from text. Add the full set V* and it breaks. [a01]

Pullum lists six escapes: restrict the class; allow indirect negative evidence; use non-settling success criteria (Feldman 1972, Wharton 1974: the whole class of recursively enumerable languages becomes learnable under their weaker criteria); allow probabilistic presentation; allow a helpful teacher; allow approximation (PAC, Valiant 1984). [a03, a04]

### 2.2 Angluin 1980 (not opened)

Exact condition for identification from text: a collection is identifiable iff for every language L_i there is a finite tell-tale set T_i inside L_i such that no language L_j in the collection with T_i inside L_j is a proper subset of L_i. A weak version allows finite misses. Both are stated in Kalavasis et al. (Definitions 2.2 and 3.7). [d16, K29]

Kleinberg and Wei (2025) restate this topologically: identification in the full-enumeration model is possible iff the collection is countable and an associated space has the TD separation property. [a17, c21, K02]

### 2.3 Kelly 1996 and the CMU school (book not opened; Kelly 2010 and SEP opened)

- Kelly, "The Logic of Reliable Inquiry" (1996), is the book-length treatment. [a28: [M]]
- Hypotheses are classed by what finite data can do: verifiable (some finite data entails it if true), refutable (finite data falsifies it if false), decidable (both). [a05]
- Convergence in the limit is weak. It allows any finite number of retractions, for example a 1000-sample delay before reverting to a sane rule. So convergence alone cannot single out simple theories. [a08, K03]
- Putnam (1965): machines allowed n+1 retractions compute strictly more than machines allowed n. [a10]
- **Mind-change bounds.** A problem is solvable with at most n mind changes iff stripping verifiable hypotheses (a simplicity ranking) empties the set after n stages. The raven generalisation and the green projection rule need at most 1 change. Grue-like rules need 2 or more. Conservation-law inference needs at most n changes for n particles. [a06, b12, d15]
- **Ockham efficiency theorem.** Under total ordering by empirical precedence and unique effect states, these are equivalent: the method is always normally Ockham; it is retraction-efficient; it is retraction-time efficient (Kelly 2010, Theorem 1). [a09, b13] Meaning: simple-first is not guaranteed to be true. It is guaranteed to give the fewest worst-case retractions on the way to truth. Genin and Kelly (2015, 2019): avoiding conjecture cycles implies the Ockham principle for separable problems. [b13]
- **Criticism.** Salmon (1991): long-run convergence is consistent with any crazy short-run behaviour. Some cognitive architectures cannot be told a priori from the data. The framework gives hypothetical, not categorical, imperatives: "if you want truth, do X". [b15, K03]

### 2.4 Earman's conjecture

If any reliable method exists, a reliable Bayesian updater exists. Juhl (1997) proved it only for two possible evidence items. SEP still lists the general case open. The search for newer results was thin because of rate limits. [a07, b14, d15, K23]

### 2.5 Generation in the limit (2024-2026)

Start: Kleinberg and Mullainathan (2024). [a11, b01, c01, d01, K05]

- Setting: a countable list of candidate languages. An adversary picks one (K) and enumerates it, with repeats allowed. After each string the algorithm outputs a string it claims is in K and not yet shown.
- Main theorem: for every countable collection there is an algorithm that from some finite time on outputs only new valid strings. It needs only a black box answering "is w in L_i". No probabilities.
- Identification can be impossible for the same collection. Example: C = {all strings, even-length strings}. Any finite set of even-length strings leaves the guess ambiguous, so identification has no fixed bound. [d01]
- For a finite collection there is a fixed bound t(C) = m+1 (m = largest finite mutual intersection over sub-collections). [d01, K25]
- Two named problems: **validity** (only valid outputs) and **breadth** (cover all of K). The algorithm gets validity by shrinking its output set, so breadth is lost. The authors liken early over-generation to hallucination and later shrinking to mode collapse. [a12, b02, c02, K06]

Follow-ups:

- **Uniform and non-uniform generation.** Every countable collection admits non-uniform generation. Membership queries alone fail even for two languages (Theorem 2, Charikar and Pabbaraju). A countable collection of regular languages cannot be uniformly generated with membership queries (Theorem 3). [a13, b03, c04]
- Uniform generation is characterised by finite Closure dimension (Li, Raman, Tewari). Generatability and predictability (PAC, online) are related but different. [b04, c05, K08]
- **Breadth.** Generation with exact breadth is possible iff the collection is identifiable. Approximate breadth is possible for more collections. In the statistical setting (random samples), consistent generation with breadth is impossible for most collections: any learner, with probability at least 1/3, outputs wrong indices infinitely often (strengthens Angluin 1988). [a14, b07, c03, c06, K07]
- **Density.** Breadth as density of output in K. Kleinberg and Wei got a positive lower density (constant 1/8 per the follow-up and b09; the first abstract says only "strictly positive density"), then a tight 1/2 with partial enumeration, matching the upper bound. [a15, a16, b09, b10, c08] Strauss et al. (2026) recast it as precision-recall and allow infinitely many errors if their frequency goes to zero. [a19]
- **Local breadth (2026).** Lower Banach density can be forced to 0 for some countable classes of infinite rank. Finite rank gives at least 1/2, optimal. In dimension d >= 2, a guarantee on one known language costs elsewhere: x + y <= 1/2. Every optimum value b(K) in [0, 1/2] occurs. [d02, d03, K26]
- **Representative generation.** Outputs must mirror groups in the data. Possible for countably infinite classes under conditions (group closure dimension). [b08]
- **Noise.** Finitely many wrong examples are largely harmless for finite and countable classes. One noisy string still separates noisy from noise-free generation for unions. [b05, a18, b06, c07, d04, d05, K09]
- **Stability and certifiability** (Mansouri et al. 2026): output set eventually fixed; generator can tell from its data that its output is valid. Erasing pattern languages are stably generatable but not uniformly. [a20]
- **Privacy.** An epsilon-DP algorithm generates in the limit from any countable collection. Sample bound n <= d + O((k/epsilon) log(1/delta)) with probability 1-delta. No DP algorithm can identify. [a21, K12]
- **Safety.** Safe language identification is impossible (Theorem 3.1); safe generation is at least as hard as identification; LDIFF-EMPTY undecidable (Theorem 6.1). [a24]
- **Complexity.** Generation in the limit is computable but not feasible: uniform generation for finite families of regular languages needs doubly exponential resources; also infeasible for context-free and nonerasing pattern languages. [b11, K10]
- **Traces.** Annotating strings with computational traces (like chain-of-thought or code comments) restores identification in the limit. With perfect traces of the accepting machine all recursively enumerable languages become identifiable. Corruption tolerance depends on the machine: DFA tolerates 0.999 corruption, DPDA needs a vanishing rate, Turing machine bounded errors. [a22, d06, K11]
- **List identification.** Letting the learner output a list of guesses relaxes Gold. [b23: snippet only]
- **Learning algorithms in the limit** (Papazov and Flammarion 2025): total recursive functions are not learnable from input-output pairs alone; time-bound observations or policy trajectories help. No computable or polynomial-mass characteristic sets for linear-time functions even with trajectories. [a23, b21]

### 2.6 Hallucination theory (nearby, not Gold)

- Kalai and Vempala (STOC 2024): a calibrated LM must hallucinate on arbitrary facts at a rate near the fraction of facts seen exactly once (Good-Turing). Bound: hallucination rate >= MF - miscalibration - 300 sqrt(|Facts|/|Possible hallucinations|) - 7/sqrt(n). The authors say it does not apply to facts seen repeatedly or systematic facts such as arithmetic, and post-training can reduce hallucination at the price of calibration. [b16, c09, c27, K13]
- Xu, Jain and Kankanhalli (2024): by diagonalisation, for any computably enumerable set of LLMs there is a computable ground truth they all fail on. Proof-level; does not constrain a scaffold with external verifiers. [c10, K14]
- Kalai, Nachum, Vempala and Zhang (2025): hallucination as binary-classification error in pretraining, kept alive by benchmarks that reward guessing. Abstract only. [d14]

## 3. Core findings with exact numbers

Status: [E] established, [S] single-source, [C] contested. "Theorem" rows rest on secondary readings for Gold, Angluin and Kelly.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Text-only identification fails for any class with all finite languages plus one infinite | Theorem | Gold 1967 via a01, a02 | [E] (primary unopened) |
| Informant makes all context-sensitive languages identifiable | Theorem | a02 | [E] |
| Angluin tell-tale condition characterises text identifiability | Theorem | d16, a17 | [E] |
| Convergence allows any finite number of retractions | 1000-sample delay still converges | Kelly 2010, a08 | [E] |
| Ockham simple-first is retraction-optimal | Theorem 1; green rule 1 change, grue 2+, n particles n changes | a09, a06, d15 | [E] |
| Earman's conjecture proved only for 2 evidence items | Juhl 1997 | a07, d15 | [E] that it is open |
| Generation in the limit possible for every countable class | Theorem | a11, b01 | [E] |
| Finite class has a fixed generation bound; identification does not | t(C) = m+1; counter-example {all strings, even-length} | d01 | [E] |
| Validity-breadth trade-off; tight lower density | 1/8 then tight 1/2 | a15, a16, b09, b10 | [E] |
| Local breadth can be 0 for infinite-rank classes | finite rank >= 1/2; x+y <= 1/2 in d >= 2 | d02, d03 | [S] one group |
| Exact breadth iff identifiable | Theorem | a14 | [E] |
| Statistical generation with breadth impossible for most classes | prob >= 1/3 wrong infinitely often | b07 | [E] |
| Finite noise mostly harmless; one string separates unions | 1 noisy string | a18, b05, d04 | [E] |
| Uniform generation iff finite closure dimension | Theorem | b04 | [E] |
| Generation computable but not feasible | doubly exponential, finite regular families | b11 | [S] |
| Privacy free for generation | n <= d + O((k/eps) log(1/delta)) | a21 | [S] |
| Safe generation at least as hard as identification | Thm 3.1 | a24 | [S] |
| Traces restore identification | DFA tolerates 0.999 corruption; DPDA vanishing; TM bounded | d06, a22 | [E] theory; no LLM test |
| Calibrated LM hallucination near singleton-fact rate | MF - miscalibration - 300 sqrt(...) - 7/sqrt(n) | c09 | [E] |
| ACRE with propose-select-refine | task accuracy 28.0 to 59.0 (T=3, N=5); raw 64.0 (IO) to 82.5 | Qiu et al., c11 | [C] |
| MiniSCAN | task accuracy 0.0 to 46.0 (T=3, N=1 cell) | c11, corrected by critique | [C] |
| MiniARC | raw 33.1 (IO) to 18.7 (T=3, N=5), worse | c11 | [S] |
| ARC 100-task subset, GPT-4, top-1 | 17% direct; 23% program only; 30% summarised hypotheses; 33% human-selected; 45% human-written; Icecuber DSL 43% | Wang et al., c12 | [S] |
| 1D-ARC | 39.6 direct, 61.1 program, 73.1 full | c12 | [S] |
| SyGuS, 89 tasks | 94.3 full vs CrossBeam 74.8 | c12 | [S] |
| Hypothesis generation is the bottleneck | correct hypothesis for 49 of 100 tasks; 28 of 30 solved had one before summarising | c12 | [S] |
| More hypotheses and programs help | GPT-3.5 27% with 128 programs; 71.3% at 16 hypotheses x 4 programs (their set) | c24 | [S] |
| LM as rule follower collapses | MiniSCAN > 80% to near 0 (c22); ReDis base follower: ACRE 0.73 to 0.08, MiniSCAN 0.45 to 0.01, 1D-ARC 0.53 to 0.12 | c22, d10 | [E] |
| 2025 models: refinement not better than implicit induction | Gemini-2.5-Flash 39.06 vs 43.81; GPT-4.1 33.25 vs 32.41; Claude-3.5-Haiku 31.63 vs 31.53 | SIRBench-V1, d09 | [E] as counter-result |
| SIRBench-V1 big drops | Gemini-2.5-Flash DNA translation 30.64 to 11.72; table inference 87.09 to 32.06 (explicit vs implicit) | d09 | [S] |
| ARC out of 800 tasks, flattened grids | text-davinci-003 85; gpt-4-0613 77; davinci-002 64; PaLM 42; davinci-001 11 | Mirchandani, c13 | [S] |
| Random alphabets | 43.6 average (5 alphabets) vs 52 (Chromebook-word) of 800 | c25 | [S] |
| GPT-4 open QA, abstract tasks | ARCT 0.119; BIG-Bench-F 0.514; Evals-S 0.304; PVR 0.177; RAVEN text 0.410 / symbolic 0.330; ACRE MC 0.272 | Gendron, c14 | [S] older models |
| More examples help | up to about 0.6 at 16 examples (Text-Davinci-3); CoT mixed | c26 | [S] |
| Induction near 1.0 when code applies the function | GPT-4, simple tasks | Cheng, c15 | [S] |
| Noise hurts LLM rule induction | List Functions DeepSeek-V3 43.1 clean, 40.8, 35.3, 30.5 at 10/20/30%; GPT-4o 39.9, 36.9, 31.9, 26.1 | Li et al., d08 | [S] |
| Qiu noise brittleness | 12.5, 25, 50% perturbed; performance fell as noise rose | c23 | [S] |
| Transformers and RNNs fail non-regular tasks | 20,910 models, 15 tasks, success = 90%+ on longer inputs | Deletang, c17 | [E] small from-scratch models |
| GPT-2 small learns impossible languages worse | 5 seeds, 10K test sentences | Kallini, b17, c18 | [E] qualitatively |
| Small GPTs on CFGs: high validity and diversity together | 96-100% on easier grammars; entropy 169 vs 169 bits | Allen-Zhu and Li, d13 | [S] |
| In-context learning converges with many exemplars, brittle to shift | up to 31% gap between related tasks; trees and kNN beat ICL in half the tasks | de Wynter, b20 | [S] |
| Hypothesis length vs quality | Pearson r: all -0.20; List Function -0.31; 1D-ARC -0.25; ACRE +0.17 | ReDis, d11 | [S] correlational |
| Solomonoff-weighted hypotheses on Mini-ARC | Task A 64% vs BMA 48%; Task C 60% vs 64% | d12 | [S] three tasks, no statistics |
| Trained 7-8B student vs teacher with 10 hypotheses | +23.2% (1D-ARC), +2.8% (ACRE), +66.6% (MiniSCAN) relative | ReDis, d10 | [S] training, not scaffold |
| Model attribution is identification in the limit | candidate model count doubles about every 0.5 years (0.28 with multi-dataset fine-tuning) | b19 | [S] |

## 4. Mechanisms and models

### 4.1 Identification by enumeration (Gold)

1. Fix an ordered list of hypotheses H1, H2, ...
2. After each datum, guess the first hypothesis consistent with all data so far.
3. With an informant, if the target is in the list the guess settles on it. The number of changes is at most the number of earlier wrong hypotheses that stay consistent for a while.
4. With text, this fails when one hypothesis is a proper superset of another. The learner locks onto the superset and no positive datum ever contradicts it. That is the tell-tale failure.

Qiu et al. implement this in practice: propose, test on the examples, drop failures, refine. [c11, c28]

### 4.2 Kleinberg-Mullainathan generation (outline only)

1. Keep an ordered list of candidate languages and a membership oracle.
2. After t strings, keep the candidates that contain every string seen so far.
3. Among consistent candidates, choose one that is a subset of the other consistent candidates considered so far, so that once the true language is reached the choice sits inside it.
4. Output an unseen string from the chosen candidate.
5. Validity comes from staying inside the narrowest consistent candidate. That shrinks the output set, which is the breadth loss.

This is a reader's outline of the described core loop (iterate over candidate representations, refine with each new example [c28]). The exact definition of the chosen candidate is in the paper (a11); do not implement from this outline alone.

### 4.3 Kelly's Ockham method

1. Rank hypotheses by simplicity (number of verifiable-elimination stages needed to reach them). [a06]
2. Output the simplest hypothesis consistent with the data.
3. Switch only when data refutes it. Never switch to something more complex before refutation, and never switch early.
4. Worst-case retractions equal the rank of the true hypothesis. No method does better in the worst case. [a09, b13]

For an LLM agent the equivalent is an ordered candidate list plus "change the answer only on a failing output", which is guardrail G2.

### 4.4 Propose-select-refine (Qiu et al.)

1. Propose N rules in words or code from the examples.
2. A symbolic interpreter applies each rule to the examples. Keep those that match.
3. If none match, show the failures and ask for a refined rule. Repeat up to T iterations.
4. Apply the best rule to the test input, again with the interpreter. [c11]

The filter is an external program. When the LM applied the rules itself, MiniSCAN accuracy fell from over 80% to near 0. [c22]

### 4.5 Hypothesis search (Wang et al.)

1. The model writes many natural-language hypotheses (64 in the ablations).
2. Optionally summarise to a few. This can drop a correct one. [c12]
3. Implement each as Python.
4. Run on the examples; the best passing program answers.
5. Accuracy rises with more hypotheses and programs. [c24]

### 4.6 Mind-change counter

Log answer changes per problem. Compare simplest-first against random order. No LLM has been tested this way. [K30]

### 4.7 Singleton-fact flag (Kalai-Vempala)

Compute the fraction of facts that appear once in a reference corpus. The theory predicts a hallucination floor near that fraction for a calibrated model. For an agent: look up rare facts instead of recalling them. Needs corpus counts we do not have. [c09]

## 5. What holds up

### 5.1 Solid

- The classic theorems (Gold, Angluin, Putnam, Kelly) are proofs, restated by independent groups in 2024-2026. Gold's primary text was not opened; the secondary sources agree. [d16, d17, a01, a02]
- Generation in the limit is restated and extended by several groups (Kleinberg and Mullainathan; Charikar and Pabbaraju; Li, Raman and Tewari; Kalavasis, Mehrotra and Velegkas; Raman and Raman; Bai, Panigrahi and Zhang). Evidence lines overcount: they are repeated entries for few papers (critique).
- LMs cannot reliably apply rules they propose. Qiu et al., ReDis and Li et al. agree: with a symbolic or code executor accuracy recovers; with the LM as applier it collapses. [c22, d10, d08]

### 5.2 What failed or weakened

- **Loop gains are not stable across models.** ACRE 28.0 to 59.0 is from 2023-2024 models. SIRBench-V1 (2025) finds refinement below plain induction for Gemini-2.5-Flash (39.06 vs 43.81), tied for GPT-4.1 (33.25 vs 32.41) and Claude-3.5-Haiku (31.63 vs 31.53). Different task family, so not a strict replication, and token cost was not controlled. Status contested. [d09, K15, K28]
- **MiniARC went down:** raw 33.1 (IO) to 18.7 (T=3, N=5). [c11]
- **MiniSCAN correction.** The 46.0 figure is T=3, N=1. Qiu et al. say N=1 beats N=5 there. [critique]
- **Density constant.** 1/8 then tight 1/2 are the same authors at different versions, not independent. [critique]
- **Cheng et al. vs Qiu et al.** Cheng gets near 1.0 for induction when code applies the function (simple tasks). Qiu finds weak induction on puzzles. It depends on the task and on running the code. [c15]
- **Two "hallucination is inevitable" results rest on different assumptions** (statistical vs diagonalisation). K-V's bound does not apply to repeated facts. [b16, c10]
- **Theory vs feasibility.** Possible in the limit, but doubly exponential in resources for finite regular families. Neither speaks to a bounded-token agent. [b11]

### 5.3 Moderators

- Task type: simple arithmetic and encryption functions are induced well; abstract grids and novel rule systems much less. [c15, c14]
- Number of examples: up to about 0.6 at 16 for Text-Davinci-3. [c26]
- Representation: random alphabets cost about 8 of 800 ARC problems (43.6 vs 52). [c25]
- Noise: List Functions, DeepSeek-V3, 43.1 clean to 40.8, 35.3, 30.5 at 10/20/30%. Consistency with the clean run falls faster than accuracy. [d08]
- DeepSeek-R1: higher accuracy under noise, consistency still unstable; execution-guided diverse sampling kept SRR within 2.1 points under 10% noise. Small test sets, two tasks. [d08, K27]
- Counterfactual bases: DeepSeek-V3 over 90% vs GPT-4o under 10% on base-7/9 arithmetic. [d08]

### 5.4 Interventions

| Intervention | Worked? | Evidence |
|---|---|---|
| External symbolic or code interpreter as filter | Yes | c22, d08, d10 |
| Many hypotheses then execute (ARC) | Yes on GPT-4: 17% to 30-33% | c12 |
| LM self-refine as the filter | No | c11, c22 |
| Summarising hypotheses before coding | Mixed; correct hypothesis lost in 2 of 30 solved cases | c12 |
| Chain-of-thought on abstract tasks | Mixed or none | c26 |
| Hypothesis refinement on 2025 models | Not better than implicit | d09 |
| Fine-tuned student following own rules | Yes (training, not scaffold) | d10 |
| Execution-guided diverse sampling under noise | Yes, small | d08 |
| Simplicity weighting (Solomonoff-style) | Unclear (64 vs 48; 60 vs 64) | d12 |

## 6. Language models

### 6.1 Direct tests of identification or generation in the limit

None. A first arXiv search returned 13 hits, all theory. A second search over about 10 candidate papers found no empirical LLM study. The two 2026 local-breadth papers say they have no experiments. [a25, d18, K24]

### 6.2 Induction and rule application (nearest empirical work)

| Study | Model | Task | Result |
|---|---|---|---|
| Qiu et al. 2024 | GPT-4-class | ACRE | raw 64.0 to 82.5; task 28.0 to 59.0 (T=3, N=5) |
| same | same | MiniSCAN | task 0.0 to 46.0 (T=3, N=1) |
| same | same | MiniARC | raw 33.1 to 18.7 |
| same | same | MiniSCAN, LM applies rules | over 80% to near 0 |
| Wang et al. 2024 | GPT-4 | ARC 100 tasks | 17% to 30% (auto) to 33% (human picks); 45% human-written |
| same | GPT-4 | 1D-ARC | 39.6 to 73.1 |
| same | GPT-4 | SyGuS 89 tasks | 94.3 vs CrossBeam 74.8 |
| Mirchandani et al. 2023 | text-davinci-003 | ARC (800) | 85 solved |
| Gendron et al. 2023 | GPT-4 | abstract tasks | 0.12-0.51 open QA |
| Cheng et al. 2024 | GPT-4 | function induction via code | near 1.0 |
| Li et al. 2025 | DeepSeek-V3, GPT-4o, GPT-4o-mini, R1 | noisy rule induction | see 5.3 |
| Lin et al. 2025 (SIRBench-V1) | Gemini-2.5-Flash, GPT-4.1, Claude-3.5-Haiku | scientific induction, 7 task types | refinement not better than implicit |
| Sadeq et al. 2025 (ReDis) | 7-8B student vs GPT-4o | MiniSCAN, ACRE, 1D-ARC | +66.6%, +2.8%, +23.2% relative to teacher |

What changed results, and by how much:

- External interpreter: near 0 to over 80% on MiniSCAN rule application. [c22]
- Hypothesis search with execution: 17% to 30-33% on ARC. [c12]
- 2023 to 2025 models: the loop's advantage vanished on SIRBench-V1. [d09]
- Rule follower swapped to the base model: ACRE 0.73 to 0.08. [d10]

No matched-token rerun of ACRE, MiniSCAN, List Functions or MiniARC with o-series, Claude thinking or Gemini thinking was found. Second-hand: o1-mini 30.20 and DeepSeek-R1 28.86 on MiniARC (unopened). [d19]

### 6.3 What LMs share with the theory

- The generation authors say the core loop (iterate over candidate representations, refine with each example) is the basic mode of LLM practice, and name hallucination-then-mode-collapse as the analogue. This is a framing, not a measurement. [c28, c02]
- Small GPTs trained on synthetic context-free grammars reach near-perfect validity and high diversity together. This does not test the tradeoff (no strictness sweep). [d13]
- GPT-2 small learns impossible synthetic languages worse than English. 'Impossible' is a linguistic judgement, not a learnability theorem. [c18, K20]
- Transformers and plain RNNs fail non-regular tasks on longer inputs (from-scratch, small). [c17, K19]
- ICL converges across models with many exemplars but is brittle to shift. [b20]

## 7. What our agent should take

Relevance is background. Each item gives schema part, status and evidence ids.

### Add now (established)

1. **Check candidate rules with code, not with the model.** Schema G3, G5, S4. [E]. Evidence c22, d10, d08, c11. Already in the schema; new evidence only adds size: LM-as-applier collapses MiniSCAN from over 80% to near 0 and ACRE from 0.73 to 0.08.
2. **Change an answer only on a failing output.** Schema G2, S5. [E] as theory (a06, a09, b13, d15); no LLM measurement. Already in the schema; no change.
3. **Never cite an asymptotic guarantee as a reason for a method.** Schema G7. [E]. Evidence a08, b15. Limit convergence allows any finite number of retractions.
4. **Memory: record which problem classes depend on rare facts.** Schema S0 and memory class record. [E] as theory (c09, c27), no agent measurement. Cheap to log; nothing goes into SCHEMA.md unless U9 passes.

### Test first

- Simplest-first hypothesis order vs random: S2/S3/S7. [C] (no LLM evidence; r = -0.31, -0.25 only). d11, d12, d15. UNKNOWNS U1.
- Propose-filter-refine vs direct at equal tokens on 2025-26 models: S3/S4. [C]. c11, c12, d09. U2.
- Worked traces with examples: S2. [S] (theory only). d06, a22. U4.
- Tolerant filter for wrong examples: G3/S4. [S]. d08, c23, d05. U5.
- Filter strictness vs coverage in open mode: S7. [S] theory. a12, a16, d02. U6.
- Hold-until-refuted over streams: G2/S5. [S]. a09. U7.
- Fresh-context proposals as the bottleneck: S3/G12. [S]. c12. U8.
- Rare-fact lookup trigger: S0/memory (a lookup trigger, not an abstain, so G6 is untouched). [S]. c09. U9.

## 8. Concrete tests on our bench

All arms get the same total tokens, setup included. At least 60 items per arm, 3 seeds. Report accuracy, answer changes, tokens.

| # | Item type | Arms (equal tokens) | Metric | Expected effect |
|---|---|---|---|---|
| T1 | ARC-like and list-function items | A: same hypotheses, simplest first (shortest program first, code selects). B: random order | final accuracy; answer changes; tokens to first pass | A about 20% fewer changes if ordering matters; null is a real outcome |
| T2 | ACRE, MiniSCAN, List Functions, MiniARC, 1D-ARC | A: direct + k votes. B: N rules executed by code, T refine rounds | held-out accuracy | If SIRBench-V1 holds for our models, B gains under 2 points or loses. If Qiu holds, B gains 10+ on ACRE and MiniSCAN |
| T3 | Same items | A: code applies rules. B: model applies the same rules | accuracy | A far above B (0.45 vs 0.01 on MiniSCAN in ReDis) |
| T4 | Items with 0, 1, 5 wrong examples (about 0/10/20%) | A: strict fit. B: fit allowing k misses | accuracy; consistency with clean run | B limits the drop (baseline clean 43.1 to 30.5 at 30% noise) |
| T5 | Toy-grammar generation with a validity checker | three filter strictness levels | validity rate; distinct coverage | Monotone validity-breadth curve if theory shows; a flat curve is also a result |
| T6 | String-transform induction | A: examples only. B: examples plus a worked trace | accuracy | B higher by 5+ points if trace theory transfers |
| T7 | Closed-book QA with fact-frequency labels | A: answer. B: lookup on rare facts | hallucination rate vs singleton fraction | rate tracks singleton fraction; lookup cuts it |
| T8 | Streams of 20-50 items from one rule family | A: hold until refuted. B: re-propose each item | answer changes; accuracy | A fewer changes, accuracy equal |

## 9. What does not transfer, and why

- **Infinite streams.** Every guarantee says "from some finite time on". Our agent has a token budget on one item. t(C) = m+1 is finite only for finite collections, and Kleinberg and Wei say their algorithms are not finite-sample procedures. [d01, d02]
- **No bound on retractions** in the limit criterion. [a08]
- **Adversary.** Theorems assume a worst-case enumeration. Benchmarks are not adversarial.
- **Known hypothesis space.** Theory fixes a countable class in advance. Our tasks do not come with one.
- **Language models are not the learners.** Transformer results are for from-scratch small models (Deletang 20,910 models; Kallini GPT-2 small). Frontier models with tools are different.
- **Hallucination theorems.** Xu et al. does not constrain a scaffold with external verifiers. Kalai-Vempala concerns arbitrary rare facts, not rules. [c10, c09]
- **Complexity barriers** (doubly exponential for finite regular families) say little about typical tasks. [b11]
- **Privacy and safety results** are not relevant to a single-agent reasoning scaffold.
- **The loop is not Gold.** Propose-test-refine looks like identification by enumeration, but the proposer is an LM with its own bias and the checker sees only finite examples. The guarantee does not carry over.
- **Earman's conjecture** is open and has no practical consequence for us.

## 10. Open questions

1. Do 2025-2026 reasoning models close the induction-vs-application gap, and do propose-and-verify gains hold at equal tokens? (Partly answered; open.)
2. Is there an empirical LLM test of generation in the limit (finite class, adversarial stream, validity and breadth over time)? (Open.)
3. How many examples does a practical generator need before validity? Only the t(C) bound exists.
4. Does the validity-breadth trade-off show as hallucination vs mode collapse when filter strictness varies?
5. Do traces improve in-context rule identification empirically? Theory only; Bhattamishra et al. seen second-hand.
6. Does Ockham-ordered enumeration cut answer retractions and tokens for LLM agents?
7. Does a noise-tolerant generation algorithm (Raman and Raman) transfer to LLM induction loops?
8. Gold 1967, Angluin 1980, Kelly 1996 primary texts remain unopened.
9. Is Earman's conjecture resolved beyond Juhl 1997?
10. Which task families favour the loop, and can S0 predict that before spending tokens?

## 11. Sources

[V] opened and read by an earlier agent in this run; [M] snippet or second-hand only.

- [V] Pullum, Learnability (summary of Gold 1967). https://www.kornai.com/MatLing/learn.pdf
- [V] Schulte, Formal Learning Theory, SEP. https://plato.stanford.edu/entries/learning-formal/
- [V] Kelly (2010), Simplicity, Truth, and Probability. https://www.andrew.cmu.edu/user/kk3n/homepage/prasanta10.pdf
- [M] Gold (1967). https://doi.org/10.1016/S0019-9958(67)91165-5
- [M] Angluin (1980). https://doi.org/10.1016/S0019-9958(80)90285-5
- [M] Kelly (1996), The Logic of Reliable Inquiry. https://global.oup.com/academic/product/the-logic-of-reliable-inquiry-9780195091953
- [V] Kleinberg and Mullainathan (2024). https://arxiv.org/abs/2404.06757
- [V] Charikar and Pabbaraju (2024). https://arxiv.org/abs/2411.15364
- [V] Li, Raman and Tewari (2024). https://arxiv.org/abs/2410.13714
- [V] Kalavasis, Mehrotra and Velegkas (2025), hallucination and mode collapse. https://arxiv.org/abs/2411.09642
- [V] Kalavasis, Mehrotra and Velegkas (2025), characterizations. https://arxiv.org/abs/2412.18530
- [V] Raman and Raman (2025), noisy examples. https://arxiv.org/abs/2501.04179
- [V] Bai, Panigrahi and Zhang (2025). https://arxiv.org/abs/2507.15319
- [V] Peale, Raman and Reingold (2025). https://arxiv.org/abs/2505.21819
- [V] Kleinberg and Wei (2025), density. https://arxiv.org/abs/2504.14370
- [V] Kleinberg and Wei (2025), partial enumeration. https://arxiv.org/abs/2511.05295
- [V] Kleinberg and Wei (2026), sparse holes. https://arxiv.org/html/2604.02385
- [V] Kleinberg and Wei (2026), local breadth. https://arxiv.org/html/2611.14887
- [V] Arenas et al. (2025), complexity barriers. https://arxiv.org/abs/2511.05759
- [V] Strauss, Butoi and Cotterell (2026). https://arxiv.org/pdf/2606.28354
- [V] Mansouri et al. (2026). https://arxiv.org/pdf/2610.28918
- [V] Mehrotra et al. (2026), private generation. https://arxiv.org/pdf/2604.08504
- [V] Charikar, Kleinberg and Pabbaraju (2026), traces. https://arxiv.org/pdf/2607.12443
- [V] Peng, Saberi and Velegkas (2026), ICLR. https://proceedings.iclr.cc/paper_files/paper/2026/file/92898d717d0edad8bfc2bf6ca3fbabae-Paper-Conference.pdf
- [V] Safe Language Generation in the Limit (2026). https://arxiv.org/pdf/2601.08648
- [V] Papazov and Flammarion (2025). https://arxiv.org/abs/2506.15543
- [M] List language identification. https://arxiv.org/html/2511.04103
- [M] Bhattamishra, Hahn and Kanade (2026). https://www.uni-saarland.de/en/department/lst/news/numerous-papers-accepted-at-iclr-2026-43735.html
- [V] Kalai and Vempala (2024). https://arxiv.org/abs/2311.14648
- [V] Kalai, Nachum, Vempala and Zhang (2025), abstract only. https://arxiv.org/abs/2509.04664
- [V] Xu, Jain and Kankanhalli (2024). https://arxiv.org/abs/2401.11817
- [V] Qiu et al. (2024). https://arxiv.org/abs/2310.08559
- [V] Wang et al. (2024). https://arxiv.org/abs/2309.05660
- [V] Mirchandani et al. (2023). https://arxiv.org/abs/2307.04721
- [V] Gendron et al. (2023). https://arxiv.org/abs/2305.19555
- [V] Cheng et al. (2024). https://arxiv.org/abs/2408.00114
- [V] Yang et al. (2024). https://arxiv.org/abs/2212.10923
- [V] Deletang et al. (2023). https://arxiv.org/abs/2207.02098
- [V] Kallini et al. (2024). https://arxiv.org/abs/2401.06416
- [V] Cebrian, Abeliuk and Telle (2025). https://arxiv.org/abs/2411.08003
- [V] de Wynter (2025). https://arxiv.org/abs/2509.10414
- [M] MIRAGE (ICLR 2025). https://proceedings.iclr.cc/paper_files/paper/2025/file/b782a3462ee9d566291cff148333ea9b-Paper-Conference.pdf
- [V] Li, Wang, Zheng and Song (2025). https://aclanthology.org/2025.findings-acl.1006.pdf
- [V] Lin et al. (2025), SIRBench-V1. https://arxiv.org/pdf/2509.16226
- [V] Sadeq et al. (2025), ReDis. https://arxiv.org/pdf/2504.10647
- [V] Barber et al. (2025). https://arxiv.org/pdf/2512.17145
- [V] Allen-Zhu and Li (2023, v4 2025). https://arxiv.org/pdf/2305.13673
- [V] Universal Imitation Games (2024). https://arxiv.org/pdf/2405.01540

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 12 established claims: 9 confirmed as written, 3 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **D02.07-K03** (reworded: the sources support less). Kelly (citing Salmon) says convergence in the limit is compatible with any finite number of retractions and with any alternative bias for any finite duration, so it cannot single out one method such as Ockham in the short run; it does not say convergence justifies no method at all. Corrected claim: Convergence in the limit is weak: it allows any finite number of retractions and says nothing about short-run behaviour, so by itself it cannot single out one method (e.g. Ockham's razor) over others for a finite-budget agent.
- **D02.07-K09** (reworded: the sources support less). The single-noisy-string separation is between noisy and noise-free generation in general, not 'for unions'; the union non-closure is a separate result from the same paper (Bai et al.), and the countable-class robustness holds per Raman and Raman. Corrected claim: Finitely many wrong examples barely affect generatability for finite and countable classes (Raman and Raman 2025), but in general a separation between noisy and noise-free generation in the limit exists even with a single noisy string; separately, a uniformly and a non-uniformly generatable collection can have a union that is not generatable in the limit (Bai, Panigrahi and Zhang 2025).
- **D02.07-K11** (reworded: the sources support less). Identification with traces needs perfect (or boundedly corrupted) traces of the accepting machine, with a trichotomy on tolerable corruption; list output helps only for collections that are a finite union of identifiable ones, and some collections are not identifiable with any finite list. Corrected claim: Annotating examples with perfect computational traces of the accepting machine makes all recursively enumerable languages identifiable in the limit (Peng, Saberi and Velegkas), and succinct machine-independent traces also work (Charikar, Kleinberg and Pabbaraju), though tolerable trace corruption depends on the language class; list output relaxes Gold only for collections that are a union of k identifiable collections.
- **D02.07-K02** (now single-source: only one opened source, code check).
- **D02.07-K07** (now single-source: only one opened source, code check).
- **D02.07-K13** (now single-source: only one opened source, code check).
- **D02.07-K20** (now single-source: only one opened source, code check).
- **D02.07-K23** (now single-source: only one opened source, code check).
- **D02.07-K25** (now single-source: only one opened source, code check).
