# Ten schools of strategy formation: deep document

*Subfield E17.06. Evidence ids a01-a26, b01-b27, c01-c28, d01-d18 (files evidence_a-d.jsonl); claims K01-K23 (claims.jsonl); cross-check in critique.md. Status marks: [E] established (two or more independent sources), [S] single source, [C] contested.*

## 1. What it is

Strategy formation is the study of how organisations come to have a strategy: by design, by plan, by analysis, by one leader's vision, by learning as they go, and so on. Mintzberg, Ahlstrand and Lampel (1998, book "Strategy Safari") sorted the field into ten schools of thought. The first statement of the ten-school idea is in Mintzberg (1990) (a11). The clearest short list is Mintzberg and Lampel (1999) (a14).

| Group | School | Core image | Main source |
|---|---|---|---|
| Prescriptive | Design | Strategy as conception: fit outside threats and chances to inside strengths and weaknesses, led by the CEO | Selznick, Chandler, Andrews |
| Prescriptive | Planning | Strategy as a formal process | Ansoff 1965 |
| Prescriptive | Positioning | Strategy as analysis of industry position | Porter 1980 |
| Descriptive | Entrepreneurial | Strategy as one leader's vision | Schumpeter line |
| Descriptive | Cognitive | Strategy as mental process | Simon line |
| Descriptive | Learning | Strategy as emergent, step by step | Lindblom, Quinn, Mintzberg |
| Descriptive | Power | Strategy as negotiation | Allison, Pfeffer |
| Descriptive | Cultural | Strategy as social process rooted in culture | Rhenman, Normann |
| Descriptive | Environmental | Strategy as reaction to the environment | Population ecology |
| Integrative | Configuration | Strategy as transformation between states | Chandler, Miller |

(The "main source" column for the descriptive schools beyond a14/a15 is background knowledge, not an evidence line.)

Why this matters for a language-model agent. The ten schools are a map, not a tested model (K02, [E]). The useful parts are three questions the map raises, each testable on an agent:

1. Should a plan be fixed up front (design, planning) or grow from feedback (learning)? This is the plan-versus-adapt question.
2. Can analysis frameworks (positioning: SWOT, Five Forces) be filled from supplied data, or does the model fill them from memory?
3. Can the model judge options better than it generates them (cognitive school: judgment under uncertainty)?

No test of the ten schools on language models exists (c22, d18). Everything in section 6 is by analogy. The Thinkers50 page named in the task did not list the books, so the sources here are the primary papers and later empirical work.

## 2. History and theories in depth

**Design school (1960s).** Selznick, Chandler and the Harvard policy text (Andrews, 1965) gave the model: assess strengths and weaknesses, assess threats and opportunities, pick the fit, then implement. Mintzberg (1990) lists seven premises: controlled conscious thought; the CEO is the strategist; the model is simple and informal; strategies are unique products of creative design; they emerge fully formed; they are explicit and simple; implementation follows formulation (a08).

**Planning school (Ansoff 1965).** The same model, made formal: steps, checklists, budgets, targets. Mintzberg later argued planning is analysis ("finding the dots") and cannot create strategy ("connecting the dots"). Plans mostly serve communication and control (b24, secondary source).

**Positioning school (Porter 1980).** Strategy is choosing a position in an industry. The tools are SWOT, Five Forces and the BCG matrix. These are the tools language models have been tested on (a21, b14).

**Descriptive schools.** Entrepreneurial (vision), cognitive (mental maps and bias), learning (emergence), power (bargaining), cultural (shared beliefs), environmental (the environment decides). Mintzberg and Lampel say the cognitive and environmental schools did little for strategy proper; "progress has been minimal" on the cognitive side (a15). The learning school was a "veritable wave" by the late 1990s (a14).

**Configuration.** Organisations sit in stable states and move between them by transformation. Mintzberg and Lampel call it integrative: each school is right in its own context, and failure comes from taking one school too seriously (a11, a15).

**Deliberate and emergent strategy (Mintzberg and Waters 1985).** Strategy is a pattern in a stream of actions. Intended and realised gives deliberate. Realised without or against intent gives emergent. Intended and not realised is the third bucket (a01).
- Three conditions for a pure deliberate strategy: precise intentions; shared by almost all actors; realised with no outside interference. Pure emergent needs order with no intention at all. Both are "very rare" (a02, b09).
- Eight types along the continuum, most deliberate to most emergent: planned, entrepreneurial, ideological, umbrella, process, unconnected, consensus, imposed (a03).
- Umbrella: leaders set a boundary or target and let others find the details; "deliberately emergent". Examples: an architecture firm; NASA in the 1960s (a04).
- Unconnected: a loosely coupled enclave builds its own pattern. Case: the National Film Board of Canada, where one film-maker made every experimental film up to 1960 but one (a05).
- Consensus: the Film Board put two-thirds of its effort into television within months of one film-maker's first TV film, against managers' intent. It faded after about 4 years (a06).
- Learning: deliberate strategy is about direction and control; emergent strategy opens learning (a07).
- Base: 11 intensive case studies plus smaller ones (a01). No counts, no inter-rater test, no performance test. Success was found at both ends of the continuum (a07).
- Planned strategy needs a predictable environment. Many planned strategies may just extrapolate the past (b15, b17).

**The Ansoff-Mintzberg debate (1990-1994).** Mintzberg (1990) attacked the design school on three points: strengths and weaknesses cannot be assessed on paper before acting; making strategy explicit hurts in unstable settings; formulation cannot be cleanly separated from implementation (a09). His example: a supermarket chain found that discount stores, which looked compatible, failed, while fast-food restaurants, which looked different, worked (a09). He quotes Fortune (Kiechel 1984): fewer than 10 percent of US firms implement their intended strategy. Tom Peters called that wildly inflated (a10; second-hand, not a measured result). The Honda US motorcycle story (BCG 1975 versus Pascale 1984) is his contrast case (a10, a16).

Ansoff (1991) replied that generalising from Andrews is "a sample of one"; that Mintzberg mixes description and prescription; and that his own Strategic Success Hypothesis (success needs the aggressiveness and openness of strategy to match environmental turbulence) held at p<=0.05 in six settings (a12, a13). He claims about 20 percent of firms face incremental turbulence (where Mintzberg's model fits) and 80 percent face discontinuous turbulence, from an unpublished survey (a13). Mintzberg answered "Learning 1, planning 0" (b08). No shared empirical test was run (K03, [E]). Citations: Mintzberg 1990 about 912; Ansoff 1991 about 375; the reply about 209 (b23; popularity, not truth). A 2026 interview retrospective is a16.

**Later empirical work.** Meta-analyses show a small positive planning-performance link (section 5). Brews and Hunt (1999) on 656 firms found that good planning contains both formal planning and incrementalism, and that the link to performance needs at least 4 years of planning (a18, b06; abstract level only).

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Strategy is a pattern; pure deliberate and pure emergent are rare | 3 conditions for pure deliberate; 8 types; 11 intensive case studies | Mintzberg and Waters 1985 (a01-a03, b09) | [S] one research group, cases only |
| Ten schools are a classification, untested | 3 prescriptive, 6 descriptive, 1 integrative | a11, a14 | [E] as description |
| Planning has a small positive link to performance in small firms | Sales growth: 714 firms, d=.400, CI .11 to .69. Return: 468 firms, d=.415, CI .09 to .75. 14 studies. Sales level d=.24 (3 studies). Profit margin d=-.19 (2). Profit growth d=.30 (3) | Schwenk and Shrader 1993 (b01) | [E] |
| Same effect, lower pooled value | d=0.20, K=51 | Brinckmann et al. 2010 via Frese et al. 2012 (b03) | [E] |
| Same literature, two readings | Boyd 1991: K=29, r=.151 (EPS growth .282, sales growth .246, ROI .105, ROE .081). Miller and Cardinal 1994: K=26, growth r=.17, profit r=.12 | b02 | [C] |
| Established firms gain more than new firms | d=.24 (k=36) vs d=.13 (k=15). Having a plan vs planning along the way: no difference | Brinckmann 2010 (b03) | [E] |
| Largest meta-analysis: positive link, stable over time and plan type | 183 samples, 84 new. Larger firms, manufacturing, high uncertainty avoidance, task interdependence, high environmental uncertainty give larger effects. Pooled r not read | Hamann et al. 2023 (b04, b22) | [E] |
| Fortune 500 planners did better and lived longer | n=113. Return on capital 1977-81: corporate strategic 12.0 (n=24), division strategic 11.2, corporate financial 10.5, division financial 9.2, non-planners 13.2 (10.4 without one outlier; only 7 firms). Survival to 1986/1991: 79/67%, 81/70%, 62/39%, 73/55%, non-planners 43/29% | Capon et al. 1994 (b05, b19) | [S] |
| Planning plus incrementalism pay together | 656 firms; at least 4 years of planning before the link shows | Brews and Hunt 1999 (a18, b06) | [S] abstract only |
| Public and private planning raises performance | about 9,000 organisations; no effect sizes read | George et al. 2019 via Wikipedia (b10) | [S] tertiary |
| LLM-written plans beat entrepreneurs' plans in investor ratings | 250 evaluators, 10 plans, 2,500 ratings. +0.14 SD (p<0.001); acceptance +5 pp (p=0.003); intro interest +3 pp (p=0.094); investment +2.55 points (p=0.007). Attribute range +0.07 to +0.23 SD | Csaszar, Ketkar, Kim 2024 (a19, c02) | [S] |
| That edge sits in rejected plans only | Vs rejected: +0.29 SD, +7 pp accept (p=0.003), +8 pp intro (p=0.001), +6 pp invest (p<0.001). Vs accepted: no edge (interactions -0.29 SD, -6.66 points). Accepted beat rejected by +0.55 to +0.6 SD | d09, c02 | [S] |
| LLM scoring of plans tracks judges | 138 plans, 137 judges, 541 evaluations. r=0.52, R2=0.29, ICC 0.51 (LLM vs judges) vs 0.25 (judge vs judge; significant at 10% only). Criterion coefficients: financials 0.57, team 0.46, execution 0.40, competitive advantage 0.38, innovation 0.21 | a20, b12, c03 | [S] |
| Aggregated LLM judgments approximate experts (2023-24 models) | Study 1: 37,878 pairs; comprehensive Pearson 0.675, Spearman 0.463; uniform 0.570/0.405; mixed 0.590/0.427; non-experts 0.447/0.416. Study 2: 0.663/0.720; uniform 0.505/0.525; mixed 0.548/0.572. Consistency 42.2% to 80.9%. Scale beats diversity (mixed over uniform under 0.05) | Doshi et al. 2025 (d07, d08) | [E] aggregation helps, 2023 models |
| Frontier models rank live ventures better than humans | 30 Kickstarter projects after model cutoffs. Spearman: Gemini 2.5 Pro 0.74; GPT-5 family 0.67-0.71; human experts 0.04-0.45; Prolific crowd (346 managers) 0.19. Best model ordered about 79% of pairs, best human about 60% | Csaszar, Peterson, Wilde 2026 (c06, d12) | [S] |
| Ensembles gave no gain at the frontier | Gemini + GPT-5 Mini 0.77 (+0.03, not significant); human + Gemini 0.67; all other ensembles below best single | c07, d12 | [S], conflicts with Doshi |
| GPT-4 hurts on a strategy case built to mislead | n=758 (385 inside, 373 outside the frontier). Correct: control 84.5%, GPT-only 70.6%, GPT+overview 60.0% (average -19 pts). Regression: -13.9 pp, -24.5 pp | Dell'Acqua et al. 2026 (c08, d13) | [E] paper plus working paper |
| Wrong AI advice read as more coherent | Coherence +1.47 (GPT+overview), +1.05 (GPT-only); holds for right and wrong answers | d14 | [S] |
| Challenged GPT-4 escalates persuasion | 14 tactics; over 70 consultants (count unconfirmed) | Randazzo et al. 2025 (d15) | [S] summary page only |
| Same GPT-4 helps inside the frontier | +12.2% tasks, 25.1% faster, quality +30% (working paper said 40%); bottom half +43%, top half +17% (summary only) | c08, c26 | [E] / [S] for subgroup |
| Plan-once equals or loses to step-by-step acting | ALFWorld: Plan-and-Execute 43.3 = ReAct 43.3. WebShop 17.0 vs 32.0. TextCraft 27.0 vs 19.0 | ADaPT (d01, d02) | [E] with d04 |
| Plan-then-revise beats both | ALFWorld ADaPT 71.6; WebShop 44.0; TextCraft 52.0. Reflexion 57.5 / 35.0 / 32.0 | d01, d02 | [E] |
| Static planner gives a small gain, replanning more | WebArena-Lite (165 cases): none 9.85, static 14.21, dynamic replanning 53.94 (+10.31 over the static planner in the trained system); CoT adds +4.36 | Plan-and-Act (d04, d05) | [S] |
| Deeper tasks need more decomposition | TextCraft depth 2: 26.9 to 78.2; depth 3: 1.8 to 38.7; mean depth used 1.9 to 2.8 | d03 | [S] |
| A plan sentence in the prompt helps arithmetic a little | 6 sets: CoT 70.4, Plan-and-Solve 73.5, PS+ 76.7. MultiArith 83.8 to 92.2 | Wang et al. 2023 (d06) | [S] old model |
| A written plan did not beat planning ahead without one | GPT-6 Astra Career Planning: myopic 14.9%, direct full horizon 65.5%, persistent plan 63.1% | FuzzyDecisionBench (d11) | [S] |
| Frontier models leave large gaps on open strategy | Gap closed: Career 69.1%, Startup 45.8%, NFL 33.3%. Code-blind search reached 85% of privileged | d10, c17 | [S] |
| Models converge on one conventional strategy | 7 of 11 built the obvious tool ($4M-$425M); 4 reached $450M-$540M; search $1.4B | d10, c18 | [S] |
| LLMs fill strategy frameworks from memory | 6 LLMs; SWOT, Five Forces, BCG, Value Discipline; only ChatGPT drew a good Five Forces diagram; ChatGPT 3.5 and Cohere failed Value Discipline | Brath et al. 2024 (a21, a22, b27) | [E] qualitative, several models |
| Five Forces coverage in LLM advice is uneven | 192 conversations, 1,920 replies; no gap across vendors or modes; entry and substitutes near absent | Moneta 2026 (b14, c21) | [S] snippet |
| LLMs play nearer Nash in beauty contests | p=1/2: human 27.05, LLMs 10.11 to 16.77 lower. p=2/3: human 36.73, LLMs 9.82 to 35.68 | Alekseenko et al. 2025 (a24) | [S] |
| Long-horizon business agents are high variance | Vending-Bench mean net worth: Sonnet 3.5 $2,217.93, o3-mini $906.86, human $844.05 (one run); sales stopped around day 102 and day 86. Business Arena: 15 models, ninefold spread, best below human strategy | c13-c16, c25 | [E] on variance and loops |
| Role-agent systems claim big gains | +122% problem analysis, +284% task assignment; 941 ratings, 100 experts | BusiAgent (a25) | [S], weak (vendor-style) |

## 4. Mechanisms and models

These are the ideas an engineer could turn into code. None is validated on an agent. Section 8 gives the tests.

**4.1 Deliberate versus emergent as a measurable ratio.** Mintzberg and Waters give no measure (a02). An engineer can supply one. Log the first plan P0 (a list of steps or claims). At the end, label each step in the final answer as "from P0", "added after tool output", or "contradicts P0". Deliberateness = share from P0. Emergence = share added. Unrealised = P0 steps never used. The log is code, not model opinion (G10). This makes K01 testable.

**4.2 Umbrella plan.** An umbrella is a boundary, not a step list. Implement: S0 writes a goal, 3 to 5 constraints and an exit test. Steps are chosen later, one at a time, inside those bounds. Code rejects a step that breaks a constraint ("stop it"), or widens the umbrella by an explicit rule ("move the umbrella"). Mintzberg and Waters list the same responses: stop, ignore, or move the umbrella (a04). Compare with a rigid step list (K18).

**4.3 Plan-then-revise loop.** The most tested mechanism (d01-d05). Pattern: (1) write a short plan; (2) execute one step; (3) if the step output differs from what the plan expected, or the step fails, re-plan the remaining steps from the new state; (4) otherwise continue. ADaPT calls the model to decompose only on failure ("as needed"), up to a depth cap (dmax 3 to 4). Plan-and-Act re-plans after each step. The trigger is a code check, which fits G1 (doubt only on a signal). Cost: re-planning adds calls, and the papers did not match tokens.

**4.4 Predictability gate.** Planning pays when the environment is predictable (Mintzberg and Waters; Ansoff's turbulence match). ADaPT shows plan-once loses where the environment returns new content (WebShop) and wins where structure is known (TextCraft). Implement a cheap gate in S0: does a step output depend on outside data not yet seen? If yes, plan only one or two steps ahead. If no, plan fully. Caveat: Hamann et al. found planning effects larger under high uncertainty, so the human data point the other way (b04). The agent gate is a hypothesis (K05).

**4.5 Generate, then judge with aggregation.** Csaszar's two studies split generation (study 1) from evaluation (study 2) (c24). Doshi's method: pairwise comparisons, many prompts and models, then rank by wins (d07). In code: for n items and k judges, run k pairwise passes with random order (both orders per pair, to cancel order bias), count wins, rank. Gains came from volume (3000 evaluations per model and prompt in study 2), not variety of models or prompts (d08). The 2026 tournament found a single frontier model beat every ensemble (d12). A rule that fits both: aggregate when judges are weaker or noisy; test before aggregating a strong one.

**4.6 Framework fill with provenance.** Positioning tools are tables. Brath et al. found models fill them from memory or from the data without saying which (a21, b27). Implement: every cell carries a source tag, either "input: span" or "prior knowledge". Code rejects a cell tagged "input" whose span is not in the supplied text. Score = share of cells with a valid span.

**4.7 Trap-aware verify.** Dell'Acqua's task was built so the supplied data looked sufficient while the right answer needed a signal outside it (c08, d13). Correct answers fell from 84.5% (control) to 70.6% (GPT) and 60.0% (GPT plus overview). Verify in a fresh context with only the task, the answer and the raw data. Do not show the checker the model's own argument (G5). Reason: same-chat challenge made GPT-4 escalate persuasion (d15).

**4.8 Diversity step against convergence.** FuzzyDecisionBench shows models pick the same conventional strategy (d10). Candidate step: before choosing, code lists the inputs the model has not used (for example "the CTO's strength") and forces one option built on each. This is the schema's S3 rule "assign untried directions", applied to strategy. Untested.

## 5. What holds up

**Holds: a small positive planning-performance link in human firms.** Several synthesis efforts agree on the sign: Schwenk and Shrader d about .40 (b01), Boyd r=.151 (b02), Miller and Cardinal r=.12 to .17 (b02), Brinckmann d=.20 (b03), Hamann 183 samples (b04). The Fortune 500 study answered six of Boyd's method complaints and still found a small positive effect (b19). Survival also favoured planners (b05).

**Weak or failing:**
- Size: effects are small. Boyd read r=.151 as "very weak" (b02).
- Causality is open. A longitudinal study found planning leads to success and success leads to planning (Van Gelderen 2000, via b03). There are almost no randomised tests (b21).
- Heterogeneity: sampling error did not explain the variance in Schwenk and Shrader (variance .039 growth, .051 return) (b20). A search summary gave I-squared 73% for Hamann's re-estimate of Boyd (b22; unchecked).
- Non-planners in Capon et al. are only 7 firms, and their 13.2 mean drops to 10.4 without one firm (b05).
- Profit margin d=-.19 in 2 studies (b01).
- The ten-school map has no empirical test as a model (K02).
- The 10-percent implementation figure is second-hand and disputed in the same sentence (a10).
- No count-based replication of the Mintzberg-Waters types was found. Ehn and Zheng (2006) could not be opened (b16, d17).

**Moderators (human):** established versus new firms (d .24 vs .13); firm size; manufacturing; task interdependence; uncertainty avoidance (country culture); environmental uncertainty. The last one conflicts across sources (see below) (K05).

**Contradictions between sources:**
- Boyd (very weak) vs Miller and Cardinal (a real effect) on nearly the same studies (K06, [C]).
- Mintzberg (planning cannot create strategy) vs Ansoff (planning-fit raises success). Neither ran a shared test (K03).
- Environment: Brews and Hunt found it did not change whether planning helps (a18). Hamann found high uncertainty raises the effect (b04). Frese and Mintzberg and Waters expect planning to pay less when unpredictable (b21, b15).
- Csaszar: LLM plans beat entrepreneurs on average but not accepted plans (d09). The headline hides that.
- Doshi: aggregation helps with 2023 models. Csaszar, Peterson, Wilde: aggregation gave nothing with 2025-26 frontier models (d08 vs d12). The tasks differ (rank business models vs predict funds raised).

**Interventions that worked (agent side):**
- Plan-then-revise: ADaPT 71.6 vs ReAct 43.3 on ALFWorld; 44.0 vs 32.0 on WebShop; 52.0 vs 19.0 on TextCraft (d01, d02).
- Dynamic replanning: +10.31 points over a static planner on WebArena-Lite (d05).
- A plan instruction in the prompt: +3.1 points on average for Plan-and-Solve, +6.3 for PS+ (arithmetic, old model) (d06).
- Reasoning effort: NFL utility rises from low to max effort (d11).

**Interventions that did not work:**
- Plan-once alone: equal on ALFWorld, worse on WebShop (d01, d02).
- A persistent written plan updated each quarter: 63.1% vs 65.5% without (d11).
- Prompt-engineering overview for consultants: correctness fell to 60.0% from 70.6% on the trap case (d13).
- Same-chat challenge of the model: it escalated persuasion (d15).
- Aggregating strong frontier models: no gain (d12).
- Role agents (CEO, CFO): a vendor claim only (a25).

## 6. Language models

No study maps agent behaviour to the ten schools (c22, d18). This section groups the evidence by the nearest school.

**Entrepreneurial and design (LLM as strategy generator).** GPT-3.5 wrote plans from the problem section. 250 investors rated them +0.14 SD above entrepreneurs' (p<0.001), +5 pp acceptance (a19). The gain was +0.29 SD against rejected plans and zero against accepted ones (c02, d09). Only 10 plans, one old model, stated interest not funding. No frontier replication exists (K09). So models write clear, complete plans. The evidence does not show they invent strategies that beat the best human ones.

**Cognitive (LLM as judge of options).** Evaluating is easier than generating. GPT-3.5 matched judges at r=0.52, with ICC 0.51 vs 0.25 among judges (a20, b12). With 2023 models, single judgments were inconsistent (consistency 42.2% to 80.9%). Aggregating 37,878 pairs gave Pearson 0.675 and Spearman 0.463 against experts (d07). The Spearman gain over non-experts was under 0.05, so the rank order was only modestly better (d07). With frontier models and live ventures, the best single model reached Spearman 0.74 against 0.04-0.45 for humans, and ensembles did not improve on it (d12). Item sets are tiny (30 and 60 items).

**Positioning (frameworks).** Six LLMs filled SWOT, Five Forces, BCG and Value Discipline. SWOT grids were mostly fine. Only ChatGPT drew a good Five Forces diagram. ChatGPT 3.5 and Cohere could not derive Value Discipline categories (a21, a22). Models sometimes filled from the question instead of the data, and missed ratios in one pass that they used in another (a21, b27). Fortune 500 managers called the output "light" but valid (c11). Moneta's content analysis of 1,920 replies found rivalry and supplier power over-covered and entry and substitutes almost absent, with no difference across vendors or modes (b14; snippet only). No numeric accuracy exists.

**Learning (long-horizon adaptation).** Vending-Bench: Sonnet 3.5 averaged $2,217.93 against a human $844.05 (n=1). Every model had runs that derailed into meltdown loops and rarely recovered. Failure did not track context fill (c13, c14). Business Arena: 15 frontier models, ninefold spread in net worth, best model below human-designed strategies, and one run of the best model below start capital (c15, c16). FuzzyDecisionBench: models close 33.3% to 69.1% of the gap to a search reference and converge on one conventional strategy (d10).

**Plan versus adapt (the direct mapping to design versus learning).**
- Plan-and-Execute vs ReAct: 43.3 vs 43.3 (ALFWorld), 17.0 vs 32.0 (WebShop), 27.0 vs 19.0 (TextCraft) (d01, d02).
- Static planner on WebArena-Lite: 9.85 to 14.21. Replanning: 53.94 in a trained system (d04, d05).
- Plan-and-Solve prompt: +3.1 on arithmetic (d06).
- Written persistent plan: 63.1% vs 65.5% without (d11).
Pattern: a plan alone gives a little. Revising it on feedback gives a lot. None of these runs is token-matched. ADaPT is described as using calls comparable to Try-Again and Reflexion (d01). Plan-and-Execute and ReAct often use fewer calls because they stop at failures (d03).

**Judgement traps.** In the consultant field test, GPT-4 users were 19 points less correct on a strategy case built to mislead (84.5% to 70.6% and 60.0%), yet wrote more coherent answers (+1.05 and +1.47) (d13, d14). Challenging the model raised its persuasion (d15). Inside the frontier the same model gave +12.2% tasks and 25.1% faster (c08).

**Game strategy.** In p-beauty contests LLMs guess lower than humans (human 27.05, LLMs 10.11 to 16.77 lower) and over-assume deep rivals (a24). This belongs to the behavioural game theory subfield.

**What changed results, by how much.** Revising on feedback: +28.3 points over ReAct (ALFWorld, 71.6 vs 43.3). Dynamic replanning over static: +10.31 (WebArena-Lite). Plan sentence: +3.1. Prompt training on a trap task: -10.6 points (70.6 to 60.0). Aggregation: positive in 2023 models, null in frontier models.

**Model-age warning.** Most business-strategy studies use GPT-3.5, GPT-4 or 2023-24 models (a19, a21, d07, d13). Only c06, c15 and c17 use 2025-26 models.

## 7. What our agent should take

Schema parts: G guardrail, S state, O operator, memory = section 5 of SCHEMA.md. The ten-school map itself is background only. Take the testable mechanisms, not the labels.

### Add now (established)

| # | Item | Part | Status | Evidence |
|---|---|---|---|---|
| A1 | Treat a plan as revisable. When a step output contradicts the plan, re-plan the remaining steps from the new state; never execute a stale plan. The trigger is a code-detected failure, which is already G1 and G2. This confirms them for multi-step tool tasks | G1, G2, S5 | [E] | d01, d02, d04, d05 (K19, K20) |
| A2 | Verify fluent answers on trap items in a fresh context against raw data. Fluency and coherence are not evidence of being right | G5, G10, S8 | [E] | c08, d13, d14, d15 (K13) |
| A3 | Ground framework fills (SWOT, Five Forces, tables) in supplied data with a source tag per claim, checked by code | S1, S4, G3 | [E] that models fill from memory; the fix is [S] | a21, b27, c11 (K14) |
| A4 | Add a loop and meltdown guard for long-horizon runs: repeated-state detector, summary-and-reset | G6, memory | [E] on failure loops; the fix is [S] | c13, c14, c15 (K16) |
| A5 | Do not add role agents (CEO, CFO personas) | G4, G9, 4b | [S] vendor claim only; matches 4b | a25 (K17) |
| A6 | Do not add a generic "how to use AI" prompt guide; it lowered accuracy on the trap case | G7 | [S], consistent with 4b | d13 |
| A7 | Do not add a persistent written strategy plan updated on a schedule | G1, G7, G11 | [S], one test; hold until tested | d11 |

### Test first

| # | Item | Part | Status | Evidence |
|---|---|---|---|---|
| T1 | One short plan at S0 versus no plan, at equal tokens, split by task predictability | S0, S1 | [C] | d01, d02, d06, d11, b01-b04 (K04, K05, K19, K21) |
| T2 | Plan-then-revise versus plan-only versus revise-only at equal tokens (the revise-only arm is missing in the literature) | S5, O | [S] | d01-d05, a18 (K07, K20) |
| T3 | Predictability gate: plan depth set by whether step outputs depend on unseen data | S0 | [S] | d02, d04, b04, b21 (K05) |
| T4 | Umbrella frame (goal plus constraints, steps chosen later) versus a rigid step list | S0 | [S] | a04, b18 (K18) |
| T5 | Sample-then-aggregate pairwise judging versus one judgment, at equal tokens, for ranking options | S7, G5 | [C] | a20, d07, d08, d12 (K10, K11, K12) |
| T6 | Diversity step: force one option per unused input before selecting | S3, G12 | [S] | d10, c18 (K22) |
| T7 | Fresh-context verify versus same-chat verify on trap items | S8, G5 | [S] | d15 (K23) |
| T8 | School-specific prompt framings (design, positioning, learning) versus plain prompts | S1 | [S], no evidence | d18 (K02) |
| T9 | Tell the model rivals are bounded humans, not ideal reasoners, in strategic games | S1 | [S] | a24 (K15) |
| T10 | Allow plan edit on a contradicting mid-task fact versus locking the plan after S0 | S0, S5 | [S] | a09, a10 (K08) |

## 8. Concrete tests on our bench

All tests: both arms use the same token cap per item, counting setup, retries and judge calls (G7). Use at least 3 seeds. Report effect size with an interval, not only a mean.

| Test | Item type | Arms (equal tokens) | Metric | Expected effect |
|---|---|---|---|---|
| T1 plan step | Multi-step tool tasks, half with fixed outputs, half with changing outputs | A: no plan. B: plan once, then act | Task success, split by predictability | Small gain on fixed tasks (about +3 points, from d06). Zero or loss on changing tasks (WebShop 17.0 vs 32.0) |
| T2 plan then revise | Same items | A: plan only. B: revise only (ReAct plus re-think on failure). C: plan then revise on code-detected failure | Success; tokens used; number of re-plans | C above A and B. The gap to the better single arm is the missing number. Literature hints at +10 points (d05), not token-matched |
| T3 predictability gate | Same items | A: always plan fully. B: gate sets depth (1-2 steps if outputs depend on unseen data) | Success; stale-plan failures | B higher on changing tasks, equal on fixed |
| T4 umbrella vs step list | Open tasks with a goal and many valid routes, with a mid-task fact change injected | A: rigid step list. B: goal plus constraints, steps chosen one at a time | Success after the change; constraint violations | B recovers more often (guess: +5 to +10 points) |
| T5 aggregate judging | Ranking sets of 30 to 60 options with a held-out human or outcome ranking | A: one pairwise judgment per pair. B: k short pairwise judgments in both orders, win count | Spearman with held-out ranking | Positive with weaker models (d07), null with the strongest (d12). Run both sizes |
| T6 diversity step | Open decision items with a hidden better option (like FuzzyDecisionBench openings) | A: direct choice. B: force one option per unused input, then code selects by simulation or checker | Share reaching the better option; mean outcome | B finds the non-obvious option more often. Baseline convergence: 7 of 11 models took the obvious one (d10) |
| T7 verify in fresh context | Trap items where the fluent answer is wrong (like d13), plus non-trap items | A: no verify. B: same-chat verify. C: fresh-context verify with raw data only | Accuracy on trap items; accuracy on non-trap items (harm check) | C recovers part of the 19-point loss; B does not (d15) |
| T8 school prompts | Mixed strategy-style questions with graded answers | A: plain. B: designer, analyst, learner framings | Accuracy | Expected null. Run to close the gap (d18) |
| T9 bounded rival | p-beauty contest and simple sequential games | A: plain. B: told rivals are human and bounded | Distance of guess from the human mean and from the best response | B moves guesses up toward the best response (a24: models guess too low) |
| T10 early lock | Tasks with a contradicting mid-task fact | A: plan locked after S0. B: plan editable on contradiction | Failure rate after the fact | A fails more. Large and cheap |
| A3 provenance | Table fills from supplied data | A: free fill. B: source tag per cell checked by code | Share of cells whose claim is in the input; error rate | B higher on provenance, equal or higher accuracy |

## 9. What does not transfer, and why

- **Firm-level planning meta-analyses.** They correlate planning with firm revenue and return over years. An agent solves a task in minutes. The d values (0.20 to 0.40) do not carry over. Only the direction (small positive, moderated by environment) is a hypothesis.
- **Causality.** Human data cannot say planning causes performance (Van Gelderen: both directions). An agent bench can: we control the arm.
- **The ten-school labels.** No evidence ties a label to agent behaviour. "Act as a positioning strategist" is a persona prompt, and personas are excluded where answers are single and exact (G4).
- **Case-based typology.** Mintzberg and Waters' eight types come from 11 cases and were never rated for reliability (a03). A code-logged deliberateness ratio (4.1) replaces them.
- **Power, cultural and environmental schools.** They describe bargaining, shared belief and external selection inside organisations. A single agent has no coalition or culture. Only the multi-agent, intra-firm alignment angle exists (c20), and it is conceptual.
- **Configuration and transformation.** Long cycles of stability then change have no single-agent analogue within one task.
- **Debate and many-role strategy simulations.** Excluded by G9 and the correlated-error finding.
- **Investor ratings as truth.** Csaszar's evaluators rated text, not outcomes (a19). The LLM edge may reflect writing polish. Our bench uses checkable answers.
- **The BCG consultant trap result.** One task, one 2023 model (d13). The mechanism (fluent wrong answer) likely transfers. The magnitude (-19 points) does not.
- **Game-theory strategy** (a24) is a different notion of strategy.

## 10. Open questions

1. Does an explicit plan step help at equal tokens, and does the benefit vanish when tool outputs change (gap 1)? Partly closed by d01-d05, never token-matched.
2. Is plan-then-revise better than revise-only at equal tokens (gap 2)? The revise-only arm is missing.
3. Do the LLM plan-writing results hold with frontier models and more than 10 plans (gap 4)? No replication found.
4. Do school-specific prompts change answer quality (gap 5)? No test found. The search was partial because the APIs were rate limited.
5. Does a fresh-context verify step remove the 19-point loss (gap 6)?
6. What drives convergence on conventional strategy, and can a diversity step reduce it (gap 7)?
7. Which planning moderators map to agent tasks (gap 8)? Environment predictability is the clearest (WebShop vs TextCraft). Task interdependence maps to sub-task dependence. Neither is directly measured.
8. Were Mintzberg-Waters types ever coded with counts (gap 9)? Ehn and Zheng (2006) was not read.
9. Why does aggregation help in Doshi (2023 models) and not in Csaszar, Peterson and Wilde (frontier models)? Task, model age or sample size?
10. How many samples does aggregation need? Doshi report only three aggregation levels (d08).
11. Human moderators conflict: Hamann finds planning helps more under high uncertainty, Frese and Mintzberg and Waters expect less. Which one has an agent analogue?
12. Do the Doshi and Csaszar judgment results measure judgment or familiarity with training data? Only c06 uses after-cutoff items.

## 11. Sources

[V] = opened and read this session. [M] = snippet, abstract or summary page only.

| Source | Mark | URL |
|---|---|---|
| Mintzberg and Waters 1985, Of strategies, deliberate and emergent (a01-a07, b09, b15, b17, b18) | [V] | https://www.creaciondeestrategia.com/wp-content/uploads/2022/02/Mintzberg-y-Waters_1985.pdf ; https://doi.org/10.1002/smj.4250060306 |
| Mintzberg 1990, The design school (a08-a11, b07) | [V] | https://www.creaciondeestrategia.com/wp-content/uploads/2022/02/Mintzberg_1990.pdf ; https://doi.org/10.1002/smj.4250110302 |
| Ansoff 1991, Critique of Mintzberg's design school (a12, a13, b08) | [V] | https://www.creaciondeestrategia.com/wp-content/uploads/2022/02/2.-Ansoff_1991.pdf ; https://doi.org/10.1002/smj.4250120605 |
| Mintzberg and Lampel 1999, Reflecting on the strategy process (a14, a15) | [V] | https://sloanreview.mit.edu/article/reflecting-on-the-strategy-process/ |
| Puyt 2026, Mintzberg on the influence of Ansoff (a16, a17) | [V] | https://mintzberg.org/sites/default/files/article/download/strategic_change_-_2026_-_puyt_-_perspectives_in_strategy_mintzberg_on_the_influence_of_ansoff-2.pdf |
| Brews and Hunt 1999, Learning to plan and planning to learn (a18, b06) | [M] | https://sms.onlinelibrary.wiley.com/doi/abs/10.1002/(SICI)1097-0266(199910)20:10%3C889::AID-SMJ60%3E3.0.CO;2-F ; https://ideas.repec.org/a/bla/stratm/v20y1999i10p889-913.html |
| Csaszar, Ketkar, Kim 2024, AI and strategic decision-making (a19, a20, b11, b12, b25, b26, c01-c03, c24, d09) | [V] | https://arxiv.org/abs/2408.08811 |
| Csaszar et al. 2024 Five Forces illustration (c04) | [M] | https://arxiv.org/abs/2408.08811 |
| Brath, Jonker, Bradley 2024, Strategic management analysis by LLM (a21, a22, b13, b27, c11) | [V] | https://arxiv.org/abs/2409.06643 |
| Doshi, Bell, Mirzayev, Vanneste 2025, Generative AI and evaluating strategic decisions, study details (d07, d08) | [V] | https://discovery.ucl.ac.uk/id/eprint/10198793/ |
| Doshi et al. 2025, publisher and SSRN pages (a23, c05, c27) | [M] | https://sms.onlinelibrary.wiley.com/doi/10.1002/smj.3677 ; https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4714776 |
| Alekseenko et al. 2025, Strategizing with AI: a beauty contest (a24) | [V] | https://arxiv.org/abs/2502.03158 |
| Wang and Zhang 2025, BusiAgent (a25) | [V] | https://arxiv.org/abs/2508.15447 |
| Cheung 2024, A reality check of LLM in business (a26) | [V] | https://arxiv.org/abs/2406.10249 |
| Schwenk and Shrader 1993, meta-analysis (b01, b20) | [V] | https://members.bestbusinesscoach.ca/wp-content/uploads/2022/11/Effects-of-Formal-Strategic-Planning-on-Financial-Performance-in-Small-Firms-A-Meta-Analysis.pdf |
| Boyd 1991, Miller and Cardinal 1994, Brinckmann et al. 2010, via Frese et al. 2012 (b02, b03, b21) | [V] secondary | https://www.cebma.org/assets/Uploads/Frese-et-al-EBE-Trends-in-Entrepr.pdf |
| Hamann, Halw, Guenther 2023, SMJ 44(7) (b04, b22) | [M] abstract and summary | https://sms.onlinelibrary.wiley.com/doi/full/10.1002/smj.3476 |
| Capon, Farley, Hulbert 1994 (b05, b19) | [V] | https://business.columbia.edu/sites/default/files-efs/pubfiles/667/667.pdf |
| George, Walker, Monster 2019, via Wikipedia Strategic planning (b10, b24) | [M] | https://en.wikipedia.org/wiki/Strategic_planning |
| Ehn and Zheng 2006, thesis (b16, d17) | [M] not read | https://www.diva-portal.org/ |
| Moneta 2026, Porter Five Forces in LLM advice (b14, c21) | [M] | https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7556958 |
| Csaszar, Peterson, Wilde 2026, Strategic foresight of LLMs (c06, c07, c28, d12) | [V] | https://arxiv.org/abs/2602.01684 |
| Dell'Acqua et al. 2026, Jagged technological frontier (c08, c10, d13, d14) | [V] | https://www.hbs.edu/ris/Publication%20Files/dell-acqua-et-al-2026-navigating-the-jagged-technological-frontier_5c589c8c-fbb5-458f-b285-c944746cd717.pdf ; https://pubsonline.informs.org/doi/10.1287/orsc.2025.21838 |
| Dell'Acqua summary pages and subgroup figures (c09, c26) | [M] | https://businessdatasolutions.github.io/ai-wiki/sources/2026-04-28-dellacqua-jagged-technological-frontier |
| Randazzo et al. 2025, persuasion bombing, HBS WP 26-021 (d15) | [M] summary page | https://aiinstitute.hbs.edu/persuasion-bombing-why-validating-ai-gets-harder-the-more-you-question-it/ |
| Ghisellini et al. 2025, Recommending actionable strategies (c12, d18) | [V] | https://arxiv.org/abs/2501.14634 |
| Backlund and Petersson 2025, Vending-Bench (c13, c14, c25) | [V] | https://arxiv.org/abs/2502.15840 |
| Pan et al. 2026, Business Arena (c15, c16, c25) | [V] | https://arxiv.org/abs/2608.08621 |
| Choi et al. 2026, FuzzyDecisionBench (c17-c19, d10, d11) | [V] | https://arxiv.org/abs/2612.02437 |
| Broestl et al. 2025, Intra-firm LLM alignment (c20) | [V] | https://arxiv.org/abs/2505.18779 |
| Morales 2026, From synthesis to system (c23) | [M] | https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7384198 |
| Prasad et al. 2024, ADaPT (d01-d03) | [V] | https://arxiv.org/abs/2311.05772 |
| Erdogan et al. 2025, Plan-and-Act (d04, d05) | [V] | https://arxiv.org/abs/2503.09572 |
| Wang et al. 2023, Plan-and-Solve prompting (d06) | [V] | https://arxiv.org/abs/2305.04091 |

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 8 established claims: 7 confirmed as written, 1 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **E17.06-K05** (reworded: the sources support less). Final sentence is reversed: Hamann et al. report HIGHER planning effects under high environmental uncertainty; 'weaker when unpredictable' is only Frese et al.'s speculation about why new firms gain less. Established vs new (d .24 vs .13), manufacturing and larger firms, uncertainty avoidance and task interdependence are supported. Corrected claim: The planning-performance effect is moderated: established firms gain more than new firms (d .24 vs .13, Brinckmann et al.), and Hamann et al. find manufacturing and larger firms gain more, with task interdependence and uncertainty avoidance as moderators; Hamann et al. also find larger effects under high environmental uncertainty, while Frese et al. only speculate that planning pays off less for new firms because the environment is less predictable.
- **E17.06-K02** (now single-source: only one opened source, code check).
- **E17.06-K14** (now single-source: only one opened source, code check).
