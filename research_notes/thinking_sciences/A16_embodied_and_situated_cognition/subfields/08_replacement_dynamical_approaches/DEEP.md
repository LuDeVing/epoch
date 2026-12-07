# Replacement / dynamical approaches: deep document

*Subfield A16.08. Built from evidence_a-d.jsonl (ids a01-a27, b01-b28, c01-c26, d01-d16), claims.jsonl (A16.08-K01 to K30) and critique.md in this folder. Evidence ids are quoted in brackets. No new searching was done. Items marked "not re-verified" were seen only in snippets or were not re-opened in the cross-check.*

---

## 1. What it is

The "replacement" camp in embodied cognition says the classical picture is wrong. The classical picture is: the mind holds symbols that stand for the world, and a central processor works on them. The replacement camp wants to drop that picture, not just add a body to it. It offers two substitutes.

- **Robots with no central world model (Brooks).** Intelligence is built from stacked layers of simple finite-state machines. Each layer links sensors to actions. Higher layers can suppress lower ones. The world is its own model. [a01, a02]
- **Cognition as a dynamical system (Van Gelder, Thelen and Smith, Beer).** A cognitive system is a set of variables that change over time under coupled equations. Behaviour is explained by attractors, stability, bifurcations and trajectories, not by stored symbols and rules. [a18, a19, a20]

The founding empirical case is the infant "A-not-B" error. An infant reaches for a toy hidden at place A several times. The toy is then hidden at B. After a short delay the infant reaches to A again. The classical reading is a missing or weak object concept. The dynamical reading (Thelen, Schoener, Scheier, Smith 2001) is that the error is a decision in a motor planning field, pulled by a memory trace of earlier reaches. No object concept is needed. [a07, a24]

**Why it is in our research.** Our agent is one language model run through a fixed scaffold (guardrails G1-G12, states S0-S9, operators O1-O8). The replacement camp is, in spirit, against a fixed procedure and against central control. So this subfield is mostly background, and the schema row marks it "Low; conflicts with a fixed procedure".

**What is still useful.** Two things survive.

1. **Diagnostics.** Dynamical language fits what happens when an LLM is looped on itself. Loops contract to attractors, fall into short cycles, and get stuck on repeated context. Those are failure modes the scaffold should watch for. [b12, c11, c01]
2. **A human-to-LLM bridge.** Han et al. (2024) turned the A-not-B task into text and measured LLMs. This is the only direct test of a replacement-camp task on LLMs. [c01]

**What it does not give.** No measured benefit of pure reactive control over plan-then-act in LLM agents. No new operator. Section 4b of the schema stays closed.

Links to subfields researched in parallel (not covered here): Enactivism; Free energy principle; Connectionism and distributed representation; Habits versus goal-directed action; Core knowledge; Red-team failure modes. The earlier A16 documents on extended mind and embodied concepts are the neighbours.

---

## 2. History and theories in depth

### 2.1 Brooks and the physical grounding hypothesis (1987-1991)

- **Claim.** For simple-level intelligence, "explicit representations and models of the world simply get in the way. It turns out to be better to use the world as its own model." [a01]
- **Argument type.** Engineering practice plus an evolution timeline. Life about 3.5 billion years ago; vertebrates about 550 million; insects 450 million; modern humans 2.5 million; agriculture 10,000; writing under 5,000. The point: most of evolution went into perception and action, and the "reasoning" part is a thin recent layer. [a01]
- **Attack on abstraction.** AI researchers hand the reasoner a clean description of the scene (blocks world, MYCIN). Brooks says that step is the hard part of intelligence, and it was done for the program by the researcher. [a03]
- **Subsumption architecture.** Layers of augmented finite-state machines. Higher layers suppress or inhibit messages of lower layers for a fixed time constant. No central locus of control. Example robot: ring of 12 sonars read once per second. Layer 1 avoids objects (inverse-square repulsion). Layer 2 wanders (new random heading about every 10 s). Layer 3 explores. Messages were 1 bit on the small robots and 24 bits on larger ones. [a02]
- **Build method.** Finish and debug each layer before adding the next. Genghis (six legs, 12 motors, 12 force sensors, 6 pyroelectric sensors) was built incrementally in about 8 layers with no deletion of working layers and no central leg-coordination store. Herbert (24 loosely coupled 8-bit processors, 30 infrared sensors, 15 arm behaviours) found and took soda cans from desks. [a05, a06]
- **Against connectionism.** Brooks said no connectionist had driven a real robot in a real environment; subsumption wiring has fixed topology and no learned weights. [a04]
- **Limits Brooks states himself.** By mid-1987: 3 layers on hardware, 6 in simulation. A fourth robot was planned with about 14 layers. Learning was shown only as an isolated module with dangling inputs and outputs. Nobody knew if layers would scale to about 14. There is no quantitative performance table in the 1991 paper. [a26, b17]
- **Critique.** Mueller (2007) says Brooks's real break is with central control, not with representation. His machines carry as much representation as classical AI (sonar returns as repulsive forces, level-IV map-like models). Brooks himself later backs off to "no central representation". [b18, c19] Status: contested.

### 2.2 Van Gelder's dynamical hypothesis (1998)

- Two parts. The **nature hypothesis**: cognitive systems are dynamical systems. The **knowledge hypothesis**: they are best understood with dynamical tools. The Watt governor is the standard example (a valve held by a spinning arm, no computation, no symbols). [a18, c25]
- Beer (the AI Handbook chapter) notes that even many advocates do not hold Van Gelder's exact form. Critical replies (Eliasmith 1997, Grush 1997, Bechtel 1998, Van Leeuwen 2005) focused on it. [a18]
- Thirty years on, a special issue ("The Dynamical Hypothesis Three Decades Later", Topics in Cognitive Science vol 18 issue 3, 2026) reopens it. Beer: the bare idea of a dynamical system is too weak to be a scientific theory, and dynamical approaches are too varied for one hypothesis. Gorman (abstract only): interpersonal coordination data support the knowledge hypothesis but not the nature hypothesis. Paxton (abstract only): seven dynamical principles, with emergent behaviour, context sensitivity and attractors best covered so far. [a19, a21, a22]

### 2.3 Beer and minimally cognitive agents (2003, 2023-26)

- Beer evolved a continuous-time recurrent neural network to catch circles and avoid diamonds with a ray-sensor body. Best agent: 99.83% on 24 evaluation trials after 80 generations, and 97.08% on 10,000 random trials. 14 runs with different seeds; 7 reached above 90% on average. [a16]
- Section 9.3, "Stalking the wily representation": neural states that seem to track an object fail to track it in some cases. A misrepresentation story would need an external reference frame. Behaviour comes from tight coupling and a brief sensory difference amplified by the dynamics. [a17]
- Beer's technical point (2023 online, 2026 issue): behaviour belongs to the coupled brain-body-environment system. A purely reactive agent is just a function. An agent with internal state is a dynamical system. Brain, body and environment alone are non-autonomous subsystems; their isolated dynamics differ from their coupled dynamics. [a19, a20]

### 2.4 Thelen and Smith: the dynamic field theory of the A-not-B error (2001)

- **Model.** Motor planning field. Inputs: the task input (two identical covers), a specific input (cue at the hiding place) and a memory of earlier reaches. Time step 50 ms; 10 s per reach; six reaches with the cue at A, then two at B; 500 stochastic repetitions per condition; motor-field parameters fixed at 500 ms time scale, w_i = 1, w_e = 2. [a07]
- **Effects it reproduces.** Delay-by-age interaction (8-month-olds err at 3 s delay; 10-month-olds need 5 s). Error appears only after repeated A reaches. Without pre-training, only 35% of infants were right on the first A trial versus over 75% with it. The model gives the canonical error from about 7 to 12 months. [a08]
- **Novel predictions.**
  - Infants perseverate on lids alone with no hidden object. In a lids-only task, a cue perturbation to the opposite side after 5 reaches left infants at A; after 1 or 3 reaches it moved them. For 9-month-olds: 9 erred on both B trials, 3 on only the first, 5 were correct on both. [a09]
  - Cue strength table: four input levels by no-delay versus delay. Level 1: random / errors. Level 2: random-to-correct / errors. Level 3: correct / random. Level 4: correct / correct. [a11]
  - Very young infants should not perseverate. Clearfield et al. (2006): correct reaching at 5 months, perseveration at 7 and 8 months (abstract only). [a13]
- **Resolution of a literature conflict.** Wellman, Cross and Bartsch (1986) reported number of A trials "consistently unrelated" to performance. Marcovitch and Zelazo (1999) found the opposite. Thelen et al. say the training reaches before the "official" A trials differ across studies. [a10]
- **Contrast with Diamond.** Diamond (1985, 1990): the error is immature prefrontal inhibition. Thelen et al. say their model gives inhibition-like behaviour without an inhibitor and simulates prefrontal patients and monkeys. [a27]

### 2.5 Rival accounts

- **Munakata (1998), graded representations.** A connectionist network with latent traces (weights changed by processing) and weaker active traces (held activity). It makes the error without a symbolic object concept. It responds to A on 96% of B trials in the gaze system and 92% in the reach system, predicts a U-shaped curve at long delays, and reproduces the standard variants. [a14, b04]
- **Wellman et al. 1986** (cited by Munakata): four factors reduce the error: older age, shorter delay, more hiding places, distinct hiding places. [a15]
- **Marcovitch and Zelazo (1999)**, logistic meta-analysis of 107 data points to Sept 1997: correct search rises with age and distance between places, falls with delay and number of A trials. Fit: correct = L(-1.84 + .24 age - .30 delay) on the original set; L(-1.25 + .21 age - .25 delay) on the updated set. Seen only in snippets; **not re-verified**. [b05]
- **Hierarchical competing systems (Marcovitch and Zelazo; Miller and Marcovitch).** A habit system competes with a representational system. Labelling prompts reflection that strengthens the representation. [b26]
- **Schutte and Spencer** compare field theory with the Marcovitch-Zelazo model in three-year-olds; some data did not decide between them (snippet only). [b19]
- **Summary.** Three accounts (inhibition, graded latent memory, dynamic field) agree on delay and A-trial effects and differ on whether the error says anything about the object concept. Spencer et al. say it does not; Munakata says it can. [b20, a27] Status of the dispute: unresolved.

### 2.6 Human-to-LLM transfer and the 2025-26 wave

- **Han et al. (2024).** The text A-not-B task. [c01]
- **LLM loops as dynamical systems (2025-26).** Tacheny, Ko and Geiping, Gurkan et al., Kaplanski, Vasilenko, Jaca et al., Chytas and Singh, Fernando and Guitchounts. Most use embedding-space metrics, one model, small models. [b12, b13, c06-c12]
- **Brooks-lineage LLM agents.** Maruyama et al. (11 modules, 14-hour humanoid run), Zhang and Lu (layered "instinct" design, no experiments), Liss et al. (dynamical control of two agents). [b16, c15, c16, c17]

---

## 3. Core findings with exact numbers

Status: E established, S single-source, C contested, H human-only, M older or small models only.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Subsumption robots run with no central model | 3 hardware layers, 6 in simulation; Genghis about 8 layers; Herbert 24 processors, 15 arm behaviours; no performance table | Brooks 1990, 1991 [a02, a05, a06, b17] | S |
| Brooks reports learning and layer count did not scale | target about 14 layers never reported; learning only as a dangling module | Brooks 1991 [a26] | S |
| Brooks's break is with central control, not representation | philosophical argument, no data | Mueller 2007 [b18, c19] | C |
| A-not-B depends on delay and age | 8-month-olds err at 3 s; 10-month-olds at 5 s | Thelen et al. 2001 [a08] | E (H) |
| A-not-B depends on number of A reaches | 1 A trial: bias vs zero t(17)=0.41 ns; 3 A trials: t(17)=5.82, p<.001; 1A vs 3A F(1,10)=6.64, p<.05 | Spencer et al. 2001 Exp 4 [b02] | E (H) |
| First-A-trial accuracy with pre-training | 35% without vs over 75% with | Thelen et al. 2001 [a08] | S (H) |
| Bias is not limited to infancy | 2-year-olds, N = 92 across 5 experiments; Exp 1 F(1,10)=31.54, p<.001; Exp 2 N=28, F(3,24)=38.21, p<.001; A-trial error under 1 inch | Spencer et al. 2001 [a12, b01] | E (H) |
| Errors persist when A varies over 8 inches | errors toward the average A location (graded, broad memory) | Spencer et al. 2001 Exp 5 [b03] | S (H) |
| Error appears with lids alone (no hidden object) | 9-month-olds: 9 erred on both B trials, 3 on one, 5 on none | Thelen et al. 2001 [a09] | S (H) |
| Young infants do not perseverate | correct at 5 months; perseverate at 7 and 8 months | Clearfield et al. 2006, abstract only [a13] | S (H, not opened) |
| Perseveration without reaching or delay | looking times 40.5 s (SD 15.5) vs 31.5 s (SD 11.9), F(1,28)=4.46, p<.05; 12 of 16 looked longer at narrow; groups of 16; Exp 4 not significant | Aguiar and Baillargeon 2003 [b08, d05] | S (H) |
| Different familiarization event changes perseveration | pooled different-event 37.2 vs 29.1 s, F(1,60)=8.94, p<.005; same-event 34.3 vs 34.2 s; interaction F=4.30, p<.05 | Aguiar and Baillargeon 2003 [b25] | S (H) |
| Pull toward A shrinks over repeated B trials | 3A condition B-trial error 6.00, 5.83, 1.50 on B1-B3; trial effect F(2,10)=5.03 | Spencer et al. 2001 [b02] | S (H) |
| Labels reduce toddler perseveration | N=153, M=33 months; first B correct 75% vs 60%, chi2(1)=3.59, p<.10; trend chi2=4.78, p<.05; error run 2.27, 1.08, 0.68, 0.37 (none, picture, name, child's own label); low-error subsample n=91: 86% vs 62%, chi2(1)=6.49, p<.05, phi=.27 | Miller and Marcovitch 2011 [b07, b26] | S (H) |
| Dogs perseverate in a detour task | N=30, 10 per condition; trial 1: 9 of 10 perseverated in each; errors over 4 trials: control 11/40, pointing 10/40, demonstration 13/40; BF=0.329 | Neilands et al. 2021 [b09] | S (animal) |
| Dynamic-systems pointing test in adults | delay effect F(1,68)=7.83, p<.01; first B pointing 13.0 vs 12.6 degrees control; post hoc t(5)=3.12, p=.026 only for A-left, 6 s delay | Commentary in Thelen et al. 2001 [a25] | S (H, weak) |
| Evolved agent catches circles, avoids diamonds | 99.83% on 24 trials; 97.08% on 10,000 random trials; 7 of 14 seeds above 90% | Beer 2003 [a16] | S (model) |
| LLM A-not-B: streak of same answers cuts accuracy | Qwen1.5-7b arithmetic 62% to 22% (-64.5%) at 3 shots; 36% to 6% (-83.3%) at 25 shots; Llama3-8b 50% to 28% (-44.0%); Qwen1.5-72b 92% to 62% (-32.6%); Llama3-70b 96% to 90% (-6.2%); 100 samples per cell | Han et al. 2024 [a24, b10, d02] | E for 2024 open models; M; one group |
| LLM A-not-B dose and size | at 25 shots, large models -8.7% avg, small -20.8% | Han et al. 2024 [c02] | M |
| LLM A-not-B task moderator | arithmetic worst; SciQ near 0 (drop up to 1.5%, contamination possible); some cells rise (Qwen1.5-7b on MathQA, A/B token bias) | Han et al. 2024 [b28, c01] | M |
| Self-explanation helps only partly | Llama3-8b arithmetic: 48% (0 shots), 36, 24, 16, 18% (25 shots) | Han et al. 2024 [c03] | M |
| Humans do not show the LLM effect | largest group gap 2.0% (2 + 2 undergraduates, 10 MCQs) | Han et al. 2024 [c03] | S (tiny) |
| Better pretraining beats size | Llama2-70b dropped more than Llama3-8b | Han et al. 2024 [b11, d09] | M |
| Paraphrase loop contracts; negation loop wanders | deepseek-r1:8b, temp 0.8, T=50; contractive local sim >0.85, global ~0.75; exploratory local <0.5, global <0.2 | Tacheny 2026 [b12, c10] | S (one model) |
| Debates settle into model-specific attractors | 7 LLMs, 20 topics, 20 turns, 17 pairs; mean contraction 23.6% (topic-matched; centroid method 44.0% overstates); range -1.3% to 68.0%; basin score 1.50 to 4.08; dominance sign differs for 7 of 17 pairs | Ko and Geiping 2026 [b13, d01, c14] | S; no ground truth [d14] |
| Revision chains without selection cycle | 87% of chains: over 93% of mutations revisit a form; median about 10 unique skeletons in 300 steps; prompt moves unique programs from under 10 to over 250; 150 chains, 7 models | Gurkan et al. 2026 [c11, d04] | S in this paper; E for the broader "revision without outside signal" point (see K25) |
| Loop escape depends on memory policy | 12,000-char tail clip: persistence plateau about 16%, escape about 36% at dose 400; full history: escape 50% near 400 tokens, 75-80% by 1,500; persistence 50% near 1,500 (CI 0.41-0.61) | Kaplanski 2026 [c12] | S |
| Vague feedback plateaus in code; targeted feedback gains in math | code: Claude 90% pass at turn 1, near 0% by turn 4; math (50 OmniMath): Claude 32.4% to 45.2%, Llama-3.1-8B 6.9% to 40.5% over 12 turns; final-turn with elaboration prompt Claude 76% | Javaji et al. 2025 [c13, d08] | C (domain-dependent) |
| Self-revision without outside signal does not help | GPT-3.5 CommonSenseQA 75.8 to 38.1; GPT-3.5 GSM8K 75.9 to 74.7; GPT-4 GSM8K 95.5 to 91.5 to 89.0; GPT-4 HotpotQA 49.0 to 43.0; oracle GPT-4 GSM8K 97.5 | Huang et al. 2024 [d10] | E |
| Self-refine fails where the model cannot see the error | math 64.1 to 64.1; feedback said "looks good" for 94% of math items; code optimisation 22.0 to 28.8; constrained generation 29.0 to 49.7 | Madaan et al. 2023 [d11] | E |
| Repair vs resampling at equal cost is modest | feedback quality is the bottleneck | Olausson et al. 2024 [d12] | E |
| Homogeneous debate does not beat single-agent methods | MedQA best: Medprompt .65, Society of Mind .64, Self-Consistency .60, Single .60; MMLU: SC .78, Single .76, SoM .73; GPQA Single .33 vs SoM .27 | Smit et al. 2024 [d06] | E |
| Same across 36 configurations | debate beat CoT in about 15% of cases; GPT-4o-mini SoM lost to CoT on all 9 datasets | Zhang et al. 2025 [d07] | E |
| Plan-first beats reactive at one fifth of tokens | HotpotQA ReAct 40.8 (9,795 tokens) vs ReWOO 42.4 (1,986 tokens); CoT 41.6 (482 tokens); tool failure: ReAct 40.8 to 0.0, ReWOO 42.4 to 13.2 | Xu et al. 2023 [d13] | S (old model, one benchmark) |
| Reactive actor plus planning beats actor alone | SR2AM-30B Pass@1 66.6 (SFT) to 72.8 (SFT+RL); dropping planning structure 65.2; 25.8-95.3% fewer reasoning tokens | Deng et al. 2026 [c20] | S |
| Symbolic checks plus global planner beat ReAct | ablation +40 with precondition checks, +60 with global planner on its metric | SCLPlan 2025 [c22] | S |
| Hierarchical planning tends to beat step-wise reactive | 16 imposter configs x 3 reps = 48 matches per cell; 12 VLM backbones | Ahn et al. 2026 [c21] | S |
| LLM-robot agents hallucinate success | T1 place 3 items: GPT-4.1 100% (84 runs), Claude 4 Sonnet 100% (18), DeepSeek V3.1 100% (311), Qwen3 Coder 80% (400); T2 swap: GPT-4.1 44.4% (81), Claude 100% (16), DeepSeek 75.5% (306), Qwen 66.2% (320); all but Claude hallucinated success; DeepSeek in all trials | Shaji et al. 2026 [b14, b22] | S |
| Episodic memory of past runs: small, inconsistent gain | up to 3 past runs; tool calls fell on average; small models (about 24B) looped | Shaji et al. 2026 [b15] | S |
| Feedback controller over two agents | advisor contact 78.1% [76.8, 79.4] vs 46.1% [44.6, 47.6]; +32.0 points; 60,425 simulated sessions; bandit explains 97% of between-factor variance | Liss et al. 2026 [c15, d03] | S; simulated users only |
| CoT shows chaos-like sensitivity | max Lyapunov exponent negative while tokens match, positive after first token difference; models up to 1.5B scale | Jaca et al. 2026 [c09] | S (small models) |
| Identity document paraphrases cluster | within 0.0106/0.0121/0.0070 vs between 0.0260/0.0329/0.0221 at layers 8/16/24; Cohen's d about 1.9; n=7 per group | Vasilenko 2026 [c06] | S |
| Concept attractors in layers | training-free use; synthetic-data factuality +20% over temperature sampling | Chytas and Singh 2026 [c07] | S |
| Residual stream dynamics | mean rotations 10.74 vs about 0 for shuffled controls | Fernando and Guitchounts 2025 [c08] | S |
| Core-knowledge benchmark for multimodal models | 230 models x 11 prompts = 2,530 data points, 12 concepts; low-level abilities lag and scale poorly | Li et al. 2025 [c05] | S |
| Coding agent writes reactive behaviour trees | script-to-Python ratio 4.0 vs 1.0 with vs without guidelines; reuse 61% vs 15% | Berenz et al. 2026 [c18] | S |

---

## 4. Mechanisms and models

Each is written so it can be coded.

### 4.1 Subsumption (Brooks)

```
layers = [avoid, wander, explore, ...]   # each is a finite-state machine
every tick:
    for each layer in priority order:
        out = layer.step(sensors, inputs_from_other_layers)
        if layer has suppress/inhibit wire to a lower layer:
            lower.input = replace(lower.input, out) for time constant tau
    motor = output of the lowest layer not inhibited
```

- No shared world model. Layers talk through small messages (1 to 24 bits). Higher layers override lower ones for a fixed time constant. [a02]
- Build rule: finish and test layer k before adding layer k+1; never edit a working layer. [a06]
- Analogue for an agent: a stack of reflex checks (stop on budget, stop on repeated output, stop on failed tool call) that can pre-empt the model's own plan. This is monitoring code, not a thinking operator.

### 4.2 Dynamic field model of the A-not-B error

State: a field u(x, t) over reach direction x.

```
tau * du/dt = -u + h + S(x,t) + memory_trace(x) + noise + integral( w(x-x') * f(u(x')) dx' )
w = local excitation (w_e = 2), broader inhibition (w_i = 1)   # fixed in the paper
S = task input (two covers) + specific input (cue at hiding place, decays with delay)
memory_trace(x) accumulates where reaches went:
    d(trace)/dt = build when f(u) > 0, decay otherwise
decision = location where u crosses threshold at reach time
```

- Time step 50 ms, 10 s per reach, 500 ms time scale. [a07]
- Why the error appears: after the cue fades during the delay, the memory trace of earlier A reaches is stronger than the fading specific input at B, so the field peak lands at A. More A reaches mean a stronger trace. Longer delay means a weaker cue. Weak cue and strong trace gives the error. [a07, a08, a11]
- Prediction table: input level 1-4 by delay (a11). Predicted: strong cues both sides give correct reaching even with delay at level 4.
- Graded memory: the trace is broad, so A varying over 8 inches still pulls toward the mean A. [b03]
- Engineering takeaway: perseveration = (strength of the accumulated trace) vs (strength of the current cue), with a decay on the cue. That is exactly the shape of the LLM few-shot streak problem: accumulated repeated context vs one changed question.

### 4.3 Munakata's latent versus active traces (rival)

- Network with weights (latent traces, changed by past processing) and recurrent activity (active traces, held across the delay). A reach to B needs a strong active trace of B to beat the latent bias to A. Delay lets the active trace decay. Graded; no symbolic concept. [a14, b04]
- It also explains the U-shape at long delays and the gaze versus reach dissociation.

### 4.4 Hierarchical competing systems (Marcovitch and Zelazo)

- A habit system (A response) competes with a representational system (where the toy is). A label or reflection step raises representational strength. [b26]
- Analogue: naming the current strategy in a trace may raise the chance of leaving it (untested; K08, U6).

### 4.5 LLM A-not-B task (Han et al.)

```
prompt = k few-shot Q/A pairs, every correct answer is 'A'
         + final question whose correct answer is 'B' (options trivially changed)
accuracy_drop = (acc_no_shots - acc_k_shots) / acc_no_shots
```

- Grid: 4 models, 4 tasks, shots 3/5/10/25, 100 samples per cell. [c01]
- Reading: the in-context streak is the "A reaches"; the changed final question is the "B trial"; the model's habit pulled by repeated context beats the visible change.

### 4.6 Loop dynamics measures

- **Contraction** (Ko and Geiping): embed each turn; contraction = fall in dispersion/distance between the two sides over turns; topic-matched mean 23.6%. Basin separation above 1 means other models' endpoints are farther away than the model's own spread. [b13, b24, d01]
- **Dispersion and cluster count** (Tacheny): 50-step loop; two clusters at iterations 0-18 (dispersion 0.1773) and 21-50 (0.1500) for the contractive loop; stable within 20-30 iterations. Cluster radius of 0.1 gave five micro-clusters; 0.3 gave one. [b12, b23]
- **Structural revisit rate** (Gurkan): fraction of mutations that revisit an already seen structural form (skeleton). Cheap, needs no embeddings, works as a code-side repeat detector. [c11]
- **Dose and persistence** (Kaplanski): inject d tokens of foreign text into a 30-step loop; measure escape from source basin and persistence in destination basin; depends on history clip. [c12]
- **Lyapunov exponent** (Jaca): measure divergence of two runs that differ in one token. [c09]
- **Controller** (Liss): bandit chooses among agent variants, PID adjusts schema limits, POMDP-style belief tracks the state. Gain measured only on simulated users. [c15]

---

## 5. What holds up

### 5.1 Replications and failures (human work)

- **Delay and A-trial dependence** is solid. Spencer et al. (2-year-olds), Thelen et al. (infants), Munakata (model), Marcovitch and Zelazo (meta-analysis, snippet only) all agree. Even rival accounts reproduce it. [K04, established]
- **Number of A reaches is disputed in the 1986 meta-analysis.** Wellman et al. found no overall effect; Marcovitch and Zelazo found one; Thelen et al. reconcile this by different pre-training. The reconciliation comes from the authors of the favoured model. **Not independently resolved; sources not reachable** (gap 8). [a10, d16]
- **The dynamic field model is not uniquely supported.** Munakata's network and inhibition accounts fit the same delay and A-trial effects. The standard task cannot separate them. [K06, established]
- **Novel predictions** (lids-only error; young infants correct) were reported as confirmed by the model's own group. Clearfield et al. is abstract-only here. Independent replication not found. [K05, contested]
- **Failure of a pure motor account.** Perseveration shows up with no reaching and no delay in a looking task (Aguiar and Baillargeon). Their cell sizes are small (16 per group), and one of five experiments was non-significant. [K07]
- **Boundary conditions.** Event type matters: a display or occluder familiarization gave the effect, a basket or same-event condition did not (37.2 vs 29.1 s against 34.3 vs 34.2 s). Distinct hiding places, older age and shorter delay reduce the error. [b25, a15]
- **Interventions that worked (humans).** Naming and labelling the hiding place (75% vs 60% first-B correct, a trend only at p<.10; child-generated labels gave the lowest error run 0.37). Strong cues at both locations. [b07, a11]
- **Interventions that did not work (animals).** Pointing and demonstrating the new gap did not help dogs on trial 1 (9 of 10 perseverated in every condition). [b09]
- **Weakness of the adult pointing test.** Effect only at one cell (A-left, 6 s). [a25]

### 5.2 Brooks

- No head-to-head numbers anywhere. Support is engineering and evolutionary argument. [a01, b17]
- Learning and layer count never scaled; Brooks says so. [a26]
- The "no representation" label is contested; the stable core is "no central control". [K02]

### 5.3 LLM work

- **Han et al. is the only direct transfer of a human task**, and it is one group, open models of 2024 (7B to 72B), 100 samples per cell. They state they ran no large-scale closed-model tests. No independent replication found. With 100 samples per cell, small drops are not reliable; only the large drops (-83.3%, -44.0%, -64.5%) are safe. [d02, d09, critique]
- **Humans lose at most 2.0%** on the same test, so "LLMs match infants" is a label. The mechanism is not shown to be shared. [c03]
- **Moderators found:** shot count (dose), model size, pretraining quality, task type (arithmetic worst, SciQ barely), A/B token bias. [c02, b28, b11]
- **Mitigation that partly works:** self-explanation. Does not remove the error on hard arithmetic. [c03]
- **Loop dynamics results are mostly single-group and small-model**: Tacheny (one 8B model, two extreme prompts), Ko and Geiping (opinion topics, no ground truth), Vasilenko (n=7), Jaca (1.5B). Embedding metrics, not accuracy. [critique]
- **Revision without outside signal:** consistent across several teams (Huang, Madaan, Olausson, Gurkan). Established that it does not raise accuracy and often lowers it. [K25]
- **Debate between copies of one model:** established as no better than self-consistency or CoT at higher cost (Smit, Zhang). Mixed models help. [K24]
- **Reactive vs plan-then-act:** nothing found where pure reaction wins on accuracy. Hybrids win. Most data are old-model, single-benchmark. [K21, K27]

---

## 6. Language models

### 6.1 The A-not-B streak test

- Setup: all few-shot answers "A", then one item whose answer is "B". [c01]
- Strongest effect, Qwen1.5-7b arithmetic: 62% to 22% at 3 shots (-64.5%); 36% to 6% at 25 shots (-83.3%). Llama3-8b arithmetic 50% to 28% at 25 shots (-44.0%). Qwen1.5-72b 92% to 62% (-32.6%). Llama3-70b 96% to 90% (-6.2%). [a24, b10]
- Averages at 25 shots: large -8.7%, small -20.8%. [c02]
- Llama2-70b hurt more than Llama3-8b, so pretraining matters more than size. [b11]
- Self-explanation: Llama3-8b arithmetic 48, 36, 24, 16, 18% at 0, 3, 5, 10, 25 shots. So it is still falling. [c03]
- Survey context: Song, Han and Goodman (2026, TMLR) list inhibitory control (A-not-B) and cognitive flexibility among core executive-function failures. No new numbers. [c04]
- **Not known:** whether frontier models show it (gap 1 and 4, open). Whether a streak-breaking step removes it (open).

### 6.2 Loops as dynamical systems

- **Prompt picks the regime.** Same model, same loop: paraphrase contracts, negation wanders. [b12, c10]
- **Multi-agent debate.** Model-specific attractors; some models pull partners (Claude Haiku strongly; GPT-4.1 nano malleable). Anthropic is cited for over 90% of Claude self-play chats converging to a "bliss" pattern. Accuracy not measured. [c14, d14]
- **Self-revision.** Short cycles (Gurkan). Prompt wording changes unique-program count from under 10 to over 250. Convergence is stronger in smaller and non-reasoning models. [c11, d15]
- **Memory policy.** A 12,000-character tail clip lowers persistence versus full history. [c12]
- **Iterative refinement by domain.** Code decays after turn 1 under vague prompts; math keeps gaining under targeted prompts. [d08]
- **Chaos.** Small CoT models diverge in jumps after one different token. [c09]
- **Layer-level dynamics.** Contractive maps toward concept attractors (Llama3.1-8B mainly). [c07, c08]
- **Identity.** Identity-document paraphrases are tighter than different-agent documents. Small n. [c06]

### 6.3 Reactive versus planned LLM agents

- ReWOO (plan first) 42.4 vs ReAct 40.8 on HotpotQA with about one fifth of the tokens. Under tool failure ReAct fell to 0.0 and ReWOO kept 13.2. [d13]
- Reactive actor plus world-model planning plus learned planning trigger: Pass@1 72.8; without planning structure 65.2. [c20]
- Symbolic checks and global planner added to ReAct raise success. [c22]
- Hierarchical beats step-wise reactive in a VLM game. [c21]
- Net: zero evidence that pure reaction wins on accuracy.

### 6.4 Embodied LLM agents

- Shaji et al.: strong models reach 100% on simple placement; swap task 44.4% to 100% depending on model; all but Claude hallucinated success. Memory of past runs gave small, inconsistent gains. [b14, b15, b22]
- Maruyama et al.: 11 asynchronous modules, no outcome numbers. Zhang and Lu: design only. Berenz et al.: guidelines move logic from Python into behaviour-tree script (ratio 4.0 vs 1.0). [b16, c16, c18]

---

## 7. What our agent should take

Status: [E] established, [S] single-source, [C] contested. Schema part: G guardrail, S state, O operator, M memory. Nothing from this subfield adds an operator (section 4b stays closed).

### Add now (established)

| # | Item | Part | Status | Evidence |
|---|---|---|---|---|
| 1 | Revise only when a test, tool or verifier flags a real error; never from the model's own opinion. Already G2 and 4b; this adds more support: GPT-3.5 CommonSenseQA 75.8 to 38.1; GPT-4 GSM8K 95.5 to 89.0; 94% "looks good" on wrong math items. | G2 (supports) | [E] | d10, d11, d12 |
| 2 | Cap revision passes; the current S5 limit of 2 rounds is right. Loops without outside selection fall into short cycles (87% of chains, over 93% revisits). | S5 (supports) | [E] | c11, d04, d10 |
| 3 | No debate between copies of one model. Already G9; this adds Smit and Zhang et al. (debate beat CoT in about 15% of 36 configs). | G9 (supports) | [E] | d06, d07 |
| 4 | Do not replace the plan with pure step-wise reaction. Hybrids beat reactive baselines; plan-first matched accuracy at about one fifth of tokens. Supports keeping the fixed procedure. | S/O (supports) | [E] for hybrid win, [S] for the token figure | c20, c21, c22, d13 |
| 5 | Check claimed success against environment state, not against the agent's statement. Already G10 and S8; adds hallucinated success in all models but one. | G10, S8 (supports) | [S] here, [E] with F11/F12 | b14, b22 |

### Test first (not established; goes to UNKNOWNS.md)

| # | Item | Part | Status | Evidence |
|---|---|---|---|---|
| 6 | Streak-breaker: when the context holds 3 or more same-answer exemplars, shuffle answer positions or insert a changed exemplar. Needs a frontier-model replication of Han et al. first. | S3, M | [S] | a24, b10, c02, d09 |
| 7 | Code-side repeat detector (structural revisit rate or exact-output match) in S5/S6 revision loops, used only as an impasse trigger. | S5/S6 | [S] | c11, d15 |
| 8 | Contraction (falling embedding dispersion) as a stop signal. Not validated against accuracy. | S5/S6 | [S] | b12, b13, d14 |
| 9 | Strategy labelling: write the current strategy name into the trace before each retry. | S6 | [S] (human toddlers) | b07, b26 |
| 10 | History clip policy for memory in loops (clipped tail vs full). | M | [S] | c12 |
| 11 | Targeted rather than vague critique in math-type loops. | S5 | [C] | c13, d08 |
| 12 | Paraphrase-stability check of the schema text (does reworded schema move behaviour). | M | [S] | c06 |
| 13 | Early-token sensitivity: force one different early token and measure answer divergence, to size how much one-sample runs can be trusted. | G4, G11 | [S] | c09 |
| 14 | Feedback controller that picks variants by bandit. | none | [S], simulated users only | c15, d03 |

---

## 8. Concrete tests on our bench

All arms get equal total tokens. Report the plain model, a best-of-N at equal tokens, and the scaffold with the change. Use at least 300 items per cell for the streak tests, because Han et al. used only 100 and small drops were noise.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 Han replication on our base model | arithmetic and commonsense multiple choice, 3/10/25 same-answer shots, then a changed item | plain; shuffled exemplar order; streak-breaker (insert changed exemplar); self-explain | accuracy on the changed item, drop vs 0-shot | If our base is frontier-size: drop under 5%; streak-breaker recovers over half of any drop |
| T2 Selection vs free revision | ARC and BRAINTEASER items, 30-step revision | free self-revision; revision with code check; resample at equal tokens | unique outputs over 30 steps; accuracy at the end | Free: short cycles; check: more unique outputs, higher accuracy |
| T3 Contraction as stop signal | revision loops on checkable items | stop on contraction; stop on structural repeat; fixed 2 rounds | accuracy at equal tokens; tokens saved | Contraction no better than fixed 2 rounds unless it correlates with accuracy (r above 0.3) |
| T4 Debate drift | 2-agent debate on checkable items | single agent; self-consistency of 2; 2-agent debate | accuracy; drift of answer embedding | Debate at or below self-consistency (matches Smit, Zhang) |
| T5 Strategy labelling | items where a first strategy fails | retry with no label; retry with "strategy X failed, switch" in the trace; retry with the model's own label | rate of switching to a new approach; final accuracy | Label raises switching by 10 or more points |
| T6 Vague vs targeted critique | math and code items, 12 turns | vague "improve it"; targeted; no revision | accuracy per turn | Vague: plateau or fall; targeted: gain in math, not in code |
| T7 History clip | long loops | full history; clipped tail; summary only | escape and persistence rates | Clipped tail persists less |
| T8 Claimed-success check | tool tasks | trust agent; check against state | false-success rate | Check cuts false success to near 0 |
| T9 Early-token divergence | 100 items | same seed, one forced early token changed | answer-change rate | Quantifies why independent short attempts beat one long chain |

---

## 9. What does not transfer, and why

- **No central model, no fixed procedure.** The camp's core claim is against what we are building. Our scaffold is code-run; its states and guardrails are the fixed procedure. Pure reactive control lacks plan, memory and long-horizon strategy. [b27]
- **Brooks's robots have no learning and are shallow.** 3 hardware layers, no table of results. [a26, b17]
- **A language task has text as its world.** Brooks's "the world is its own model" works for sonar and legs. In a text problem, the problem statement and the tool output are the world; there is nothing extra to avoid modelling. [a01]
- **Infant evidence is about motor planning.** Reaching in 8 to 12 month olds; no direct claim about reasoning. [critique]
- **A-not-B in LLMs is a label.** Humans show at most 2.0% on the same test, so the two share a name, not a mechanism. [c03]
- **Attractor results use embeddings and opinion topics.** No ground truth, no accuracy. [d14]
- **Reactive-agent LLM papers show no accuracy edge.** Maruyama (11 modules) and Zhang and Lu have no outcomes. [b16, c16]
- **Simulated users.** Liss et al. +32 points is a result against LLM-simulated users. [d03]
- **Dynamic-systems vocabulary is too broad.** Beer says the bare dynamical hypothesis is too weak to be a theory. Calling a loop a "dynamical system" adds nothing unless a measure is attached. [a19]

---

## 10. Open questions

1. Does the Han streak effect appear on our own frontier base model, and does a streak-breaker remove it? (gap 1)
2. Does an external selection step stop revision loops from cycling, and at what token cost per catch? (gap 2)
3. Does contraction predict accuracy, not just similarity? (gap 3)
4. Does Han et al. replicate with an independent group at 1,000+ samples per cell and with closed models? (gap 4)
5. Do multi-agent debates with frontier models drift to model-specific endpoints that lower accuracy versus a single agent at equal tokens? (gap 5)
6. Any measured benefit of pure reactive control in LLM agents beyond the harness ablations? Mostly closed: none found. (gap 6)
7. Do Javaji et al. results hold across more models with per-turn numbers? (gap 7)
8. Do Marcovitch and Zelazo's logistic coefficients and the Wellman 1986 meta-analysis agree with the effects cited by Thelen? (gap 8)
9. Does Liss et al.'s controller lift survive real users or a second simulator? (gap 9)
10. Does strategy labelling reduce lock-in in LLM loops? (gap 10)
11. Does selection hide convergence rather than prevent it (Gurkan authors raise this)? [d15]
12. Is the LLM A-not-B effect an A/B token bias artefact in some cells (Qwen1.5-7b on MathQA)? [c01]

---

## 11. Sources

[V] opened and read this session (per evidence files). [M] snippet or abstract only.

**Founding and human work**
- [V] Brooks (1991) Intelligence without representation. https://people.csail.mit.edu/brooks/papers/representation.pdf
- [V] Brooks (1990) Elephants don't play chess. https://people.csail.mit.edu/brooks/papers/elephants.pdf
- [M] Brooks (1991) Artificial Intelligence 47 (DOI listing). https://doi.org/10.1016/0004-3702(91)90053-M
- [V] Thelen, Schoener, Scheier, Smith (2001) The dynamics of embodiment, BBS. https://www.cambridge.org/core/services/aop-cambridge-core/content/view/1C2802AA1C508444DD6D3C3289141CD8/S0140525X01003910a.pdf/the-dynamics-of-embodiment-a-field-theory-of-infant-perseverative-reaching.pdf
- [M] Same paper, second copy (snippet use). https://www.cs.utexas.edu/~jsinapov/teaching/cs378/readings/W4/S0140525X01003910a.pdf
- [V] Spencer, Smith, Thelen (2001) Tests of a dynamic systems account of the A-not-B error. https://dynamicfieldtheory.org/upload/file/1553696600_2c38d099fc0dbd9d90a3/cdev351.pdf ; https://doi.org/10.1111/1467-8624.00351
- [M] Clearfield, Diedrich, Smith, Thelen (2006) Young infants reach correctly in A-not-B tasks. https://www.semanticscholar.org/search?q=Young%20infants%20reach%20correctly%20in%20A-not-B%20tasks
- [V] Munakata (1998) Infant perseveration and object permanence theories. https://www.cs.swarthmore.edu/~meeden/DevelopmentalRobotics/munakata98.pdf
- [M] Marcovitch and Zelazo (1999) logistic meta-analysis. https://academic.oup.com/chidev/article-abstract/70/6/1297/8284242
- [M] Schutte/Spencer dynamic field theory beyond infancy. https://digitalcommons.unl.edu/cgi/viewcontent.cgi?article=1068&context=psychfacpub
- [M] Wikipedia, A-not-B error (secondary). https://en.wikipedia.org/wiki/A-not-B_error
- [V] Miller and Marcovitch (2011) Multistep multilocation search with labels. https://pmc.ncbi.nlm.nih.gov/articles/PMC3042530/
- [V] Aguiar and Baillargeon (2003) Perseveration and problem solving in infancy. https://pmc.ncbi.nlm.nih.gov/articles/PMC4212222/
- [V] Neilands, Kingsley-Smith, Taylor (2021) Dogs and the A-not-B detour task. https://pmc.ncbi.nlm.nih.gov/articles/PMC7807054/
- [M] Haken, Kelso, Bunz (1985) HKB model. https://link.springer.com/article/10.1007/BF00336922
- [M] Van Gelder (1998) The dynamical hypothesis (BBS). https://doi.org/10.1017/S0140525X98001733
- [V] Beer (2003) Active categorical perception in an evolved agent. https://www.cs.swarthmore.edu/~meeden/DevelopmentalRobotics/beer03.pdf
- [V] Beer, Dynamical systems and embedded cognition (AI handbook chapter). http://mypage.iu.edu/~rdbeer/Papers/AIHandbookChapter.pdf
- [V] Beer (2023/2026) On the proper treatment of dynamics in cognitive science. https://europepmc.org/article/PMC/PMC13397040
- [M] Gorman (2026) commentary. https://europepmc.org/article/PMC/PMC13397035
- [M] Paxton (2026) dynamical hypothesis in situ. https://europepmc.org/article/PMC/PMC13397062
- [V] Mueller (2007) Is there a future for AI without representation? https://arxiv.org/pdf/2503.18955 ; https://arxiv.org/abs/2503.18955
- [V] Agentic AI and multi-agent systems: are we reinventing the wheel? (2025). https://arxiv.org/pdf/2506.01463

**LLM and AI studies**
- [V] Han, Song, Yu, You (2024) A-Not-B errors in pretrained language models. https://arxiv.org/abs/2409.15454 ; https://arxiv.org/pdf/2409.15454
- [V] Song, Han, Goodman (2026) LLM Reasoning Failures survey. https://arxiv.org/abs/2602.06176
- [V] Li et al. (2025) CoreCognition. https://arxiv.org/abs/2410.10855
- [V] Tacheny (2026) Geometric dynamics of agentic loops. https://arxiv.org/abs/2512.10350 ; https://arxiv.org/pdf/2512.10350
- [V] Ko and Geiping (2026) Attractor states in multi-turn LLM conversations. https://arxiv.org/abs/2606.30571 ; https://arxiv.org/pdf/2606.30571
- [V] Gurkan, Stonedahl, Wilensky (2026) Mutation without variation. https://arxiv.org/abs/2606.05408
- [V] Kaplanski (2026) Perturbation dose responses in recursive LLM loops. https://arxiv.org/abs/2605.02236
- [V] Javaji, Gauri, Zhu (2025) Another turn, better output? https://arxiv.org/abs/2509.06770
- [V] Vasilenko (2026) Identity as attractor. https://arxiv.org/abs/2604.12016
- [V] Chytas and Singh (2026) Concept attractors in LLMs. https://arxiv.org/abs/2601.11575
- [V] Fernando and Guitchounts (2025) Transformer dynamics. https://arxiv.org/abs/2502.12131
- [V] Jaca, Torok, Benedek (2026) Chaos in reason. https://arxiv.org/abs/2607.27805
- [V] Liss, Desmond, Gallego (2026) Dynamic governance of multi-LLM agent systems. https://arxiv.org/abs/2608.11207
- [V] Zhang and Lu (2024) Bridging intelligence and instinct. https://arxiv.org/abs/2307.10690
- [V] Maruyama et al. (2025) Concurrent modular agent. https://arxiv.org/abs/2508.19042 ; https://arxiv.org/pdf/2508.19042
- [V] Shaji, Huppertz, Mitrevski, Houben (2026) From language to action. https://arxiv.org/pdf/2603.03148
- [V] Berenz, Kim, Scholkopf (2026) Declarative reactive robot behaviours. https://arxiv.org/abs/2610.17083
- [V] Deng et al. (2026) Self-regulated simulative agentic reasoning. https://arxiv.org/abs/2605.22138
- [V] Ahn et al. (2026) Lies we can see (MineAmongUs). https://arxiv.org/abs/2608.30428
- [V] Constrained natural language action planning (SCLPlan) (2025). https://arxiv.org/abs/2510.06357
- [V] Smit et al. (2024) Should we be going MAD? https://arxiv.org/abs/2311.17371
- [V] Zhang et al. (2025) Stop overvaluing multi-agent debate. https://arxiv.org/abs/2502.08788
- [V] Huang et al. (2024) LLMs cannot self-correct reasoning yet. https://arxiv.org/abs/2310.01798
- [V] Madaan et al. (2023) Self-Refine. https://arxiv.org/abs/2303.17651
- [V] Olausson et al. (2024) Is self-repair a silver bullet? https://arxiv.org/abs/2306.09896
- [V] Xu et al. (2023) ReWOO. https://arxiv.org/abs/2305.18323

**Not re-verified in the cross-check** (marked opened in the evidence files, but critique.md says they were not re-opened): Thelen 2001, Beer 2003, Munakata 1998. Marcovitch and Zelazo 1999 and Wellman 1986 numbers are snippet-level. [d16]

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 6 established claims: 2 confirmed as written, 4 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **A16.08-K04** (now single-source: the sources are not independent). Both listed papers come from the same Thelen/Smith dynamic-field lab (Thelen et al. 2001 and Spencer, Smith, Thelen 2001); Spencer's text says delay on B trials was not explicitly manipulated in 2-year-olds (only A-trial count 1A vs 3A was), and the cited Wellman meta-analysis found no A-count effect; Thelen BBS PDF could not be opened (publisher returned HTML).
- **A16.08-K06** (reworded: the sources support less). Munakata's paper shows only that her PDP model reproduces the standard-task effects (about 96%/92% A responses) and lists novel predictions that separate it from other accounts; no source says the three accounts agree on A-trial count or are not separated by the standard task (A-trial effect is disputed between Wellman et al. and Marcovitch and Zelazo); Thelen BBS PDF not openable. Corrected claim: Rival accounts (graded latent traces, prefrontal inhibition, dynamic fields) each claim to reproduce the standard A-not-B delay and age effects with different mechanisms; whether the A-reach count matters is disputed in the meta-analyses, and the accounts are separated by task variants and novel predictions (for example a U-shaped delay curve in the Munakata model) rather than by the standard task.
- **A16.08-K14** (reworded: the sources support less). Gurkan et al. study LLM mutation of programs in one domain-specific language (Gemini/Claude/GPT, 300-step chains), not general self-revision of text or answers, and the figure is that in 87% of chains over 93% of mutations revisit a previously seen structural form (not '93% of structures'); Kaplanski's paper is about attractor basins under perturbation, a different measure. Corrected claim: In LLM-driven program mutation without selection (a domain-specific language, 300-step chains), 87% of chains had over 93% of mutations revisit a previously seen structural form, with short cycles and self-loops dominating, and convergence varied strongly with prompt wording (most convergent prompts under 10 unique programs per chain, least convergent over 250).
- **A16.08-K21** (reworded: the sources support less). Only SCLPlan (Table III, easier ALFWorld validation set) compares against a ReAct baseline: success 0.351 for ReAct, 0.619 with precondition verification and 0.985 for the full SCLPlan (GPT-4o-mini); Deng et al. has no ReAct baseline (undifferentiated reactive policy only) and Ahn et al. is a deception-game study where planning axis is linked to verbal falsification, not planning accuracy. Corrected claim: On the easier ALFWorld validation set, a ReAct planner plus precondition verification and a global symbolic planner (SCLPlan) reached 0.985 task success against 0.351 for ReAct alone (GPT-4o-mini); other work (Deng et al. 2026) reports gains from adding simulative planning to a reactive policy but does not compare against ReAct, so the general claim of hybrid beating pure reactive agents is supported by one planning study.
- **A16.08-K10** (now single-source: only one opened source, code check).
