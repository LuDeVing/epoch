# Theory of mind: deep document

*Subfield A17.12. Evidence ids (a01-a32, b01-b28, c01-c33, d01-d17) are lines in evidence_a-d.jsonl in this folder. Claim ids (K01-K28) are in claims.jsonl. Gaps and number checks are in critique.md. Status marks: [E] established, [S] single-source, [C] contested. For our agent this subfield is background, with one actionable finding (section 7).*

## 1. What it is

Theory of mind (ToM) is the ability to attribute mental states to oneself and others and to use them to explain and predict behaviour. Premack and Woodruff (1978) defined it this way: an individual has a theory of mind if he imputes mental states to himself and others. They called it a theory because mental states cannot be seen and the system is used to predict behaviour (a01). The states they listed: purpose, intention, knowledge, belief, thinking, doubt, guessing, pretending, liking.

The field later narrowed this broad idea to one test: the false-belief task. Can you predict what an agent does when the agent's belief differs from the true state of the world? This is the core case because a true belief can be predicted from reality alone, while a false belief cannot.

Four task families matter for this document.

- **Explicit false-belief tasks** (Maxi and the chocolate; Sally-Anne; unexpected contents). The child or model answers a question about where a person will look or what they think.
- **Implicit tasks in infants** (looking time, anticipatory looking, helping). No words. Contested.
- **Higher-order and social tasks** (beliefs about beliefs, faux pas, irony, hinting, strange stories).
- **Functional tasks** (adapt to a partner in a repeated game). These test use, not report.

For language models there are two further questions that humans do not face in the same form. Does the model track who knows what in a text? Does it use that state to choose or judge an action? The second question is the one that matters for us (sections 6 and 7).

Why it is background only for our agent. Our agent is a single-agent reasoning scaffold, scored on puzzles and problems with checks. Most of our items are not about other minds. The one finding that carries over is a general one: the model can state a fact and then fail to use it at the decision point (K09, K10).

## 2. History and theories in depth

### 2.1 Founding (1978-1985)

**Premack and Woodruff 1978 (a01-a05).** One chimpanzee, Sarah, 14 years old. The method: show a video of a human actor facing a problem, freeze the last 5 seconds, offer two photographs, one showing the solution.

- Four videotaped problems (Test 1). First series with crude alternatives (key, hose, plugged cord, lit wick): no errors. Second series with refined alternatives (key intact, twisted or broken; hose attached, unattached or cut; paper unlit, lit or burnt): 1 error in 12 choices (a02).
- Sarah's choices depended on who the actor was. Liked trainer: good alternative 8 of 8. Disliked person: good alternative 2 of 8. Ten consecutive appropriate responses in 13 trials, p < .01. With a three-choice version: good 7/8 for the liked trainer, 1/8 for the disliked one. With preference-matched bad options: bad choice 10/12 for the disliked person (a03).
- Test of different knowledge for different agents: a 4-year-old child and an adult faced the same problems. Sarah chose correctly 10 of 12 trials (5 per agent). The authors called the outcome negative and indeterminate (a04).
- The paper proposed later designs for knowing vs guessing, lying, deception and self-knowledge. No data (a05). It did not test false belief.

Rival explanation from the start: Sarah had met similar problems in daily life, so learned associations could explain the choices. One animal only. The trainer left the room to control cueing.

**The philosophers' reply.** The commentaries on that paper (Dennett and others, not opened here) pointed out that predicting a false belief is the clean test, because a true belief can be predicted from reality alone. That led to the child tasks below.

**Wimmer and Perner 1983 (a06, b26, d16, not opened).** The first change-of-location task with children (Maxi puts chocolate in the green cupboard, leaves, the chocolate is moved; where will Maxi look?). From memory only: most 3 to 4-year-olds fail, most 5 to 6-year-olds pass. We never retrieved the original per-age counts. Later pooled data are in Wellman et al. (a08).

**Baron-Cohen, Leslie and Frith 1985 (a07, b27).** Sally-Anne with dolls. Belief question correct: autistic children 4 of 20 (20%); Down syndrome 12 of 14 (86%); typical 23 of 27 (85%). Total 61 children. The autistic group had a similar or higher mental age. This put ToM impairment at the centre of autism research. It is one study; replications were not opened (K04 single-source).

### 2.2 Developmental theories

Two families read the same age curve (3-year-olds fail, 5-year-olds pass) in different ways (a08, a09, b22).

- **Conceptual change, theory-theory (Wellman and colleagues).** Children build a theory of mind in preschool. Evidence: Wellman, Cross and Watson (2001) meta-analysis of 178 studies. Preschoolers move from below chance to above chance in every country tested and under every task manipulation. Age, country and four task factors together explain 55% of the variance (R = .74, R2 = .55). Making the task simpler did not remove the age change. Wellman and Liu (2004, a10): 75 children aged 2y11m to 6y6m on 7 tasks follow a fixed order (Guttman and Rasch scales fit). Desires before beliefs, ignorance before false belief.
- **Modular early competence (Leslie, Scholl).** A theory-of-mind mechanism (ToMM) is innate and domain specific. The 3-year-old fails because selection processing (inhibiting the true-state answer) is immature, not because the concept is missing. Same meta-analysis, read as compatible (a09, b22). Autism is the contrast case: ToM-specific impairment, while 3-year-olds pass analogue tasks on false photographs and maps.
- **Simulation theory** (Gordon, Goldman, not in our evidence): you predict others by running your own mind offline with their inputs. The LLM descendant is perspective filtering (section 4.3).

**Two-system account (Apperly and Butterfill 2009, a15).** A fast, cheap, inflexible system tracks belief-like states (infants, animals, adults under load). A later, flexible, costly system supports full ToM. This resolves why infants "pass" and 3-year-olds fail. Adults still find belief reasoning demanding. This is the account that best predicts the later pattern in models: success on simple tracking, failure when flexible use is needed.

### 2.3 Infancy and the implicit-ToM crisis

- **Onishi and Baillargeon 2005 (a11).** Violation of expectation at 15 months. 56 infants (14 more excluded). Belief x action interaction F(1,48) = 31.24, P < 0.0001; inside true belief F(1,24) = 14.49; inside false belief F(1,24) = 16.69. Eight cells of 7 infants. Origin of the early-competence claim. Very small cells.
- **Kovacs, Teglas and Endress 2010 (a12).** Adults and 7-month-olds automatically encoded another agent's belief even when irrelevant. Abstract only read.
- **Krupenye et al. 2016 (a19).** Chimpanzees, bonobos and orangutans looked in anticipation at the place where an agent falsely believed an object was. Counts not read.
- **Woo and Spelke 2023 (a20).** 15-month-olds preferred an agent who opened the box with the protagonist's desired toy when the agent saw the move. 3 experiments, N = 118.
- **Heyes 2014 (a14).** Review of more than 20 nonverbal infant false-belief experiments: domain-general processes and low-level novelty can explain them. Proposed fixes: inanimate controls and self-informed belief induction.

The replication record is in section 5.

### 2.4 Formal and computational models

- **Bayesian theory of mind (Baker, Jara-Ettinger, Saxe, Tenenbaum 2017, a21, a22).** Treat the actor as a rational planner in a partially observable world (a POMDP) with beliefs, desires and percepts. Invert by Bayes' rule.
- **ToMnet (Rabinowitz et al. 2018, a23, a24).** A neural observer with a character net, a mental-state net and a prediction net, trained by meta-learning over many agents. It passed a gridworld Sally-Anne test.
- **Later LLM scaffolds** (SymbolicToM, SimToM, ThoughtTracing, Decompose-ToM, BIP-ALM, Hypothetical Minds) all echo these two ideas: explicit belief state, and inverse planning over hypotheses (section 4).

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Chimpanzee picks the solution photo for an actor with a problem | 0 errors with crude alternatives; 1 error in 12 refined choices; 10/12 on child vs adult test (indeterminate) | a02, a04 | [S] one animal |
| Chimp choices depend on who the actor is | liked 8/8 good vs disliked 2/8 good | a03 | [S] |
| Autistic children fail Sally-Anne | 4/20 vs 12/14 (Down) and 23/27 (typical) | a07 | [S] (K04) |
| Preschool false-belief shift from 3 to 5 years | 178 studies; R = .74, R2 = .55 | a08 | [E] (K01) |
| Fixed pass order of tasks | 75 children, 7 tasks, Guttman and Rasch fit | a10 | [E] |
| Infant looking-time false belief (original) | 56 infants; F(1,48) = 31.24 | a11 | [C] |
| Infant spontaneous-response meta-analysis | 56 conditions, 1,469 infants, beta 0.57 (0.33-0.80); year beta -0.11 | d14 | [E] shrinking |
| Sefo task replication (2 labs) | original not replicated in any age group except adults | a17 | [E] |
| Southgate direct replication | 160 infants aged 24-26 months, no anticipation effect | a18 | [E] |
| ManyBabies 2 | 521 toddlers, 45 labs; 703 adults; toddlers did not show the adult knowledge pattern | d15 | [S] page only |
| Adult automatic belief tracking | 13 experiments: attention-check artefact | a13 | [E] |
| Child ToM training | 32 papers, 1,529 children, g = 0.75 (0.60-0.89); trim-and-fill 0.72 | b20 | [S] |
| Training matched to the test | g up to 2.265; autism 0.014-0.778 | b21 | [S] |
| Bayesian ToM fits humans | belief r = .78, desire r = .91 (Exp 1); TrueBelief model r = -0.02 | a21, a22 | [S] |
| GPT-4 on 40 false-belief tasks | 75% (CI 66-84); GPT-3.5 20%; davinci-002 5%; unexpected contents 90% vs transfer 60% | a25, b01 | [C] (K07) |
| True-belief controls cut GPT-3.5 | 40% to 20%, chi2 = 25 | b02 | [E] |
| Trivial alterations break GPT-3.5 | bag task P(chocolate) 95-98% to 53-63% on altered items | c03, a27 | [E] (K07) |
| Shapira stress test | ToMi GPT-3.5 81% overall, 46% false belief; GPT-4 0% on transparent-access and in-on | a29, b04 | [E] (K08) |
| Stronger models on ExploreToM | Llama-3.1-70B and GPT-4o as low as 0% and 9% | b13 | [S] |
| Hi-ToM | all models under 60%; joint accuracy down about 32% from order 0 to 4 | a31, c20 | [E] |
| FANToM all-question-types | human 87.5; GPT-4 0613 + CoT 26.6 (June) / 14.8 (October, ALL*); ChatGPT 3.7; fine-tuned Flan-T5 XL 53.7 | b06, c09 | [E] (K14) |
| SimpleToM gap | mental state 95.6-97.9%; behaviour 49.5-67.0%; judgment 10-24.9% | b10, c15 | [E] (K09) |
| SimpleToM reminder | behaviour 82.8-96.9%; judgment Claude 84.1%, GPT-4o 42.2%, Llama-405B 25.8% | b11, c16 | [E] (K10) |
| SimToM filter (GPT-3.5) | BigToM FB +29.5 over 0-shot, +14.2 over CoT; oracle filter 96% | c11, c12 | [C] (K12) |
| SymbolicToM | GPT-3 ToMi +38 points to 92% | c24 | [E] (K13) |
| FaR | GPT-4 50% to 71% on T4D; others +12 to +18 | b09 | [E] (K13) |
| MMToM-QA | human 93.0; GPT-4V 44.0; BIP-ALM 75.3-76.7 | c23 | [E] |
| Strachan battery | hinting r = 0.32 (GPT-4 above); strange stories r = 0.60; faux pas r = 0.55 (GPT-4 below) | c17 | [E] (K16) |
| MoToMQA (Street) | ToM statements: humans 90.4%, GPT-4 88.6%; order 4/5/6 text 73.2/82.1/92.9 | d12 | [C] (K15, K27) |
| Reasoning length hurts ToM | o3 HiToM 0.838 low effort vs 0.693 high | d04 | [E] (K25) |
| Removing options helps | R1 0.549 to 0.691; Qwen3-8B-Reasoning 0.481 to 0.629 | d05 | [S] (K26) |
| Literal vs functional ToM | open models 92-97% literal, regret 0.54-1.02 vs tabular 0.083 | d06 | [C] (K17) |
| RL/SFT on ToM data | 0.5B 4th order 23.83% to 85.83%; OpenToM flat 56.9-61.8% | d08, d09 | [C] (K18) |

## 4. Mechanisms and models

Written so that an engineer can implement each one. All are scaffolds around a model call. None needs training.

### 4.1 Inverse planning (Bayesian ToM; a21, c23)

Model the other agent as a rational planner. State: world state s, the agent's belief b about s, desire d. The agent chooses actions with probability proportional to exp(-cost + value under b). Given observed actions, compute the posterior over (b, d) by Bayes' rule.

1. Define a small hypothesis set for b and d (for example: 3 candidate locations x 3 candidate goals).
2. Define the agent's observation function: what the agent could see at each step.
3. For each hypothesis, score the observed action sequence by the planner's likelihood.
4. Normalise in code. Pick the maximum or keep the distribution.

The fit: belief r = .78, desire r = .91 in the food-truck task, versus TrueBelief r = -0.02 and NoCost r = 0.10 (a22). The model has to include false beliefs and action cost to match humans.

LLM version (BIP-ALM, c23): a language model scores action likelihood under each hypothesis, and the Bayes step runs in code. MMToM-QA: 75.3 (GPT-J) and 76.7 (LLaMA 2) vs GPT-4V 44.0.

### 4.2 Explicit belief-state table (SymbolicToM, belief-state teams; c24, c30)

1. Parse the story into events: who is present, what is said, what moves.
2. Keep a table: for each character, for each fact, the last value they observed. Add a second level (what A thinks B believes) only if needed.
3. Update on each event: every character present at the event gets the new value.
4. Answer a question from the relevant row only.

SymbolicToM: GPT-3 on ToMi +38 points to 92%; supervised baselines dropped up to 54 points on paraphrased ToMi, the plug-in did not. In a cooperative text game, GPT-4 teams with a belief state finished in 12.3 rounds against 28.3 without (c30). Gains shrink for strong models and were measured only on ToM-style benchmarks.

### 4.3 Perspective filtering (SimToM; c11, c12)

Two calls.

1. Prompt 1: "Rewrite the story keeping only what character X knows." (The filter.)
2. Prompt 2: answer the question using only the filtered text.

Results (GPT-3.5-turbo): BigToM false belief 70.5 vs 41.0 zero-shot and 56.25 with CoT; ToMi false belief 81.0 vs SC-CoT 33.5. An oracle (hand-made) filter reaches 96%, so the filter step is the bottleneck. A single combined prompt did not match two prompts. GPT-4 already scores 89.0 on BigToM false belief zero-shot, so there is little to gain (a slight drop on BigToM). Decompose-ToM (d11) adds recursion and sub-steps: +28.13% over SimToM for GPT-4o on Hi-ToM, equal on FANToM.

### 4.4 Foresee and Reflect (FaR; b09)

A prompt that first asks the model to foresee what each person might do or face next, then to reflect on which action helps. GPT-4 on T4D (choose the right action when no one says which belief matters): 50% to 71%; other LLMs +12 to +18. Removing parts of the prompt dropped GPT-4 from 71% to 42% (critique.md). It beat CoT and Self-Ask.

### 4.5 Hypothesis tracing (ThoughtTracing; c25, d10)

A sequential-Monte-Carlo-style loop. For each new observation: propose hypotheses about the agent's mental state, weight each by how well it explains the next action, resample, and continue. No ground truth needed. GPT-4o + TT 76.0 and GPT-4o + TT + CoT 74.5 on ParaphrasedToMi, about 10 points above o1-low and o3-mini-low. On MMToM-QA GPT-4o + TT + CoT beat R1 and matched o3-mini-medium with under 50% of the tokens. Reasoning models are near 100 on false-belief items and below 50 on true-belief items, so over-reasoning on a simple case is a trap (K25).

### 4.6 Hypothesis scoring for other agents (Hypothetical Minds; c31)

Write hypotheses about another agent's strategy, score them on predictions of its next moves, refine them. Highest reward among LLM agents in Melting Pot, positive returns above 10 in all scenarios with evaluation and refinement.

### 4.7 The reminder (SimpleToM; b10, b11, c15, c16)

Step 1: ask what the person knows. Step 2: ask what they will do or whether the act was reasonable. The reminder variant puts the model's own step-1 answer directly beside the step-2 question. Behaviour prediction rises to 82.8-96.9%. Judgment rises to 84.1% for Claude-3.5-Sonnet but only to 42.2% (GPT-4o) and 25.8% (Llama-405B). Generic CoT leaves judgment under 40% (39.2, 35.2, 39.4). A system prompt does about nothing. Combining reminder and CoT gives Claude-3.5-Sonnet an average of 97.1% (c16).

### 4.8 Answer-format tricks

- Likelihood reformulation (c18): asking "is it more likely the speaker knew or did not know" removed GPT-4's faux-pas failure. The model could infer the state but was hyperconservative about committing.
- Removing multiple-choice options while reasoning, then matching the option afterwards (d05).
- Token caps on thinking at 1,000-2,000 tokens (d05).

## 5. What holds up

### 5.1 Human developmental findings

**Solid.** The 3-to-5 change on explicit false-belief tasks, across countries, with fixed task order (a08, a10; K01). The interpretation (conceptual change vs early module) remains open (K02).

**Infant implicit false belief: weakened.**

| Check | Result | Id |
|---|---|---|
| Sefo task, two labs | not replicated in any age group except adults | a17 |
| Direct replication of Southgate, Senju and Csibra, two original authors involved | 160 infants, 24-26 months, no anticipation; about half of infants looked at the target even with no belief needed | a18 |
| Preregistered adult anticipatory-looking replications | original not replicated; simpler explanations fit | a16 |
| Adult automatic belief tracking | 13 experiments, attention-check timing artefact | a13 |
| 11 of 15 violation-of-expectation papers from one lab | 73% | b17 |
| Re-analysis true-belief looking times | 13.04 s (SD 4.00) vs 13.00 s (SD 3.66), F(1,25) = 0.00, p = .963; 14/26 (54%) looked longer at unexpected event | b17 |
| Helping task replication | 37% success, 58% at greater distance, not above chance | b18 |
| Infant tasks at 14 and 18 months vs explicit false belief at 4-5 years | no association (two longitudinal experiments) | b19 |
| Meta-analysis 56 conditions, 1,469 infants | beta 0.57 (0.33-0.80), shrinks by -0.11 per publication year, funnel asymmetry | d14 |
| ManyBabies 2 | 521 toddlers, 45 labs; toddlers opposite to adults on knowledge vs ignorance (effect sizes not seen) | d15 |

Counterpoints: Krupenye et al. (2016) in apes and Woo and Spelke (2023, N = 118) are positive and not directly replicated in our evidence. Heyes (2014) and Apperly and Butterfill (2009) offer explanations: low-level novelty, or a separate cheap system. Setoh replication and a 2018 non-replication were seen as titles only (d17).

**Interventions in children.** Training works in the short run: g = 0.75 (0.60-0.89), 32 papers, 1,529 children, mean age 63 months; I2 = 55.5; published g = .942 vs unpublished .882; trim-and-fill 0.72; Egger p = .09 (b20). Largest when training matches the test (g 2.265 for false-belief training, 2.168 for sentential complements). Autism studies 0.014-0.778. One null (Kloo and Perner, g = 0.000). Age, gender, delay and year were not significant moderators. The abstract says active-control studies gave larger effects. Long-term transfer was not covered.

### 5.2 LLM findings: what replicated, what did not

| Claim | What happened | Ids |
|---|---|---|
| GPT-4 solves 75% of false-belief tasks (Kosinski) | Reproduced in spirit on his items. An independent rerun of his code gave lower GPT-3.5 results (two clear mispredictions, one borderline). | c07 |
| That implies human-like ToM | Trivial changes (transparent bag, non-reading protagonist) flip answers (Ullman). Adversarial categories drop GPT-4 to 0% (Shapira). Procedural generation drops GPT-4o to 9% (ExploreToM). | c03, a29, b13 |
| Reasoning models fixed this | Partly. Claude with thinking, GPT-5-high, R1 and grok-3-mini pass most Ullman alterations (14 items, tiny n). All fail transparent access and on-versus-in. | d01 |
| Non-reasoning models recover | No. 1,088-item set, 10 perturbation classes: steep drops. Only Llama-3-70B and DBRX stay at or above 50% on five classes. | d03 |
| More reasoning helps | No. o3 HiToM 0.838 at low effort, 0.693 at high. Caps at 1,000-2,000 tokens help open models. | d04, d05 |
| LLMs beat adults at order 6 | Not reliable. Text and Table 7 give 92.9% vs 82%; Table 2 gives 73. GPT-4 and humans differ significantly only at order 5 (humans better, p = .0126). | d12, d13 |
| Benchmark gains from RL show ToM | Small models gain by shortening answers; SFT matches RL; transfer to OpenToM flat. | d08, d09 |

Model-version drift: the same FANToM test gave GPT-4 26.6 (June) and 14.8 (October) (c09). A 12-point swing is as large as many effects in this field.

### 5.3 Moderators and boundary conditions

- **Item wording and structure.** Unexpected contents easier than unexpected transfer (GPT-4 90% vs 60%; a25). Positive-only completion (ToM-k) easier than variants with negative and second-order items (c08).
- **True-belief controls.** Adding them cut GPT-3.5 from 40% to 20% (b02). Reasoning models lose on true-belief items (d10).
- **Order and length.** Hi-ToM accuracy falls with order, story length and deception (a31). Models do better when the higher-order answer matches the lower-order answer.
- **Answer format.** Multiple-choice options hurt reasoning models (d05). A likelihood phrasing removes the faux-pas failure (c18).
- **Task type.** Physical-world belief tracking is easier than attitudes and psychological states (OpenToM, c21). Backward belief inference is hardest (humans 82% and 72%, models far below chance on it; a30).
- **Prompt aids.** Two-shot CoT lifted RLHF models (GPT-3.5 +41 points to 91%) but not non-RLHF davinci-2 (c14). Zero-shot CoT is inconsistent on BigToM, lowered ToMBench English average by 2.1% (b14), barely moved OpenToM attitude questions (c21).

### 5.4 Measurement problems

- Duplicate lines in our evidence (a08/b23, a28/b15/c05, a29/b04/c06, a25/b01/c01, a32/b08/c19) count papers once (critique.md).
- Shapira text and captions disagree (81% vs 0.70; 74.5% vs 0.61).
- Street et al. Table 2 disagrees with its own text.
- "GPT-4 equals a 6-year-old" is a label from a different task set (Kosinski compared with the Wellman meta-analysis), not a direct child test.
- Only 17 of 49 LLM ToM experiments in a 58-paper review compared with humans (34.7%) (b16).
- Almost all evidence is English text, many items multiple choice.

## 6. Language models

### 6.1 Timeline of results

| Period | Pattern | Key numbers |
|---|---|---|
| 2022 | GPT-3 well below humans | SocialIQa 55%, ToMi mind questions 60%; 10 to 35 shots add 1% (a28) |
| Early 2023 | "Emergence" claim | davinci-002 5%, GPT-3.5 20%, GPT-4 75% (a25) |
| 2023 | Stress tests | GPT-4 0% on transparent access and in-on (a29); FANToM ALL 26.6 vs human 87.5 (b06) |
| 2023-2024 | Benchmarks of structure | Hi-ToM under 60% (a31); OpenToM psych states weak (c21); ToMBench GPT-4 more than 10 points under humans (b14, c22); MMToM-QA GPT-4V 44.0 vs human 93.0 (c23) |
| 2024 | Battery vs humans | GPT-4 at or above humans on hinting and strange stories, below on faux pas (c17); MoToMQA GPT-4 88.6% vs 90.4% (d12) |
| 2024-2025 | Use vs know gap | SimpleToM: 96-98% mental state, 50-67% behaviour, 10-25% judgment (b10); literal vs functional (d06) |
| 2025-2026 | Reasoning models | pass most label-swap alterations, fail spatial access (d01); longer reasoning hurts (d04) |

### 6.2 What changed performance and by how much

| Intervention | Effect | Model | Status |
|---|---|---|---|
| RLHF plus two-shot CoT | +41 points to 91% | GPT-3.5 | [C] c14 |
| Perspective filter (SimToM) | +29.5 on BigToM FB | GPT-3.5 | [C] c11 |
| Perspective filter | small or negative | GPT-4 | c11 |
| Decompose-ToM over SimToM | +28.13% on Hi-ToM | GPT-4o | [S] d11 |
| SymbolicToM table | +38 to 92% on ToMi | GPT-3 | [E] c24 |
| FaR | 50% to 71% on T4D | GPT-4 | [E] b09 |
| ThoughtTracing | beats o1-low by about 10 points; under 50% of tokens | GPT-4o | [S] d10 |
| Reminder of own mental-state answer | behaviour 49.5 to 82.8; judgment 24.9 to 84.1 | GPT-4o / Claude-3.5-Sonnet | [E] b11 |
| Generic CoT | judgment stays under 40% | three models | [E] b11 |
| Higher reasoning effort | HiToM 0.838 to 0.693 | o3 | [E] d04 |
| Thinking cap 1,000-2,000 tokens | HiToM 0.706 for Qwen3-8B-R at 1,500 | open models | [S] d05 |
| Remove options | +0.142 (R1 HiToM) | reasoning models | [S] d05 |
| RL on ToM data | 23.83% to 85.83% (0.5B, 4th order) | small | [C] d08 |
| Fine-tune on ExploreToM | +27 on ToMi | Llama-3.1-8B | [S] b13 |
| Fine-tune on FANToM | +65 points in distribution; OpenToM flat | small | [C] d09 |

### 6.3 Why the models fail, as best the evidence says

- **Know vs use.** The mental state is inferred (about 96-98%), the behaviour is not predicted (SimpleToM). The fault is the link between the two steps, and a restated fact repairs it for some models.
- **Shortcut learning.** Perturbations that keep the logic flip answers (Ullman, Shapira, d03). Fine-tuning gains do not transfer across benchmark designs (d09).
- **Hyper-conservatism.** GPT-4 would not commit on faux pas until asked for a likelihood (c18).
- **Over-reasoning.** Reasoning models handle false belief and miss true belief (d10).
- **Multi-party tracking.** Models include unaware characters in list questions; CoT shifts the error to the opposite direction (c10).
- **No coherent model of mind.** GPT-4o matches humans on one paradigm, fails a logically equivalent one. Beliefs transfer across paradigms at r about .78; desires at r about .39 (c29, K22).
- **Functional ToM missing.** 92-97% literal accuracy, regret 0.54-1.02 vs 0.083 for a tabular learner. Even oracle inputs did worse than tabular. DeepSeek-R1-Distill-Qwen-32B matched tabular on fixed single-action partners (d06, d07).

### 6.4 Gaps in the LLM record

No source tests a reminder, filter or belief table at equal tokens against best-of-N for 2025-2026 reasoning models (K28). No GPT-5 or Claude 4 numbers were read for the table-based scaffolds. Frontier closed models are untested on functional ToM.

## 7. What our agent should take

Background only. Most of this field does not change the schema. Two items are worth acting on, and the rest are notes.

### Add now (established)

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| A1 | When a decision depends on a fact the model has already stated, code puts that earlier answer directly beside the decision question. Do this as a restatement step in S5 (revise) or before S7, not as a new state. Condition: use only where the schema's own checks show the fact was stated and then not used. | S5 | [E] for the effect (two sources), but see test U1 for G7; adding it unchecked would break G7 | b11, c16, K10 |
| A2 | Report accuracy on the worst perturbed split, not the mean, for any ToM-like step. Include a spatial-access alteration, because label-swap robustness does not generalise. | G10 | [E] | a29, c03, d01, d03, K08, K23 |
| A3 | Cap reasoning short by default and do not add more reasoning to simple belief items. Already in G11; this field gives four more sources (o3 effort, caps, o1 effort, true-belief collapse). | G11 | [E] | d04, d05, d10, K25 |
| A4 | A "know vs use" probe in our checks: when a step asks the model for a state, also test whether the same state gives the same answer when it must be applied. | G10 | [E] | b10, c15, K09 |

Note on A1: the finding is [E] in the literature (K10, two sources), but the schema rule G7 requires equal-token proof on our bench before it is kept. Mark it as "add on a test", and treat the test U1 in UNKNOWNS.md as the gate. Items A2 to A4 change evaluation or already-set guardrails and need no new element.

### Test first

| # | Item | Schema part | Status | Evidence | Test |
|---|---|---|---|---|---|
| T1 | Reminder step, n=restate the stated fact next to the decision question | S5 | [S] for strong 2025-2026 models; effect varies by model (GPT-4o 42.2, Llama 25.8, Claude 84.1 on judgment) | b11, K10, K28 | U1 |
| T2 | Perspective filter (rewrite to what X knows, then answer) on multi-party or information-asymmetry items | O3 (decompose) | [C] | c11, c12, d11, K12 | U2 |
| T3 | Belief-state table for items with several agents and hidden information | S2 | [E] for weak models, [S] for strong | c24, c30, d10, K13 | U3 |
| T4 | Hypothesis-and-weights loop (ThoughtTracing) as a way to track an unseen cause | S2/S3 | [S] | c25, d10 | U4 |
| T5 | Remove answer options while reasoning, then match | S5 | [S] | d05, K26 | U5 |
| T6 | Likelihood reformulation of a yes/no commit question | S5 | [S] | c18 | U6 |
| T7 | Short vs long reasoning on belief items, with true-belief controls | G11 | [E] on ToM, untested on ours | d04, d05, K25 | U7 |
| T8 | Counterexample items: add one altered item per class to S8 | S8 | [E] idea (G3), [S] on ToM | c03, d01, K07 | U8 |
| T9 | Functional check in an adaptive game | none | [C] | d06, d07, K17 | U9 |

## 8. Concrete tests on our bench

All arms at equal tokens (the plain arm gets extra samples with majority or code-selected answer, G4/G5). Report accuracy on the worst split and on true-belief controls.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| U1 reminder | SimpleToM-style items (state, then behaviour and judgment questions); 100 stories | (a) plain best-of-N; (b) plain CoT; (c) restate-then-decide with the model's own state answer | behaviour and judgment accuracy per model | Large for Claude-like models (judgment from 25 to 80); small for strong reasoning models; the gap to best-of-N is the test |
| U2 filter | BigToM false-belief and FANToM-style multi-party items | (a) best-of-N; (b) two-step filter then answer; (c) one-prompt filter | accuracy, FANToM all-question consistency | +0 to +15 for mid models; around 0 for frontier |
| U3 table | ToMi and Hi-ToM order 2-4; 3+ agents | (a) best-of-N; (b) code-kept belief table written by the model; (c) CoT | accuracy by order; token cost | Positive at orders 3-4, null at orders 0-1 |
| U4 trace | ParaphrasedToMi, MMToM-QA, ToMi true-belief control | (a) reasoning model alone; (b) hypothesis loop; (c) best-of-N | accuracy on true and false belief; tokens | Fewer tokens at about equal accuracy; check the true-belief drop |
| U5 no options | HiToM and a non-ToM multiple-choice set | (a) with options; (b) reason without options then match | accuracy | +10 to +14 points on reasoning models for ToM; unknown elsewhere |
| U6 likelihood | faux-pas items | (a) direct question; (b) likelihood phrasing | accuracy | Large gain if GPT-like hyper-conservatism shows |
| U7 length | HiToM and ToMATO items plus true-belief twins | (a) low effort; (b) default; (c) high effort; (d) capped at 1,000-2,000 | accuracy at equal tokens (best-of-N across short runs) | Short at least equal; the cap that gains is model-specific |
| U8 counterexample | 30 false-belief items plus 3 alterations each (transparent bag, non-reading protagonist, spatial access) | (a) plain; (b) plain with the altered twin run as a check | worst-split accuracy | Detects shortcut answers; the check catches them only if it differs |
| U9 functional | repeated rock-paper-scissors with a fixed partner | (a) plain; (b) Social QA; (c) hypothesis scoring | regret per step | Frontier models may close the gap |

Control for all: model version fixed and logged (the FANToM drift between June and October was 12 points).

## 9. What does not transfer, and why

- **Child developmental curves.** The 3-to-5 change is about learning, not prompting. A model has no developmental clock. Use 4 to 5-year explicit tasks only as benchmark calibration (K03).
- **Infant implicit tasks.** Fragile in humans, not usable as a model test, and we do not rely on implicit signs.
- **Autism findings.** One paper, human clinical, no agent mechanism.
- **Child training meta-analysis (g = 0.75).** Training matched to the test. Same issue as RL/SFT in LLMs: it measures overlap, not general ability (d09).
- **ToMnet and BIP-ALM as trained models.** They need training data from a simulated environment. Our agent is a scaffold with no training.
- **The "6-year-old" label.** A poor comparison across task sets (critique.md).
- **Benchmark gains from fine-tuning.** Not in scope; the only lesson is not to trust in-distribution gains.
- **Most of the ToM scaffolds.** All measured on ToM benchmarks and nearly all on weaker models (GPT-3.5 and GPT-4). They are not shown to help on general reasoning items. Do not generalise.
- **Social mind-reading for our problems.** Our problems have no other minds, apart from questions that mention people. The use of this field is as a source of "know vs use" and "perturbation robustness" checks.

## 10. Open questions

1. Do reminder gains survive at equal tokens against best-of-N for 2025-2026 reasoning models? (K28)
2. Do reasoning models pass the Ullman perturbations on a full-size item set, not 14 items? Do they fail spatial-access items still?
3. Which Street et al. numbers are right? Did any newer model get tested on MoToMQA?
4. Does SimToM-style filtering help strong models and non-ToM tasks (planning, argument analysis, negotiation)?
5. Does a belief table beat plain prompting for GPT-5 and Claude 4-class models, at equal tokens?
6. What do the ManyBabies 2 effect sizes say, and do they change how to calibrate model tests against children?
7. How big is the literal vs functional gap in frontier closed models in adaptive games, and does a scaffold help?
8. Does the Gong et al. result replicate in a third lab, given its 2,048-token output cap?
9. Is the failure of RL/SFT transfer due to dataset statistics, and would a scaffold avoid it?
10. Original numbers for Wimmer and Perner (1983) and Onishi and Baillargeon (2005) beyond F values; Setoh and a 2018 non-replication were not opened (d17).
11. Is the know-vs-use gap present in non-social tasks, for example a stated constraint that is not used at the answer step? (This is the main route into our schema; nothing in this field answers it.)

## 11. Sources

[V] = opened and read this session or in the evidence pass. [M] = snippet, record, abstract page only, or from memory.

| Source | Mark | URL |
|---|---|---|
| Premack and Woodruff (1978), Does the chimpanzee have a theory of mind? | [V] | https://www.cambridge.org/core/journals/behavioral-and-brain-sciences/article/does-the-chimpanzee-have-a-theory-of-mind/1E96B02CD9850016B7C93BC6D2FEF1D0 |
| Wimmer and Perner (1983), Beliefs about beliefs | [M] record only | https://pubmed.ncbi.nlm.nih.gov/6681741/ and https://doi.org/10.1016/0010-0277(83)90004-5 |
| Baron-Cohen, Leslie and Frith (1985), Does the autistic child have a theory of mind? | [V] via a secondary copy (a07); [M] DOI record | https://doi.org/10.1016/0010-0277(85)90022-8 |
| Wellman, Cross and Watson (2001), meta-analysis | [V] abstract | https://pubmed.ncbi.nlm.nih.gov/11405571/ |
| Scholl and Leslie (2001), Minds, modules, and meta-analysis | [V] | https://perception.yale.edu/papers/01-Scholl-Leslie-ChildDev.pdf |
| Wellman and Liu (2004), Scaling of ToM tasks | [V] | https://pubmed.ncbi.nlm.nih.gov/15056204/ |
| Onishi and Baillargeon (2005) | [V] PMC copy | https://pmc.ncbi.nlm.nih.gov/articles/PMC3357322/ |
| Kovacs, Teglas and Endress (2010) | [V] abstract | https://pubmed.ncbi.nlm.nih.gov/21205671/ |
| Phillips et al. (2015), A second look at automatic ToM | [V] abstract | https://pubmed.ncbi.nlm.nih.gov/26253550/ |
| Heyes (2014), False belief in infancy | [V] abstract | https://pubmed.ncbi.nlm.nih.gov/24666559/ |
| Apperly and Butterfill (2009) | [V] abstract | https://pubmed.ncbi.nlm.nih.gov/19839692/ |
| Kulke et al. (2019), Is implicit ToM real but hard to detect? | [V] abstract | https://pubmed.ncbi.nlm.nih.gov/31417713/ |
| Two-lab replication of the Sefo task (2020) | [V] abstract | https://pubmed.ncbi.nlm.nih.gov/33204438/ |
| Two-lab direct replication of Southgate, Senju and Csibra (2021) | [V] abstract | https://pubmed.ncbi.nlm.nih.gov/34457336/ |
| Krupenye et al. (2016), great apes | [V] abstract | https://pubmed.ncbi.nlm.nih.gov/27846501/ |
| Woo and Spelke (2023) | [V] abstract | https://pubmed.ncbi.nlm.nih.gov/35998080/ |
| Poulin-Dubois, Rakoczy et al. (2018), Do infants understand false beliefs? | [V] | https://www.psych.uni-goettingen.de/de/development/pdfs/poulin-dubois_ |
| Poulin-Dubois et al. (2020), stability of ToM, PLoS ONE | [V] | https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.02 |
| Barone, Corradi and Gomila (2019), infant meta-analysis | [V] abstract | https://pubmed.ncbi.nlm.nih.gov/31445431/ |
| ManyBabies 2 project page | [V] page only, no effect sizes | https://manybabies.org/MB2/ |
| Hofmann et al. (2016), training meta-analysis | [V] | https://pmc.ncbi.nlm.nih.gov/articles/PMC4792776/ |
| Baker, Jara-Ettinger, Saxe and Tenenbaum (2017) | [V] | https://compdevlab.yale.edu/docs/2017/Bakeretal2017.pdf (also https://www.nature.com/articles/s41562-017-0064) |
| Rabinowitz et al. (2018), Machine theory of mind | [V] | https://arxiv.org/abs/1802.07740 |
| Kosinski (2023/2024) | [V] | https://arxiv.org/abs/2302.02083 |
| Ullman (2023) | [V] | https://arxiv.org/abs/2302.08399 |
| Sap et al. (2022) | [V] | https://arxiv.org/abs/2210.13312 |
| Shapira et al. (2023), Clever Hans | [V] | https://arxiv.org/abs/2305.14763 |
| Gandhi et al. (2023), BigToM | [V] | https://arxiv.org/abs/2306.15448 |
| Moghaddam and Honey (2023) | [V] | https://arxiv.org/abs/2304.11490 |
| He et al. / Wu et al. (2023), Hi-ToM | [V] | https://arxiv.org/abs/2310.16755 |
| Kim et al. (2023), FANToM | [V] | https://arxiv.org/abs/2310.15421 |
| Zhou et al. (2023), FaR | [V] | https://arxiv.org/abs/2310.03051 |
| Wilf et al. (2023), SimToM | [V] | https://arxiv.org/abs/2311.10227 |
| Sclar et al. (2023), SymbolicToM | [V] | https://arxiv.org/abs/2306.00924 |
| Li et al. (2023), ToM for multi-agent collaboration | [V] | https://arxiv.org/abs/2310.10701 |
| Xu et al. (2024), OpenToM | [V] | https://arxiv.org/abs/2402.06044 |
| Chen et al. (2024), ToMBench | [V] | https://arxiv.org/abs/2402.15052 |
| Jin et al. (2024), MMToM-QA | [V] | https://arxiv.org/abs/2401.08743 |
| Strachan et al. (2024), Nature Human Behaviour | [V] | https://www.nature.com/articles/s41562-024-01882-z |
| Street et al. (2024), higher-order ToM | [V] | https://arxiv.org/abs/2405.18870 |
| Cross et al. (2024), Hypothetical Minds | [V] | https://arxiv.org/abs/2407.07086 |
| Gu et al. (2024/2026), SimpleToM | [V] | https://arxiv.org/abs/2410.13648 |
| Sclar et al. (2024), ExploreToM | [V] | https://arxiv.org/abs/2412.12175 |
| Riemer et al. (2025), ToM benchmarks are broken | [V] | https://arxiv.org/abs/2412.19726 |
| Sarangi, Elgarf and Salam (2025), Decompose-ToM | [V] | https://arxiv.org/abs/2501.09056 |
| Kim et al. (2025), ThoughtTracing | [V] | https://arxiv.org/abs/2502.11881 |
| Saritas et al. (2025), systematic review | [V] | https://arxiv.org/abs/2502.08796 |
| Lu et al. (2025), explicit reasoning for ToM | [V] | https://arxiv.org/abs/2504.01698 |
| Sarangi and Salam (2025), small LLMs and ToM | [V] | https://arxiv.org/abs/2507.15788 |
| de Haan et al. (2026), Reasoning promotes robustness | [V] | https://arxiv.org/abs/2601.16853 |
| Gong et al. (2026), To think or not to think | [V] | https://arxiv.org/abs/2602.10625 |
| Muchovej et al. (2026), GPT-4o lacks core features of ToM | [V] | https://arxiv.org/abs/2602.12150 |
| Nickel et al. (2026), perturbed false-belief dataset | [V] | https://arxiv.org/abs/2602.22072 |
| Crossref title-only leads (Setoh replication 2019; Cognitive Development 2018) | [M] | https://api.crossref.org/works |

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 9 established claims: 5 confirmed as written, 4 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **A17.12-K08** (reworded: the sources support less). Shapira (GPT-4 0% on in-on and transparent access; ToMi false-belief 46%), ExploreToM (0% and 9%) and Hi-ToM confirmed, but the 2026 update misattributes: de Haan 2026 says the persistent failures are transparent access (2A) and relationship change (2B), not on-vs-in; Hi-ToM under-60% holds for overall accuracy only (GPT-4 exceeds 60% on non-deceptive stories); Shapira reports ToMi overall as 81% in text but 70% in tables. Corrected claim: Benchmark scores for LLM ToM are not robust: adversarial or procedurally generated variants collapse models (GPT-4 0% on the transparent-access and in-on categories of Shapira et al.; Llama-3.1-70B and GPT-4o as low as 0% and 9% on ExploreToM; Hi-ToM overall accuracy under 60% for all four models tested; GPT-3.5 46% on ToMi false-belief questions, close to chance). Update 2026: reasoning models solve most Ullman-style alterations in a 14-item test but still fail transparent-access and relationship-change items (de Haan et al.), and non-reasoning open models still drop steeply under perturbation (Nickel et al.).
- **A17.12-K11** (reworded: the sources support less). Gong 2026 numbers (o3 HiToM 0.838 vs 0.693, 2,048-token cap, option removal) and OpenToM attitude result verified, but ToMBench zero-shot CoT lowered the English average by 2.1 points only in the task view (55.8 to 53.7); in the ability view it rose by 0.2, so the blanket statement is too strong; BigToM and Kim et al. not independently checked. Corrected claim: Chain-of-thought helps unevenly on ToM: zero-shot CoT is inconsistent on BigToM, lowered the ToMBench English task-view average by 2.1 points (55.8 to 53.7) while the ability-view average rose 0.2, attitude questions in OpenToM barely moved (+0.036 to +0.043 F1), while longer reasoning in large reasoning models hurts and removing multiple-choice options helps. Gap search: o3 HiToM 0.838 at lowest effort vs 0.693 at highest; capped thinking at 1,000-2,000 tokens beats uncapped on open models (note a 2,048-token output cap in that study); o1 effort did not help consistently in Kim et al.
- **A17.12-K13** (reworded: the sources support less). SymbolicToM (+38 to 92%), Li et al. (12.3 vs 28.3 rounds), T4D (50 to 71%) and BIP-ALM (75.3/76.7 vs GPT-4V 44.0) verified, but ThoughtTracing does not beat o1 on MMToM-QA (o1 about 76 vs GPT-4o+TT 60.0 and TT+CoT 69.0); it beats R1, o3-mini and o1 only on ParaphrasedToMi (76.0 vs o1 67.8-73.0) and R1 on MMToM-QA. Corrected claim: External belief-state structure helps weaker models: SymbolicToM (+38 points to 92% for GPT-3 Davinci on ToMi), explicit belief-state updates (GPT-4 teams 12.3 vs 28.3 rounds), Foresee-and-Reflect (GPT-4 50% to 71% on T4D, others +12-18), ThoughtTracing, Hypothetical Minds, BIP-ALM on MMToM-QA (75.3-76.7% vs GPT-4V 44.0%). Gains for strong models are smaller and untested outside the original benchmarks. ThoughtTracing (GPT-4o+TT 76.0 on ParaphrasedToMi) beats o1, o3-mini and R1 there and beats R1 and matches o3-mini-medium on MMToM-QA with fewer tokens, but o1 beats it on MMToM-QA (about 76 vs 60.0 for TT and 69.0 for TT+CoT); not tested against best-of-N at equal tokens.
- **A17.12-K25** (reworded: the sources support less). o3 HiToM 0.838 vs 0.693, 2,048-token output limit and capped-thinking results (Gong 2026) and o3-mini-high 99.5 false-belief vs 28.5 true-belief (Kim 2025) verified, but o1 low effort was best only on BigToM (99.2 vs 98.8) in the Kim table; on ParaphrasedToMi (67.8 vs 73.0) and FANToM (28.3 vs 37.9) high effort was better and MMToM-QA tied. Corrected claim: More reasoning does not reliably help ToM: o3 on HiToM 0.838 (lowest effort) vs 0.693 (highest); capping thinking at 1,000-2,000 tokens beats uncapped on open models (with a 2,048-token output limit in that study); o1 effort did not help consistently in Kim et al. (low effort best only on BigToM, high better on ToMi and FANToM); reasoning models lose on true-belief items (o3-mini-high 99.5 on false belief, 28.5 on true belief).
- **A17.12-K10** (now single-source: only one opened source, code check).
- **A17.12-K14** (now single-source: only one opened source, code check).
- **A17.12-K16** (now single-source: only one opened source, code check).
- **A17.12-K27** (now single-source: only one opened source, code check).
