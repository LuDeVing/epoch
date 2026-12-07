# Intuitive theories and simulation: deep document

*Subfield C03.08. Key works: Battaglia, Hamrick and Tenenbaum (2013); Gerstenberg et al. (2021); Tenenbaum's group. Why it matters for our agent: mostly background, but three practical lessons come out of it (call a simulator instead of imagining, build a belief model with code-run Bayes, and check that answers survive trivial rewording). Evidence ids (a01-d20) refer to evidence_a-d.jsonl in this folder; claim ids (K01-K20) refer to claims.jsonl; critique.md lists corrections that are applied here.*

## 1. What it is

Intuitive theories are people's rough, working models of how the world behaves. The two best-studied ones are intuitive physics (how objects move, fall and collide) and intuitive psychology (what other people want and believe).

The "simulation" claim is specific. It says that people do not apply rules or look up features. They run a quick, noisy mental forward model and read the answer off the imagined outcomes. One set of simulations can answer many questions (will it fall, which way, who is more responsible), because you only change what you read off the end.

Two programs belong here.

- **Intuitive physics engine (IPE).** A noisy, sampled version of a rigid-body physics engine. Battaglia, Hamrick and Tenenbaum 2013 (a01-a09, b01-b02).
- **Intuitive psychology as inverse planning.** People assume agents act to get what they want given what they believe. They invert that model to infer goals and beliefs. This is Bayesian theory of mind (Baker, Saxe and Tenenbaum 2009; not opened, c25).

The field has a third strand that matters for AI: whether language models and video models have such theories at all, and whether pairing a language model with a real simulator or a Bayesian engine fixes what they lack (section 6).

Scope of this file. It does not repeat the generic theory-of-mind or analogy files in the series. It covers the physics and counterfactual-causation work, the critique, and the 2022-2026 LLM tests.

## 2. History and theories in depth

**Before 2013: errors, not simulation.** Classic studies found people make large errors on simple physics. McCloskey and colleagues found people draw wrong paths for objects released from a circular track. Siegler (1976) found balance-beam rule use. Halloun and Hestenes (1985) found poor results on force problems before and after a physics course (b08; numbers not given in the source we read). This tradition says intuitive physics is a set of wrong rules or "impetus" ideas.

**2013: the intuitive physics engine.** Battaglia, Hamrick and Tenenbaum (PNAS) proposed that errors and successes come from one source: an approximate probabilistic simulator (a01). The engine is an ODE rigid-body simulator plus Monte Carlo over noisy scene states. Three uncertainty parameters: position noise sigma, a latent force phi, and relative mass mu. The best fit in Exp 1 had sigma about 20% of a block's short side and a very light tap. Five experiments:

1. Exp 1, "will it fall?" on 10-block towers (a02).
2. Exp 2, direction of fall (a04).
3. Exp 3-4, hidden mass cued by colour (a05).
4. Exp 5, "bump" on tables with obstacles (a06).
5. A same-height control (Exp S1) to rule out feature accounts (a07).

The model with noise beat noise-free physics and beat hand-built feature models "sometimes dramatically" (a07). The authors also estimated that people draw only about 3 to 7 simulation samples per judgment (a08), and said people probably fall back on cheap heuristics when simulation would take too long (a09).

**2016: a brain basis.** Fischer, Mikhael, Tenenbaum and Kanwisher found that frontoparietal regions respond more to physics tasks than to colour tasks on identical videos, and more to physical than social dot motion (a10, a11). These regions overlap the multiple-demand network (a12). This is overlap, not a causal test.

**2017-2022: from physics to causation and agents.** Gerstenberg and colleagues showed that causal judgments about colliding balls follow what people think would have happened without the candidate cause (a13-a17). Wu, Sridhar and Gerstenberg extended it to decisions of agents (a18). The same logic: causation is a comparison between the actual simulation and a counterfactual simulation.

**2021: the critique.** Davis, Marcus, Ludwin-Peery and Gureckis argued simulation is both "too weak" (many physical inferences cannot be done by it, or only very slowly) and "too strong" (it cannot explain large systematic errors). Their conclusion is that simulation is at most a small part of a larger system (a19, b06). They list errors on the circular release, the cut pendulum, balance beams, gears, mass from collisions, mirror visibility and wheels (a19). They report framing sensitivity: people place a basket well but draw the path badly for the same pendulum (b07, secondhand). They also summarise preregistered tests by Ludwin-Peery, Bramley, Davis and Gureckis (d16-d18).

**2021-2026: machine tests.** Physion and Physion++ asked whether vision models can predict physics like people (a21-a23, b09-b12). V-JEPA showed that latent-space video prediction learns surprise at physics violations (a24, a25). Multimodal LLMs were tested and mostly failed (a26, a27, a30, c08-c10, c12, d01-d06). The positive branch: pair an LLM with an exact simulator or a Bayesian engine (Mind's Eye, LLMPhy, NIPE, AutoToM, ThoughtTracing, LIRAS, SIMPLE).

**Competing explanations in one list.**

| View | Says | Best support | Best challenge |
|---|---|---|---|
| Noisy simulation | One forward model, noisy, few samples | a01-a08, a13-a17 | d16-d18, a19 |
| Rules and heuristics | Learned rules or features | Siegler balance beam; heuristic CSM comparison (b04: heuristic r=.77 vs full model .87) | a07: features fit worse in 2013 |
| Mixed system | Simulation plus rules, chosen by task and time | a09 (authors), a19 | no direct test of the switch |
| Learned latent prediction | Prediction in a learned embedding space, no engine | a24, a25 | a24 only for easy violation tests; IntPhys 2 below 60 (b14, d01) |

## 3. Core findings with exact numbers

Status key: replicated = at least two independent labs; single = one lab or one paper; contested = studies disagree; older models = LLM result only on 2022-2024 models.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| People judge tower stability with accuracy only 66% against ground truth; the noisy model fits them better than exact physics | 60 scenes x 6 repeats; human accuracy 66%; no feedback or practice effect | a02, b01 (Battaglia 2013) | single lab (no direct modern-N replication found; see section 5) |
| Stability illusion: a delicately balanced real tower judged very unstable | predicted by noise model, not by exact physics | a03 | single |
| Direction-of-fall judgments within a small angle of the model | 89% of towers (angle value not recovered) | a04 | single |
| People use hidden mass cue (10:1 by colour) near-optimally | matched state pairs covary with model | a05 | single |
| Few samples used | about 3-7 simulations per judgment (indirect estimate) | a08 | single, indirect |
| Feature models fit worse than the IPE | all experiments, including same-height control | a07 | single |
| Physics tasks engage 11 cortical parcels at least twice as strongly as colour task | N=12; t(11) 3.75-8.55; 44.7 +/- 6.0% of voxels overlap multiple-demand | a10-a12 (Fischer 2016) | single, small N |
| Causal and counterfactual judgments are nearly the same | preliminary r=.96, RMSE 8.57 (41 per group); Exp 1 N=82: r=.99 (cf first) and .92 (causal first), pooled .95 | a14, a15, b03 | single lab |
| Noisy simulation fits counterfactual judgments better than deterministic | sigma 2: r=.86, RMSE 19.84; sigma 0: r=.83, RMSE 30.28 | a16 | single lab |
| Full CSM beats a heuristic model on causal responsibility | r=.87 (RMSE 13.06) vs heuristic .77 (17.21); mapping inferred from figure order | b04 | single; mapping uncertain |
| People differ in which causation they stress | clusters N=16 (how) and N=25 (whether/sufficient) | b05 | single |
| Causal judgments about agents follow counterfactual, not hypothetical, simulation | causal vs counterfactual model r=.96 RMSE 15.67; vs hypothetical model r=.21 RMSE 30.58 | a18 (Wu 2022) | single |
| People miss vanished blocks | 6.33/14 correct (N=100, 201 recruited); 39 of 100 below half | d16 (Ludwin-Peery 2021 Exp 1, preregistered) | single; related not direct replication |
| People mis-order fall durations, below chance | 4.77/12 vs chance 6; t(59)=-3.75; N=60 | d17 | single |
| Conjunction fallacy on physical outcomes | +7.29 points; t(59)=4.32; N=60 | d18 | single |
| Physion human contact prediction | 0.71 correct, t=27.5, 800 participants (112 excluded) | a21, b09 | single benchmark |
| Particle-state simulators match humans on many scenarios; vision models do not | e.g. DPI .715/.626/.85/.711 vs humans .693/.763/.809/.767 on four scenarios; adding simulated frames to readout: no gain (p=0.53) | a22, b09, b11 | single |
| No model matches human errors on adversarial stimuli | humans 0-33% on 10% of stimuli; particle models uncorrelated there | a23, b10 | single |
| V-JEPA passes violation-of-expectation tests | IntPhys 98% (CI 95-99); GRASP 66% (64-68); InfLevel-lab 62% (60-63); 128 hours (0.1%) still above 70%; 115M encoder above 85% on IntPhys | a24, a25, b13, c11 | single (the same paper); older benchmark saturated |
| Same model drops on the harder benchmark | V-JEPA 98.30 on IntPhys but 53-58 on IntPhys 2 | c08, d01 | single paper |
| MLLMs near chance on IntPhys 2 | Gemini 2.5 Flash 55.63 overall, 64.42 easy; GPT-4o 53.75; humans 96.44; models best-run | b14, c08, d01-d03 | replicated across benchmarks (older and newer) |
| MLLMs near chance on GRASP and similar | at most about 54% vs about 80% humans; vision encoder probes 70.8-85.0% | a30, c09, c10 | replicated across papers |
| PhysBench | GPT-4o 49.49 vs human 95.87; 75 VLMs, most about 40; 10,002 items | b25, c14, d04 | single benchmark |
| PhysBench error types | perception 37-45%; missing knowledge 23-35% (500 wrong answers, 3 models) | d05 | single |
| Plain CoT barely helps on PhysBench; a tool wrapper does | GPT-4o scene 30.1 to 36.0 (CoT) vs 45.0 (PhysAgent); relationships 64.8 to 70.5 vs 84.2; pure-language reasoning lowered scores (e.g. dynamics 46.9 to 33.6) | d06, c14 | single benchmark |
| Vision LLMs on real tower photos | humans 65.6%; GPT-4V OR 2.597 (p=.028), Claude 3 Opus OR 2.016 (p=.078); GPT-4V R2 .066 vs human-human .354 | a26, b15, c12 | older models |
| Vision LLMs on counterfactual ball-gate | best Fuyu coefficient 0.42 (CI 0.28-0.57), R2 .185; human-human .85, R2 .698. Causal question: Claude-3 -0.22 (CI -0.39 to -0.06) | a27 (b16 corrected, see critique) | older models |
| Mind's Eye: engine result pasted in prompt | UTOPIA, 39 sub-tasks, about 3,900 items; GPT-3 175B 24.0 to 51.9 zero-shot, 38.2 to 84.2 few-shot (+27.9, +46.0) | a28, c01 | single paper; older models |
| Mind's Eye vs prompting tricks | few-shot 38.2 vanilla; CoT about 42.8; self-consistency about 46.9; simulation 84.2 | c02 | single; approximate values (table garbled) |
| Mind's Eye vs scale | 1.3B+sim 29.8 zero-shot vs vanilla 175B 29.0; scale 1.3B to 175B few-shot only 36.4 to 38.2 without sim, 46.7 to 84.2 with | c01, c02 | single |
| LLM writes simulator program, engine returns result | TraySim: GPT-4o intuition only 32.1; Best-of-K 72.0; CMA-ES 75.8; humans 54.2 (3.5) | c16 (LLMPhy) | single |
| RAP: LLM as world model plus tree search | LLaMA-33B 64% average on 2/4/6-step Blocksworld; CoT near zero on hard cases | a29 | single; 2023 models |
| Classic false-belief: GPT-4 solves 75% of 40 tasks | CI 66-84; GPT-3.5 20% | b20, d20 (Kosinski) | contested |
| Adversarial false-belief variants break models | GPT-4 97% original; "inon" 0%; transparent access 0%; GPT-3.5 still says chocolate 78-81% when label unreadable | b19, b21, c06, c07 | replicated (3 independent papers) |
| ExploreToM adversarial stories | GPT-4o average 0.09; Llama-3.1-70B 0% | d11 | single |
| MMToM-QA | humans 93.0; GPT-4V 44.0; BIP-ALM 76.7 (LLaMA 2) and 75.3 (GPT-J); text only: humans 82.5, GPT-4 48.0, BIP-ALM 71.7/70.5; 600 questions; GPT-4 12.0% on one false-belief type | b22, c03 | single benchmark |
| AutoToM (five benchmarks) | mean 82.43 vs GPT-4o 63.39, Gemini 2.0 Flash Thinking 74.18, o3-mini-high 73.94, R1 69.05; MMToM-QA 83.00 vs 44.0; belief correlation with humans 0.73 vs 0.04 | c04 | single paper; exceptions: SymbolicToM ToMi 98.6, Hi-ToM o3-mini-high 75.0 vs 72.5 |
| NIPE | R=0.927 (CI .877-.953) vs GPT-4 .658 vs GPT-3.5 .100; N=46 | b23, c17 | single |
| LIRAS | r .75-.87 vs 0 to .23 for GPT-4o/Gemini 2 Flash; o3 -.03 to .15 on classic; o3 .52-.81 vs LIRAS .74-.79 on key-door task | c18 | single |
| LAIP | posterior on correct hypothesis 48.4% vs CoT 11.9%, ReAct 3.7%, Reflexion 0.3%, zero-shot 1.2% | c19 | single, toy |
| SIMPLE (physics-grounded inverse planning) | r=.82 goals, r=.78 relations vs baselines r<.6; Gemini 2.5 Pro much lower | c20 | single |
| SimToM perspective filter | GPT-3.5 ToMI 81.0 (+47.0 vs CoT), BigToM 70.5 (+14.2); GPT-4 BigToM 92.0 (-1.2), ToMI 87.75 (+13.5); oracle filter ToMI FB 81 to 96 | c05 | single; older models |
| SimToM fails on MMToM-QA | SimToM+GPT-4 52.5 vs GPT-4 48.0 vs BIP-ALM 71.7 | c03 | single |
| ThoughtTracing (hypothesis scaffold) | ParaphrasedToMi: GPT-4o 59.5, +CoT 67.0, +TT 76.0; beats o1-high 73.0, R1 68.3, o3-mini-medium 64.0 with fewer tokens; FANToM AllQs GPT-4o 11.1 to 41.5 (+TT) | d07-d09 | single paper |
| Reasoning models over-reason on true-belief items | o1 false belief 96-100 but true belief 36-49; Gemini 1.5 Pro +CoT true belief 46.0 vs 66.0 without; self-correction -5.0 ToMi, -3.8 FANToM, -9.0 MMToM-QA | d08, d10 | single paper |
| RL in block-tower sim does not transfer | Qwen3-VL-8B 0.943 (GRPO), 0.969 (SFT) in task; no reliable transfer | c13 | single |
| GPT-4 counterfactual conditionals in text | CRASS 92.44 (humans 98.18); necessity above 92% vs sufficiency 78% in lab vignettes; 86.6% on 15 vignettes | d13, d14 | single paper |
| Text physics problem solving still weak | PHYBench: Gemini 2.5 Pro 36.9% vs experts 61.9% (81 students) | d19 | single |
| Counterfactual task variants hurt | GPT-4 with 0-shot CoT lower on every counterfactual version of 11 tasks | d15 | single (numbers not extracted) |

## 4. Mechanisms and models

This section is written so an engineer can build each piece.

### 4.1 The noisy physics engine (IPE)

Inputs: a scene (objects, positions, shapes).
1. **Perceive with noise.** For each sample, jitter each object's position by Gaussian noise of scale sigma (about 20% of the block's short side in Exp 1). Optionally jitter mass or add a small random force phi (a "light tap") to model unknown forces.
2. **Run a physics engine** forward on the jittered scene (the 2013 paper used ODE; any rigid-body engine works).
3. **Read out a predicate.** Stability: did blocks move more than a threshold. Direction: where did the centre of mass land. Responsibility: see 4.2.
4. **Average over samples.** The probability of the outcome is the fraction of samples where the predicate is true. People seem to use about 3-7 samples (a08), so the estimate is itself noisy.
5. **Response model.** Map probability to a 1-7 rating or a binary choice.

Why noise matters: a barely balanced tower is stable with exact physics but falls in most perturbed samples. So the model says "unstable", as people do (a03). Without noise the model cannot predict that.

### 4.2 Counterfactual simulation model (CSM)

For a candidate cause C and outcome E:
1. Simulate what actually happened (with noise) and record whether E happened.
2. **Intervene:** remove C (or change it) and simulate again many times with noise.
3. Compute the probability that E would have differed without C. Causal strength is higher when E depends on C.
4. The full model combines several aspects: **whether** E depends on C, **how** E happened (how close in detail), and **sufficiency/robustness** (b04, a17). Weights differ between people (b05).

Rule of thumb from the data: noise-free counterfactuals fit worse in RMSE (30.28 vs 19.84; a16). The ask order matters (counterfactual-first r=.99; causal-first r=.92; b03).

### 4.3 Bayesian inverse planning (intuitive psychology)

1. Write an agent model: state, goal/desire, belief, action policy (usually a noisy rational planner: choose actions that approach the goal under the believed state).
2. Observe actions.
3. Compute posterior over goals and beliefs: P(goal, belief | actions) is proportional to P(actions | goal, belief) times the prior.
4. Answer a question by reading the posterior.

LLM-era versions put a language model in one or more slots:

| System | LLM does | Code does | Source |
|---|---|---|---|
| NIPE | translate story to code model | inverse planning | b23, c17 |
| BIP-ALM | score action likelihood (fine-tuned small LM) | Bayes update | b22, c03 |
| AutoToM | propose which variables and time steps; score likelihood; add variables when uncertainty is high | posterior | c04 |
| LAIP | propose hypotheses and likelihoods | posterior arithmetic | c19 |
| ThoughtTracing | generate hypotheses about a character's belief, weight by action likelihood, resample (sequential Monte Carlo style); no question seen in advance | weighting, resampling | d07 |
| LIRAS | build symbolic agent model from video and text | Bayesian engine | c18 |
| SIMPLE / PHASE | physics-grounded planner | inference over goals and relations | c20 |

Key empirical lesson in LIRAS: replacing the Bayesian engine with the LLM itself dropped correlation with humans to 0.33-0.80, about as poor as the base model (c18). The engine matters, not only the LLM front end.

### 4.4 Simulate-then-reason with an external engine (Mind's Eye, LLMPhy)

1. Parse the question into a scene description (code or structured text).
2. Run it in an engine (MuJoCo in Mind's Eye; a rigid-body engine in LLMPhy).
3. Paste the result into the prompt (Mind's Eye) or use the reconstruction error as feedback to the LLM that proposes physical parameters (LLMPhy: the LLM writes simulator programs, guesses friction and mass, and gets error back; c16).
4. The language model answers from the pasted result.

The simulator must be correct. Bad simulations ground the model in wrong results (c01 limits). In UTOPIA the engine also generated the questions, so it matches by construction (a28 limits).

### 4.5 Language model as world model (RAP)

Use the LM to propose the next state after an action, and run Monte Carlo tree search over imagined states with a reward from the LM and a check. LLaMA-33B reached 64% average on Blocksworld, with CoT near zero on hard cases (a29). The error rate of the LM as simulator limits it.

### 4.6 Latent predictive video models (V-JEPA)

Predict masked video in a learned representation space, not in pixels. Surprise = prediction error. Pairwise test: score both videos, the one with higher error is "impossible". It reaches 98% on IntPhys with small data (a24, a25), but IntPhys 2 gives 53-58 (c08).

## 5. What holds up

**Holds up well (several sources):**
- People err on simple physics under some answer formats. Evidence: classic errors (a19), format sensitivity in the pendulum (b07, secondhand), and the preregistered Ludwin-Peery results (d16-d18).
- Causal judgments track counterfactuals. Consistent across Exps in a13-a18, but one research group (single lab).
- MLLMs perform near chance on video physics plausibility. Four independent benchmark papers (IntPhys 2, GRASP/Pixels-to-Principles, PhysBench, Schulze Buschoff) agree (K04).
- Tools beat tricks. Mind's Eye, LLMPhy and PhysAgent each find that calling an external engine or specialist tool beats CoT or scale (K08, K14).
- LLM theory-of-mind is brittle under trivial rewording. Three independent papers (Ullman, Shapira, ExploreToM) (K10).
- Bayesian scaffolds with an LLM in the likelihood slot beat LLM-alone on ToM. Five systems (K11).

**Weak or untested:**
- **Battaglia 2013 has no direct modern-N replication in our sources.** We opened the original and the critics, but no preregistered replication of the stability illusion or the 3-7 sample estimate. The Ludwin-Peery studies (N=100, 60, 60) are related challenges, not replications (d16-d18; claims K01). Treat the 2013 numbers as single-lab.
- Exact correlation values in Battaglia 2013 were not recovered from the page text we read (b01).
- Fischer 2016 fMRI has N=12; the overlap claim is not causal.
- Gerstenberg's CSM: all human data comes from one group on billiard-ball scenes (K02 single-source). Order effects change the match (.99 vs .92).

**Failed or negative results that matter:**
- Physion: adding simulated future frames to the readout gave no gain (p=0.53) (b11).
- Particle simulators with true state do not match humans on adversarial stimuli (b10).
- Training in a block-tower simulator with RL or SFT raised in-task accuracy to 0.94-0.97 but did not transfer (c13).
- SimToM gave little or negative gain for GPT-4 on BigToM (-1.2) and little on MMToM-QA (52.5 vs 48.0 base) (c05, c03).
- ThoughtTracing self-correction lowered scores (-5.0, -3.8, -9.0) (d10).
- Plain CoT gave small changes on video physics (c09) and PhysBench (d06); pure-language reasoning lowered some PhysBench scores (d06).

**Moderators.**
- Model strength: perspective filtering helped GPT-3.5 (+47.0 ToMI) and not GPT-4 on BigToM (c05). Reasoning models over-reason on true-belief items (d08, d10).
- Answer format: Gemini 2.5 Flash does better with yes/no than with a 0/1 digit; most models do worse with more frames; pair judging is above chance and single-video near chance (d02, d03).
- Question order for humans: counterfactual first gives a tighter causal match (b03).
- Evaluation: IntPhys 2 reports each model's best run, which favours models; humans saw 10 videos of context, models did not (d01).
- Sample sizes in exclusion-heavy online studies: Ludwin-Peery Exp 1 dropped about half of 201 recruits (d16).

**Interventions that worked:** external engine call (Mind's Eye +27.9 zero-shot, +46.0 few-shot), engine plus LLM parameter search (LLMPhy 72.0 to 75.8 vs 32.1 intuition-only on TraySim), Bayesian scaffolds (AutoToM +19 points over GPT-4o mean), hypothesis tracing (+16.5 ParaphrasedToMi for GPT-4o).
**Interventions that did not work:** CoT or self-consistency as a substitute for a simulator, scale alone (1.3B to 175B: +1.8 few-shot without sim), RL in a simulator for transfer, generic over-reasoning on ToM.

## 6. Language models

**Text and vision-language models on physics plausibility.**
- IntPhys 2: best MLLM (Gemini 2.5 Flash) 55.63 overall, 64.42 on the easy split, humans 96.44; GPT-4o 53.75; V-JEPA 2-h 57.51 (c08, d01). The critique confirms the 64% (easy) and 55.63 (overall) are two columns of one table.
- GRASP and Pixels-to-Principles: at most about 54% vs about 80% humans (a30, c09, c10). Vision encoder probes reach 70.8-85.0%, so the signal exists in the encoder and the language side does not use it (c09; probes are trained on the benchmark's splits).
- PhysBench: GPT-4o 49.49% vs humans 95.87% (d04). Errors: 37-45% perception, 23-35% missing knowledge (d05). CoT +1 to +6 points per domain; PhysAgent up to +18.4% overall on GPT-4o (d06).
- Tower stability (real photos): only GPT-4V and Claude 3 above chance (a26).
- Fluid dynamics benchmark: Qwen2.5-VL 30.0-32.73%, closed models peak 39.79% NFS; scaling Qwen2-VL 3B to 72B 24.40 to 28.13 (c15). Training with simulator data raised fluid tasks by up to +20.7% (training, not a scaffold).
- Video diffusion models (LikePhys): best models about 43.6% preference error (lower is better; 50% is random), fluid scenes such as faucet 30-40% error, rivers over 70% (a31; not re-checked against full text).

**Causation and counterfactuals.**
- Vision LLMs fail on Gerstenberg clips: best counterfactual R2 .185 vs human-human .698 (a27).
- Text counterfactuals are easy for GPT-4: CRASS 92.44, necessity above 92%, sufficiency 78% (d13, d14). So a re-simulation step has little headroom on easy items.
- No study compares an explicit "remove the cause and re-simulate" step with CoT against graded human causal ratings.

**Text physics.** PHYBench: Gemini 2.5 Pro 36.9% vs experts 61.9% (d19). This is formal problem solving, not intuitive physics, and has no code-execution arm.

**Theory of mind.**
- Classic false belief: GPT-4 (June 2023) solved 75% of 40 tasks, GPT-3.5 20% (d20). Trivial alterations break them (b19, b21): GPT-4 0% on "inon" and transparent access (b21).
- ExploreToM adversarial: GPT-4o 9% average (d11).
- FANToM all-questions: humans 87.5; GPT-4 + CoT 26.6 or 14.8; later GPT-4o 11.1 and o1-preview 44.4 (d12, d07, d08).
- Reasoning models are not the answer: o1, o3-mini, R1 score at or below GPT-4o with ThoughtTracing, use more tokens, and fail true-belief items (d08, d09, d10). Only o1 on MMToM-QA (about 76) beats the scaffold.
- AutoToM mean 82.43 vs reasoning models 69-74 (c04). Exceptions: Hi-ToM o3-mini-high 75.0 vs 72.5.
- The gap can close with a stronger model: on a key-and-door task o3 matched LIRAS (c18).

**What changed results, by how much (LLM side).**

| Change | Effect | Source |
|---|---|---|
| Call physics engine, paste result | +27.9 zero-shot, +46.0 few-shot (GPT-3 175B) | c01 |
| CoT instead | about +4.6 few-shot on the same model | c02 |
| Self-consistency | about +8.7 few-shot | c02 |
| Scale 1.3B to 175B, no engine | +1.8 few-shot | c02 |
| Vision-expert wrapper (PhysAgent) | +18.4% overall, +49.5% scene on GPT-4o | d06 |
| LLM writes simulator programs (LLMPhy) | 32.1 (intuition) to 72.0-75.8 on TraySim | c16 |
| Hypothesis tracing on GPT-4o | 59.5 to 76.0 on ParaphrasedToMi | d07 |
| Bayesian agent-model scaffold | MMToM-QA 44.0 to 83.00 (AutoToM, GPT-4o) | c04 |
| Perspective filter | +47.0 for GPT-3.5, -1.2 for GPT-4 on BigToM | c05 |
| Backend swap in AutoToM | Qwen3-235b MMToM-QA 34.8 to 71.1; DeepSeek-chat-v3 45.0 to 67.5 | c04 |
| More reasoning effort | no reliable gain on ToM | d09 |

**Caveats.** Almost all LLM evidence is vision-language or ToM. No study tests the simulation hypothesis on text-only physical reasoning with a 2025-26 reasoning model, with and without a code simulator at equal tokens (critique, Gap 1). The scaffold-versus-reasoning-model comparisons use o1, o3-mini and R1, not full o3, Gemini 2.5 Pro or Claude 4-class models (critique correction: "o3" in some earlier lines means o3-mini).

## 7. What our agent should take

Our agent is a scaffold over a language model. Status marks: [E] established (two or more independent sources), [S] single-source, [C] contested.

### Add now (established)

| # | Take | Schema part | Status | Evidence |
|---|---|---|---|---|
| A1 | **When a question is about a physical or numerical process that can be run, write and run code (a simulator or script) and read the result, instead of imagining or reasoning in prose.** Check that the simulator matches the question (the result is only as good as the model). | O (tool use), S4 TEST | [E] | K08, K14; c01, c02, c16, d06, a28 |
| A2 | **Do not trust the model's internal physical intuition on perception-heavy or spatial input.** Perception errors are 37-45% of failures; vision-language models are near chance. Prefer extracting state to text or code first (state extraction is the bottleneck). | S2 REPRESENT; G (no blind trust) | [E] | K04, K07; d05, a22, a24, c09 |
| A3 | **Robustness check by rewording.** Run each ToM-style or false-belief item in its original and a trivially altered form (transparent container, unreadable label). Require equal answers; unequal answers mean low confidence, not a verdict. | G (robustness), S8 VERIFY | [E] | K10; b19, b21, c06, c07, d11 |
| A4 | **For beliefs and goals of other agents, use a code-run hypotheses-then-likelihood-then-posterior step** (model proposes hypotheses and scores likelihood; code multiplies and normalises). | O (structured inference); G5 (code selects) | [E] | K11; b22, c03, c04, c17, c18, c19, d07 |
| A5 | **Do not expect scaffold gains to transfer across task types without a test.** Training gains did not transfer (c13). Log per class. | G7 | [E] fits existing guardrail; evidence single-source | c13 |

A1 and A4 mostly support what G5 and G7 already say. They are not new states.

### Test first

| # | Take | Schema part | Status | Evidence |
|---|---|---|---|---|
| T1 | **Counterfactual step ("remove the proposed cause, re-run the story, compare") for causal attribution questions**, scored against graded human ratings. Headroom is small on easy items (GPT-4 92% CRASS), so test on sufficiency, short-circuit and graded-rating items. | O (counterfactual check) | [S] | K02, K18; a13-a17, d13, d14 |
| T2 | **Noisy sampling of imagined outcomes (3-7 rollouts with perturbed inputs) and report the fraction.** Test whether it improves calibration against deterministic one-shot reasoning. Humans use about 3-7 (indirect estimate). | G (sample budget); S4 | [S] | K01, K15; a08, a16 |
| T3 | **Perspective filter (SimToM) gated by model strength.** Gain only expected for weaker models; it hurt or did nothing for GPT-4 on BigToM (-1.2) and on MMToM-QA. | O (perspective filter) | [S] | K12; c05, c03, d10 |
| T4 | **Skip belief-tracking when all parties share information.** Reasoning models and CoT hurt true-belief items. | G1 (doubt only on a signal) | [S] | K16; d08, d10 |
| T5 | **Hypothesis-weighting scaffold (ThoughtTracing-style) against a modern reasoning model at equal tokens.** The paper's claim is fewer tokens and higher score vs o1, o3-mini, R1; no one tested full o3, Gemini 2.5 Pro or Claude 4-class models. | O | [S] | K11, K16; d07-d09 |
| T6 | **Answer-format consistency check:** ask the same physical question as choose, rank and free-text, and flag disagreement. | G (do not trust one mode), S8 | [C] (humans: b07; LLMs: only generic format sensitivity d02, d15) | K03; b07, d02, d15 |
| T7 | **Caption-plus-simulator pipeline vs end-to-end on perception-controlled items.** | O, S2 | [S] | K20; d05, d06 |
| T8 | **Cap what an imagined rollout is trusted to track** (no more than a handful of objects; no duration comparisons). Human data (d16-d18) says people cannot do this; whether models can is unknown. | G | [S] human-only | K17; d16-d18 |
| T9 | **LM-as-world-model with search (RAP) for planning tasks**, against CoT at equal tokens. | O (search over imagined states) | [S] | K09; a29 |

Not for the schema: V-JEPA-type latent video prediction, simulator RL, and fluid-dynamics fine-tuning (training or perception, section 9).

## 8. Concrete tests on our bench

All arms run at equal total tokens (setup, code-run and sampling all count, per G7). Report mean over at least 3 seeds and a paired difference with a confidence interval.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| B1 Simulator tool | 50 text-described intuitive-physics items (tower stability, ball paths, collisions, fall timing), with ground truth from a physics engine | (a) plain; (b) CoT; (c) self-consistency; (d) write-and-run a short simulator | accuracy; calibration (Brier) | (d) beats (b) and (c) by 10+ points if Mind's Eye transfers; no gain if items are easy (as the 92% CRASS suggests) |
| B2 Noisy rollouts | same 50 items plus 20 delicately balanced "illusion" items | (a) one deterministic simulation; (b) 3 noisy rollouts; (c) 7; (d) 20 | accuracy on balanced items; Brier | noisy rollouts better calibrated on near-threshold items; extra rollouts flatten after about 7 |
| B3 Counterfactual step | 40 text clips of Gerstenberg-type collisions with graded human causal ratings (to be built, or Gerstenberg's data) | (a) direct rating; (b) CoT; (c) "remove cause, re-simulate, compare" | r and RMSE vs human mean rating | (c) above (b) on r by 0.05 or more; no gain on easy binary items |
| B4 Belief tracking | ToMi, BigToM, FANToM, ExploreToM subsets, with true-belief controls | (a) plain; (b) CoT; (c) SimToM filter; (d) hypothesis-weighting scaffold (TT-style); (e) code-run Bayes (AutoToM-style) | accuracy on false-belief and true-belief separately; tokens | (d)/(e) beat (b) on FANToM and ExploreToM; (c) gains only on weaker model; CoT hurts true-belief |
| B5 Gate on shared information | BigToM true-belief and ToMi true-belief items | (a) always track beliefs; (b) skip when all parties share info | true-belief accuracy | (b) gives +5 or more points on true-belief items without loss on false-belief |
| B6 Rewording robustness | 60 false-belief items with 3 trivial variants each | (a) plain; (b) consistency check across variants; (c) check plus re-run on disagreement | accuracy on altered variants; consistency rate | (b)/(c) raise worst-variant accuracy; (b) alone gives calibration only |
| B7 Format consistency | 30 physics items asked as choose, rank, free text | (a) single format; (b) three formats, majority; (c) three formats, flag disagreement | accuracy; flag precision | (c) catches errors if format sensitivity exists in LLMs (unknown) |
| B8 Caption plus simulator | 40 image items with text caption from a vision model | (a) end-to-end VLM; (b) VLM caption then code simulator | accuracy | (b) above (a) if errors are mostly reasoning; same if perception dominates |

## 9. What does not transfer, and why

- **Latent video prediction (V-JEPA), pixel surprise, violation-of-expectation tests.** These are properties of a vision model's training, not of a scaffold. Our agent does not train, and its text channel carries no pixels (a24, K05).
- **Simulator RL and physics fine-tuning (c13, c15).** Training, not scaffold; no cross-task transfer found anyway.
- **The 2013 sample count (3-7) as a number to hard-code.** It is an indirect estimate for human noise, not an optimum for an LLM (a08).
- **Brain localisation (Fischer 2016).** Overlap with multiple-demand regions says nothing about how to arrange states in a scaffold (a12).
- **The full perception-to-simulation pipeline.** The agent usually receives text. Physion shows that models given true state match humans, and models given pixels do not; our items start with the state in words, so the bottleneck is elsewhere (a22).
- **Human "errors" as targets.** Matching human error patterns (stability illusion, conjunction fallacy) is not a goal for an agent that should be correct. We want the calibration benefit of noise, not the illusion (a03, d18).
- **ToM benchmarks that were made with GPT-4 or are templated** (BigToM, ToMi): gains may be partly artefacts of the template (c05 limits).
- **Heider-Simmel style animation tasks (SIMPLE, PHASE).** 2D synthetic agents; not our item types (c20).
- **Open-ended "imagination".** There is no evidence in this subfield that prompting a model to "imagine" or "visualise" helps; every positive LLM result uses an external engine or a code-run inference step, not imagination in text.

## 10. Open questions

1. Do 2025-26 reasoning models beat humans on text-described physics and causal scenarios, with and without a code simulator, at equal tokens? (Gap 1; only PHYBench d19 at hand.)
2. Does an explicit counterfactual re-simulation step beat CoT against graded human causal ratings, and by how much? (Gap 2.)
3. How many imagined rollouts per question are best for an LLM, and does injected noise improve calibration as it does in the human models? (Gap 3; nothing found.)
4. Does perspective filtering still help any frontier model on adversarial ToM sets (ExploreToM)? (Gap 4.)
5. Does the hypothesis-weighting scaffold keep its gain over full o3, Gemini 2.5 Pro or Claude 4-class models, and at what token cost? (Gap 5; token ratios only from a figure.)
6. Has anyone replicated the Battaglia stability illusion or the 3-7 sample estimate with modern N and preregistration? (Gap 6.)
7. Do LLMs show the draw-versus-place framing effect: same physics, different answer format, different accuracy? (Gap 7.)
8. Is the IntPhys 2 and GRASP failure perception or reasoning? Probes say the encoder has the signal (c09); PhysBench says 37-45% of errors are perception (d05). Does a caption plus simulator pipeline close it? (Gap 8.)
9. Do scaffold gains transfer across physical task types when the only "training" is a prompt-level scaffold? (Gap 9.)
10. LikePhys, LLMPhy, SIMPLE, LAIP, LIRAS and the Battaglia 66% number were not re-checked against full text beyond what the earlier agents recorded (Gap 10, partly closed).
11. Is the human simulation model right at all? Davis et al. say at most a small part; no study has tested the mixed-system claim that people switch between simulation and heuristics (a09, a19).

## 11. Sources

[V] = opened and read this run (or by the earlier agents, per the opened flag); [M] = snippet or citation only.

| Source | Mark | URL |
|---|---|---|
| Battaglia, Hamrick, Tenenbaum (2013) Simulation as an engine of physical scene understanding | [V] (PMC text; math stripped) | https://pmc.ncbi.nlm.nih.gov/articles/PMC3831455/ |
| Battaglia et al. 2013, PNAS page | [M] | https://www.pnas.org/doi/10.1073/pnas.1306572110 |
| Fischer, Mikhael, Tenenbaum, Kanwisher (2016) Functional neuroanatomy of intuitive physical inference | [V] | https://pmc.ncbi.nlm.nih.gov/articles/PMC5003259/ |
| Gerstenberg, Goodman, Lagnado, Tenenbaum (2021) Counterfactual simulation model | [V] | https://cicl.stanford.edu/papers/gerstenberg2021csm.pdf ; https://discovery.ucl.ac.uk/id/eprint/10134339/1/Gerstenberg%20et%20al.%20-%20A%20counterfactual%20simulation%20model%20of%20causal%20judgment.pdf |
| Wu, Sridhar, Gerstenberg (2022) That was close! | [V] | https://cicl.stanford.edu/papers/wu2022close.pdf |
| Davis, Marcus, Ludwin-Peery, Gureckis (2021) Physics engines as cognitive models | [V] | https://cs.nyu.edu/~ed1/papers/CogPsychFinal.pdf |
| Ludwin-Peery, Bramley, Davis, Gureckis (2021) Limits on simulation approaches | [V] | https://osf.io/preprints/psyarxiv/xhzuc |
| Bear et al. (2021) Physion | [V] | https://arxiv.org/abs/2106.08261 |
| Wu et al. (2023) Physion++ | [V] (abstract level) | https://arxiv.org/abs/2306.15668 |
| Garrido et al. (2025) V-JEPA intuitive physics | [V] | https://arxiv.org/abs/2502.11831 |
| Bordes et al. (2025) IntPhys 2 | [V] | https://arxiv.org/abs/2506.09849 |
| Ballout, Jassim, Bruni (2025) Pixels to Principles | [V] | https://arxiv.org/abs/2507.16572 |
| Jassim et al. (2023) GRASP | [V] | https://arxiv.org/abs/2311.09048 |
| Schulze Buschoff et al. (2024/2025) Visual cognition in multimodal LLMs (one study, two versions) | [V] | https://arxiv.org/abs/2311.16093 |
| Schulze Buschoff et al. (2026) Can VLMs learn intuitive physics from interaction? | [V] | https://arxiv.org/abs/2602.06033 |
| Chow et al. (2025) PhysBench | [V] | https://arxiv.org/abs/2501.16411 |
| Newman et al. (2026) LikePhys | [V] (not re-checked) | https://arxiv.org/abs/2510.11512 |
| Li et al. (2026) Scene Dynamic Field | [V] | https://arxiv.org/abs/2604.03302 |
| Liu et al. (2022) Mind's Eye | [V] | https://arxiv.org/abs/2210.05359 |
| Cherian et al. LLMPhy | [V] | https://arxiv.org/abs/2411.08027 |
| Hao et al. (2023) RAP | [V] | https://arxiv.org/abs/2305.14992 |
| Wong et al. (2023) From word models to world models | [V] | https://arxiv.org/abs/2306.12672 |
| Kosinski (2024) ToM in LLMs | [V] (abstract and results) | https://arxiv.org/abs/2302.02083 |
| Ullman (2023) trivial alterations | [V] | https://arxiv.org/abs/2302.08399 |
| Shapira et al. (2023) Clever Hans | [V] | https://arxiv.org/abs/2305.14763 |
| Gandhi et al. (2023) BigToM | [V] | https://arxiv.org/abs/2306.15448 |
| Jin et al. (2024) MMToM-QA | [V] | https://arxiv.org/abs/2401.08743 |
| Ying et al. (2023) NIPE | [V] | https://arxiv.org/abs/2306.14325 |
| Zhang et al. (2025) AutoToM | [V] | https://arxiv.org/abs/2502.15676 |
| Wilf et al. (2023) SimToM, Think Twice | [V] | https://arxiv.org/abs/2311.10227 |
| Ying et al. (2025) LIRAS | [V] | https://arxiv.org/abs/2506.16755 |
| Gelpi, Xue, Cunningham (2025) LAIP | [V] | https://arxiv.org/abs/2507.03682 |
| Ying et al. (2026) PHASE and SIMPLE | [V] | https://arxiv.org/abs/2603.27410 |
| Kim et al. (2025) ThoughtTracing | [V] | https://arxiv.org/abs/2502.11881 |
| Sclar et al. (2024) ExploreToM | [V] | https://arxiv.org/abs/2412.12175 |
| Kim et al. (2023) FANToM | [V] | https://arxiv.org/abs/2310.15421 |
| Kiciman et al. (2023) Causal reasoning and LLMs | [V] | https://arxiv.org/abs/2305.00050 |
| Wu et al. (2024) Reasoning or reciting | [V] (abstract and structure) | https://arxiv.org/abs/2307.02477 |
| Qiu et al. (2025) PHYBench | [V] | https://arxiv.org/abs/2504.16074 |
| Piloto et al. (2022) PLATO | [M] (no URL recorded) | none recorded |
| Baker, Saxe, Tenenbaum (2009) Action understanding as inverse planning | [M] (no URL recorded) | none recorded |
| Siegler (1976); McCloskey; Halloun and Hestenes (1985); Smith and Vul; Lerer et al. (2016) | [M] (second-hand through Davis et al. and Schulze Buschoff) | see Davis et al. above |

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 5 established claims: 3 confirmed as written, 2 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **C03.08-K10** (number corrected). GPT-4 97% and 0% (in-on, transparent access) check out, but the 78-81% range mixes two cases: for GPT-3.5 with 'Sam cannot read', P(chocolate) is 98% (belief prompt 1) and 78% (prompt 2); 81% belongs to the trustworthy-testimony variant. Corrected claim: LLMs pass classic false-belief tests but fail trivial alterations: GPT-4 97% on the original false-belief items, 0% on some adversarial categories (in-to-on, transparent access); GPT-3.5 still answers 'chocolate' with probability 98% and 78% on the two belief prompts when Sam cannot read the label.
- **C03.08-K14** (number corrected). 72.0 on TraySim is the Best-of-K random-search baseline, not LLMPhy; LLMPhy variants score about 77-80 (CMA-ES baseline 75.8). Corrected claim: Physics-grounded or tool-augmented wrappers help VLMs on physics benchmarks (PhysAgent +18.4% on GPT-4o; LLMPhy reaches about 77-80 on TraySim versus 32.1 for intuition-only GPT-4o, above the random-search Best-of-K baseline at 72.0) while plain CoT does little.
