# Shared cognition: deep document

Subfield F02.04. Focus: cognition that arises in interaction (Salomon 1997 [V] is the listed key work; see the note in section 11). Evidence ids (a01-d21) are in evidence_a-d.jsonl, claim ids (F02.04-K01 to K32) in claims.jsonl, open gaps in critique.md. Our agent is ONE agent that thinks through a scaffold. This field is about groups. So most findings turn into "what to avoid" and "what a single agent can borrow".

## 1. What it is

Shared cognition studies thinking that happens between people, or between people and tools, and not inside one head. Core questions:

- How do groups pool what their members know? (hidden profiles, transactive memory)
- When does a group think better than its best member, and when worse? (collective intelligence, process loss)
- How do people build a common picture of a problem? (common ground, joint problem space, shared mental models)
- Does the same hold for groups of language-model agents? (debate, multi-agent systems, HiddenBench)

For our schema the field gives three things: (1) a strong, well-replicated failure pattern (groups talk about what everyone knows and skip what only one knows); (2) a large, mostly negative body of LLM evidence on debate and multi-agent setups at equal compute; (3) a few cheap ideas that a single agent can copy: list all facts before stating a view, keep alternatives open, verify before accepting a consensus.

## 2. History and theories in depth

**Socially shared cognition (1991-1997).** Resnick, Levine and Teasley (1991, a13 [M]) framed knowledge as built in interaction. Roschelle and Teasley (1995, a12 [M]) described a "joint problem space": two students keep a shared picture of the problem through talk and action. Clark and Brennan (1991, a15 [M]) modelled grounding: speakers pay a cost to reach mutual understanding, and the medium changes the cost. Salomon (ed., 1993; the task cites 1997; a14 [M]) separated "effects with" a partner or tool from "effects of" it. Hutchins (1995, a27 [M]) showed a ship navigation team computing by passing representations between people and instruments. None of these gave numbers in our evidence set; they are theory.

**Transactive memory (Wegner 1987; Lewis 2003, a28 [M]).** A group holds a joint memory: who knows what, plus the content. Lewis built a scale (specialisation, credibility, coordination) tied to performance.

**Hidden profiles (Stasser and Titus 1985, a01, a02 [V]).** Four-person groups picked one of three fictional candidates. If all facts were shared, 83% of 18 groups chose the best candidate A. If the key facts about A were split across members, 18% of 38 groups did (chi2(1, N=56)=21.59, p<.001). Mechanism: biased information sampling. A fact held by more members is more likely to be mentioned, so shared facts dominate and unshared facts stay hidden. Preferences formed from partial information then drive the group choice.

**Follow-ups on the mechanism.** Schulz-Hardt et al. 2006 (d20 [V abstract]): 135 three-person groups, 4 alternatives. Groups with unanimous wrong preferences rarely solved the profile. Pre-discussion dissent raised solution rates even when nobody held the right answer. Dissent size did not matter. Mojzisch and Schulz-Hardt 2010 (d21 [V abstract]): learning others' preferences before discussing lowers solving, because members attend less to exchanged facts. Four experiments, including face-to-face groups. Not explained by bolstering or information load.

**Meta-analysis (Lu, Yuan and McLeod 2012; a03, a04, b07, d19).** 65 studies, 101 effects, 3,189 groups. Groups mention about two SD more common than unique facts. Hidden-profile groups have about 8x lower odds of finding the solution. Moderators: group size, information load, share of unique facts, task demonstrability, hidden-profile strength. Search snippets give OR 17.09 for strong vs 2.62 for weak profiles; the exact 8.05 (CI 4.70-13.79) is snippet-level. Full text was paywalled.

**Team cognition (DeChurch and Mesmer-Magnus 2010; Mesmer-Magnus et al. 2017).** Shared mental models predict team performance (b01-b06). Details in sections 3 and 5.

**Collective intelligence factor (Woolley et al. 2010; a09, a10).** A general factor c across group tasks, tied to social sensitivity and even turn-taking more than to member IQ. Contested (section 5). Human-only.

**LLM era.**
- 2023: Du et al. debate (a16-a18). Park et al. generative agents (c17, c18). Li et al. theory-of-mind teams (c01-c03). Acerbi and Stubbersfield on cultural transmission in a model (c26).
- 2024: Smit et al. and Wang et al. show debate gains are small or vanish against strong baselines (a19-a22, c10-c13). Mixture-of-Agents (c16). Vaccaro et al. on human-AI teams (b12-b14). Schoenegger et al. on the "silicon crowd" (c19, c20).
- 2025: HiddenBench (a05-a07, b15-b19) shows LLM groups fail hidden profiles. Zhang et al. "stop overvaluing debate" (a23, b24). MAST failure taxonomy (a25, c04-c06). Kim et al. scaling study (c14, c15). Choi et al. debate is a martingale (d10).
- 2026: A wave of follow-ups: facilitators for humans (b21, d07), fixes for hidden profiles (d02, d04), dissent (d01), memory policies (d06), misinformation (b28), over-agreement (b30), transactive memory store (b29), equal-compute audits (d12, d13, d15).

## 3. Core findings with exact numbers

Status: E = established, S = single source, C = contested (as in claims.jsonl).

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Hidden profile: unshared facts not pooled, best option missed | 83% of 18 shared groups chose A vs 18% of 38 unshared; chi2(1,N=56)=21.59 | a01, a02 | E |
| Same across 65 studies | 3,189 groups; about 8x lower odds; common facts mentioned about 2 SD more; OR 17.09 strong vs 2.62 weak (snippet) | a03, b07, d19 | E (OR values single-source) |
| Coverage of unique facts predicts quality more than discussion focus | coverage stronger than focus | a04 | S |
| Early stated preferences block fact exchange; dissent helps even when wrong | 135 groups; 4 experiments | d20, d21 | E |
| LLM groups fail hidden profiles | 15 LLMs, 65 tasks: 30.1% with split info vs 80.7% single agent with full info | a05, b15 | S |
| Human check on 3 tasks | humans pre .125, post .385, full .604 (24 groups, p=.003 post vs full); GPT-4.1 .008, .233, .733 | a06, b16, d05 | S |
| Bottleneck is disclosure, not reasoning | Reveal-All GPT-4.1 .037 to .926, Gemini-2.5-Flash .173 to .982 (18 tasks) | b19, d03, d12 | E |
| Prompts, rounds, size barely help | Share All .467, Informing Asymmetry .367, zero-shot CoT .222, Cooperative .200, Conflictual .017; rounds 5/10/15/20 .108/.200/.233/.133; group size 3/4/5/7 post .514/.321/.180/.023 | b17, a07, d04 | E |
| Dissent effect is model-specific | GPT-4.1 best at 25% dissent (.492), GPT-4.1-mini best at 100% (.583), Gemini-2.5-Flash best at 0% (.889) | b18, d04 | E (no safe setting) |
| Structured exchange (facts plus one reason the leader may be wrong, then decide) | GPT-4.1 .037 to .800; Flash .173 to .727; Flash-Lite .043 to .743 (18 tasks); controller .83 vs round-robin .26 on 65 tasks | d04, d02 | E |
| Sharing more does not fix the decision | LLM facilitator +2.9 of 30 facts (d=0.61); optimal city 23% vs 31% none (p=.42); 281 groups | d07, d08 | E |
| LLM facilitator raised correct consensus in humans | 32.6% to 56.5%; 138 groups, N=414; OR 2.69 [1.15, 6.28], p=.022 | b21, b22 | C (not replicated by d07) |
| Debate beats single agent (founding, weak baselines) | arithmetic 67.0 vs 81.8; GSM8K 77.0 vs 85.0; MMLU 63.9 vs 71.1; biographies 66.0 vs 73.8; chess 91.4 vs 122.9 | a16, a17 | S (older models) |
| Persona agents in Du et al. | MMLU 71.1 to 74.2 | a17, c09 | contradicted by d13 |
| Debate does not beat a strong single prompt | Direct 67.41, one-demo 75.63; Debate 71.67 / 73.88 | a21 | E |
| Debate rarely beats CoT or SC | beats CoT in about 15% of 36 configs; SoM below CoT on 9 of 9 (GPT-4o-mini) | a23, b24 | E |
| Equal-compute audit | 516 configs: -0.042 vs sampled baselines; SC matches or beats debate in 93% of 980 settings; debate 84.4 vs SC-9 84.8 at 3.4x tokens | d12, d15, d13 | E |
| Majority vote explains debate gains | Qwen2.5-7B single .7205, debate T=2 .7377, vote .7691; Llama3.1-8B .6203, .6929, .7242 | d10 | E |
| Wrong-answer propagation | correct-to-incorrect flips exceed the reverse; agents starting in a wrong majority corrected only 3.6% to 34.4% | a22, a24, d11 | E |
| Multi-agent failures are mostly design and verification | 1,642 traces, 7 frameworks, failure 41% to 86.7%, kappa .88; fixes +9.4% and +15.6% | a25, c04-c06 | S |
| Gains depend on task structure | +80.8% (decomposable finance) to -70.0% (sequential planning); error amplification 17.2x independent vs 4.4x centralised | c14, c15 | S |
| Token confound | multi-agent research +90.2% over single Opus 4 at about 15x chat tokens; tokens explain 80% of BrowseComp variance | c23 | S |
| One liar wrecks the team | truth majority 72.50% honest vs 14.17% with a liar; 120 stories, 360 runs per condition | b28 | S |
| LLM groups over-agree | agent-human consensus gap 34.0 to 43.9 points; human full consensus 24.0% to 57.0% | b30 | S |
| Shared mental models predict team performance | r=.29 (19 corr, N=1,363), rho about .33; later rho .35 (n=7,775) | b01, b04 | E |
| Transactive vs shared-model ordering flipped | 2017: compilational rho .44 vs compositional .32 (reversed from 2010) | b05 | C |
| Team cognition adds variance | delta R2 .05, p<.01 (.12 to .17) | b06 | S |
| c factor | 699 people; first factor >43%; eyes test r=.26; turn-taking variance r=-.41 | a09, a10 | C |
| c replication | 3 studies, 312 people; member IQ about 80% of group differences | b09 | C |
| c pooled | 22 studies, 1,356 groups; loadings .27-.52; AVE 19.6% | b10 | C |
| Human-AI teams | g=-0.23 [-0.39,-0.07], 106 experiments, 370 effects; decision -0.27; creation 0.19 (ns); AI better -0.54, human better +0.46 | b12-b14, c21, c22 | S |
| Crowd of 12 LLMs equals 925 humans | Brier .20 vs .19, p=.85; 31 questions | c19 | S |
| Synergy without talk only when prompted to model others | 600 groups; ToM mediation ACME .034, p=.053; each member cuts odds 8% | a26, b23 | E (weak p) |
| Shared trajectory store | ALFWorld .471 to .643 (274 episodes); WebArena .182 to .205; tokens per success -11% to -34% | b29, d09 | S |
| Blackboard workspace | +4.33% over CoT, +5.02% over static multi-agent, 6 benchmarks | c27 | S |
| Belief state about teammates | GPT-4 valid actions 71.8% to 86.1%; 2nd-order ToM 64.3% to 69.4% | c01-c03 | C (d17 mixed) |
| Reader simulation with validation | GPT-4 STSS 39.4 to 73.9; without validation stage 57.8 | d18 | C |
| Persona diversity costs accuracy | max-diverse teams -2.1 to -4.4 points; mixed-model debate vs ensemble -1.04 | d13 | S |
| Escalate only on split vote | three-way split n=74: debate helps 16, hurts 2; unanimous n=127: helps 17, hurts 18 | d14 | S |
| Source tags hurt | removing who-said-it tags +14.4, +13.3, +24.4 points; rarity-first equals random (64.0 vs 64.5) | d06 | S |
| Cultural transmission biases and news diffusion | news spread 4% to 32% and 4% to 52% over two days in 25 agents | c17, c26 | E |

## 4. Mechanisms and models

**M1. Biased sampling model (Stasser and Titus).** Probability a fact is mentioned rises with the number of members who hold it. Implement as a simulator: each of n agents holds a set of facts; each turn one agent speaks one fact drawn with weight proportional to its holders. Expect shared facts to dominate. Use it to size how many turns a free discussion needs to cover unique facts. Fix by replacing sampling with an enforced listing step (Reveal-All), which removes the mechanism.

**M2. Preference-first anchoring.** A stated leaning before evidence exchange reduces attention to others' facts (d21), and unanimous wrong leanings block solutions (d20). Implement: forbid any answer statement until the fact list is written; store the facts first, the leaning after.

**M3. Disclosure-integration split.** Two stages: disclose all facts, then integrate. HiddenBench shows disclosure is the bottleneck (b19). Alsobay shows disclosure is not sufficient (d07: information about the wrong city got 86% more weight than the right city). Implement integration in code: tally equal-weight evidence per option, then decide.

**M4. Structured exchange protocol (d04).** Round 1: each agent states all its facts plus one reason the current leader may be wrong. Round 2: decide. Lifts GPT-4.1 from .037 to .800. Single-agent analogue (untested): list all facts, list one reason the leading answer may be wrong, decide.

**M5. Adaptive speech-act control (d02).** A controller reads belief entropy and a premature-consensus signal and picks Challenge, Clarify, SeekEvidence or Route. Needs recalibration per setup. For one agent the rule "challenge when all drafts agree too early" runs against d14 (forced revision on unanimous samples breaks correct answers) and G1. Do not adopt.

**M6. Debate as a martingale (d10).** Each agent's expected correctness does not change by reading peers' answers, so debate cannot add accuracy beyond the vote over initial samples. Implement: sample k, vote in code, compare to debate at equal tokens. An oracle that knows the truth helps (.8236) but needs ground truth.

**M7. Token-budget theory (d15).** Reading peers uses the shared context window and leaves less reasoning room. At 1200-token windows SC led by +42.0 points; the gap fell below 1 point by 6k tokens. Rule: after gathering extra material, reserve thinking budget.

**M8. Error amplification vs central check (c15).** Independent agents amplify errors 17.2x, a central checker 4.4x. Implement: any parallel branches end in one code-controlled verifier.

**M9. Transactive memory store (b29, d09).** Store successful trajectories with metadata; retrieve with a trained reranker (SVMRank). A who-knows-what index is untested.

**M10. Group-level c estimation (a09).** Factor analysis over group scores on varied tasks. Not implementable for one agent.

**M11. Belief-state notes (c01).** A written record of what each teammate knows, updated per turn. Single-agent analogue: a note on what the reader or user knows, then validate (d18).

## 5. What holds up

**Holds up well.**
- Hidden-profile failure in humans: founding study plus 65-study meta-analysis; Mojzisch replicated the preference effect in four experiments (d21). No failed replication found.
- Disclosure is the LLM bottleneck: HiddenBench, Chu and Shen (synthetic) and PACE (private criteria disclosed in 0.060 of items vs 0.009 expected) agree.
- Debate does not beat equal-compute baselines: nine or more sources (K09). PACE: -0.042; SC wins or ties in 93% of 980 settings; vote beats debate in Choi.
- Wrong-answer propagation: Wang, Wynn and Wu all report it.
- Team cognition predicts performance: the 2010 and 2017 meta-analyses agree on direction and size.

**Moderators.**
- Strong profile (unanimous wrong prior) is worst; task demonstrability and information load matter (a03, d19).
- Group size: LLM post-discussion accuracy falls from .514 (N=3) to .023 (N=7) (b17).
- Rounds: peak near 15, then fall (a07).
- Debate: agreement level (about +15% for Multi-Persona on USMLE when tuned; c11), model heterogeneity (+6.4% to +8.2% in Zhang), task structure (c14), split vs unanimous vote (d14).
- Human-AI: who is better alone (b14).

**Failures and contested results.**
- c factor: Bates and Gupta found member IQ explains most of it; the pooled data support a factor with process mattering.
- Transactive vs shared models: ordering flipped between 2010 and 2017.
- Facilitator: Cordova positive on decisions, Alsobay null on decisions. Unreconciled.
- Heterogeneity: positive with different models (Zhang), negative in one model family (d13). Llama-4-Scout is a counter-example (personas 87 vs 83 on MMLU).
- Belief tracking: positive in Li et al. and MetaMind, no reliable gain in Kostka.
- Du et al. gains are against 2023 baselines and shrink in later work.

**Interventions that worked.** Reveal-All; structured exchange with a reason the leader may be wrong; adaptive control; pre-discussion dissent in humans; rewritten role specs (+9.4%); a final verification step (+15.6%); stripping source tags (+13 to +24 points); retrieval of past successes; escalating only on a three-way split.

**Interventions that did not work.** Cooperative prompts; step-by-step prompts; more rounds; more members; personas in one model; temperature diversity (-0.11 to -0.41, ns); forced revision on unanimous votes; oracle relevance filters (lose 23.3 and 31.1 points in the classic cell); rarity-first selection (equal to random).

## 6. Language models

- **Hidden profiles.** 15 frontier LLMs reach 30.1% with split facts vs 80.7% with the full profile. GPT-4.1 pre-discussion .008, post .233, full .733. Humans on 3 tasks: .125, .385, .604. LLMs fail like humans, only more (b15, b16).
- **What changed it.** Reveal-All: GPT-4.1 .037 to .926, Gemini-2.5-Flash .173 to .982. Structured exchange: .037 to .800. Controller: round-robin .26 to .83, at or above Full-Info on 11 of 12 models. A Secretary that does not decide: .241 and .713. Withholding dissent removes the discussion gain (d01).
- **Facilitated humans.** One study +23.9 points correct consensus; another no decision gain.
- **Debate on reasoning.** Strong with 2023 ChatGPT (arithmetic 67.0 to 81.8), gone against SC or one demonstration. Frontier-model tests are few (GPT-4o-mini, Claude-3.5-haiku in Zhang; gemini-2.5-flash and gpt-5-mini in d11). Most equal-compute audits use small open models.
- **Over-agreement.** LLM groups reach consensus 34 to 44 points more often than humans, mostly on wrong answers (b30). One liar among five cuts truth majority from 72.5% to 14.2%, and 82.87% of true-only holders adopt the false report (b28).
- **Memory.** Group memory policies fail in task-specific ways; source tags create social proof (d06).
- **Multi-agent systems.** Failure 41% to 86.7%; best gains come from verification and role specs. Anthropic's blog: +90.2% with about 15x tokens, token use explaining most variance (company source, not peer reviewed).
- **Task structure.** +80.8% on decomposable work, -39% to -70% on sequential planning.
- **Crowds.** Averaging 12 LLMs matched 925 humans (Brier .20 vs .19); acquiescence bias present.
- **Theory of mind.** Explicit belief state: GPT-4 valid actions 71.8% to 86.1%. Newer test: ToM plus belief notes gave small median health gains on 4 of 5 models and a loss on Llama 8B (35.00 to 30.02), with no significance tests.
- **Cultural transmission.** LLM retelling keeps human content biases; 25 generative agents spread news 4% to 32-52%.

## 7. What our agent should take

Schema parts: G guardrail, S state, O operator, memory. Status: [E] established, [S] single-source, [C] contested.

### Add now (established)

1. **Keep G9 (no debate) and add the reasons.** G9 [E]; evidence a19, a21, a23, b24, d10, d12, d13, d15. Spend tokens on independent samples plus a code vote. Adds the martingale argument and the 516-configuration audit.
2. **Facts before stance.** S2 / O-gather [E]; evidence d20, d21, a02, b19, d03, d04. Write the full fact list before naming any leading answer. Human evidence is strong; for LLMs, disclosure as the bottleneck is established, the single-agent form is still untested (see Test first).
3. **Integration in code after listing.** O-gather plus G5 [E]; evidence d07, d08. Listing alone did not fix the decision (86% extra weight on the wrong option). Tally evidence per option with equal weight in code.
4. **Do not trust consensus; verify before accepting.** G4 [E]; evidence a22, a24, b28, b30, d11, c15. Agreement among samples is a hint. An answer that changes between drafts is logged and sent to a check (G2, G3).
5. **Reserve thinking room after gathering.** G11 [E]; evidence d03, d15 (K09 sources). Pulling in more text uses reasoning room.
6. **Equal-token baselines for every multi-agent or multi-draft element.** G7 [E]; evidence d12, d15, c23. Already in G7.
7. **One code-controlled verifier at the end of any parallel flow.** S8 [S, but consistent with G2]; evidence c06, c15.

### Test first

1. **Single-agent fact listing from separate sub-contexts (U1).** O-gather [S]; b19, d03, d04.
2. **One reason the leading answer may be wrong (U2).** O-challenge [S for single agent]; d04, d02, d20.
3. **Strip source and authorship tags (U3).** S1 / G5 [S]; d06.
4. **Facts-first vs answer-first order (U4).** S2 [E for humans, untested for LLMs]; d21, d20.
5. **Reader or user simulation with a validation stage (U5).** O-model-others [C]; d18, d17, c01.
6. **Escalate only on a split vote (U7).** G1 [S]; d14, d15.
7. **Retrieval of past successful traces (U8).** memory [S]; b29, d09.
8. **Equal-weight tally step (U11) and flip check (U12).** O-gather, G4 [S]; d07, b28.
9. **Persona or mixed-model voters (U6) and decomposition router (U10).** [C] and [S]; d13, a23, c14. Low priority.
10. **Who-knows-what index vs plain retrieval (U9).** memory [S]; d09 shows no ablation exists.

## 8. Concrete tests on our bench

All arms at equal total tokens; same items and seeds; report accuracy with a paired bootstrap CI.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 fact listing | HiddenBench-style tasks (profile split into 4 snippets, shown to the single agent as separate contexts) | (a) read snippets then answer; (b) list all facts, code tally, answer; (c) full profile in one context | accuracy; share of unique facts used | (b) near (c); (b) at least 0.20 above (a) |
| T2 challenge line | same | (b) vs (b) plus "one reason the leader may be wrong" | accuracy | +0.05 to +0.15 |
| T3 source tags | multi-source or retrieved-evidence items with who-said-it labels | tags kept vs stripped | accuracy | +5 to +15 points |
| T4 order | same | facts-first vs answer-first | accuracy | facts-first +0.03 to +0.05 |
| T5 debate vs vote | reasoning items (ARC, BrainTeaser, GSM8K-like) | 3-agent 2-round debate vs 5-sample code vote vs single strong prompt | accuracy | vote at least equal to debate |
| T6 escalation | same | always revise vs revise only on split vote vs none | accuracy; correct-to-wrong flips | gate wins, fewer flips |
| T7 reader simulation | social or writing items with a code or rubric check | plain vs simulated reader plus validation vs reader without validation | pass rate | +5 points |
| T8 persona or model mix | reasoning items | same-model SC vs personas vs mixed models | accuracy | persona at most equal to SC |
| T9 trace retrieval | repeated problem families | none vs plain retrieval vs indexed retrieval | success per token | plain above none; indexed uncertain |
| T10 liar injection | multi-draft items with one injected false claim | no check vs code check on changed answers | detection rate; final accuracy | check recovers at least half the lost accuracy |

## 9. What does not transfer, and why

- **Human c factor, turn-taking, gender mix, social sensitivity.** Properties of groups of different people; one agent has none (a09, b10).
- **Human-AI team results (b12-b14).** Our agent is not paired with a human decision-maker in the loop.
- **Group-size effects (b17).** One agent has no group; parallel samples are the nearest thing and G4 already governs them.
- **Personas and role debate.** Human groups gain from real differences in knowledge; prompt personas share one model's knowledge (G4). d13 agrees.
- **Common ground and joint problem space (a12, a15).** Need two parties; at most useful as a reader simulation (d18).
- **Facilitators for human groups (b21, d07).** They act on people's behaviour, not on a scaffold.
- **Generative-agent diffusion and cultural transmission (c17, c26).** Context for simulations, not for our bench.
- **Multi-agent research systems (c23).** The gain is largely tokens and breadth; our design is one agent at equal tokens.

## 10. Open questions

1. Does one agent listing facts from separate contexts reach full-information accuracy at equal tokens? No direct study.
2. Does a who-knows-what index beat plain retrieval for one agent?
3. Which of Cordova and Alsobay is right about facilitator effects on decisions? The Flint 2026 primary paper was not found.
4. Do the debate-vs-vote results hold on 2025-2026 frontier models? Most equal-compute audits use 3-12B open models.
5. Exact Lu et al. 2012 odds ratio, CI and moderators; Stasser's discussion-time and information-load work not opened.
6. Why is the dissent effect model-specific (b18, d04)?
7. Does the martingale argument hold when agents hold different private information? Hidden profiles violate its assumption.
8. When do belief-state notes help? Li 2023 positive, Kostka 2026 null, MetaMind positive only with validation.
9. Is a collective-intelligence factor real for LLM groups? Riedl 2026 suggests synergy only with ToM prompting (p=.053).

## 11. Sources

[V] = opened and read in this run; [M] = snippet or secondhand only.

- Stasser and Titus 1985 [V]: https://www.uni-muenster.de/imperia/md/content/psyifp/aeechterhoff/vorlesungkommunikation/stasser_titus_unsharedinfogroupdisc_jpsp1985.pdf (a01, a02)
- Lu, Yuan and McLeod 2012 [M full text; V abstract only]: https://journals.sagepub.com/doi/abs/10.1177/1088868311417243 and https://pubmed.ncbi.nlm.nih.gov/21896790/ (a03, a04, b07, d19)
- Schulz-Hardt et al. 2006 [V abstract]: https://pubmed.ncbi.nlm.nih.gov/17144766/ (d20)
- Mojzisch and Schulz-Hardt 2010 [V abstract]: https://pubmed.ncbi.nlm.nih.gov/20438225/ (d21)
- Li, Naito and Shirado, HiddenBench [V]: https://arxiv.org/abs/2505.11556 and https://arxiv.org/html/2505.11556 (a05-a07, b15-b19, d04, d05)
- HiddenBench follow-up list [M]: Consilience 2608.20564, When Truth Is Distributed 2608.03421, Rare Relevant and Still Wrong 2610.37624 (a08); the three were each opened separately, see below
- Dissent withheld 2026 [V]: https://arxiv.org/html/2609.38324 (d01)
- Consilience [V]: https://arxiv.org/html/2608.20564v1 (d02)
- Chu and Shen 2026 [V]: https://arxiv.org/html/2611.33318 (d03)
- Imel et al. 2026 [V]: https://arxiv.org/html/2610.37624 (d06, d08)
- Alsobay et al. 2026 [V]: https://arxiv.org/html/2508.08242 (d07)
- Flint et al. 2026 [M, secondhand via d08]
- Cordova et al. 2026 [V]: https://arxiv.org/pdf/2611.19652 (b21, b22)
- When truth is distributed 2026 [V]: https://arxiv.org/html/2608.03421 (b28)
- Shao 2026 [V]: https://arxiv.org/pdf/2609.20543 (b30)
- MATM 2026 [V]: https://arxiv.org/html/2606.19911 (b29, d09)
- Woolley et al. 2010 [V]: https://www.cs.cmu.edu/~ab/Salon/research/ (a09, a10); journal page https://doi.org/10.1126/science.1193147 [M] (b08)
- Bates and Gupta 2017 [V]: https://www.pure.ed.ac.uk/ (b09)
- Riedl et al. 2021 [V]: https://dspace.mit.edu/ (b10, b11)
- DeChurch and Mesmer-Magnus 2010 [V]: https://atlas.northwestern.edu/papers/sharedTeam.pdf (b01-b03)
- Mesmer-Magnus et al. 2017 [V]: https://atlas.northwestern.edu/wp-content/uploads/2021/01/ (b04-b06)
- Barron 2003 [M]: https://www.tandfonline.com/doi/abs/10.1207/S15327809JLS1203_1 (a11)
- Roschelle and Teasley 1995 [M] (a12); Resnick, Levine and Teasley 1991 [M] (a13); Clark and Brennan 1991 [M] (a15); Hutchins 1995 [M] (a27); Wegner 1987 and Lewis 2003 [M] (a28)
- Salomon (ed.) Distributed cognitions [M] (a14). Note: the evidence line dates the volume 1993 while the task names 1997; unverified.
- Du et al. 2023 [V]: https://arxiv.org/abs/2305.14325 (a16-a18, b26, c07-c09)
- Smit et al. 2024 [V]: https://arxiv.org/abs/2311.17371 (a19, a20, b25, c10, c11)
- Wang et al. 2024 [V]: https://arxiv.org/abs/2402.18272 (a21, a22, c12, c13)
- Zhang et al. 2025 [V]: https://arxiv.org/abs/2502.08788 (a23, b24)
- Wynn et al. 2025 [V]: https://arxiv.org/pdf/2509.05396 (a24)
- Choi et al. 2025 [V]: https://arxiv.org/html/2508.17536v2 (d10)
- Wu, Li and Li 2025 [V]: https://arxiv.org/html/2511.07784 (d11)
- PACE 2026 [V]: https://arxiv.org/html/2611.17610 (d12)
- Beyond symmetric agents 2026 [V]: https://arxiv.org/html/2609.35875 (d13)
- Statistical scouting 2026 [V]: https://arxiv.org/html/2605.09618 (d14)
- Think more or read more 2026 [V]: https://arxiv.org/html/2610.23246 (d15)
- From debate to deliberation 2026 [V]: https://arxiv.org/html/2603.11781 (d16)
- Cemri et al. 2025 MAST [V]: https://arxiv.org/abs/2503.13657 (a25, b27, c04-c06)
- Kim et al. 2025 [V]: https://arxiv.org/abs/2512.08296 (c14, c15)
- Riedl 2026 [V]: https://arxiv.org/pdf/2510.05174 (a26, b23)
- Vaccaro et al. 2024 [V]: https://arxiv.org/pdf/2405.06087 and https://pmc.ncbi.nlm.nih.gov/articles/PMC11659167/ (b12-b14, c21, c22)
- Li et al. 2023 theory of mind [V]: https://arxiv.org/abs/2310.10701 (c01-c03)
- Kostka and Chudziak 2026 [V]: https://arxiv.org/html/2603.00142 (d17)
- MetaMind [V]: https://arxiv.org/html/2505.18943 (d18)
- Mixture-of-Agents [V]: https://arxiv.org/abs/2406.04692 (c16)
- Park et al. 2023 [V]: https://arxiv.org/abs/2304.03442 (c17, c18)
- Schoenegger et al. 2024 [V]: https://arxiv.org/abs/2402.19379 (c19, c20)
- Anthropic 2025 [V]: https://www.anthropic.com/engineering/multi-agent-research-system (c23, c24)
- Zhang et al. 2024 CoELA [V]: https://arxiv.org/abs/2307.02485 (c25)
- Acerbi and Stubbersfield 2023 [V]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10622889/ (c26)
- Han and Zhang 2025 blackboard [V]: https://arxiv.org/abs/2507.01701 (c27)

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 12 established claims: 7 confirmed as written, 5 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **F02.04-K04** (number corrected). HiddenBench Table 6: baseline 0.037 (GPT-4.1) and 0.173 (Gemini-2.5-Flash) rise to 0.926 and 0.982 under Reveal-All; the .80 figure belongs to the Exchange-then-Decide protocol (K29), not forced disclosure. PACE 0.060 and Chu and Shen agreement not verifiable from abstracts. Corrected claim: The LLM-group bottleneck is disclosure, not reasoning: forcing every fact out in round 1 (Reveal-All) lifts accuracy from 0.037 to 0.926 for GPT-4.1 and from 0.173 to 0.982 for Gemini-2.5-Flash on 18 HiddenBench tasks, nearly matching Full Profile. Gap search: no single-agent test yet.
- **F02.04-K05** (reworded: the sources support less). Rounds result (peak at T=15 then decline) and prompt results are from GPT-4.1 only over T in 5,10,15,20; HiddenBench dissent effects are inconsistent across models as stated; d01 supports dissent-withholding effects only. Corrected claim: For GPT-4.1 on HiddenBench, more discussion rounds (peak 0.233 at 15 rounds, 0.133 at 20) and cooperative or step-by-step prompts do not fix distributed-information failure; dissenters have inconsistent effects across models.
- **F02.04-K20** (reworded: the sources support less). 72.50 to 14.17 percent is truth recovery pooled over three systems and 120 object-movement scenarios (ok); but the consensus finding is from a single Wason-task replay with 34-44 point gaps, which the abstract limits to this setting. Corrected claim: One lying witness in a five-agent team cuts truth recovery from 72.5% to 14.2% (120 object-movement scenarios, three LLM systems); in a replay of human Wason-task groups, LLM groups showed 34-44 points more consensus than humans (Shao 2026), a result limited to that setting.
- **F02.04-K23** (reworded: the sources support less). Acerbi and Stubbersfield tested only ChatGPT-3 (five preregistered chains); Park et al. numbers are right (4 percent to 32 and 52 percent) but show information diffusion between 25 agents, not content-bias reproduction, so the two clauses are different findings. Corrected claim: ChatGPT-3 reproduces several human cultural-transmission content biases (gender-stereotype-consistent, social, negative, threat-related, biologically counterintuitive content) in transmission chains (Acerbi and Stubbersfield 2023); separately, in the Smallville simulation of 25 generative agents, knowledge of two items spread from 4% to 32% and 52% of agents over two game days (Park et al. 2023).
- **F02.04-K27** (now single-source: the sources are not independent). Numbers verified in Alsobay et al. (2.9 more facts of 30, d=0.61; optimal choice 23 percent LLM vs 31 percent none, ns), but d08 listed as a second source is an unrelated paper (Imel et al., memory in LLM group decisions) that does not mention the facilitator results, so only one source supports it.
- **F02.04-K01** (now single-source: only one opened source, code check).
- **F02.04-K22** (now single-source: only one opened source, code check).
