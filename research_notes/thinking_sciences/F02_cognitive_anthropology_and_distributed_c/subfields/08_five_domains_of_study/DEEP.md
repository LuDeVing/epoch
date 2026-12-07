# Five domains of study: deep document

*Subfield F02.08. Key work: Sutton (2006). Evidence ids (a01-d18) refer to evidence_a-d.jsonl in this folder; claim ids (K01-K20) to claims.jsonl. Related subfields (not repeated here): 01 distributed cognition theory, 03 cognitive offloading, 06 external representations, 07 epistemic actions, 09 extended cognition, 11 transactive memory.*

## 1. What it is

Sutton (2006), "Distributed cognition: Domains and dimensions", Pragmatics & Cognition 14(2), 235-247, is a conceptual review. It gathers research on distributed cognition into an initial taxonomy of overlapping resource types that feed distributed or extended systems. It then adds dimensions for describing the whole system and its parts. The parts couple more or less tightly as systems form and are renegotiated (a01; abstract only; about 230 citations).

The five domains (a02, b18; wording from a secondary summary and memory, not the paper text):
1. External cultural tools, artefacts and symbol systems.
2. Natural environmental resources.
3. Interpersonal and social distribution or scaffolding.
4. Embodied capacities and skills.
5. Internalised cognitive artefacts.

It is a map, not a theory with predictions. There is no experiment and no effect size. We found no study that tests the taxonomy itself (K13, c25). Its value for us is as a checklist: which outside resources does the scaffold give the model, and how tightly are they coupled?

Mapping to an LLM agent (our reading, a02, a19):

| Sutton domain | Agent analogue | Where in our schema |
|---|---|---|
| 1 Cultural tools, symbol systems | code interpreter, calculator, schemas, notation, written trace | O (tool call), working state |
| 2 Natural environment | files, workspace, test runner, retrieval corpus, a game or web world | act/observe steps that run things |
| 3 Social scaffolding | other agents, a human reviewer, a verifier | G9 (no debate), review state |
| 4 Embodied skill | routines learned by practice; probing before committing | stored verified skills; epistemic probes |
| 5 Internalised artefacts | learned notation and prompt patterns used without the page | CoT patterns, operator definitions |

The honest result for this subfield is narrow. The taxonomy is a checklist. The evidence that matters comes from tests of single resources: written traces, interpreters, environments, stored skills, outside checks.

## 2. History and theories in depth

**Hutchins (1995), Cognition in the Wild (a03, b19; secondary or unopened).** Ethnography of fix-taking navigation on a US Navy ship. Bearing takers, plotters and the captain each convert information between forms. No one person navigates; the crew plus instruments does. Hutchins (1995), "How a cockpit remembers its speeds" (a04, not opened): speed memory lives in pilots, speed cards, bugs and instruments. No effect sizes, single settings, no controlled test.

**Kirsh and Maglio (1994) (a05, b26; not opened; timings not verified).** Tetris players rotate falling pieces on screen to see the fit, instead of rotating in the head. These are epistemic actions: they change the world to make thinking cheaper. See subfield 07. Do not cite figures from this folder.

**Clark and Chalmers (1998), The Extended Mind (a06-a08, opened).** Three rotation cases (mental rotation; choice between mental rotation and a button; a neural implant). They say all three are alike in cognition (the parity principle). Otto and his notebook versus Inga and her memory: the notebook plays for Otto the role memory plays for Inga. Coupling conditions: the resource is reliably available, read without re-checking, and present when needed. Occasional loss does not disqualify it, since brains also lapse. These are prose criteria; reliability is a degree with no measure.

**Objections (a09, secondary summary).** Adams and Aizawa (2010): the causal-constitutive fallacy, cognitive bloating, coarse-grained functionalism. Clark (2008): coupling is necessary but not sufficient; being neural is not required. The dispute is philosophical. For the agent only the functional test matters: does adding the resource change measured results (K13)?

**Sutton (2006)** sits after these. It organises the field into five resource domains and offers dimensions so cases can be compared instead of argued as one grand theory. Heersmink (2015) (a27, not opened) proposes graded dimensions of integration: information flow, reliability, durability, trust, procedural and informational transparency, individualisation, transformation. Other frameworks beside Sutton (a02): Zhang and Norman 1994 (three components), Hollan et al. 2000 (three process types), Salomon 1997 (two classes).

**LLM-era framing.**
- CoALA (Sumers et al. 2023/2024; a19, c18): working memory plus long-term stores (procedural, semantic, episodic), an action space of internal actions (read and write memory, reason) and external actions (tools, environment), and a decision loop. Maps cleanly onto Sutton's domains. No benchmark scores.
- Smart, Clowes and Clark (2025), "Digital Andy" (a10, via a secondary table): GPT-3.5 plus retrieval over 58 of Clark's publications. They conclude it is not a genuine extended system, mainly because the application, not the LLM, starts the retrieval loop. By that test our scaffold (program decides) is not "extended" either. A labelling issue, not a performance issue.
- Biempica, Bruner and Poyatos (2026), Human-LLM Cognitive Extension (a20, c01): four units (human alone, AI alone, coupled pair, human after decoupling) and four outcomes (performance gain, complementarity, post-use change, constitutive integration). Their experiment is a simulation with no humans (failure rate 1.1% to 8.4% in a toy task). Preprint.
- "Cognitive Virus" model (c04, 2026): mean-field model of human-LLM coupling, scaffolding versus substitution. Parameters illustrative, nothing fitted. Theory, not evidence.
- Adorni and Grosso (2026) (a26), Yukita et al. (2025) (c06): conceptual. Prompts as cognitive artefacts; plan-delegate-review. No measurements.

## 3. Core findings with exact numbers

Status: established = primary opened and consistent or replicated; contested = conflicting or weak; single = one source.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Five-domain taxonomy is conceptual; no test of it | no experiments; no LLM study found testing the five domains | a01, a02, c25 | contested as a framework |
| Written scratchpad lifts multi-step computation | polynomial evaluation: few-shot 137B direct 8.8% vs scratchpad 20.1%; fine-tuned 8B 31.8% vs 50.7% | Nye 2021 (a12, b01) | established |
| Scratchpad on Python execution tracing | synthetic, 200 programs: 11% vs 26.5% few-shot; 20% vs 41.5% fine-tuned; real MBPP about 5% vs 10% (direct better) | Nye 2021 (a13, b03) | established; fails on realistic programs |
| Scratchpad generalises to longer addition | trained on 1-8 digits; at 9-10 digits direct fails completely, scratchpad degrades less | Nye 2021 (a11, b02) | established |
| CoT helps mostly on symbolic and math tasks | meta-analysis 100+ papers, 20 datasets, 14 models; up to 95% of the MMLU CoT gain from items with an equals sign | Sprague 2025 (b04, c14) | established |
| Symbolic solver beats CoT, even for execution | solver wins on formal-reasoning sets | Sprague 2025 (b05) | established |
| Interpreter beats written arithmetic | GSM8K Codex: PAL 72.0, CoT 65.6, direct 19.7; GSM-HARD (large numbers): PAL 61.5, CoT 20.1, direct 5.0 | Gao 2023 (b06, b07) | established |
| PAL on symbolic tasks | object counting 96.7 (+23.7 over CoT); Repeat Copy +21.8; Date +11.4 | Gao 2023 (b08) | established |
| Program of Thoughts | few-shot: >8% over CoT on GSM8K, AQuA, TabMWP; ~4% SVAMP; ~20% FinQA/ConvFinQA; zero-shot GSM8K 57.0 vs 40.5, AQuA 43.9 vs 31.9, SVAMP 70.8 vs 63.7, TabMWP 66.5 vs 53.5 (avg +12%); AQuA stays ~58%; CoT plus calculator only mild gain | Chen 2023 (d03) | established; not token-matched |
| Toolformer calculator | ASDiv/SVAMP/MAWPS with tools 40.4/29.4/44.0 vs calls disabled 9.6/5.0/9.3 (row map reconstructed); calculator in 97.9% of maths items | Schick 2023 (a16, b09) | established; needs training |
| Act-observe loop in a text world | ALFWorld: ReAct best 71%, Act best 45%, BUTLER 37%; worst ReAct 48%; gain 33-90%, mean 62% over six trials | Yao 2022 (a15) | established |
| Act-observe loop on knowledge QA | HotpotQA EM: Standard 28.7, CoT 29.4, ReAct 27.4, CoT-SC 33.4; Fever: CoT 56.3, ReAct 60.9 | Yao 2022 (a14) | established, mixed; table garbled |
| Tree of Thoughts (probe before commit) | Game of 24 GPT-4: IO 7.3, CoT 4.0, CoT-SC (k=100) 9.0, ToT b=1 45, b=5 74 | Yao 2023 (d17, c19) | single; many more calls |
| Same-model revision with no signal does not help | GPT-3.5 CommonSenseQA 75.8 to 38.1; GPT-4 GSM8K 95.5 to 91.5 to 89.0; with oracle labels GPT-3.5 GSM8K 75.9 to 84.3, CSQA 75.8 to 89.7 | Huang 2024 (b10) | contested vs Reflexion |
| Revision with tool signal helps | ChatGPT AmbigNQ F1: CoT 64.3, SC 65.4, CRITIC 74.9, CRITIC no tool 67.3, oracle 79.9; TriviaQA SC 81.3 vs CRITIC 81.7; TabMWP +20 to +30 | Gou 2024 (d01, d02) | established in direction; not call-matched |
| Reflexion | HumanEval pass@1 91% vs GPT-4 80%; uses an external test signal | Shinn 2023 (c09) | single |
| Persistent verified skill library | Voyager: 63 items in 160 iterations (3.3x); 2.3x distance; iterations to wooden/stone/iron/diamond 6/11/21/102 (diamond 1/3 runs); without library 7/9/29, diamond 0/3; AutoGPT 92/94/135, no diamond | Wang 2023 (a17, a18, c10) | contested (one game, 3 runs) |
| Library on unseen tasks | with library 19/18/21/18 iterations, 3/3 each; without 36/30/27/26 (about 1.4-1.9x slower); AutoGPT with library 1/3, 1/3, 0/3, 2/3 | Wang 2023 (d04) | single |
| Self-verification is the key part | random curriculum -93% items; no self-verification -73%; no library causes late plateau | Wang 2023 (a18, d05) | single |
| Text-only memory (Dynamic Cheatsheet) | GPT-4o Game of 24: 10 baseline, 19 instructions only, 93 and 99 with memory; Claude 3.5 Sonnet AIME 2024: 23.3, 36.7 (no memory), 50.0, 46.7; Claude Game of 24: 12/10/14/14; GPT-4o MMLU-Pro Eng 53.2 to 44.0 | Suzgun 2025 (d06) | contested |
| Small and reasoning models gain little | Haiku AIME 2025: 0.0 to 13.3, mostly instructions; o1 and R1 "minimal or inconsistent" | Suzgun 2025 (d07) | single |
| Cognitive Workspace | reuse 54.5-59.8% vs RAG 0% by construction; efficiency 17-18% at 3.3x operations; Cohen d 23-196 | An 2025 (a25, c02, c03, d08) | no evidence (K11) |
| Experience-following | agents copy retrieved past outputs on similar inputs; strict add-filter 70.95 / 38.67 / 51.00 / 85.40 vs coarse 63.18 / 25.91 / 36.92 / 74.00 across four agents | Xiong 2025 (d09) | single |
| Cognitive tools as scaffold | GPT-4.1 AIME 2024 pass@1 32% without, 53% with | Ebouky 2025 (c07) | single; abstract only |
| Debate vs voting | GSM8K GPT-3.5: SC at 3/6/9 responses 82.5/85.3/88.2; debate at 6/9 83.2/83.0 | Huang 2024 (b11) | established |
| Single agent near best multi-agent | FOLIO-wiki GPT-3.5: single 76.09, MAD 74.13, Debate(3) 75.65, Debate(6) 74.78, CMD(6) 77.39 | Wang 2024 (b12) | established; "close to", not "matches" |
| Written reasoning can be unfaithful | biasing features cut accuracy up to 36% (13 BBH tasks, GPT-3.5, Claude 1.0); larger models less faithful on most tasks | Turpin 2023, Lanham 2023 (b13, c15) | established |
| CoT theory | bounded-depth transformers need super-polynomial size for direct arithmetic; constant size works with CoT | Feng 2023 (b14) | established (theory) |
| Tool overuse | 0.93 unneeded calls per simple query; DPO cut calls 82.8% (ReTool-32B) with ~3% accuracy gain; balanced reward cut turns 66.7% (7B, 5.1 to 1.7) | Zeng 2026 (d14) | single; needs training |
| Prompt gating fails | Reason-then-act: Llama-3.1-8B 79.5 to 31.2; Llama-3.3-70B 83.1 to 47.9; probe AUROC 0.894-0.957; probe cuts calls 38% at -1.7% accuracy | When2Tool 2026 (d15) | established (3 sources, K17) |
| Interface ablation | SWE-bench Lite GPT-4 Turbo: full 18.0; shell-only 11.0; no edit tool 10.3; no linting 15.0; full-file viewer 12.7; no search 15.7; iterative search 12.0; no demonstration 16.3 | Yang 2024 (d18) | single; 2-3 point gaps in noise |
| Jagged frontier field trial | N=758; inside frontier +12.2% tasks, 25.1% faster, >40% quality; outside: correct 84.5% control vs 60% and 70% (avg -19 pp; overview arm -24, GPT only -13); recommendation quality still +1.47 / +1.05 | Dell'Acqua 2023/2026 (d10) | established |
| AI homogenises ideas | similarity higher in AI arms; Centaur/Cyborg styles self-selected | Dell'Acqua (d11) | single |
| AgentDS | 29 teams, 80 participants; AI-only baselines 9th-14th (best 0.510); no human-only arm | AgentDS 2026 (d12) | weak |
| Human offloading harm: education | Bastani: practice +48% (base) / +127% (tutor), exam -17% base, ~0 tutor; ALEKS 3.2M interactions: study time -26.9% college, retention odds -25%; Stromberg: homework +18%, closed-book about -20% (secondary); instructor-designed AI RCT, 7,200 students, 19 universities: benefit | c20, c22, a23, c21 | contested |
| Human offloading harm: EEG | Kosmyna n=54 (18 per group); could not quote own essay 15/18 (LLM) vs 2/18; session 4 n=18 | b15, b16, c08 | contested; small, preprint |
| Survey | Gerlich n=666: AI use vs critical thinking r=-0.49; text also gives -0.68/-0.75 | b17 | weak |
| Sparrow 2011 Google effects | Experiment 1 (Google Stroop) failed in Camerer 2018; Hesselmann 2020 (closer design) no conclusive evidence (BF01 5.07, N=89, secondary); memory experiments 2-4 not re-tested | b20, b21, d13 | contested |
| Camerer 2018 | 13 of 21 replicated; mean effect about half of original | b21 | established (page blocked; figure recalled and consistent) |
| Pen vs laptop | Mueller and Oppenheimer 2014 effect weaker or null in Morehead 2019 (numbers not opened) | b23, b24 | contested |
| Offloading profile | N=97, 564 prompts; heavy-offload cluster n=7 (25.1 prompts, 2% authorship); clarifying cluster n=17 (91% authorship) | c05 | single; exploratory |

## 4. Mechanisms and models

Each mechanism is stated so it can be built as a scaffold step.

**4.1 Written working state (domains 1 and 5).** A fixed-depth transformer cannot compute some multi-step functions in one pass (Feng, b14). Writing intermediate tokens adds serial computation. Build: before answering a symbolic or multi-step item, emit a structured trace (numbered steps, one value per step). Gate it. CoT gain sits on math and symbolic items (up to 95% of MMLU gain on equals-sign items). On knowledge or commonsense items skip it. Do not read the trace as proof of the real cause (G10; Turpin up to -36%).

**4.2 Execution offload (domain 1).** The interpreter computes exactly; the model only writes the program. The gap grows with number size (GSM-HARD 61.5 vs 20.1). Build: for items with arithmetic, tables, counting, dates or small-state search, the model writes code, the harness runs it, and the output is used. The program decides what to run. Limit: small gain on non-computational items (AQuA stays near 58%); token-matched comparison untested (d03).

**4.3 Act-observe loop (domain 2).** Environment feedback replaces guesses with facts. Build: allow actions whose result code can check (run a test, query a corpus, evaluate a candidate). Revision cites the actual output (G2). Boundary: where nothing is checkable (HotpotQA vs CoT), the loop adds nothing and may add error loops.

**4.4 Signal-gated revision (domain 3, the "other" as checker).** A second pass helps only if it receives information the first pass lacked. Build: revise only after a failed test, tool output or retrieval result. Without a signal, spend the call on another independent sample and vote in code (SC 88.2 vs debate 83.0 at 9 responses). Already covered by G1, G2, G9.

**4.5 Verified skill and memory store (domains 1 and 4).** Voyager: store executable code only after a self-check passes; retrieve by similarity; compose. Self-verification mattered most (-73% when removed). Text-only analogue (Dynamic Cheatsheet): store solver snippets and strategies, retrieve on similar items. Large gain only when one reusable solver exists (GPT-4o Game of 24 10 to 99). Risk (Xiong): agents copy stored outputs on similar inputs, so one wrong stored trace spreads; a strict add-filter raised scores (70.95 vs 63.18 on RegAgent). Build: store only items that passed an external check, tag each with its check, delete items whose reuse later failed (a noisy evaluator makes deletion worse). Always compare against a memory-free instructions control.

**4.6 Probe before commit (domain 4 analogue).** A cheap action that reveals information before a costly irreversible one (Kirsh and Maglio's rotation). LLM analogue: expand several partial candidates and score them before committing (Game of 24: CoT 4.0, ToT b=5 74). Build: on search-like items, generate 3 partial moves, score each by code or a cheap check, keep the best. Cost is many calls, so budget it (G12).

**4.7 Tool-or-think gate (Risko and Gilbert, b25).** Humans offload when effort is high and the tool is reliable. LLMs overuse tools (0.93 unneeded calls per easy query) and cannot judge their own boundary. Prompt gating fails (79.5 to 31.2). Trained or hidden-state gates work but need open weights. Build for a closed API: an external rule on item features (number of digits, table present, exact count asked) decides call versus compute. Thresholds untested.

**4.8 Coupling grading (Heersmink, Clark and Chalmers).** Give each scaffold part three flags: always available, read without re-checking, reliability measured. Never trust a stored note without its check; an unflagged note is a hint.

**4.9 Measuring the right system (Biempica et al.).** Report model alone, model plus scaffold, scaffold components alone (code selection without model), and the scaffold minus one part. Without this, gain cannot be attributed.

## 5. What holds up

**Holds up.**
- Written trace helps on symbolic and multi-step items (Nye; Sprague meta-analysis of 100+ papers; Feng theory). Not on knowledge items.
- Executable offload beats written arithmetic, most on large numbers (PAL, PoT, Toolformer calculator).
- Revision works only with an outside signal (Huang, CRITIC and Reflexion agree once the signal is accounted for).
- Debate does not beat self-consistency at equal calls (Huang, Wang 2024).
- Written reasoning is not a reliable record of the cause (Turpin, Lanham).
- Jagged frontier: AI help raises output inside the frontier and cuts correctness outside it (Dell'Acqua, N=758, primary opened).

**Fragile or failed.**
- Sparrow 2011: Google Stroop failed in Camerer 2018 (13 of 21 replicated) and in a closer replication (Hesselmann 2020). Pen vs laptop is small and unreliable. Ward 2017 smartphone effect: later nulls (recalled, not opened). Treat lab-priming offloading effects as weak priors.
- Cognitive Workspace: no accuracy measured; effect sizes are artefacts of a zero-variance control.
- Gerlich: correlational, inconsistent r values.
- Kosmyna EEG: tiny cells, preprint.
- Dynamic Cheatsheet: AIME 2024 has 30 items (one item = 3.3 points), single run, no CIs; much of the gain is from memory-free instructions.
- Voyager: one game, 3 runs per condition, GPT-4 only.
- SWE-agent ablations: single run, 300 tasks; 2-3 point gaps are noise.

**Moderators.** Task type (symbolic vs knowledge) governs CoT value. Number size governs offload value. Model size governs memory value (small and reasoning models gain little from self-curated stores). A checkable signal governs revision and environment value. Design governs human harm: unguarded GPT lowered exam scores (-17%); a guardrailed tutor about 0 (Bastani); instructor-designed tools helped in a 7,200-student trial; brain-first then LLM re-engaged networks (Kosmyna).

**Worked.** Interpreter execution; scratchpads for arithmetic; tool signals in revision; a verified skill store with self-verification; a strict add-filter on memory; trained or probed tool gating; guardrailed human tutors.
**Did not work.** Same-model revision without a signal; debate over voting; prompt-only tool gating; storing unverified outputs; trusting the written trace.

## 6. Language models

- **Arithmetic.** Codex CoT 65.6 falls to 20.1 on large numbers; PAL 72.0 falls to 61.5. A 41-point gap on the hard variant (b06, b07).
- **Written scratchpad.** Fine-tuned 8B polynomial evaluation 31.8 to 50.7 (+18.9). Few-shot 137B 8.8 to 20.1. Models trained on 1-8 digits fail at 9-10 digits without it (a11, a12).
- **Zero-shot PoT vs CoT.** GSM8K +16.5 points (57.0 vs 40.5), AQuA +12.0, SVAMP +7.1, TabMWP +13.0 (d03).
- **Environment.** ALFWorld ReAct 71 vs Act 45; HotpotQA ReAct 27.4 vs CoT 29.4 (a14, a15).
- **Cognitive tools, no training.** GPT-4.1 AIME 2024 32 to 53 with modular reasoning operations as tools (c07, abstract only).
- **Revision.** No signal: GPT-3.5 CSQA 75.8 to 38.1. With tools: AmbigNQ F1 +7.6 over CRITIC-without-tool and +9.5 over SC (d01). TabMWP +20 to +30 with interpreter (d02).
- **Memory.** Voyager 1.4-1.9x faster on unseen tasks; GPT-4o Game of 24 10 to 99 from one stored solver; Claude AIME 2024 36.7 (instructions only) to 50.0 (memory). Reasoning and small models: minimal gain.
- **Social.** Debate 83.0 vs SC 88.2 at 9 responses; single agent 76.09 vs MAD 74.13 (FOLIO-wiki).
- **Faithfulness.** Biasing features cut accuracy up to 36% without being mentioned in the reasoning (Turpin); larger models less faithful on most tasks (Lanham). Both used 2023 models.
- **Tool judgement.** 0.93 unneeded calls per easy query. Prompt gate 79.5 to 31.2. Probe gate -38% calls at -1.7% accuracy.
- **Interface.** SWE-agent 18.0 vs shell-only 11.0, no edit tool 10.3.
- **Ceilings.** Illusion of Thinking (c16): reasoning models beat standard ones only at medium complexity; all collapse at high. Later work disputes the setup.
- **Field.** Inside the frontier AI users were faster and better; outside, 19 points less correct (d10). AgentDS AI-only baselines placed 9th-14th of 29 (d12).

Gaps: no LLM study of Sutton's taxonomy; no LLM test of Tetris-style embodied epistemic action; no honest active-memory vs RAG vs MemGPT benchmark; most numbers are from 2022-2024 models.

## 7. What our agent should take

### Add now (established)

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| Exact arithmetic, tables, counting and dates go to executed code, not written text. Program decides, model writes the program. | O (tool call), G3, G5 | [E] | b06, b07, b08, d03, a16, b05 (K02) |
| Written trace only on symbolic or multi-step items; skip on knowledge or commonsense. | S reasoning; G11 | [E] | b04, c14, a12, b14 (K01) |
| Revise only from a real external signal (test output, tool result, retrieval). No same-model revision without it; spend the call on another sample. | G1, G2, G5 | [E] | b10, d01, d02, c09 (K05, K15) |
| No debate or role-split discussion; vote in code. | G9, section 4b | [E] | b11, b12 (K06) |
| Do not read the written trace as evidence of cause. | G10 | [E] | b13, c15 (K07) |
| Gate tool calls with an external rule on item features, not a prompt asking the model whether to call. | O | [E] | d14, d15, d16 (K17) |
| Report which system is measured (model alone, model plus scaffold, parts) in every bench table. | G7 | [E] as method | a20, d10 |
| Do not use Cognitive Workspace as a design basis. | memory | [E] (no evidence) | d08 (K11) |

Most already exist in the schema (G1, G2, G5, G9, G10, G11). New: the explicit item-type gate for execution offload and trace writing, and the external tool-call gate.

### Test first

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| Executor vs written CoT at equal tokens, by item type and number size | O, S0 gate | [S] token match untested | d03, b06 (K02) |
| Signal-gated revision vs one more SC sample at equal calls, per signal | G2, O | [S] | d01, d02 (K15) |
| Verified skill and solver store on a held-out stream; strict add-filter vs add-all; instructions-only control | memory | [C] | a17, d04-d07, d09 (K04, K16) |
| Probe-before-commit (3 candidates scored by check) at equal tokens | O (probe) | [S] | d17 (K14, K18) |
| External-rule tool gate vs always-call vs never-call | O | [C] | d14-d16, b25 (K10) |
| Ablate one scaffold resource at a time | scaffold design | [S] | d18 (K19) |
| Does copying a cached answer hurt on novel variants? | memory | [S] | d09, c20 (K08) |
| Draft-before-retrieval ordering | S order | [C] human-only | b16 |
| Coupling tags on stored notes | memory | [S] theory | a08, a27 |

## 8. Concrete tests on our bench

All arms at equal total tokens (setup and tool output included). Same items and seeds. Report model alone, model plus scaffold, and parts separately.

| # | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 | Arithmetic and table word problems, normal and enlarged numbers, plus non-computational items | written CoT; code executor; CoT plus vote | exact-match accuracy by type and number size | executor +10 to +40 points on large numbers; about 0 on non-computational (b06, d03) |
| T2 | Items with a checker (code with tests, table QA) and without (commonsense) | +1 SC sample; revise with checker output; same-model revise, no signal | accuracy at equal calls; right-to-wrong rate | revise-with-signal > +1 SC on checkable items; no-signal revise <= SC, harm up on commonsense (b10, d01) |
| T3 | Streams of 30+ related items per class, with a reusable solver (Game of 24, equation balancing) and without | no memory; instructions only; verified store; add-all store; store seeded with 20% wrong traces | held-out accuracy; wrong-trace copy rate | verified > instructions-only only where a solver exists; seeded store copies errors (d06, d09) |
| T4 | Search-like items (Game of 24, small planning) | single CoT; 3 SC samples; 3-way probe scored by code then commit | accuracy | probe > SC on search items; none on knowledge items (d17) |
| T5 | Mixed items by digits, tables, counting | always call; never; prompt gate; external rule | accuracy and tool calls | rule matches always-call with fewer calls; prompt gate loses accuracy (d14, d15) |
| T6 | Fixed 50-item mixed set | full scaffold minus one part (executor, checker, memory, trace, probe), 3 seeds | drop per part with CI | rank parts; expect executor and checker largest (d18) |
| T7 | Variants (changed numbers or one changed condition) of items in a cached store | copy cached solution; re-derive and check; no store | accuracy on variants | copying fails on changed items (d09) |
| T8 | Same items with trace corrupted or truncated | original vs corrupted trace vs no trace | answer-change rate | reliance varies by item type (b13, K07) |

## 9. What does not transfer, and why

- **Human offloading harm (Bastani, Kosmyna, Gerlich, ALEKS).** About human learning and memory after tool use. Our agent has no run-time weight change. The analogue (copying cached answers) is T7. The lab priming result behind the worry (Sparrow) failed to replicate.
- **Presence-of-tool costs (Ward 2017), pen vs laptop.** Human attention effects; weak or null in later work.
- **Embodied skill as body.** An LLM has no sensorimotor loop. Only analogues transfer (verified skill store, probe before commit).
- **Natural environment as nature.** Ours is files, tests and retrieval. Only checkable parts count.
- **Social scaffolding with equal peers.** Debate does not beat voting (G9); samples from one model are not independent (G4). What transfers is the "other" as checker, not as partner.
- **Voyager's Minecraft numbers.** The library is executable and checkable. Text reasoning items lack that unless we store solver code.
- **Training-based results (Toolformer, DPO and RL tool gating, probes).** Need weights; not usable through a closed API.
- **Ethnography (Hutchins) and parity arguments.** No effect sizes; they justify a viewpoint, not a design.
- **Cognitive Workspace, Cognitive Virus.** No usable evidence.
- **Consultant field results (Dell'Acqua).** One firm, one 2023 model, tasks built so AI would fail outside the frontier. The lesson (verify against raw data) transfers; the sizes do not.

## 10. Open questions

1. Does an executor beat written CoT at equal tokens, and for which item types (GAP 1)? PoT was never token-matched.
2. Per-signal gain of revision over self-consistency at equal calls (GAP 2).
3. Does a verified store help a text-only reasoning agent on held-out items, and is self-verification the active part (GAP 3)?
4. Honest benchmark of active memory vs plain RAG vs MemGPT (GAP 4).
5. Reliability-gated tool-use rules for a closed-API scaffold (GAP 5).
6. Riedl and Weidmann synergy primary study not found (K20).
7. Per-study Camerer 2018 numbers for Sparrow; Sparrow memory experiments 2-4 not re-tested (GAP 7).
8. Any LLM study of embodied skill or Tetris-style epistemic action (GAP 8).
9. Does copying cached answers hurt transfer to novel variants (GAP 9)?
10. Does ablating a Sutton domain change agent results as the taxonomy predicts (GAP 10)? Closest is SWE-agent interface ablation.
11. Do 2022-2024 results (Huang, Turpin, Lanham, PAL) hold on current reasoning models?
12. Primary texts not opened: Sutton 2006 full paper, Hutchins 1995, Kirsh and Maglio 1994, Sparrow 2011, Camerer 2018, Bastani 2025.

## 11. Sources

[V] opened (full text or abstract page this session); [M] snippet, secondary or memory only.

- [V, abstract only] Sutton (2006) Distributed cognition: Domains and dimensions. https://researchers.mq.edu.au/en/publications/distributed-cognition-domains-and-dimensions/
- [M] Sutton (2006), publisher page. https://www.tandfonline.com/doi/abs/10.1080/09515080600689187
- [V, secondary] Wikipedia: Distributed cognition. https://en.wikipedia.org/wiki/Distributed_cognition
- [V, secondary] Wikipedia: Extended mind thesis. https://en.wikipedia.org/wiki/Extended_mind_thesis
- [M] Hutchins (1995) How a cockpit remembers its speeds. https://onlinelibrary.wiley.com/doi/10.1207/s15516709cog1903_1
- [M] Hutchins (1995) Cognition in the Wild. https://mitpress.mit.edu/9780262581462/
- [M] Kirsh and Maglio (1994). https://onlinelibrary.wiley.com/doi/10.1207/s15516709cog1804_1
- [V] Clark and Chalmers (1998) The Extended Mind (PDF). https://www.alice.id.tue.nl/references/clark-chalmers-1998.pdf
- [M] Clark and Chalmers (1998), DOI. https://doi.org/10.1093/analys/58.1.7
- [M] Heersmink (2015). https://link.springer.com/article/10.1007/s11097-014-9355-1
- [V] Nye et al. (2021) Scratchpads. https://arxiv.org/abs/2112.00114
- [V] Yao et al. (2022) ReAct. https://arxiv.org/abs/2210.03629
- [V] Schick et al. (2023) Toolformer. https://arxiv.org/abs/2302.04761
- [V] Wang et al. (2023) Voyager. https://arxiv.org/abs/2305.16291
- [V] Sumers et al. (2023) CoALA. https://arxiv.org/abs/2309.02427
- [V] Biempica, Bruner and Poyatos (2026) HLCE; also the secondhand source for Smart et al., Riedl and Weidmann, Stromberg et al. https://arxiv.org/abs/2611.24149
- [V] An (2025) Cognitive Workspace. https://arxiv.org/abs/2508.13171 and https://arxiv.org/html/2508.13171
- [V] Adorni and Grosso (2026). https://arxiv.org/abs/2611.23106
- [V] Sprague et al. (2025) To CoT or not to CoT. https://arxiv.org/abs/2409.12183
- [V] Gao et al. (2023) PAL. https://arxiv.org/abs/2211.10435
- [V] Huang et al. (2024) LLMs cannot self-correct reasoning yet. https://arxiv.org/abs/2310.01798
- [V] Wang et al. (2024) Multi-agent discussion. https://arxiv.org/abs/2402.18272
- [V] Lanham et al. (2023) Faithfulness. https://arxiv.org/abs/2307.13702
- [V] Turpin et al. (2023). https://arxiv.org/abs/2305.04388
- [V] Feng et al. (2023) CoT theory. https://arxiv.org/abs/2305.15408
- [V] Kosmyna et al. (2025) Your brain on ChatGPT. https://arxiv.org/abs/2506.08872
- [V] Gerlich (2025) AI tools in society. https://www.mdpi.com/2075-4698/15/1/6
- [M] Sparrow, Liu and Wegner (2011). https://www.science.org/doi/10.1126/science.1207745
- [M] Camerer et al. (2018). https://www.nature.com/articles/s41562-018-0399-z
- [M] Ward et al. (2017). https://www.journals.uchicago.edu/doi/10.1086/691462
- [M] Mueller and Oppenheimer (2014). https://journals.sagepub.com/doi/10.1177/0956797614524581
- [M] Morehead, Dunlosky and Rawson (2019). https://link.springer.com/article/10.1007/s10648-019-09468-2
- [M] Risko and Gilbert (2016). https://doi.org/10.1016/j.tics.2016.07.002
- [M] Henkel (2014). https://doi.org/10.1177/0956797613506438
- [V] Cognitive Virus (2026). https://arxiv.org/html/2609.03344
- [V] Profiling cognitive offloading in synthesis writing (2026). https://arxiv.org/html/2606.10434
- [V] Yukita, Miller and Mackenzie (2025). https://arxiv.org/abs/2505.16254
- [V, abstract] Ebouky et al. (2025) Cognitive tools. https://arxiv.org/abs/2506.12115
- [V, abstract] Shinn et al. (2023) Reflexion. https://arxiv.org/abs/2303.11366
- [V, abstract] Packer et al. (2023) MemGPT. https://arxiv.org/abs/2310.08560
- [V, abstract] Wei et al. (2022) CoT. https://arxiv.org/abs/2201.11903
- [V, abstract] Shojaee et al. (2025) Illusion of Thinking. https://arxiv.org/abs/2506.06941
- [V, abstract] Park et al. (2023) Generative Agents. https://arxiv.org/abs/2304.03442
- [V] Yao et al. (2023) Tree of Thoughts. https://arxiv.org/abs/2305.10601
- [M] Bastani et al. (2025) PNAS. https://www.pnas.org/doi/10.1073/pnas.2422633122
- [V, abstract] Instructor-designed AI RCT (2026). https://arxiv.org/abs/2611.19099
- [V, abstract] Faster Completion, Less Learning (2026). https://arxiv.org/abs/2605.21629
- [V] Gou et al. (2024) CRITIC. https://arxiv.org/abs/2305.11738
- [V] Chen et al. (2023) Program of Thoughts. https://arxiv.org/abs/2211.12588
- [V] Suzgun et al. (2025) Dynamic Cheatsheet. https://arxiv.org/abs/2504.07952
- [V] Xiong et al. (2025) Memory management and experience-following. https://arxiv.org/abs/2505.16067
- [V] Dell'Acqua et al. (2023) Jagged frontier. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4573321
- [V] AgentDS (2026). https://arxiv.org/abs/2603.19005
- [V, abstract only] Hesselmann (2020) Google Stroop replication. https://peerj.com/articles/10325/
- [V] Zeng et al. (2026) Tool-Overuse Illusion. https://arxiv.org/abs/2604.19749
- [V] When2Tool / Probe&Prefill (2026). https://arxiv.org/abs/2605.09252
- [V, abstract] Qian et al. (2025) SMART. https://arxiv.org/abs/2502.11435
- [V] Yang et al. (2024) SWE-agent. https://arxiv.org/abs/2405.15793

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 8 established claims: 7 confirmed as written, 1 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **F02.08-K15** (number corrected). CRITIC paper Table 2: TabMWP gain with interpreter is +14.0 (ChatGPT), +16 (LLaMA-2-70B), +23.0 (davinci-003), not +20 to +30 (+30.4 is the oracle-gated row); CRITIC w/o Tool still gains +20.3 on TabMWP (davinci), so 'needs an external signal' does not hold on TabMWP; GSM8K +2.1 to +5.7 is fine. Corrected claim: Execute-and-revise with interpreter feedback helps most on table and symbolic tasks (CRITIC TabMWP +14 to +23 over PoT across ChatGPT, LLaMA-2-70B and text-davinci-003; GSM8K +2 to +6); without tool feedback gains on GSM8K/SVAMP vanish or turn negative for text-davinci-003, though TabMWP still gains about +20 there; oracle-gated revision (TabMWP up to +30) beats ungated revision, but an oracle is not a practical checker.
- **F02.08-K03** (now single-source: only one opened source, code check).
