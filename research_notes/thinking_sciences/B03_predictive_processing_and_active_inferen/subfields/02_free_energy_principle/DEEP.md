# Free energy principle: deep document

*Subfield B03.02. Evidence ids (a01-d22) are in evidence_a-d.jsonl; claim ids (B03.02-K01 to K22) are in claims.jsonl; the cross-check is in critique.md. Status marks follow SCHEMA.md: [E] established, [S] single-source, [C] contested. [V] means the page or PDF text was read; [M] means only a search snippet or metadata.*

Bottom line: the free energy principle (FEP) is a mathematical framing, not an experimentally tested law. Its own authors say it cannot be falsified; only models built on it can be tested. No study found tests the FEP itself on a language model. Every LLM paper uses expected free energy (EFE) or active inference as a decision rule for what to ask or try next. The best numbers come from author-built tasks with small n and weak baselines. Plain information gain does most of the work. Nothing here earns a place in the schema yet beyond one "do not add" line.

## 1. What it is

**Claim.** Any system that persists in a non-equilibrium steady state and is separated from its surroundings by a statistical boundary (a Markov blanket) will look as if it minimises surprise. Its internal states will look as if they infer the hidden states outside. Surprise means the negative log probability of its sensory states. Variational free energy is a bound on surprise that the system can compute from what it senses. [a01, a02, a03]

**Two ways to cut free energy.** Change the beliefs (perception) or change what is sampled (action). This is the 2010 founding statement: the brain minimises free energy to unify perception, action and learning. [a14, [M], not read]

**Status of the claim, in the authors' own words.**
- Friston and colleagues call the FEP "almost tautological" and compare it to the principle of least action. It is a mathematical principle, not a hypothesis that data can reject. Only specific generative models built on it are falsifiable theories. [a03, b06, a10]
- A footnote credits Millidge with a better analogy: Noether's theorem. Both analogies mean an organising law that constrains models, not a predictive theory alone. [b07]
- Critics agree it cannot be falsified. They disagree about whether that is a virtue. [c20, c25, d03, d18]

**What it is not.**
- It is not a goal the system holds. Minimising surprise is an interpretation of the dynamics (self-evidencing). [a17]
- It is not predictive coding. Predictive coding needs extra assumptions (Laplace approximation, gradient descent). [c21]
- It is not active inference. Active inference adds a decision rule: choose actions by expected free energy. LLM papers use that rule. [c20, b12]

**Why it is in our notes.** It is background. The principle gives the agent no procedure. What may be usable is one decision rule from the later theory: pick the next probe, question or tool call by expected information gain minus cost, with a term for preferred outcomes and a commit rule. Sections 6 to 8 test whether that helps at equal tokens.

## 2. History and theories in depth

**2.1 Founding (2010 to 2013).**
- 2010: Friston's Nature Reviews Neuroscience paper gives the brain-theory version: free energy as an upper bound on surprise, minimised by perception and action. [a14, not read]
- 2013: "Life as we know it" introduces the Markov blanket partition (internal, external, sensory, active states) and a simulated primordial soup where blanket-bound structures self-organise. [a15, not read; simulation]

**2.2 The physics version (2019 to 2023).**
- Friston (2019), "A free energy principle for a particular physics": about 58,800 words, no data. Starts from a random dynamical system at a non-equilibrium steady state (NESS). The flow splits into a dissipative part (gradient on log density) and a solenoidal part (circulating). With a Markov blanket, internal flow becomes a gradient on a function of blanket states, read as variational free energy. Claims blankets nest across scales. [a01, a02]
- Friston et al. (2023), "made simpler but not too simple": about 21,700 words. Three steps: (i) partition by conditional independence, (ii) Bayesian reading of internal states, (iii) variational principle of least action. [a03]
- Da Costa, Friston, Heins, Pavliotis (2021), Bayesian mechanics: proves, for stationary diffusions with a blanket, that internal states parametrise a belief over external states and blanket dynamics follow a free-energy gradient, under stated conditions. The paper bounds its own scope: whether real agents meet the conditions is a separate question. [a08, a27]
- Ramstead et al. (2023) review Bayesian mechanics (about 27,500 words, no new data). [a09]
- Fields, Friston, Glazebrook, Levin (2021) restate the FEP in quantum information theory: any system with a boundary can be an observer; the quantum FEP is asymptotically equivalent to the Principle of Unitarity. Theorem-level, no data. [a04]

**2.3 The decision-theory version (2019 to 2024).**
- Expected free energy (EFE) is what is minimised when choosing among future action sequences (policies). It splits into risk (distance of predicted outcomes from preferred outcomes) plus ambiguity (expected entropy of observations). Equivalent split: pragmatic value plus epistemic value (information gain). [a11, a25, c27]
- Millidge, Tschantz, Buckley (2021): EFE is not just free energy in the future. The natural future extension of variational free energy discourages exploration, so exploration does not follow from free energy minimisation alone. They propose a different objective (free energy of the expected future, FEEF) that keeps an epistemic term. [b12]
- Millidge et al. (2020): active inference and control-as-inference differ mainly in how value enters. Reward is another observation with a prior preference. [b13]
- Da Costa et al. (2023): standard active inference gives Bellman-optimal actions only at planning horizon 1. A recursive scheme, sophisticated inference, is Bellman optimal on any finite horizon. It is a proof paper; its "comparable and sometimes superior performance" line has no benchmark behind it. [b10, b11]
- Da Costa, Tenka, Zhao, Sajid (2024): any behaviour meeting certain descriptive assumptions mixes exploration and exploitation by minimising risk and ambiguity; any RL algorithm meeting them can be rewritten as active inference. Worked example: a two-step cue task where one arm pays +1000 and the other costs 1000, so visiting the cue first is optimal. Claims this removes ad-hoc exploration bonuses. No empirical ablation. [a11, a25]
- Cooper and Velasquez (2026) prove EFE minimisation equals solving a rho-POMDP whose utility is expected information gain, with exploration weight fixed at w = 1 because epistemic and pragmatic value share units (nats). Proven for observe-then-commit POMDPs. [c12]
- Gershman (2019): EFE matches Bayesian information gain only when the posterior is exact and observations are deterministic; otherwise it adds a form of risk aversion absent from information-gain accounts. [c22]

**2.4 Critiques, in order.**
- Gershman (2019): no fixed set of distinctive claims. With an unrestricted variational family, minimising free energy equals exact Bayesian inference, so it cannot be told from any correct inference. Predictions depend on added assumptions about the generative model, the approximation and the neural implementation. [c20, c21]
- Colombo and Wright (2018/2021): a first principle in the organicist tradition. Lists the labels it has had (postulate, unfalsifiable principle, natural law, imperative). Argues it is not a plain tautology if probabilities are read as propensities. A footnote quotes a reviewer: if a principle must be falsifiable, FEP has no epistemic status. [d03, opened]
- Colombo and Palacios (2021), Biology and Philosophy: attacks the physics assumptions (ergodicity, NESS, attractors), not falsifiability. These are empirically checkable properties that real biological targets may lack. They answer the proponents' cancer-as-attractor citations (Yuan 2017, Su 2017): those show cancer can be modelled as an attractor, not that the FEP is confirmed. Correction to earlier notes: the title "Good science and questionable philosophy" belongs to Sanchez-Canizares (2021, Entropy 23:238), not to them. [d01, d02, d04]
- Andrews (2021): the math is not the territory; treat the FEP as a mathematical principle like least action; do not read models as literal brain descriptions. [a13, snippet]
- Biehl, Pollock, Kanai (2021): the original free energy lemma is wrong as stated (counterexamples in appendices A-C); different Markov blanket definitions across Friston papers are not equivalent; when the lemma holds it forces the variational density to equal the true posterior, which the original arguments do not justify; the counterexamples carry into generalised coordinates. [a07, a26, b04, b05]
- Aguilera, Millidge, Tschantz, Buckley (2022), Physics of Life Reviews: in weakly coupled linear stochastic systems the Markov blanket condition and the no-solenoidal-flow condition hold only in a narrow parameter range. The blanket needs fully symmetric coupling between agent and environment, with no perception-action asymmetry, which the authors call highly unusual for living systems. Even at noise 1e-3 (couplings +/-0.1) the true trajectory of the most likely internal state diverges from the marginal flow. The average-flow description loses history dependence. [a05, a06, a16, b01, b02, b03]
- Radomski and Dolega (2024): reading the FEP as the same thing as Hamilton's least-action principle leads to a dilemma; only a weak formal analogy survives. [d18]
- Reply side: Ramstead and Sakthivadivel (2022) accept that the technical results are accurate but say they do not undermine the principle. Ramstead, Sakthivadivel, Friston (2025, v2) argue the "map-territory" charge is itself a fallacy because a principle like calculus cannot be falsified directly. Sakthivadivel (2022) defines weak Markov blankets with the adiabatic theorem and says it proves Friston's conjecture that controlled, not strictly sparse, coupling is common (abstract only read; a proof, no simulation). [c23, a10, d19]
- Nonlinear tests of the blanket: Aguilera et al. (2022b) find that sparse connectivity does not give a blanket in coupled Lorenz systems or an asymmetric kinetic Ising model (equilibrium Ising works). Pearson (2026 preprint, one author, unreviewed) finds in Gray-Scott self-replicating spots that a flux-defined blanket screens only 37.7 to 40.2 percent of the linear dependence and raises nonlinear conditional mutual information by 73 percent. [d16, d17]

**2.5 What the dispute is about.** Both sides agree on the algebra (c23). They disagree on whether the principle claims anything about real organisms. The reading that fits all the evidence: the FEP is a modelling language. Its value lies in the models built with it, and those are judged like any other model, by fit and by use. [K01, K04]

## 3. Core findings with exact numbers

Nothing below is a human behavioural experiment on the FEP itself; the only biological data are the culture experiments. "Single-source" means one group or paper.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| The FEP is a nearly tautological mathematical principle; only specific models are falsifiable | Authors' own words; three independent lines (proponents, Colombo and Wright, Andrews) | a03, b06, a10, d03, d18 (K01) | [E] |
| Derivation needs a Markov blanket, NESS and restricted solenoidal flow; for linear weakly coupled systems these hold in a narrow range | Noise 1e-3, couplings +/-0.1, still diverges (Fig 5B) | a05, a16, b01 (K02) | [E] |
| The original free energy lemma fails by counterexample; blanket definitions are not equivalent | Counterexamples in Appendices A-C | a07, b04 (K03) | [E] |
| Blanket condition fails in nonlinear systems | Gray-Scott: 37.7 to 40.2% of linear dependence screened; nonlinear CMI 0.075 nats marginal, 0.130 given flux (+73%), 0.061 given boundary (-19%); about 566,000 instances per ensemble | d16, d17 (K19) | [C] (preprint; weak-blanket reply d19) |
| Proponents accept the technical results but dispute their consequence | n/a | c23, a10 (K04) | [C] |
| FEP has no fixed distinctive predictions; unrestricted variational family gives exact Bayes | n/a | c20, c21, c25 (K05) | [C] |
| EFE equals expected information gain only for exact posterior and deterministic observations | n/a | c22, b12 (K06) | [E] |
| EFE as belief-dependent utility; epistemic-only agents commit at chance | Epistemic-only success 50.1% Tiger, 25.1% Bandit, 0.0% Tileworld 6x6; best-success exploration weight 20 to 200, not 1 | c12, c14 (K07) | [S] |
| EFE vs same-horizon planning on toy POMDPs | Diagnosis 97.1 vs 89.2% success; Bandit 87.3 vs 69.6%; RockSample 8x8 66.5 vs 2.5%; 5 seeds x 1000 episodes | c13, c15 (K08) | [S] |
| Tuned information bonus beats EFE on success | Planning+IG (w=100): Diagnosis 99.3%, Bandit 99.8%, inspection 98.4% (33.38 scans) vs EFE 72.8% (14.81 scans); reward worse (Diagnosis -3.63 vs -1.50) | c13, c15, d09 (K08) | [S] |
| EFE edge is small and discount-sensitive | Cohen d on reward 0.07 (Diagnosis); success d = 0.33 (Diagnosis), 0.47 (Bandit); success edge +7.8 points falls to +1.0 at gamma 0.95 and reverses at 0.90 | d08 (K20) | [S] |
| Diagnosis reward is reported inconsistently inside one paper | -1.50 (table), -1.58 (bootstrap), -1.80 and -2.56 (other runs); success is stable | d07 (K08) | [S] |
| MCTS with EFE leaf value vs POMCP | Tiger H=10: 97.2 vs 89.7% (7.2 s vs 1.7 s per 200 episodes); Diagnosis 96.6 vs 71.5-73.1% | d10 | [S] |
| Active inference with a learned model: control sample efficiency | Under 100 epochs vs DDPG plotted to 1500 (about 10x), inverted pendulum and hopper, 5 seeds; exploitation term only for control | b14 (K09) | [E] with b16 (two groups, no LLM) |
| Deep active inference with tree search matches reward-maximiser with more coverage | dSprites and Animal-AI; reward per round similar; positions visited higher; no exact numbers in text | b16 (K09) | [E] with b14 |
| Clarify-before-commit with entropy-per-token rule | 0.0417 (about 112 tokens/task) to 0.375 (about 219); 1/24 to 9/24 held-out tasks; 48 tasks, tuned on 24; style hidden, answers simulated; clarification cost 24/48/72 tokens | a19, d11 (K10) | [S] |
| Frontier LLMs ask suboptimal questions in twenty questions | 7 models; binary tiers N=25 to 300, categorical 100/200/300 with 30 targets each; they shrink candidates each turn but need more questions than a DP oracle; gaps only in figures | c08, b20 (K11) | [S] |
| Information-gain question choice beats prompting on 20 Questions (not EFE) | Animals, success at 20 turns: GPT-4o-mini 44 prompt, 55 CoT, 78 Split, 88 BED-LLM; GPT-4o 45/62/83/93; Llama-3.1-8B 8/19/49/63; 100 targets, SE about 2.6 to 5; tokens not matched | d13 (K13) | [S] |
| Trained information-gain clarifier on tau-bench | Qwen3-1.7B retail 16.5 to 18.3%, airline 13.3 to 17.3%; five backbones +3.7% with 0.3 extra steps; without the info-gain term airline 17.3 to 10% | d14 | [S] |
| Orchestrator (multi-agent maze): free-energy benchmark plus orchestration | Solo 32.35% easy, about 30% medium (GPT-4.1-nano), 0% (GPT-5-nano); benchmark-only medium 72.22% and 80.0%; full medium 100% and 83.33%; hard 71.88% and 76.67%; 10 to 36 runs per cell; abstract's "3.03x over 11%" does not match results | b19, d05, d06 (K12) | [C] |
| Prakki active inference controller for LLM prompts | 33 prompt states, 11 search states, 3 info states, 7 modalities; shift to prompt testing after about 40 steps; no accuracy, baseline or run count | c01, c02 (K12) | [C] (demo) |
| Reflection-Bench: seven cognitive tasks, 16 models | Claude-3.5-Sonnet 68.78 (CoT), 68.23 (free output); o1-preview 66.57 and DeepSeek-Reasoner 64.56 (direct); seven models above 60 | b23 (K17) | [S] |
| Free-energy framing for attention-head pruning | 20% of GPT-2 heads: perplexity 28.4 to 33.4 (+17.6%), FLOPs -18%, throughput +22% (text says perplexity, evidence line says GSM8K: unresolved) | c19 (K14) | [S] |
| Cortical cultures self-organise to infer hidden sources; drugs shift as predicted | Diazepam n=127 electrodes (7 experiments), control 514 (30), bicuculline 129 (6); APV 965 control vs 296 electrodes (9 experiments); electrodes are not independent | b08 (K16) | [S] |
| No independent replication of Isomura 2023 found | 34 citing works, none titled as a replication or critique; earlier mismatch results may be stimulus-specific adaptation | d20, d21 (K22) | [S] |
| Human tests of predictive-coding claims are mixed | EEG: no significant expectation x repetition-suppression interaction (Tang 2018); not opened | d22 (K21) | [S] (snippet) |
| No test of the FEP itself on an LLM; no public-benchmark EFE-over-information-gain result | 4 web searches plus API sweeps, 2020-2026 | a24, c31 (K13) | [E] as a gap |

## 4. Mechanisms and models

All of these are decision rules, not claims about physics.

**4.1 Discrete active inference loop (Prakki-style).** [c01]
1. Define hidden state factors (33 prompt states, 11 search states, 3 information states).
2. Define observation modalities as discrete scores (7 modalities, each 0 to 10, scored by a GPT-4o-mini judge).
3. Keep a likelihood matrix A (state to observation) and a transition matrix B (action to state change). Learn A from counts.
4. Set a preference vector C over observations (-16.0 for low quality; info-state preferences -32, 8, 64).
5. For each policy of length 2, compute EFE = risk + ambiguity. Choose by softmax at policy precision 8.0, action precision 16.0, learning rate 50.0.
6. Act, observe the judge's scores, update beliefs, repeat.

Limits: fixed menu of prompts; an LLM judge produces the observations; no baseline. Using a model judge as selector conflicts with G5.

**4.2 EFE for question asking (Dutta).** [a18, a19]
- Candidate set of size N, uniform prior. Each question has a known split of candidates.
- With deterministic answers, epistemic value equals expected information gain, the entropy of the answer split.
- Cost-aware score: information gain per token of cost.
- Stop rule: ask only if the score exceeds a threshold (best 0.01), at most K_max questions (best 2).
- Greedy one-step information gain is not globally optimal; a dynamic-programming oracle gives the minimum expected question count and frontier models fall short of it. [c08, b20]

```
candidates = all; asked = 0
while asked < Kmax:
    q = argmax over menu of  H(answer split of candidates | q) / cost(q)
    if score(q) < threshold: break
    a = ask(q); candidates = filter(candidates, q, a); asked += 1
commit(best of candidates)
```
The model proposes the menu; the program computes splits and the argmax. This fits "code selects" (G5).

**4.3 EFE as belief-dependent utility (Cooper and Velasquez).** [c12, c14]
- Score a probe by expected reduction in belief entropy plus the expected pragmatic return of committing after the probe.
- Theory sets the information weight to 1. Epistemic-only agents never commit (50.1 percent on Tiger is chance), so a commit rule is required: commit when the pragmatic value of committing beats the value of one more probe.
- Their agent is a recursive tree search (sophisticated inference), compared with same-horizon planning that has no information term. [d10]
- A discount near 1 matters. At gamma 0.95 the advantage drops to +1.0 point. [d08]

**4.4 Prompt selection as a bandit (Dutta).** [c10, a20]
- Six prompts, Beta(1,1) prior each, Bernoulli reward on ARC-Challenge questions, base model gpt-4o, 400 training steps, temperature 0.
- Policies: round robin, Thompson sampling, knowledge gradient, mutual information, and an "EFE blend", a hand-made linear blend of MI and KG with decaying epistemic weight. It is not a derived free energy.
- Winner picked by posterior mean, checked on a shared validation subset. Numbers are in figures only.

**4.5 Planning with an exploration bonus.**
- Tschantz et al. (2019): learn an ensemble dynamics model; plan with the cross-entropy method; the epistemic term is ensemble disagreement. The headline control result used the exploitation term only. [b14, b15]
- Fountas et al. (2020): Monte Carlo tree search over EFE with a habit network to amortise search. [b16]
- Dao and Peter (2025): add the free energy of the expected future as an information bonus to MCTS with a cross-entropy method at the root. Text says it matches or beats stand-alone CEM and MCTS; table not read. [c18]

**4.6 The orchestrator benchmark.** [b19, d06]
Two executing agents plus an orchestration node on AMaze mazes. The "free energy benchmark" is feedback plus dynamic weights. The method text recasts the objective as maximising expected Bayesian surprise balanced against cost. No arm swaps this score for a plain progress score, so the free-energy content is not isolated.

**4.7 Free-energy language applied to transformers.** [c19]
Attention heads as agents; under a uniform-prior approximation coalition free energy equals the joint entropy of head outputs; triple interactions are negative (redundant). Used to choose heads to prune. Interpretive; not compared with a plain pruning rule in what was read.

**4.8 Culture experiment (Isomura).** [b08]
Rat cortical cultures on multi-electrode arrays get stimuli mixed from two hidden sources and come to respond selectively to the sources. Drugs that change excitability shift responses as predicted by a change in prior beliefs. An APV (NMDA blocker) test shows plasticity dependence. Tests were Wilcoxon and Mann-Whitney. This is the closest thing to a direct empirical test of the neural claims, and it is one group's data.

## 5. What holds up

**Holds up (established).**
1. The FEP cannot be falsified directly and its authors say so. [K01]
2. The derivation depends on conditions that hold in a narrow range for linear systems and fail in the nonlinear systems tested so far (contested for the nonlinear part). [K02, K19]
3. The original lemma and blanket definitions have technical errors. Proponents do not dispute the algebra. [K03, K04]
4. EFE is not "free energy in the future" and equals information gain only in special cases. [K06]
5. Explicit information seeking raises sample efficiency and coverage in control tasks with learned models (about 10x over DDPG in one paper; similar reward with more coverage in another). [K09]

**Does not hold up, or is missing.**
- No test of the FEP on an LLM. No public-benchmark win of EFE over a tuned information-gain probe. [K13]
- A tuned information bonus beats EFE on success on three of the toy tasks. EFE wins on cost. [K08]
- Discount sensitivity: success edge from +7.8 to +1.0 points at gamma 0.95. [K20]
- Reward effect size negligible (d = 0.07). [K20]
- Orchestrator and Prakki: no arm isolates the free-energy part. [K12]
- Isomura 2023: no independent replication; no non-FEP learning rule tested against it. [K22]
- Human tests of predictive-coding process claims are mixed; no pooled effect size found. [K21]

**Moderators found.**
- Planning horizon: standard active inference is Bellman optimal only at horizon 1. [b10]
- Discount factor: the edge depends on gamma near 1. [d08]
- Information weight: theory says 1; best success on toy tasks lay at 20 to 200. [c14]
- Coupling symmetry: the blanket holds only with symmetric coupling. [a06]
- Task structure: on structural inspection (over 65,000 states) EFE ties planning (72.8 vs 73.7) and loses to Planning+IG (98.4). [c15]
- Question asking: the clarify arm used about twice the tokens (219 vs 112) and the answers were simulated. [d11]

**Interventions that worked (author-reported, toy or synthetic tasks).**
- Targeted clarifying questions chosen by entropy per token (+0.33 compliance on 24 held-out tasks). [a19]
- Expected-information-gain question choice on 20 Questions (Animals, GPT-4o-mini 44 to 88; the Split probe at 78 is the honest baseline, so the gain over a good plain probe is 10 points). [d13]
- Information-gain reward for a trained clarifier (+1.8 to +4.0 points on tau-bench). [d14]
- An explicit epistemic term for exploration in control. [b14]

**Interventions that did not work or were not shown.**
- The epistemic term alone (chance-level commitment). [c14]
- EFE over a tuned information bonus on success. [d09]
- Free-energy-language pruning is not compared with a plain pruning rule; perplexity rises 17.6 percent. [c19]
- Prakki: no baseline at all. [c02]

**Independence warning.** Prakki is one paper (a21, b18, c01-c03). Dutta is one paper (a18-a20, b20-b22, c07-c11, d11, d12). Cooper and Velasquez is one paper (c12-c15, d07-d10). The LLM section rests on about seven independent sources, not 40 lines. [critique.md]

## 6. Language models

| Study | Task | Arms and result | Tokens matched? | Public benchmark? |
|---|---|---|---|---|
| Dutta 2026 [c08] | Twenty questions, 7 frontier LLMs | All shrink the candidate set each turn; all need more questions than the DP oracle | n/a | No (own tables) |
| Dutta 2026 [a19] | Clarify before generating, 48 tasks | 0.0417 (112 tokens) to 0.375 (219 tokens) | No (clarify arm uses about 107 more) | No |
| Dutta 2026 [c10] | Prompt choice, ARC-Challenge, gpt-4o | 5 policies; figures only | Budget cap 400 questions or 120,000 tokens | Yes, numbers not extracted |
| Choudhury et al. 2026 [d13] | 20 Questions, Animals, 100 targets | 44 / 55 / 78 / 88 (GPT-4o-mini); 45 / 62 / 83 / 93 (GPT-4o); 8 / 19 / 49 / 63 (Llama-3.1-8B) | No | Public-style |
| Deng 2026 [d14] | tau-bench clarification | +1.8 pts retail, +4.0 pts airline (Qwen3-1.7B) | 0.3 extra steps | Yes (tau-bench) |
| Beckenbauer 2025 [b19] | Maze orchestration | Solo about 30% to 72-100% | No | Maze env, authors' setup |
| Prakki 2024 [c02] | Prompt and search choice | Qualitative | n/a | No |
| Wang 2024 Reflection-Bench [b23] | 7 cognitive tasks | Best 68.78 | n/a | Public benchmark |

**How LLMs behave.**
- LLMs ask reasonable questions, not optimal ones. They narrow candidates every turn, yet need extra questions over the oracle. [c08, b20]
- Plain prompting for question choice is weak (44 percent at 20 turns, GPT-4o-mini). Chain of thought helps (55). A tuned splitting heuristic helps more (78). Explicit information-gain computation helps further (88). [d13]
- The gain is larger for weaker models (Llama-3.1-8B: 8 to 63). This fits G12: where the base model has a foothold, structure helps. [d13]
- Belief updating on oddball, reversal, N-back and bandit tasks falls into three tiers across 16 models; weakest on meta-reflection. [b23]

**What changed behaviour, by how much.**
- Computing information gain outside the model: +33 to +48 points over prompt-only on Animals 20 Questions (88 vs 44 GPT-4o-mini; 93 vs 45 GPT-4o). Over a tuned plain probe: +10. [d13]
- A clarification step with token cost in the objective: 0.0417 to 0.375, with token cost doubling. [d11]
- A trained clarifier: +3.7 percent averaged over five backbones. Removing the information-gain term: airline 17.3 to 10 percent. [d14]

**What was not found.**
- No study replaces the EFE decision rule with a plain information-gain rule at equal tokens on an LLM. [K13]
- No study tests the closed action-perception loop prediction (Kulveit, von Stengel, Leventov 2023: LLMs fit the active inference frame except for a tight loop between acting and seeing effects). [b17, c04-c06]
- Position papers (Wen 2025, safer-AGI 2025, de Vries 2026) have no measured results. [c16, c17, c29]

**Reading across.** What helps is information gain computed outside the model plus a commit rule. Nothing in the data requires the free-energy framing. The framing contributes a pragmatic term, a stop threshold and a cost term, and these are what a test should isolate.

## 7. What our agent should take

Schema parts: G guardrails, S states, O operators, memory (SCHEMA.md section 5). Marks: [E], [S], [C].

### Add now (established)

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| A1 | Do not add FEP, "minimise surprise" or "free energy" wording or a free-energy score to prompts or the controller. The principle gives no procedure and is unfalsifiable; no LLM test supports it. Add one line to section 4b "Not to add". | 4b | [E] | K01, K02, K13; a03, b06, a10, a24, c31 |
| A2 | When code picks the next probe (S6 impasse, open-mode analogue search), score information gain and commit value together; never rank probes on information gain alone. This is a rule against a failure mode, not a new state. | O, code-selected under G5 | [E] that EFE is not plain information gain (K06); [S] for the chance-level commit failure (K07) | c22, b12, c14 |
| A3 | Translate any later claim that the agent "should minimise free energy" into a measurable rule (threshold, cost, commit rule) before it is considered. | process | [E] | K01, K04 |

Nothing else meets the schema's bar of two independent sources with a transferable effect.

### Test first

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| T1 | Information-gain-per-token probe choice (code computes splits, model proposes the menu) against a plain probe at equal tokens on a public benchmark | O, S6 | [S] | K10, K11, K13; d13, a19, c08 |
| T2 | Clarify before commit when a task is underspecified (at most 2 questions, only above a gain-per-token threshold) | S1 / S0 | [S] | K10; a19, d11, d12, d14 |
| T3 | Explicit candidate-set tracker for question and probe tasks | S4, S6 | [S] | K11; c08, b20 |
| T4 | EFE-shaped probe (pragmatic term plus commit rule) vs tuned information bonus | O | [S] | K07, K08, K20; c13, d08, d09 |
| T5 | Code-computed novelty term in open mode | S3 open, memory | [S] | K09; b14, b16 |
| T6 | Closed act-observe loop vs open-loop reasoning | S | [S] | K15; b17, c04 |
| T7 | Mode selection by bandit (knowledge gradient or Thompson) for S0 | S0, memory | [S] | c10, a20 |
| T8 | Free-energy-style progress score vs plain progress score in multi-agent runs | none yet | [C] | K12; b19, d06 |
| T9 | Reflection-Bench subset as an outside probe of belief updating | G | [S] | K17; b23 |

## 8. Concrete tests on our bench

All arms get the same token budget counted from the first token, setup included (G7). Aim for 100 items per arm (SE about 4.5 points at 50 percent), enough to see a 10-point effect.

| Test | Item type | Arms (equal tokens) | Metric | Expected effect |
|---|---|---|---|---|
| T1 | Twenty-questions tables (100 to 300 items, 8 attributes) plus a public guess-the-entity set | (a) model asks freely; (b) plus CoT; (c) Split-style heuristic in code; (d) code-computed information gain per token; (e) information gain plus commit value, tuned weights | Success within 20 turns; extra questions over the DP oracle | (d) over (a): +30 or more points on weaker models; (d) over (c): up to +10; (e) over (d): 0 to +3, probably noise |
| T2 | Underspecified tasks with a guessable hidden preference (tone, length, format), simulated answers plus 20 tasks with real human answers | (a) no questions; (b) no questions plus self-elaboration spending the same extra tokens; (c) ask-all menu; (d) threshold rule, Kmax 2 | Verifier pass rate | (d) over (a): +25 points as in Dutta; over (b): smaller, perhaps +15; if (b) matches (d) the gain was tokens |
| T3 | T1 tables with 4 to 8 attribute filters | (a) model tracks the set in its own text; (b) code tracks and shows the live candidate list | Questions to solution | (b) fewer extra questions; size unknown (no numbers in text) |
| T4 | Toy diagnosis and bandit tasks with an LLM proposing probes, plus T1 | (a) tuned information weight (grid 0.01 to 200); (b) weight 1 plus commit value; (c) epistemic only; (d) pragmatic only | Success; reward; probes used | (c) at chance; (a) high success and more probes; (b) fewer probes, lower success; reward gap small (d near 0.1) |
| T5 | Open-mode idea items from NoveltyBench | (a) code-tracked direction history only; (b) plus a code novelty bonus by embedding distance to history | Distinct-answer score; quality pass rate | (b) more distinct directions at some quality loss; net gain unknown |
| T6 | Multi-step tool tasks (retrieval plus compute) | (a) single-shot reasoning; (b) act-observe loop, one observation per step | Accuracy; Brier score | Loop wins on accuracy; calibration is the new question |
| T7 | Mixed set of 6 problem classes | (a) fixed mode; (b) round-robin trial; (c) Thompson sampling over modes; (d) knowledge gradient | Accuracy over 400 steps; regret | (c) and (d) near the best fixed mode; no gain over (c) expected |
| T8 | Maze or multi-step planning with two agents | (a) solo; (b) plain progress score feedback; (c) free-energy-style score; (d) orchestrator without either | Success, 25+ runs per cell | If (b) equals (c), drop the label |
| T9 | Reflection-Bench subsets (oddball, WCST, reversal, meta-bandit) | (a) plain; (b) schema | Subscore | Outside check; no expected effect stated |

## 9. What does not transfer, and why

- **The physics.** NESS, Markov blankets and solenoidal flow describe stochastic dynamical systems. A scaffold is a program of discrete calls. No evidence blankets exist there, and the blanket condition fails even in several non-LLM nonlinear systems. [K02, K19]
- **"Minimise surprise" as a goal.** Pure surprise minimisation favours staying with the predictable; the epistemic term is added separately, and the plain future extension of free energy discourages exploration. [b12, c14]
- **Per-token cost.** For LLMs the price of asking is tokens plus context pollution. Dutta used synthetic costs (24, 48, 72 tokens), not validated against real latency or error. [d11]
- **Simulated answers.** All question-asking numbers use truthful or simulated answers. Real users are noisy and impatient. [c11, d12]
- **Brain-level claims.** Culture data are rat neurons, electrodes as units, one group. [K16, K22]
- **Judge-based observation models.** Prakki uses an LLM judge to produce observations; G5 forbids a model judge as selector without safeguards. [c01]
- **Hand-listed menus.** Discrete models need a fixed action menu. Open-ended thinking has none; menu proposals by the model are not guaranteed to cover the space. [c03]
- **Verbal confidence.** Precision weighting in the theory is about belief precision, not the model's stated confidence, which section 4b already excludes.
- **Pruning and compression.** The free-energy label on head pruning is interpretive. [c19]

## 10. Open questions

1. Does an EFE probe beat a tuned information-gain probe at equal tokens on a public LLM benchmark? Nobody has run it. [Gap 1]
2. Does the clarification gain survive a matched-token self-elaboration baseline? Analytically yes (hidden style); never measured. [Gap 2]
3. Do independent groups replicate Isomura 2023, and does a non-FEP learning rule reproduce it? [Gap 4]
4. What does the free-energy score add to the Orchestrator over a plain progress score, at larger n? [Gap 5]
5. Do LLM agents with a tight act-observe loop differ in calibration from open-loop ones? [Gap 6]
6. Pooled effect sizes for human tests of predictive-coding process claims (precision weighting, repetition suppression) are missing; only secondary summaries were found. [Gap 7]
7. Does the weak-blanket reply (Sakthivadivel 2022) hold for nonlinear systems? Only the abstract was read. [Gap 9]
8. Does sophisticated inference beat one-step EFE in an LLM-sized planning task? Only toy POMDPs (horizon 2 to 3) exist. [Gap 10]
9. Which exploration weight does an LLM scaffold need? Theory says 1; toy results say 20 to 200; discount changes the edge.
10. Is the 17.6 percent perplexity rise in head pruning on GSM8K or a language-modelling set? The paper is inconsistent. [c19]
11. Are the Diagnosis reward numbers consistent in the released code (github.com/PatrickAllenCooper/rho_aif)? Not run. [d07]

## 11. Sources

[V] opened (full text read); [M] snippet or metadata only.

**Founding and physics**
- [V] Friston (2019) A free energy principle for a particular physics. https://arxiv.org/abs/1906.10184
- [V] Friston et al. (2023) The free energy principle made simpler but not too simple. https://arxiv.org/abs/2201.06387
- [V] Fields, Friston, Glazebrook, Levin (2021) A free energy principle for generic quantum systems. https://arxiv.org/abs/2112.15242
- [V] Da Costa, Friston, Heins, Pavliotis (2021) Bayesian mechanics for stationary processes. https://arxiv.org/abs/2106.13830
- [V] Ramstead et al. (2023) On Bayesian mechanics. https://arxiv.org/abs/2205.11543
- [M] Friston (2010) The free-energy principle: a unified brain theory? https://doi.org/10.1038/nrn2787
- [M] Friston (2013) Life as we know it. https://doi.org/10.1098/rsif.2013.0475

**Decision theory**
- [V] Da Costa, Sajid, Parr, Friston, Smith (2023) Reward maximisation through discrete active inference. https://arxiv.org/abs/2009.08111
- [V] Da Costa, Tenka, Zhao, Sajid (2024) Active inference as a model of agency. https://arxiv.org/abs/2401.12917
- [V] Millidge, Tschantz, Buckley (2021) Whence the expected free energy? https://arxiv.org/abs/2004.08128
- [V] Millidge, Tschantz, Seth, Buckley (2020) On the relationship between active inference and control as inference. https://arxiv.org/abs/2006.12964
- [V] Tschantz, Baltieri, Seth, Buckley (2019) Scaling active inference. https://arxiv.org/abs/1911.10601
- [V] Fountas, Sajid, Mediano, Friston (2020) Deep active inference agents using Monte-Carlo methods. https://arxiv.org/abs/2006.04176
- [V] Dao and Peter (2025) Boosting MCTS with free energy minimization. https://arxiv.org/abs/2501.13083
- [V] Ghent group (2022) The free energy principle for perception and action: a deep learning perspective. https://arxiv.org/abs/2207.06415
- [V] Cooper and Velasquez (2026) Expected free energy as belief-dependent utility for rho-POMDPs. https://arxiv.org/abs/2607.16981
- [M] Torresan (2025) Active inference for action-unaware agents. https://arxiv.org/abs/2508.12027
- [M] EFE planning as variational inference (search summaries). https://arxiv.org/abs/2511.18955

**Critiques and replies**
- [V] Gershman (2019) What does the free energy principle tell us about the brain? https://arxiv.org/abs/1901.07945
- [V] Biehl, Pollock, Kanai (2021) A technical critique of some parts of the free energy principle. https://arxiv.org/abs/2001.06408
- [V] Aguilera, Millidge, Tschantz, Buckley (2022) How particular is the physics of the free energy principle? https://arxiv.org/abs/2105.11203 (journal: https://doi.org/10.1016/j.plrev.2021.11.001)
- [V] Aguilera, Poc-Lopez, Heins, Buckley (2022) Knitting a Markov blanket is hard when you are out-of-equilibrium. https://arxiv.org/abs/2207.12914
- [V] Pearson (2026) Does a flux-defined Markov blanket screen self-replicating Gray-Scott spots? https://arxiv.org/abs/2610.27235
- [V] Ramstead and Sakthivadivel (2022) Some minimal notes on notation and minima. https://arxiv.org/abs/2204.13576
- [V] Ramstead, Sakthivadivel, Friston (2025 v2) On the map-territory fallacy fallacy. https://arxiv.org/abs/2208.06924
- [V] Sakthivadivel (2022) Weak Markov blankets in high-dimensional, sparsely-coupled random dynamical systems (abstract only). https://arxiv.org/abs/2207.07620
- [V] Colombo and Palacios (2021) Non-equilibrium thermodynamics and the free energy principle in biology. https://doi.org/10.1007/s10539-021-09818-x
- [V] Colombo and Wright (2021) First principles in the life sciences: the free-energy principle, organicism, and mechanism. https://doi.org/10.1007/s11229-018-01932-w
- [V] Radomski and Dolega (2024) Forced friends: why the free energy principle is not the same as the least action principle. https://doi.org/10.3390/e26090797
- [M] Andrews (2021) The math is not the territory. https://doi.org/10.1007/s10539-021-09807-0
- [M] Sanchez-Canizares (2021) The free energy principle: good science and questionable philosophy in a grand unifying theory. https://doi.org/10.3390/e23020238 (metadata only)

**Biology**
- [V] Isomura, Kotani, Jimbo, Friston (2023) Experimental validation of the free-energy principle with in vitro neural networks. https://pmc.ncbi.nlm.nih.gov/articles/PMC10406890/
- [V] Yaron et al. (2025) Dissociated neuronal cultures review. https://arxiv.org/abs/2501.18772
- [V] Europe PMC citation list for Isomura 2023. https://www.ebi.ac.uk/europepmc/webservices/rest/PMC/PMC10406890/citations
- [M] Isomura and Friston (2018) In vitro neural networks minimise variational free energy. https://doi.org/10.1038/s41598-018-35221-w
- [M] Isomura, Kotani, Jimbo (2015) Cultured cortical neurons can perform blind source separation. https://doi.org/10.1371/journal.pcbi.1004643
- [M] Tang et al. (2018) Prediction error and repetition suppression have distinct effects on neural representations of visual information. https://elifesciences.org/articles/33123 (page blocked; search summary)

**Language models and AI**
- [V] Dutta, Ramachandran, Sra (2026) Active inference as context acquisition for AI agents. https://arxiv.org/abs/2608.19202
- [V] Choudhury et al. (2026) BED-LLM, expected information gain for 20 Questions. https://arxiv.org/abs/2508.21184
- [V] Deng et al. (2026) Uncertainty-aware clarification in LLM agents with information gain. https://arxiv.org/abs/2606.03135
- [V] Prakki (2024/2025) Active inference for self-organizing multi-LLM systems. https://arxiv.org/abs/2412.10425
- [V] Beckenbauer, Loewe, Zheng, Brintrup (2025) Orchestrator. https://arxiv.org/abs/2509.05651
- [V] Kulveit, von Stengel, Leventov (2023) Predictive minds: LLMs as atypical active inference agents. https://arxiv.org/abs/2311.10215
- [V] Wen (2025) The missing reward: active inference in the era of experience. https://arxiv.org/abs/2508.05619
- [V] A framework for inherently safer AGI through language-mediated active inference (2025). https://arxiv.org/abs/2508.05766
- [V] Wang et al. (2024) Reflection-Bench. https://arxiv.org/abs/2410.16270
- [V] Bouchaffra (2026) A game-theoretic free energy analysis of higher-order synergy in transformers. https://arxiv.org/abs/2605.09515
- [V] de Vries (2026) Active inference for physical AI agents (position; no numbers extracted). https://arxiv.org/abs/2603.20927

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 5 established claims: 3 confirmed as written, 2 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **B03.02-K01** (now single-source: the sources are not independent). The supporting statements (almost tautological, like least action, only specific models falsifiable) come only from Friston-co-authored papers (Friston 2023, Ramstead-Sakthivadivel-Friston); the independent sources (Colombo and Wright; Radomski and Dolega) dispute the tautology and least-action readings, so the claim states a proponents' position as fact.
- **B03.02-K09** (reworded: the sources support less). Tschantz's pendulum/hopper result used the extrinsic (exploitation) term only and ignored the epistemic term (exploration was tested separately, on MountainCar); in Fountas 2020 the comparison with a reward-maximising baseline (similar reward, more positions visited) is on dSprites, while Animal-AI is a planning demo trained off-policy. Corrected claim: Tschantz et al. 2019: an active-inference agent with a learned model, using only the extrinsic-value term, reached strong control in under 100 epochs, about an order of magnitude fewer than DDPG, on inverted pendulum and hopper (5 seeds), and separately its epistemic term gave more state-space coverage on MountainCar; Fountas et al. 2020: on dSprites, deep active-inference agents collected rewards about as well as a reward-maximising baseline while visiting more positions.
- **B03.02-K03** (now single-source: only one opened source, code check).
- **B03.02-K18** (now single-source: only one opened source, code check).
