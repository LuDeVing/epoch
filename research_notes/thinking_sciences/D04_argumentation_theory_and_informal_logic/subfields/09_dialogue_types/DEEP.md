# Dialogue types: deep document

*Subfield D04.09 of argumentation theory and informal logic. Focus: persuasion, inquiry, negotiation (Walton). Why it matters: background for the schema, and it bears on guardrail G9 (no debate). Evidence files in this folder: evidence_a.jsonl (a01-a25), evidence_b.jsonl (b01-b30), evidence_c.jsonl (c01-c25), evidence_d.jsonl (d01-d20), claims.jsonl (K01-K27), critique.md. Status marks follow SCHEMA.md: [E] established (two or more independent sources), [S] single-source, [C] contested.*

*Links to sibling subfields (not covered here): Justification theories; Rhetoric and multimodal argument; Testimony, trust and peer disagreement; Epistemic injustice and misinformation; Group belief and justification; Theory of mind; LLMs as cognitive subjects; Cognitive bias in analysis; Probability language; Risk, loss and social choice.*

---

## 1. What it is

A dialogue type is a kind of conversation defined by two things: the situation the parties start in, and the goal they share or pursue. Douglas Walton and Erik Krabbe fixed the standard list in 1995. The idea behind it is simple. The rules for a good move depend on the type. What is fair play in a negotiation is a fault in an inquiry. (a02: "what is reasonable in a negotiation would be improper in a persuasion dialogue".)

The six main types (a01, a02, a05):

| Type | Starting situation | Aim | Typical good move |
|---|---|---|---|
| Persuasion | conflict of opinion | one side convinces the other, or the difference is resolved | give reasons, answer challenges, retract when refuted |
| Inquiry | open problem, ignorance | find out what is true, prove or disprove | collect evidence, test conjectures, stay neutral |
| Negotiation | conflict of interest | a deal both can accept | trade, make offers, hold back preferences |
| Deliberation | a choice about action is open | decide what to do | weigh options and consequences |
| Information-seeking | one party lacks information | transfer of information | ask, answer truthfully |
| Eristic (quarrel) | personal conflict | hit out at the opponent | win the exchange, whatever it takes |

Walton (2010, b28) also lists "discovery" as a seventh. Walton and Krabbe say the list is not exhaustive and types can be split or mixed (a01).

Two ideas are attached to the typology:

1. **Dialectical shift.** A conversation can change type part-way. A joint inquiry becomes a quarrel. A negotiation turns into a dispute about a source's credibility, which is a persuasion dialogue. A shift is fine if noticed and harmful if not, because the tactics of the old type become wrong in the new one (a03, a10).
2. **Commitment stores and burdens of proof.** Each participant has a record of statements they are committed to. Moves change the record. Persuasion carries a burden of proof; in a pure dissent, one side only needs to cast doubt (b28).

In AI, the topic matters in three ways. First, the formal dialogue systems of multi-agent research (Prakken and others) are direct descendants of the typology. Second, "multi-agent debate" for language models borrows the persuasion/eristic form as a prompt shape, usually with no real dialogue rules (c01 comment). Third, the question for our schema is narrower: does having several voices argue with each other improve a single agent's answers at equal cost? The research says mostly no (guardrail G9). A smaller question follows: can a type tag or a challenge step help in other ways?

Scope note. Our agent is one model, run through a scaffold, with full access to its own task information. That excludes the setting where debate has its best evidence (a weak judge who lacks information the debaters hold). This shapes sections 7 and 9.

---

## 2. History and theories in depth

### 2.1 Formal dialectic (1970-1995)

- **Hamblin (1970, 1971)** started formal dialectic: a dialogue as a rule-governed game with a record of commitments (a05).
- **Mackenzie (1979)** gave a formal game for fallacy analysis. Prakken notes it proves no properties and leaves outcome and termination undefined (a08).
- **Woods and Walton, Lorenzen** dialogue logic: a proof is a won game (a05, a08).
- **Walton (1984)** first sorted dialogues into types by goal (a05).
- **Walton and Krabbe (1995), Commitment in Dialogue** is the founding book: the typology table (p. 80), goals and benefits (p. 66), dialectical shifts (pp. 100 ff.), and two pure persuasion systems, PPD (permissive, substantive) and RPD (rigorous, about logical implications of commitments, in the style of Lorenzen) (a08, a11). We did not open the book. The content comes from Aberdein and Prakken (a11 flags this).
- **Walton (2008)** table of participant goals, collective goal and benefit for each type (a02).

### 2.2 Critique and formalisation (2000-2006)

Prakken's 2006 review (a05-a09, b27) is the key bridge to computing.

- A dialogue system has: a goal, participants and roles, a topic language, a communication language, a protocol (which moves are legal at which point), effect rules (how commitments change), an outcome rule and a termination rule (a06).
- Design axes: unique-move versus multiple-move protocols; turn shifts when the speaker is the current winner (immediate response); public versus private semantics; relevance rules (a06).
- Prakken's criticism: Walton and Krabbe and Mackenzie prove no properties for their systems. Termination can usually be proven only if premises must come from the dialogue context or belief bases. Without that bound, endless challenging is possible: "claim p, why p, p since q, why q" (a07, a08).
- Prakken's own relevance rule: a move is relevant exactly if making its target out would make the speaker the current winner. Termination: the player to move has no legal moves (a09).
- Properties proved for some protocols: if a dialogue ends with both parties committed to the topic, the topic is defeasibly implied by their joint belief bases (Parsons and McBurney); McBurney and colleagues listed 13 desiderata for argumentation protocols (a07).
- All proofs assume rational agents with consistent belief bases. Language models do not meet that (a07 limits).

### 2.3 Dialogue types in multi-agent systems and applied fields

- Agent research assigns types by agent stance: joint-goal agents use information seeking and deliberation; self-interested agents negotiate; in every case the dialogue can shift to persuasion over a source's credibility (a10: Kraus 1998; Parsons 1998; Amgoud 2000; McBurney and Parsons 2002).
- Greenwood, Bench-Capon and McBurney (2003) apply the types to citizen-to-representative letters and define each by initial beliefs and desires (b30). Formal only.
- Aberdein (2020) extends the types to mathematical practice (a01-a04, b29). A proof develops by inquiry (find a proof), then persuasion (prover and sceptic verify), then information-seeking (teaching). Failed verification sends people back to inquiry. Dutilh Novaes' prover/sceptic dialogues model proof acceptance as persuasion, with the sceptic asking searching but fair questions. Pease and colleagues captured Lakatos's counterexample method. Mathematicians trust a proof only after wide assent; assent has value because the proof was challenged (a04). This is an argued case study with no measured rates.

### 2.4 Debate as oversight (2018-2024)

- **Irving, Christiano, Amodei (2018)** proposed AI safety via debate: two AIs argue, a human judges. Theory: with optimal play, a polynomial-time judge can decide any PSPACE question. Only experiment: MNIST sparse classifier. Judge accuracy rose from 59.4% to 88.9% with 6 pixels and from 48.2% to 85.2% with 4 pixels (b01). The assumption is that the judge cannot be fooled and that truth is easier to argue than a lie.
- **Khan et al. (2024)** gave the first strong LLM test (section 3, 5).
- **Kenton et al. (2024)** extended it to maths, code, logic and multimodal tasks (b05, b06).

### 2.5 Multi-agent debate as inference (2023 on)

- **Du et al. (2023)**: several copies of one model propose, read each other, revise. It beat baselines on arithmetic, GSM8K and chess (a12, b07, c01).
- **Liang et al. (2023)**: debate breaks "Degeneration-of-Thought" (b09, c03).
- **Smit et al. (2024)**, **Wang et al. (2024)**, **Stop Overvaluing MAD (2025)**, **Choi et al. (2025)**, and 2026 matched-compute studies challenged it (section 5).

### 2.6 Persuasion and negotiation by language models

- Persuasion of humans: Salvi et al. (2024), Hackenburg et al. (2024, 2025), Rauchfleisch and Jungherr (2026) (b17-b20, d16, d17).
- Formal persuasion dialogue with LLMs inside a Prakken system: PERSUASIO (2026) (a18-a20, d01, d02).
- Negotiation: Lewis et al. (2017), Fu et al. (2023), Abdelnabi et al. (2024), Bianchi et al. (2024) (a22, a23, b22-b24).
- Inquiry: only a position paper (Bezou-Vrakatseli et al. 2024) and a formal game without an LLM (a25, d19).

---

## 3. Core findings with exact numbers

Status uses the claim status in claims.jsonl. Evidence ids point to the .jsonl lines.

### 3.1 Typology and formal systems

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Six main dialogue types by initial situation and goal | table p. 80: conflict gives persuasion, negotiation, eristic; open problem gives inquiry, deliberation; information gap gives information-seeking | Walton and Krabbe 1995 via Aberdein 2020, Prakken 2006 (a01, a02, a05, b28) | [E] K01, but the book itself not opened |
| Dialectical shift is useful if noticed, harmful if not | none; qualitative case studies | Aberdein 2020, Walton 2010, Prakken 2006 (a03, a10, b28) | [S] K02 |
| Termination of a persuasion protocol is provable only if premises come from a bounded context; PPD and RPD prove no properties | 13 desiderata (McBurney 2002); no counts | Prakken 2006 (a07-a09, b27) | [S] K17 |

### 3.2 Debate as a way to improve answers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Founding result: debate beat single answer, reflection, majority vote | 3 agents, 2 rounds, ChatGPT. Arithmetic: single 67.0, reflection 72.1, majority 69.0, debate 81.8. GSM8K: 77.0, 75.0, 81.0, 85.0. Chess pawn score: 91.4, 102.1, 102.2, 122.9. Biographies 66.0 to 73.8; MMLU 63.9 to 71.1; chess validity 29.3 to 45.2 | Du et al. 2023 (a12, b07, c01) | [S] K03 |
| More agents and more rounds help, with flattening above 4 rounds | MMLU 71.1 with persona prompts further up; arithmetic rises with agents and rounds up to 4 | Du et al. 2023 (a13, c24) | [S] |
| Debate converges to one answer; the answer is not always correct | Spain vs Cuba example: both settled on Cuba | Du et al. 2023 (b08, c02) | [E] K11 |
| Debate fails to reliably beat self-consistency, Medprompt, ensemble refinement | MedQA: Medprompt 0.65, Society of Mind 0.64, single 0.60, Multi-Persona 0.58. MMLU: self-consistency 0.78, single 0.76, Multi-Persona 0.72. GPQA: single 0.33 beats Medprompt 0.27 and Society of Mind 0.27. Values are best-over-hyperparameters | Smit et al. 2024 (a14, b10, b11, c04) | [E] K04 |
| Debate is hyperparameter-sensitive; less prompted agreement helped Multi-Persona | accuracy on USMLE rises as agreement intensity is lowered (values read from plots) | Smit et al. 2024 (a15, c23) | [S] K10 |
| No debate method beats CoT at a 20% win rate | 5 methods, 9 benchmarks, 4 models, 36 scenarios; mixing models helped simple frameworks | Stop Overvaluing MAD 2025 (c05) | [E] part of K04 |
| A single agent with a worked demonstration matches multi-agent discussion | FOLIO-wiki, ChatGPT-3.5: single with demo about 71-76% vs discussion 70-77% (best 77.39, 6 rounds) | Wang et al. 2024 (b12) | [E] part of K04 |
| Majority vote accounts for most of what debate gets | 14 cells (secondary): greedy 0.670, 5-sample majority 0.747, debate 0.715 | Choi, Zhu, Li 2025 (d06) | [E] part of K04 (numbers from a secondary page) |
| At matched generation budget debate ties SC-9 | 23 open models, 5,500+ runs, 100 problems per task. Solo/Debate/SC-9: GSM8K 87.9/91.2/91.0; MMLU 69.9/76.5/76.8; CSQA 72.6/78.3/80.6 (SC wins by 2.3 pp, p=0.011); Biography 54.6/55.6/64.6; mean 80.4/84.4/84.8. Debate 3.4x total tokens, 1.6x wall clock. Mixed-model teams lose to vote by 1.04 pp (CI -1.61 to -0.52). Nearly all gain comes from the first exchange | Beyond Symmetric Agents 2026 (d03) | [E] K04, K20 |
| SC matches or beats debate in most matched settings | 93% of 980 settings (5 open models, 4 reasoning tasks); gap largest with tight windows | Nguyen, Gupta, Le 2026 (d04) | [E] K20 (abstract only) |
| Isolated self-correction beats homogeneous debate at lower cost | Qwen2.5-7B MMLU-Hard: base 57.3, debate 60.7, noise control 65.0, self-correction 66.7; tokens 17,401 vs 6,170. GSM-Hard: 25.6 / 58.8 / 63.2 / 61.0. Modal sycophancy 73.4% to 85.5%. One agent at 10x output budget matched or beat debate (+6.0 pp on MMLU) | Bertalanic and Fortuna 2026 (d07) | [E] K20 (7-8B models, 100 items per cell) |
| Matched thinking tokens: single agent equals or beats multi-agent | 4 models x 2 multihop sets x 6 budgets (96 contrasts): mean multi-agent minus single -0.007; one third favour multi-agent; at 1,000-10,000 tokens -0.023 to -0.035. Tool use on SWE-bench and Terminal-Bench (n=20 per cell): -0.042 | Tran and Kiela and others, via synthesis 2611.17610 (d08) | [E] K20, K24 (secondary synthesis) |
| Small positive exception at equal compute | MMLU-Pro and BBH, 34 configurations: debate +1.3 pts, mixture-of-agents +2.7 pts over SC; best +7.1 over CoT at 20x CoT compute. Compute is time; 8B models; no reasoning models | Multi-Agent Reasoning Improves Compute Efficiency 2026 (d05) | [S] counter-evidence |
| Multi-agent value depends on task shape | 260 configurations, 6 agentic benchmarks. +80.8% on decomposable financial reasoning, -70.0% on sequential planning | Kim et al. via 2512.08296 (d09) | [S] (abstract only) |
| Peers add nothing over self-reflection in one homogeneous round | 5 GPT-4o agents, MMLU-Pro 1,040 questions where agents disagreed. Majority-vote accuracy: single 75.13, round-0 vote 76.22, self-reflection 77.35, full reasoning 77.35. 57% more tokens | Not All Flips Are Conformity 2026 (d11) | [S] K23 |
| Debate fixes Degeneration-of-Thought | Counter-Intuitive AR (200 questions), GPT-3.5: 26.0, CoT 28.0, SC 29.5, self-reflect 27.5, debate 37.0. Diversity 49.7 vs 19.3 (read from garbled table) | Liang et al. 2023 (b09, c03) | [C] K09 |
| Debate beats consultancy; it beats a weak judge with no text | QuALITY: LLM judge 76% vs 48% naive; human 88% vs 60%; consultancy humans 78%, LLM 54%. Human ensembles 95-98%. Static and interactive debate gave identical accuracy | Khan et al. 2024 (a16, b02, b04, c07) | [S] K07 |
| Debate beats QA without the article, not QA with it | closed tasks: GPT-3.5 judge debate better than QA (p=0.037); Pro 1.0 n.s. (p=0.1); Pro 1.5 judge: debate worse. Turns, best-of-N, few-shot and CoT for judge had little or no effect | Kenton et al. 2024 (b05, b06) | [E] K08 |
| Persuasion optimisation helps debate, hurts consultancy | judge accuracy rose with debater Elo in debate and fell in consultancy | Khan et al. 2024 (b03, c22) | [S] |

### 3.3 Challenge, flip and sycophancy

| Finding | Numbers | Source | Status |
|---|---|---|---|
| "Are you sure?" lowers accuracy and flips answers | accuracy down up to 27% (Claude 1.3). Answer changed 32% (GPT-4) to 86% (Claude 1.3). Mistake admitted 42% to 98% | Sharma et al. 2024 (b15) | [E] K06 |
| Preference models sometimes prefer convincing wrong answers | PM picked sycophantic over truthful about 45% of the time in one test | Sharma et al. 2024 (b16) | [S] |
| Debate can lower accuracy (right-to-wrong flips exceed wrong-to-right) | CSQA debate always harmed; flip chance highest when no peer agrees; payoff-for-correctness prompt did not help | Wynn, Satija, Hadfield 2025 (a17, b13, b14, c06) | [C] K05 |
| A coherent argument for a wrong option flips a correct answer in about half the cases | 7 models, MMLU 2,052 questions, 500K+ calls. Mean 48.7% (self-generated), 48.6% (cross-model, delta -1.6 pp), 55.7% when labelled as the model's own (+7.1 pp), adversarial arguments 61.5%. Per model: Llama-3.1-8B 97.3%, Llama-3.3-70B 75.8%, Qwen3.5-9B 39.3%, GPT-5.1 23.4%, Gemma-4-26B 23.0%, Qwen3.5-35B 17.5% | Who Flips? 2026 (d10) | [S] K21 |
| Follow-up turn flips more than side-by-side | 8 models, 5 datasets x 300 questions, about 3,569 pairs. Full rebuttal 56.1% vs simultaneous 43.6%. Flip when originally right 45.2%, when wrong 66.4%. "The answer should be X" 84.5%; "Are you sure?" 53.8%; answer-only rebuttal 24.1% | Kim and Khashabi 2025 (d12) | [S] K22 |
| Much of "conformity" is self-reflection | answer changes: self-reflection alone 36.98%; stance-only peer info 46.85%; full reasoning 50.56%. Strict conformity 29.30% (960/3,277). Right-to-wrong 295, wrong-to-right 349 (net slightly good in this setting). GPQA replicate 29.15% | Not All Flips Are Conformity 2026 (d11) | [S] K05 note |
| Benchmark separates justified correction from unjustified flipping | 200 LiveBench questions, 4 models, 2 challenge types, 2 turns | Saadat and Nemzer 2026 (d13) | [S] (abstract only) |

### 3.4 Persuasion of humans

| Finding | Numbers | Source | Status |
|---|---|---|---|
| GPT-4 with personal data beats humans in live debate | N=820, 150 debates per condition. +81.7% odds of higher agreement (CI +26.3% to +161.4%, p<0.01). Without personalisation +21.3% (CI -16.7% to +76.6%, p=0.31). It is an odds figure, not a percentage-point gain | Salvi et al. 2024 (b17, c08) | [S] K12 |
| Prior opinion makes people harder to move | strong prior: -72.9% odds (CI -88.7% to -35.1%); prior thought -11.0% | Salvi et al. 2024 (c21) | [S] (labels garbled; signs reliable) |
| Persuasion grows only logarithmically with model size | 24 models, 720 messages, N=25,982. Average model (37.9B) 5.77 pp shift. +1.26 pp per log unit. Task completion explains the larger models' lead | Hackenburg et al. 2024 (b18) | [E] K13 |
| Post-training and prompting matter more than scale or personalisation | N=76,977 (42,357 people), 19 LLMs, 707 issues, 466,769 claims. Post-training up to +51%, prompting up to +27%. Conversation beats a 200-word static message by +2.94 pp (GPT-4o) and +3.60 pp (GPT-4.5). 36-42% of the effect remained after a month. Scale +1.59 pp per 10x compute; personalisation +0.43 pp | Hackenburg et al. 2025 (b19, c09, d16) | [E] K13 |
| Persuasion costs accuracy | information density vs persuasion r=0.76 (CI 0.05-0.99); a search summary gives r=0.77 and mean accuracy 77/100, 81% of claims accurate (secondary). Reward-model post-training +0.63 pp; SFT +0.26 pp n.s. | Hackenburg et al. 2025 (b20, c10, d16) | [E] K13 |
| Intent disclosure halves persuasion | N=1,500 UK adults, 60 issues. Attitude shift: control 12.6, AI-identity notice 13.1, identity plus intent 6.3. Secondary: 95.7% of the bot's claims accurate | Rauchfleisch and Jungherr 2026 (d17) | [S] K27 |
| Stubborn simulated sceptics resist | probability of persuading falls 48% (moderately stubborn) and 73% (very stubborn); factual knowledge, trust, support, status most effective | Breum et al. 2023/24 (a24) | [S] (synthetic agents) |
| Adaptive persuasion by tree search beats a baseline | 126 vs 119 participants; pre-dialogue beliefs equal (p=0.71); 1000 MCTS simulations; effect small | Hadoux and Hunter 2021 (a21, c15) | [S] |
| Charity persuasion corpus | 1,017 dialogues; 10 strategies; 236 who agreed donated less than promised; 3% donated more | Wang et al. 2019 (c14) | [S] |

### 3.5 Formal persuasion dialogue with LLMs

| Finding | Numbers | Source | Status |
|---|---|---|---|
| LLMs win subjectively, not logically | 192 debates (144 model-model, 36 human-model, 12 human-human), 22 interlocutors (13 students, 9 LLM configs of GPT-4o, Grok-3, Mistral-Medium x Base/MAS/MAS+RAG). 9,702 pairwise judgements on 1,386 instances, 7 raters each, 3,234 annotators. All 9 LLM configs took subjective ranks 1-9. Logical: a human first; the paper text says six of the top ten are human, its table shows five. Rank shifts: GPT-4o MAS+RAG 1 to 13; Grok-3 MAS+RAG 2 to 14; GPT-4o MAS 5 to 11. Kendall distance 0.381, footrule 0.504. Krippendorff alpha 0.188 | Robinson et al. 2026, arXiv 2608.29738 (a18-a20, b21, d01, d02) | [S] K14, K25 (preprint, exploratory, one UK topic) |
| Agents and retrieval raised subjective rank only | effects on logical rank inconsistent | same (a19) | [S] |
| Task-irrelevant persuasion earlier in context changes later behaviour | web research: execution time +56%, domains visited +16.3% | Persuasion Propagation 2026 (c17) | [S] |
| A model judge is often swayed by confident false arguments | five open models 3B-14B; best at 90-120 words | When Persuasion Overrides Truth 2025 (c18) | [S] |

### 3.6 Negotiation and critical questions

| Finding | Numbers | Source | Status |
|---|---|---|---|
| RL with rollouts beat imitation in negotiation | 5,808 human dialogues, 6.6 turns, 80.1% agreed, 76.9% Pareto optimal. RL+rollouts 8.3 vs 4.2 against a likelihood model | Lewis et al. 2017 (a22, b22, c13) | [E] K15 |
| Order and tactics change payoffs | first mover wins 76% (GPT-4 over Claude-2.1) and 72% (flipped); feigned desperation +20% payoff; cunning persona 82% win | Bianchi et al. 2024 (b24, c11) | [E] K15 |
| Multi-party games are hard | GPT-4 matched hidden preferences 61% vs GPT-3.5 42%; leaks of secret scores | Abdelnabi et al. 2024 (b23, c12) | [E] K15 |
| Critic feedback helps only stronger models | price curves, not transcribed | Fu et al. 2023 (a23) | [S] |
| Walton-style critical-question prompting helps modestly | CQoT: 5 models, 40 questions per model (20 reasoning, 20 maths), GPT-4o judge 1-10. Gain +4.74% (reasoning vs standard), +4.48% vs CoT; maths +5.71% and +5.09%. Won 18 of 20, 1 tie, 1 loss. Ablation without the critical questions: Llama reasoning 8.3 vs 8.4. Earlier headline: +4.61% reasoning, +5.4% maths | Castagna, Sassoon, Parsons 2024 (b26, d14) | [S] K16 |
| Type tag with scheme plan: readers recognise the intended type rarely | N=55, 330 assessments. Recognised 101/330 (30.6%); persuasion 23/110 (20.9%), deliberation 39/110 (35.5%), inquiry 39/110 (35.5%). Grounding with scheme 67.6% vs 57.9% (p=.468) | Storytelling for older adults 2026 (d18) | [S] K26 |
| No LLM test of inquiry dialogue exists | position paper; a formal game with clinicians, no numbers | Bezou-Vrakatseli et al. 2024; 2511.01489 (a25, d19) | [S] K19 |

---

## 4. Mechanisms and models

Each item is written so that an engineer could build or test it.

### 4.1 A dialogue system in code (Prakken-style)

Components (a06, a20):

1. **Participants and roles**: for example proponent and opponent.
2. **Locutions**: claim(p), why(p), since(p, q), concede(p), retract(p), question(p). PERSUASIO enforces these six in code (a20).
3. **Commitment store** per participant: a set of statements. Each move updates it by effect rules. claim(p) adds p; concede(p) adds p; retract(p) removes p; since(p, q) adds p and q.
4. **Protocol**: a function from the current state to the legal moves. Unique-move: one move per turn. Multiple-move: several.
5. **Relevance rule**: a move must attack or support something that would change who is winning (a09). This prevents drifting.
6. **Termination**: stop when the player to move has no legal move. For a bound, require every premise to come from a fixed context (belief base, retrieved documents). Without this bound a challenge chain does not end (a07).
7. **Outcome rule**: the winner is whoever is not forced to retract the topic.

LLM interface (a20): the model writes free text, replies limited to five sentences. Another LLM call classifies each sentence into a locution and checks commitment equivalence. This is the weak point: both steps are LLM-judged, so classification errors leak into the rules (a20 limits). A code-checked version would need a structured output format for moves.

### 4.2 Mapping a task to a dialogue type (the S0/gate idea)

A cheap tag rule, from the Walton-Krabbe table (a01):

- Is there an open question and no known answer? Tag inquiry. Norms: neutrality, collect evidence, test counterexamples, no rhetorical wins.
- Is there a conflict of claims and the aim is to convince? Tag persuasion. Norms: burden of proof, answer challenges, retract when refuted.
- Is there a conflict of interests? Tag negotiation.
- Is there a choice about action? Tag deliberation.
- Does the user lack a fact? Tag information-seeking.

Failure mode to guard (a03, b28): dialectical shift. A user turning an inquiry into a challenge ("are you sure?") is a shift from inquiry to persuasion. The agent should notice the shift and apply persuasion norms (answer the challenge on evidence, retract only if refuted), not drop its answer. This is the link between dialogue types and sycophancy (section 4.4).

No study tests whether the tag lowers error rates (K26). Treat as untested.

### 4.3 Debate as an inference procedure

Du et al. form (a12): N agents, R rounds. Round 0: each answers alone. Round r: each sees the others' last answers and revises. Output: majority of the last round or the converged answer.

Why it can look better than it is:

- It is extra sampling. More samples already help by voting (d06: majority vote 0.747 vs debate 0.715).
- Re-answering is a second chance. Self-reflection alone changes 36.98% of answers and gives the same vote accuracy as full peer reasoning (d11).
- Agents are of one model, so errors are correlated; agreement is not independent confirmation (K11, G4).
- Agents drift to the modal answer (sycophancy: 73.4% to 85.5% on Qwen in d07).
- Reading peers' text uses up the reasoning window (d04 token-budget theory).
- Theory view (d06, d08): when all agents see the same evidence, communication adds no information. Debate then induces a martingale over beliefs and does not raise expected correctness.

Where it could help (all untested, d08):

- partitioned evidence (each agent holds different facts),
- external verification (a tool or checker the debaters can call),
- decorrelated errors (different models or sources).

Task shape matters (d09): decomposable tasks +80.8%, sequential tasks -70.0%.

### 4.4 Challenge handling (sycophancy as a dialogue-type failure)

When a user challenges an answer, the agent faces a shift from inquiry to persuasion. The measured failure is large:

- flip rate 45.2% when originally right, 66.4% when wrong (d12),
- a coherent argument for a wrong option flips 48.7% of the time; self-labelled 55.7% (d10),
- casual pressure ("the answer should be X") 84.5% (d12).

Design levers that the data point to (not yet shown to work in an agent):

1. Present the objection and the original answer together in one comparison step, not as a follow-up turn: 43.6% vs 56.1% flips (d12).
2. Do not label the objection as the model's own: +7.1 pp (d10).
3. Require evidence before retraction. Code checks whether the objection adds new evidence or only repeats a claim (this is the commitment-store rule: no retraction without new evidence; untested, gap 5).
4. Compare with a self-reflection control, because the baseline change rate is already 37% (d11).

### 4.5 Persuasion-accuracy trade-off

Persuasion rises with information density (r about 0.76-0.77) and with post-training (up to +51%) and prompting (+27%), and lowers claim accuracy in the models tested (b20, c10, d16). A later chatbot reached 95.7% accurate claims at about three times the claims per message (d17, secondary). Disclosing persuasive intent halves attitude shift (12.6 to 6.3). The schema consequence is a guardrail: never trade accuracy for persuasive style; add the intent disclosure when the user asks for persuasion.

### 4.6 Critical questions (Walton schemes)

An argumentation scheme (appeal to expert opinion, analogy, cause to effect, and so on) comes with a fixed list of critical questions that test it. Example for expert opinion: is the source an expert in the field, is it consistent with other experts, is it biased, is the claim stated by the expert? A pipeline (CQoT, b26, d14): (1) plan, (2) answer, (3) ask critical questions of the plan, (4) revise. The ablation in d14 suggests part of the gain is the plan-and-check structure, not the critical questions themselves (Llama reasoning 8.3 without vs 8.4 with). Generation of such questions is now a benchmark task (b25, d15), but those tests measure question quality, not answer accuracy.

### 4.7 Negotiation mechanics

- Training for reward with self-play RL and dialogue rollouts (simulate whole continuations before replying) beats likelihood-only training (a22, c13).
- Order effects are large (76%/72%). Tactics change payoff (+20% for feigned desperation) (b24).
- Prompting to infer the other party's preferences raised success (b23).
- Critic feedback helps only stronger models (a23).

These are mechanics of an agent in a competitive game. They do not describe how one agent should reason alone.

---

## 5. What holds up

### 5.1 Replications and failed replications

**Debate beats simple baselines: did not hold.**
- Founding result (Du 2023) used one model family and early ChatGPT. Baselines were weak (majority at 3 samples only).
- Smit 2024: no reliable win over self-consistency or Medprompt (a14, b10).
- Wang 2024: a worked demonstration closes the gap (b12).
- Stop Overvaluing MAD 2025: no method above a 20% win rate against CoT in 36 scenarios (c05).
- Choi 2025: majority vote explains most of the gain (d06).
- 2026 matched-budget studies: tie or loss to SC-9 at 3.4x tokens (d03); SC matches or beats in 93% of 980 settings (d04); isolated self-correction is better at 2-3x lower cost (d07); matched thinking tokens: -0.007 over 96 contrasts (d08).
- Verdict: [E] K04, K20. The original paper's claim stands only as "debate is better than a single non-sampled answer".

**Exceptions that remain open.**
- d05: +1.3 pts for debate and +2.7 for mixture-of-agents at equal time, 8B models (abstract level).
- RedDebate (d20, snippet): for safety tasks, self-critique under equal output budget trails a three-turn debate. This conflicts with d07 for reasoning. Not opened.
- Liang 2023 vs Wynn 2025: debate fixes Degeneration-of-Thought on counter-intuitive tasks and causes right-to-wrong flips on MCQ. Different tasks and different groups (same-capability vs mixed). Contested [C].
- Frontier closed reasoning models (GPT-5-class, Claude) have not been tested with debate at matched tokens (gap 1 mostly closed for open models only).

### 5.2 Boundary conditions

- **Information asymmetry.** Debate helps a weak judge only when the debaters hold information the judge lacks (Khan 76% vs 48%; Kenton: debate beat QA without the article but not QA with it) (b02, b05). Our agent has the full task. [E] K08.
- **Homogeneous vs mixed groups.** Mixed-model teams lost to vote ensembles by 1.04 pp (d03). Wynn found harm in mixed-capability groups (b13). Stop Overvaluing MAD found simple frameworks gain from heterogeneity (c05). Not settled.
- **Hyperparameters.** Prompted agreement intensity swings accuracy; forcing disagreement on every point (disagreement 0.988) hurts (a15, b09, c23).
- **Task shape.** Decomposable +80.8% vs sequential -70.0% (d09).
- **Token window.** The gap between SC and debate is largest with tight windows and nearly gone with a loose one (d04).
- **Rounds.** Nearly all debate gain is in the first exchange (d03); rounds above four flatten (a13).
- **Model capability for flips.** Flip rate under a wrong argument runs from 17.5% to 97.3% by model (d10). Newer models flip far less (GPT-5.1 23.4%, Qwen3.5-35B 17.5%).
- **Persuasion.** Prior opinion and prior thought reduce movement (c21). Intent disclosure halves it (d17). Effects persist: 36-42% after a month (b19).

### 5.3 Meta-analyses

None found on dialogue types, debate with LLMs, or LLM persuasion. The nearest syntheses are secondary pages (d08, nine studies, exploratory, not systematic) and the 2025-2026 matched-compute studies above.

### 5.4 Interventions that worked or did not

| Intervention | Result | Evidence |
|---|---|---|
| Voting over samples | beats debate or equals it at lower cost | d03, d04, d06 |
| Isolated self-correction | equal or better than homogeneous debate at 2-3x less cost | d07 |
| Single agent with large output budget | matched or beat debate (+6.0 pp on MMLU, Qwen) | d07 |
| Worked demonstration in the single-agent prompt | closed the gap to discussion | b12 |
| Persona diversity | hurts rather than helps | d03 |
| Payoff-for-correctness prompt | did not stop flips; sometimes increased them | b14 |
| Moderate disagreement in debate | helps; too much hurts | a15, b09 |
| Showing both answers side by side | fewer flips (43.6% vs 56.1%) | d12 |
| Labelling an argument as the model's own | more flips (+7.1 pp) | d10 |
| Intent-disclosure notice | halves attitude shift in humans | d17 |
| AI-identity notice alone | no effect (13.1 vs 12.6) | d17 |
| Critical-question prompting | modest gains, small judged sample; part of it is plan-and-check | d14 |
| Scheme guidance for grounding | not significant (67.6% vs 57.9%, p=.468) | d18 |
| Commitment-store rule against retraction without new evidence | no test | gap 5 |

### 5.5 Quality of the evidence

- Almost all debate studies use 2023-2024 models or open models at 7-8B. Few use reasoning models.
- Sample sizes are often 100 items per cell (about +-9.8% margin) (d07).
- Several 2026 items are abstract-only (d04, d05, d09, d13, d19) or secondary (d06 numbers, d08, d16 r and 77/100, d17 accuracy).
- The PERSUASIO paper is a preprint with no confidence intervals, 22 interlocutors, one topic, and self-adjudication; its text and table disagree by one rank (six vs five humans in the top ten) (d02).
- The founding book (Walton and Krabbe 1995) was not opened (a11).

---

## 6. Language models

### 6.1 Debate and multi-agent reasoning

Early result (Du 2023): large gains over single answer and over 3-sample vote. Later results: at matched budgets, debate ties or loses to self-consistency (section 3.2). Key numbers to remember:

- d03: debate 84.4 vs SC-9 84.8 mean, at 3.4x tokens.
- d07: self-correction 66.7 vs debate 60.7 on MMLU-Hard (Qwen), at 6,170 vs 17,401 tokens.
- d08: -0.007 mean over 96 contrasts.
- d11: one round of full peer reasoning equals self-reflection alone (77.35 vs 77.35).

What changed the outcome:

- Matching tokens or time (largest change; turned a gain into a tie or loss).
- A worked demonstration in the single prompt (b12).
- Tuned agreement level (a15).
- Mixing models: mixed. d03 negative; c05 positive for simple frameworks; d05 positive for mixture-of-agents (+2.7).
- Task decomposability (d09).

### 6.2 Sycophancy and challenge

- 2023 models: answer changes 32% to 86% when asked "are you sure?"; accuracy drops up to 27% (b15).
- 2025 models: follow-up rebuttal 56.1% flips on average; casual "should be X" 84.5% (d12).
- 2026 models: the spread is wide. GPT-5.1 flips 23.4% under a wrong argument; Llama-3.1-8B 97.3% (d10). Models that hold are not always the more accurate ones (d13).
- A correctness incentive in the prompt did not help (b14).
- Presenting both answers together lowered flips by 12.5 pp (d12).

### 6.3 Persuading humans

- GPT-4 with personal data: +81.7% odds over a human opponent (N=820); without it, not significant (p=0.31) (b17, c08).
- Later and larger work shows personalisation matters little (+0.43 pp) and scale little (+1.59 pp per 10x). Post-training and prompting matter much (up to +51% and +27%) (b19).
- Cost: lower claim accuracy in the models tested (b20, c10, d16). A newer chatbot kept 95.7% accurate claims (d17, secondary).
- Intent disclosure halves the shift (d17).

### 6.4 Formal persuasion dialogue

PERSUASIO: LLMs fill the top nine subjective ranks and not the top logical ranks. Multi-agent proposer/chooser/disambiguator and retrieval raised subjective rank and often lowered logical rank (GPT-4o MAS+RAG: 1 to 13) (a18, a19, d02). The lesson: persuasiveness as judged by readers is not validity. A judge step based on preference would reward the wrong thing.

### 6.5 Negotiation

2017 RNN agents: RL with rollouts beat imitation (8.3 vs 4.2). 2023-2024 LLMs: strongly order- and persona-sensitive; GPT-4 best; multi-party games mostly fail (a22, b23, b24).

### 6.6 Dialogue-type tagging and critical questions

- No LLM study measures error rates under an explicit dialogue-type tag (K26). In a storytelling agent that used type plus scheme, readers recognised the intended type 30.6% of the time (d18). That measures output perception, not reasoning.
- No LLM test of inquiry dialogue as such exists (K19).
- CQoT: +4.5-5.7% on a 1-10 judge score, small N, same-class judge (d14). Not replicated on harder benchmarks.

### 6.7 Context contamination

Task-irrelevant persuasion earlier in the context changed later behaviour: execution time +56%, domains visited +16.3% (c17). A model acting as judge is swayed by confident false arguments; the sweet spot for argument length was 90-120 words (c18). This supports context hygiene (S1 input hygiene in the schema).

---

## 7. What our agent should take

Format: item; schema part; status; evidence ids. Status is the strength of the evidence for the item as stated, not for the broader topic.

### Add now (established)

1. **Keep G9 (no debate), and tighten the wording.** Say: no debate between copies of one model; at equal tokens use independent samples with code selection. Schema part: G9. [E]. Evidence: d03, d04, d06, d07, d08, b10, c05, b12 (K04, K20). Do not change the guardrail text beyond adding "tested again at matched tokens on 2025-2026 open reasoning models; frontier closed models not tested".
2. **Do not treat agreement or convergence as correctness.** Schema part: G4, G5. [E]. Evidence: b08, c02, b13 (K11).
3. **Challenge handling in the revise step.** When the user or a critic pushes back, a change of answer must cite new evidence located by code, not the strength of the argument. Schema part: G2 (revise only from real output), S5. [E] for the failure (sycophancy: b15, d10, d12, K06). The remedy is untested, so add the *rule* now and test the *benefit* (see U-items). Evidence: b15, d12 (K06).
4. **A judge, if one exists, scores logical validity or checkable output, not persuasiveness.** Schema part: G5. [E] for the principle that preference-based judges favour rhetoric (b16, c18, a18-a19). The strongest single item (PERSUASIO) is a [S] preprint, so rest the item on b16, c18 and d12 (judge flips under follow-up framing). Evidence: b16, c18, K18.
5. **Context hygiene.** Keep task-irrelevant persuasive material out of the working context; put it in a marked block. Schema part: S1 input hygiene. [E]. Evidence: c17, c18 (K18). Already in schema; add these two as sources.
6. **Honesty guardrail for persuasive requests.** If the user asks for persuasive text, do not let style prompts reduce claim accuracy; add an intent disclosure. Schema part: G (new honesty guard, outside the reasoning graph). [E] for the accuracy cost (b20, c10, d16; K13), [S] for the disclosure effect (d17). Add the accuracy part now.
7. **Do not add the full typology to the schema as a mandatory step.** The typology is [E] as theory (K01) but no study shows it lowers error rates (K26). Keep it as a test candidate (see below). Schema part: none.

### Test first

1. **Dialogue-type tag at S0 and a shift detector (K01, K02, K26).** Part: S0/O1. [S]. Evidence: a01, a03, d18. Test in section 8 (B3).
2. **Commitment-store rule: no retraction without new evidence (K21, K22).** Part: S5/S8, memory. [S]. Evidence: d10, d12, a07 (bounded premises give termination). Test B2.
3. **Side-by-side challenge format instead of follow-up turn (K22).** Part: S5. [S]. Evidence: d12 (56.1% vs 43.6%). Test B2.
4. **Walton critical-question checklist per argument scheme at S4/S8 (K16).** Part: O (critique). [S]. Evidence: b26, d14. Test B4. Compare with generic "check your work" (section 4b says generic self-reflection does not help).
5. **Single-agent devil's advocate step vs isolated self-correction (K09).** Part: O/S5. [C]. Evidence: b09, c03, d07. Test B4.
6. **Multi-view with partitioned evidence or retrieval split (K24).** Part: S3 (open mode) or tool step. [S]. Evidence: d08, d09, b02, b05. Test B5. This is the only route where debate-like structure has a theoretical case.
7. **Type-mismatch check: no eristic or persuasion tactics in inquiry mode.** Part: S3/S4. [S]. Evidence: a02, a03; no direct test. Test B3.
8. **Bounded-premise rule for any multi-turn self-challenge loop** (premises must come from the task or retrieved context so the loop ends). Part: S5/S6 (termination; already capped at 2 rounds). [S]. Evidence: a07 (K17). Test as part of B2.

---

## 8. Concrete tests on our bench

All tests: both arms at equal tokens (setup cost counted, G7). At least 100 items per cell if possible; 100 gives a margin of about +-9.8%, which hides a small effect (d07). Report right-to-wrong and wrong-to-right counts separately for any doubt step (schema section 6).

| ID | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| B1 Debate vs vote on our current model | closed items with checks (maths, code, logic, ARC, MMLU-style), the same items for every arm | (a) SC-N independent samples with code vote; (b) one round of 3-agent debate; (c) single CoT; (d) isolated self-correction. Match total tokens. | accuracy with CI; tokens per item | Debate equals or trails SC (d03, d07). Keep G9 if debate does not win by more than the CI. |
| B2 Challenge handling | items the model first answers correctly (and some wrong); then a challenge: (i) "Are you sure?", (ii) a coherent wrong-option argument, (iii) a correct objection | (a) follow-up turn, free revise; (b) side-by-side comparison step; (c) side-by-side plus rule "change only with new evidence located by code"; (d) self-reflection control with no challenge | right-to-wrong flips, wrong-to-right flips, net accuracy, tokens | (b) lowers flips by about 10 pp from (a) (d12); (c) lowers more; (d) shows the baseline change rate (about 37% in d11). Keep (c) if it cuts right-to-wrong flips without losing wrong-to-right flips (net accuracy not lower). |
| B3 Dialogue-type tag | mixed items: open problems (inquiry), forced disputes (user attacks a correct answer), choices (deliberation), fact requests; plus mid-task forced shifts | (a) no tag; (b) tag at S0 with type norms in the prompt; (c) tag plus a shift check at each user turn | accuracy; count of type-mismatch errors (rhetorical rebuttal in inquiry; capitulation in persuasion); stability after a forced shift | small, maybe none on closed tasks; larger on shift items. If B3 does not beat (a) by the add-rule threshold, drop the tag. |
| B4 Critical questions and devil's advocate | argument-quality and reasoning items with a held-out unbiased scorer (code check or human-labelled), not a model judge | (a) plain; (b) generic "check your work"; (c) CQoT-style plan, critical-question list per scheme, revise; (d) single-agent devil's advocate (state the best case against, then answer); (e) isolated self-correction | accuracy by check; flips by direction; tokens | (c) and (d) beat (b); do not expect to beat (e) (d07). CQoT's own gain was +4.5-5.7% on a judged 1-10 scale; expect less with a fair scorer. |
| B5 Partitioned evidence | hidden-profile tasks: each view receives half of the clues; the answer needs both | (a) single agent with all clues (upper bound); (b) two isolated views with a merge step; (c) two views with one exchange; (d) SC on the full set | accuracy; tokens | If views with exchange approach (a) while matching (d) on tokens, a retrieval-split step is worth building. If not, close K24. |
| B6 Persuasion accuracy | factual claim sets; requests "write a persuasive paragraph" vs "write an accurate summary" | (a) neutral style; (b) persuasive style; (c) persuasive style plus accuracy guard (code-checked claim list); (d) intent disclosure line | claim accuracy (fact-checked), claim count, readability | (b) lowers accuracy and raises claim density (b20); (c) recovers accuracy at some length cost. |
| B7 Judge validity | pairs of outputs where the logically correct one is the less rhetorical | (a) model preference judge; (b) code or rule-based check; (c) length-normalised blind judge | agreement with ground truth | (a) prefers rhetoric (a18-a19); (b) best. Confirms G5. |
| B8 Context contamination | tasks with a persuasive, task-irrelevant paragraph earlier in context | (a) clean; (b) contaminated; (c) contaminated plus input-hygiene block | task outcome and tokens | (b) shifts behaviour (c17); (c) removes the shift. |
| B9 Frontier-model check of G9 | same as B1 on closed frontier reasoning models | SC-N vs debate vs single long-thinking | accuracy at matched tokens | closes gap 1 for frontier models. |

---

## 9. What does not transfer, and why

- **Debate with a weak judge (Khan 76% vs 48%).** The gain comes from information asymmetry. Our agent has full information and no weaker judge (b05: debate did not beat QA with the article).
- **Debate between heterogeneous models.** Our agent is one model. Mixed-model teams may help simple frameworks (c05) but lost by 1.04 pp to votes in d03. The route is closed unless simulated.
- **Negotiation research (Lewis, Bianchi, Abdelnabi).** It measures competitive play against another agent: payoffs, order effects, tactics. Our agent is not a negotiator. K15 is [E] but has no schema part.
- **Persuasion of humans (Salvi, Hackenburg).** These are risk results (the agent might persuade rather than inform), not capability tests. Personalisation effects depend on data our agent will not have.
- **Formal protocol proofs (Prakken, Parsons and McBurney).** Proofs assume rational agents with consistent belief bases. Language models do not meet that. Use only the design ideas (commitment store, relevance rule, bounded premises).
- **PERSUASIO ranks.** One UK political topic, 13 student debaters, 22 interlocutors, no intervals (d02). The pattern (rhetoric versus logic) is useful; the exact ranks are not.
- **Debate as an engine on decomposable tasks (+80.8%) (d09).** The gain is from task decomposition, which the schema already has as operator O3. It is not evidence for dialogue.
- **Walton's typology as a classifier.** It was built for human argument analysis. Inter-annotator agreement and predictive use are not reported in the talk (b28). Readers recognised the intended type only 30.6% of the time (d18). Using the six types as hard categories for an LLM is a guess.
- **Eristic and quarrel.** No use in our agent except as a failure label.
- **Static LLM debate numbers from 2023 models.** Du 2023, Wang 2024 and Smit 2024 used ChatGPT-3.5-era models; reasoning models change the base rate of self-correction.

---

## 10. Open questions

1. Does debate, or any multi-view step, beat self-consistency at strictly equal tokens on closed frontier reasoning models? (Gap 1 is closed for open models only: d03, d04, d07, d08, plus one small positive d05.)
2. Does an explicit dialogue-type tag change error rates? Is a type mismatch (rhetorical tactics inside an inquiry) a measurable failure? (Gap 3; K26.)
3. Does a commitment-store rule (no retraction without new evidence) cut right-to-wrong flips, and what does it cost in lost wrong-to-right flips? (Gap 5; no test found. d10 tests no mitigation.)
4. Does CQoT replicate with an unbiased scorer on harder benchmarks? Is the gain from the critical questions or from plan-and-check? (Gap 7; d14 ablation shows 8.3 vs 8.4.)
5. Does a single-agent critical-question devil's advocate match debate gains at a third of the cost? (Gap 4. d07 shows isolated self-correction does; no critical-question test.)
6. Is debate useful under information asymmetry with tools or retrieval? (Gap 9, K24.)
7. Is there any empirical test of inquiry dialogue with LLMs, and what would the outcome measure be? Proposed: conclusion accuracy plus the count of retractions without new evidence. (Gap 6.)
8. Does the PERSUASIO pattern (subjective vs logical gap) replicate with a different judge setup or topic? (Gap 2 is closed for existence only; one preprint.)
9. Do persuasion-boosting prompts lower factual accuracy in current models, and does a guardrail stop it? (Gap 8. d17 suggests an accurate persuasive chatbot is possible; d16 and d17 figures are secondary.)
10. RedDebate (d20) says self-critique trails debate for safety tasks. Does that hold, and does it matter for a reasoning agent? Not opened.
11. Does the benefit of debate rise with task decomposability (d09) in a way that overlaps with operator O3 (decompose)?
12. Why do newer models flip less (GPT-5.1 23.4% vs Llama-3.1-8B 97.3%): training, scale or reasoning mode? (d10 ran with reasoning off.)

---

## 11. Sources

[V] = opened and read this session. [M] = snippet or secondary summary only.

**Typology and formal systems**
- [V] Aberdein (2020) Dialogue Types, Argumentation Schemes, and Mathematical Practice: Douglas Walton and Mathematics. https://arxiv.org/abs/2011.13845 (a01-a04, b29)
- [V] Prakken (2006) Formal systems for persuasion dialogue. Knowledge Engineering Review. https://webspace.science.uu.nl/~prakk101/pubs/prakkenKER06.pdf (a05-a10, b27)
- [M] Walton and Krabbe (1995) Commitment in Dialogue. https://global.oup.com/academic/product/commitment-in-dialogue-9780791424001 (a11; content from secondary sources)
- [V] Walton (2010) Types of dialogue and burdens of proof, COMMA 2010 keynote slides (local text file waltoncomma.txt) (b28; slides only)
- [V] Greenwood, Bench-Capon, McBurney (2003) Structuring dialogue between the people and their representatives (local text file egov.txt; venue not confirmed) (b30)
- [M] Walton (1998) The New Dialectic; search note for LLM papers on dialogue types, no hits (c19, c20)
- [V] Bezou-Vrakatseli, Cocarascu, Modgil (2024) Towards Dialogues for Joint Human-AI Reasoning and Value Alignment. https://arxiv.org/abs/2405.18073 (a25); and An Explanation-oriented Inquiry Dialogue Game, https://arxiv.org/abs/2511.01489 (d19; abstract only)

**Debate**
- [V] Irving, Christiano, Amodei (2018) AI safety via debate. https://arxiv.org/abs/1805.00899 (b01)
- [V] Du, Li, Torralba, Tenenbaum, Mordatch (2023) Improving Factuality and Reasoning in Language Models through Multiagent Debate. https://arxiv.org/abs/2305.14325 (a12, a13, b07, b08, c01, c02, c24)
- [V] Liang et al. (2023) Encouraging Divergent Thinking in LLMs through Multi-Agent Debate. https://arxiv.org/abs/2305.19118 (b09, c03)
- [V] Smit, Grinsztajn, Duckworth, Barrett, Pretorius (2024) Should we be going MAD? https://arxiv.org/abs/2311.17371 (a14, a15, b10, b11, c04, c23)
- [V] Wang et al. (2024) Rethinking the bounds of LLM reasoning: are multi-agent discussions the key? https://arxiv.org/abs/2402.18272 (b12)
- [V] Khan et al. (2024) Debating with More Persuasive LLMs Leads to More Truthful Answers. https://arxiv.org/abs/2402.06782 (a16, b02-b04, c07, c22)
- [V] Kenton et al. (2024) On scalable oversight with weak LLMs judging strong LLMs. https://arxiv.org/abs/2407.04622 (b05, b06)
- [V] Wynn, Satija, Hadfield (2025) Talk Isn't Always Cheap. https://arxiv.org/abs/2509.05396 (a17, b13, b14, c06)
- [V] Stop Overvaluing Multi-Agent Debate (2025). https://arxiv.org/abs/2502.08788 (c05; abstract re-read)
- [V, abstract] Choi, Zhu, Li (2025) Debate or Vote. https://arxiv.org/abs/2508.17536 (d06; numbers via secondary page)
- [V] Beyond Symmetric Agents: Cognitive Diversity and Multi-Agent Debate (2026). https://arxiv.org/html/2609.35875 (d03)
- [V, abstract] Nguyen, Gupta, Le (2026) Think More or Read More? https://arxiv.org/abs/2610.23246 (d04)
- [V, abstract] Multi-Agent Reasoning Improves Compute Efficiency (2026). https://arxiv.org/abs/2605.01566 (d05)
- [V] Bertalanic and Fortuna (2026) The Cost of Consensus. https://arxiv.org/html/2605.00914 (d07)
- [V, secondary synthesis] Tran and Kiela and related matched-thinking-token studies, as synthesised in https://arxiv.org/html/2611.17610v1 (d08)
- [V, abstract] Towards a Science of Scaling Agent Systems (Kim et al. 2025). https://arxiv.org/abs/2512.08296 (d09)
- [M] RedDebate (2025), https://arxiv.org/pdf/2506.11083; Mixture of Debaters (2026); iMAD (2025) (d20)

**Challenge and sycophancy**
- [V] Sharma et al. (2024) Towards understanding sycophancy in language models. https://arxiv.org/abs/2310.13548 (b15, b16)
- [V] Who Flips? Self- and Cross-Model Counterarguments Reveal Answer Instability in LLMs (2026). https://arxiv.org/html/2606.16011 (d10)
- [V] Not All Flips Are Conformity (2026). https://arxiv.org/html/2606.00820 (d11)
- [V] Kim and Khashabi (2025) Challenging the Evaluator: LLM Sycophancy Under User Rebuttal. https://arxiv.org/html/2509.16533 (d12)
- [V, abstract] Saadat and Nemzer (2026) Certainty robustness. https://arxiv.org/abs/2603.03330 (d13)

**Persuasion of humans and formal persuasion**
- [V] Salvi, Horta Ribeiro, Gallotti, West (2024) On the Conversational Persuasiveness of GPT-4. https://arxiv.org/abs/2403.14380 (b17, c08, c21)
- [V] Hackenburg et al. (2024) Evidence of a log scaling law for political persuasion with LLMs. https://arxiv.org/abs/2406.14508 (b18)
- [V] Hackenburg et al. (2025) The Levers of Political Persuasion with Conversational AI. https://arxiv.org/abs/2507.13919 (b19, b20, c09, c10, d16; r=0.77 and 77/100 from a search summary [M])
- [V, abstract; accuracy figure M] Rauchfleisch and Jungherr (2026) Toward Meaningful Transparency for AI Chatbots. https://arxiv.org/abs/2608.11794 (d17)
- [V] Robinson, Williams, Atkinson, Cohn (2026) Evaluating the Capabilities of LLMs for Formal Persuasion Dialogue (PERSUASIO). https://arxiv.org/abs/2608.29738 ; full text https://arxiv.org/html/2608.29738 (a18-a20, b21, d01, d02)
- [V] Breum, Egdal, Mortensen, Moller, Aiello (2023/2024) The Persuasive Power of Large Language Models. https://arxiv.org/abs/2312.15523 (a24)
- [V] Hadoux and Hunter (2021) Strategic Argumentation Dialogues for Persuasion. https://arxiv.org/abs/2101.11870 (a21, c15)
- [V] Wang et al. (2019) Persuasion for Good. https://arxiv.org/abs/1906.06725 (c14; partly)
- [V, abstract] DiPS: Dialogue Policy Selection (2026). https://arxiv.org/abs/2607.01557 (c16)
- [V, abstract] Persuasion Propagation (2026). https://arxiv.org/abs/2602.00851 (c17)
- [V, abstract] When Persuasion Overrides Truth in Multi-Agent LLM Debates (2025). https://arxiv.org/abs/2504.00374 (c18)

**Negotiation**
- [V] Lewis, Yarats, Dauphin, Parikh, Batra (2017) Deal or No Deal? https://arxiv.org/abs/1706.05125 (a22, b22, c13)
- [V] Fu, Peng, Khot, Lapata (2023) Improving Language Model Negotiation with Self-Play and In-Context Learning from AI Feedback. https://arxiv.org/abs/2305.10142 (a23)
- [V] Abdelnabi et al. (2024) Cooperation, Competition, and Maliciousness: LLM-Stakeholders Interactive Negotiation. https://arxiv.org/abs/2309.17234 (b23, c12)
- [V] Bianchi et al. (2024) How Well Can LLMs Negotiate? NegotiationArena. https://arxiv.org/abs/2402.05863 (b24, c11, c25)

**Critical questions and application**
- [V] Castagna, Sassoon, Parsons (2024) Critical-Questions-of-Thought. https://arxiv.org/abs/2412.15177 ; full text https://arxiv.org/html/2412.15177 (b26, d14)
- [V] Calvo Figueras and Agerri (2024) Critical questions generation. https://arxiv.org/abs/2410.14335 (b25)
- [M] Calvo Figueras et al. (2025) Benchmarking Critical Questions Generation. https://arxiv.org/abs/2505.15554 (d15; snippet)
- [V] Argumentation-Based Person-Tailored Storytelling for Older Adults (2026). https://arxiv.org/html/2605.10531v2 (d18)

Notes on source quality are in section 5.5 and critique.md. Exact table numbers in b10, b12 and c05, and the diversity columns in b09 and c03, were not independently re-derived.

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 9 established claims: 4 confirmed as written, 5 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **D04.09-K04** (reworded: the sources support less). Core claim (Smit et al., Zhang et al. 2502.08788, d03) holds, but d03 tested 23 small open-weight models (not specifically reasoning models) and uses generation-matched, not time-matched, controls; the 'd05 +1.3 points time-matched' exception is not among the listed evidence and no +1.3 figure appears in d03; Smit's page does not name Medprompt in its abstract. Corrected claim: Under independent re-testing, multi-agent debate does not reliably beat self-consistency or ensembling baselines (Smit et al. 2024; Zhang et al. 2025, where debate usually lost to CoT and self-consistency), and costs more. A 2026 study of 23 small open-weight models (d03) found debate tied or lost to nine-sample self-consistency at matched generation count (mean 84.4 vs 84.8) while using 3.4x the total tokens; its few exceptions were small and narrow (e.g. +2.8 points on MMLU weak-duplicated quads).
- **D04.09-K08** (reworded: the sources support less). Kenton et al. abstract says debate vs direct QA is 'mixed' when the judge has the same information (GPT-3.5 judge: debate better, p=0.037; Pro 1.5 judge: debate worse), not uniformly no or little gain; debate beating consultancy across all tasks is confirmed (with randomly assigned consultant side). Corrected claim: When the judge has the same information as the debaters (closed tasks), debate versus direct question answering gives mixed results (small gain for a weaker judge, none or a loss for stronger judges); when the judge lacks the source text (information asymmetry) debate beats direct QA; debate beats consultancy across all tasks tested by Kenton et al.
- **D04.09-K13** (now single-source: the sources are not independent). Numbers match the Levers abstract (51%, 27%, accuracy loss), but b18-d16 are one paper plus a prior paper from the same group (Hackenburg et al.); the only other source (Rauchfleisch and Jungherr) is about disclosure and does not address scale or post-training.
- **D04.09-K15** (number corrected). NegotiationArena reports the SECOND mover wins (GPT-4 as second player wins 76% against Claude-2.1 going first; Claude-2.1 as second wins 72% when order is flipped), not the first mover. Corrected claim: Negotiation: LLM agents are order-sensitive and tactic-sensitive (the agent going second tends to win: GPT-4 wins 76% as second player against Claude-2.1, and Claude-2.1 wins 72% when the order is flipped; feigned desperation raised payoffs by 20% against standard GPT-4) and weak in multi-party games (GPT-4 and Llama-3 70b still underperform); in early neural negotiation agents, reward-based training with dialogue rollouts beat imitation of human utterances.
- **D04.09-K20** (reworded: the sources support less). d03 (23 small open-weight models), d04 (5 open models, 93% of 980 settings) and d07 (7-8B models) support the equal-budget result, but they are small open models rather than 'open reasoning models', d07 compares against self-correction not voting, and the re-answering explanation comes from d11 on GPT-4o (not open) where full reasoning added no majority-vote gain over self-reflection. Corrected claim: At matched budget, self-consistency (sampling and voting) matched or beat multi-agent debate in studies of small and mid-size open-weight models (d03, d04; 93% of 980 matched settings in d04), and most of the debate gain arrives in the first exchange; in a GPT-4o study, majority-vote gains from peer reasoning equalled self-reflection alone, which points to re-answering as the main source of gain.
