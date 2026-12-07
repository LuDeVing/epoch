# Transactive memory: deep document

*Subfield F02.11. Sources: evidence_a-d.jsonl (ids a01-a29, b01-b30, c01-c26, d01-d19), claims.jsonl (K01-K25), critique.md. Status marks: [E] established, [S] single-source, [C] contested.*

## 1. What it is

A transactive memory system (TMS) is a group's shared way of remembering. It has two parts.

- Each person's own memory.
- Each person's record of who else knows what, plus the talk that keeps those records current.

Wegner's core idea is "label plus location". A person keeps a label for an item and the location (the other person) that holds it. The content stays with the holder. The group can then hold more than any one head. The system is only as good as the directories: an out-of-date directory sends people to the wrong place (a02, a13).

Three processes (a02):

1. Transactive encoding: people discuss where information should be stored.
2. Storage: items are split across people.
3. Retrieval: find the holder, ask, sometimes combine items from several holders.

Two structures (a03):

- Differentiated: members hold different content, all know who holds what. Suits expert assemblies.
- Integrated: members hold overlapping content and know the overlap. Suits sales staff who all sell the same product.

Why the label matters for us. Our agent is one model, not a group. The subfield is relevant only where our scaffold spawns several agent copies or sub-agents, shares memory between them, or routes a question to a "holder". The assigned relevance note said "not relevant"; the honest reading is: relevant only to multi-view subtasks and shared memory, and the biggest finding for us is a warning (hidden-profile failure, G9 overlap). Most "transactive memory" LLM papers only borrow the name (c09, c10).

## 2. History and theories in depth

**1985.** Wegner, Giuliano and Hertel proposed that two minds plus their communication form one memory unit, as an answer to old "group mind" ideas (a12, not opened; described via Wegner 1987). Applied to couples.

**1987.** Wegner's chapter (a01-a06, opened). Main claims:

- People recall more from areas they judge to be their own expertise.
- People also take on items they are circumstantially responsible for, but only when the partner is not an expert there (a04).
- Agreement on who is the expert (self vs other) tracked relationship satisfaction in 60 couples; agreement on "both" or "neither" did not (a05).
- Losing a partner leaves labels with no content, so the person is worse off than before the system (a06). Speculative.
- Data base: unpublished Giuliano and Wegner (1985), 20 dating couples, 64 items. Small, within-subject (a04).

**1991.** Wegner, Erber and Raymond, the founding experiment (a07-a11, opened). 59 dating couples. 2x2: natural couple vs impromptu opposite-sex pair, with or without assigned categories. Crossover result, detailed in section 3. It is the only direct test of "imposed roles hurt natural specialisation". No direct replication found (critique).

**1995.** Wegner's computer-network model (a13, not opened): people as computers whose directories record which other computer holds what.

**1995-2003: from couples to teams.** Liang, Moreland and Argote 1995: groups trained together built a stronger TMS and performed better, mediated by TMS (a19, scanned PDF, not read). Moreland and Myaskovsky 2000: skill-ranking feedback without communication gave a similar boost (a20, secondary). Hollingshead 2001: TMS is differentiated when expertise differs and incentives reward different recall; integrated when expertise is similar and incentives reward the same (a17, abstract). Lewis 2003 made the 15-item scale with three indicators: specialisation, credibility, coordination (a21, secondary). Austin 2003: in mature groups, TMS (stock, specialisation, consensus, accuracy of who-knows-what belief) related to goal performance (a18, abstract). Ren and Argote 2011 reviewed 25 years and split TMS into structure and dynamic processes (a22, secondary; not a meta-analysis).

**2011.** Sparrow, Liu and Wegner, "Google effects on memory": when people expect future access they recall less of the content and more of where to find it (a14). Treated the internet as a transactive memory partner. Replication trouble follows (section 5).

**2016-2024: the collaborative inhibition line.** A parallel human literature asks whether groups recall less than pooled individuals. Marion and Thorley 2016 (b09) and Luo et al. 2024 (b01-b08) give the numbers. It is the cleanest test of whether talking together wastes knowledge.

**2018-2022.** Barnier et al. found long-married older couples gain from remembering together on meaningful tasks (a23). De Pasquale and Valcher gave the first control-theory model (a24).

**2023-2026: AI.** FANToM tests tracking who knows what (c11). HiddenBench and related work test LLM hidden profiles (b20, c13, d09). Several 2026 preprints build "transactive" shared memory for agents (a25, c09, c10). Others test who-is-reliable profiles (c01, d04) and discovery of who can do what (d01).

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Natural couples recall more only when free to organise; imposed categories reverse it | Pair recall interaction F(1,55)=10.00, p<.003. Free: natural 31.40 vs impromptu 27.64, t(55)=1.69, p<.05 one-tailed. Assigned: natural 23.75 vs impromptu 30.14, t(55)=2.90. 59 couples | Wegner, Erber, Raymond 1991 (a07-a10) | [S] single study, weak half |
| Individual recall mirrors pair recall | F(1,55)=10.92. Free: 18.90 vs 16.31. Assigned: 13.66 vs 18.21. Intrusions mean 1.45, no condition difference | a09 | [S] |
| Natural pairs agree on who is expert more than strangers | 5.52 vs 4.04 of 7 categories (chance 3.5), t(57)=4.60 | a10 | [S] |
| "Forgetting one's own assigned expertise" | 17% vs 28% recalled, F(1,17)=4.86; only 21 couples, post hoc | a11 | [S] weak |
| Earlier couples data: recall higher in own-expertise areas | 20 couples, 64 items; partner-expertise effect t(1,39)=5.85, p<.01 | Giuliano & Wegner 1985 via a04 | [S] unpublished |
| Collaborative inhibition (groups < pooled solos) | d=0.54 (CI 0.49-0.58), 140 studies, 185 effects, N=19,492; trim-and-fill d=0.40 (0.33-0.51); I2=73.28%, fail-safe N=31,401 | Luo 2024 (b01, b02) | [E] |
| Same finding in an earlier meta-analysis | 75 effects, 64 studies; larger for bigger groups, free-order recall, strangers | Marion & Thorley 2016 (b09, abstract) | [E] |
| Familiarity removes inhibition | Couples k=9 d=-0.19 (CI -0.69 to 0.31); friends k=8 0.18; acquaintances k=21 0.45; strangers k=46 0.75. QB=17.68 | b03 | [E] direction; small cells |
| Gender mix | Same-sex k=40 d=0.64; opposite-sex k=15 d=-0.11. QB=15.08 | b04 | [S] no mechanism |
| Age | Children 0.52, adolescents 0.44, adults 0.65, older adults k=11 -0.09 (p=.68). Shrinks with publication year b=-0.02 | b07 | [S] |
| Culture | Western 0.76 vs Eastern 0.47 (QB=11.53); not significant in published-only set (QB=2.31, p=.13) | b05 | [C] fragile |
| Monitoring step removes inhibition | Absent k=173 d=0.66; present k=12 d=0.14 (CI -0.08 to 0.36). QB=18.47. All 12 are dissertations | b06 | [S] |
| Long-married older couples gain together | 39 couples; benefit clearest for countries and friends tasks; stable at 2 years | Barnier 2018 (a23) | [S] |
| Hidden profile: groups over-discuss shared facts | 65 studies, 101 effects, 3,189 groups; hidden-profile groups ~8x less likely to find solution; medium did not matter | Lu 2012 (b10, abstract) | [E] |
| Hidden-profile competing cause: repetition bias | Judges swayed by repetition even when warned; Exp 1 N=84, Exp 2 N=54, Exp 3 N=95 | Fiedler 2018 (b19) | [S] |
| TMS predicts team performance, context-dependent | 76 studies, 6,869 units; stronger with higher power distance and collectivism; effect sizes not obtained | Bachrach 2019 (b11, d18, abstract) | [E] direction only |
| Field: coordination is the strongest Lewis dimension | 214 teams, 852 surveys; coordination 0.309 (p=.004), specialisation 0.230 (p=.098), credibility 0.229 (p=.074); correlations with performance 0.574-0.619 | b14, d19 | [S] self-report, one country |
| Curiosity builds TMS, via formalised teams | 87 teams; curiosity to TMS b=0.42; TMS to performance 0.67; indirect 0.28 (CI 0.05-0.63); slope at +1 SD formalisation 0.70 vs -1 SD 0.14 (ns) | b12, b13 | [S] |
| Google effect, Study 1 (Stroop priming) fails | Camerer 2018: N=104 (+130) failed. Hesselmann 2020: BF01=5.07 at N=89 | a15 (BF01=9 unverified), b17, d15 | [C] |
| Google effect meta-analysis | 22 articles, 30,889 people; only North America reliably negative: -1.0365 (CI -1.8758 to -0.1972); memory-task subgroup CI crosses zero | Gong & Yang 2024 (a16, b16) | [C] |
| Save-vs-delete memory cost needs a reliable store | Appears after a reliable practice phase; absent after unreliable | Schooler & Storm 2021 (d16) | [S] |
| Internet use goes with better recall | N=36,542; immediate recall F(4,36445)=341.73, eta2=0.03 | b15 | [C] correlational |
| Phone presence | k=56, n=7,093; only working memory capacity reduced | b30 | [C] |

## 4. Mechanisms and models

**Directory model (Wegner).** State per member: own store S_i, plus a directory D_i mapping topic label to member id. Query for topic t at member i: if t is in S_i, answer; else look up D_i[t], ask that member, optionally merge answers from several holders. Quality depends on directory accuracy and freshness. Update rule: when a member answers or fails, update D_i. In couples, accuracy of D comes from joint encoding: people hear what the other studied.

**Differentiated vs integrated (a03, a17).** Choose structure by expertise spread and incentive. If everyone must answer the same questions, overlap (integrated). If coverage matters, split (differentiated) and keep directories accurate.

**Control-theory model (a24, proved).** Each agent has an expertise level and weights on others. With no stubborn agents and all self-weights in (0,1], every agent converges to the maximum initial expertise. With stubborn agents, only bounds per communication class. Assumes learning only by averaging toward others. Engineer reading: pure imitation propagates the best member's skill; it cannot exceed it.

**Why groups lose recall: retrieval-strategy disruption (b08, b09).** Each person has a personal retrieval order. Hearing others disrupts it. Social loafing and fear of evaluation get little support: inhibition stayed when motivation was raised. Familiar partners know each other's order, so no disruption. A monitoring step (judging what is known) removes it (d=0.14).

**Why groups fail hidden profiles (b10, b19, b25).** Three links must work: disclose, transmit, integrate (c14). Shared facts get mentioned more and repeated, and judges treat repetition as evidence. In LLM groups, the bottleneck is surfacing: Reveal-All gives 0.926 where baseline is 0.037 (b25).

**Exchange-then-decide protocol (b26).** Four agents, each with a private fact subset. Two exchange rounds: each agent states 1 to 2 of its own facts plus one reason the front-runner may be wrong. Then one decision pass. Does not tell agents that information is split. Result: 0.037 to 0.800 (GPT-4.1).

**Controlled communication (d09).** A small controller decides each round who speaks and what to disclose. Rule controller 0.843 vs round-robin 0.285 and full info 0.731 (15 models).

**Peer-reliability profile (c01-c03, d04).** Two-stage: stage 1 sees only the history of peers' past answers and writes a profile naming the reliable peer; stage 2 answers with the profile in context. The split alone helps untrained models (c02). Sigma-Mem keeps a per-peer reliability score updated from correctness feedback and uses a weighted vote (d04).

**Provenance and independence (c06-c08, d06-d07).** Tag each stored claim with lineage. Count independent sources, not copies. Decouple evidence from paraphrases. Copies reworded evade verbatim checks (c08).

**Capability fingerprint (d11, d12).** A cheap probe set yields a structured per-model profile, used to set team size and links. Structured profile beats prose.

**Shared trajectory store (a25).** Store solved trajectories of many agents in one index; retrieve for a new task; a learned reranker (SVMRank) sorts them. Same-type trajectories help more than cross-type (a26).

## 5. What holds up

**Robust.**

- Collaborative inhibition exists in strangers: d=0.54 over 140 studies; survives bias correction at 0.40 (b01, b02).
- It shrinks or vanishes with familiarity (couples -0.19, older adults -0.09) and when a monitoring step is present (0.14) (b03, b06, b07). The cells are small (k=8-12) and CIs include zero, so "vanishes" is a direction, not a number.
- Hidden-profile failure in human groups: 8x less likely to find the answer (b10). Facilitation helped in one human trial: 32.6% to 56.5%, OR 2.69, N=414 (d13).
- Hidden-profile failure in LLM groups, from two labs: 30.1% vs 80.7% (b20) and 0.285 vs 0.731 (d09). Scale does not predict it (b20).
- TMS to team performance correlates positively across 76 studies, context-dependent (b11). Coordination is the most consistent field dimension (b14).

**Failed or fragile.**

- Wegner 1991 crossover: no direct replication. The "natural couples do better when free" half is one-tailed p just under .05 and the authors call it "not particularly robust" (a08). The "assignment hurts" half is larger (a08).
- Sparrow Study 1 failed twice (Camerer N=104+130; Hesselmann BF01=5.07, N=89) (b17, d15). Original authors dispute design differences. Studies 2-4 never replicated in any source found. Meta-analysis effect is North America only and the upper CI is near zero (b16). The save-vs-delete cost needs a store seen as reliable (d16). Large panel data run the opposite way (b15), though correlational.
- Culture moderation of inhibition vanishes in published-only data (b05).
- a15 reports BF01=9 for Hesselmann; the page text gives 5.07. Use 5.07.

**Interventions that worked.**

- Human: a monitoring step (d=0.14 vs 0.66); same-trained groups (a19, not read); LLM facilitator for human hidden-profile groups (d13).
- LLM: Reveal-All (oracle, not deployable) 0.037 to 0.926; exchange-then-decide 0.037 to 0.800 (b26); controlled communication 0.285 to 0.843 (d09); two-stage peer-profile split 67.6 to 78.4 (c02); structured vs prose model profile 90.84 vs 87.74 (d12); provenance-aware arbitration 51.8 to 67.3, mostly from decoupling (d06, d07).

**Interventions that did not work.**

- More discussion rounds: peak at 15 rounds (0.233) then fall to 0.133 at 20 (b21).
- More agents: gain from discussion falls from +0.348 at N=3 to +0.006 at N=7 (b23; task counts per N differ from 5 to 58).
- Style prompts (cooperative, constructive, CoT) stay near 0.2; only "share all information" reached 0.467 (b22).
- A passive summariser: 0.241 for GPT-4.1, 0.713 for Gemini-2.5-Flash (b25), so model-dependent.
- Forced dissent: helps GPT-4.1 (0.233 to 0.492 at 25%) and hurts Gemini-2.5-Flash (0.889 to 0.306) (b24).
- Retrieval off in shared memory barely changes false writes (c22).
- Full transcript as memory can score below no notes (d14).
- Memory tools: Mem0 de-duplicates but admits falsehoods (c08).

**Moderators.** Familiarity, gender mix, age, culture (fragile), monitoring, group size, free vs categorised recall, power distance and collectivism (TMS-performance), formalisation (curiosity-TMS, b13), perceived reliability of the store (d16).

## 6. Language models

**Who-knows-what tracking (FANToM, c11, c12, c24).** All-question-types score (every one of six forms right): human 87.5; GPT-4 0613 with CoT 26.6 (June) and 14.8 (October); ChatGPT CoT 3.7; Flan-T5-XL fine-tuned 53.7. Without CoT the all-types score is 0.0 for the models listed. Answerability questions (list plus yes/no): human 90.6, GPT-4 CoT 40.2. Belief choice vs belief free response: GPT-4 54.3 vs 24.6. CoT shifted error type but did not close the gap. Only 2023 models; no newer model results in these lines.

**Hidden profiles (b20-b26, c13, c14, d09, d10).**

- 15 LLMs, 65 tasks: 30.1% group accuracy vs 80.7% with all facts. Gain after discussion from -0.004 (GPT-5-Nano) to +0.454 (Gemini-2.5-Pro).
- Rounds, agent count, and persona style do not fix it (section 5).
- Reveal-All 0.926/0.982; exchange-then-decide 0.800/0.727/0.743; Secretary 0.241/0.713.
- Independent lab (Consilience): no discussion 0.083, round-robin 0.285, full information 0.731, rule controller 0.843. On GroupTravelBench variant: fixed discussion 0.4982, full info 0.3657, best controller 0.6682. Full information was worse than fixed discussion there.
- Theory (c13): minority grows only if withholding cost c is below gamma/(gamma+a); forcing c=1 nearly removes the gain. 120 tasks, nine LLMs, N=5 agents.
- Split-view debate in PACE: private criteria fully disclosed in 0.060 of items vs 0.009 expected if independent; debate below four-choice chance (c14, partial read).
- iAgents (b27, b28): GPT-4 above 50% on most datasets, hardest scheduling under 20%. Removing the missing-facts navigator cut Schedule easy 36.67% to 10.00%.

**Discovering who can do what (Incognita, d01-d03).** 864 trials, 4 OpenAI models, 18 tasks. Mean success 0.83 direct, 0.74 indirect, 0.45 socially distributed. Right holder contacted at least once: 0.62 or more. Wasted questions per trial 5.4-7.3 (social) vs 1.3-1.9 (indirect). Only 2 of 4 pre-specified contrasts exclude zero. Authors name a disclosed capability map as untested next step.

**Who is reliable (c01-c05, c26, d04, d05).** Without history, models follow the crowd: when all peers are wrong, accuracy falls 73.0 to 5.4 (outcome RL). Trust profile helps most in adversarial settings (Gemini 3 Flash 84.4 aggregate to 97.8 ECL(E); MMLU-Pro N=90). Natural settings: small gains (Gemini 3 Pro 87.8 to 85.6). Qwen3-4B with ECL beat history-agnostic Qwen3-30B (90.0 vs 81.1). Sigma-Mem: 60.86-60.99 vs majority 59.12 (+1.8) on non-adversarial data with very unequal peers. Token parity unreported.

**Shared memory hygiene (c06-c08, c22, c23, d06-d08, d14).** A lone false belief is repeated 0.98 of the time; with a visible true competitor 0.15. Majority-style admission on Qwen3.5-9B: damage 1.000. Governance: 0.152. Lineage oracle: zero false adoption, but independent false sources still get written at 0.95. CAMA: 51.8 (majority) to 67.3; ablation: without decoupling 58.4, without provenance prior 64.4. Test pools synthetic. Attribution tags shift deciders by 13 to 24 points (d14, abstract page only).

**Shared trajectory stores (a25, a26).** ALFWorld 274 tasks: 47.1 (none), 55.1 (single-stage), 64.3 (reranker); steps 11.77 to 10.35. WebArena 88 tasks: 18.2 to 20.5, non-monotone in index size. Tokens per solved task fell 11 to 34%. Not equal-token against a single-agent control.

**Role-split memory managers (c09, c10, c25).** AMA: LoCoMo 0.774 vs best baseline 0.740; 3,613 tokens vs 18,625 for full context. Refresher removal drops LongMemEval knowledge update 0.897 to 0.568. No single-agent control with the same prompts. LLMA-Mem transactive module never ablated alone.

**Backbone competence (d11, d12).** Probe fingerprint predicts collaboration need. MMLU strong backbones 81.67 vanilla to 89.97 with 36.26% fewer tokens; weak 74.07 to 78.65. Profile ablation: structured 90.84 vs prose 87.74 (+100.67% tokens).

**Humans with AI (a27-a29, b29, c18).** Interviews (N=14): people know what GenAI can do; it keeps only session knowledge of them. SEM (N=891): GenAI experience helps critical thinking only through coordination and rework behaviours. Self-report.

**Caveat across the section.** Nearly all of it is 2026 preprints from one group each. Most "transactive memory" LLM papers do not test Wegner's label-plus-location mechanism or differentiated vs integrated structure (critique).

## 7. What our agent should take

Schema context: G9 says no debate; G4 says samples from one model are not independent; G7 requires equal-token wins. Our agent is single, so everything below applies only when the scaffold uses several isolated contexts or a memory store. Nothing in this subfield is tested at equal tokens against our baseline.

### Add now (established)

| # | Item | Part | Status | Evidence |
|---|---|---|---|---|
| A1 | Do not assume that merging contexts or pooling several agents' outputs gives the union of what each knows. Pooled agents surface far fewer facts than any one agent holding all of them. Treat any multi-context step as a place facts get lost. | G (note on G4/G9) | [E] | b10, b20, d09, K10, K11 |
| A2 | More agents, more rounds and persona style are not remedies for pooling failure. Consistent with G9 and G4. | G9 support | [E] | b21-b23, K11 |
| A3 | Shared memory must not treat copies as independent confirmation. Agreement among entries from one lineage counts once. | G4 extension, memory | [E] direction for the concept; the numbers are [S] | c06-c08, d06, K17 (single-source for numbers; the concept already stands in G4) |
| A4 | A directory is only as good as it is current. If a store of "who/what holds X" is kept, it carries a date and is refreshed, not assumed. | memory | [E] | a01, a13, K02 |

A3 is the only item that reads as new wording; the others restate existing guardrails with extra evidence. They need no new schema element. Put the evidence ids in the G4 and G9 rows on the next schema revision.

### Test first

| # | Item | Part | Status | Evidence |
|---|---|---|---|---|
| T1 | Exchange-then-decide for any subtask where isolated attempts or sub-agents hold different facts. | O (new disclose-then-decide), S3 | [S] | b26, d09, d13, K12 |
| T2 | Explicit who-holds-what directory (label plus location) vs flat retrieval for sub-agent routing. | memory, S | [S] | d01, d11, d12, K21, K22 |
| T3 | Missing-facts tracker ("facts still needed from other contexts"). | S | [S] | b28, K14 |
| T4 | Source reliability profile from track record (when several sources or peers exist). | O source weighting | [S] | c01-c05, d04, K16 |
| T5 | Lineage tags on stored claims; independent-source counting. | G, memory | [S] | c06-c08, d06, d07, K17 |
| T6 | Monitor/dedupe pass before pooling recall. | O verify | [S] | b06, K07 |
| T7 | Strip or randomise attribution tags in any aggregation prompt. | G5 extension | [S] | d14, K24 |
| T8 | Imposed vs self-chosen specialisation of sub-agents. | S/O role | [S] | a08, K01, K04 |
| T9 | Per-backbone probe before enabling dissent or collaboration. | G | [S] | b24, d11, K13 |
| T10 | Shared trajectory retrieval across runs. | memory | [S] | a25, a26, K15 |

Conflict to settle. T1 is a multi-agent protocol; G9 forbids debate at matched cost. Exchange-then-decide is not open debate (agents state facts and one doubt, then one decision pass), but it must still win at equal tokens against plain voting and against one call with all facts. Until then, it stays in "Test first".

## 8. Concrete tests on our bench

All arms get equal total tokens, setup cost counted (G7). Use items with a known answer so code scores them (G5).

1. **Hidden-profile pooling.** Items: 40 to 60 HiddenBench-style tasks where each of 3 to 5 contexts holds a fact subset (private-fact count controlled). Arms: (a) plain discussion, (b) exchange-then-decide, (c) one call with all facts (ceiling), (d) vote of independent attempts each holding a subset. Metric: task accuracy and share of required facts disclosed (code-counted). Expected: (b) well above (a); (c) the cap; (d) near (a). Published effect size to beat: 0.04 to 0.80 for GPT-4.1.
2. **Directory vs flat retrieval.** Items: Incognita-style tasks, 6 role-isolated sub-agents each holding some facts or tools, 18 or more tasks, 3 repeats. Arms: no map, disclosed capability map (label plus location, with dates), prose description of capabilities. Metric: success rate, questions to wrong holders per trial, tokens. Expected: map cuts wrong-holder questions by about half and lifts success by 0.1 or more; prose is no better than none.
3. **Missing-facts tracker ablation.** Items: iAgents-style schedule and reasoning tasks. Arms: with and without a code-kept "facts still missing" list. Metric: accuracy. Expected: large drop without (b28 saw 36.67 to 10.00 on easy scheduling).
4. **Source-reliability profile.** Items: 90 or more questions, 3 to 4 simulated peers with domain-uneven accuracy (non-adversarial). Arms: majority vote, best fixed peer, history-profile weighted vote. Metric: accuracy; tokens. Expected: +1 to 2 points over majority (d04 scale); larger only with adversarial peers.
5. **Lineage tags.** Items: a store with true evidence plus reworded copies of one false claim plus one independent true claim. Arms: plain store, deduplicated, lineage counting. Metric: false adoption rate. Expected: lineage counting lowers false adoption; also check that the independent-false-source case still gets through.
6. **Collaborative inhibition in LLM groups.** Items: recall tasks (long list or document facts), groups of 3. Arms: joint recall by discussion vs pooled union of solo recalls vs joint with a monitor pass. Metric: recall count vs pooled solo. Expected: joint below pooled; monitor pass closes the gap.
7. **Imposed vs self-chosen split.** Items: QA corpus spread over two copies. Arms: assigned split, self-chosen split, none (both read all). Metric: joint recall. Expected (weak prior): assigned worse than self-chosen only if the copies have pre-existing differing context; otherwise no difference.
8. **Attribution tags.** Items: aggregation of several outputs into a decider. Arms: tags kept, removed, shuffled. Metric: accuracy. Expected: removal or shuffling lifts accuracy (d14 scale 13 to 24 points, small models).

## 9. What does not transfer, and why

- Our agent is one model. A human TMS depends on separate brains with separate histories. Copies of one model share training and often share errors, so "differentiated expertise" does not exist unless we create it with different context.
- Couples research rests on relationship history, motivation and affection (a05, a06). No analogue.
- Collaborative inhibition comes from interfering retrieval order of individual humans (b08). LLM copies have no personal retrieval order; whether any analogue appears is untested.
- The Google effect is a claim about human effort and attention. A tool-using LLM has no memory to offload; the human results are also weak (section 5).
- The Lewis scale and TMS-performance correlations come from self-report surveys of human teams (b11, b14). They give no usable prior for agent team design.
- Imposed-role harm in Wegner 1991 depends on pre-existing natural roles. An agent has no natural role to violate.
- Most LLM results use authored benchmarks, small N per cell, and one lab (critique). Do not treat them as established for our setting.
- Most LLM "transactive memory" papers (AMA, LLMA-Mem, MATM) are not tests of the theory; they are memory architectures with the name (c09, c10).
- Human facilitator results (d13) bundle three interventions and use a facilitator that did not know the answer.
- Debate is excluded by G9; the hidden-profile results are about a different problem (private facts), not about arguing over a shared one.

## 10. Open questions

1. Does an explicit who-holds-what directory beat flat retrieval at equal tokens in agent teams? No direct test (Incognita names it as future work).
2. Does exchange-then-decide work on independent tasks and at what token cost vs plain debate? Partly closed by Consilience; cost not reported.
3. Is the Wegner 1991 crossover real? No replication; no LLM analogue.
4. Does the monitoring effect (d=0.14 vs 0.66) hold with more than 12 studies? Does a monitor agent cut LLM group recall loss?
5. Is there collaborative inhibition in LLM groups, and does shared history remove it?
6. Can we predict which backbones benefit from dissent before use?
7. How much does trust modelling help at equal tokens when peers are not adversarial?
8. Does lineage tagging help on real multi-agent stores, not synthetic pools?
9. Sparrow Studies 2-4: exact numbers and replication status unknown (paper paywalled).
10. Do Bachrach 2019 moderator effect sizes exist in usable form? Closed access.
11. Whether FANToM-style tracking has improved in newer models; the lines cover 2023 models only.
12. Whether the 2026 LLM results hold for the backbone we use.

## 11. Sources

[V] opened, [M] snippet, abstract or secondary only.

- Wegner (1987) Transactive memory: a contemporary analysis of the group mind [V] https://dtg.sites.fas.harvard.edu/DANWEGNER/pub/Wegner%20Transactive%20Memory.pdf
- Wegner, Erber and Raymond (1991) Transactive memory in close relationships [V] https://scholar.harvard.edu/files/dwegner/files/wegnererberraymond1991.pdf
- Wegner, Giuliano and Hertel (1985) Cognitive interdependence in close relationships [M] https://en.wikipedia.org/wiki/Transactive_memory
- Wegner (1995) A computer network model of human transactive memory [M] https://en.wikipedia.org/wiki/Transactive_memory
- Sparrow, Liu and Wegner (2011) Google effects on memory [M, abstract] https://pubmed.ncbi.nlm.nih.gov/21764755/
- Hesselmann (2020) No conclusive evidence that difficult general knowledge questions cause a "Google Stroop effect" [V] https://pmc.ncbi.nlm.nih.gov/articles/PMC7651475/
- Camerer et al. (2018) Nature Human Behaviour replication project, as reported in Hesselmann [V via d15] https://pmc.ncbi.nlm.nih.gov/articles/PMC7651475/
- Gong and Yang (2024) Google effects on memory: a meta-analytical review [V] https://pmc.ncbi.nlm.nih.gov/articles/PMC10830778/
- Schooler and Storm (2021) Saved information is remembered less well than deleted information [M, abstract] https://doi.org/10.1080/09658211.2021.1962356
- Google effect, Wikipedia (Studies 2-4 description) [M] https://en.wikipedia.org/wiki/Google_effect
- Hollingshead (2001) Cognitive interdependence and convergent expectations in transactive memory [M, abstract] https://pubmed.ncbi.nlm.nih.gov/11761309/
- Austin (2003) Transactive memory in organizational groups [M, abstract] https://pubmed.ncbi.nlm.nih.gov/14516250/
- Liang, Moreland and Argote (1995) Group versus individual training [M, scanned PDF unread] https://web.mit.edu/curhan/www/docs/Articles/15341_Readings/Group_Performance/Liang_et_al_Group_vs_Individ_(1995)_%20PersnltySocialPsychBulltn.pdf
- Moreland and Myaskovsky (2000); Lewis (2003); Ren and Argote (2011) [M, via Wikipedia summary] https://en.wikipedia.org/wiki/Transactive_memory
- Bachrach et al. (2019) TMS in context, meta-analysis [M, abstract] https://doi.org/10.1037/apl0000329
- Barnier, Harris, Morris and Savage (2018) Collaborative facilitation in older couples [V] https://pmc.ncbi.nlm.nih.gov/articles/PMC6288253/
- Luo et al. (2024) Meta-analysis of collaborative inhibition [V] https://www.mdpi.com/2076-328X/14/9/763/htm
- Marion and Thorley (2016) Meta-analytic review of collaborative inhibition [M, abstract] https://doi.org/10.1037/bul0000071
- Lu, Yuan and McLeod (2012) Twenty-five years of hidden profiles [M, abstract] https://doi.org/10.1177/1088868311417243
- Fiedler, Hofferbert and Woellert (2018) Metacognitive myopia in hidden-profile tasks [V] https://pmc.ncbi.nlm.nih.gov/articles/PMC5996453/
- Team curiosity, TMS and formalization (2026, Frontiers in Psychology) [V] https://pmc.ncbi.nlm.nih.gov/articles/PMC13154042/
- TMS and innovation performance in undergraduate teams (2026) [V] https://pmc.ncbi.nlm.nih.gov/articles/PMC13128395/
- Frequent internet use and episodic memory (2024, Scientific Reports) [V] https://pmc.ncbi.nlm.nih.gov/articles/PMC11496822/
- Is the mere presence of a smartphone a brain drain? (2022) [M, abstract] https://doi.org/10.31234/osf.io/tnyda
- De Pasquale and Valcher (2022) Modeling the cooperative process of learning a task [V] https://arxiv.org/abs/2204.08519
- Kim, He, Jain et al. (2026) Multi-Agent Transactive Memory [V] https://arxiv.org/abs/2606.19911
- Hu, Stegner and Mutlu (2023) Knowing who knows what: socially assistive robots [V, abstract] https://arxiv.org/abs/2305.05115
- Meske, Hermanns and Brachten (2026) The GenAI who knew too little [V] https://arxiv.org/abs/2610.28343
- Akgun and Toker (2026) When does GenAI use support critical thinking? [V] https://arxiv.org/abs/2610.38910
- Li, Naito and Shirado (2026) Systematic failures in collective reasoning under distributed information [V] https://arxiv.org/pdf/2505.11556
- Li, Naito and Shirado (2026) HiddenBench dissent and discussion [V] https://arxiv.org/html/2609.38324
- PACE: More agents, more samples, or more thinking? (2026) [V, first 100k characters] https://arxiv.org/html/2611.17610
- Liu et al. (2024) iAgents [V] https://arxiv.org/pdf/2406.14928
- Zhou et al. (2026) Epistemic Context Learning [V] https://arxiv.org/abs/2601.21742
- Li et al. (2026) Epistemic admission in shared agent memory (CPB) [V] https://arxiv.org/abs/2609.30813
- Wu et al. (2026) LLMA-Mem, Scaling teams or scaling time? [V] https://arxiv.org/html/2604.03295v1
- Huang et al. (2026) AMA: Adaptive memory via multi-agent collaboration [V] https://arxiv.org/html/2601.20352v4
- Kim et al. (2023) FANToM [V] https://arxiv.org/pdf/2310.15421
- GateMem (2026) [M, abstract] https://arxiv.org/abs/2606.18829
- Teamknitt (2026) [V] https://arxiv.org/html/2611.12545
- Doom Researching (2026) [V] https://arxiv.org/html/2607.02723
- Blackboard systems, Hearsay-II, Contract Net [M, from memory] https://en.wikipedia.org/wiki/Blackboard_system
- Hsu and Lu (2026) Incognita [V] https://arxiv.org/abs/2607.02975
- Feng, Yang and Poria (2026) Sigma-Mem [V] https://arxiv.org/abs/2607.27958
- Lin, Yuan, Wang and Ngai (2026) CAMA, Beyond memory majority [V] https://arxiv.org/abs/2608.19701
- Babu et al. (2026) Consilience [V] https://arxiv.org/abs/2608.20564
- Wang et al. (2026) Competence-aware orchestration [V] https://arxiv.org/abs/2610.13144
- Cordova et al. (2026) LLM facilitation of group decision-making [V] https://arxiv.org/abs/2611.19652
- Imel et al. (2026) Rare, relevant, and still wrong [M, abstract page] https://arxiv.org/abs/2610.37624

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 4 established claims: 2 confirmed as written, 2 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **F02.11-K03** (reworded: the sources support less). Numbers verified (214 teams/852 questionnaires, coordination 0.309 p=.004, specialization 0.230 p=.098, credibility 0.229 p=.074; Bachrach meta-analysis 76 studies, 6,869 units, stronger with higher power distance and collectivism) but 'coordination is the most consistent Lewis dimension' rests on one undergraduate-team study and Austin 2003 could not be opened. Corrected claim: Group TMS predicts team performance (meta-analysis of 76 studies, 6,869 units), more strongly in higher power-distance and in-group-collectivist cultures. In one study of 214 undergraduate teams, the coordination dimension was the only TMS dimension with a clearly significant path to innovation performance (beta .309, p=.004) while specialization (.230, p=.098) and credibility (.229, p=.074) were significant only at the 10% level.
- **F02.11-K06** (reworded: the sources support less). Numbers verified in Luo et al. 2024 (couples k=9 d=-0.19, friends k=8 d=0.18, strangers k=46 d=0.75; opposite-sex d=-0.11; older adults d=-0.09), but couples and friends CIs (-0.69 to 0.31, -0.20 to 0.55) include zero with small k, the categories overlap (couples coded heterosexual, older adults), and Barnier et al. found inhibition on the first word-list trial, so 'removes' is stronger than 'no significant inhibition'. Corrected claim: In a meta-analysis, collaborative inhibition was significant for strangers (d=0.75) and acquaintances (0.45) but not significantly different from zero for friends (d=0.18, k=8) or couples (d=-0.19, k=9), with wide CIs; older adults (d=-0.09, k=11) and opposite-sex pairs (d=-0.11, k=15) likewise showed no significant inhibition, though these groups overlap (e.g. couples are coded heterosexual).
- **F02.11-K05** (now single-source: only one opened source, code check).
- **F02.11-K10** (now single-source: only one opened source, code check).
