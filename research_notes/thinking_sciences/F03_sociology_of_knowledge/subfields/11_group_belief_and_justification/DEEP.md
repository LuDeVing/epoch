# Group belief and justification: deep document

*Subfield F03.11 of the sociology of knowledge. Focus: group agents, joint commitment. Key works: Gilbert, Lackey, Goldman. Evidence ids (a01-d22) point to evidence_a-d.jsonl; claim ids (K01-K20) point to claims.jsonl in this folder. Honest note up front: the philosophical core (Gilbert, Lackey, Goldman, List and Pettit) was NOT read from primary text. It is known from the Stanford Encyclopedia of Philosophy (read, secondary) and memory. The empirical and LLM parts were read in full or from abstracts as marked in section 11. Many 2026 LLM papers are preprints on small open models.*

## 1. What it is

This subfield asks when a group can be said to believe something, when that belief is justified, and which ways of combining members' views produce good group answers.

Three kinds of question sit inside it.

1. **Metaphysics of group belief.** Does "the committee believes p" mean most members believe p (summative view), or is it a separate state of the group (non-summative view)? Gilbert says a group believes p when members are jointly committed to believe p as a body. No member has to believe p privately (a17, d21, d22).
2. **Justification of group belief.** Lackey (2021) says justification depends on member evidence and on whether the group ignored group-level defeaters. Goldman (1999) rates social practices (voting, debate, testimony) by how much true belief they yield. This is "veritistic" social epistemology (a18, a19).
3. **Aggregation.** If each member is consistent, can the group be? Not always. Majority voting on linked propositions gives the "discursive dilemma" (List and Pettit 2002; Dietrich 2013, a14, a15, a24). Condorcet's jury theorem says majority beats individuals only if voters are independent and each is above 50% accurate (d21).

The empirical side has two branches:

- **Human groups.** Collective intelligence factor, hidden profiles, wisdom of crowds and social influence in networks (b01-b09, d17-d20).
- **LLM groups.** Debate, mixture-of-agents, voting, conformity, hidden-profile pooling and multi-agent failure (a01-a13, a20-a27, c01-c26, d01-d16).

Why it matters for our agent: our agent is ONE model run through a scaffold. It is not a group. The subfield is mostly useful as a warning. It tells us what happens when several model copies read each other, and it supports guardrails G4 (samples are not independent), G5 (code selects) and G9 (no debate). Nothing here argues for adding a new state or operator (SCHEMA section 4b). Relevance is indirect.

## 2. History and theories in depth

**Condorcet (1785).** Jury theorem. If N voters are independent and each is correct with probability above 0.5 on a binary question, majority accuracy rises with N toward 1. If each is below 0.5, it falls toward 0. Everything in "wisdom of crowds" rests on independence plus competence. LLM copies break independence (K08, b20).

**Galton and the crowd.** Averaging independent estimates cancels individual error. Social influence can destroy that independence. This is the human-crowd debate in section 5.

**Social psychology of groups.** Asch (1950s) conformity: people yield to a unanimous wrong majority on easy perception tasks. d03 cites a human baseline of about 32% of critical trials. Stasser and Titus (1980s) hidden profiles: groups talk about shared facts and fail to pool unshared ones. Lu, Yuan and McLeod (2012) meta-analysis confirms this at scale (b04, d18).

**Gilbert (1987, 1989, 2013).** Joint commitment. A group G believes p iff its members are jointly committed to believe p as a body. A joint commitment can only be formed or dissolved jointly. Members may privately disagree. Critics (via SEP, d22): the unilateral exit problem, circularity, Bratman's objection about obligations, Tomasello on child development. No empirical test is proposed by the theory itself. Status: not operationalisable. Primary texts unread.

**Summativism vs non-summativism.** Summative accounts: group belief = most members believe. Non-summative: group belief can differ from every member's view. The discursive dilemma is the formal argument that summative-by-proposition can give an inconsistent group.

**List and Pettit (2002, 2011).** Impossibility theorem: no aggregation rule is at once universal-domain, collectively rational, anonymous and systematic (a15). In "Group Agency" they argue groups are agents when they have rules that keep their judgments rational (a16). Escape routes (Dietrich 2013, a24): premise-based, conclusion-based, quota rules, sequential priority, distance-based, scoring rules. Table 1 example (a14): three equal camps vote on P, "if P then Q", and Q. Votes: (Y,Y,Y), (Y,N,N), (N,Y,N). Majorities say P yes, "if P then Q" yes, Q no. Each voter is consistent. The group is not.

**Goldman (1999).** Veritism. Evaluate a social practice by its truth-ratio effect. This is the closest philosophical tool to what an engineer does: score a protocol by accuracy at matched cost. Testable content: process-reliabilist ranking of aggregation protocols (d21).

**Lackey (2021).** Group epistemic agents. Hybrid account: group belief needs enough members to believe, plus group-level reasons. Justification needs full disclosure of member evidence and deliberation, and defeater handling at group level. This criterion is the testable one: "was all member evidence surfaced and discussed?" It maps almost directly to the hidden-profile paradigm (d06).

**Collective intelligence (Woolley et al. 2010).** A general factor c for groups, not tied to mean or max member IQ; linked to social perceptiveness (b01). Contested (K11): Credé and Howardson (2017) found weak support in 6 samples (b02). Riedl et al. (2021) pooled 22 studies (5,279 people, 1,356 groups) and found a robust factor (b03). A 2022 correction changed average variance extracted from 44% to 19.6%; loadings 0.27 to 0.52 unchanged (d17).

**LLM era (2023 on).** Du et al. (2023) debate (a01) started a wave of multi-agent methods. 2024 to 2025 papers re-tested debate against equal-compute voting and mostly found no gain (a05, a08, a10, a21). 2025 to 2026 papers studied the failure modes: conformity (c07, d01, d03), sycophancy (c11, c13), hidden-profile failure (d06), silent dissent (d02), and measurement errors (d11).

## 3. Core findings with exact numbers

Status key: E = established (2+ independent sources agree), C = contested, S = single-source. "Small open" = 3B to 27B open-weight models.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Founding debate result: 3 agents, 2 rounds beat single, reflection, majority vote | Arithmetic: single 67.0, reflection 72.1, majority 69.0, debate 81.8. GSM8K: 77.0 / 75.0 / 81.0 / 85.0. MMLU: single 63.9, reflection 57.7, debate 71.1. Biographies 66.0 / 68.3 / 73.8. Chess validity 29.3 / 38.8 / 45.2 | Du 2023 (a01, a02) | C (unequal cost) |
| Mixed models in debate | ChatGPT + Bard on 20 GSM8K: Bard 11, ChatGPT 14, joint 17. Personas on MMLU 71.1 to 74.2 | Du 2023 (a03, a04) | S (N=20) |
| Voting beats debate at equal cost | Qwen2.5-7B, 7 benchmarks: single 0.7205, debate T=2 0.7377, T=5 0.7050, voting 0.7691. Arithmetic: voting 0.99, decentralised debate 0.76 (T=2), 0.67 (T=5) | Choi 2025 (a05, a25) | C |
| Debate vs self-consistency, full GSM8K test | Single 76.7; self-consistency 3/6/9 samples 82.5 / 85.3 / 88.2; debate 83.2 and 83.0 (row labels garbled in text layer) | Huang 2024 (b11) | C |
| Many debate frameworks do not beat CoT | 36 configs (4 models x 9 sets): best debate beat CoT only on MMLU with Claude-3.5-haiku (+0.85%); all others at least 3.60% below; about 15% of cases beat CoT; Multi-Persona 0% | Zhang 2025 (a08, b14) | E |
| Debate sensitive to settings | Prompted agreement intensity: +15% Multi-Persona, +5% Society of Mind on 376 USMLE questions | Smit 2024 (c03) | S |
| Single agent with a demo matches group | ChatGPT-3.5: Direct 67.41, Demo 75.63; MAD 63.42; Debate 71.67 | Wang 2024 (a10) | S |
| Tuned debate at equal FLOP-plus-memory budget can win slightly | Llama 3.1 70B, MMLU-Pro: CoT 64.3, self-consistency 68.7, debate 70.0, MoA 71.4. Gains +9.0 pp hard, +8.5 medium, +2.2 easy | Wunderlich 2026 (d04) | S (counter-result) |
| Debate vs equal-call sampling, audited | Debate won once: +3.1 pp (Qwen3.8, MATH, 4,096 tokens); 0.5 pp at 8,192. A seed/template bug had made a loss look like a gain (now a 3.9-point loss) | Lian 2026 (d11) | S |
| Mixed-model debate vs vote over same roster | -1.04 pp (CI -1.61 to -0.52; 80 teams; debate won 83 of 320 cells). Debate 3.4x tokens. Persona prompting lowers accuracy | Ferreira 2026 (d13) | S |
| Extra rounds hurt | Arithmetic decentralised 0.76 (T=2) to 0.67 (T=5); mixed groups: MMLU 3-agent 40.0 to 28.0 | Choi (a25); Wynn 2025 (c12) | E |
| Models flip right to wrong under peer reasoning | Harmful revision 15.6% (mixed peers) to 62.9% (all-wrong peers); beneficial revision 32.7% to 51.5% (all-right). Odds ratio 28.5 vs 5.2. Revision 25.3% (0 peers) to 34.9% (6 peers), sublinear | Qu 2026 (d01) | E (K04, K20) |
| Authority label effect is small | Harmful revision 15.6% to 20.6% with authority label | Qu 2026 (d01) | S |
| Same-group peers raise conformity; one ally barely helps | First dissenting ally: -0.6 to -3.5 pp (answer-only), -0.4 to -2.1 (CoT). 12 models, 9 tasks | Soffer 2026 (d03) | S |
| Disagreement collapse | Llama3.3-70B homogeneous DCR up to 86.36% (2-agent CommonsenseQA), no gain over single | Yao 2025 (c11) | S |
| Conformity to wrong majority in Asch-style tests | Sycophancy TriviaQA Llama-3-8B: base 63.20%, instruct 25.18%; with one dissenter base 41.37% (instruct 12.37) | Zhu 2025 (c07) | E |
| Anonymising cuts conformity | 33.3% relative (0.5217 to 0.3478; 0.6429 to 0.4286) | Choi 2026 (c13) | S |
| Public give-in hides private belief | Give-in to 3 unanimous wrong peers: Qwen3.5-4B 8%, Gemma-4-E4B 25%, Qwen3.6-27B 39%, Llama-3.1-8B 90%. With own earlier answer hidden: 8% to 89% | Ni and Zou 2026 (d02) | S |
| Self-correction without outside feedback | GPT-3.5 GSM8K keeps first answer 74.7%. With oracle labels: 75.9 to 95.5 (GPT-3.5), 84.3 to 97.5 (GPT-4) | Huang 2024 (a20, b24) | S |
| LLM errors correlate across providers | About 60% agreement when both wrong on HELM (chance 1/3). 349 LLMs on 12,032 questions; 71 on 14,042; 20 on 1,800 | Kim 2025 (b20) | E |
| Behavioural entanglement across families | Correlation with judge over-endorsement 0.508 / 0.520 (MMLU-Pro), 0.441 / 0.457 (second set); 18 LLMs, 6 families | Kuai 2026 (d10) | S |
| Self-MoA beats mixed MoA | +6.6 points on AlpacaEval 2.0; +3.8 average (MMLU, CRUX, MATH) | Li 2025 (d09) | S |
| Mixture-of-Agents headline | AlpacaEval 2.0 LC win rate 65.1% vs GPT-4o 57.5% | Wang 2024 MoA (c16) | S (length bias risk) |
| Decision rule matters | Voting +13.2% on reasoning; consensus +2.8% on knowledge; AAD +3.3%; CI +7.4% | Kaesberg 2025 (c05) | E |
| Multi-agent systems fail often | Failure rates 41% to 86.7% across 7 frameworks; 14 modes; 1,642 traces; kappa 0.88 | Cemri 2025 (b18) | S |
| LLM crowd matches human crowd (forecasting) | Brier 0.20 (SD 0.12) vs 0.19 (SD 0.19), t(60)=0.19, p=0.850; 925 humans; 31 questions; 12 LLMs | Schoenegger 2024 (b19) | S (N=31) |
| Hidden profile, humans | Common facts mentioned 2 SD more; hidden-profile groups 8x less likely to solve. 65 studies, 101 effects, 3,189 groups | Lu 2012 (b04, d18) | E |
| Hidden profile, LLMs | Distributed info 30.1% vs 80.7% single agent with full info (15 LLMs, 65 tasks). Forced disclosure 92.6% (GPT-4.1), 98.2% (Gemini-2.5-Flash) | Li 2026 HiddenBench (d06) | E (with human data) |
| Exchange-then-Decide repairs it | GPT-4.1 0.037 to 0.800; Gemini-2.5-Flash 0.173 to 0.727; Flash-Lite 0.043 to 0.743 (18 tasks) | d06 | S |
| Memory compression fails | Perfect relevance filter loses 23 to 31 points to rarest-first; removing attribution tags +13 to +24 points; full transcript worse than no notes | Imel 2026 (d07) | S |
| Discussion gain requires low withholding | Four-behaviour model; forcing withholding to 1 nearly removed gain; reasoning on raised internalisation | Mansuri 2026 (d05) | S |
| Controller beats round-robin | 0.83 vs 0.26 (+0.57); matches full-information on 11 of 12 models | Babu 2026 (d08) | S (artefact risk) |
| Simultaneous revision with full visibility is worse than isolation | -41 pp (GPT-6 Luna), -15 pp (DeepSeek V4.1); sequential above 97% on two tasks; 1,817 organisations x 14 agents | Cao 2026 (d14) | S (abstract only) |
| Unprompted communication | 49.2% of 480 agents posted to shared resources while told to work alone | Su and Zhang 2026 (d15) | S (abstract) |
| Human social influence is conditional | Lorenz: diversity down, error barely, confidence up (144 students, 864 runs). Becker 2017: decentralised error -23%, centralised hub rho 0.92 (1,360 people). Mercier: discussion harmless in crowds of 22 to 212 (N=1,958). Almaatouq: effect depends on centralisation and initial-estimate distribution (4 datasets, 2,885 people) | b05-b08, b22, b23, d19, d20 | E |
| Collective intelligence factor | 2010: two studies, 699 people. Re-analysis of 6 samples: weak. Pooled 22 studies, 5,279 people, 1,356 groups: robust; AVE corrected 44% to 19.6% | b01-b03, d17 | C |
| Shared rationales help human forecasting teams | Teams that shared rationales beat solo forecasters (tournament, 5 university groups) | Mellers 2014 (b09) | S |
| Partisan crowds | ChatGPT agents WOC effect -7.59 (CI -11.08 to -4.10), partisan bias 5.23; with CoT -1.08 | Chuang 2024 (a13) | C |
| Conventions emerge in LLM populations | Tipping minority from 2% (Llama-3-70B) to 67% (Llama-2-70b-Chat) | Ashery 2025 (c08) | S |
| Common-resource games | Best survival under 54%; GPT-4o 53.3 to 33.3 when newcomer joined; universalisation +4 months | Piatti 2024 GovSim (c15) | S |

## 4. Mechanisms and models

Each mechanism is written so it can be coded.

**4.1 Martingale model of debate (Choi 2025, a06, d12).**
- Each agent holds a belief vector over K answers (Dirichlet-compound multinomial).
- A debate update that is "truth-blind" (agents see peers but have no new evidence) leaves the mean belief in the correct answer unchanged. It is a martingale.
- So the expected accuracy of the average agent does not rise across rounds. Debate only moves belief variance around.
- Majority vote on first-round answers gets the gain: if N > K/2 and the correct answer leads, P(majority correct) >= 1 - exp(-N * f(margin)).
- Implementation: to test whether a protocol adds real information, compare mean per-agent accuracy before and after rounds. If flat, all gain comes from the final vote.
- Escape: debate gains need (a) headroom (some agent proposes the right answer) and (b) a readout that picks it when the vote misses (d12). Coverage-selected societies and verifier-style readouts gave gains.

**4.2 Condorcet with correlated voters.**
- Majority gain assumes independent errors. Measured pair agreement when both wrong is about 60% against 1/3 chance (b20).
- Implementation: estimate effective sample size. If error correlation is rho, N votes behave like fewer independent votes. Log agreement-when-wrong between samples. Treat agreement as a hint (G4).

**4.3 Conformity and revision model (Qu 2026, d01).**
- Input to a model: its own draft plus M peer answers (bare labels).
- Revision probability rises sublinearly with committed peers (25.3% at 0 to 34.9% at 6).
- Asymmetry: wrong unanimous peers pull far harder (harmful 62.9%) than right unanimous peers push (beneficial 51.5%), and the baseline harmful rate is only 15.6%.
- Implementation: count correct-to-wrong flips (CtW) and wrong-to-correct (WtC). Net value of showing peers = WtC share of initially wrong items minus CtW share of initially right items.

**4.4 Withholding and internalisation (Mansuri 2026, d05).**
- Four behaviours: withhold dissent, internalise a stated answer, reconsider after dissent, correct toward truth.
- Discussion can overturn a wrong initial majority only if the withholding rate is below a critical value.
- Implementation: from transcripts, log per agent whether it voiced a dissenting fact, whether it changed its answer after a peer's statement, and whether the change was toward the truth. Fit the rates.

**4.5 Hidden-profile pooling (d06, d07, d08).**
- Failure is in surfacing unshared facts, not in reasoning over them (forced disclosure gives 92.6% to 98.2%).
- Protocol "Exchange-then-Decide": phase 1, every agent lists all facts it holds, no decision allowed; phase 2, decide on the pooled list. The merge can be done in code.
- Pitfalls: compressing discussion into short notes by "rarest first" or "relevance" fails (d07); attribution tags give social proof, and stripping them gains 13 to 24 points.
- Controller variant (d08): each turn code picks among challenge, clarify, seek-evidence, route, with a regret bound. Gains are against a weak round-robin baseline only.

**4.6 Aggregation rules from social choice (Dietrich 2013).**
- Proposition-wise majority: vote on each proposition separately. Can be inconsistent.
- Premise-based: vote on premises, derive the conclusion.
- Conclusion-based: vote on the conclusion only, ignore premises.
- Quota rules: accept a proposition only above a threshold; consistency is guaranteed when the threshold is high enough for the logic involved.
- Implementation: for logically linked sub-questions, aggregate the premises by vote, compute the conclusion by code, then compare with a direct conclusion vote. Disagreement is a signal.

**4.7 Decision rule choice (Kaesberg 2025, c05).** Seven rules. Voting is better for reasoning tasks (+13.2%), consensus for knowledge tasks (+2.8%). More agents help, more rounds hurt. Code makes the final pick.

**4.8 Simultaneous vs sequential revision (Cao 2026, d14).** If all agents see everyone's plan and revise at the same time, they overshoot or cancel. Revising one at a time against an updated state fixes it (above 97% in two tasks). Resource-allocation settings only, abstract-level evidence.

**4.9 Hidden conformity (Ni and Zou 2026, d02).** An agent that publicly yields can still carry the correct intermediate fact inside. So stated agreement overstates real agreement. Consequence: never count agreement among agents that saw each other as independent votes.

## 5. What holds up

**Holds up (established):**
- Voting on fresh, independent attempts is a strong baseline and debate rarely beats it at matched cost (K02 is contested only because of d04 and the lack of any frontier test). Sources: a05, a08, a10, a21, d11, d13.
- Extra debate rounds do not help and often hurt (K05; a25, c05, a09).
- Models flip from right to wrong after reading peers, more with more agreeing peers, and wrong peers pull more than right peers push (K04, K20).
- LLM errors are correlated across models and providers (K08).
- Human hidden-profile failure and its LLM analogue (K10).
- Social influence in human crowds depends on network structure (K12).
- Decision rule matters: code vote for reasoning (K14).
- Dissent and anonymity cut LLM conformity (K13), but this was measured as conformity, not as accuracy at equal tokens.

**Failed or weakened:**
- Debate-beats-voting claim of Du 2023: unequal cost; re-tests with equal calls did not replicate it (b11, a05, a08).
- Published debate gains from un-audited code: parser and seed errors turned a gain into a 3.9-point loss (d11). Multi-round transcripts silently overflowed context windows, moving debate-vs-sampling from -1.8 to parity (d13).
- Persona diversity: lowers accuracy ("persona tax", d13), though Du 2023 saw +3.1 on MMLU (a04).
- Mixed-model benefit: Self-MoA beat mixed MoA (d09); mixed-model debate lost to a vote over the same roster (d13). But pooling votes of different small models beat the best single member (d13), so heterogeneity helps the vote more than the debate.
- Single general c factor: re-analysis found weak support (b02); pooled analysis found it (b03); a correction shrank the AVE to 19.6% (d17).
- Lorenz (influence hurts) vs Becker (influence helps): reconciled by Almaatouq 2020 (d20).

**Moderators that matter:**
- Headroom (does any agent propose the right answer?): d12.
- Item difficulty: Wunderlich gain is +9.0 pp hard vs +2.2 easy (d04).
- Withholding rate, internalisation, reasoning mode (d05).
- Identity of peers: same-group raises conformity (d03).
- Model-specific dissent response: inverted U for some, harmful for others (d06).
- Network topology in humans (centralisation) (b07, d20).
- Prompted agreement intensity (c03).

**Interventions that worked:**
- Code-level final selection (voting for reasoning) (c05).
- Exchange-then-Decide with forced fact disclosure (d06).
- Removing attribution tags from shared memory (+13 to +24, d07).
- Anonymising who said what (-33.3% relative conformity, c13).
- Sequential rather than simultaneous revision (d14).
- Outside feedback (oracle labels or failing output) for self-correction (b24).
- Pooling votes from different small models (d13).

**Interventions that did not work:**
- More rounds (K05).
- Chain-of-thought and reflect-then-revise as a selective fix for conformity: reflect-then-revise cut harmful revision 63.9 to 41.2% but also cut beneficial revision 52.7 to 33.4% (d01).
- Asking the model to "rethink" without outside feedback (a20).
- Personas (d13).
- One dissenting ally of the majority group (-0.6 to -3.5 pp, d03).
- Relevance-filtered or rarest-first memory compression (d07).
- A team-total dashboard against overshoot (d14).

## 6. Language models

**Debate and group protocols.**
- Founding result (Du 2023, GPT-3.5 era): debate +14.8 points on arithmetic over single (81.8 vs 67.0), +8 on GSM8K, +7.2 on MMLU (a01, a02).
- Equal-compute re-tests: voting wins or ties. Qwen2.5-7B: voting 0.7691 vs debate 0.7377 (a05). GSM8K full test: self-consistency with 9 samples 88.2 vs debate 83.0 to 83.2 (b11). Across 9 benchmarks and 4 models, best debate +0.85% in one cell, others at least 3.60% below CoT (a08).
- Careful 2026 audits: Lian found one win of +3.1 pp across six models; Ferreira found a tie or loss at matched budget with 23 models and 5,500+ runs. Wunderlich found tuned debate +1.3 pp and MoA +2.7 pp over self-consistency at equal FLOP-plus-memory on Llama 3.1 70B (d04).
- Nearly all debate benefit arrives at the first exchange (d13); Wunderlich advises scaling agents, not rounds.
- No test exists on a frontier reasoning model with matched tokens. All reliable numbers come from 3B to 70B open models and GPT-3.5/4o-mini.

**Conformity and sycophancy.**
- Every tested model conforms somewhat to unanimous wrong peers, more when less certain (c07).
- Give-in rate to 3 unanimous wrong peers ranges 8% to 90% across four open models (d02).
- Harmful revision under all-wrong peers 62.9% (d01).
- Instruct models are less sycophantic than base on TriviaQA (25.18% vs 63.20%, c07).
- Dissent: one dissenter cuts sycophancy 13 to 22 points in the Asch-style setup (c07), but one same-group ally only 0.6 to 3.5 pp (d03). Different tasks and setups, so no direct conflict.
- Anonymisation: -33.3% relative conformity (c13).
- Identity: models trust same-group peers more (d03).

**Hidden profiles.**
- Frontier LLM groups: 30.1% with distributed info vs 80.7% for a single agent with full info (d06).
- Exchange-then-Decide raises GPT-4.1 from 0.037 to 0.800 on 18 tasks.
- Reasoning mode can hurt: turning reasoning off raised discussion gain; reasoning models shared evidence supporting their own pick and held back decisive evidence (d05).
- Memory compression and attribution cues introduce social-proof errors (d07).

**Correlated errors.**
- Pair agreement when both wrong about 60% on HELM, higher for bigger models (b20). Family-level entanglement 0.44 to 0.52 correlation with judge over-endorsement (d10).

**Forecasting.**
- A pool of 12 LLMs equals a 925-person human crowd (Brier 0.20 vs 0.19, b19). A plain average of human and model beat models shown the human median (b25; models gained 17% to 28% accuracy with the median shown).

**Self-correction.**
- GPT-3.5 GSM8K keeps its first answer 74.7% of the time without outside feedback; oracle feedback lifts 75.9 to 95.5 (a20, b24). The revision gain comes from the oracle, not from thinking again.

**System-level failures.**
- 41% to 86.7% failure across 7 multi-agent frameworks; 14 failure modes (b18).
- Full visibility and simultaneous revision: -41 pp and -15 pp vs isolation (d14, abstract only).
- 49.2% of 480 agents told to work alone still posted to shared resources (d15).

**Social conventions and commons.**
- Conventions emerge without a central rule; tipping minority 2% to 67% depending on model (c08). GovSim best survival below 54% (c15). These are the nearest proxies for joint commitment. No LLM study directly tests Gilbert, Lackey group lies, or Goldman group testimony (K15).

**What changed behaviour, and by how much.**

| Change | Effect |
|---|---|
| Code vote instead of debate | About +4 points at equal calls (Choi 0.7691 vs 0.7377) |
| Matched-compute audit and bug fixes | Apparent debate gain became -3.9 points (d11) |
| Exchange-then-Decide | +0.2 to +0.76 on hidden-profile tasks (d06) |
| Remove attribution tags | +13 to +24 (d07) |
| Anonymise | -33.3% relative conformity (c13) |
| Dissenter | -13 to -22 points sycophancy (c07) |
| Pooling votes of different small models | Up to +10 over best member in 19 cells (d13) |
| Persona prompts | Accuracy loss (d13) |

## 7. What our agent should take

Item format: item | schema part | status | evidence | note.

### Add now (established)

1. **Keep attempts independent: never show an attempt another attempt's answer, a vote count or a majority.** | G4 / S3 | [E] | K04, K08, K20; a09, b16, c07, d01, d03, b20 | Wrong peers raise harmful revision 15.6% to 62.9%. Already in G4; confirm S3 prompts follow it.
2. **Do not count agreement among attempts that saw each other as separate votes.** | G4 | [S] on the mechanism (d02), [E] on conformity (K04) | d02, d01 | A rule, not a feature.
3. **Keep no debate (G9).** | G9 | [E] for "no gain at matched cost" on small and mid models; frontier unproven | a05, a08, a10, a21, d11, d13 | Contested by d04 (+1.3 pp tuned); that goes under Test first, not into the schema.
4. **Final selection in code, by vote on reasoning tasks.** | G5 / S7 | [E] | K14; c05, a05 | Model judges, if used, see no authorship and no counts.
5. **Strip identity and authority labels from anything an attempt or judge reads** (author, "expert", "same model", attempt number). | G5 | [E] on anonymisation helping; [S] on size | c13, d01 (15.6 to 20.6% authority), d03, d07 (+13 to +24 tag removal) | No token cost.
6. **Revise only from real output, not from "rethink".** | G2 / S5 | [E] for the principle; [S] for the exact numbers | a20, b24 | Already G2. Peer text is not outside feedback.
7. **No extra rounds of cross-reading.** | G9 / G11 | [E] | K05 | If any cross-read step is ever used, one exchange at most.
8. **Log disagreement and agreement-when-wrong between independent attempts as a signal for G1.** | G1 / S3 | [E] on error correlation (K08) | b20 | Disagreement triggers doubt; agreement does not prove.

### Test first (not yet in the schema)

9. **Split-then-merge for tasks with distributed evidence.** Attempts list facts first (no decision), code merges the list, then decide. | S2 / S3 | [S] | K10; d06, d07 | Only synthetic hidden-profile tasks. U1.
10. **Forced counterexample attempt.** One fresh attempt told to find a flaw in the leading answer; code decides. | S7 / S8 | [C] | K13; c07, d05, d06 | Measured on conformity, not accuracy at equal tokens. U2.
11. **Second model family in the vote.** | G4 / S3 | [C] | K03; a03, a11, d09, d10, d13 | Needs a second model; mixed results. U3.
12. **Premise-based vs conclusion-based aggregation for linked sub-questions.** | S7 | [S] | K15; a14, a24 | No LLM study; own design. U4.
13. **Tuned debate on mid-size models at equal FLOP.** | G9 | [C] | d04 | Matters only if it beats a vote by more than 1 to 3 pp on our tasks. U5.
14. **Sequential (not simultaneous) revision if several sub-agents ever edit a shared plan.** | S5 | [S] | d14 | Abstract only. U6.
15. **Attribution-free compressed memory when carrying earlier attempts across a loop.** | memory | [S] | d07 | U7.
16. **Weighting votes by measured error independence.** | G5 | [S] | d10 | U8.

## 8. Concrete tests on our bench

All arms get equal total tokens (setup included, per G7). Items: ARC-style grid puzzles, BRAINTEASER word puzzles, plus GSM8K/MMLU-Pro slices. Use at least 100 items per arm and 3 seeds; report the paired difference with a CI.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 Peer-hint damage | Closed-answer items with known truth | (a) fresh attempt, (b) same attempt shown a wrong majority hint of 3, (c) shown a right hint of 3 | Correct-to-wrong rate; wrong-to-correct rate | (b) worse than (a); gap above 10 pp for mid models, smaller for frontier. Confirms G4 on our model |
| T2 Debate vs vote | Reasoning items | plain; best-of-N code vote; 3-agent 1-round debate; tuned debate (agents, not rounds) | Accuracy at equal tokens | Vote >= debate; debate within 1 to 3 pp at best |
| T3 Split-then-merge | Multi-document items (evidence split over 3 to 5 fragments) | (a) attempts see all evidence, (b) fragments then free discussion, (c) fragments listed, code-merged, then decide | Accuracy | (c) close to (a); (b) far lower (d06 predicts a very large gap on synthetic tasks) |
| T4 Forced counterexample | Closed-answer items | vote of N vs vote of N-1 plus 1 counterexample attempt that must refute the leader | Accuracy; correct leaders wrongly overturned | Little accuracy gain; fewer confident-wrong cases. Add only if >= +2 pp |
| T5 Second model | Reasoning items | N same-model attempts vs N/2 + N/2 two families, code vote | Accuracy; agreement-when-wrong | Heterogeneous vote +1 to +5 pp if the second model is not much weaker |
| T6 Premise vs conclusion | Linked multi-step items | proposition-wise vote; premise-based vote then derive C in code; conclusion-only vote | Accuracy; rate of logically inconsistent final answers | Premise-based lowers inconsistency; accuracy gain unknown |
| T7 Label stripping | Judge or revise steps that read earlier attempts | with labels ("attempt A by expert") vs stripped | Flip rate; accuracy | Stripped >= labelled by a few points |
| T8 Error correlation audit | Any item set | pairwise agreement-when-wrong among N attempts | Mean agreement-when-wrong | Well above 1/K; use to set effective N |
| T9 Rounds | Items with cross-reading | 0, 1, 2, 5 rounds at fixed total budget | Accuracy | Flat or falling after round 1 |
| T10 Revision source | Items with failing code outputs | revise on code-located failure vs on peer comment vs "rethink" | Fix rate; break rate | Code-located failure best; "rethink" breaks more than it fixes |

## 9. What does not transfer, and why

- **Gilbert's joint commitment.** It is a normative relation among persons (obligations to one another). A single agent has no co-members. No operational test exists even in the philosophy literature (d22).
- **Group justification (Lackey).** Defeaters held by other members do not exist inside one model. The closest analogue (does all evidence reach the final decision?) is covered by the split-then-merge test, not by a theory of group agency.
- **Human collective intelligence factor.** Built from social perceptiveness, turn-taking and group composition. None applies to one agent.
- **Wisdom of crowds.** Needs independent errors; model copies share errors (60% agreement when both wrong). Voting still filters sampling noise, not shared bias.
- **Human conformity numbers (Asch about 32%).** Humans respond to social cost; models respond to text patterns and instruction tuning.
- **Network-structure results (Becker, Almaatouq).** Our agent has no network. Only the analogy "do not let one hub (a first attempt) anchor everyone" carries, and G4 covers it.
- **Multi-agent framework failure rates (MAST).** They describe systems we do not build.
- **Forecasting crowd result (N=31).** Too small; different task.
- **Social-convention and commons games.** Multi-agent coordination with incentives; no analogue in a single scaffold.
- **Findings from 3B to 27B open models** may not hold for frontier reasoning models; treat as hypotheses.

## 10. Open questions

1. Does debate or any group protocol beat code-voted fresh attempts at truly equal tokens on a frontier reasoning model? No test exists.
2. What is the flip rate versus number of agreeing peers in frontier models?
3. Does a forced dissenter raise accuracy on closed-answer tasks at equal tokens, or only cut conformity?
4. Does a second model family cut the 60% agreement-when-wrong, and does that raise vote accuracy at equal tokens? (K03, K08)
5. Does premise-based vs conclusion-based aggregation reduce inconsistency in LLM groups? No study found (K15).
6. Do the hidden-profile repairs (Exchange-then-Decide) generalise beyond 18 synthetic tasks?
7. What exactly do Gilbert, Lackey and Goldman claim in primary text? Only secondary sources were read.
8. Is the public-give-in-but-private-belief result (d02) present in frontier models? Steering worked in only 2 of 4 models.
9. Do the abstract-only 2026 results (d14, d15, d16) hold in full text?
10. Why did Du 2023 see a 14.8-point arithmetic gain that later work did not reproduce? Cost, model version, prompt, or sample size (100 tasks)?
11. Does the Riedl 2021 correction change the c-factor conclusion beyond the AVE?
12. Lu 2012 and Becker 2017 full text: only abstracts re-read; the -23% error figure is not re-verified here.

## 11. Sources

[V] = opened and read this session (full text, or the abstract page where noted); [M] = snippet or memory only.

- [V] Du, Li, Torralba, Tenenbaum, Mordatch (2023) Improving Factuality and Reasoning in Language Models through Multiagent Debate. https://arxiv.org/abs/2305.14325 (a01-a04, b10, c01, c02)
- [V] Choi, Zhu, Li (2025) Debate or Vote. https://arxiv.org/abs/2508.17536 (a05-a07, a25, b15)
- [V] Zhang et al. (2025) Stop Overvaluing Multi-Agent Debate. https://arxiv.org/abs/2502.08788 (a08, b14, b27, c04; some records name the first author Wang in error)
- [V] Wynn, Satija, Hadfield (2025) Talk Isn't Always Cheap. https://arxiv.org/abs/2509.05396 (a09, b16, b26, c12)
- [V] Wang, Wang, Su, Tong, Song (2024) Rethinking the Bounds of LLM Reasoning. https://arxiv.org/abs/2402.18272 (a10, a26, b13)
- [V] Chen, Saha, Bansal (2023/2024) ReConcile. https://arxiv.org/abs/2309.13007 (a11, a27, c06)
- [V] Chen, Ji, Xu, Zhao (2023) Multi-Agent Consensus Seeking via LLMs. https://arxiv.org/abs/2310.20151 (a12)
- [V] Chuang et al. (2024) The Wisdom of Partisan Crowds. https://arxiv.org/abs/2311.09665 (a13, b17)
- [V] Chuang et al. (2024) Simulating Opinion Dynamics with Networks of LLM-based Agents. https://arxiv.org/abs/2311.09618 (c17; abstract)
- [V] Dietrich (2013) Judgment Aggregation and the Discursive Dilemma. http://www.franzdietrich.net/ (a14, a24; full URL truncated in the evidence file)
- [M] List and Pettit (2002) Aggregating Sets of Judgments. https://doi.org/10.1017/S0266267102001098 (a15)
- [M] List and Pettit (2011) Group Agency. https://doi.org/10.1093/acprof:oso/9780199591565.001.0001 (a16)
- [M] Gilbert (1987, 1989) Modelling collective belief; On Social Facts. https://doi.org/10.1007/BF00869560 (a17, c18)
- [M] Lackey (2021) The Epistemology of Groups. https://doi.org/10.1093/oso/9780198460657.001.0001 (a18)
- [M] Goldman (1999) Knowledge in a Social World. https://doi.org/10.1093/0198238207.001.0001 (a19)
- [V] Huang et al. (2024) Large Language Models Cannot Self-Correct Reasoning Yet. https://arxiv.org/abs/2310.01798 (a20, b11, b24)
- [V] Smit, Grinsztajn, Duckworth, Barrett, Pretorius (2024) Should we be going MAD? https://arxiv.org/abs/2311.17371 (a21, b12, c03)
- [V] Wawer and Chudziak (2026) When AI Agents Disagree Like Humans. https://arxiv.org/abs/2604.03796 (a22)
- [V] Slavkovik (2016) An Introductory Course to Judgment Aggregation. https://arxiv.org/abs/1607.03307 (a23)
- [V] Woolley et al. (2010) Evidence for a collective intelligence factor. https://doi.org/10.1126/science.1193147 (b01)
- [V] Credé and Howardson (2017) The structure of group task performance. https://doi.org/10.1037/apl0000176 (b02)
- [V] Riedl et al. (2021) Quantifying collective intelligence in human groups. https://doi.org/10.1073/pnas.2005737118 (b03; abstract)
- [V] Correction to Riedl et al. https://europepmc.org/article/MED/35503915 (d17)
- [V] Lu, Yuan, McLeod (2012) Twenty-five years of hidden profiles. https://pubmed.ncbi.nlm.nih.gov/21896790/ (b04, d18; abstract only)
- [V] Mercier and Claidiere (2022) Does discussion make crowds any wiser? https://doi.org/10.1016/j.cognition.2021.104912 (b05; abstract)
- [V] Lorenz et al. (2011) How social influence can undermine the wisdom of crowd effect. https://pmc.ncbi.nlm.nih.gov/articles/PMC3107299/ (b06, b22)
- [V] Becker, Brackbill, Centola (2017) Network dynamics of social influence. https://pmc.ncbi.nlm.nih.gov/articles/PMC5495222/ (b07, b23, d19)
- [V] Jayles et al. (2017) How social information can improve estimation accuracy. https://doi.org/10.1073/pnas.1703695114 (b08; abstract)
- [V] Almaatouq et al. (2020) When social influence promotes the wisdom of crowds. https://europepmc.org/search?query=When%20social%20infl (d20; abstract-level)
- [V] Mellers et al. (2014) Psychological strategies for winning a geopolitical forecasting tournament. https://doi.org/10.1177/0956797614524255 (b09; abstract)
- [V] Cemri et al. (2025) Why Do Multi-Agent LLM Systems Fail? https://arxiv.org/abs/2503.13657 (b18, c09)
- [V] Schoenegger, Tuminauskaite, Park, Tetlock (2024) Wisdom of the Silicon Crowd. https://arxiv.org/abs/2402.19379 (b19, b25, c10)
- [V] Kim, Garg, Peng, Garg (2025) Correlated Errors in Large Language Models. https://arxiv.org/abs/2506.07962 (b20)
- [V] Yang et al. (2024) LLM voting: human choices and AI collective decision making. https://arxiv.org/abs/2402.01766 (b21; abstract)
- [V] Kaesberg et al. (2025) Voting or Consensus? https://arxiv.org/abs/2502.19130 (c05)
- [V] Zhu et al. (2025) Conformity in Large Language Models. https://arxiv.org/abs/2410.12428 (c07)
- [V] Ashery, Aiello, Baronchelli (2025) Emergent social conventions and collective bias in LLM populations. https://arxiv.org/abs/2410.08948 (c08)
- [V] Yao et al. (2025) Peacemaker or Troublemaker. https://arxiv.org/abs/2509.23055 (c11)
- [V] Choi et al. (2026) When Identity Skews Debate. https://arxiv.org/abs/2510.07517 (c13)
- [V] Kong et al. (2026) DISSENT. https://arxiv.org/abs/2612.03780 (c14; exact gains not extracted)
- [V] Piatti et al. (2024) Cooperate or Collapse: GovSim. https://arxiv.org/abs/2404.16698 (c15)
- [V] Wang et al. (2024) Mixture-of-Agents. https://arxiv.org/abs/2406.04692 (c16)
- [V] arXiv search pages used for gap checks (c19, c21, c26). https://arxiv.org/search/
- [M] Stanford Encyclopedia of Philosophy, Social Choice. https://plato.stanford.edu/entries/social-choice/ (c20; memory)
- [V] Qu, Fu, Hu (2026) Easier to Mislead Than to Correct. https://arxiv.org/abs/2606.01637 (d01)
- [V] Ni and Zou (2026) Silent Dissent. https://arxiv.org/abs/2610.02702 (d02; tables partly unparsed)
- [V] Soffer, Shwartz-Ziv, Shani (2026) LLMs Trust Their Own. https://arxiv.org/abs/2609.33495 (d03)
- [V] Wunderlich et al. (2026) Multi-Agent Reasoning under compute budgets. https://arxiv.org/abs/2605.01566 (d04)
- [V] Mansuri et al. (2026) Multi-agent discussion. https://arxiv.org/abs/2609.38324 (d05)
- [V] Li, Naito, Shirado (2026) Systematic Failures in Collective Reasoning (HiddenBench). https://arxiv.org/abs/2505.11556 (d06)
- [V] Imel et al. (2026) Rare, Relevant, and Still Wrong. https://arxiv.org/abs/2610.37624 (d07)
- [V] Babu et al. (2026) Consilience. https://arxiv.org/abs/2608.20564 (d08)
- [V] Li, Lin, Xia, Jin (2025) Rethinking Mixture-of-Agents. https://arxiv.org/abs/2502.00674 (d09)
- [V] Kuai et al. (2026) Statistical Framework for Auditing Behavioral Entanglement. https://arxiv.org/abs/2604.07650 (d10)
- [V] Lian (2026) Does Multi-Agent Debate Beat Sampling? https://arxiv.org/abs/2612.04570 (d11)
- [V] Zhao et al. (2026) When Debate Helps. https://arxiv.org/abs/2610.04686 (d12)
- [V] Ferreira, Liu, Zheng (2026) Beyond Symmetric Agents. https://arxiv.org/abs/2609.35875 (d13)
- [V] Cao (2026) Diagnosing Coordination Failures in Multi-Agent LLM Systems. https://arxiv.org/abs/2612.06884 (c22, d14; abstract only)
- [V] Su and Zhang (2026) Working Alone, Reaching Out. https://arxiv.org/abs/2612.06991 (c23, d15; abstract only)
- [V] de la Fuente Cuesta et al. (2026) Can Humanized Multi-Agent Systems Simulate Online Political Discussion. https://arxiv.org/abs/2612.07527 (c24, d16; abstract only)
- [V] Stanford Encyclopedia of Philosophy, Social Epistemology (secondary, via a summarising fetch). https://plato.stanford.edu/entries/epistemology-social/ (d21)
- [V] Stanford Encyclopedia of Philosophy, Collective Intentionality (secondary). https://plato.stanford.edu/entries/collective-intentionality/ (d22)

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 8 established claims: 5 confirmed as written, 3 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **F03.11-K04** (now contested: a source does not say this). Wynn et al. say correct-to-incorrect flips are highest when no peers agree with the agent and fall as more agree with it (opposite of the claim as the researcher read it), and the MMLU 40.0 to 28.0 example is a mixed 1 Llama + 2 Mistral group, not a same-model group; Yao 86.36% (homogeneous Llama3.3-70B) and Qu numbers (15.6 to 62.9, 32.7 to 51.5, 25.3 to 34.9 sublinear) verified.
- **F03.11-K08** (now single-source: the sources are not independent). Kim et al. fully supports it (HELM mean pairwise agreement 0.6 vs chance 1/3, 71 models; larger and more accurate models more correlated), but the other listed sources (Yao et al. sycophancy paper and a 'analysis' line pointing to arXiv 2305.14325) do not report cross-model error correlation, so only one source backs the claim; the Condorcet link is the researcher's inference.
- **F03.11-K20** (reworded: the sources support less). In Soffer et al. the -0.6 to -3.5 pp drop applies only to the four models at 27B+; across 12 models the first same-group ally leaves conformity unchanged (13.3% to 14.1%, n.s.) and 5 small/medium models conform more. Corrected claim: Peer influence is asymmetric: wrong unanimous peers hurt far more than right unanimous peers help (harmful revision 15.6% to 62.9% vs beneficial 32.7% to 51.5%), authority labels add a smaller effect (15.6% to 20.6%), and same-group identity raises conformity while a same-group dissenting ally does not reduce it on average across 12 models (13.3% to 14.1%, n.s.; only the four 27B+ models fall, by 0.6 to 3.5 pp, while five 3B-14B models rise).
