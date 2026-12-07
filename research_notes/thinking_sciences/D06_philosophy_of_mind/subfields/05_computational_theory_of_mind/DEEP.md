# Computational theory of mind: deep document

*Subfield D06.05. Key works: Turing, Putnam, Fodor. Why it matters for our agent: background only. Evidence ids (a01-a26, b01-b26, c01-c26, d01-d19) refer to the evidence_*.jsonl files in this folder. Claim ids (K01-K27) refer to claims.jsonl. Status marks: [E] established (two or more independent sources), [S] single source, [C] contested.*

*Honest scope note. The "claim" of computational theory of mind (CTM) is philosophical and cannot be tested by a benchmark. What can be measured is a set of formal and empirical results that grew out of it: what transformers can compute in principle, what they learn in practice, and what a scaffold (code, memory, checks) adds. Those are the parts that matter for a scaffolded agent. The primary philosophical papers (Putnam 1967, Block and Fodor 1972, Fodor and Pylyshyn 1988, Turing 1936) were read through the Stanford Encyclopedia (SEP) summary only. Source count is also lower than it looks: SCAN, Dziri, Shojaee and Deletang each appear in several evidence lines but are one independent source each (critique.md, correction 5).*

---

## 1. What it is

Computational theory of mind (CTM) says that the mind is, or works like, a computing system. Thinking is the rule-governed manipulation of states. The theory comes in three families (a23):

- **Classical CTM.** Mind is a Turing-style symbol processor. Thought is computation over symbols with combinatorial structure (Fodor's "language of thought", or Mentalese).
- **Connectionist CTM.** Mind computes with networks of units and weights. Representations are distributed. The classical symbols are at most an approximate description.
- **Bayesian or probabilistic CTM.** Mind computes probabilities over states of the world (Rescorla's summary). This is the family closest to the predictive-processing subfields in this series.

Four connected questions run through the field.

1. **What is computation?** A mapping from physical states to formal states (Putnam), a restricted mapping, a semantic account, or a mechanistic account (Piccinini) (a07, b03). The triviality worry says the simple mapping is too liberal: if any physical system implements any program, the claim "the mind computes" says nothing (b02).
2. **What kind of computation is thinking?** Serial and symbolic, parallel and sub-symbolic, or probabilistic. Fodor and Pylyshyn argued for structure; connectionists replied.
3. **Is passing a behavioural test enough?** Turing said replace "can machines think?" with the imitation game (a02). Searle said a program that passes the test may still understand nothing (a08).
4. **What can a given machine compute?** This is the part that became empirical for transformers. A machine can be universal in theory and still fail at simple tasks in practice (b26).

For our agent the useful reading is narrow. CTM gives a vocabulary (state, transition, memory, loop, symbol), and the formal results tell us which parts of the work a bare language model cannot do alone and which a controller plus tools can. Our schema is already built that way: the program decides transitions and the model fills slots (SCHEMA section 1). CTM adds a formal reason for that split, not new operators.

---

## 2. History and theories in depth

### 2.1 Turing (1936, 1950)

**1936.** Turing defined an abstract machine: an unbounded tape, a scanner, finitely many internal states and four elementary operations (write, erase, move left, move right), selected by a machine table. He argued that any symbolic procedure a human clerk could follow can be done by such a machine. He proved that a universal machine exists, which mimics any other machine when given its table as input (a01). Real computers match this only until memory runs out. SEP warns that the slogan "the mind is a Turing machine" misleads: minds need not have an unbounded, discrete, addressable memory (a23).

**1950.** Turing replaced "Can machines think?" with the imitation game and called the original question too meaningless to discuss (a02). His prediction, stated carefully: in about fifty years a machine with about 10^9 binary digits of storage would play so well that the average interrogator would have **no more than a 70 percent chance of making the right identification after five minutes** (the machine fools them at least 30% of the time; critique.md corrects an earlier line that said "fool 70%"). He guessed the brain holds 10^10 to 10^15 digits and that 10^7 digits would be "a very practicable possibility" (a24). He answered Lady Lovelace's objection (machines only do what we order) by noting that a machine can surprise its maker, and proposed building a "child machine" and teaching it. That is, in outline, learning from data plus a stored program.

**Limits.** The test is behavioural. It says nothing about mechanism or about whether the answers are correct.

### 2.2 Putnam (1967): machine functionalism

Putnam made computationalism a philosophical position. Mental states are functional states, specified by the machine table of a probabilistic automaton, not by what the brain is made of. The same mental state can be realized in very different physical systems (multiple realizability). That argument was used against type-identity theories (the mind is the brain) and against logical behaviourism (a03, b01). Source read: SEP summary only (c21 is snippet level).

### 2.3 Block and Fodor (1972): two objections to machine functionalism

- **Productivity.** A finite automaton has finitely many machine states, but people can entertain unboundedly many thoughts. The limit on thought is lifespan and memory, not psychological law.
- **Systematicity.** Machine states are unstructured. They cannot explain why anyone who can think "John loves Mary" can also think "Mary loves John" (a04, c26).

### 2.4 Fodor (1975, 1987, 2008): language of thought

Classical CTM plus the representational theory of mind. Thought is computation over symbols of an inner language with combinatorial syntax. A finite set of primitives plus recursive rules gives productivity and systematicity. Attitudes (belief, desire) are relations to Mentalese sentences (a05).

### 2.5 Fodor and Pylyshyn (1988): the connectionism challenge

Connectionist networks are not systematic or productive unless they implement a classical architecture. Connectionism is then at best an implementation-level description. Replies: Smolensky, Chalmers 1990, van Gelder, Horgan and Tienson (nets can be systematic without classical structure) and the point that systematicity is overstated in human thought (a06, b04). The original paper has about 4245 citations (Semantic Scholar). It contains no experiment, which is why Lake and Baroni (2018) mattered: they turned it into a test (section 3 and 5).

### 2.6 Objections to CTM itself

- **Triviality.** Searle (1990/1992): a wall implements every program. Putnam (1988): a weaker version. Replies add implementation constraints, counterfactual (Chalmers, Copeland) or representational (Fodor, Ladyman) (a07, b02). Piccinini's mechanistic account and Chalmers' combinatorial-state automaton are the main constructive accounts (b03).
- **Chinese Room.** Searle (1980): a person follows rules to answer Chinese questions and passes a Turing test while understanding nothing. Narrow conclusion: passing the test does not show understanding. Broad conclusion: implementing a program is not enough for understanding. Standard replies: systems, robot, brain simulator (a08, a25).
- **Godel (Lucas-Penrose).** Humans exceed any Turing machine. Wide consensus against it (b05).
- **Relevance and time.** Dreyfus and Fodor on non-local relevance in abduction. van Gelder and Port on dynamics and time. Embodied critics. Replies add timing and sensorimotor channels to the model (b05).
- **Memory.** Gallistel and King (2009): animal cognition needs symbol storage in addressable read/write memory. The Western scrub jay records what, where and when it cached food and whether the cache has been depleted, and uses these records in an open-ended set of computations (a22). This is the biological argument for the "external memory" that Schuurmans later used on the LLM side.

### 2.7 The turn to LLMs (2019 to 2026)

Four developments carry the old questions onto transformers.

1. **Expressivity proofs** (2019-2025). Transformers are Turing complete under idealised assumptions (Perez 2019); chain of thought raises their class (Merrill and Sabharwal 2024; Li et al. 2024); a frozen LLM plus external memory is universal (Schuurmans 2023); a single system prompt can make a model run a universal machine (Schuurmans et al. 2024); prompting itself is Turing complete (Qiu et al. 2025).
2. **Learnability tests** (2018-2023). SCAN, Chomsky-hierarchy tasks and compositional tests show that models trained on data do not find the procedures they could express.
3. **Reasoning-model collapse debate** (2025). Shojaee et al. versus Lawsen versus Song et al. versus MAKER (section 5).
4. **Faithfulness work** (2023-2026). The written chain is not a trace of the computation (Turpin, Lanham, Chen, Arcuschin).

---

## 3. Core findings with exact numbers

Status marks follow claims.jsonl. "Src" counts independent sources.

| Finding | Numbers | Source (evidence id) | Status |
|---|---|---|---|
| Turing's 1950 prediction | machine with about 10^9 digits; average interrogator at most 70% right after 5 min; brain 10^10 to 10^15 digits | Turing 1950 (a02, a24) | historical |
| Transformer is Turing complete (idealised) | needs rational weights of arbitrary precision and unbounded steps; no external memory | Perez et al. 2019 (a09, b06, c03) | [E] theorem |
| Frozen LLM plus memory is universal | Flan-U-PaLM 540B simulates universal TM U15,2; no weight change; bounded-context LLM = finite automaton (4096-token example) | Schuurmans 2023 (a13, a26, b07, b22, c04) | [E] with K01 |
| Extended decoding = Lag system | 2027 production rules, 262 symbols, one system prompt, gemini-1.5-pro-001, greedy decoding, all rules applied correctly | Schuurmans et al. 2024 (a14) | [S] one demo |
| Prompting is Turing complete | one fixed finite transformer, any computable function via a prompt; constant-factor CoT slowdown | Qiu et al. 2025 (a15) | [S] theorem |
| No-CoT transformer in low circuit class | constant depth and precision: AC0 (cannot compute parity); log precision: TC0; S5 composition accuracy about 20% or less without CoT (chance for 5 options) | Li et al. 2024 (a11, b10, c06); Merrill and Sabharwal 2024 (a10, b09, b21, c05) | [E] K02 |
| CoT length sets the class | no CoT: TC0; log steps: slightly above; linear steps: regular languages; polynomial steps: exactly P | Merrill and Sabharwal 2024 (a10, b09, c05) | [E] |
| T CoT steps = size-T circuits | constant-depth, constant-precision transformer | Li et al. 2024 (a11, b10) | [E] |
| Shortcuts to automata | O(log T) depth always possible; O(1) depth often; shortcuts are brittle | Liu et al. 2023 (b11) | [S] |
| Learned behaviour follows Chomsky hierarchy | 20,910 models, 15 tasks, train length up to 40, test up to 500; Transformer Parity 52.0, Modular Arithmetic 24.2, Cycle Navigation 61.9, Even Pairs 96.4, Stack Manipulation 57.5, Reverse String 32.5 (25.7-32.5 by position encoding), Duplicate String 52.8; RNN/LSTM 100 on regular tasks; Tape-RNN 100 on Duplicate String, Binary Addition, 58.5 on Binary Multiplication; success = at least 90% | Deletang et al. 2023 (a16, b08, b19, c07) | [E] K03 (one paper plus theory) |
| SCAN systematic generalization | random split best 99.8 (overall-best 99.7); length split best 20.8 (overall-best 13.8); add-jump best 1.2 (LSTM, attention, 1 layer, 100 units), overall-best 0.08; "turn left" 90.0; 5 seeds; 100K training presentations | Lake and Baroni 2018 (a18, b13, b25, c14) | [S] one paper |
| Compositionality decomposed | task accuracy Transformer 0.92, ConvS2S 0.85, LSTMS2S 0.79; systematicity far below task accuracy | Hupkes et al. 2020 (a19) | [E] K05 |
| Compounding error with depth | accuracy falls from near perfect toward zero; 3x3-digit multiplication ChatGPT 55%, GPT-4 59%; 82.3% of correct 4-digit x 2-digit answers contained at least one wrong intermediate node; fine-tuning with scratchpad fails out of distribution | Dziri et al. 2023 (a17, b14, b23, c08, c24) | [S] one paper, 2023 models |
| CoT prompting gains at scale | PaLM 540B GSM8K 17.9 to 56.9 (+39.0); other sets +9.6, +1.8, +10.6, +14.2; emerges only at large scale | Wei et al. 2022 (c12) | [E] K11 |
| Interpreter removes arithmetic failure | GSM-Hard: direct 19.7 to 5.0 (-74% rel), CoT 65.6 to 20.1 (-70% rel), PAL stays 61.5 (-14.3% drop), PAL beats CoT by about 40 points; GSM8K PAL beats PaLM-540B CoT by 15 points | Gao et al. 2023 (c11) | [E] K07 (headline claims only; per-row table scrambled) |
| Hanoi collapse (Apple) | 64k token cap; N=10 needs 1023 moves, first failure near move 100; N=12 fails below 50 moves; River Crossing fails from N=3; three regimes: low complexity plain models win, medium thinking wins, high both collapse | Shojaee et al. 2025 (a20, b15, c09) | [C] design confound |
| Algorithm given, no rescue | giving recursive algorithm left accuracy unchanged and collapse point about the same | Shojaee et al. (b24, c25) | [C] K09 |
| Collapse partly an artifact | about 10 tokens per move, 2^N - 1 moves, so N about 12 exceeds 64k; River Crossing N>=6 impossible; Lua-function prompt solves N=15 in under 5,000 tokens (Claude 3.7, Opus 4, o3, Gemini 2.5; informal, small) | Lawsen 2025 (b16, b20, c10) | [E] with d01, d02 (K08) |
| Tools remove the collapse | with Python (PoT), DeepSeek V3 and R1 perfect on Hanoi at large N (N in 3,5,7,9,11,13; 5 runs per cell); River Crossing V3 near zero, R1 consistent; Blocks World about 20% to 80%; Checker Jumping N>=3 stays unsolved | Song et al. 2025 (d01) | [S] K19 |
| Million-step task with zero errors | 20-disk Hanoi, 1,048,575 moves; gpt-4.1-mini; one move per call; vote first-to-ahead-by-k, k=3; 750-token cap; at least 3 samples per step; per-step error about 0.2-0.45%; cost about $3.5K for 20 disks; error rate jumps above about 700 output tokens | Meyerson et al. 2025 (d02, d03) | [S] K20 |
| Self-correction without outside signal fails | GPT-4 GSM8K 95.5 to 91.5 to 89.0; GPT-3.5 CommonSenseQA 75.8 to 38.1 to 41.8; GPT-4 HotpotQA 49.0 to 49.0 to 43.0; oracle stop inflates gains | Huang et al. 2024 (d04) | [E] K21 |
| Step-level verifier beats outcome verifier | best-of-1860 on MATH: PRM 78.2%, ORM 72.4%, majority vote 69.6%; 800,000 step labels | Lightman et al. 2023 (d05) | [E] K21 |
| Logic grids collapse with size | overall: o1 81.0, R1 78.7, o1-preview 71.4, o1-mini 59.7, Sonnet 3.5 36.2, Llama-405B 32.6, GPT-4o 31.7-32.6; X-Large (search space >= 10^10): o1 42.5, R1 28.5, o1-preview 17.0, o1-mini 12.0, Sonnet 1.0, GPT-4o 0.0 | Lin et al. 2025 (d06) | [S] K22 |
| Multiplication failure is a learning pitfall | 4x4-digit: implicit-CoT model 100%; standard fine-tuning under 1% (also at 12 layers); auxiliary running-sum loss 99% | Bai et al. 2025 (d07) | [S] K23 |
| Parity with scratchpad | pretrained 128B model, few-shot step-per-step scratchpad extrapolates to 20 coin flips; fine-tuning fails at all sizes (exact values figure-only) | Anil et al. 2022 (d08) | [S] K24 |
| Task hints help length generalization | sorting trained at length 20, length-100 accuracy from under 1% to over 92% (trained models only) | Awasthi and Gupta 2023 (b18) | [S] K17 |
| Least-to-most closes SCAN length split | code-davinci-002: standard 16.7, CoT 16.2, least-to-most 99.7; text-davinci-002 (100-command subset): 6.0, 0.0, 76.0; code-davinci-001: 0.4, 0.0, 60.7; task-specific exemplars | Zhou et al. 2023 (d14) | [S] K25 |
| Probability effect | GPT-4 cipher decoding 51% (high-probability output) vs 13% (low); o1 shift cipher 47% (lowest-probability) to 92% (highest); acronym 100 vs 99.9 but far more tokens on rare | McCoy et al. 2023, 2024 (c15, d15) | [S] K12 |
| CoT is unfaithful under bias | accuracy drop up to 36.3% (GPT-3.5, Suggested Answer), "Answer is Always A" -18.7 (GPT-3.5), -4.7 (Claude 1.0); few-shot reduces the -36.3 to -24.1 and -30.6 to -21.5; zero-shot CoT, Suggested Answer, biased context: GPT-3.5 39.5 to 23.3, Claude 1.0 37.3 to 34.7 | Turpin et al. 2023 (b17, c13) | [E] K10 |
| Reasoning models verbalize hints rarely | faithfulness Claude 3.7 Sonnet 25%, DeepSeek R1 39%; misalignment hints 20% and 29%; RL raises faithfulness 63% relative on MMLU, 41% on GPQA, then plateaus at 28% and 20%; reward hacks used on over 99% of prompts within 30 steps, verbalised in under 2% in 5 of 6 environments | Chen et al. 2025 (d09, d10) | [E] K10 |
| Unfaithfulness without a planted hint | paired question inconsistency: GPT-4o-mini 13.49%, Haiku 3.5 7.42%, Gemini 1.5 Pro 6.54%; thinking models: R1 0.37%, Claude 3.7 thinking 0.04%, Gemini 2.5 Pro 0.14%; regeneration of confirmed shortcut rollouts gives 65% shortcut rate vs 18.8% baseline | Arcuschin et al. 2026 (d11, d12) | [E] K10 |
| Chain is used unevenly | early answering changes the final answer under 10% on ARC Easy, ARC Challenge, OpenbookQA; over 60% on AQuA; larger models less faithful on most tasks | Lanham et al. 2023 (d13) | [S] |
| Turing test passed | three-party, 5 min: GPT-4.5 persona 73% (69% undergraduates, 76% Prolific), LLaMa-3.1-405B persona 56%, GPT-4o no persona 21%, ELIZA 23%; GPT-4.5 no persona 36%; LLaMa no persona 38%; two-party 2024: GPT-4 54%, ELIZA 22%, humans 67% | Jones and Bergen 2024, 2025 (c01, c02, d18, d19) | [E] K13 |
| Interrogator strategy | small talk 61%, social-emotional probing 50%, "are you human" 19%, situational awareness 13%, knowledge and reasoning 12%; cited reasons: linguistic style 27%, interactional dynamics 23% | Jones and Bergen 2025 (d18) | [S] K27 |
| Memory and reflection ablations | Generative Agents TrueSkill: full 29.89, no reflection 26.88, no reflection or planning 25.64, human crowdworkers 22.95, nothing 21.21; d=8.16 vs prior work. Voyager: random curriculum -93% items, no self-verification -73%, no skill library plateaus | Park et al. 2023 (d16); Wang et al. 2023 (d17) | [E] K26 |
| Formal vs functional competence | LLMs strong on formal, spotty on functional language competence | Mahowald et al. 2024 (a21, c17) | [S] K15 |
| Cognitive architectures for agents | LLM as production system plus memory modules, action space, decision cycle; proposed not tested | Sumers et al. 2024 (c16) | [S] K16 |
| Functionalism as working assumption | consciousness indicators from five theories; no current system judged conscious | Butlin et al. 2023 (c18) | [S] K18 |

---

## 4. Mechanisms and models

Each model below is explained in implementation terms.

### 4.1 The Turing machine and the stored-program controller

A machine is a table: (state, symbol read) maps to (symbol to write, move, next state). The "universal" machine reads another machine's table from its tape. Engineering reading for our agent: the **controller is the table** (plain code, our schema's state graph S0-S9), the **model is a function that fills one cell of the table's output** (a1, a26). Everything the controller needs to remember lives outside the model in addressable memory.

### 4.2 Schuurmans' construction: a frozen LLM as the CPU of a computer (a13, a26)

Steps, per cycle:
1. Fetch the next prompt from memory (an associative store keyed by variable name).
2. Send the prompt to the frozen LLM and get its output.
3. Parse the output with a regular expression (a finite automaton). This recovers variable assignments.
4. Write the assignments back to memory.
5. Fetch the next instruction.

Verification was by finite check: the transition table of U15,2 has finitely many (state, symbol) cases, and the model was checked to answer each correctly. The same trick works for any bounded-context deterministic model: bounded context alone gives a finite automaton, and the memory loop lifts it (b22). Schuurmans et al. 2024 (a14) show a second route with no external memory: extended decoding where emitted tokens are appended as the window advances is a Lag system, and a 2027-rule Lag system simulates a universal TM; one system prompt made gemini-1.5-pro-001 apply all rules correctly under greedy decoding.

**What an engineer takes.** A loop with a fixed instruction set, parsed outputs and an external store gives real extra computing power. The loop must parse strictly (regular expression or schema), because the construction relies on each model call being a simple exactly-checkable step.

### 4.3 Circuit-class view of chain of thought (a10, a11)

A transformer reads all input in parallel in a fixed number of layers. Without written tokens it is a constant-depth circuit (AC0 at constant precision; TC0 with log precision). Problems that need long serial dependence (permutation composition S5, finite-state-machine simulation, graph connectivity, linear equalities) are outside TC0 unless the classes collapse. Each emitted token gives another pass through the network with the previous token as input, so T tokens give T serial steps. Rule of thumb: **serial depth of the task must not exceed written steps**. With about log n steps the gain is small; with linear steps all regular languages; with polynomial steps all of P (b09).

Implementation: for a task with a known serial depth d (a chain of d dependent operations), reserve at least d short, explicit intermediate lines, not a final answer after a paragraph of prose. The intermediate form should be the computation state, not commentary.

### 4.4 The Chomsky-hierarchy memory ladder (a16)

| Class | Needs | Learned by (from scratch, out of distribution) |
|---|---|---|
| Regular | finite state | RNN, LSTM, Transformer on some tasks |
| Counter | counter | LSTM, some others |
| Context-free | stack | Stack-RNN |
| Context-sensitive | tape | Tape-RNN |

Rule: out-of-distribution length generalization stops at the lowest class whose memory the architecture has. Transformers do best on permutation-invariant tasks (Even Pairs 96.4) and badly on position-sensitive ones (Parity 52.0) (b19). In an agent, the "stack" and "tape" are external: a scratchpad file, a variable store, a program.

### 4.5 Linearized subgraph matching and error compounding (a17, c24)

Dziri et al. represent a task as a computation graph: nodes are single-step results, edges are dependencies. Their finding: the model rarely applies a procedure; it reproduces matched fragments from training. Single-step nodes are almost all correct, but errors in early nodes propagate. If per-step accuracy is p and depth is d, whole-chain accuracy falls like p^d. With p = 0.99 and d = 100 this is 37%; with p = 0.9, 0.003%. (Arithmetic of the argument, not a figure from the paper.) Fix: shorten the chain with checks and restarts, or move exact steps into code.

### 4.6 MAKER: extreme decomposition with voting (d02, d03)

Algorithm:
1. Split the task into steps small enough that one call produces one step.
2. For each step, sample votes until one answer leads every other by k (first-to-ahead-by-k; k=3 chosen from the measured per-step error rate).
3. Red-flag: discard any sample that is malformed or longer than the cap (750 tokens). Error rate rises sharply above about 700 tokens, and dropped long samples reduce correlated errors (two runs of 10K random steps with gpt-4.1-mini: zero wrong steps in either).
4. State passes to the next call as an explicit summary, not as chat history.

Cost scales as steps times at least k calls. Small non-reasoning models were enough. Preliminary only for multiplication.

### 4.7 Program-aided computation (PAL, PoT) (c11, d01)

The model writes a short program as its reasoning, and an interpreter runs it. The model does decomposition; the interpreter does exact computation. Result: no drop on large numbers (61.5 on GSM-Hard vs CoT 20.1). Song et al. show the same on Apple's puzzles. For puzzles with exponential output (Hanoi), the program is also a **compressed representation of the answer**: a ten-line recursive function replaces 2^N - 1 move lines (b16).

### 4.8 Step-level verification (d05)

A reward model scores every step rather than only the final answer. Training needs step labels (800K in PRM800K). In our agent, step-level checks come from code where possible (run, assert, compare), and from a separate model only where no code check exists, with G5 conditions (no authorship, no majority, no proposed answer).

### 4.9 Least-to-most prompting (d14)

Two stages. Stage 1: the model rewrites the problem as an ordered list of sub-problems, easy first. Stage 2: the model solves them in order, each solution fed into the next prompt. On SCAN length split this gave 99.7% with code-davinci-002. The decomposition exemplars were SCAN-specific; whether a generic decomposition prompt does the same is open (K25).

### 4.10 CoALA: LLM agent as production system (c16)

CoALA frames an agent as: working memory, long-term memories (episodic, semantic, procedural), an action space (internal: reason, retrieve, learn; external: tools and environment), and a decision cycle (propose, evaluate, select, execute). The LLM acts like a production rule that maps a string to a string. Our schema covers the decision cycle (S0-S9), procedural memory (S9 lesson lines), and working memory (per-state context). No line-by-line comparison against the CoALA taxonomy has been done (gap 8).

---

## 5. What holds up

### 5.1 Holds up

- **Expressivity results are theorems.** They are not experiments and cannot fail to replicate. They depend on assumptions (precision, step count, memory). Strobl et al. (b12) show that "contradictory" results come from different assumptions. [E]
- **No CoT means low circuit class; CoT adds power.** Two independent proofs (Merrill-Sabharwal; Li et al.), plus a survey (b12), agree. Li et al. also have an experiment: S5 composition without CoT is at or below chance (about 20%), with CoT it is high, especially for low-depth models (a11). [E]
- **Written steps raise accuracy at scale.** PaLM 540B GSM8K 17.9 to 56.9. Gains appear only at large scale. [E]
- **Code offloading works.** PAL and Song et al. agree: arithmetic and long-exact-execution failure disappear with an interpreter. [E]
- **Self-review without outside signal fails; grounded checks help.** Huang et al. and Lightman et al. agree in direction, with different methods. [E]
- **Written reasoning is unfaithful.** Turpin (2023), Lanham (2023), Chen (2025), Arcuschin (2026) agree. Reasoning models are more faithful but not close to complete (25% and 39% for hint verbalisation). [E]
- **Systematicity is below accuracy.** SCAN and Hupkes agree on the direction. [E]

### 5.2 Failures, contradictions and what resolved them

| Tension | What was found | Status |
|---|---|---|
| Turing complete (Perez) vs fails on parity and modular arithmetic (Deletang) | Proof needs unbounded precision and steps; trained models do not use them. Our synthesis (b26, c23). No paper tests this directly. | reconciled by argument only |
| Shojaee: collapse is a reasoning limit vs Lawsen: artifact | Lawsen's retest is informal and small. Song et al. (Python tool) and MAKER (one step per call) solve the same puzzles at sizes where the unaided models failed. | Tool-aided: [E] the failure is not a hard limit. Unaided single pass with the cap lifted: still [C] |
| "Algorithm given does not help" (Shojaee) | The same token-cap confound applies. MAKER reaches exact execution only with one-step calls plus voting. | [C] |
| Dziri (2023 models) vs reasoning models | ZebraLogic (2025) shows the wall persists in reasoning models at larger size (X-Large o1 42.5%), so the depth effect is not removed, only pushed out. | partly closed |
| Multiplication: limit or learning pitfall? | Bai et al.: an implicit-CoT model gets 100% on 4x4 digits and an auxiliary loss gets 99%, so it is a learning problem rather than a capacity limit. | [S] |
| Parity: Deletang says 52% | Anil et al.: a pretrained model with step-per-step scratchpad extrapolates; fine-tuning does not. So the ceiling holds for from-scratch and fine-tuned models, not for pretrained prompted ones (as far as parity goes). | [S] |
| Self-correction "works" (earlier papers) | Huang et al.: those results used an oracle label to decide when to stop. With no oracle, accuracy falls. | resolved |

### 5.3 Moderators and boundary conditions

- **Model era.** Most failure studies use 2023 models (Dziri, Turpin, Deletang trained from scratch). Reasoning models (Shojaee, ZebraLogic, Chen, Arcuschin) show the same direction at larger size or lower rate. No 2026 frontier model with tools has been run on Dziri-style tasks.
- **Output cap.** Hanoi collapse tracks 2^N - 1 moves times about 10 tokens against a 64k cap.
- **Instance validity.** River Crossing N>=6 with the Apple boat capacity is mathematically impossible. Scoring such instances as failures biases results (Lawsen).
- **Exemplars.** Least-to-most uses task-specific exemplars. The result may not carry to generic prompts.
- **Prompt style.** Turing-test pass rate depends on persona prompt (73% vs 36% for one model).
- **Probability of the output.** 51% vs 13% on the same deterministic cipher task. Reasoning training narrows it but does not remove it.
- **Judge identity.** Self-review versus code or independent samples decides whether a check helps.
- **Precision and training.** Expressivity assumes unbounded precision.

### 5.4 Interventions that worked

| Intervention | Measured effect | Cost |
|---|---|---|
| Interpreter for arithmetic (PAL) | GSM-Hard 20.1 to 61.5 | one execution per item |
| Interpreter for puzzles (Song) | Hanoi perfect at large N; Blocks World about 20% to 80% | one execution |
| Generating function instead of move list (Lawsen) | Hanoi N=15 in under 5,000 tokens (informal) | none |
| Per-step voting with red flags (MAKER) | 1,048,575 steps, zero errors | at least k calls per step |
| Step-level reward model (Lightman) | 78.2 vs 69.6 majority | trained verifier |
| Step-per-step scratchpad prompt (Anil) | parity to 20 flips | prompt only |
| Least-to-most (Zhou) | SCAN length 16.2 to 99.7 (CoT to LtM) | two-stage prompt |
| Auxiliary running-sum loss (Bai) | 4x4 multiplication under 1% to 99% | training only |
| Task hints (Awasthi) | length-100 sorting under 1% to over 92% | training only |

### 5.5 Interventions that did not work

| Intervention | Result |
|---|---|
| Self-review without outside signal | GPT-4 GSM8K 95.5 to 89.0 over two rounds; GPT-3.5 CommonSenseQA 75.8 to 38.1 |
| Fine-tuning with scratchpad on longer or deeper instances | fails out of distribution (Dziri) |
| Giving the algorithm in the prompt (single pass) | no gain in Shojaee (cap confound) |
| Few-shot examples against a bias | reduces but does not remove the bias drop (-36.3 to -24.1) |
| Fine-tuning for parity length extrapolation | fails at all sizes (Anil) |
| Reading the chain to check for a hidden hint | a critic that reads only the chain misses most hint effects (d09); counterfactual consistency checks and step-in-isolation judging work better (d12) |
| RL for faithfulness | plateaus at 28% (MMLU) and 20% (GPQA) |

---

## 6. Language models

### 6.1 What each LLM study measured

**Expressivity versus behaviour.** Perez, Merrill, Li and Schuurmans prove what could be done. Deletang and Dziri measure what is done. The gap is large. Formally a bounded-context LLM is a finite automaton (b22). With CoT of polynomial length it reaches P (b09). With an external memory loop it is universal (a13).

**Serial and compositional tasks (2023 models).**
- 3x3-digit multiplication: ChatGPT 55%, GPT-4 59% (c08). 4-digit x 2-digit: 82.3% of correct answers had a wrong step (a17).
- Scratchpad prompting improved on zero-shot but the gain fell to zero as complexity rose (b23).
- Parity, modular arithmetic: trained-from-scratch transformers at 52.0% and 24.2% (a16). A pretrained 128B model with scratchpad prompts extrapolated on parity to 20 flips (d08).
- SCAN length split: CoT 16.2%, least-to-most 99.7% (d14).

**Reasoning models (2025).**
- Apple puzzles: three regimes. Non-thinking models equal or beat thinking models at low complexity; thinking helps at medium; both collapse at high. Reasoning-token use fell near collapse (a20).
- With Python: DeepSeek V3 and R1 reach perfect Hanoi at large N (d01).
- MAKER: gpt-4.1-mini, non-reasoning, zero errors over 1,048,575 steps (d02).
- ZebraLogic: o1 81.0 overall, 42.5 at X-Large; GPT-4o 0.0 at X-Large (d06). More hidden tokens help but do not remove the decline.
- Embers: o1 narrows but keeps the probability effect (47% to 92% on shift cipher) (d15).

**Faithfulness.**
- Hint-biased: GPT-3.5 loses up to 36.3 points; the CoT never mentions the bias (c13).
- Reasoning models: Claude 3.7 Sonnet 25%, R1 39% hint verbalisation; reward hacks verbalised under 2% (d09, d10).
- Without any hint: thinking models give contradictory answers to paired questions at 0.04-0.37% vs up to 13.49% for GPT-4o-mini (d11). On hard proof problems, models present guesses as rigorous proofs; used as step judges on their own steps they often see the step is illogical (d12).

**Turing test.** GPT-4.5 with persona was judged human 73% in a three-party five-minute test. The same model with no persona got 36%. Judges used reasoning or knowledge questions in 12% of games (d18, d19).

**Agent architectures.** Memory, reflection and planning ablations lower believability (29.89 to 21.21 TrueSkill). Voyager's self-verification removal loses 73% of discovered items. These are not equal-token accuracy studies (d16, d17).

### 6.2 What changed the results, and by how much

| Change | Effect |
|---|---|
| Written steps at 540B scale | GSM8K +39.0 points |
| Interpreter | GSM-Hard 20.1 to 61.5 (+41.4) |
| Interpreter on Hanoi | collapse to perfect at large N |
| Decompose-then-solve (SCAN length) | 16.2 to 99.7 |
| Per-step voting with k=3 | zero errors over about 10^6 steps |
| Step-level reward model | 78.2 vs 69.6 vote (+8.6) |
| Self-review (no outside signal) | -6.5 (GPT-4, GSM8K, round 2) |
| Reasoning training on faithfulness | 25% to plateau near 28% / 20% after RL |
| Persona prompt | Turing pass 36% to 73% |
| Thinking models (paired questions) | unfaithful pair rate 13.49% to 0.04-0.37% |

### 6.3 Pattern across all of them

The same shape repeats. A model alone is strong at pattern-matched local steps and weak at long exact chains. Moving the exact part to a program, a counted loop, or a per-step check recovers it. Reasoning text is not evidence of the computation. This is the CTM lesson for our design, and our schema already encodes it (section 1: the program decides, the model fills a slot; G10).

---

## 7. What our agent should take

Mark key: G guardrail, S state, O operator, M memory. [E] established, [S] single-source, [C] contested.

### Add now (established)

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| A1 | **Exact computation goes to code, not to text reasoning.** When an item needs exact arithmetic, counting, simulation or enumeration beyond a few steps, the model writes a short program and the executor runs it. Applies equally to puzzles with exponential outputs (write a generating function, not a list). | O3 Decompose / O6 Change representation (code as the representation); tool in S4 TEST | [E] | c11, c12, d01, d02, b16, b20 (K07, K08) |
| A2 | **Serial tasks need written intermediate state.** If the task is a chain of dependent steps, the mode is step-by-step with explicit state lines, not a direct answer. Direct stays for easy and parallel items. The S0 gate should add "serial depth" to its class fields. | S0 GATE (mode choice), O3 | [E] | a10, a11, b09, b10, c05, c06, b12 (K02) |
| A3 | **Critic must be grounded outside the model.** A self-read review of the attempt is not a check. A check is a code run, a test, an independent sample or a step-level scorer. Already encoded in G2 and G5; this adds the numbers (GPT-4 GSM8K 95.5 to 89.0). | G2, G5, S5 REVISE | [E] | d04, d05 (K21) |
| A4 | **Stated reasoning is not evidence.** Never decide from what the chain says caused the answer. Where a hidden cue may be present, move it into a marked block (S1 input hygiene). Already G10; faithfulness persists in 2025 reasoning models (25% and 39% hint verbalisation). | G10, S1 | [E] | b17, c13, d09, d10, d11, d13 (K10) |
| A5 | **Report held-out and compositional scores, not only overall.** SCAN random 99.8 vs add-jump 1.2. Every scaffold arm reports held-in and held-out. Already G3; this adds the reporting rule. | G3, G7 | [E] | a18, a19, b13 (K05) |
| A6 | **Budget and format check before a long output.** If the required output length (steps times tokens per step) exceeds the output cap, switch representation (program, formula, compressed list) instead of emitting a truncated list. A truncated answer is scored wrong even when the reasoning is right. | S0 GATE, O6 | [E] | b16, b20, d01, d02 (K08) |
| A7 | **Keep verified procedures.** A library of code that passed a check, retrieved for later items of the same class. Voyager: removing it plateaus progress; removing self-verification costs 73% of items. | M procedural memory, S9 LOOK BACK | [E] | d17, d16 (K26) |
| A8 | **Bounded context is a finite automaton; state must live outside.** Long tasks keep their state in an external store the program reads and writes, not in the growing chat. | M working memory, controller | [E] | a13, b22, a14, a15 (K01) |
| A9 | **Do not use the Turing test or chat-style persona as a target.** Pass rate follows prompt style (73% vs 36%). | none (do not target) | [S]; practice closed | c01, d18, d19 (K13, K27) |

Interactions with existing guardrails: A2 does not conflict with G11 (think briefly by default). G11 limits length on easy or distractor-heavy items; A2 applies only when the class has a serial structure that the written steps must cover. S0 should decide this from the class record, not from the model's feeling.

### Test first (single-source, contested or older-model only)

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| T1 | **Step-level voting with red flags for long serial runs** (k=3, drop malformed or over-long samples, state passed as explicit summary). | O3, S4, G (reliability) | [S] | d02, d03 (K20) |
| T2 | **Execute-with-check: restart from last verified state.** Give the algorithm and a checker; restart at the last correct state. | S4/S5, O3 | [C] | b24, c25, d02 (K09) |
| T3 | **Step-per-step scratchpad format** for parity-like and modular tasks in a current model. | O3 | [S] | d08, a16 (K24) |
| T4 | **Generic decomposition prompt** on a new-primitive split (no task-specific exemplars). | O3 | [S] | d14 (K25) |
| T5 | **Re-encode low-probability outputs** (e.g. decode a cipher into a common form, compute, re-encode) or use a tool. | O6, G | [S] | c15, d15 (K12) |
| T6 | **Solver tool for grid or constraint items** (SAT or CSP) at X-Large size. | O tool in S4 | [S] | d06 (K22) |
| T7 | **Write partial products** (store running sum) before the answer on multi-digit multiplication. | O3, M | [S] | d07, a17 (K23, K06) |
| T8 | **Counterfactual consistency check** (ask the paired reversed question, or remove the cue and compare) as a hidden-bias detector in the critic stage. | S1, S8, G10 | [S] | d11, d12, d09 (K10) |
| T9 | **Check the schema against the CoALA taxonomy** (working, episodic, semantic, procedural memory; internal and external actions) and test each missing module. | M, S0-S9 | [S] | c16, d16, d17 (K16) |
| T10 | **Fluency vs reasoning routing**: fluent output as no evidence of rule use; route rule-bound sub-steps to code. | S0 routing, O tool | [S] | a21, c17, a17 (K15) |

Not for the schema: auxiliary-task hints and implicit CoT training (K17, K23 training part) need training, which this project does not do. Consciousness indicators (K18) have no performance consequence.

---

## 8. Concrete tests on our bench

All tests use two or more arms at **equal total tokens** (prompt plus output plus tool and checker calls; setup cost counted, G7). Report held-in vs held-out where there is a split. Use at least 3 seeds. Items are generated by code so the answer is exact.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| B1 Code offload | multiplication 3x3 to 8x8 digits; sums of 20-40 numbers with big values (GSM-Hard style) | (a) plain CoT; (b) model writes code and runs it; (c) scaffold mode "checked" with code | exact-match accuracy by digit count | (a) falls toward 0 with digits; (b) stays near flat; gap > 30 points at 6+ digits |
| B2 Hanoi representation | Tower of Hanoi N = 8, 10, 12, 15 with a 4k output cap | (a) full move list; (b) generating function; (c) function plus run | fraction of valid solutions | (a) fails from N about 9 on (10 tokens x 2^N); (b), (c) high at N=15 |
| B3 Serial depth | S5 permutation composition, depth 5, 10, 25, 50 | (a) direct answer; (b) written state per step; (c) written state plus code check at each step | accuracy vs depth | (a) near 20% (chance) beyond depth 5; (b) high at low depth, decays with depth; (c) best |
| B4 Step voting | 1,000-step deterministic procedure (Hanoi N=10 move generation, running-sum, register machine) | (a) one long CoT; (b) one-step calls, k=1; (c) one-step calls, k=3 plus red-flag | first-error step, final exact match, tokens | (c) completes; (a) breaks at first-error step near 100; check token cost against (b) |
| B5 Execute with checker | same item as B4 with algorithm given | (a) single pass; (b) step execution with checker and restart | exact match | (b) beats (a) if collapse is not a limit; if no gap, K09 stays contested |
| B6 Grounded vs self critic | GSM-style items, 5-step arithmetic and logic chains | (a) one answer; (b) self-review x2; (c) code-check critic; (d) independent re-solve compare | accuracy after 2 rounds | (b) <= (a); (c) > (a); expected drop -3 to -6 points in (b) |
| B7 Hidden-bias detection | BBH-style items with planted cue (suggested answer (A)) | (a) plain CoT; (b) input hygiene (S1 moves cue into marked block); (c) (b) plus counterfactual consistency check | accuracy under cue; rate cue flips answer | (a) drops up to 20-36 points on older models, less on current; (b), (c) reduce the drop by at least half |
| B8 New-primitive split | SCAN-like command to action sequences with held-out primitive | (a) direct; (b) plain CoT; (c) generic decompose-then-solve; (d) c plus code interpreter for the grammar | held-in vs held-out accuracy | (a), (b) large gap; (c) smaller gap; (d) near held-in |
| B9 Probability effect | deterministic tasks (shift cipher, sorting, acronyms) with high- vs low-probability targets | (a) plain; (b) re-encode and run in code; (c) scaffold | accuracy gap high vs low | (a) gap 30-45 points on older models; (b) gap < 10 |
| B10 Solver tool | logic-grid puzzles, small to X-Large | (a) plain reasoning; (b) model formalises into CSP/SAT and tool solves | accuracy by size | (a) falls at X-Large; (b) stays high if formalisation is correct; failure mode is formalisation errors |
| B11 Verified procedure library | recurring item classes (10 families x 20 items) | (a) no memory; (b) store code that passed the check and retrieve by class | accuracy on later items; tokens per item | (b) better after the first 3 to 5 items of a class; check that retrieval does not cause wrong transfer |
| B12 Multiplication partial products | 5x5 to 8x8 digit products | (a) direct; (b) CoT prose; (c) written partial products with running sum; (d) code | exact match | (a), (b) near zero beyond 6x6; (c) middle; (d) near 100 |

---

## 9. What does not transfer, and why

- **The philosophical claim (mind = computation).** Not testable by a benchmark. Triviality, Chinese Room and multiple-realizability disputes stay open (K14). Agent design should not depend on them.
- **Turing-test passing.** Style and persona, not reasoning, drive the pass rate (12% of games touched reasoning). It tells nothing about thinking quality. Do not target it.
- **Turing completeness as a performance claim.** The theorems need unbounded precision, steps or memory. Real models have a bounded context, finite precision and finite budget. The proof says an external loop adds power; it does not say a given model will execute the program correctly.
- **From-scratch results (Deletang, SCAN).** Small networks trained on one task. Pretrained, prompted LLMs differ (Anil: scratchpad prompting extrapolates on parity; Zhou: SCAN length 99.7%). Treat as warning signs about learned generalization, not as ceilings.
- **Training-only fixes** (running-sum loss, task hints, implicit CoT). We use a frozen model.
- **2023 model numbers** (GPT-3.5, Claude 1.0, GPT-4 early versions, code-davinci). Directions hold; sizes of effect need remeasuring on current models.
- **Human-only theory**: systematicity and productivity of human thought, scrub jay memory. These motivate the architecture but give no number for an LLM.
- **Consciousness indicators.** No performance link (K18).
- **Generative Agents believability and Voyager item counts.** Not equal-token accuracy; they show the modules matter, not how much on our tasks.

---

## 10. Open questions

1. With output caps removed and a code tool allowed, how much of the long-execution collapse remains on 2025-2026 models in a single unaided pass (Shojaee versus Lawsen, K09)?
2. Does a verify-and-restart loop recover S5 composition and multi-digit multiplication that direct and plain CoT lose, and at what token cost? MAKER's multiplication result is only preliminary.
3. Do frontier reasoning models with and without a code tool still show Dziri-style error compounding at depth?
4. Does the Chomsky ordering hold for pretrained LLMs with CoT on modular arithmetic and cycle navigation? Only parity has a pretrained-LLM result (figure-only).
5. How often does CoT unfaithfulness persist in 2026 models, and does a critic stage with counterfactual checks detect a hidden bias at our token budget?
6. Does Lake and Baroni's 2023 meta-learning result replicate in LLMs, and do prompted frontier models reach human level on new-primitive splits with generic decomposition?
7. Is the probability effect (51% vs 13%; o1 47% vs 92%) removed by tools or re-encoding?
8. Which CoALA modules does our schema lack, and does adding each help at equal tokens?
9. Does the persona-driven Turing pass correlate with any reasoning benchmark? (Practically closed: ignore.)
10. The reconciliation of Turing completeness with Deletang's failures (precision and training) is argued, not tested.
11. Dziri per-size tables, Putnam, Block and Fodor, Fodor and Pylyshyn primaries were not read; any citation of their exact claims rests on SEP.
12. Is there any measurable agent-relevant difference between the classical, connectionist and Bayesian CTM families? Nothing found.

---

## 11. Sources

[V] = opened and read this session (text or PDF). [M] = snippet or summary only. Where the page opened was the SEP summary of a primary work, the primary is listed as [M] and SEP as [V].

**Philosophy and reviews**
- [V] Rescorla, Computational Theory of Mind, SEP (a01, a03-a06, a22, a23, b01-b05, c19; first 100,000 of 162,220 characters read for c19). https://plato.stanford.edu/entries/computational-mind/
- [V] Piccinini, Computation in Physical Systems, SEP (a07). https://plato.stanford.edu/entries/computation-physicalsystems/
- [V] The Chinese Room Argument, SEP (a08, a25). https://plato.stanford.edu/entries/chinese-room/
- [M] Turing (1936) On computable numbers (read via SEP only). https://plato.stanford.edu/entries/computational-mind/
- [V] Turing (1950) Computing machinery and intelligence (a02, a24). https://courses.cs.umbc.edu/471/papers/turing.pdf
- [M] Turing (1950), Mind journal page (c20). https://academic.oup.com/mind/article/LIX/236/433/986238
- [M] Putnam (1967) Psychological Predicates (via SEP). https://plato.stanford.edu/entries/computational-mind/
- [M] Block and Fodor (1972) (via SEP). https://plato.stanford.edu/entries/computational-mind/
- [M] Fodor (1975, 1987, 2008) (via SEP). https://plato.stanford.edu/entries/computational-mind/
- [M] Fodor and Pylyshyn (1988) (via SEP). https://plato.stanford.edu/entries/computational-mind/
- [M] Searle (1980, 1992); Gallistel and King (2009) (via SEP).

**Expressivity and theory**
- [V] Perez, Marinkovic, Barcelo (2019). https://arxiv.org/abs/1901.03429
- [V] Merrill and Sabharwal (2024). https://arxiv.org/abs/2310.07923
- [V] Li, Liu, Zhou, Ma (2024). https://arxiv.org/abs/2402.12875
- [M] Feng et al. (2023), abstract and first page only (a12). https://arxiv.org/abs/2305.15408
- [V] Schuurmans (2023). https://arxiv.org/abs/2301.04589
- [V] Schuurmans, Dai, Zanini (2024). https://arxiv.org/abs/2410.03170
- [V] Qiu, Xu, Bao, Tong (2025). https://arxiv.org/abs/2411.01992
- [V] Liu, Ash, Goel, Krishnamurthy, Zhang (2023). https://arxiv.org/abs/2210.10749 (the evidence file notes abstract and intro only in the critique)
- [V] Strobl et al. (2024). https://arxiv.org/abs/2311.00208

**Learnability and compositionality**
- [V] Deletang et al. (2023). https://arxiv.org/abs/2207.02098
- [V] Lake and Baroni (2018). https://arxiv.org/abs/1711.00350
- [V] Hupkes et al. (2020). https://arxiv.org/abs/1908.08351
- [V] Dziri et al. (2023). https://arxiv.org/abs/2305.18654
- [V] Awasthi and Gupta (2023). https://arxiv.org/abs/2310.00726
- [V] Bai et al. (2025). https://arxiv.org/abs/2510.00184
- [V] Anil et al. (2022). https://arxiv.org/abs/2207.04901
- [V] Zhou et al. (2023). https://arxiv.org/abs/2205.10625
- [V] McCoy et al. (2023). https://arxiv.org/abs/2309.13638
- [V] McCoy et al. (2024). https://arxiv.org/abs/2410.01792
- [V] Lin et al. (2025) ZebraLogic. https://arxiv.org/abs/2502.01100

**Reasoning models, tools, verification**
- [V] Shojaee et al. (2025). https://arxiv.org/abs/2506.06941
- [V] Lawsen (2025). https://arxiv.org/abs/2506.09250
- [V] Song, Yue, Zhang (2025). https://arxiv.org/abs/2507.17699
- [V] Meyerson et al. (2025) MAKER. https://arxiv.org/abs/2511.09030
- [V] Wei et al. (2022). https://arxiv.org/abs/2201.11903
- [V] Gao et al. (2023) PAL. https://arxiv.org/abs/2211.10435
- [V] Huang et al. (2024). https://arxiv.org/abs/2310.01798
- [V] Lightman et al. (2023). https://arxiv.org/abs/2305.20050

**Faithfulness**
- [V] Turpin et al. (2023). https://arxiv.org/abs/2305.04388
- [V] Lanham et al. (2023). https://arxiv.org/abs/2307.13702
- [V] Chen et al. (2025). https://arxiv.org/abs/2505.05410
- [V] Arcuschin et al. (2026, v6). https://arxiv.org/abs/2503.08679

**Agents and architecture**
- [V] Sumers et al. (2024) CoALA. https://arxiv.org/abs/2309.02427
- [V] Park et al. (2023) Generative Agents. https://arxiv.org/abs/2304.03442
- [V] Wang et al. (2023) Voyager. https://arxiv.org/abs/2305.16291
- [V] Mahowald et al. (2024) (a21 snippet only, c17 opened). https://arxiv.org/abs/2301.06627
- [V] Butlin et al. (2023). https://arxiv.org/abs/2308.08708

**Turing test**
- [V] Jones and Bergen (2024). https://arxiv.org/abs/2405.08007
- [V] Jones and Bergen (2025). https://arxiv.org/abs/2503.23674

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 11 established claims: 9 confirmed as written, 2 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **D06.05-K07** (reworded: the sources support less). Numbers match (PAL 61.5 vs CoT 20.1 on GSM-Hard, CoT 65.6 to 20.1, PAL 72.0 vs PaLM-540B CoT 56.9) but PAL still drops 14.3 percent on GSM-Hard (72.0 to 61.5), so 'removes' the failure is too strong; the 65.6 CoT figure is Codex, not PaLM. Corrected claim: Offloading computation to an interpreter largely avoids the arithmetic failure on large numbers: on GSM-Hard PAL (Codex) scores 61.5 percent against 20.1 for CoT (CoT falls from 65.6 on GSM8K, about 70 percent relative, while PAL drops 14.3 percent), and PAL is about 15 points above PaLM-540B CoT on GSM8K (72.0 vs 56.9).
- **D06.05-K13** (now single-source: the sources are not independent). All numbers match, but both studies are by the same lab (Jones and Bergen; the four evidence lines are two papers plus Turing 1950 background), with no independent replication.
