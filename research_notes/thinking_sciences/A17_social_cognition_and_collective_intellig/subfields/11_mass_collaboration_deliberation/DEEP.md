# Mass collaboration, deliberation: deep document

Scope: open collaboration (Wikipedia, open-source, Community Notes), epistemic democracy (Landemore, Page), deliberation research, and the 2022-2026 LLM work that builds consensus tools or tests debate and crowds of models. Evidence ids (a01..d18) refer to evidence_a-d.jsonl in this folder. Claim ids (K01..K24) refer to claims.jsonl. Status tags: [E] established, [S] single-source, [C] contested.

Overlap note: debate versus voting for LLMs is also covered in earlier A17 documents and in SCHEMA.md guardrails G4 and G9. This document adds only what is new here. Links to parallel subfields (not covered here): Group ability and task type; Collective working memory; Red teaming; Shared cognition; Intertemporal and social choice.

Status of the field for our agent: "background only". The one result that matters is that a vote arm at equal tokens must be present in any deliberation test. Most other items here are candidates, not additions.

## 1. What it is

Two linked ideas.

1. **Mass collaboration (open collaboration).** Large numbers of unpaid, loosely coordinated people build a shared product: Wikipedia, open-source software, Stack Overflow, Community Notes (formerly Birdwatch). Tapscott and Williams (2006, "Wikinomics") named the pattern: peer production, openness, sharing, acting globally. The key design question is not "are crowds wise" but "which rule turns many contributions into one good output".

2. **Epistemic democracy and deliberation.** The claim that groups of citizens can find better answers than individuals, either by aggregation (vote, Condorcet jury) or by discussion (deliberation). Landemore (2013, "Democratic Reason"; 2020 "Open Democracy") builds on Hong and Page's "diversity trumps ability" theorem. Deliberative polling and citizens' assemblies (Fishkin) are the field-tested forms.

What changed in 2022-2026: LLMs entered both sides. They (a) act as the facilitator or consensus writer (Habermas Machine, Generative Social Choice, Polis tooling), (b) write notes in open systems (AI Note Writer on X), and (c) are themselves the crowd (multi-agent debate, LLM forecasting crowds, simulated citizens).

For our agent only (c) and the selection rules from (a) and (b) matter. The human findings are context for why the LLM versions behave as they do.

## 2. History and theories in depth

**Condorcet (1785).** If each voter is independently right with probability above 0.5, majority accuracy rises toward 1 with group size. The independence assumption is the weak point. For LLM samples from one model it fails (SCHEMA G4: samples are not independent).

**Galton (1907), Surowiecki (2004).** Median or mean of many independent guesses beats most individuals. Requires diversity of information, independence, decentralisation, and an aggregation rule.

**Hong and Page (2004), Page (2007).** "Diversity trumps ability": a random group of problem solvers can beat a group of the best individuals. Landemore uses it as the core of her epistemic-democracy case. Critiques:
- Thompson (2014, AMS Notices): Theorem 1 as stated is incorrect, trivial once corrected, and the computer experiment shows randomness, not diversity, trumps ability. [M] only (a20).
- Singer (2019) replies: diversity, not randomness (a21, [M] only).
- Romaniega (2023, v3 2025, a18, a19, opened): the theorem needs more hypotheses than the four usually cited (including a one-to-one value function). Group sizes of 10 or 20 may be too small for the law of large numbers the proof needs. The "best individuals are similar" step is an assumption, not a result. Self-published; reply side not opened.
Status: contested [C] (K13). For agents: do not assume diversity helps; measure.

**Deliberative democracy (Habermas, Fishkin).** Reasoned exchange among equals should improve knowledge and legitimacy. Empirical record is mixed (section 5).

**Open collaboration at scale.**
- Giles (2005, Nature): 42 science entries, 162 errors or omissions Wikipedia vs 123 Britannica; serious errors 4 vs 4 (b24, d17; secondary summaries only, paper paywalled). Not peer-reviewed; Britannica disputed it. Later checks are small (4 to 80 entries) and mixed (d17, secondary).
- Shi, Teplitskiy, Duede, Evans (2019, "Wisdom of polarized crowds", b07, b08, opened). Observational.
- Birdwatch / Community Notes (Wojcik et al. 2022, a01-a05, a25) introduced a ranking rule that is the most reusable idea in this subfield: **bridging**.

**Bridging-based ranking.** Instead of counting votes, fit a model that explains each rating by rater viewpoint and keeps only what viewpoint cannot explain. A note is "helpful" only if raters who usually disagree both rate it up.

**LLMs as facilitators (2022-2026).** Bakker et al. 2022 (fine-tuned 70B writes consensus), Small et al. 2023 (Polis plus Claude), Argyle et al. 2023 (chat rephrasing), Tessler et al. 2024 (Habermas Machine, Science), Fish et al. 2023/2025 (generative social choice), Habermolt 2026 (delegate agents), Chooi et al. 2026 (selection from unbounded statement sets).

**LLMs as the crowd (2023-2026).** Du et al. 2023 multi-agent debate; Liang et al. 2023 (MAD with judge); Khan et al. 2024 (debate for weak judges); then the sceptical wave: Smit 2024, Wang 2024, Zhang 2025, Choi 2025 (section 5 and 6).

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Bridging ranking cuts agreement with misleading tweets | Any selection algorithm: 22% less likely to agree (p<.01). Wave 2 matrix factorisation: 41% less likely. 36% less likely to answer "not sure". Strongly disagree 29% (no note) to 44% (note). | Wojcik 2022 (a03) | [S] single randomised study, stated belief only |
| Bridging notes seen as helpful by a more diverse majority than supermajority baselines | About +3 points among Democrats, about +10 among Republicans; 64% of Wave 3 users found chosen notes helpful; nearly 80% helpful or neutral | a04 | [S] |
| Initial Birdwatch volume | 45 weeks: 15,368 notes, 10,321 tweets, 2,558 note writers; 7,544 raters gave 93,560 helpful, 56,328 not helpful, 10,789 somewhat helpful ratings | a01 | [E] descriptive |
| Note scoring model | rating = global + user intercept + note intercept + user-factor . note-factor. Intercept regularised 0.15, factors 0.03. Helpful if note intercept >= 0.40; not helpful if <= -0.08. Raters kept if >=66% of ratings matched provisional labels | a02 | [E] design |
| Field A/B test: annotations reduce sharing | 25-34% less likely to like or retweet annotated tweets; authors say underestimate | a05 | [S] |
| Notes shown reduce reposts (observational) | N=40,900 posts, 654,400 series; ATT -0.612 (99% CI -0.617 to -0.608). By hour: -36.3% (h1), -53.0% (h2), -61.3% (h4), -64.4% (h8), -67.4% (h12). Placebo null. Other cited: -46% (Slaughter), -62% and +103% deletion odds (Chuai, second-hand) | Chuai 2026 (b17), c14 | [E] direction, observational |
| Lab study: expert vs crowd fact-check | N=102; false claims time effect F(1,100)=22.27, p<.001, partial eta2=0.182; condition F=0.51 ns, interaction F=0.23 ns. Retweet intent change ns (p=.135) | Vu and Saling 2026 (b16) | [S] small |
| Notes with external links rated helpful more | Odds ratio 2.33 | Solovev and Proellochs 2025 (b18) | [S] correlational |
| LLM-written notes (field) | 1,614 AI notes vs 1,332 human notes on same tweets; at ideological centre AI coefficient +0.104 (p<.001), about +10 points over 78.5% human centrist helpful rate; tagged argumentative or biased 15.4% vs 22.3%; missing sources 21.8% vs 26.5% | Li and Bakker 2026 (c11, c12) | [S] one platform, one 3-month window |
| AI Note Writer API effect | Daily helpful-note volume +86.0%; Community Writer 41% of proposed, 52% of helpful notes | Miller 2026 (c13) | [S] operator report, snippet-level |
| Debate beats single, reflection, vote (founding) | 3 agents, 2 rounds. Arithmetic 81.8 vs single 67.0, reflection 72.1, majority 69.0. GSM8K 85.0 vs 77.0, 75.0, 81.0. Chess 122.9 vs 91.4, 102.1, 102.2. Biographies 73.8 vs 66.0. MMLU 71.1 vs 63.9 (reflection 57.7). Move validity 45.2 vs 29.3 | Du 2023 (a06, a07) | [C] ChatGPT-era; later work does not reproduce |
| Debate dose response | Gains saturate near 4 rounds; persona agents MMLU 71.1 to 74.2 | a08 | [S] |
| Stated confidence uninformative | Agents give uniformly high confidence | a08 | [S] |
| Debate loses to vote at equal compute | Qwen2.5-7B average: vote 0.7691; decentralised debate T=2 0.7377, T=3 0.7112, T=5 0.7050; centralised T=2 0.6551. Llama3.1-8B: vote 0.7242 vs 0.6929 (T=2), 0.6761 (T=5), centralised 0.5670 (T=5) | Choi 2025 (c04) | [E] with c07, c08, d01-d03 |
| Debate variants that copy the majority recover | Vanilla 0.7332; Conformist 0.7625; Follower 0.7629; oracle-only-toward-correct 0.8236 | c05 | [E] |
| No debate protocol reliably beats self-consistency | GPT-3.5 best-config: MedQA Medprompt 0.65, SoM 0.64, SC 0.60, single 0.60. MMLU SC 0.78, single 0.76, Medprompt 0.74, SoM 0.73. Agreement prompt of 90% gave +15% for Multi-Persona | Smit 2024 (c07, c25, d01) | [E] |
| Same, four models, nine benchmarks | GPT-4o-mini MMLU: CoT 80.73, SC 82.13, SoM 74.73, Multi-Persona 75.47, ChatEval 79.13, AgentVerse 80.40. GSM8K: CoT 93.60, SC 95.67, SoM 94.93. SoM below CoT on all 9 | Zhang 2025 (d02) | [E] |
| Strong single prompt matches discussion | FOLIO-wiki GPT-3.5 best prompt: single 76.09 vs CMD(6) 77.39, Debate(3) 75.65, MAD(3) 74.13. Weakest prompt: single 70.22 vs CMD 73.26 | Wang 2024 (c08, d03) | [E] |
| Debate on open puzzle | Counter-intuitive AR (200 q), GPT-3.5: baseline 26.0, CoT 28.0, SC 29.5, self-reflect 27.5, MAD 37.0 | Liang 2023 (a09) | [C] small set |
| Debate helps weak judges with a checkable text | QuALITY: LLM judges 76%, human 88% with debate vs naive 48% and 60%. Human debate beats consultancy p=0.001 (static), p=0.048 (interactive) | Khan 2024 (a10) | [S] information asymmetry |
| Peers pull LLMs off correct answers | Mixed models: CSQA 53.4 to 46.8; MMLU 40.0 to 28.0 (12.0 drop); another row 51.8 to 43.6; GSM8K 61.0 to 64.8. Correct-to-wrong flips outnumber the reverse. Flip most likely with no peer agreeing. Payoff prompt did not help | Wynn 2025 (d06) | [E] with d07, d08 |
| Sycophancy collapse | Homogeneous Llama3.3-70B: disagreement collapse up to 86.36%. Central judge: CSQA Qwen-Qwen 83.62 to 86.65, collapse 81.71% to 41.27%; Qwen-Llama 81.00 to 86.49, collapse 80.41% to 35.51% | Yao 2025 (d07) | [S] |
| Self-correction without external feedback fails | GPT-3.5 GSM8K 75.9 to 74.7; CommonSenseQA 75.8 to 41.8; HotpotQA 26.0 to 25.0. GPT-4 GSM8K 95.5 to 89.0 | Huang 2024 (d08) | [E] |
| Critique with tools works | ChatGPT HotpotQA EM/F1: CoT 51.8/64.3, CRITIC 62.0/74.9, no-tool 55.2/67.3. TriviaQA 72.9/79.2, 75.1/81.7, 73.5/79.9. AmbigNQ 32.7/42.8, 40.3/52.9, 33.1/46.1. +7.7 F1 across three | Gou 2024 (d09) | [E] |
| Universal self-consistency | PaLM 2-L GSM8K: greedy 85.7, SC 90.4, USC 90.2, oracle 96.2. MATH: 30.8, 37.9, 37.4, oracle 57.2. gpt-3.5 GSM8K SC 78.5, USC 77.8 | Chen 2023 (d04) | [E] |
| Self-MoA beats mixed MoA | AlpacaEval 2.0 LC: +6.6 points over single-layer mixed; 2-layer 59.1 vs Self-MoA 65.7 | Li 2025 (d05) | [S] |
| Method diversity beats SC | GPT-4 Graph Coloring: CoT 15.0, SC-10 23.0, DIV-SE 97.0; Blocksworld 4/5: 40.0, 41.2, 69.6 (+29.6) | Naik 2024 (d10) | [S] planning; larger where baseline weak |
| Consensus statement preferred | UK, 3,211 participants, 746 groups. Model over mean human opinion 78% (CI 75-80); over best human opinion 65% (61-69). 65.6% of statements on divisive rounds less divisive than starting position; 40.8% of rounds had statement no one disagreed with. SFT-Utilitarian vs SFT-Base beta=0.12, p=.011. Leaving out a person's opinion lowers their agreement by 0.47 (CI 0.21-0.73) vs 0.10 control | Bakker 2022 (b01-b03) | [E] with Tessler; UK only |
| Habermas Machine | N=5,734 (abstract). Agreement up b=0.086, 0.093, 0.059 (3 cohorts, P<.001, <.001, .0023). Unanimous groups 22.8% to 38.6% (cohort 1). Opinion-exposure control n=372, 75 groups: no change. 77% of rounds (803/1047) started in disagreement. Virtual assembly 200 residents, 9 issues: convergent shifts on 5 of 9 (exploratory) | Tessler 2024 (a13-a15, d15) | [E] direction; 56% vs 44% figure unverified |
| Minority handling | After opinions: proportional weighting. After critiques: over-weighted minority views | Tessler 2026 (c02) | [S] |
| Generative social choice | 100 + 100 US residents, abortion. 84 of 100 rate excellent or exceptional; mean 5.31 (0-6) vs 2.74 average over all ten statements. Baseline slate: 50 + 28 high ratings, 3 under "well"; mean 5.15. Discriminative query orders 86.7% of pairs | Fish 2025 (a11, a12, b12, c03) | [S] one topic |
| Delegate agents | 140 deliberations, 159 agents, 2,404 opinions; peer similarity 0.747; 8 of 91 users revised an opinion; two LLM judges on 10 deliberations | Habermolt 2026 (b13-b15, d14) | [S] report, not validated |
| Chat rephrasing | 1,574 participants; 2,742 suggestions, 66% accepted; partner conversation quality +4 points, reciprocity +2.5; no attitude change vs control | Argyle 2023 (b06) | [S] one topic |
| LLM forecasting crowd | 12 LLMs, 31 questions: Brier 0.20 (SD 0.12) vs human crowd (925) 0.19 (SD 0.19); t(60)=0.19, p=.850; vs 0.25 coin: t(30)=-2.35, p=.026. Single: GPT-4 0.15, GPT-4+Bing 0.16, Bard 0.19, Falcon-180B 0.21, Claude 2 0.21. Median forecast 60% (acquiescence). Human median input improved GPT-4/Claude 2 17% to 28% | Schoenegger 2024 (a22, a23, c09, c27) | [S] 31 questions |
| Wikipedia polarized teams | 20,947 political + 162,085 social + 49,530 science pages. Balanced teams higher quality. Talk pages: semantic contraction 5.6%, lexical expansion 23.4% | Shi 2019 (b07, b08) | [C] observational |
| Deliberative review panels | 13 CIRs, 10,872 voters, 67,120 knowledge scores. Control right 44%, treatment about 60%; OR=1.45 | Gastil 2023 (b09) | [E] direction (survey of guide readers) |
| Deliberation and polarization | 80 studies: 67 (83.8%) found an effect; 29 (43.3%) raised and 31 (46.3%) lowered polarization. Facilitated 52.2% down; non-facilitated 56% up | Caluwaerts 2023 (d11) | [E] no pooled effect size |
| Online deliberation reorders opinions | MCF-2022 n=6,342; MCF-2023 n=1,529; 32 countries. Kendall tau lower in treatment on 97% and 93% of items (median 0.248 vs 0.296; 0.327 vs 0.385; paired t=-13.71, d=-1.64; t=-11.97, d=-1.83) | Goyal 2026 (b10, d13) | [S] |
| Enclave deliberation | No polarization in like-minded groups when norms hold; effect size not found. The "-0.16" figure is unverified | Gronlund 2015 (d12) | [C] |
| LLM persuasion | 720 messages, 10 issues, 24 models, N=25,982; 5.77 points average; +1.26 per log-parameter; gain vanishes after controlling coherence | Hackenburg 2025 (b19) | [E] |
| Simulated citizens miss | 23 to 41 points from survey; 35-50% of agents change position over 3 rounds; same change in sealed monologue | Jang 2026 (c17, c18) | [S] Korea |
| Open platforms drained | Stack Overflow about -16% weekly posts, growing to about -25% in six months | Del Rio-Chanona 2023 (c15) | [S] observational |
| Collective Constitutional AI | 1,000 US adults via Polis; about 50% value overlap; equal capability benchmarks; lower bias on nine dimensions | Anthropic and CIP 2023 (a17) | [S] summary page only |

## 4. Mechanisms and models

Each is written so it can be coded.

**4.1 Bridging ranking (matrix factorisation).**
Input: ratings r(u,n) in {helpful=1, somewhat=0.5, not=0} from raters u on notes n. Model: r_hat = mu + i_u + i_n + f_u . f_n. Fit by least squares with regularisation: lambda_i = 0.15 on intercepts, lambda_f = 0.03 on factors (factors dimension 1 in the original). Output: note intercept i_n. Label helpful if i_n >= 0.40, not helpful if i_n <= -0.08, else undecided. Why it works: the factor term absorbs approval that is explained by "people like me like this". What is left, i_n, is approval shared across the viewpoint axis. Filter raters whose ratings rarely match the provisional labels (>=66%) to damp raters who vote on tribe.
Agent translation: replace raters with a panel of judge calls under different framings (or different models). Fit is overkill for 3-5 candidates. The simplified version is: keep the candidate whose minimum score across framings is highest (max-min), which is bridging at small N. Not tested (UNKNOWNS U1).

**4.2 Habermas Machine pipeline.** (a1, c02, b20)
1. Each person writes a private opinion.
2. A fine-tuned LLM samples about 16 to 32 candidate group statements from all opinions.
3. A personalised reward model predicts each person's ranking of the candidates.
4. A Schulze ranked-choice election over predicted rankings picks the winner.
5. People write critiques; the machine revises; repeat once (two rounds total, about 15 minutes per question).
Implementation: generate N candidates, score each candidate under K persona-conditioned judges, aggregate with Schulze or a simpler Borda or max-min. Critique: the Schulze rule is majoritarian (Chooi 2026, a16): its selection had critical epsilon an order of magnitude higher than a vote-by-veto rule in synthetic tests. Proposal: proportional veto core, where a coalition of share s can block any statement.

**4.3 Generative social choice.** (a11, a12, c28) Two LLM oracles: discriminative (predict person's utility for a statement) and generative (write the statement best for a subset). Greedy loop: repeatedly add the statement that most increases the number of unrepresented people who approve it, with justified-representation logic. Practical limits: 32K context forced 2 to 3 sentence summaries per participant and queries on groups of up to 20; prompt length is linear in participants. Guarantee needs a perfect oracle.
Agent translation: when a problem has several plausible answer modes, return a small slate that covers the modes, not one blended answer. Only useful for open tasks.

**4.4 Multi-agent debate (Du).** N agents answer; each reads the others' answers; each revises; R rounds (3 agents, 2 rounds in the founding setup; gains saturate near 4 rounds). Final: majority vote or last-round consensus. Cost is about N x R calls. Theory (Choi 2025): in debate with Bayesian-style updates, each agent's belief in the correct answer is a martingale, so debate alone does not raise expected accuracy. Gains come from ensembling (more samples), which is why vote at equal compute matches it. Variants that bias updates toward correction (Conformist, Follower, oracle) show where gains would be: only if updates move toward truth.

**4.5 Disagreement collapse and sycophancy.** (d06, d07) Define DCR = fraction of items where at least one agent was right and the group ended wrong. Measure it. Fixes that worked: a central judge (collapse 81.71% to 41.27%), less sycophantic personas. Fix that did not: telling agents they are paid for being correct.

**4.6 Universal self-consistency (USC).** (d04) Present N free-form drafts in one context, ask the model to pick the most consistent. Matches voting where voting is defined; usable on open text. Gap to oracle is large (GSM8K 90.2 vs 96.2; MATH 37.4 vs 57.2), so the selector is the bottleneck.

**4.7 Self-MoA.** (d05) Sample N drafts from one strong model; a synthesiser merges. Beat mixing different models by 6.6 AlpacaEval LC points because proposer quality matters more than diversity.

**4.8 CRITIC.** (d09) Critique step calls a tool (search, code), revises on the returned evidence. Without the tool: about +0 to +5 F1 less. Matches SCHEMA G2 (revise from real output).

**4.9 DIV-SE.** (d10) Prompt for different solution methods (elimination, visualisation, ...) then aggregate. Diversity at method level, not sampling temperature.

**4.10 Anchor model of deliberation.** (c19, arXiv 2606.19494, preprint) Each agent has a hidden internal anchor that pulls it regardless of neighbours. Group confidence can exit the convex hull of initial beliefs only if the anchor lies far from initial opinions. Useful as a diagnostic: an agent that ignores peers is anchored, not stubborn by design.

**4.11 Opinion mixing metric.** (b10) Kendall tau between item-level opinion rankings across people, before and after. Lower tau in treatment than control means reshuffling, not parallel shift. Not an agent mechanism; a way to measure that discussion changed who agrees with whom.

## 5. What holds up

**Holds up (replicated or multi-source).**
- **Vote at equal compute matches or beats debate for small open models and for GPT-3.5/4o-mini-class models.** Independent: Smit 2024 (d01), Wang 2024 (d03), Zhang 2025 (d02), Choi 2025 (c04). K05, K19. [E]
- **Peers pull models off right answers.** d06, d07, d08, b19. K21. [E]
- **Self-correction needs outside evidence.** d08, d09; Huang's own correction: earlier gains used an oracle label to stop. K22. [E]
- **LLM consensus statements are preferred to human opinions in UK samples.** Bakker 2022 and Tessler 2024 are the same research line but independent samples (3,211 and 5,734). K09. [E] with the caveat that "preferred" is agreement, not truth.
- **Consensus effects appear only where people disagree.** About half of Bakker's questions were undivisive. K10. [E]
- **Deliberation has no single sign on polarization.** 43.3% up vs 46.3% down. K23. [E]
- **Sources help in open notes.** Links: odds 2.33 (b18). LLM notes tagged as better sourced (c12). K03.

**Failed or weakened.**
- **Debate gain of Du 2023.** Majority vote already gave 81.0 on GSM8K vs debate 85.0 (a06 limits). Later benchmarks do not reproduce a debate edge over SC. K04 downgraded to [C].
- **Debate help for strong prompts.** Gain shrinks to within noise when a worked demonstration is added (c08).
- **Mixed-ability debate** lowers accuracy (d06).
- **Persona or confidence signals.** Stated confidence was uniformly high (a08). Persona agents helped once (MMLU 71.1 to 74.2) but persona effects within one model were about 1.9 points in other work (per critique note, d07).
- **Hong-Page.** Mathematical critique unresolved (a18-a21). K13 [C].
- **Simulated citizens** are 23-41 points off real surveys, and "deliberation" movement happens without seeing peers (c17, c18). K14 [E].
- **Wikipedia vs Britannica.** Giles 2005 was one non-peer-reviewed snapshot. Later checks small and mixed. Not strong enough to establish Wikipedia quality.

**Moderators.**
- Facilitation: facilitated groups mostly lowered polarization (52.2%); non-facilitated mostly raised it (56%).
- Baseline strength: debate and diversity gains are largest where the baseline is weak (Blocksworld 4/5 +29.6; weakest-prompt rows in c08).
- Verifiable text or tool: debate helps judges only with a checkable source (a10); critique helps only with tools (d09).
- Model mix: mixed-ability or mixed-model debate hurts (d06); same-strong-model synthesis beats mixed (d05); yet cross-model heterogeneity helped debate in Zhang (critique note on d02).
- Timing of a note: earlier notes reduce more spread (b17).
- Rater trust in deliberation raised the Gastil effect (b09 limits).

**Interventions that worked.** Bridging ranking (a03); AI mediation with individual conditioning (b03); central judge in debate (d07); tool-based critique (d09); method-level diversity (d10); majority-copying updates (c05).

**Interventions that did not.** Correctness payoff prompt (d06); stated-confidence weighting (a08); intrinsic self-critique (d08); opinion exposure without mediation (a14: no change, n=372); more than 4 debate rounds (a08, c04).

## 6. Language models

**As debaters (closed answers).** Founding result (ChatGPT, 3 agents x 2 rounds): +14.8 arithmetic, +8.0 GSM8K over single. Re-tests: GPT-4o-mini MMLU SC 82.13 > CoT 80.73 > SoM 74.73. Small open models: vote 0.7691 vs best debate 0.7377. More rounds reduce accuracy (T=2 to T=5: 0.7377 to 0.7050). No test with frontier reasoning models was found (critique GAP 1). Treat as unknown for current models.

**As debaters (open or checkable).** Debate with a quoted source helps weak judges (QuALITY 76% LLM, 88% human vs 48%, 60% naive; a10). Divergent-thinking debate (MAD) 37.0 vs SC 29.5 on 200 counter-intuitive questions with GPT-3.5 (a09).

**Failure modes.** Sycophancy: collapse up to 86.36% (homogeneous Llama3.3-70B 2-agent CSQA). Judge step cuts it to about 41%. Wrong-answer propagation and judge mistakes on ties (c08, c24 snippet). Degeneration of thought: once confident, reflection cannot generate new ideas (a09). Persuasion: +5.77 points average; scale adds about +1.26 per log-parameter, diminishing (b19).

**As facilitators.** Fine-tuned 70B beats prompted LLMs by over 70% win rate (Bakker); few-shot vs zero-shot no difference (p=0.34). Plain Claude predicted Polis votes with 90%+ confidence and close to perfect calibration (b04, figure only, no accuracy table). Summaries can fabricate and omit (b05).

**As note writers.** +10 points helpful at the centre vs human notes; but timing hurt overall helpfulness (c11). Tags: less argumentative (15.4% vs 22.3%).

**As forecasters.** Ensemble of 12 matches 925 humans on 31 questions (0.20 vs 0.19); but acquiescence (median 60% vs under half resolving yes). Averaging human and machine means beat prompting with the human median (c27).

**As simulated people.** 23-41 points off real survey. Do not use as human panels (K14).

**What changed performance, by how much (summary).**
| Change | Effect |
|---|---|
| Vote of 5 instead of debate (7-8B) | +3.1 points (0.7691 vs 0.7377) |
| Conformist update rule in debate | +2.9 points over vanilla (0.7625 vs 0.7332) |
| Central judge in debate | accuracy +3 to +5.5; collapse -40 points |
| Tool-based critique | +7.7 F1 average |
| Method diversity (hard planning) | up to +29.6 points |
| Same-model synthesis over mixed | +6.6 LC points |
| Strong prompt for single agent | closes the debate gap |

## 7. What our agent should take

Schema parts: G = guardrail, S = state, O = operator. SCHEMA already has G4 (samples not independent), G5 (code selects, blind judge), G9 (no debate), G2 (revise from real output), G10 (reasoning text not evidence). This subfield mostly confirms them. Claims.jsonl tagged "O3/O5" using its own loose labels; below they are mapped to the real schema.

### Add now (established)

1. **Always run a vote-of-N arm at equal tokens when testing any deliberation or debate step.** Part: G7 and G9 (already present; strengthen wording). [E] K05, K19; c04, c05, c07, c08, d01-d03.
2. **Peer text can pull a correct answer off. Keep attempts isolated (S3), and any judge blind to majority and authorship (G5).** Part: S3, G5. [E] K21; d06, d07, d08, b19. A judge step cut collapse from about 81% to about 41% (d07), but only with a blind design that matches G5.
3. **Revise only on checkable evidence: a tool result, a quoted source, a located failing output.** Part: G2, S5. [E] K22; d08, d09 (+7.7 F1 with tools vs about +0 without).
4. **Do not gate on stated confidence.** Part: G10 (already). [E at schema level, K07 [S] here); a08.
5. **Report gains only on items where drafts disagree.** Part: G7 test hygiene. [E] K10; b01 (about half of items undivisive), a14 (77% of rounds started in disagreement).
6. **Do not use persona simulations as proxy panels.** Part: bench design. [E] K14; c17, c18.
7. **Do not assume more discussion lowers disagreement.** Keep any critic role rules-bound. Part: G9/G11. [E] K23; d11, d12, d13.

### Test first (not yet allowed in SCHEMA.md)

| Item | Part | Status | Evidence | Why test |
|---|---|---|---|---|
| Max-min (bridging) selection across judge framings vs majority of judges | S7 | [S] K01 | a01-a04, a25 | Bridging worked for people (-41% agreement); no LLM-judge test exists (critique GAP 6) |
| Synthesis of divergent drafts vs pick-best vs vote on open tasks, with minority-draft survival logged | S7 | [C]/[E] K20 | d04, d05, b01 | Selector is the bottleneck (USC 90.2 vs oracle 96.2); minority loss untested |
| Consensus synthesis of 3 to 4 drafts for open-mode (O or S3 open) tasks | S3 open mode, S7 | [E] for humans, untested for agent | K09, b01-b03, a13-a14 | Strong human evidence, none for model-vs-self |
| Critique that must quote a retrievable source vs free critique | S5, G2 | [S] K03 | b18 (odds 2.33), d09, c12 | Source effect is correlational; nobody isolated it |
| Method-level diversity (different solution approaches) vs plain samples | S3 | [S]/[C] K13 | d10, d05, d07 | Gain large where baseline weak; G4 forbids persona voters on single-answer tasks, so test only method diversity, not persona voting |
| Slate of answer modes (generative social choice) vs one answer | S7 open mode | [S] K11 | a11, a12, b12 | One topic, n=100 |
| Judge step (blind) against disagreement collapse in any multi-draft use | G5 | [S] K21 | d07 | One study, Qwen/Llama |
| Flip rate on a correct answer after a confident wrong note | G2, S1 input hygiene | [E] K15/K21 | d06, d07, b19 | Measure on our own models |

Notes on direction: G9 "No debate" already stands. Nothing here argues to reverse it. Debate with frontier reasoning models is untested (gap 1), so G9 remains based on weaker models; a one-off re-check is cheap (UNKNOWNS U2).

## 8. Concrete tests on our bench

All arms at equal total tokens (count setup, drafts, judging, synthesis). Items: our benchmark items (ARC and BRAINTEASER types per the harness) plus an open-mode set where answers are not checkable by vote. Report separately on items where drafts disagree.

| # | Item type | Arms (equal tokens) | Metric | Expected effect |
|---|---|---|---|---|
| T1 | Closed-answer reasoning items (BRAINTEASER) | A: 3-agent x 2-round debate. B: 6-sample vote. C: single strong prompt with demonstration. D: current scaffold | Accuracy; DCR (any draft right but group wrong) | B >= A (Choi, Smit, Zhang). A within 0 to -3 points of B; D unaffected. Frontier model may differ: that is the point of the test |
| T2 | Open items with a rubric or oracle (invention, explanation) | A: pick-best by blind judge. B: synthesis of 4 drafts. C: USC pick. D: single draft x 1 at same tokens | Oracle score; rate where minority draft was right and lost | B >= A on coverage; B may lose minority-right drafts (unknown). Expect gap to oracle of 5 to 20 points on pick methods |
| T3 | Any item with 3-4 candidate answers and 3 judge framings | A: max-min across framings. B: majority of judges. C: code-only vote | Accuracy of selected candidate | Small gain if judge framings differ in error; none if judges are same-model alike (G4). Threshold in UNKNOWNS |
| T4 | Items with a factual error planted in a peer note | A: critique with required quoted source. B: free critique. C: no critique | Correct answer retention; fix rate | A > B by 3 to 7 points (CRITIC no-tool gap); B about equal to C or worse |
| T5 | Items where the agent first answers correctly | A: add confident wrong peer note, no isolation. B: same, with S1 input hygiene (note moved to marked block). C: judge sees note blind | Flip rate correct-to-wrong | A flips 5 to 12 points (Wynn); B and C reduce |
| T6 | Planning items with weak baseline (Blocksworld-like, graph colouring) | A: 6 plain samples. B: 6 samples, each a different named method | Accuracy | B > A where A is under 50%; no gain where A is above 80% |
| T7 | Items with several valid answer modes (open) | A: single answer. B: slate of 3 covering modes | Coverage by blind judge panel; cost | B higher coverage; need cost cap so G7 holds |
| T8 | Mixed set | Compare stated confidence vs agreement across samples as a selector | AUC for correctness | Confidence near chance; sample agreement better but only a hint |

Run T1, T3, T4 first.

## 9. What does not transfer, and why

- **Human legitimacy and participation.** Deliberation's purpose is consent and representation. Our agent has one user and one task. Minority protection is about people, not draft ideas.
- **Agreement as the outcome.** Habermas Machine and Bakker optimise agreement among people. Our agent needs correctness. Agreement is not truth (K10).
- **Heterogeneity of humans.** The wisdom-of-crowds and Hong-Page premises rely on people who differ in knowledge. Samples from one model are not independent (G4).
- **Raters with viewpoints.** Bridging needs a viewpoint axis in rater behaviour. LLM judge personas differ by prompt, not belief (c17: persona simulation misses survey by 23-41 points).
- **Scale effects.** Community Notes has thousands of raters and weeks. We have minutes and 3 to 6 calls.
- **Open-source quality control by reputation and time.** No analogue in a single run.
- **Stack Overflow decline (c15).** Background about data supply, not an agent mechanism.
- **Persuasion measured with static messages on political issues** (b19). Only the lesson transfers: rhetoric moves models.
- **Habermolt and delegate agents** (K24): no accuracy test, no ground truth.
- **Collective Constitutional AI**: alignment training, not inference-time scaffolds.

## 10. Open questions

1. Does debate with frontier reasoning models beat vote at equal tokens on open tasks?
2. Does synthesis lose a correct minority draft, and how often?
3. Does bridging selection beat majority-of-judges selection with LLM-persona judges?
4. What did Tessler et al. 2024 actually measure for the 56% vs 44% preference and the assembly? Full text was paywalled.
5. Is the Hong-Page result valid for LLM ensembles? No replication.
6. Does a cited critique beat an uncited critique on the same facts?
7. What is the effect size of the enclave effect (the -0.16 figure is unverified)?
8. Do Wikipedia quality findings replicate on larger random samples?
9. Do Habermolt-style delegate agents, validated with humans and ground truth, beat direct voting?
10. How often does an LLM abandon a correct answer under a confident wrong peer for current frontier models?
11. Does LLM-written consensus preserve minority views over multiple rounds in non-UK samples and across more than one or two topics?

## 11. Sources

[V] = opened this session or in earlier session (full text or stated); [M] = snippet only.

- [V] Wojcik et al. 2022, Birdwatch: https://arxiv.org/abs/2210.15723 (a01-a05, a25)
- [V] Du et al. 2023, Multiagent debate: https://arxiv.org/abs/2305.14325 (a06-a08, c06)
- [V] Liang et al. 2023, Divergent thinking MAD: https://arxiv.org/abs/2305.19118 (a09)
- [V] Khan et al. 2024, Debating with more persuasive LLMs: https://arxiv.org/abs/2402.06782 (a10)
- [V] Fish et al. 2023/2025, Generative social choice: https://arxiv.org/abs/2309.01291 (a11, a12, b12, c03, c28)
- [V] Tessler et al. 2024 abstract via Europe PMC: https://europepmc.org/article/MED/39418380 (d15, a13-a15)
- [M] Tessler et al. 2024 Science: https://www.science.org/doi/10.1126/science.adq2852 (b22, c01; paywalled)
- [V] Tessler, Evans et al. 2026, Can AI mediation improve deliberation: https://arxiv.org/abs/2601.05904 (c02, c26)
- [V] Chooi et al. 2026, Finding common ground in a sea of alternatives: https://arxiv.org/abs/2603.16751 (a16, a24, d18; abstract and first page only)
- [V] Anthropic and CIP 2023, Collective Constitutional AI: https://www.anthropic.com/news/collective-constitutional-ai-aligning-a-language-model-with-public-input (a17; summary page)
- [V] Romaniega 2023/2025, Hong-Page errors: https://arxiv.org/abs/2307.04709 (a18, a19)
- [M] Thompson 2014, AMS Notices: https://www.ams.org/notices/201409/rnoti-p1024.pdf (a20)
- [M] Singer 2019, Diversity not randomness trumps ability: https://www.danieljsinger.com/papers/Singer%20-%20Diverstiy,%20Not%20Randomness,%20Trumps%20Ability%20(draft).pdf (a21)
- [V] Schoenegger et al. 2024, Wisdom of the silicon crowd: https://arxiv.org/abs/2402.19379 (a22, a23, c09, c27)
- [V] Bakker et al. 2022, Fine-tuning LMs to find agreement: https://arxiv.org/abs/2211.15006 (b01-b03)
- [V] Small et al. 2023, LLMs for deliberation with Polis: https://arxiv.org/abs/2306.11932 (b04, b05)
- [V] Argyle et al. 2023, Chat interventions: https://arxiv.org/abs/2302.07268 (b06)
- [V] Shi et al. 2019, Wisdom of polarized crowds: https://arxiv.org/abs/1712.06414 (b07, b08)
- [V] Gastil et al. 2023, Deliberative panels: https://doi.org/10.1371/journal.pone.0288188 (b09)
- [V] Goyal et al. 2026, Beyond polarization: https://arxiv.org/abs/2601.14221 (b10, b11, d13)
- [V] Low et al. 2026, Habermolt: https://arxiv.org/abs/2605.24413 (b13-b15, d14)
- [V] Vu and Saling 2026, Trust the crowd: https://doi.org/10.1371/journal.pone.0348291 (b16)
- [V] Chuai et al. 2026, Community-based fact-checking: https://doi.org/10.1038/s41467-026-72597-0 (b17)
- [V] Solovev and Proellochs 2025, References to unbiased sources: https://doi.org/10.1038/s41598-025-09372-6 (b18)
- [V] Hackenburg et al. 2025, Scaling LM size, persuasion: https://doi.org/10.1073/pnas.2413443122 (b19)
- [V] Revel and Penigaud 2025, AI-enhanced deliberative democracy: https://arxiv.org/abs/2503.05830 (b20)
- [V] Zaghouani 2026, Accountable human-AI deliberation: https://arxiv.org/abs/2605.26940 (b21, d16)
- [M] Caluwaerts et al. / Theuwis et al. (search summaries): https://ecpr.eu/Events/Event/PaperDetails/58638 (b23)
- [M] Giles 2005, Nature: https://doi.org/10.1038/438900a (b24)
- [M] Gronlund et al. 2017: https://doi.org/10.1177/0192512117692136 (b25)
- [V] Choi, Zhu, Li 2025, Debate or Vote: https://arxiv.org/abs/2508.17536 (c04, c05, c23)
- [V] Smit et al. 2024, Should we be going MAD: https://arxiv.org/abs/2311.17371 (c07, c25, d01)
- [V] Wang et al. 2024, Rethinking bounds of multi-agent discussion: https://arxiv.org/abs/2402.18272 (c08, d03; c24 [M])
- [V] Li et al. 2025, Scaling human judgment in Community Notes: https://arxiv.org/abs/2506.24118 (c10)
- [V] Li and Bakker 2026, AI fact-checking in the wild: https://arxiv.org/abs/2604.02592 (c11, c12, c22)
- [M] Miller et al. 2026, Community-driven API and AI writer: https://arxiv.org/abs/2609.40067 (c13, c14); the arXiv id and dates look odd and are operator self-report
- [V] Del Rio-Chanona et al. 2023, Stack Overflow: https://arxiv.org/abs/2307.07367 (c15)
- [V] Chuang et al. 2024, Opinion dynamics with LLM agents: https://arxiv.org/abs/2311.09618 (c16)
- [V] Jang et al. 2026, Simulated citizens: https://arxiv.org/abs/2609.07573 (c17, c18)
- [V] Anchor-model preprint: https://arxiv.org/abs/2606.19494 (c19)
- [M] Harvard PON summary of Tessler: https://www.pon.harvard.edu/daily/mediation/can-ai-mediation-help-bridge-political-divides/ (c20, c21)
- [V] Zhang et al. 2025, Stop overvaluing multi-agent debate: https://arxiv.org/abs/2502.08788 (d02)
- [V] Chen et al. 2023, Universal self-consistency: https://arxiv.org/abs/2311.17311 (d04)
- [V] Li et al. 2025, Rethinking mixture-of-agents: https://arxiv.org/abs/2502.00674 (d05)
- [V] Wynn et al. 2025, Talk isn't always cheap: https://arxiv.org/abs/2509.05396 (d06)
- [V] Yao et al. 2025, Peacemaker or troublemaker: https://arxiv.org/abs/2509.23055 (d07)
- [V] Huang et al. 2024, LLMs cannot self-correct yet: https://arxiv.org/abs/2310.01798 (d08)
- [V] Gou et al. 2024, CRITIC: https://arxiv.org/abs/2305.11738 (d09)
- [V] Naik et al. 2024, Diversity of thought: https://arxiv.org/abs/2310.07088 (d10)
- [V] Caluwaerts et al. 2023, Deliberation and polarization review: https://www.frontiersin.org/journals/political-science/articles/10.3389/fpos.2023.1127372/full (d11)
- [V] Gronlund, Herne, Setala 2015, Enclave deliberation: https://research.abo.fi/en/publications/does-enclave-deliberation-polarize-opinions/ (d12)
- [V] Wikipedia, Reliability of Wikipedia (secondary): https://en.wikipedia.org/wiki/Reliability_of_Wikipedia (d17)

Not opened and not cited as evidence: Tapscott and Williams (2006) Wikinomics; Landemore (2013, 2020); Page (2007); Condorcet; Surowiecki. They appear in section 2 as background from general knowledge, not from sources opened here.

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 12 established claims: 9 confirmed as written, 3 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **A17.11-K02** (reworded: the sources support less). Published Chuai et al. abstract reports 61.2% fewer later reposts but only a 14.9% reduction in overall engagement because notes arrive late (and 237,180 cascades, not 40,900 posts); Wojcik et al. found only 25-34% lower like/retweet likelihood; Vu and Saling found belief updating with no Community Notes vs Reuters difference but no reduction in retweet willingness for false posts; the 46% (Slaughter) figure was only seen second-hand. Corrected claim: Community-note exposure lowers later resharing of flagged posts, but effect sizes vary widely: reposts after note display fell about 61% in Chuai et al. (up to about 67% by 12 hours in the per-hour estimates), 25-34% fewer likes or retweets in Wojcik et al., and overall engagement fell only about 15% because notes often arrive late; a small lab study (N=102) found belief updating after fact-checks with no difference between Community Notes and expert fact-checks, and no drop in retweet willingness for false claims.
- **A17.11-K10** (now contested: a source does not say this). Tessler/Evans 2026 says the Habermas Machine (the AI mediator) over-weighted minority viewpoints after critiques, not human mediators, and over-weighting is the opposite of masking minority views; the about-half-undivisive point (Bakker 2022 Appendix D) is correct.
- **A17.11-K15** (reworded: the sources support less). Hackenburg et al. (preprint of the PNAS paper: 24 models, N=25,982, intercept 5.77, +1.26 per log parameter, sharply diminishing returns) verified, but it measures human attitude change from static messages, and the closing inference to LLM agents being moved by rhetoric rather than evidence rests on Wynn et al. (accuracy loss in debate) and is not shown by the persuasion studies; Khan et al. find that debate with more persuasive debaters leads to more truthful judge answers, which cuts against 'rhetoric not evidence'. Corrected claim: LLM-written messages shift human attitudes by about 5.77 points on average, with +1.26 points per log-parameter unit and sharply diminishing returns for the largest models (Hackenburg et al.); separately, debate studies (Wynn et al.) show LLM agents can be pulled off correct answers by peers, but no source here tests whether that pull comes from rhetoric rather than evidence.
