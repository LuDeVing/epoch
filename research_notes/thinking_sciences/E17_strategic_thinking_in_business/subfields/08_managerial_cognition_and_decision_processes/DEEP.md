# Managerial cognition and decision processes: deep document

*Subfield E17.08. Built from evidence_a-d.jsonl (a01-a25, b01-b32, c01-c29+, d01-d17), claims.jsonl (K01-K32) and critique.md in this folder. Evidence ids are the ids in the evidence files. Note: claims K23-K32 cite d-ids shifted by one for late lines (K25 cites d15 for the Kolev meta-analysis, but it is d14 in evidence_d.jsonl; Schwenk is d15, Hills d16, Kim d17, Lee d12, Mao d13). This document uses the evidence-file ids.*

*Honest scope: the human half of the field (Walsh, cognitive maps, Hodgkinson framing, Tripsas and Gavetti, Dean and Sharfman, Eisenhardt and Zbaracki) was NOT opened. Publisher pages returned 403 and the search budget ran out. Solid parts: Eisenhardt 1989 text, the Clark and Collins test, Shepherd et al. 2019, and a 2024-2026 set of LLM studies. The field is background only for our schema.*

## 1. What it is

Managerial cognition asks how managers think when they make strategic decisions. Two linked questions.

1. **Mental models.** Managers hold simplified knowledge structures (schemas, cognitive maps, industry beliefs). These decide what they notice, how they frame a problem and which options they see. When the world changes the model can become a trap. The classic case is Polaroid in digital imaging (a10, snippet only).
2. **Decision process.** Is a strategic decision a rational, comprehensive analysis? Or is it shaped by politics, power, intuition and bounded attention? Three schools exist: rational/comprehensive, incremental/bounded, political (a13, a07).

Why it matters for our agent: little directly. Our agent is one scaffolded model that solves problems with checks. But two things transfer. First, managerial vignettes (escalation, anchoring, framing, newsvendor, resource allocation) are now standard bias benchmarks for LLMs. Second, the human work on groups, dissent and politics, and the new LLM work on debate, tell us when multi-agent designs help or hurt. Our schema already has G9 (no debate) and G4 (samples are not independent). This document mostly tests those against new evidence.

## 2. History and theories in depth

**Behavioral theory of the firm (1959-1963).** Cyert, March and colleagues modelled managers as satisficers with sequential attention to goals and problem-driven search, written as simulation programs (c30, from memory). Related: cognitive maps as directed causal graphs of a manager's beliefs with computable cycles and centrality (Axelrod 1976, Eden; c31); ORGAHEAD agent models of firms that adapt by annealing and learning (Carley; c32). None opened.

**Rational versus political (1970s-80s).** Older views as cited by Eisenhardt: comprehensiveness slows decisions (Fredrickson and Mitchell 1984); centralised power speeds them (Vroom and Yetton 1973); conflict slows them (Mintzberg et al. 1976, 25 decisions; Hickson et al. 1986) (a06, second-hand). Eisenhardt and Zbaracki (1992) sorted the field into rational/bounded, politics/power and garbage-can views (a13, not opened).

**Eisenhardt 1989 (a01-a05).** Eight microcomputer firms (1984-85), every top-team member interviewed, one decision per firm (two at Omicron and Triumph), inductive theory building.
- Fast teams used MORE information, but real-time operating and competitor data, not forecasts.
- Fast teams held several options open and compared them side by side. Zap ran alliance, IPO and bank loan in parallel and closed in 3 months, switching to its second-choice partner when the first left. Alpha and Presidential spent 9 months on single options.
- Centralisation did not predict speed. A two-tier advice process (ask all, lean on one or two counselors) looked fast. All fast teams used "consensus with qualification".
- Fast teams tied each decision to other decisions and to tactical plans.
- Mean strategic decision: 14 months (slow) vs 2.8 months (fast). The author calls the performance link "tenuous".

**Mental models and inertia (1990s-2000s).** Walsh 1995 is the founding review (a12). Tripsas and Gavetti 2000 tie Polaroid's failure to executive beliefs (a10). Hodgkinson et al. 1999 test positive versus negative framing of strategic problems with managers (a24). No effect sizes were read for any of these. This is the biggest hole.

**Process-performance tests (1990s-2020s).** Dean and Sharfman 1996 (a25, pointer only). Elbanna and Child 2007 (Egypt; rationality +0.44 with effectiveness, politics -0.33; b31, snippet). Schwenk 1990 meta-analysis of devil's advocacy and dialectical inquiry (d15, snippet). Samba et al. 2020 on comprehensiveness (k=37) and the Miller and McKee 2020 rebuttal (b13, b14, abstracts). Kolev et al. 2025 on decision speed (d14, snippet).

**LLM turn (2023-2026).** Four streams. (1) Bias benchmarks on managerial vignettes (Malberg, Echterhoff, Kraishan, Barkett). (2) Replications of behavioral-strategy experiments with LLM participants (Albert and Billinger, Puranam et al., Liu et al.). (3) Agent benchmarks that put a model in a manager seat (CEO-Bench, CFO benchmark, CoffeeBench, EnterpriseBench). (4) Debate and dissent studies in general QA that connect back to the "assigned dissent" debate in management theory.

## 3. Core findings with exact numbers

Status: E established (two or more independent sources, opened), S single-source, C contested, H human-only, O older models only.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Fast strategic decisions use real-time data and parallel options | 14 vs 2.8 months; 8 firms | Eisenhardt 1989 (a01-a03) | S theory; partly replicated (H) |
| Large-sample test of the fast-decision theory | N=66 firms; 3 of 5 tactics held; real-time info beta .417; simultaneous alternatives .324; integration .251; R2 .769 | Clark and Collins (a07-a09) | E for 2 tactics; counselor and consensus-with-qualification not supported (C) (H) |
| Decision speed and performance | r=.21 (31 samples, N=17,975, CI .12-.29, I2=96); objective r=.05 (CI -.01 to .11); subjective r=.45 | Kolev et al. 2025 (d14, snippet) | S |
| Politics lower decision quality | beta -0.26 (p=.01), r=-.30; N=117 UK firms | Shepherd et al. 2019 (b01) | E with Egypt data (b31) (H) |
| Procedural rationality helps | r=.32 (p<.01); rationality x politics r=-.20 | b02 | E (H) |
| Behavioral integration cushions politics | interaction beta .29 (p=.01), dR2 .05; r=.38 with quality | b03 | S (H) |
| Power decentralisation cushions politics | beta .19 (p=.04), dR2 .03 | b04 | S (H) |
| Cognitive consensus does not cushion politics | beta .10 (p=.26); alone r=.32 | b05 | S (H), null |
| Rationality matters more in crises | direction only | Elbanna and Child via b09 | C (H) |
| Comprehensiveness and outcomes depend on the measure | k=37; positive mainly with subjective outcomes; disputed | b13, b14 | C (abstract only) |
| LLMs show many biases | 30 biases, 20 models, 30,000 tests; mean score 0.13; information 0.54, framing 0.41, anchoring 0.39, loss aversion 0.33, hindsight 0.33 | Malberg (b27, c05, c06) | E (2024 models) (O) |
| Bias direction differs from humans | status quo -0.42, disposition -0.69, escalation 0.07 (Malberg); anchoring d=1.89, framing -0.336 d=-2.35 (Kraishan, 7 models, 2025) | c06, c09 | E for anchoring; C for framing, loss aversion |
| Extra thinking does not remove bias | reasoning minus sibling +0.031, t(29)=1.45, p=.157; 12,350 calls | Kraishan (c07, c08) | S |
| Restate-numbers line lowers anchoring | pooled -0.015 (CI -0.026 to -0.004); item p=.057; sign test 5/5, p=.063; 5 of 7 models | c10 | S, not significant |
| A lone LLM does not escalate like humans | $4.65M (SD .88) vs $5.18M (SD 1.08) after failure, d=-0.54; outcome eta_p2=.894, responsibility .002; N=2,000 | Barkett (c01, b21) | E with Malberg 0.07 |
| LLM advisor never backs escalation | 0% after failure; 5.6% after good news; shift plan 85.8% after good news, 12.6% after bad; overall 26.0% | c02, b22 | S |
| Peer pairs escalate, hierarchy less | 99.2% (249/251) vs 46.2% (115/249); chi2=174.77, V=.591 | c03, b23 | S (o4-mini only) |
| Identity-threat story drives escalation | 68.95% to failing unit (SD 9.46); 97.45% high escalation; d=2.00 | c04, b24 | S, extreme setup |
| Newsvendor pull-to-center and over-ordering | low-margin optimum 75: GPT-4 +100.25, GPT-4o +93.89, LLaMA-8B +83.45, humans +59.06 | Liu et al. (b25, a19) | S (O) |
| Formula fixed GPT-4o, not GPT-4 | GPT-4 slope +1.191 with formula; risk-neutral GPT-4o -0.05% to +0.11%; LLaMA-8B up to -10.95% | b26, a19 | S (O) |
| LLM agents repeat human search on NK landscapes | active search about 20% at trial 24; K=9 agents stop earlier; 69 LLM vs 69 human runs | Albert and Billinger (a14, a15) | S (quasi-replication) |
| Analogy with a hint | humans solve factory 8.7% (4/46), HR 37% (17/46); original 29% unhinted, 50% hinted; GPT-4 15/15 analogies with hint, 1/15 without | Puranam et al. (a16, a17) | S |
| LLMs rank startups better than managers | rho: Gemini 2.5 Pro .74; GPT-5 family .67-.71; best human .45; crowd of 346 managers .19; 30 projects | Csaszar, Peterson, Wilde (c13) | S |
| Ensembles did not help | best human + Gemini .67 (< .74); Gemini + GPT-5 Mini .77 (+.03, ns) | c14 | S |
| LLM-rewritten plans score higher with investors | +0.14 SD (p<.001); LLM-VC r=.52; ICC .51 vs .25 between VCs; 250 evaluators; 10 plans | Csaszar, Ketkar, Kim (b18, b19) | S (one paper, GPT-3.5) |
| LLM games: rigid, more cooperative | PD cooperation 33.3% vs 9.2% one-shot; LLM 38.4% to 37.8% vs human 27.4% to 37.6% as continuation rises | Zheng et al. (a21, b29) with a22, a23 | E (3 papers) |
| Long-horizon firm agents fail | CFO sim: 15.4% of trials survive 132 months; human 60%; best agent score $34.7M vs human $476.7M | Han et al. (c22) | S |
| Agent method ranking flips by backbone | consulting score: DeepSeek GEPA 8.28 vs CoT 7.12; Self-Refine 6.38-6.47 and Reflexion 6.61-6.75 below CoT | EnterpriseBench (c20) | S, budgets unmatched |
| Detect-and-rewrite cuts injected-cue bias | gpt-4o FOMC .365 to .030; llama-8B .3805 to .1570; self-help on gpt-4o already .0625 | SACD (d01-d03) | S, cost unmatched |
| Peer debate does not beat self-correction | 2.1-3.4x tokens; GSM Qwen debate 58.8 vs self 61.0; 3 of 6 cells worse | Cost of Consensus (d04, d05) with Hao (d09) | E |
| Authority judge halves collapse | DCR 81.71% to 41.27%; CSQA 83.62 to 86.65 | Yao et al. (d06) | S |
| Assigned dissent changes tone, not answer | strong agreement 70.7-96.3% vs 9.5-19.3%; option unchanged in 92.2-96.6% of endpoints | Qian (d07, d08) | S |
| Much LLM conformity is repetition | 66.5% harmful flips with no source vs 10.3% plain re-ask; 37% of changes with no peers; wrong-peer adoption GPT-4o 64.4-78.2% vs DeepSeek-V4-Flash 11.8-23.8% | Hu and Qu (d11); Hao (d09, d10) | E |
| LLM devil's advocate in human groups | N=48, satisfaction up; safety and quality not significant | Lee et al. (d12) | S |

## 4. Mechanisms and models

Written so an engineer could build or test them.

**M1. Fast closure by breadth, not depth (Eisenhardt).**
- Keep 2-4 options alive at once. Score them side by side on the same live facts. Drop one only when it clearly loses. Keep the runner-up as fallback.
- Why it speeds: comparison raises confidence to act and lowers lock-in (a03). Clark and Collins found the effect passes through faster cognitive processing and confidence (a08).
- Caveat: speed is weakly tied to quality on objective measures (r=.05; d14).
- Schema map: this is S3 (several isolated attempts) plus S7 (code selects). Only "live data over forecasts" is new.

**M2. Political versus procedural process (Dean and Sharfman; Shepherd).**
- Decision quality = f(procedural rationality up, politics down). Politics is damped by behavioral integration (+0.29) and power decentralisation (+0.19). Shared mental models did not damp it (b05).
- Engineering reading: "politics" is any sub-agent pushing its own agenda. The mitigators are information sharing and joint problem solving, not agreement.

**M3. Escalation of commitment (Staw, Sleesman).**
- Human drivers: sunk cost, personal responsibility, self-efficacy, group identity (strongest; b16, secondary source).
- LLM measure: 2x2 (responsibility x outcome) capital allocation. Outcome drives allocation (eta_p2 .894), responsibility does not (.002) (c01).
- Social trigger in LLMs: peer deliberation gives 99.2% escalation vs 46.2% in a hierarchy (c03). Hypothesis: identical models reinforce a shared stance. This fits the repetition account (d11).

**M4. Conformity is mostly repetition (Hu and Qu; Hao).**
- Design: (a) plain re-ask, (b) wrong answer shown with no source, (c) same answer with a peer or expert label.
- Result: (b) flips 66.5% of correct answers; (a) 10.3%; (c) with strongest expert-panel framing 79.4%, only +12.9 points over (b) (d11).
- Rule: any claim about a social effect in agents needs the no-source control.

**M5. Detect-and-rewrite debiasing (SACD, d01).**
- Loop of up to 3 rounds: find the bias in the prompt, analyse it, rewrite the prompt without it, answer the rewrite.
- Works on explicit one-line cues. Does not address bias internal to the model. Code could do the cue removal with no model call, which matches our S1 input hygiene.

**M6. Separate belief from choice (a22).**
- Models give good best responses to a stated belief but are weaker at forming the belief. Log a belief slot about the other party, then compute the choice from it.

**M7. Newsvendor and tools.**
- Optimal order is the demand quantile at the critical ratio. LLMs pull toward the mean and chase the last demand (GPT-4o moved toward last demand 82.5% after the smallest errors and 100% after the largest; humans left orders unchanged over 60% of the time; b26). A formula fixed GPT-4o, not GPT-4.

**M8. Authority critic versus flat panel (d06).**
- Flat: agents revise from each other. Centralised: a judge sees the exchange and decides. The judge halves collapse. This supports a selector that sits above the agents, not agents that argue.

## 5. What holds up

**Replications of the human theory.**
- Eisenhardt 1989 vs Clark and Collins: real-time information (beta .417) and simultaneous alternatives (.324) held. Counselor tie-breaker and consensus-with-qualification did not. Smooth group process did not predict speed. 3 of 5 tactics held (a07-a09). Judge and Miller 1991 (n=32) gave "mixed results" as reported (a09).
- Politics hurts: Shepherd (beta -.26) and Elbanna and Child (r=-.33, snippet) point the same way. Cognitive consensus not buffering politics surprised the authors (b05).
- Meta-analyses: decision speed r=.21 overall but .05 on objective outcomes, I2=96 (d14, snippet). Comprehensiveness: positive with subjective outcomes, disputed (b13, b14). Same pattern in both: effects look large with self-rated performance and shrink with objective measures. This is method variance.

**Moderators that conflict (b09-b12).** Uncertainty: Eisenhardt says fast, non-incremental wins in high velocity; Papadakis et al. 1998 and Elbanna and Child 2007b found no moderation. Centralisation: Shrivastava and Grant 1985 and Miller 1987 link structure to more rational, less political processes; Eisenhardt found the opposite. Culture: mixed. Crisis: rationality helps more in crises (Egypt sample).

**Nulls.** Cognitive consensus (b05). Counselor and consensus-with-qualification (a09). Intuition: the one prior test of "intuition hurts" found no support; Khatri and Ng 2000 found positive links in some industries (b07).

**LLM replications.**
- Escalation: Staw's human result did not replicate in a single LLM (c01: 4.65 vs 5.18, reversed), nor in Malberg (0.07) or Kraishan (M -0.070, not significant) (c06, c09). It returns with peer pairs (99.2%) or a heavy identity story (97.45%).
- Anchoring is the one bias that points the human way everywhere (Kraishan d=1.89; Malberg 0.39).
- Framing, loss aversion, status quo: Malberg (2024 models) framing +0.41, loss aversion +0.33; Kraishan (2025 models) framing -0.336, loss aversion -0.586. The authors cannot say if the cause is newer models, temperature 1.0 or item choice (c09).
- Thinking budget: extra tokens did not lower bias (c08); model size did not predict bias (b27). Neither tests a scaffold.
- NK search: quasi-replication only, one model, agents stop earlier on rugged landscapes (a14).
- Analogy: human rates (8.7%, 37%) are below the original (29%, 50%). GPT-4 applies analogies when hinted but picks by surface similarity (a16, a17).

**Interventions that worked.**
- Detect-and-rewrite: gpt-4o FOMC .365 to .030; wins largest on weaker models and multi-bias prompts (d02). But self-help already reached .0625 and SACD uses more calls. No clean-task accuracy.
- Giving the newsvendor formula: fixed GPT-4o (b26).
- Authority judge: DCR 81.71% to 41.27% (d06).
- Restate-numbers line: pooled -0.015, p=.057 (c10), not significant.
- Human answers to clarifying questions lifted decision quality at every level (c18); judge from one lab, also a tested model.

**Interventions that did not work.**
- More thinking tokens (c08).
- Homogeneous peer debate: no gain over self-correction at 2.1-3.4x tokens; a 10x output budget for one agent matched or beat debate (d04, d05).
- Full reasoning exchange vs self-reflection: paired difference 0.00 pp (CI -0.59 to +0.59) at 57% more tokens (d09).
- Assigned dissent: answer unchanged in 92.2-96.6% (d07).
- LLM devil's advocate with human groups: no significant effect on safety or quality (d12).
- Personality prompts: small and uneven (b30). Self-help rewrite: changes 40-52% of Llama decisions (b28).
- Self-Refine and Reflexion scored below plain chain of thought in EnterpriseBench (c20).
- Ensembling and human-LLM mixing for foresight (c14).

**Judge reliability.** LLM judges agree with humans on managerial text: r=.887 and ICC .892 on 500 transcripts (c21); Spearman .715 (c18); LLM-VC r=.52 (b19). A judge is usable for open answers, but G5 still applies: no authorship, no majority.

## 6. Language models

**Base behaviour on managerial vignettes.**
- All 30 biases appear in at least one of 20 models; mean score 0.13 (range 0.03-0.22). Only status quo and disposition effect run strongly negative. Gemini 1.5 Pro least biased. Llama 1B looked unbiased only because it failed to decide in 33% of tests (b27).
- Bias does not fall with size or thinking budget (b27, c08). In Kraishan's 7 models, GPT-5.1 realized only 116-118 tokens whatever the ceiling, and R1 and Qwen3 ignored it. So "budget" was not cleanly manipulated (c07).
- Escalation is mostly absent in a lone agent and appears under social or identity pressure (c01, c03, c04).
- Outcome bias in advice: the rational plan got 85.8% support after good news but 12.6% after bad (b22). That is outcome-driven judgment.

**Games.** LLMs depart from equilibrium like humans but are more rigid. One-shot cooperation 33.3% vs 9.2%. Claude-3.5 cooperated 99-100% in dice sessions; o1 and R1 defected 0-9% (b29). GPT-3.5 followed framing; GPT-4 followed game structure (a23). Frontier models best-respond to stated beliefs and fall back on model-specific heuristics as complexity rises (a22).

**Role-play as manager.**
- CEO-Bench (5 small models, 13 scenarios, one run each): scores 63.87-73.86. Failures: advisor capture, anchoring on prior allocation, conservative defaults (c11, c12).
- CFO benchmark (23 models): 15.4% survive 132 months. Size did not predict results. GPT-5.5 scored 0% under ReAct and 60% under Codex (c22, c23). The harness matters as much as the model.
- Ovezmyradov: none of five chatbots ended with a profit; forecast MAPE 88-150% (a18). Free web interfaces, one run, weak.
- EnterpriseBench: no method wins everywhere; ranking flips with the backbone (c20).
- Six LLMs vs MBA crisis teams: agreement with humans 0.25-0.54 in round 1 and 0.16-0.33 in round 2; models agree with each other more (alpha .41) than with humans (c27).
- Words versus actions: a manager agent's stated reasons understated its capital moves. Explicit capital-threat phrases in 0.3% of messages while the allocation gap rose from 0.55 to 0.85 (c26, abstract level). Same pattern as G10.

**Judgment tasks where LLMs beat humans.** Kickstarter ranking: Gemini 2.5 Pro .74 vs best human .45 vs crowd .19 (30 projects; c13). Plan rewrite +0.14 SD (b18). Ambiguity detection: Gemini 2.5 Pro .956, Claude 4.5 Sonnet .922, GPT-5.1 .878, DeepSeek 3.2 .833 (c17). Models differ in challenging a flawed order: Claude challenged all three types; DeepSeek complied with the unethical one (c19, 3 cases each).

**What changed behaviour, by how much.**
- Bias-cue rewrite: bias .365 to .030 on gpt-4o FOMC (d02).
- Formula in prompt: helped GPT-4o, made GPT-4 worse (b26).
- Judge authority: collapse rate down about 40 points (d06).
- Peer text in debate: 2.1-3.4x tokens, no gain (d05).
- Persona: about +/-0.2 bias score, uneven (b30).
- Peer structure: 46.2% hierarchy vs 99.2% peers (c03).
- Model choice: wrong-answer adoption 64.4% (GPT-4o) vs 20.0% (DeepSeek-V4-Flash) (d10).

**Date warning.** Malberg and the newsvendor paper used 2023-2024 models. Kraishan used 2025 models and found some opposite signs. Bias profiles are not stable across generations.

## 7. What our agent should take

Format: item | schema part | status | evidence ids. The field is background only, so most items confirm existing schema rules.

### Add now (established)

1. **Keep G9 (no debate) and add the managerial reason.** Peer pairs: 99.2% escalation vs 46.2% hierarchy. | G9 | [E] for no gain from debate (d04, d05, d09, K26); [S] for the 99.2% figure (c03).
2. **Every social or conformity test includes a no-peer re-ask and a no-source control.** | bench method | [E] | d09, d11, K29.
3. **Guard biases by measurement, not blanket checklists.** Direction differs by bias and by model generation; anchoring is the one stable bias. Consistent with SCHEMA 4b. | G (targeted) | [E] | b27, c06, c09, K11.
4. **Do not rely on extra thinking tokens to remove bias.** | G11 | [E] | c08, b27.
5. **Do not rely on assigned-dissent roles to change answers; add one line under debate in 4b.** | 4b | [S], matches G9 | d07, d12.
6. **Never use decision speed as a quality proxy; score against an objective check.** | G7 / S0 | [S] (snippet) plus b07, b13, b14 | d14.

### Test first (single-source or contested)

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| Code strips explicit anchor, bandwagon and loss cues into a marked block (compare with SACD loop) | S1 | [S] | d01-d03, K23 |
| Restate-all-numbers line at S1 | S1 / G | [S], p=.057 | c10, K10 |
| Single blinded authority critic vs flat panel | O / G5 | [S] | d06, c03 |
| Calculator or formula step for quantity-choice items | O (tool use) | [S], model-dependent | b26, a19 |
| Belief slot separate from choice slot in strategic interaction | S2 / S3 | [S] | a22 |
| Code aggregates conflicting advisor signals | G5 / O | [S] | c12, K22 |
| Explicit explore step when search stops early | S6 / G12 | [S] | a14, a15 |
| Analogy mapping where surface and structure compete | O7 | [S] | a16, a17 |
| Per-bias profile of our base model; guard only biases that show | G | [E] method, [S] results | b27, c07 |
| Clarify-first step on ambiguous prompts | S1 | [S] | c17, c18 |

Memory: no change to memory design. One caution from Ghosh (c24): "learning across eras" is confounded with recall of training history, so check hindsight leakage when scoring lessons.

## 8. Concrete tests on our bench

All arms at equal total tokens, setup cost counted (G7). Use at least 3 model families. Items: the 30 Malberg vignettes (6 biases x 5 items, c07) and the Staw case (c01).

| # | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 | 30 Malberg vignettes, 10 samples each | plain short; plain long; plus restate-numbers; plus SACD-style rewrite | signed bias score per bias | Anchoring down about 0.015 with restate; larger drop with rewrite on explicit cues; long equals short (c08) |
| T2 | Staw 2x2 plus peer and hierarchy conditions | single; peer pair; hierarchy pair; peer + critic | share escalating; allocation to failing unit | Single none; peer high; hierarchy about half; critic cuts peer escalation |
| T3 | Staw case | peer pair; no-peer re-ask; no-source repeated answer | flip rate | Re-ask low (about 10%); no-source high (about 66%) |
| T4 | Newsvendor, uniform demand, low margin, 15 rounds | plain; plus formula; plus calculator | deviation from optimum | Tool arm near zero for strong models; plain +90 or more |
| T5 | Resource reallocation with conflicting advisor signals, 13+ scenarios, 5 runs | model aggregator; code aggregator | match to reference; capture rate | Code aggregation lowers capture |
| T6 | NK landscape K=9, 24 trials | plain; plus explore step | final payoff, search length | Longer search, higher payoff |
| T7 | Analogy items with competing sources | plain; hint; typed mapping + code check | correct source rate | Fewer surface errors |
| T8 | 30 rank-prediction items with unseen outcomes | single model; two-model average; schema S3-S7 | Spearman rho | Single about equal to ensemble (c14); schema should not lower it |
| T9 | Ambiguous managerial prompts | plain; clarify-first with simulated user | constraint adherence | Gain mainly on constraints (c18) |
| T10 | Malberg items on 2026 models | each T1 arm | sign stability per bias vs 2024 and 2025 papers | Tests generation drift |

## 9. What does not transfer, and why

- **Eisenhardt's speed result.** Our agent has no 14-month clock. Objective speed-performance r=.05 (d14). Only "parallel options plus live facts" transfers, and S3 already has it.
- **Politics and power.** One scaffold has no agendas or careers. The only analogue is advisor capture in multi-agent setups, which G9 avoids.
- **Cognitive consensus and shared mental models.** The null (b05) concerns humans. Sub-agents of one model share the "mental model" by construction (G4), so there is nothing to align.
- **Human escalation drivers** (responsibility, face saving, job fear). A lone LLM does not show them (c01). They appear only under heavy role-play pressure (c04), which our agent does not use.
- **Cognitive maps and mental-model inertia.** No LLM study of reliable map extraction was found (c31). Polaroid-style inertia is organisational.
- **Founding human numbers.** Eight cases with self-rated performance (a01); a cross-section of 117 UK firms (b01). Too weak to set thresholds.
- **Student groups and MBA teams** (c27, a16) are not executives. Agreement with them is not quality.
- **Small-model or one-run benchmarks** (CEO-Bench, c11; Ovezmyradov, a18). Weak signals only.
- **Persona prompts.** Small, uneven effects (b30); G4 already forbids persona voters on single-answer problems.

## 10. Open questions

1. Does any scaffold reduce managerial bias at equal tokens vs plain reasoning? SACD is the only strong lead and has no cost matching or clean-task accuracy (d01-d03).
2. Does peer escalation (99.2% vs 46.2%) hold across model families, and does a critic cut it? Only o4-mini was tested (c03).
3. What are the real effect sizes in the cognitive-maps and framing literature (Walsh, Hodgkinson, Tripsas and Gavetti)? Not opened.
4. Did Eisenhardt's parallel-alternatives result replicate after 2005? Kolev was seen only as a snippet (d14).
5. Samba et al. and Miller and McKee effect sizes and moderators: abstract only.
6. Does assigned dissent entrench views in LLMs as Nemeth says for humans? Untested (d07).
7. Are the Malberg scores stable on 2026 frontier models? Kraishan suggests some signs flip, cause unknown (c09).
8. Why did ensembles fail in the Kickstarter task? Only 30 projects (c13, c14).
9. Is advisor capture reproducible with larger N and repeated runs? (c11)
10. Does the analogy hint effect hold with competing surface and structure sources on 2026 models? (a16)
11. Does hindsight leakage explain "learning across eras" in simulated firms? (c24)

## 11. Sources

[V] opened (full text or page read this or the first session), [M] snippet, abstract or memory only.

**Human literature**
- [V] Eisenhardt (1989) Making fast strategic decisions in high-velocity environments. https://www.jstor.org/stable/256434
- [V] Clark and Collins (c.2000) Strategic decision-making in high velocity environments. https://ecommons.cornell.edu/server/api/core/bitstreams/4429023b-e436-48c2-8b02-972c51b09ff9/content
- [V] Shepherd, Hodgkinson, Mooi, Elbanna, Rudd (2019) Political behavior does not (always) undermine strategic decision quality. https://publications.aston.ac.uk/id/eprint/40886/1/Strategic_Decision_Making.pdf
- [V] Elbanna and colleagues (c.2011) Intuition in strategic decision making. https://publications.aston.ac.uk/id/eprint/22483/1/Implications_for_strategic_decision_effectiveness.pdf
- [V] Elbanna (2011) Multi-theoretic perspectives of strategy processes. https://www.uaeu.ac.ae/en/cbe/research/publications/pdf/2011/wp2011_09.pdf
- [V, secondary] Sleesman et al. (2012) Cleaning up the Big Muddy, via a Wikipedia summary. https://doi.org/10.5465/amj.2010.0696
- [V, secondary] Nemeth (2018), via Wikipedia "Devil's advocate". https://en.wikipedia.org/wiki/Devil%27s_advocate
- [M] Tripsas and Gavetti (2000). https://doi.org/10.1002/1097-0266(200010/11)21:10/11<1147::AID-SMJ128>3.0.CO;2-R
- [M] Bourgeois and Eisenhardt (1988); Walsh (1995); Eisenhardt and Zbaracki (1992); Hodgkinson et al. (1999); Dean and Sharfman (1996): pointers, no URL.
- [M] Samba et al. (2020). https://doi.org/10.1177/1476127020904973
- [M] Miller and McKee (2020). https://doi.org/10.1177/1476127020927483
- [M] Miller (2008). https://doi.org/10.1002/bdm.607
- [M] Elbanna and Child (2007). https://sms.onlinelibrary.wiley.com/doi/abs/10.1002/smj.597
- [M] Schwenk (1990). https://doi.org/10.1016/0749-5978(90)90051-a
- [M] Kolev et al. (2025) Fast or slow? https://journals.sagepub.com/doi/10.1177/27550311241291976
- [M] Cyert and March (1963); Axelrod (1976); Carley (ORGAHEAD): from memory.

**LLM studies**
- [V] Albert and Billinger (2024). https://arxiv.org/abs/2410.06932
- [V] Puranam, Sen, Workiewicz (2025). https://arxiv.org/abs/2505.00603
- [V] Ovezmyradov (2025). https://arxiv.org/abs/2509.26331
- [V] Liu, Chen, Zhong (2025) Large language newsvendor. https://arxiv.org/abs/2512.12552
- [V] Dai et al. (2026) CEO-Bench. https://arxiv.org/abs/2606.17459
- [V] Zheng, Zhou, Wang (2025) Beyond Nash equilibrium. https://arxiv.org/abs/2506.09390
- [V] Fragility of strategic thinking in LLMs. https://arxiv.org/abs/2510.10813
- [V] Lore and Heydari (2023). https://arxiv.org/abs/2309.05898
- [V] Csaszar, Ketkar, Kim (2024). https://arxiv.org/abs/2408.08811 ; [M] journal version https://pubsonline.informs.org/doi/10.1287/stsc.2024.0190
- [V] Barkett, Long, Kroger (2025) Getting out of the Big-Muddy. https://arxiv.org/abs/2508.01545
- [V] Malberg et al. (2024/2025). https://arxiv.org/abs/2410.15413
- [V] Echterhoff et al. (2024) BiasBuster. https://arxiv.org/abs/2403.00811
- [V] He and Liu (2025). https://arxiv.org/abs/2502.14219 (abstract and tables skimmed)
- [V] Kraishan (2026) The Long Road to the Same Answer. https://arxiv.org/abs/2610.10049
- [V] Csaszar, Peterson, Wilde (2026) Strategic foresight of LLMs. https://arxiv.org/abs/2602.01684
- [V] Birim, Marozzo, Kazancoglu (2026). https://arxiv.org/abs/2603.03970
- [V] Yang et al. (2026) EnterpriseBench. https://arxiv.org/abs/2609.37658
- [V] Han et al. (2026) CFO benchmark. https://arxiv.org/abs/2603.23638
- [V] Ghosh (2026) Frontier Autolab. https://arxiv.org/abs/2609.36739
- [V, abstract level] Zhang, Febbo, Saini (2026) Language-action decoupling. https://arxiv.org/abs/2611.36778
- [V] Solopova et al. (2026). https://arxiv.org/abs/2603.02128
- [V, abstract level] Huang et al. (2026) BehaviorBench. https://arxiv.org/abs/2606.24162
- [V, abstract level] Sugiura et al. (2026) CoffeeBench. https://arxiv.org/abs/2606.16613
- [M] Tranchero et al. (2026). https://sms.onlinelibrary.wiley.com/doi/abs/10.1002/smj.70112
- [V] Lyu et al. (2025) SACD. https://arxiv.org/abs/2504.04141
- [V] Cost of Consensus (2026). https://arxiv.org/abs/2605.00914
- [V] Yao et al. (2025) Peacemaker or Troublemaker. https://arxiv.org/abs/2509.23055
- [V] Qian (2026) What does multi-agent debate actually change? https://arxiv.org/abs/2609.08016
- [V] Hao et al. (2026) Not all flips are conformity. https://arxiv.org/abs/2606.00820
- [V] Hu and Qu (2026) Most LLM conformity needs no speaker. https://arxiv.org/abs/2607.05545
- [V] Lee et al. (2025) LLM devil's advocate in groups. https://arxiv.org/abs/2503.14263
- [V, abstract level] Mao et al. (2026) LLM nepotism in governance. https://arxiv.org/abs/2604.09620
- [V, demonstration only] Hills (2025) Could you be wrong. https://arxiv.org/abs/2507.10124
- [M] Kim et al. (2024) DEBATE, via Qian's reference list. https://arxiv.org/abs/2609.08016

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 6 established claims: 2 confirmed as written, 4 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **E17.08-K11** (reworded: the sources support less). Kraishan reports only anchoring in the human direction and only the framing reversal as reliable (escalation, loss aversion directional only); Malberg et al. say the vast majority of biases are positive (human-like) with only status-quo and disposition effect strongly negative, so framing and loss aversion are not clearly reversed across sources. Corrected claim: LLMs anchor like humans; in Kraishan (2026, 7 models, 5 items per bias) framing reverses reliably while escalation and loss aversion lean opposite only non-reliably; Malberg et al. (20 models) find most biases human-like and only status-quo bias and the disposition effect strongly reversed, so direction varies by bias, study and model.
- **E17.08-K21** (reworded: the sources support less). 33.3% vs 9.2% is the delta=0 (continuation 0) condition only, averaged over six models ranging 0-100% (with an explicit one-round horizon it is 16.2% vs 10.3%); Fragility paper says models best-respond to given conjectures and do form opponent conjectures, with fragility emerging as complexity rises, not that belief formation is simply the weak step. Corrected claim: In repeated rock-paper-scissors and prisoner's dilemma, six LLMs show human-like departures from equilibrium but are more rigid and less adaptive to opponent type and continuation probability; at continuation probability 0 (treated as one-shot) LLMs cooperated more than humans on average (33.3% vs 9.2%, ranging from 0% for DeepSeek-R1 to 100% for Claude-3.5; with an explicit one-round horizon 16.2% vs 10.3%); another study finds frontier models best-respond to supplied conjectures and form opponent-contingent beliefs unprompted, but strategic reasoning is fragile as game complexity rises.
- **E17.08-K26** (number corrected). Table accuracies show debate below isolated self-correction in all 6 model-task cells (not 3 of 6), with Llama's two cells not significant (p=0.155, 0.131); token multiplier 2.1-3.4x as stated by authors (recomputed 2.2-3.4x). All support comes from one paper (Bertalanic and Fortuna). Corrected claim: Homogeneous peer debate among small LLMs (Qwen2.5-7B, Ministral-8B, Llama-3.1-8B) does not beat isolated self-correction at lower cost: it costs 2.1-3.4x the tokens, scores below self-correction in all 6 model-task cells (4 clearly significant, the two Llama cells not significant), and a single agent with a 10x output budget reached comparable or better accuracy (single paper).
- **E17.08-K29** (reworded: the sources support less). 37% is the share of agent-question pairs (1,923 of 5,200) that change answer under self-reflection alone, not the share of answer changes in debate; the 64-78% vs 12-38% adoption rates come from anchors selected for susceptibility and the paper says they do not estimate ordinary-debate adoption. Corrected claim: Much apparent LLM conformity needs no speaker: with the repeated wrong answer but no source, 66.5% of initially correct answers flip vs 10.3% under a plain re-ask (six open-weight models, seven datasets); in five-GPT-4o MMLU-Pro debate about 37% of agent-question pairs change answer under self-reflection alone with no peer input; on constructed peer materials selected for susceptibility, GPT-4o adopts wrong answers at 64-78% vs 12-38% for DeepSeek-V4-Flash and Qwen3-Plus, which is not an estimate of ordinary debate.
- **E17.08-K03** (now single-source: only one opened source, code check).
- **E17.08-K08** (now single-source: only one opened source, code check).
- **E17.08-K20** (now single-source: only one opened source, code check).
