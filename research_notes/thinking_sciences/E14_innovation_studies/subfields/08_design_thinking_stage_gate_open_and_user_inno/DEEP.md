# Design thinking, stage-gate, open and user innovation: deep document

*Subfield E14.08. Written from evidence_a-d.jsonl (a01-a27, b01-b35, c01-c28, d01-d16), claims.jsonl (K01-K22) and critique.md in this folder. Ids like a03 are evidence lines; K10 is a claim. Why it matters for our agent: background, plus a small set of testable ideation levers. Nothing here changes SCHEMA.md until a test in UNKNOWNS.md passes.*

## 1. What it is

This subfield covers four teachable innovation processes from management and design research.

- **Lead-user method** (von Hippel, Urban): find users whose needs run months or years ahead of the market, and use their solutions as the seed for new products.
- **Open innovation** (Chesbrough, Laursen and Salter): firms use ideas and paths to market from outside as well as inside.
- **Stage-Gate** (Cooper): a fixed sequence of work stages, each ending in a gate where management decides go, kill, hold or recycle.
- **Design thinking** (Brown, IDEO, Stanford d.school, double diamond): empathise with users, define the problem, diverge to many ideas, converge on a few, prototype, test.

All four are human-organisation methods. The evidence is mostly surveys, a few field tests and case studies. For our agent the useful part is narrow. It is the **ideation step**: how to get many different ideas, how to pick good ones, and whether outside input or staged diverge-then-converge structure helps. The newest evidence (2023-2026) is LLM ideation studies, and it is richer than the old human evidence.

Our schema already has the matching parts: S3 GENERATE in open mode (isolated attempts, history of directions), O1-O8 operators at an impasse, G8 (novelty judged by running, not by a model's opinion), G4 (samples from one model are not independent), G9 (no debate), and section 4b (creativity training prompts do not work).

## 2. History and theories in depth

**Lead users (1986-2006).** Von Hippel proposed that users, not manufacturers, often invent the first versions of new products. Lead users face needs early and gain much from a solution. Urban and von Hippel (1988, a01-a02) ran the founding test on printed circuit board CAD (PC-CAD). 23% of responding user firms had built their own in-house PC-CAD, and one firm spent more than 25 man-years on it. Experts from five lead-user firms (Raytheon, DEC, Bell Labs, Honeywell, Teradyne) designed a concept. A wider sample then compared it to commercial products. Later work: Lilien et al. 2002 (b29) found 3M lead-user projects forecast about $146M sales after five years, over 8 times the traditional average. Franke, von Hippel and Schreier (2003, 2006; b30, d08, d09) split the lead-user idea into two parts, "ahead of the trend" and "high expected benefit". Only the first picks out commercially attractive ideas.

**Open innovation (2003-2024).** Chesbrough (2003, a27) argued from cases (Xerox, IBM, Intel) that ideas should flow in and out. Laursen and Salter (2006, a03-a04) gave the first large test. Search breadth and depth help, then hurt. Meta-analyses (b26-b28) found a small positive link to performance. Cooper (2008, a06) then bolted open ideas onto Stage-Gate. Failure cases are under-studied (b35).

**Stage-Gate (1980s-2016).** Cooper's process (a05) splits a project into stages with gates between them. It later became "spiral" and then agile hybrids (d12). Evidence is descriptive: only 33% of firms have tough gates throughout, and only 56% of projects meet sales targets. Adoption surveys put use at 54-88% (a06, a07). The one quantitative test of gate hardness (Sethi and Iqbal 2008, d11) says strict gate criteria hurt novel products.

**Design thinking (2008-2025).** Brown (2008, a08) popularised it as an essay. A systematic review of 164 articles (a09) found 3 to 6 stage models that share one core: gather user data, generate ideas, test with prototypes. Evidence of firm-level benefit is self-report surveys (a10). Education meta-analyses show learning gains (b19, b20, b32).

**LLM era (2023-2026).** Starting with Girotra et al. (2023, c01), a stream of studies asked whether LLMs can ideate. The main lines: average quality (high), diversity (low), novelty (mixed), judge reliability (poor), and the ideation-execution gap (ideas do not survive being run).

## 3. Core findings with exact numbers

Status key: established = two or more independent sources agree; single = one source; contested = sources disagree or numbers are fragile; human-only = no LLM test.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Lead-user concept beats alternatives in a field concept test | 78.6% first choice (t=12, p<.01); constant-sum preference 2.60, 39% above own system, over twice the best commercial (only 10% level, t=2.1); purchase probability 51.7% | a01, a02 (Urban and von Hippel 1988) | established, human-only (one industry; K10) |
| Lead-user forecast at a firm | $146M five-year forecast, over 8x traditional projects | b29 (Lilien 2002, abstract) | single, human-only, forecast not sales |
| "Ahead of trend" predicts attractive user ideas; "high expected benefit" does not | kite surfing N=456, 88 innovators; ahead-of-trend coef 1.370 p<.001; expected benefit -0.007 ns; expert kappa 0.12 | d08, b30, d09 | established, human-only |
| Search breadth and depth: inverted U | UK N=2707 usable (survey to 13,315, 41.7% main-mailing response); breadth turning point 11 sources; depth about 3 sources for new-to-world; firms cite about 7 sources, draw deeply on about 1; depth not significant for imitation | a03, a04 | single, human-only (K11) |
| Open innovation and performance | r=0.20 (106 articles, 557,642 firms); inbound 0.23, outbound 0.19, coupled 0.14; absorptive capacity moderates | b26, b27 (abstracts only) | established, correlational |
| Stage-Gate use and rigour | 33% have rigorous gates; 56% of projects hit sales targets; adoption 54-88% by survey | a05-a07 | descriptive, contested |
| Strict gate criteria hurt novel products | 120 Stage-Gate projects; inflexibility leads to learning failure | d11 (abstract only) | single, contested |
| Design thinking and firm performance | direct beta 0.37; DT to capability 0.35; capability to performance 0.78; N about 126-129 | a10 | contested (self-report) |
| Design thinking in STEM education | d=0.876 (18 studies, over 1,600 students); ES 0.810 (44 effect sizes); r=0.436 (25 articles) | b20, b19, b32 | established for students, not transferable |
| LLM vs human ideas, average quality | purchase intent human 40.4%, GPT-4 46.4-46.8%, seeded 49.3% (p<.001); top 40 of 400: 5 human, 15 zero-shot, 20 few-shot | a16, c01, b06 | single lab; contested overall (K01) |
| LLM vs human, pooled across 28 studies | Hedges g=-0.048, CI [-0.257, 0.161], p=.653, I2=98.9%; Egger z=-3.363, p=.001; trim-and-fill g=+0.364 | b01, b02 | contested |
| Moderators of that pool | GPT-4 b=0.499 (p=.008); alternative uses g=0.855; creative writing g=-0.717 | b03, b04 | established |
| Human plus GenAI | g=0.273 (21 obs); diversity g=-0.863 (6 obs) | b05, c14 | contested on benefit; diversity loss established |
| LLM pools less diverse | diversity score humans 0.773, GPT-4 zero-shot 0.585, GPT-4o 0.679, o3-mini 0.495; less diverse in all 5 datasets | b09, b11, c24 | established (K02) |
| Prompt levers on diversity | random personas 0.757; human-picked problem 0.739; random constraints 0.735; CoT 0.698 vs zero-shot 0.679; best still below humans | b10, c03, c05 | established (K03) |
| Scaling ideas | nearest-neighbour distance 0.546 (N=100) to 0.478 (N=1000); about 200 unique of 4,000 seeds (5%) at cosine 0.8 | c04, b14, c28 | established (K04) |
| Novelty at idea level | human 40.6% vs LLM 36.7% and 36.1% (p=.008, p<.001); style rewrite effect B=0.009 ns | b08, b07 | contested vs Si (K01) |
| Expert-rated research ideas | novelty human 4.84, AI 5.64 (p<.01), reranked 5.81; feasibility 6.61 vs 6.34 ns; 79 reviewers, 298 reviews | a18, b13, c07 | single (K07) |
| Ideas do not survive execution | AI drop 1.049 novelty, 1.760 excitement, 1.879 effectiveness; human about 0; 43 experts, 100+ hours | c09, d05 | single (K06) |
| LLM judges of ideas | 2024: balanced accuracy 45-53% (c08); 2026 best 72.6% overall, 68.5% novelty, 64.6% feasibility, vs expert-expert about 55%; novelty verdicts swing over 50 points with wording | d01-d03, c08 | established (K05) |
| Different LLMs are alike | pairwise similarity 71-82%, 70+ models; two LLM ideas cos 0.83 vs 0.72 and 0.78 to human idea | d13, d14 | established (K20) |
| Thinking mode and bridge ideas | bridge share Qwen3-8B 49.7% to 71.1%; humans 12.1% vs LLMs 47.1-64.2% | d14 | single |
| Staged design-thinking prompt | Diamond of Thought order IO < CoT < DoT; vs humans total p=0.89, innovation lower p=0.017; 4 tasks, 6 raters | a19, c16 | single (K09) |
| Multi-agent design thinking vs IDEO | originality 5.2 vs 3.8, practicality 5.2 vs 4.4 (7-point, 5 raters, p<.05) | c15 | single, tiny |
| Retrieval sign depends on domain | win rate with tool: CS 86, NLP 12, chemistry 38 | c17, d15 | single (K19) |
| Select-then-refine on a 3B model | +1.90 strong non-duplicate ideas; -895 tokens per strong idea; vs random subset ns | d06 | single (K21) |
| Simulated users find needs | latent needs per agent 10.875 / 9.875 / 8.825 vs lower human baseline; classifier precision 1.00 recall 0.85 on 40 needs | a14, a15 | single (K16) |
| Synthetic consumers | 90% of human test-retest correlation; KS above 0.85; 57 surveys, 9,300 responses; without demographics correlation attainment 50% vs 92% | b21, b22 | single (K15) |
| AI costs the human | confidence median 3 vs 4 (p=.021), N=35 with 44.5% attrition; analogue teams over 2x ideas per student, N=39 | a24, a25 | contested, small |
| Copilot and open source | +6.816 commits/quarter (39.55%) TWFE; 28.40% synthetic DiD; 1,187 pairs | a23 | single (K18) |
| Field screening | effort cut 28.4%, only 3.8% from LLM; 74,436 ideas, 153 contests | d04 | single, abstract only |
| No LLM creativity gain over time | 3 of 1,061 AUT answers (0.28%) in top 10% of humans | b15 | single |

## 4. Mechanisms and models

Each model below is written so an engineer could build it.

**4.1 Lead-user pipeline (adapt as "extreme-case consultation").**
1. Define the trend and the target problem.
2. Screen a pool of cases by "ahead of trend" (a measurable lead on the trend), not by "expected benefit". The kite-surf data (d08) says only the first predicts attractiveness.
3. Take the 5-10 most ahead cases and let them design the solution (a02 used five firms).
4. Test the result on the broad sample.

Agent analog: when a task has a pool of cases (past problems, edge-case inputs, user logs), rank them by distance ahead of the typical case. Show the extremes to the generator before it designs. Untested for agents.

**4.2 Inverted-U search budget.** Model innovation gain as a concave function of the number of external sources, with a peak at a modest count (11 in the UK data) and a depth peak near 3 for radical work (a03). Agent analog: retrieval count k and reading depth d. Sweep k and d at equal tokens, look for a peak, then fix k at the peak. The human peak does not transfer as a number; only the shape is a hypothesis.

**4.3 Stage-Gate as a state machine.** Stages of work, gates with explicit criteria, outcomes go, kill, hold, recycle. The schema already has this (S4 TEST, S7 SELECT, S8 VERIFY, G6 never abstain). The one new question: do hard kill rules beat soft review? Sethi and Iqbal (d11) say hard criteria hurt novel work because of inflexibility and learning failure. So kill rules may fit routine tasks with a check, and may hurt open tasks. Implementation: gate = code function returning go, kill, recycle based on a checked criterion; compare to a soft gate where the model reviews and may override.

**4.4 Double diamond (diverge-converge twice).** Diamond 1: understand the problem (diverge on framings, converge on one). Diamond 2: solve it (diverge on ideas, converge on one). Diamond of Thought (a19, c16) runs multi-round diverge-converge with retrieval from a prototype database. Liu et al. (c15) use role-playing agents for Empathize, Define, Ideate, Prototype. Rosenbaum et al. (a20) use a divergent persona then a convergent persona. Implementation: separate calls per phase, each with its own instruction, code carries a list between phases; the converge step applies a fixed rubric or a check, not the generator's taste (G8).

**4.5 Diversity levers for a divergent step.** From b10, c03, c05, c06:
- random persona per sample (best, 0.757 vs human 0.773);
- random constraint per sample (0.735);
- chain-of-thought before idea (0.698 vs 0.679);
- human-picked problem framing (0.739);
- independent sessions, never "give me 10 more" in the same context (c06: no knowledge partition across "people" and fixation on early ideas are the two causes);
- dedup by embedding cosine (threshold 0.8 in Si et al.) and resample until the unique count stops rising.

Cost: personas and constraints are nearly free in tokens. Diversity here is an embedding proxy. It was never tied to downstream quality.

**4.6 Select-then-refine (d06).** Generate 16, pick a diverse 4 by maximal marginal relevance, refine only those, dedup. Gain over refine-all: +1.90 strong ideas and fewer tokens per strong idea, on a 3B model with the model as its own judge and nothing executed. It is a cost-saving pattern, not a quality result.

**4.7 Execution-based filter.** Si et al. (c09) show plausibility ratings do not predict post-execution scores. Implementation: run the idea (code, calculation, simulation) and score the output with a check. This is G8 and G3 in practice. No tested critic shrinks the gap (d05).

**4.8 Simulated users.** Elicitron (a13-a15): agents role-play users, act through a scenario, are interviewed; serial generation with a diversity steering prompt gave the widest coverage; a criteria plus chain-of-thought prompt classified latent needs. Semantic similarity rating (b21): ask for free-text purchase statements, embed, and compare to anchor statements, instead of asking for a 1-5 rating. Without demographic personas the ranking is lost (b22). Both are single-source.

## 5. What holds up

**Held up (several sources).**
- LLM idea pools are less diverse than human pools. Every dataset tested, GPT-3 to GPT-4o, reasoning models, 70+ models (b09, c24, d13). Thinking mode widens the gap in one study (d14).
- Scaling samples does not fix it (c04, b14, c28). Note c04 reports no plateau at 1,000 ideas in nearest-neighbour distance, while Si et al. report a plateau in unique ideas at about 5%. These are different measures. Both say volume has low yield per token.
- Prompt levers help partly and none reaches human diversity (b10, c03, c05).
- A second LLM is not an independent source (d13, d14). This matches schema G4.
- LLM judges are poor at novelty. 2024 near chance (c08); 2026 frontier judges 54-73% against about 55% expert-expert agreement (d01), unstable under prompt wording, and favouring model-written text (d02, d03).
- Human plus AI collaboration reduces idea-set diversity (g=-0.86, b05). Only 6 observations.

**Contested.**
- Average LLM idea quality. Single studies favour LLMs strongly (a16, a18). The pooled meta-analysis is null (g=-0.05, I2=98.9%). The trim-and-fill estimate +0.36 is a model assumption. Rater type changes the sign: purchase intent favours LLMs, novelty rated by people favours humans (b08), expert novelty favours LLMs (a18).
- Whether AI helps humans in collaboration (g=0.27 overall, but creative writing g=-0.72).
- Whether design thinking helps firms. Evidence is self-report and education only (a10, b19).
- Whether hard gates help (K14).

**Failed or weak points.**
- Ideation-execution gap: the same group reversed its headline. Ideation judged more novel (a18), execution judged worse (c09). The rank flip is not significant at N=43 (d05).
- Agent Ideate tool use flips sign between domains (86% vs 12%), with no tested cause (d15).
- No failed replication of lead-user or open-search results was found. The suspected Spaeth et al. replication could not be fetched (d10). This is absence of evidence only.
- LLM creativity did not rise over 18-24 months in one study (b15).
- Rewriting human ideas in LLM style did not raise ratings (b07), so LLM quality is not just better pitching.

**Interventions that worked (LLM).** Seeded few-shot examples (49.3 vs 46.4% purchase intent), random personas, random constraints, CoT for diversity, iterative retrieval planning (Nova, c11: 3.4x more unique novel ideas, LLM-judged), diverse selection before refinement (d06).

**Interventions that did not work or are unproven.** Raising temperature (c06 says it does not fix fixation), eccentric personas beyond a point (b10), human reranking of AI ideas (a18: novelty 5.81 vs 5.64, little gain), LLM self-evaluation as judge (b14, c08), adding more models for diversity (d13).

**Moderators.** Model (GPT-4 better than older, b03). Human comparison group (laypeople lose to AI, academics beat AI, b03). Task (alternative uses and brainstorming favour AI, creative writing favours humans, b04). Rater type and rubric (see above). Domain for retrieval (d15). Absorptive capacity for open innovation (b27). Culture for new product success (b17: market culture r=.463, hierarchy .104).

## 6. Language models

**How they behave.**
- Quality: GPT-4 beat students on purchase intent, 46.4-49.3% vs 40.4%, and supplied 35 of the top 40 of 400 ideas (a16, c01). One product domain, survey raters.
- Novelty: expert research reviewers rated LLM ideas more novel (5.64 vs 4.84, a18). Customer-style novelty ratings went the other way (36.7% vs 40.6%, b08).
- Diversity: GPT-4 zero-shot 0.585, GPT-4o 0.679, Claude Sonnet 3.5 0.682, GPT-3.5 Turbo 0.680, o3-mini 0.495, humans 0.773 (b11). The reasoning model was the least diverse.
- Duplicates: 4,000 seeds gave about 200 unique ideas (5%, b14).
- Homogeneity across models: 71-82% similarity (d13).
- Newer models: bridge-type ideas 47-64% of LLM ideas vs 12.1% for humans; thinking mode raised the share (Qwen3-8B 49.7% to 71.1%, d14).
- Creativity over time: no gain over 18-24 months (b15).

**What changed behaviour, by how much.**
- Few-shot seeding: +2.9 points purchase intent (46.4 to 49.3).
- Random personas: diversity 0.679 to 0.757 (+0.078).
- Random constraints: 0.679 to 0.735 (+0.056).
- Chain-of-thought: 0.679 to 0.698 (+0.019). Reachable unique ideas about 3,700 to 4,700 (c05, c27).
- Iterative retrieval: 3.4x unique novel ideas (c11, LLM judges).
- Staged DoT prompt: beat CoT and zero-shot on GPT-4, tied humans on total score, below humans on innovation (a19; 6 raters).
- Diversity-aware selection: +1.90 strong ideas on a 3B model (d06).
- Tool use: +72 points win rate in CS, -76 in NLP (d15).
- Execution: AI ideas lost 1.05-1.88 points (c09).

**Judging.** Models as judges: 2024 near chance (45-53%, c08); 2026 best 72.6% (d01) but unstable (d03) and inflating model-written ideas (d02). Use only as a pre-filter.

**Simulation.** Synthetic consumers reach 90% of test-retest correlation with semantic similarity rating (b21). Elicitron agents find more latent needs than a prior human baseline (a14, different raters).

**Caveat on age.** Most evidence is GPT-4 class (2023-24). Few tests use 2025-26 frontier models, and those that do (d01-d03, d14) concern judging and idea mix, not outcome quality.

## 7. What our agent should take

Status: [E] established, [S] single-source, [C] contested.

### Add now (established)

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| Treat a second LLM or extra samples from the same model as non-independent sources of ideas. Confirms G4 and G9. | G4 | [E] | d13, d14, K20 |
| Never use the generating model, or any LLM judge, as the final selector of idea novelty. Use runs and checks. Confirms G8. | G8 | [E] | c08, d01-d03, b14, K05 |
| In open mode, deduplicate ideas by embedding at a fixed threshold (about 0.8 cosine) and stop sampling when the unique count stops rising. | S3 open mode | [E] | b14, c28, c04, K04 |
| In open mode, isolate attempts (fresh context per sample). Do not ask for "more ideas" in one thread. | S3 | [E] | c06, b10, K03 |
| Add cheap diversity inputs to open-mode attempts: random persona or random constraint per attempt. Gains are measured on an embedding proxy; count as proven for diversity only. | S3 / O1 | [E] for diversity only | b10, c03, K03 |
| Do not count design-thinking education or survey results, or open-innovation correlations, as evidence for agent design. | none | [E] | b19, a10, b26, K12, K13 |

### Test first

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| Execution-based scoring of ideas instead of plausibility. Strongest idea in this field. | G8 / S4 | [S] | c09, d05, K06 |
| Diverge-then-converge staging (double diamond) vs flat CoT at equal tokens | S3-S5 | [S] | a19, c16, K09 |
| Extreme-case consultation (lead-user analog) before design | O (new), memory | [S] | a02, d08, K10 |
| Retrieval count and depth with a peak (inverted U) | O, S2 | [S] | a03, K11 |
| Retrieval use rule by domain | O | [S] | c17, d15, K19 |
| Diversity-aware select-then-refine | O1 | [S] | d06, K21 |
| Simulated-user critic as a pre-screen, validated on a human panel | O | [S] | b21, a14, K15, K16 |
| Hard kill gates vs soft review | G | [C] | d11, K14 |
| Seeded few-shot examples from a user-contributed pool (quality vs diversity) | S3 | [S] | a16, d13 |
| Persona-simulated multi-role ideation vs single agent (check against G9) | S3 | [C] | b18, c18 |

Each [S] and [C] item has a row in UNKNOWNS.md. Do not add to SCHEMA.md before the test passes.

## 8. Concrete tests on our bench

All arms get the same total tokens, setup cost included (G7).

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 Diversity levers | open-mode ideation prompts (product, puzzle-variant, design tasks) | plain n samples; random persona; random constraint; negative examples of earlier ideas; dedup-resample | unique ideas after cosine 0.8 dedup per 10k tokens; blind quality on a sample | persona and constraint raise unique count 10-30%; no gain if quality falls |
| T2 Execution vs plausibility gate | items where an idea can be run (code, calculation, ARC-style program) | gate on model rating; gate on execution result | final pass rate; correlation of pre-run rating with post-run result | execution gate wins; rating-run correlation low (0.2-0.3 guess) |
| T3 Double diamond vs flat CoT | open and checked tasks, 3 or more independent raters or a check | flat CoT; fixed diverge-converge skeleton with code-held lists | pass rate (checked) or rated quality and diversity (open) | small gain in diversity, none on checked tasks (G11) |
| T4 Extreme-case consultation | tasks with a pool of past cases | no pool; random cases; most-ahead cases | pass rate; hold-out population | gain only if ahead-of-trend cases are chosen, not random |
| T5 Retrieval depth curve | tasks with retrievable sources | k = 0, 2, 5, 11, 20 sources; depth 1, 3, 6 | pass rate or rated quality at equal tokens | rise then fall, or flat |
| T6 Retrieval sign | 3 or more domains | with vs without retrieval | win rate, plus log of whether retrieved text was used | sign differs by domain; find the feature |
| T7 Select-then-refine | open tasks | refine all; random subset; MMR subset | strong unique ideas per 10k tokens, executed | gain small on a frontier model |
| T8 Hard vs soft gate | multi-step tasks, checkable and open | soft model review; hard code gate with kill rule | final pass rate; recoveries | hard wins on checked tasks, loses on open ones |
| T9 Judge audit | idea pairs with execution ground truth | judge prompt as written; reworded; order swapped | agreement with outcome; verdict flip rate | flip rate above 20% means judge is a pre-filter only |
| T10 Simulated user critic | design or requirement tasks with a human panel | no critic; persona critic with free-text ratings; Likert critic | rank correlation with panel | free text beats Likert |

## 9. What does not transfer, and why

- **Firm-level outcome results** (open innovation r=0.20, Stage-Gate adoption, design thinking beta 0.37). They measure organisations, with money, time and people. A single agent has none of these. They are also cross-sectional and self-reported.
- **Education effects** (d 0.81-0.88). They show student learning, not reasoning quality.
- **Numbers like 11 sources and 3 deep sources.** UK manufacturing, year 2000. Only the inverted-U shape is a hypothesis.
- **Lead-user field data.** The 78.6% preference is for a human product concept in one industry. Agents have no lead users unless we build a pool of cases.
- **Human-AI collaboration results** (g=0.27, g=-0.86). The diversity loss comes from humans anchoring on AI output. Our agent is not a human anchored by a second source. d13 suggests the closest analog is LLM-consults-LLM, and there the gain is small anyway.
- **Gates with management politics.** Stage-Gate gates are social decisions. Our gates are code.
- **Design-thinking empathy steps.** Empathy needs real users. Simulated users are single-source evidence.
- **Teaching design thinking by prompting "be creative".** Creativity training fades to d about 0.3 after bias correction (SCHEMA 4b).
- **Purchase intent as an outcome.** It is a survey measure from one category. Our bench has answer checks, not buyers.

## 10. Open questions

1. Does a staged diverge-converge scaffold beat flat CoT on a 2025-26 model, with blind rating and execution scoring? Only a 6-rater test exists (a19).
2. Does the ideation-execution drop of 1-2 points hold outside NLP research ideas, and can a pre-run critic shrink it?
3. Which cheap diversity levers give the most unique, useful ideas per token on current models? Diversity gains are proven on embeddings, not on downstream value.
4. Is there a failed replication of the lead-user or open-search results? None was found; Spaeth et al. 2012 was not read.
5. Do hard gates with kill rules help in LLM pipelines? Only one human survey (d11, abstract) speaks to this.
6. Why does retrieval help in some domains and hurt in others (d15)? Which task features predict the sign?
7. Does simulated-user elicitation predict real user choices outside personal care and requirements work?
8. Does a pool of user-contributed examples add diversity, or do model-written seeds collapse it (d13, d14)?
9. Do LLM judges at 2026 size agree with outcome (not just expert opinion)? Experts themselves agree only about 55%.
10. Does a retrieval pool, unlike a second LLM, restore diversity?

## 11. Sources

[V] = opened and read. [M] = snippet, abstract or second-hand summary only. Evidence ids in brackets.

**Founding and human studies**
- [V] Urban and von Hippel (1988) Lead user analyses. https://web.mit.edu/evhippel/www-old/papers/Lead%20Users%20Eric%20von%20Hippel%20and%20Glen%20Urban.pdf (a01, a02; URL as stored, truncated in the evidence file)
- [V] Laursen and Salter (2006) Open for innovation. https://druid.dk/laursen/papers/laursen_salter2006smj.pdf (a03, a04); [M] https://doi.org/10.1002/smj.507 (b31, d10)
- [V] Cooper (2008) Stage-Gate idea-to-launch update. https://citeseerx.ist.psu.edu/document?repid=rep1&type=pdf&doi=d5a510460686 (a05, a06)
- [M] PMI, PDMA and APQC adoption summaries. https://www.pmi.org/learning/library/winning-new-product-development-projec (a07)
- [M] Brown (2008) Design thinking, HBR. https://hbr.org/2008/06/design-thinking (a08)
- [V] Systematic review of design thinking, 164 articles. https://pdfs.semanticscholar.org/41e7/82fb3d2f5347d591aa664bf35fec1badecf4 (a09)
- [V] Robbins and Fu (2022) Blind faith or hard evidence. https://doras.dcu.ie/26643/1/ (a10)
- [M] STEM education meta-analysis summary. https://link.springer.com/article/10.1007/s10798-025-10005-2 (a11); [V] Muneer et al. (2025), same URL (b20)
- [M] JKM 2025 design thinking consulting projects. https://www.emerald.com/jkm/article-pdf/29/11/32/10317780/jkm-04-2024-0424e (a12)
- [M] Spaeth et al. 2012 draft. https://www.edit.fis.uni-hamburg.de/ws/files/3824428/Spaeth2012_SMJ_draft.p (a26)
- [M] Chesbrough (2003). https://hbswk.hbs.edu/archive/open-innovation (a27)
- [V] Culture and new product performance meta-analysis. https://publications.aston.ac.uk/id/eprint/25867/ (b17)
- [V] Design thinking in STEM meta-analysis. https://www.nature.com/articles/s41599-026-08536-7 (b19)
- [M] Evanschitzky et al. (2012). https://doi.org/10.1111/j.1540-5885.2012.00964.x (b23)
- [M] Henard and Szymanski (2001). https://www.jstor.org/stable/1558530 (b24)
- [M] Montoya-Weiss and Calantone (1994). https://doi.org/10.1111/1540-5885.1150397 (b25)
- [M] Oduro et al. (2021). https://doi.org/10.1142/S136391962130004X (b26)
- [M] Zhang et al. (2024) open innovation antecedents. https://doi.org/10.1111/jpim.12710 (b27)
- [M] Nguyen et al. (2021). https://www.researchgate.net/publication/353888002 (b28)
- [M] Lilien et al. (2002). https://doi.org/10.1287/mnsc.48.8.1042.171 (b29)
- [M] Franke, von Hippel, Schreier (2003). https://doi.org/10.2139/ssrn.367140 (b30, d09)
- [V] Franke, von Hippel, Schreier (2006). https://evhippel.mit.edu/wp-content/uploads/2013/08/franke-et-al-2006.pdf (d08)
- [M] Yu et al. (2024) meta-analysis. https://www.semanticscholar.org/paper/A-meta-analysis-of-the-effects-of-des (b32)
- [M] Design thinking for innovation, 2020. https://doi.org/10.1016/j.jbusres.2020.06.038 (b34)
- [M] Failure cases in open innovation. https://doi.org/10.1093/oxfordhb/9780192899798.013.55 (b35)
- [M] Sethi and Iqbal (2008). https://doi.org/10.1509/jmkg.72.1.118 (d11)
- [M] Cooper and Sommer (2016). https://doi.org/10.1080/08956308.2016.1117317 (d12)
- [M] Von Hippel and Kaulartz (2021). https://web.mit.edu/evhippel/www-old/papers/evh-01.htm (c23)

**LLM and AI studies**
- [V] Ataei et al. (2024) Elicitron. https://arxiv.org/abs/2404.16045 (a13-a15)
- [V] Girotra et al. (2023) and Meincke et al., Wharton ideas study. https://mackinstitute.wharton.upenn.edu/wp-content/uploads/2023/08/LLM-Idea (a16, c01)
- [V] Terwiesch et al. (2026) AI and its impact on creativity and diversity. https://arxiv.org/abs/2607.27553 (a17, b06-b12, c02-c04, c24, c25)
- [V] Si, Yang, Hashimoto (2024) Can LLMs generate novel research ideas. https://arxiv.org/abs/2409.04109 (a18, b13, b14, c07, c08, c28)
- [V] Miao et al. (2024) Diamond of Thought. https://arxiv.org/abs/2410.06972 (a19, c16)
- [V] Rosenbaum et al. (2025) Scaffolding creativity. https://arxiv.org/abs/2510.26490 (a20)
- [V] Rick et al. (2023) Supermind Ideator. https://arxiv.org/abs/2311.01937 (a21)
- [V] Bose (2026) IdeaForge. https://arxiv.org/abs/2605.13311 (a22)
- [V] Yeverechyahu et al. Copilot and open source. https://arxiv.org/abs/2409.08379 (a23)
- [V] Krajcer et al. (2026) hidden costs of AI ideation. https://www.cambridge.org/core/journals/design-science/article/hidden-costs (a24)
- [V] Bunn et al. (2025) ChatGPT vs analogue team. https://www.cambridge.org/core/journals/proceedings-of-the-design-society/a (a25)
- [V] Holzner, Maier, Feuerriegel (2025) meta-analysis. https://arxiv.org/abs/2505.17241 (b01-b05, c14, c26)
- [V] Haase et al. (2025). https://arxiv.org/abs/2504.12320 (b15)
- [V] Zhang et al. (2025) AI creative output. https://arxiv.org/abs/2503.23327 (b16)
- [V] Quan et al. (2026) AI colleagues. https://arxiv.org/abs/2510.23904 (b18)
- [V] Maier et al. (2025) purchase intent. https://arxiv.org/abs/2510.08338 (b21, b22)
- [M] Boussioux et al. (2024) Crowdless Future. https://doi.org/10.1287/orsc.2023.18430 (b33, c12, d16)
- [V] Meincke, Mollick, Terwiesch (2024) Prompting diverse ideas. https://arxiv.org/pdf/2402.01727 (c05, c27)
- [V] Deng, Brucks, Toubia (2026). https://arxiv.org/pdf/2602.20408 (c06)
- [V] Si et al. (2025) Ideation-execution gap. https://arxiv.org/abs/2506.20803 (c09, d05)
- [V] Chen and He (2025) measuring novelty. https://arxiv.org/abs/2504.09389 (c10)
- [V] Hu et al. (2024) Nova. https://arxiv.org/abs/2410.14255 (c11)
- [M] Doshi and Hauser (2024). https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11244532/ (c13)
- [V] Liu et al. (2025) Creative as IDEO. https://computationalcreativity.net/iccc25/papers/iccc25-liu2025creative.pd (c15)
- [V] Kanumolu et al. (2025) Agent Ideate. https://arxiv.org/pdf/2507.01717 (c17, d15)
- [V] Straub et al. (2025) persona multi-agent. https://arxiv.org/abs/2512.04488 (c18)
- [V] De Freitas et al. (2026) Innovating with GenAI (review). https://arxiv.org/abs/2608.07504 (c19); [M] for the second-hand cited works (c20-c22)
- [V] Ideation Arena (2026). https://arxiv.org/html/2608.29696v1 (d01)
- [V] RQ-Bench (2026). https://arxiv.org/html/2606.12071 (d02)
- [V] Sternlicht et al. (2026). https://arxiv.org/pdf/2610.02022 (d03)
- [M] Kireyev et al. (2025). https://doi.org/10.21203/rs.3.rs-7085870/v1 (d04)
- [V] Zhang (2026) budgeted subset refinement. https://arxiv.org/html/2607.14118v1 (d06)
- [V] Combinatorial Creativity (2025). https://arxiv.org/html/2509.21043v2 (d07)
- [V] Artificial Hivemind (2025). https://arxiv.org/abs/2510.22954 (d13)
- [V] Measuring the gap between human and LLM research ideas (2026). https://arxiv.org/html/2607.01233v1 (d14)

Corrections carried from critique.md: 2.81% is the INNIMP mean, not new-to-world; 41.7% is the main-mailing response and 2707 is the usable sample; the constant-sum preference is significant at the 10% level only; a16 and c01 are one study in two versions; c14 and c26 repeat the b-series meta-analysis.

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 6 established claims: 3 confirmed as written, 3 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **E14.08-K02** (reworded: the sources support less). Terwiesch Table shows every listed model below humans (0.773), but the gap ranges from small (GPT-4 Turbo 0.756, Gemini Pro 2.0 and DeepSeek R1 0.752) to large (GPT-4 zero-shot 0.585, o3-mini 0.495), so 'the gap is large ... in every model' is too strong. Corrected claim: LLM idea pools are less diverse than human pools in every model Terwiesch et al. tested, though the gap varies from small (GPT-4 Turbo 0.756, Gemini Pro 2.0 and DeepSeek R1 0.752 vs humans 0.773) to large (GPT-4 zero-shot 0.585, o3-mini 0.495); human-AI collaboration also lowers idea diversity (g=-0.86); different LLMs' answers to open-ended queries are 71-82% similar across 70+ models, and thinking mode widens the gap to the human idea mix (Qwen3-8B bridge share 49.7% to 71.1%).
- **E14.08-K04** (reworded: the sources support less). Numbers are right, but Terwiesch states coverage improves steadily with no plateau at N=1,000 and that scaling would keep closing the gap (hardest human ideas lag), so 'does not close the gap' flips their conclusion; the Si et al. dedup plateau is a different measure. Corrected claim: Scaling LLM ideas improves coverage of the human idea space only gradually and has not closed the gap by N=1,000: mean nearest-neighbour distance from human ideas to the closest GPT-4o idea falls from 0.546 (N=100) to 0.478 (N=1,000) with no plateau yet, while the hardest-to-match human idea only falls from 0.762 to 0.711; separately, Si et al. found only about 200 non-duplicate ideas (about 5%) among 4,000 generated seeds per topic.
- **E14.08-K10** (reworded: the sources support less). Urban-von Hippel and Franke numbers all check out, but the Apache study appears only as a reference in Franke et al. and no Apache test is in the listed sources; 'second-domain tests' therefore covers only kite surfing. Corrected claim: Lead-user ideas are strongly preferred by ordinary users in the founding field test: 78.6% first choice, preference 2.60 (39% above own system), purchase probability 51.7% (lead cluster N=17 vs non-lead N=43 in the subgroup table); preference significance on the constant-sum measure only at the 10% level (t=2.1); a second-domain test (kite surfing, N=456, 88 innovators) supports 'ahead of trend' (coef 1.370, p<.001) but not 'high expected benefit' (-0.007, ns) as predictor of attractiveness; expert agreement on outstanding ideas was weak (Cohen kappa 0.12).
- **E14.08-K12** (now single-source: only one opened source, code check).
