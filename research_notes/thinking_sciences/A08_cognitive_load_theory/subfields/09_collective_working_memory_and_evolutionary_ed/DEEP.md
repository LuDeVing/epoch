# Collective working memory and evolutionary educational psychology: deep document

*Subfield A08.09. Sources: evidence_a-d.jsonl (ids a01-a27, b01-b26, c01-c27, d01-d18), claims.jsonl (K01-K30), critique.md. Status marks follow SCHEMA.md: [E] established, [S] single-source, [C] contested.*

Short verdict first. The brief says this subfield "does not apply to one agent". The evidence agrees. The human effect is about groups of people. The Geary split has no LLM test. What does transfer is narrow: when to split work, what a handoff must carry, and the rule that a single agent is the default.

## 1. What it is

Two ideas from cognitive load theory (CLT), and the people who built them.

**Collective working memory effect.** One person's working memory holds about four interacting elements. A group is several working memories. If a task has more interacting elements than one person can hold, a group can spread them. The group also pays a cost: talking, explaining and coordinating use working memory. Net benefit = distribution advantage minus transaction cost. Authors: Kirschner, Paas, Kirschner (2009, 2011), Kirschner, Sweller, Kirschner, Zambrano (2018), Janssen and Kirschner (2020). [a01, a02, a07, a09]

**Evolutionary educational psychology.** David Geary's split of knowledge into two kinds. Biologically primary knowledge (speech, face recognition, social talk) is learned without effort and without teaching. Biologically secondary knowledge (reading, algebra, programming) is cultural, needs conscious effort and explicit teaching. Paas and Sweller (2012) brought this into CLT. Sweller, van Merrienboer and Paas (2019) call it central to the theory. Collaboration counts as a primary skill, so talk is cheap in general. Talk about a specific secondary task is not cheap. [a05, a13, b06, b17]

**Why it is in our study.** Our target is one agent that thinks well through a scaffold. This subfield asks one question for the schema: when is splitting work across several model calls worth it, and what must pass between calls? Everything else here is about people.

## 2. History and theories in depth

**Roots.** Group-versus-individual work in social psychology showed mixed results. Recall studies found real groups at or below "nominal groups" (the same people working alone, pooled): Hinsz 1990, Meudell, Hitch and Kirby 1992, Weldon and Bellinger 1997. Problem-solving studies found groups above nominal groups: Laughlin 2002, 2006, Andersson and Ronnberg 1995. Recall is low in interactivity, so it is the predicted failure case. [a02, b01] (all second-hand)

**2009: the founding paper.** Kirschner, Paas and Kirschner proposed that task complexity (intrinsic load) is the missing variable. They named four reasons for mixed results: learning tested only in the learning phase; naturalistic studies; surface variables such as group size; group scores compared with one learner instead of a nominal group. They borrowed an analogy from split-hemisphere work (Banich): processing across hemispheres beats within one hemisphere only at high load. It is an analogy, not evidence. [a01, b02]

**2011: the founding experiment.** N=83 Dutch sophomores, biology (heredity), 2 (individual vs group of 3) x 2 (low vs high complexity). Groups did better on high-complexity learning tasks; individuals did as well or better on low-complexity ones. Details in section 3. [d14]

**2012: Geary joins CLT.** Paas and Sweller made collective working memory "the first example" of a primary skill (talk) helping secondary learning. They list group losses from social psychology: unshared information, production blocking, social loafing, escalation (Stasser, Diehl and Stroebe, Latane). They admit unequivocal support for interactive over individual learning is hard to find and positive effects appear mainly in scripted, face-to-face, tightly controlled settings. [a05, a06, b04, b05]

**2018: collaborative CLT.** Adds "mutual cognitive interdependence" (Tomasello) to the five principles of human cognitive architecture. Four moderators: roles, team composition, prior team experience, scripts. Predicts group-level expertise reversal: if members already hold the schemas, collaboration is not needed. Cites Zhang et al. (2016): individuals marginally beat teams when knowledge was present. The original Zhang paper was not found or opened. By 2018 the empirical base was about four or five follow-up studies, mostly one lab. [a07, a08, a27, b07, b08, c01, c27]

**2019 to 2020: consolidation.** Sweller, van Merrienboer and Paas (2019) restate the effect and add speculation that collaboration might offset stress load. Janssen and Kirschner (2020) split the theory into three parts (collective working memory, interdependence, transaction costs). They note not all transaction cost is waste: elaborate explanations and regulation help (correlational evidence only). Group load measurement stays unsolved. [a09, a14, a26, b12, b13]

**2023: the replication admission.** Sweller admits CLT effects failed on geometry, kinematics and some split-attention material. He says the failures led to better theory (element interactivity, then the primary/secondary split). Critics call the revisions post hoc. [b16]

**Critics of Geary's split.** Snippets only: a dichotomy with unclear edges, no stated biological mechanism, added to justify explicit instruction. Not opened. [b18]

**2024 to 2026: tests and AI echoes.** A direct word-pair test of the primary/secondary split (N=144). An independent 2026 lab (N=134) partly supports the group effect with a prior-knowledge condition. On the AI side: Chain of Agents, CoThinker (an explicit CLT-built multi-agent system), the Kim scaling study, equal-token studies showing single agents match teams. [a15, a18, b22, d01, d04, d16]

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Group x complexity interaction, learning phase (original) | N=83, 2x2. Performance F(1,79)=6.93, f=0.18. Effort F(1,79)=4.23, f=0.11. Efficiency F(1,79)=7.99, f=0.15 | d14 (a03, b03) | single lab, small |
| Same interaction on test performance | F(1,77)=1.43, ns. Only test effort F(1,77)=6.27, f=0.27 and efficiency F(1,77)=4.93, f=0.23 crossed | d14 | the headline benefit did not reach test scores |
| Independent test: benefit needs high complexity AND high prior knowledge | N=134 fifth graders. Three-way near-transfer F(1,130)=6.07, partial eta2=.045. High-prior high-complexity F(1,65)=6.74, eta2=.094; high-prior low-complexity F=1.08 ns. Far transfer ns | d16 | partial support, single study |
| Prior group experience raises group learning | N=240 in 65 triads (26 inexperienced, 39 experienced). Learning phase .52 (SD .42) vs .13 (SD .21). Group-level F(2,60)=10.40, partial eta2=.26. Short test .45 vs .31, delayed .46 vs .29 | a10, b09, d15 | single lab. Individual-level df overstated N |
| Experience helps only when talk load is high | High density short test p=.02 (eta2=.03), delayed p=.01 (.04). Low density p=.37 and .90 | b11, a10 | single lab, small |
| Working-memory capacity of the member matters | Exp 1 N=132: near transfer high-capacity group 5.91 vs alone 2.58; low-capacity 1.73 vs 0.82. Format effect F(1,128)=21.59, eta2=.14. Exp 2 N=180: high-capacity members lose 0.96 in high groups vs 1.85 in low groups; interaction F=5.99, eta2=.03 | a11, a12 | single school, odd depletion proxy |
| Group-level expertise reversal | Individuals "marginally" beat teams when members had the knowledge. No figures | a08, b07 (Zhang 2016 not opened) | single-source |
| CSCL meta-analysis | 84 studies, 11,684 people. Knowledge g=0.42 (k=73), skills 0.64, perceptions 0.38. Randomised g=0.27 vs quasi 0.54. Awareness tools g=0.63. Enhanced discussion g=0.15 (CI -.17 to .47) | b14, b15 | established, large heterogeneity, no complexity test |
| Evolutionarily relevant words recalled better | N=144, d=0.65 (7.29 vs 6.08); difficulty d=-0.96. Growth-mindset prompt on recall d=0.05, p=.623 | a15 | single study, known animacy confound |
| Primary-content problems easier (logic, statistics) | Lespiau and Tricot 2018-2022, no numbers read | a16 | second-hand |
| CLT effects failed on some domains | Worked-example effect on algebra yes; geometry and kinematics no | b16 | author's own account |
| Multi-agent vs single: task structure decides | 260 configs, 6 benchmarks. +80.8% decomposable finance; -70.0% sequential planning; PlanCraft -39% to -70%; SWE-bench -15% to -2%; web +9.2% (decentralised) | a19, b25, b26, d04 | single study, R2=0.373 |
| Break-even baseline | Above about 45% single-agent success, more agents lose (beta=-0.236; label unverified) | a19, d04 | single-source |
| Coordination cost at matched tokens | Mean 4,800 tokens/trial. Overhead vs single: 58% independent, 263% decentralised, 285% centralised, 515% hybrid. Success/1K tokens 67.7, 42.4, 23.9, 21.5, 13.6. Error amplification 1.0, 17.2, 7.8, 4.4, 5.1. Gain plateaus near 0.39 messages/turn | d04 | single-source |
| Single agent beats five MAS designs at equal thinking tokens | FRAMES, MuSiQue, 4 models, 1000/2000 tokens: single 0.418/0.421 vs best MAS 0.388/0.403. At 100 tokens MAS led (0.370 vs 0.290) | d01 | single-source |
| MAS only wins when single context is corrupted | Masking 0.7: 0.220 vs 0.231. Substitution 0.7: 0.200 vs 0.225. Distractors 10-30: single 0.257 vs 0.228-0.233 | d02 | single, 1-3 point gaps, overlapping CIs |
| Equal-call planner-executor-critic team ties single | ALFWorld n=134: 0.769 vs 0.754, p=0.80, at 1.8x calls. Evolving the executor prompt +0.097, p=0.021 | d06 | single, 7B |
| Low-interactivity checklist: split adds noise | 300 memos, 4 models. Team +0.08 to +0.10 defects caught, more false alarms (sig on 3 of 4), 2.2 to 2.4x tokens; 3 samples of one agent beat team on Claude | d07 | single author |
| Debate gains vanish vs strong single baselines | Du 2023: arithmetic 67.0 to 81.8, GSM8K 77 to 85. Smit 2024: Medprompt 0.65 vs Society of Mind 0.64 on MedQA; GPQA single 0.33 above all debate. Wang 2024: single with demos near best discussion (FOLIO 76.09 vs CMD 77.39) | a21-a23, b20, b21, c10, c11 | [E] gains mostly gone vs strong baselines |
| Sampling and voting scale; gains shrink with model strength | 40 samples: Llama2-13B GSM8K 0.35 to 0.59; GPT-3.5 0.73 to 0.85. +24 pp small, +12 pp GPT-3.5, +1-4 pp chess | c09, c24 | established |
| Multi-agent failures are coordination and checking | 1,600+ traces, 7 frameworks, kappa 0.88. Failure 41% to 86.7%. Shares: design 41.8%, misalignment 36.9%, verification 21.3%. Role-spec fix +9.4% on ChatDev | a20, b24, c12 | single-source |
| Distributed information: groups fail to pool | 65 tasks, 15 LLMs: 30.1% collective vs 80.7% single with full info. Forced disclosure 92.6% (GPT-4.1), 98.2% (Gemini-2.5-Flash). Protocol 0.037 to 0.800 (18 tasks) | c13, c14 | single-source |
| Handoff summaries keep facts, lose constraints | 25-word budget: marker survival 0.56-0.69 vs 0.78-0.98 uncompressed. Blocker deactivation 76.7% (deferral), 97.2% (multi-hop compression). Full blocker restored: recognition 6.2% to 99.2% | d08, d09 | [C] two papers, one is a privacy framing |
| Handoff notes cut successor cost | 724 runs/model. Events -20% to -59%, prompt tokens -42% to -63%. Solve rate small, model-dependent | d10 | single-source |
| Deterministic verifier beats LLM checker at handoff | 78.7% vs 59.0% violations caught. Unsafe commits 69.4% to 9.0% with signed manifest | d11 | single, 8B-20B, security framing |
| Diversity beats count | 2 diverse agents match 16 identical. Peak 65.49 (L1) to 76.86 (L4). gpt-4.1-mini debate 50.79 to 42.86 from N=2 to 16. R2 of agent count only .062 | d12 | single-source |
| Best model per role beats one model for all | 27 LLMs, 21 test sets. Up to +8.4% MATH; AIME DyLAN 40% to 63% | d13 | single, tuned pairings |
| Self-mixing vs mixed ensembles | Self-MoA +6.6 AlpacaEval 2.0, +3.8 mean. Mixed MoA 65.1 vs GPT-4o 57.5 | b19, c18 | [C] different questions |
| Chain of Agents on over-window text | Up to 10% over RAG and full context. Gemini-ultra NarrativeQA 7.71 to 25.26, QuALITY 57.40 to 80.60 at 8k | a18, c15 | single-source, authors' system |
| CoThinker (CLT-built MAS) | 16 of 25 Holm comparisons won, 3 losses (instruction following, about -3 to -6 pp), 1.11x MAD tokens. Gemini-2.5 Reasoning 69.2 vs 31.0 constrained | b22, c02, c03, c25 | single-source, authors' own |
| Shared memory in agent teams | ALFWorld 47% to 55%, WebArena 18% to 20%. Memory-based teams save 9.4% to 71.7% tokens | c19, c20 | single-source each |
| LLM working-memory limit | n-back d-prime about 1 at n=3 (GPT-3.5); GPT-4 higher | a17, c17 | single-source, 2023 models |
| Load and length hurt LLMs | CogniLoad 22 models, 1,400 puzzles: length dominant; distractor effect U-shaped. Lost in the middle: >20% drop mid-context. Adapala: 0.82 to 0.72 for Gemini-2.0-Flash | c05, c06, c07, c16 | [E] direction, shapes differ from humans |
| Geary split has no direct LLM test; nearest is content familiarity | Wason realistic-rule advantage in humans and LMs, z>2.2 | d17, a24, c22 | [E] negative |

## 4. Mechanisms and models

Each is written so it can be coded. None of this is a schema change by itself.

**4.1 Net benefit model (Kirschner and Janssen).**
`net = D(task) - T(coordination)`. D grows with element interactivity E of the task relative to one context's capacity C: `D = max(0, E - C)`-ish, zero when E <= C. T grows with the number of parties and messages, falls with shared scripts and prior experience. Split only if `D > T`. In human data, D is not measured and both are proxied by self-rated effort, so this is a heuristic, not a fitted model.

**4.2 Implementation as a delegation gate.** In code (S0 or at S6 under O3 Decompose):
1. Measure the class's plain single-agent pass rate p (kept in the class record).
2. If p is at or above a threshold (Kim: about 0.45; Gao: confidence high), do not split.
3. If the task is sequential (each step needs the previous result), do not split (Kim: -70.0%).
4. If the task decomposes into near-independent parts (finance-like, Kim +80.8%) and p is low, split into parts, each in a fresh call.
5. Cascade: run single first; escalate to split only on low confidence or check failure (Gao: +1.1 to 12% accuracy, cost down up to 20%).
6. Second escalation signal: the single agent's context is corrupted (Tran and Kiela: masking or substitution at 0.7). Distractors alone do not justify splitting.

**4.3 Transaction-cost budget.** Count tokens by role: reasoning vs messages vs restated context. Kim found overhead 58% to 515% at matched tokens and messages beyond about 0.4 per turn added nothing. Rule: cap messages per turn and report accuracy per 1K tokens. Our G7 already requires equal-token comparison.

**4.4 Handoff template.** Any time one call passes work to another (including the agent handing to its own sub-call or to a later self after a summary), pass a structured block, not free prose:
- task statement, verbatim original wording (S1 keeps it already)
- constraints and blockers, verbatim, never summarised (Sun: restoring blocker text 6.2% to 99.2%)
- facts known and facts needed (forced disclosure; HiddenBench 30.1% to 92.6%)
- state of work, open items
Code, not a model, checks the block is complete and that constraints are carried by exact string match. Deterministic verifier beat LLM checker 78.7% vs 59.0% (d11).

**4.5 Nominal-group baseline.** Any multi-call scaffold is compared with the same number of independent plain calls pooled, not with one call. This is Kirschner's own methodological point and matches G4 and G7. [a02]

**4.6 Chunked reading (Chain of Agents).** Cut a text longer than the window into chunks; each worker reads one chunk plus the running note from the previous worker; a final call answers. Only useful when the input exceeds the window. With 1M-token windows the bottleneck is largely gone and no replication exists. [a18, d18]

**4.7 Diversity of method.** Gains come from different correct reasoning paths, not from more identical agents (R2 of count only .062; correct-path diversity adds .331). For single-answer problems G4 still forbids persona voters. Diversity of method (different solution routes) is a different thing from persona, and it is untested in our setting. [d12]

## 5. What holds up

**Replications and independent tests of the human effect.**
- The founding interaction was never replicated in a registered study. One independent lab (N=134, 2026) found it only with high complexity and high prior knowledge. [a27, d16]
- The original 2011 interaction effects are small (f 0.11 to 0.18) and test performance had no interaction (F(1,77)=1.43). Only effort and efficiency crossed. Earlier summaries overstated this. [d14]
- Efficiency mixes a test score with one self-rated effort item. Self-rating may reflect overconfidence (the authors' own guess). [b11, a09]
- Zambrano 2019: 240 students but 65 groups. Group-level tests use df near 60. [d15]
- Du, Chen and Lin: capacity result is plausible but uses a difference of two span tests as "depletion" and floor effects appear on far transfer. [a11, a12]

**Meta-analysis.** CSCL g=0.42 knowledge. Randomised designs give half the effect of quasi-experimental designs (0.27 vs 0.54). It does not test the complexity x group interaction. Open discussion tools gave no reliable gain (CI -0.17 to 0.47), awareness tools did (0.63). [b14, b15]

**Moderators with some support.** Prior knowledge (d16), prior group experience when talk load is high (b11), member capacity (a11, a12), scripts (Vogel 2016, second-hand via a07).

**What did not hold or was never tested.**
- Zhang 2016 group expertise reversal: not found or opened.
- Mindset prompt for primary/secondary content: changed belief, not recall. [a15]
- CLT admits failures on geometry and kinematics. [b16]
- Geary's split in LLMs: no study. [a24, c22, d17]

**On the AI side, what holds.**
- [E] Debate does not beat self-consistency or a well-prompted single agent (a21 vs a22, a23, c10, c11, d01, d06). Many gains disappear against strong baselines. Matches G9.
- [E] Sampling and voting help and gains shrink with model strength (c09, c24, b19). Matches G4 and G11.
- [E] Added context load and length hurt LLMs, with shapes unlike humans (c05, c07, c16).
- [S] At equal tokens, a single agent matches or beats several MAS designs on multi-hop QA (d01), and is not separable from a 3-role team on ALFWorld (d06), and beats a 3-agent team on a checklist task (d07). Three independent groups reached the same direction, but on low-interactivity or small-model tasks.
- [S] Multi-agent wins on decomposable tasks, loses on sequential ones (d04). One study, but it controlled tokens.

**Interventions that worked.** Forced disclosure, structured exchange protocols, verbatim blocker restoration, handoff notes (cost not accuracy), role specification (+9.4% ChatDev), deterministic verifiers, diverse methods, cascade gating.
**Interventions that did not.** Dissent agents (helped some models, hurt others: Gemini 0.889 to 0.306 with one dissenter), secretary summaries (helped Gemini 0.713, not GPT-4.1 0.241), hybrid architecture (+80% overhead for -2.4% success, ns), more agents past 2 or 3 reference answers (CoThinker non-monotonic), mindset instruction.

## 6. Language models

**There is no direct LLM test of collective working memory in the human sense.** What exists are tests of when multi-agent beats single-agent.

1. **Task structure.** Kim et al. (260 configurations, matched tokens): +80.8% on decomposable financial reasoning, -70.0% on sequential planning, PlanCraft -39% to -70%, SWE-bench -15% to -2%. The pattern is close to the CLT prediction (split helps when parts are separable), but "separable" is not the same as "high element interactivity". Strictly, a high-interactivity task cannot be separated cleanly. This is a point where the analogy is weak. [d04]
2. **Capability ceiling.** Gains shrink as the single agent improves: Kim (about 45%), Gao (2025, 15 tasks, cascade +1.1 to 12%), Agent Forest (+24 pp Llama2-13B vs +12 pp GPT-3.5 vs +1 to 4 pp chess), CoThinker GPT-5-Nano did better with memory off. Matches group-level expertise reversal in spirit. [a19, d05, c24, b23]
3. **Equal-token controls.** Tran and Kiela: single agent 0.418/0.421 vs best MAS 0.388/0.403 at 1000/2000 thinking tokens; MAS led only at 100 tokens (0.370 vs 0.290). Multi-agent caught up only when 70% of the single context was masked or replaced. Caveat: multi-hop QA only, Gemini budget control leaky. Dylan: 7B team vs single, p=0.80. Liu: team 2.2 to 2.4x tokens for balanced-accuracy change at most 0.02. [d01, d02, d06, d07]
4. **Theory for the above.** A data-processing argument: messages are a function of the original context, so a team cannot hold more task information than one agent with the full context at equal reasoning tokens, unless the single agent uses its context badly. Long contexts do violate this (lost in the middle: GPT-3.5 drop above 20% mid-context). [d03, c16]
5. **Transaction cost is real in agents.** Overhead 58% to 515% (d04). MAST: failures sit in design (41.8%), misalignment (36.9%) and verification (21.3%), not capacity. [a20, c12]
6. **Information pooling fails.** HiddenBench: 30.1% vs 80.7%; GPT-4.1 by group size 0.514 (3), 0.321 (4), 0.023 (7). Models do not ask what others know. A light exchange protocol raised GPT-4.1 from 0.037 to 0.800. [c13, c14]
7. **Handoff loses constraints, keeps facts.** [d08, d09, d10, d11]
8. **CLT-built system.** CoThinker wins on reasoning-heavy tasks with Gemini family models and loses on instruction following. Authors' own system; perplexity as load proxy is unvalidated; no independent replication; no test with 1M-token windows. [b22, c02, c03, c04, d18]
9. **Chain of Agents.** Large gains on over-window text with small windows (Gemini-ultra NarrativeQA 7.71 to 25.26). Same caveat: window bottleneck. [a18]
10. **Working-memory-like limits.** n-back d-prime about 1 at n=3 for GPT-3.5 (GPT-4 higher). Context hurts with length and distractors, with a U-shape for weak models (CogniLoad). Do not assume more filtering always helps. [a17, c05, c06]
11. **Geary split.** Closest test: LMs and humans reason better with familiar realistic content (Wason, syllogisms, NLI; z>2.2 for most models). This follows text frequency, not biology. No word-pair or primary-content logic test was run on any LLM. [d17]
12. **Diversity.** 2 diverse agents match 16 identical; closed models show negative scaling with more agents (gpt-4.1-mini debate 50.79 to 42.86). [d12]

## 7. What our agent should take

Reminder: this subfield does not apply to one agent as a rationale. Items below are about when to use more than one call and how to hand off. Nothing is based on Geary.

### Add now (established)

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| 1 | Keep single agent as default; no debate; compare any multi-call design with the same number of independent plain calls (nominal group). Already in G4, G7, G9. Evidence adds more support. | G4, G7, G9 | [E] | a21-a23, c10, c11, d01, d06, d07, a02 |
| 2 | Vote or sample rather than coordinate. Gains shrink as model strength rises, so size N by difficulty (G12). | G11, G12 | [E] | c09, c24, b19 |
| 3 | Keep context lean and place important material at start or end; length is the dominant stressor, so context hygiene stays in S1. | S1 | [E] | c05, c07, c16 |
| 4 | Do not drop Geary-based claims into SCHEMA.md as rationale. Record "no LLM evidence". | none | [E] negative | a24, c22, d17 |

### Test first

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| 5 | Delegation gate: split only if the class's single pass rate is below a threshold (about 0.45) and the task is decomposable; never on sequential tasks. | S0, O3 | [S] | a19, d04, d05, d02 |
| 6 | Cascade: single first, escalate to split only on a failed check or low agreement. | S6, O3 | [S] | d05 |
| 7 | Fixed handoff template carrying constraints and blockers verbatim, with a code check. | O3 handoff, memory | [S] vs [C] on mechanism | d08, d09, d10, d11 |
| 8 | Forced disclosure of known facts when decomposing context across sub-calls. | O3 handoff | [S] | c13, c14 |
| 9 | Cap message count per turn; measure accuracy per 1K tokens and the share of tokens spent on restating context. | log in section 6 of SCHEMA | [S] | d04, a20 |
| 10 | Diversity of solution method (not persona) among S3 attempts. | S3 | [S] | d12, d13 |
| 11 | Chunked note-passing for input beyond the window. | S1, memory | [S] | a18, c15 |
| 12 | Handoff notes between sessions or after a summary in long runs. | memory | [S] | d10 |
| 13 | Deterministic verifier over LLM checker at handoffs. | G5, S8 | [S] | d11 |

## 8. Concrete tests on our bench

All arms at equal total tokens. Report medians over seeds, not best configurations (debate is hyperparameter-sensitive, K11).

| # | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 | High-interactivity items vs low-interactivity items (match domain; for example multi-constraint puzzles with linked constraints vs independent checklist items) | Plain single call; single with 3 independent samples and vote (nominal group); split into 3 sub-calls with a fixed handoff block | Accuracy per item class; accuracy per 1K tokens | Split does not beat nominal group on low-interactivity; any edge appears only on high-interactivity, high-decomposability items. Expect small or null (d01, d07) |
| T2 | Our class bank with known single pass rates (p from 0.1 to 0.9) | Always-single; always-split; gated (split if p < 0.45 and decomposable) | Accuracy; tokens | Gate at least as good as the better fixed arm; split loses when p above about 0.45 (Kim) |
| T3 | Sequential tasks (each step needs the last) vs decomposable tasks | Single vs split | Accuracy | Split loses on sequential by a large margin (Kim -39% to -70%), gains on decomposable only when p is low |
| T4 | Multi-step tasks with explicit blockers or constraints | Free summary handoff vs fixed template with verbatim constraints | Constraint survival rate; final accuracy | Template raises constraint survival (d08 0.56-0.69 to near 1.0); accuracy effect uncertain |
| T5 | Facts split across sub-calls (HiddenBench-style, but derived from one agent's own long context) | Free exchange vs forced disclosure vs single call with full context | Accuracy | Forced disclosure close to single full-context; free exchange far below (30.1% vs 80.7% in c13) |
| T6 | Same tasks, token logging | Single vs 3-call split with free chat | Share of tokens on messages and restated context; accuracy per 1K | Overhead above 58% (d04); share of repeated context large |
| T7 | Tasks with 70% masked or noisy context, vs clean context | Single vs split (each sub-call gets a clean slice) | Accuracy | Split closes the gap only under heavy corruption (d02) |
| T8 | Over-window input (document longer than the usable window, plus a 1M-window control if available) | Chunked note-passing vs one long-context call | Accuracy | Gain with small windows; null with a window that holds the text (gap 5) |
| T9 | Single-answer items | 3 diverse-method attempts (different routes) vs 3 same-prompt attempts vs 3 persona attempts, vote in code | Accuracy | Diverse method above identical (d12); persona no better (G4) |
| T10 | Cheap probe for the Geary asymmetry | Word-pair recall and logic problems with primary (family, food) vs secondary (gravity, computer) content, matched on frequency and concreteness | Accuracy gap | Any gap tracks word frequency; if none after matching, retire the Geary rationale |
| T11 | Mixed-capacity team | Strong model alone vs strong plus weak sub-calls | Accuracy of the strong model's final answer | Possible loss as in Du, Chen and Lin; no direct LLM data |

## 9. What does not transfer, and why

- **Working-memory capacity.** A person holds about four elements. A model has a context window of thousands to a million tokens. The limit is attention and use of context, not slots. "Spread the load across memories" has a different meaning. [a17, c16]
- **Cognitive effort self-ratings.** Human efficiency uses a self-rated effort item. Models have no reliable equivalent (G10: stated reasoning is not evidence).
- **Primary vs secondary knowledge.** Defined by evolution of the human species. Not a property of a language model trained on text. No LLM study exists. The nearest effect (familiar content) follows data frequency. [d17]
- **Free social skill.** In humans, general talk is cheap. In LLM teams talk is not cheap: overhead 58% to 515% and information is not pooled spontaneously (30.1%). [d04, c13]
- **Learning phase vs test phase.** The CLT effect is about learning efficiency over time. Our agent solves single items with no lasting learning. The test-phase score had no interaction even in humans. [d14]
- **Motivation, loafing, social effects.** Group costs from social psychology (loafing, production blocking) mostly do not exist for model calls. Other failure modes do (sycophancy, shared errors, G4).
- **Independent minds.** Humans bring different prior knowledge. Same-model agents share training and errors (G4, 17.2x error amplification when independent in d04). The "borrow what another member knows" mechanism has little to borrow from unless diversity is real (d12).
- **Debate-style group deliberation.** Human collaboration gains from explanation and discussion (a26). LLM debate gains disappear at matched cost (G9).
- **CoThinker and Chain of Agents results.** Strong on weaker or older models and short windows; weaker evidence on modern long-context models. [b22, a18]

## 10. Open questions

1. At equal total tokens, does splitting a truly high-interactivity task across sub-calls beat one call on our model? No clean test exists (gap 1).
2. Where is the break-even single-agent pass rate on our model and benchmarks? Kim says about 45%; the exact term of beta=-0.236 is unverified. (gap 2)
3. Does a fixed handoff template beat free notes on accuracy, not just cost? Handoff Debt compares notes against none. (gap 3)
4. Does forced disclosure fix information loss when one agent decomposes its own context? (gap 4)
5. Do CoThinker and Chain of Agents replicate with 2026 models and 1M-token windows? Search found none; one unopened snippet (d18). (gap 5)
6. Any primary/secondary asymmetry in LLMs once frequency and concreteness are matched? (gap 6)
7. Zhang 2016 and independent replications of Kirschner 2011 beyond d16. (gap 7)
8. Does a weak model drag down a strong one in a mixed team? (gap 8)
9. Which MAST failure modes dominate in our own single-agent traces? Needs our traces. (gap 9)
10. Is the CogniLoad U-shape in distractor ratio reproducible, and does it change what S1 filters? (gap 10)
11. Whether the contradiction between Sun (blockers turn into caveats) and Wang (a no-handoff control also leaked) means summarising per se is the cause. (K27 is contested)
12. Gemini API budget control is leaky; do equal-token results hold on other APIs? [d01]

## 11. Sources

[V] opened and read this session or an earlier pass of this study. [M] snippet or abstract only.

**Human theory and experiments**
- [V] Kirschner, Paas and Kirschner (2009) A cognitive load approach to collaborative learning. https://research.ou.nl/ws/files/1022221/Kirschneretal_2009_EPR.pdf
- [V] Kirschner, Paas, Kirschner and Janssen (2011) Task complexity as a driver for collaborative learning efficiency. https://research.ou.nl/p/file/document/1022572/Task%20Complexity%20as%20a%20Driver%20for%20Collaborative%20Learning%20Efficiency.pdf (earlier abstract-only reading: https://doi.org/10.1002/acp.1730 [M])
- [M] Kirschner, Paas and Kirschner (2009b) Individual and group-based learning from complex cognitive tasks. https://doi.org/10.1016/j.chb.2008.12.008
- [V] Paas and Sweller (2012) An evolutionary upgrade of cognitive load theory. https://link.springer.com/content/pdf/10.1007/s10648-011-9179-2.pdf
- [V] Kirschner, Sweller, Kirschner and Zambrano (2018) From cognitive load theory to collaborative cognitive load theory. https://link.springer.com/content/pdf/10.1007/s11412-018-9277-y.pdf
- [V] Janssen and Kirschner (2020) Applying collaborative cognitive load theory to CSCL. https://link.springer.com/content/pdf/10.1007/s11423-019-09729-5.pdf
- [V] Janssen, Kirschner, Erkens, Kirschner and Paas (2010) Making the black box of collaborative learning transparent. https://link.springer.com/content/pdf/10.1007/s10648-010-9131-x.pdf
- [V] Zambrano, Kirschner, Sweller and Kirschner (2019) Effects of group experience and information distribution on collaborative learning. https://link.springer.com/content/pdf/10.1007/s11251-019-09495-0.pdf
- [V] Du, Chen and Lin (2022) Impact of working memory capacity on collaborative learning. https://www.frontiersin.org/articles/10.3389/fpsyg.2022.1027523/pdf
- [V] Wang, Li and Liu (2026) Boundary conditions of collaborative learning using worked examples. https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2026.1855051/pdf
- [V] Sweller, van Merrienboer and Paas (2019) Cognitive architecture and instructional design: 20 years later. https://link.springer.com/content/pdf/10.1007/s10648-019-09465-5.pdf
- [V] Sweller (2023) The development of cognitive load theory: replication crises and incorporation of other theories. https://link.springer.com/content/pdf/10.1007/s10648-023-09817-2.pdf
- [V] Educational Psychology Review 36:45 (2024) An evolutionary approach to motivation and learning (word-pair test). https://link.springer.com/content/pdf/10.1007/s10648-024-09880-3.pdf
- [V] Chen, Wang, Kirschner and Tsai (2018) CSCL meta-analysis. https://research.ou.nl/ws/files/41289879/0034654318791584.pdf
- [M] Critiques of Geary split (search snippets). https://www.tandfonline.com/doi/full/10.1080/00131857.2024.2441389
- [M] Zhang et al. (2016) group expertise reversal: cited only second-hand via a08; original not found.
- [M] Lespiau and Tricot (2018, 2019, 2022); Alipour et al. (2023): cited second-hand via a16.

**LLM and agent studies**
- [V] Gong, Wan and Wang (2023/24) Working memory capacity of ChatGPT. https://arxiv.org/pdf/2305.03731
- [V] Zhang et al. (2024) Chain of Agents. https://arxiv.org/pdf/2406.02818
- [V] Kim et al. (2025/26) Towards a science of scaling agent systems. https://arxiv.org/pdf/2512.08296
- [V] Cemri et al. (2025) Why do multi-agent LLM systems fail? (MAST). https://arxiv.org/pdf/2503.13657
- [V] Du, Li, Torralba, Tenenbaum and Mordatch (2023) Improving factuality and reasoning through multiagent debate. https://arxiv.org/pdf/2305.14325
- [V] Smit et al. (2024) Should we be going MAD? https://arxiv.org/pdf/2311.17371
- [V] Wang et al. (2024) Rethinking the bounds of LLM reasoning. https://arxiv.org/pdf/2402.18272
- [V] Li, Lin, Xia and Jin (2025) Rethinking Mixture-of-Agents. https://arxiv.org/pdf/2502.00674
- [V] Wang et al. (2024) Mixture-of-Agents. https://arxiv.org/pdf/2406.04692
- [V] Shang et al. (2026) United minds or isolated agents? CoThinker. https://arxiv.org/pdf/2506.06843
- [V] Kaiser et al. (2025) CogniLoad. https://arxiv.org/pdf/2509.18458
- [V] Adapala (2025) Cognitive load limits in LLMs. https://arxiv.org/pdf/2509.19517
- [V] Li et al. (2024) More agents is all you need. https://arxiv.org/pdf/2402.05120
- [V] Li, Naito and Shirado (2026) Systematic failures in collective reasoning under distributed information (HiddenBench). https://arxiv.org/pdf/2505.11556
- [V] Liu et al. (2023) Lost in the middle. https://arxiv.org/pdf/2307.03172
- [V] Kim et al. (2026) Multi-agent transactive memory. https://arxiv.org/pdf/2606.19911
- [V] Wu et al. (2026) LLMA-Mem. https://arxiv.org/pdf/2604.03295
- [V] Survey (2025) Cognitive memory in LLMs. https://arxiv.org/pdf/2504.02441
- [V] Tran and Kiela (2026) Single-agent LLMs outperform multi-agent systems at equal budget. https://arxiv.org/pdf/2604.02460
- [V] Gao et al. (2025) Single-agent or multi-agent systems? Why not both? https://arxiv.org/pdf/2505.18286
- [V] Dylan et al. (2026) At equal inference cost, multi-agent structure does not beat a single frozen agent. https://arxiv.org/pdf/2609.04217
- [V] Liu (2026) The more the better? Financial review task. https://arxiv.org/html/2610.27488v1
- [V] Wang et al. (2026) Facts without rules: boundary metadata collapse. https://aclanthology.org/2026.findings-emnlp.422.pdf
- [V] Sun et al. (2026) When "must" becomes "maybe". https://arxiv.org/pdf/2608.24569
- [V] KC and Budathoki (2026) Handoff debt. https://aclanthology.org/2026.emnlp-main.738.pdf
- [V] Chen et al. (2026) Signed but not safe. https://arxiv.org/pdf/2611.07483
- [V] Yang et al. (2026) Agent scaling and diversity. https://arxiv.org/pdf/2602.03794
- [V] Ye et al. (2025) X-MAS. https://arxiv.org/pdf/2505.16997
- [V] Lampinen, Dasgupta et al. (2024) Language models show human-like content effects. https://arxiv.org/pdf/2207.07051
- [M] Search snippet on OOLONG-Real and Chain-of-Agents baseline (unverified). https://arxiv.org/pdf/2605.06639
- [M] Search notes on absence of LLM tests of Geary (a24, c22): absence of evidence from a limited search (scholar APIs returned 429).

**Known soft spots.** Numbers in a04, a25 (quoted from b14 which was opened), Du/Chen/Lin full tables, and Kim beta=-0.236 label are lower confidence (critique.md).

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 4 established claims: 2 confirmed as written, 2 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **A08.09-K02** (reworded: the sources support less). Wang, Li & Liu 2026 (N=134 fifth-graders, three-way interaction with prior knowledge and complexity) is verified and independent, and the CLT group work is largely from the Kirschner/Sweller/Zambrano circle, but 'small N' is not supported: Zambrano et al. 2019 had N=240, and Kirschner et al. 2018 is a theory paper that says nothing about how thin the evidence is; 'no registered replication' is an absence claim. Corrected claim: Evidence for the human collective-working-memory effect comes largely from one research group (Kirschner, Sweller, Zambrano); one independent 2026 study (Wang, Li & Liu, N=134 fifth-graders) partly supports it, with a collaborative advantage only for high prior knowledge under high task complexity; no registered replication was found.
- **A08.09-K18** (reworded: the sources support less). CogniLoad reports task length as the dominant constraint and U-shaped (non-monotone) responses to distractor ratio, not a simple fall with more irrelevant content; ICE shows degradation with context saturation only for Gemini-2.0-Flash (small models were at 0% in all conditions); Lost in the Middle shows position-dependent U-shaped accuracy. Corrected claim: Accuracy falls with longer tasks and with more irrelevant context in some models (CogniLoad task length, ICE context saturation for Gemini-2.0-Flash, Lost in the Middle for mid-context positions), but CogniLoad finds a U-shaped rather than monotone response to distractor ratio, so the shapes differ from human load effects.
- **A08.09-K16** (now single-source: only one opened source, code check).
- **A08.09-K21** (now single-source: only one opened source, code check).
