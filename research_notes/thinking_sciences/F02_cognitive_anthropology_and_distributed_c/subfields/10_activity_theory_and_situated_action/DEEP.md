# Activity theory and situated action: deep document

*Subfield F02.10. Sources: evidence_a-d.jsonl (105 lines), claims.jsonl (K01-K25), critique.md in this folder. Ids like a19, c07, d05 point to evidence lines. Ids like K10 point to claims. Corrections from critique.md are applied.*

## 1. What it is

Two linked traditions that ask the same question: what is a plan, and what does it do during action?

**Activity theory** (Vygotsky, Leontiev, Engestrom). Human action is mediated by tools and signs. Tools can be physical (a stick, a calculator) or symbolic (speech, a picture cue, a checklist). The unit of analysis is the whole activity system, not the lone thinker. Leontiev splits an activity into three levels: activity (driven by a motive), action (driven by a conscious goal), and operation (driven by conditions, automated). Engestrom adds a six-part system (subject, object, tools, rules, community, division of labour) and says change is driven by contradictions inside it (a01, a03, a11, b05).

**Situated action** (Suchman 1987; Agre and Chapman 1987; Greeno, Lave, Clancey). Plans are resources for action, not programs that cause it. Action is produced in the moment from the circumstances. A plan is consulted before and after, and during, but it does not run the show (a17, b02, c26).

**Why it matters for our agent.** An LLM agent writes plans all the time. Our schema has a plan step (S2), a decompose operator (O3) and a loop of attempts and checks. The field is a caution against treating a written plan as a program. It is also, by 2026, a measurable topic: several 2026 papers apply Suchman's idea directly to coding agents and measure plan abandonment, plan decay and plan following. Most numbers in this document come from that LLM side. The human side gives mostly theory and small qualitative studies (see section 5).

**Scope split with other subfields.** Extended cognition, transactive memory, group belief, and LLMs as cognitive subjects are covered in parallel documents. We only note links: scaffolding and tool use link to Extended cognition; Engestrom's multi-voiced systems link to Transactive memory; plan reminders link to Developmental and cultural attention.

## 2. History and theories in depth

### 2.1 Vygotsky: mediation, speech, and the zone of proximal development

- **Tools and signs mediate.** Before language, a child's tool use is like Kohler's apes. When speech and practical action converge, the action is reorganized and specifically human tool use appears (a10).
- **Speech is part of the action.** In Levina's experiments, children aged 4-5 tried to get candy out of reach using a stool and a stick. Speech grew with difficulty and became "planful". Blocking speech made children freeze. Example: a girl of 4.5 tried a stool, doubted, tried a second stool, then used the stick (a07). Plain reading: speech was a working tool, not a report afterward. No sample sizes or effect sizes are given.
- **Auxiliary signs change the choice.** Children of 5-6 given marked keys stop groping and choose through the sign. Vygotsky calls the gap between stimulus and response a "functional barrier" (a08).
- **Memory aids.** In Leontiev's 20-word experiment, normal children aged 10-12 recalled about twice as many words with pictures, and unrelated pictures worked as well as associated ones. Mildly impaired children gained little, and severely impaired children were harmed (a09). Boundary: the aid helps only if the user can build the link.
- **ZPD.** Two children both score at mental age 8 alone. With help, child 1 reaches 12 (gap 4 years) and child 2 reaches 9 (gap 1 year). So the same score alone hides different capacity with help (a06).
- **Scaffolding** (Wood, Bruner and Ross 1976) is the later name for graduated help. About 30 children aged 3-5; tutor functions: recruitment, reducing degrees of freedom, direction maintenance, marking critical features, frustration control, demonstration. This is from memory, not opened (a26).

### 2.2 Leontiev: activity, action, operation

- Activity is defined by its motive, action by a conscious goal, operation by the conditions of pursuit. Activity is not a sum of actions. It exists only as an action or a chain of actions (a01).
- Motive and goal can split. A hunter makes trapping gear. The goal is the gear, the motive is food. Division of labour causes the split (a02).
- Levels are fluid. An activity that loses its motive turns into an action. An action can gain its own motive and become an activity. An action can become an operation of another action. One action can serve several activities (a03).
- Operations come from automation. Gear shifting starts as a conscious action, becomes an operation inside "change speed", then can be given to a machine (a04). Operations can be learned anywhere. What matters is that the method exists when the goal is set (a05).
- Limit: no frequencies or measures of these shifts. Leontiev himself calls the text abstract (a01).

### 2.3 Engestrom: expansive learning

- Five principles: activity system as unit; many voices; historicity; contradictions drive change; expansive cycles (a11).
- Expansive learning is learning of something not yet defined, with no competent teacher. It builds on Bateson's Learning I (conditioning), II (context rules), III (questioning the context, arising from double binds) (a12). Expansion is a collective trip through the ZPD of the activity, from present everyday action to a form that resolves the embedded double bind (a16).
- Case: children's health care in Helsinki. A Boundary Crossing Laboratory, about 60 practitioners and managers, ten three-hour sessions ending mid-February 1998, discussing videotaped patient cases. Case Simon, age 3: 3 district hospital visits, 11 ear clinic visits, 14 personal physician visits, 1 children's hospital visit in 1997. Case Andrew, age 4: 4, 9 and 14 visits (a13).
- Plan story inside the case: the official plan concept ("critical pathways") dominated early, faded in sessions 2-3 once cases were shown, and was displaced by a "care agreement", a shared plan with a division of labour that is renegotiated after unplanned visits. The new term appeared in session 6 and was accepted by session 10. The old concept was still raised in session 10 (a14). This is a plan-as-resource result at the organisation level.
- Engestrom's reading of Suchman: situated-learning work assumes well-bounded units with a centre of coordination. In multi-organisation work "the center does not hold" (a15).
- Limit: single qualitative case. No control group. Descriptive meta-theory, not predictive (b05).

### 2.4 Suchman 1987 and the AI side

- Suchman: plans are resources, not programs. Her base is video of novices using a copier with an expert help system. The comparison of Trukese and European navigation is her second case. Not opened by us; no effect sizes exist (a17, b08, d21).
- Agre and Chapman's Pengi played the game Pengo by reacting to its situation with routines, without plan building. The PDF was a scan and could not be read (c26).
- Vera and Simon (1993): situated action is symbolic processing. Plans are strategies, not fixed scripts. They say Suchman herself retreated on the same page where she claimed plans matter only minimally during action. Their "stunt men say 99% of the work is in the planning" is an anecdote (b01, b02, b25).
- Greeno and Moore (1993): cognitive activity is mainly interaction between agents and physical or social systems; symbols are often parts of the situation (b03). Clancey (1993): neural coordination; action is adaptive re-coordination, not execution of stored plans (b04).
- Verdict: no experiment settled the dispute (K16, contested). Today's LLM data (section 6) lands in the middle. Plans matter, plan quality matters a lot, rigid following is not required, and adaptive revision wins on unpredictable tasks.

### 2.5 Implementation intentions: the nearest human experimental literature

If-then plans are the best-measured human version of "plan as resource" (b06, b26, d12, d13). Details are in section 3 and 5.

### 2.6 Later uses

- Hua et al. (2026) use Suchman as a design rule for knowledge-work benchmarks: input includes role, workflow state and documents (a18).
- TombWriter uses beats as resources, and expert writers varied beat granularity by local conditions (c29, snippet only).
- Activity theory applied to generative AI at work surfaces contradictions with tools built for formal education (c28, snippet only).

## 3. Core findings with exact numbers

Status key: E established (2+ independent sources), S single-source, C contested, T theory only (no data).

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Speech is a working tool in problem solving; blocking it freezes young children | Ages 4-5, stool and stick task; no N or effect size | Vygotsky 1978 / Levina (a07) | T |
| Memory aid doubles recall in normal children | About 2x words with pictures, ages 10-12, 20 words; harmful for severely impaired | Vygotsky 1978 / Leontiev (a09) | S, old, small |
| ZPD: help-assisted level differs from solo level | Child 1 gap 4 years, child 2 gap 1 year at same solo score 8 | Vygotsky 1978 (a06) | T (illustration) |
| Plans act as running resources: thought plus action beats action alone | ALFWorld PaLM-540B, 134 tasks: ReAct best 71%, Act best 45%, BUTLER 37%; worst ReAct 48% beats both bests; gain 33-90%, mean 62% over 6 trials | Yao 2023 (a19, c03) | E (K01) |
| Grounded acting cuts hallucination but adds loops | HotpotQA failures: CoT hallucination 56% vs ReAct 0%; ReAct reasoning error 47% vs CoT 16%; search-result error 23% | Yao 2023 (b11, c04) | E |
| Replan only on failure beats fixed plan-then-execute and ReAct | GPT-3.5 completion, ALFWorld: ReAct 43.3, Plan-and-Execute 43.3, Try Again 47.8, Reflexion 57.5, ADaPT 71.6; WebShop 32 / 17 / 35 / 44; TextCraft 19 / 27 / 32 / 52 | Prasad 2024 (c05) | E (K02) |
| ADaPT gain grows with difficulty and a weak executor gains most | TextCraft depth 2: 26.9 to 78.2; depth 3: 1.8 to 38.7; weak executor ALFWorld 3.3 to 41.7; mean depth 1.9 to 2.8 | Prasad 2024 (c06) | S |
| Replanning after each step helps a trained planner a little | WebArena-Lite 165 tasks, LLaMA-3.3-70B: static 53.94, plus replanning 57.58 (+3.64); executor alone 36.97 | Erdogan 2025 (c10) | S |
| Plan-first without observations can win on predictable tasks | 6 benchmarks, gpt-3.5-turbo: 64% fewer tokens, +4.4 points; HotpotQA ReAct 40.8 at 9795 tokens vs ReWOO 42.4 at 1986 tokens | Xu 2023 (c07) | S (K03) |
| ReWOO is less brittle on tool failure, but not immune | Tool failure: ReAct -40.8 points, ReWOO -29.2; tokens ReAct +851, ReWOO -110.8 | Xu 2023 (c08) | S |
| ReWOO fails when the world is unforeseeable | ALFWorld: 28 receptacles; planner must list every case | Xu 2023 (c09) | S |
| Static plan more consistent than per-step dynamic plan on web tasks | Qwen2.5-VL 72B: STC 85 static vs 55 dynamic (AR 2.5 vs 5.1); Gemini Flash STC 53 vs 39, AR 5.7 vs 9.5; GPT-4.1-mini AR 5.1 both | Zambrano 2026 (d02) | S |
| Plan format matters little; having a plan lets some hard tasks be solved | 158 hard WebArena tasks, 5 runs; best config AR 10.7 sequential / 8.9 checklist / 7.0 pseudocode / 9.5 narrative; 45 of 158 (28%) solved at least once | Zambrano 2026 (d01, c21) | S (K20) |
| Always-plan and never-plan both lose to intermediate planning frequency | Crafter and POGS, 100 seeds each; peak at intermediate frequency; "plan only when necessary" prompt failed | Paglieri 2026 (d07) | S (K19) |
| Trained 8B when-to-plan model beats zero-shot 70B | Reward 0.387 vs 0.379; 85% fewer tokens | Paglieri 2026 (d08) | S |
| Full-plan generation is poor in 2022-23 LLMs | GPT-4 Blocksworld 206/600 (34.3%); InstructGPT-3 41/600 (6.8%); cost-optimal 198/600; GPT-3-class about 3%; humans 39 of 50 (78%) valid, 35 of 39 (89.7%) optimal | Valmeekam 2022-23 (b15, c11) | E (K04) |
| Renamed-action domains collapse | Blocksworld zero-shot: Claude 3 Opus 59.3, Llama 3.1 405B 62.6, Claude 3.5 Sonnet 54.8, GPT-4 34.6; Mystery Blocksworld 0-5 of 600 | Valmeekam 2024 (b16) | E |
| Reasoning models: big gain, still half fail on obfuscation | o1-preview Blocksworld 587/600 (97.8%), Mystery 317/600 (52.8%), Randomized Mystery 224/600 (37.3%); o1-mini 340 / 115 / 3.5%; 20-40 step Hard 23.63% (110 items); R1: 99.1, 43.3, 25.8, Hard 53.6; unsolvable flagged only 27% | Valmeekam 2024, leaderboard (d09, d10) | E (K22) |
| Structured prompt raises o1 on obfuscated planning | o1 Mystery 74.3 to 83.3; Random 31.5 to 97.33; baselines differ from PlanBench | TMK 2026 (d11) | S (K23) |
| External verifier helps familiar domains, not obfuscated | VAL + back-prompt: Blocksworld 82% in 15 rounds, Logistics 70%, Mystery BW about 10% | Kambhampati 2024 (b17) | E (K05) |
| Feedback loop in robots | Inner Monologue pick-and-place 20% to 90%; 3-block stacking 20% to 100%; SayCan 101 instructions: plan 84%, execution 74% (mock kitchen) | Huang 2022; Ahn 2022 (a22, a23) | E |
| Self-correction without oracle hurts | GPT-4-Turbo GSM8K 91.5 to 88.0 (round 1), 90.0 (round 2); GPT-3.5 oracle 95.5 vs 75.9 standard; kept first answer 74.7% | Huang 2024 (b14) | E (K06) |
| Reflexion gains need an external success signal | ALFWorld 130 of 134 in 12 trials; ReAct stalls trials 6-7; +22% ALFWorld, +20% HotPotQA, HumanEval 91% | Shinn 2023 (a24, b13) | E |
| Plan-and-solve cuts missing steps only | GSM8K failing sample of 46 (GPT-3): calculation 7%, missing step 12%, misreading 27%; gain 2.9% GSM8K, about 2.5-5% elsewhere | Wang 2023 (a25, b12) | E (K13) |
| Real coding agents drop plan steps | 5,851 sessions, 355,942 tool calls; among the 2,646 sessions with both plan and action log: divergence mean 0.357 (SD 0.321), 27.7% of planned steps dropped; reports reference 9.4% of actions | Kraishan 2026 (c01) | S, 2026 preprint (K07) |
| More divergence goes with more repair | b = 0.771 (rho .548; b = 0.731 with length controls); repair positive in 38.7% of sessions; divergence did not predict later human correction (OR 1.00, CI 0.74-1.35) | c02 | S (K08) |
| End reports claim unsupported things | 20,641 claims; 35.3% unsupported (lower bound, adjudicator-dependent, descriptive only) | c02 | S |
| Plan+ReAct often loses declared structure | Only 22-45% preserve it (abstract-level figure); pattern-specific executors 0.48 to 0.92 ALFWorld, 0.36 to 0.44 SWE-bench Verified | Oota 2026 (c17) | S |
| Reordering early plan phases changes nothing; bad plan worse than none | Reordered 38.3% to 38% after controlling run noise; 21,120 trajectories, 4 LLMs | Liu 2026 (c14, c15) | S (K08, K09) |
| Reminder every 5 steps helps coding | One interval only; compliance on SWE-bench Pro about 13% lower than Verified | Liu 2026 (c16, d06) | S |
| Plan influence decays inside the model | Llama-3.1-70B ALFWorld: contrast falls 4.1x between first and second post-plan action (8B 5.6x); probe R2 0.847 vs 0.575 | Mehta and Datta 2026 (c18) | S |
| Pinning the plan under eviction does not help | ALFWorld 30 tasks x 5: full history 85/150 (56.7%), naive eviction 33/150 (22.0%), plan-protected 31/150 (20.7%), probe-gated 37/150 (24.7%, 6.1 reminders per run) | Mehta and Datta stress test (d05) | S, corrects K10 |
| Supplied plans redirect early choices but may not move final success | 3,200 decision windows on 160 tasks; priority switching 96.7-100 points; list reversal moved default choice 63.3-98.3 points; success change -19.4 to +8.3 points; Retail/Luna 80.0 none, 77.8 plan A, 75.6 plan B | Li 2026 Default Trap (d03, d04) | S (K21) |
| Plan quality drives human execution accuracy | N=248: 1.8% at quality 1-2, 59% at 3-4, 66.7% at 5; of 717 quality-5 tasks, 235 still had wrong actions | He 2025 (c20) | S (K09) |
| Plan preference does not predict plan help | 126 users, 300 questions, 4,388 plan executions, 5,584 preference comparisons | Balepur 2025 (d20) | S (K24) |
| If-then plans: moderate human effect, shrinks with bias correction, needs commitment | 642 tests: d = .36 (CI .33-.40); trim-and-fill .35; robust Bayesian d = .15 (CI .08-.22); high vs low motivation d = .79 (k=8); contingent .43 vs schedule .29; rehearsed .45 vs .33; written down .31 vs .44; physical activity strong intention .31, weak intention 0 | Sheeran, Listrom, Gollwitzer 2025 (d12, d13) | E (K18) |
| Verified skill libraries help; agent-written ones hurt | SkillsBench 87 tasks: 33.9 to 50.5 (+16.6); self-written -8.1 (Opus 4.7: 43.0 to 34.9), -11.3 (GPT-5.5: 46.8 to 35.5), -11.5 (Gemini 3.1 Pro: 36.0 to 24.5); 13 of 87 tasks worse; 1 skill +18.0, 2-3 +19.0, 4 skills +10.1; compact +19.0, comprehensive +0.7 | Li 2026 (d14, d15) | E (K12) |
| Realistic skill retrieval removes most of the gain | Claude: curated forced 55.4%, with distractors 43.5%, retrieval 40.1%, no-skill baseline about 38.4% region; Kimi 19.8 vs 21.8 baseline; only 49% of trajectories loaded all curated skills | Liu 2026 (d16) | S |
| Raw trajectories often beat distilled skills | 180 tasks, 6 environments; Raw-Trajectory mean RSR 48.2, ESR 37.6, ARSR 44.7, CompSR 25.7 | Lei 2026 (d17) | S |
| Teacher-verified skills lift weaker executors | +4.5 to +18.8 points at every reasoning effort | Chalef 2026 (d18) | S |
| Voyager skill library speeds open-ended tasks | 63 unique items in 160 iterations (3.3x); wooden 15.3x, stone 8.5x, iron 6.4x faster; iron tool 29 +/- 11 vs 21 +/- 7 iterations without library; only agent to reach diamond | Wang 2023 (c23) | S |
| Long-horizon agents rarely meet all constraints | TravelPlanner 1,000 queries: GPT-4-Turbo ReAct 0.6%, others 0%; two-stage hard-constraint pass 10.5% micro | Xie 2024 (b20, c12) | E |
| Multi-agent failures are spec and verification failures | 1,642 traces, 7 frameworks, 14 modes; failure 41-86.7%; spec disobedience 11.8%, step repetition 15.7%, unaware of termination 12.4%; +9.4% (CEO final say), +15.6% (verification step) | Cemri 2025 (b21, c13) | E (K14) |
| Wrong early assumptions harden | Average 39% drop single-turn to multi-turn, 200,000+ conversations; unreliability up about 112% | Laban 2025 (b22) | S (K11) |
| Open-world reliability is low | WebArena best GPT-4 14.41% vs human 78.24%; tau-bench gpt-4o 61% retail, 35% airline pass^1; pass^8 under 25% retail | Zhou 2024; Yao 2024 (b23, b24) | E (K15) |
| Hidden-PDDL agents act more than they inspect state | 5 domains, 4 models, 6 prompts, 3 architectures; best 78% offline, 40% online; unsolvable recognised under 10%; heavier prompting 5-22x tokens, no clear gain | Miro-Lopez-Feliu 2026 (c19) | S |
| Search over partial plans beats one committed chain | Game of 24: GPT-4 CoT 4% vs ToT 74% | Yao 2023 (b19) | S |
| Engestrom case: a shared, renegotiated plan displaced the official one | Ten sessions, about 60 people; "care agreement" named in session 6, accepted by session 10 | Engestrom 2001 (a14) | S, qualitative |

## 4. Mechanisms and models

These are written so an engineer can build each one. They are mechanisms the evidence supports or suggests. Status is given in section 7.

### 4.1 Plan as a revisable resource (state object, not a script)

- Keep a **plan object** in code: list of steps, each with a goal, a status (open, done, dropped, replaced), and a reason string when dropped or replaced.
- Prompt contract: "The plan is advice. Before each action, say in one line which plan step it serves, or why it departs." Log both the declared step and the action.
- Drop and replace are allowed. A step marked dropped needs a stated cause tied to an observation (G2 fits: revise from real output).
- Evidence: divergence goes with repair (c02); order of early phases barely matters (c15); strict following gave no success gain in an independent test (d03).

### 4.2 Interleaved loop (ReAct, K01)

Loop: thought (one or two sentences) then action then observation, until a stop rule. Code stores the trace. The thought tracks state and revises sub-goals (a19). Known failure: loops and repeated searches (ReAct reasoning errors 47% on HotpotQA, b11). Add a **loop detector** in code: same action and same observation twice in a row triggers S6 (impasse). Human editing of two sentences in the trace changed the outcome (a20), which shows thoughts carry state and can be repaired.

### 4.3 Replan on failure (ADaPT-style recursion, K02)

1. Executor tries the task as given.
2. If the executor reports failure (code-detected: error, no state change, failed check), call a planner to split the task into 2-4 sub-tasks with a combining rule (and/or).
3. Recurse on each failed sub-task up to depth d (they used depth 3; mean depth actually used 1.9 to 2.8).
4. A weak executor benefits most (c06), so the rule "decompose only as needed" saves tokens on easy items.

This maps to S5 -> S6 -> O3 in our schema: the failure signal comes from code, and decompose is already an operator.

### 4.4 Plan-first with no observations (ReWOO-style, K03)

Planner writes the full tool chain with variable placeholders. Workers fill them. Solver combines. Tokens fall because the context is not re-sent each step (HotpotQA 1,986 vs 9,795 tokens, c07). It needs a predictable world. Use it as the **predictable-task route** only.

### 4.5 Plan rigidity gate (idea from K03, K19, not yet tested)

Per task, choose among: no plan, short static plan, interleaved, replan-on-failure. Cheap signals available in code: does the task have a check; does an environment observation exist; did the last step fail; step count so far. A model asked "should I plan now?" does not decide well (d07). Use code-triggered rules, not model self-report.

### 4.6 Plan decay and re-injection (K10)

- Mechanism: the plan's influence on later actions drops 4.1x within one action (c18) and plans fade in long context.
- Candidate fixes: (a) re-insert the plan every N steps (N=5 helped in coding, c16, d06); (b) re-insert when a drift signal fires (probe-gated reminders gave +2.7 points, d05); (c) pin the plan alone (did not help, d05). The wider state, not the plan alone, is what matters: full history 56.7% vs plan-protected 20.7% (d05).
- Implementation: code keeps a **state card** (goal, constraints, plan with statuses, open subgoals, facts found). It is rebuilt and put at the end of the context at a fixed interval and at S6.

### 4.7 External signal and verifier (K05, K06)

Revision works only with a real signal: tool output, test, simulator, verifier. Without one, self-correction falls (b14). Back-prompting with a validator raised Blocksworld to 82% within 15 rounds (b17). In our schema this is G2 and G3. The plan critique at S2 must be a check that runs, not an opinion (d20: plan preference does not track plan help).

### 4.8 Adherence logging and a consistency check (K07)

Log declared step and executed action per turn. Metric: share of declared steps executed, share of actions mapped to a declared step, repair events. Report these as diagnostics. Do not turn them into a penalty yet: divergence went with repair (c02), and enforcing adherence is untested.

### 4.9 Skill and routine library (Leontiev operations, K12, K17)

An operation in Leontiev's sense is an automated step. In an agent it is a stored, verified routine (code or a short procedure). Build rules from the evidence:
- Admit a routine only after it passes a check on a held-out run (curated and verified helped, +16.6; self-written hurt, -8 to -11.5, d14, d15).
- Keep the library small and short (2-3 compact skills best; comprehensive skills +0.7, d14).
- Retrieve with a relevance gate. Distractors cut the gain (d16).
- Keep raw successful trajectories as an alternative store: they often beat distilled skills (d17).
- Version and expire routines. Rot over time is unmeasured (critique gap 10).

### 4.10 Contradiction log (Engestrom, untested)

A list in code of conflicts between parts of the work: spec vs found fact, plan step vs observation, two sub-answers that disagree. At S6, a non-empty log can trigger an operator (O8 reframe, O4 drop a constraint). No LLM test exists (d22).

### 4.11 Commit before plan (K18)

Human data: if-then plans work when the goal is already committed, and the plan is contingent (if cue then action) and rehearsed. Agent translation: restate the goal (S1), then write the plan as if-then triggers on observations. Untested for agents.

## 5. What holds up

### Replicated or multi-source (established)

- **Interleaving thought and action beats acting alone** (K01). Source: ReAct. Related designs reuse the idea (ADaPT, Reflexion, Plan-and-Act). The original is one paper, but the direction is supported by 3 follow-ups.
- **Replan-as-needed beats fixed plan and reactive acting** (K02). Three sources (ADaPT, Plan-and-Act, Inner Monologue). Caveat: ADaPT's 71.6 is GPT-3.5 completion; critique correction 4.
- **LLMs plan poorly up front** (K04, K22). Three sources for 2022-24 models. The gap narrows for reasoning models but 2025-26 frontier models were not found.
- **Feedback or a verifier lifts plan success on familiar domains** (K05). Three sources.
- **No gain from self-correction without oracle** (K06). Failed replication of earlier claims once oracle labels were removed (Huang 2024). Reflexion needs an external signal.
- **Skill libraries help only when curated** (K12). Five sources, 2026.
- **Verification steps help multi-agent systems** (K14).
- **Agents are unreliable across repeats** (K15).
- **If-then plans help humans moderately, and the old effect was inflated by bias** (K18). Meta-analysis of 642 tests: d .36, bias-robust d .15. Sheeran et al. is by the same group as the 2006 d about .65 (k=94) number; that old figure was recalled, not opened.

### Failed, contested or corrected

- **Pinning the plan under eviction did not help** (d05). Corrects the earlier reading of K10.
- **Plan adherence did not clearly raise success** (d03): -19.4 to +8.3 points, intervals including zero in Retail and Airline.
- **Self-written skills hurt** (d15), against the idea that agents should learn their own routines freely.
- **Vera and Simon vs Suchman** is a theory dispute without an experiment (K16).
- **Reflexion gains** only hold with an external signal (b13 vs b14).
- **ReWOO vs ReAct and ADaPT** conflict. Reconciled by predictability, but ReWOO's own ALFWorld note admits the limit (c09). Static vs dynamic on web tasks (d02) also favours static plans for consistency, and the dynamic agent looped or marked subtasks done too early.
- **Plan following vs plan quality.** Order does not matter (c15), but bad plan is worse than none (c15, c20). Plausible reading: content and completeness matter, order does not. One source each.
- **Kraishan 27.7% figure.** Applies only to the 2,646 sessions with both plan and action log, not all 5,851 (critique correction 1). The "0.870 emergent action" rate mostly reflects plan length (median 6 plan units vs 59 actions) (critique correction 3).
- **35.3% unsupported claims** is adjudicator-dependent and a lower bound (critique correction 2).

### Moderators

| Moderator | Direction | Evidence |
|---|---|---|
| Predictability of the environment | High: static or plan-first wins on tokens and accuracy; low: interleaving or replanning wins | c07, c09, b18, d02 |
| Executor strength | Weak executors gain most from decomposition | c06 |
| External signal available | Revision helps with it, hurts without | b14, b17, a23 |
| Familiar vs obfuscated domain | Verifier helps familiar; obfuscated stays low even for o1 (about 53% and 37%) | b17, d09 |
| Plan length | 20-40 step problems 23.6% for o1-preview | d09 |
| Goal commitment (humans) | d = .79 high vs low motivation; 0 for weak intention | d13 |
| Plan matches model default | Plan matters mainly when it differs from default behaviour | d04 |
| Library size and relevance | 2-3 compact skills best; distractors and big pools hurt | d14, d16 |
| Context management | Eviction cuts ALFWorld from 56.7% to 22.0% regardless of pinned plan | d05 |

### Interventions that worked and did not

| Worked | Did not work |
|---|---|
| Thought plus action interleaving (a19) | Self-correction without oracle (b14) |
| Replan on failure (b18) | Pinning the plan alone (d05) |
| External verifier and back-prompt (b17) | Prompting the model to decide when to plan (d07) |
| Verification step in multi-agent system (+15.6%, b21) | Heavier prompting (5-22x tokens, no gain, c19) |
| Plan reminder every 5 steps in coding (c16) | Self-written skills (d15) |
| Curated, short skills (d14) | Comprehensive skills (+0.7, d14) |
| Structured TMK prompt on o1 (d11) | Plan-preference as a quality signal (d20) |
| Training when-to-plan (d08) | Adherence enforcement (untested; see d03) |

### Weak spots in the evidence base

- Suchman, Vygotsky and Leontiev give theory and small studies, no effect sizes. Suchman's copier sample was not opened. Wood, Bruner and Ross were not opened. (critique)
- Many 2026 preprints are single-team and use few models (4 in Liu 2026). c17's 22-45% is abstract-level.
- Models tested in the planning literature are mostly 2022-24. Current frontier models are mostly missing.

## 6. Language models

### 6.1 How models behave

- **They plan poorly up front, well with feedback.** GPT-4 produced a valid Blocksworld plan 34.3% of the time (b15); a renamed-action version fell to 0-5 of 600 (b16). With a validator the figure rose to 82% on familiar domains but about 10% on obfuscated ones (b17). Humans: 78% valid (c11).
- **Reasoning models closed much of the gap.** o1-preview 97.8% plain, 52.8% Mystery, 37.3% Randomized Mystery, 23.6% on 20-40 step problems. R1 99.1 / 43.3 / 25.8. They also spend 40-111 s where a classical planner takes 0.265 s, and they flagged unsolvable instances only 27% of the time (d09, d10). A structured TMK prompt raised o1 Random from 31.5 to 97.3, so some failure is representation (d11).
- **They act more than they inspect.** In hidden-PDDL tests, unsolvable tasks were recognised in under 10% of episodes, best online 40% (c19).
- **They drop their own plan.** About 27.7% of stated plan steps are dropped in real coding sessions with a plan and log (c01). Only 22-45% of Plan+ReAct runs keep declared structure (c17). The plan fades inside the model within one action (c18).
- **Their reports overclaim.** 35.3% of 20,641 claims had no support in the action log, a lower bound (c02). This supports G10 (reasoning text is not evidence).
- **Early commitments harden.** 39% average drop in multi-turn tasks (b22).
- **A plan matters most when it differs from the default.** Removal of a plan that matches default behaviour changed success by -6.7 to +5.1 points (d04).

### 6.2 What changed performance, and by how much

| Change | Effect | Source |
|---|---|---|
| Add thoughts to acting (ReAct) | ALFWorld 45% to 71% best trial | a19 |
| Replan only on failure (ADaPT) | ALFWorld 43.3 to 71.6 (GPT-3.5) | c05 |
| Plan-first without observation | -64% tokens, +4.4 accuracy on knowledge tasks | c07 |
| Per-step replanning, trained planner | +3.64 on WebArena-Lite | c10 |
| Static vs dynamic plan | Consistency 85 vs 55 (Qwen 72B) | d02 |
| Plan reminder every 5 steps | Gain in SWE-bench Verified, magnitude not extracted | c16, d06 |
| Pin the plan | -1.3 points vs naive eviction | d05 |
| Keep full history | 22.0% to 56.7% | d05 |
| External verifier | 34% to 82% Blocksworld | b17 |
| Success detection feedback | 20% to 90% real robot | a23 |
| Self-correct without oracle | -3.5 points GPT-4-Turbo GSM8K | b14 |
| Verification step in multi-agent | +15.6% ProgramDev | c13 |
| Curated skills | +16.6 points | d14 |
| Self-written skills | -8.1 to -11.5 points | d15 |
| Intermediate planning frequency | Best reward across seeds | d07 |
| Train when to plan | 85% fewer tokens, equal reward vs 70B | d08 |
| Supplied plan vs none (tau-style) | -19.4 to +8.3 points | d03 |

### 6.3 Gaps in the LLM data

- No direct three-arm equal-token test of fixed plan vs replan-on-failure vs ReAct on a 2025-26 model (gap 1).
- No test of adherence enforcement (gap 2).
- No cheap signal for the plan rigidity gate (gap 4).
- Only one reminder interval tested (gap 5).
- o3 and later models not measured on obfuscated planning (gap 6).
- No test of Engestrom-style contradiction surfacing in multi-agent LLM systems (gap 9; search was incomplete due to rate limits).
- Skill rot over time unmeasured (gap 10).

## 7. What our agent should take

Schema parts: G = guardrail, S = state, O = operator, memory = stored state. Status: [E] established, [S] single-source, [C] contested.

### Add now (established)

1. **Plan is a revisable resource, not a program.** Part: S2 and S3 (plan step with statuses; drop or replace needs a cited observation). [E] for the direction that interleaving beats acting alone; the exact format is untested. Evidence: a19, c03, a20, c15; claim K01. This is consistent with G2.
2. **Replan only on a code-detected failure.** Part: S5 -> S6 -> O3 (decompose as needed). [E] K02. Evidence: b18, c05, c06, c10. Fits G1 (doubt only on a signal). Do not replan on a schedule.
3. **Do not trust an unverified full plan.** Part: G2/G3 and S4. A plan counts only after a check that runs. [E] K04, K05, K22. Evidence: b15, b16, b17, d09, d10.
4. **No self-revision without an external signal.** Part: G2 (already present). [E] K06. Evidence: b14, b13, a24. Reinforces existing text; add the numbers to the evidence column.
5. **Add a verification step before final output.** Part: S8. [E] K14. Evidence: b21, c13. Already in schema; confirms it.
6. **Report reliability by repeats (pass^k), not one run.** Part: G7 and bench protocol. [E] K15. Evidence: b24, b23.
7. **Any stored routine library needs a verification gate and a relevance gate.** Part: memory (S9 lesson store). [E] K12. Evidence: d14-d18, c23. Rules: admit only verified routines, keep few and short, do not let the agent write its own unverified skills, keep raw trajectories as an alternative.
8. **Plan-first only cuts missing-step errors.** Part: S2, limit. [E] K13. Evidence: a25, b12. Do not expect plan prompts to fix arithmetic or misreading.
9. **Do not use plan fluency or preference to judge a plan.** Part: G5/G8 ("code selects"). The evidence line is [S] (d20) but it matches G5 and G8 already; add as a note only.

### Test first (not established)

| Item | Part | Status | Evidence | Claim |
|---|---|---|---|---|
| Plan rigidity gate by task predictability | G / S0 | [S] | c07, c09, d02, d07 | K03, K19 |
| Re-inject state card every N steps or on drift | memory, S6 | [C] | c16, d05, d06, c18 | K10 |
| Plan-adherence check (log and report, or enforce) | G, S4 | [S] / [C] | c01, c02, c14, d03 | K07, K08, K21 |
| Plan format (sequential vs checklist vs if-then) | S2 | [S] | d01, d02, d13 | K20, K18 |
| Commit goal then write if-then triggers | S1/S2 | [S] for agents (human [E]) | d12, d13 | K18 |
| Structured domain summary before planning (TMK-style) | S2 | [S] | d11 | K23 |
| Wrong-early-assumption re-open operator | G, S6 | [S] | b22 | K11 |
| Contradiction log feeding S6 operator choice | S6 / O8 | none | a11, d22 | K25 |
| Compile verified routines (operations) | memory | [S] | c23, d17 | K17, K12 |
| Plan critique against execution outcomes, not self-rating | S2 | [S] | d20, c20 | K24, K09 |

## 8. Concrete tests on our bench

All arms use equal total tokens (count setup and extra calls, G7). Report pass^k with k >= 3 repeats and CIs. Use items from our existing ARC and BRAINTEASER sets where a check exists, and add multi-step tool or puzzle items where noted. Items marked "needs build" need a small new item set.

| # | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 | Multi-step puzzle items with a code check (sequence or grid transformations) | A: plain single pass; B: plan-first static (one plan, no revision); C: interleaved thought-act-observe; D: replan only on code-detected failure | Pass rate and pass^3 per 1M tokens; replan depth used | D >= C > B on open items; B competitive on predictable items. Expect gap smaller than 2023 numbers. Add if D beats C by at least 3 points at equal tokens, CI excluding zero. |
| T2 | Same items, tagged predictable (full info given, known rules) vs open (hidden state) | Static plan vs interleaved vs gate rule (code picks) | Pass rate by tag | Crossover exists (K03). Gate wins if it matches or beats the better fixed arm on each tag. |
| T3 | Long tasks (needs build: 15-30 step tool tasks) | No reminder; reminder every 5; reminder every 10; reminder on drift (code signal); plan-only pin | Success; tokens | Reminder helps only if it includes goal and open subgoals; pin alone no gain (d05). |
| T4 | Items with checks | Free plan vs adherence-logged (diagnostic only) vs adherence-enforced ("execute step k next") | Success; repair events; pass^k | Logging has no cost; enforcement expected no gain or loss (d03). Add enforcement only if +3 points. |
| T5 | Items needing 4+ steps | Plan formats: sequential, checklist, if-then with goal restatement | Success on hard subset with 5 repeats | Format effects small (few points). Add if-then only if +3 points and no token cost. |
| T6 | Blocksworld-like and obfuscated renamed versions (needs build or reuse PlanBench generator) | Own-plan with no validator vs validator feedback vs TMK-style domain summary then plan | Plan validity on familiar vs obfuscated | Validator gives big gain on familiar, small on obfuscated; summary lifts obfuscated (d11). |
| T7 | Multi-turn items with a wrong early assumption planted | No re-open vs re-open operator when a check fails | Recovery rate | Re-open improves recovery (b22). |
| T8 | Repeated-class items (same pattern 5+ times) | No library; verified-only library; self-written library; raw trajectories; vary size 1-3 vs 10 | Pass rate on later items | Verified small > raw > none > self-written (d14-d17). |
| T9 | Items with two sub-answers that can conflict (needs build) | No contradiction log; log feeding S6 operator choice | Resolution rate; tokens | Unknown; first test. |
| T10 | Any items where a plan is scored | Rank plans by self-rating vs by execution outcome | Rank correlation with success | Self-rating does not predict help (d20). |

## 9. What does not transfer, and why

- **Human development and ZPD.** Vygotsky's ZPD concerns children and a tutor who adapts help. Our agent does not learn between items, so ZPD has no direct use. The scaffold itself plays a tutor role, but there is no learner whose zone grows (a06, a26).
- **Engestrom's multi-organisation expansion.** The Helsinki case is ten sessions of about 60 people over months. Our agent is one model on one item. The contradiction idea may transfer; the collective cycle does not (a13-a16).
- **Leontiev's levels and motives.** Motive has no clear counterpart in an agent without needs. Automation of an action into an operation resembles caching a routine, but there is no frequency data (a01, a04, K17).
- **Suchman's copier study.** Humans in a social, embodied setting reading a machine's state. The core of her argument is that action depends on the physical and social situation. Our bench items are mostly closed text problems with a check, so "situation" is thin (a17).
- **Implementation-intention effects.** They act through memory and motivation of humans: remembering to act at a cue. An LLM does not forget its goal at a cue in the same way, and "commitment" has no agent version. Only the structure (contingent format) may carry (d13).
- **Embodied robotics.** SayCan and Inner Monologue depend on physical affordances and sensors (a22, a23). Only the principle of grounding in real feedback transfers.
- **Pengi and Brooks creatures.** Reactive routines in small worlds. Vera and Simon read them as symbolic anyway (b25). No performance comparison to LLM scaffolds.
- **Model-specific 2023 numbers.** ReAct 71%, ADaPT 71.6 and Blocksworld 34.3% are from PaLM-540B, GPT-3.5 and GPT-4 era models. Current models and executors differ.
- **Training-based results.** The 8B when-to-plan result needed SFT and PPO (d08). We do not train.
- **Benchmarks outside our items.** SWE-agent coding results (Liu 2026, Kraishan 2026) are about long, tool-heavy sessions. Our bench uses shorter closed items.

## 10. Open questions

1. At equal tokens, does replan-on-failure beat interleaved acting and plan-first on a strong current model, or has the 2023 gap closed (gap 1)?
2. Does enforcing adherence help or hurt (gap 2)? Divergence predicted repair, so enforcement may remove useful repair.
3. What is the minimum plan worth writing, and which content (completeness, not order) matters (gap 3)?
4. Is there a cheap code signal for a plan rigidity gate (gap 4)? Event triggers are untested.
5. What reminder interval and what content are best, and does a wider state card work where a pinned plan did not (gap 5)?
6. How do o3-class and later models do on obfuscated planning (gap 6)?
7. Do the 2026 plan-following results replicate beyond SWE and ALFWorld, and with more than 4 models (gap 7)?
8. What did Suchman's copier study actually measure, and how many users (gap 8)? Not accessible.
9. Does contradiction surfacing help multi-agent LLM systems (gap 9)?
10. Do routine libraries rot over time, and how fast (gap 10)? SkillBuffBench has no results yet (d19).
11. Does if-then planning with a goal restatement help an agent the way it helps committed humans?
12. Why does a plan that matches the default barely matter (d04)? Is a plan worth writing only when it should differ from default behaviour?
13. Can the theory dispute (Vera and Simon vs Suchman) be cast as a testable prediction about LLM agents, for example plan following under a changing environment?

## 11. Sources

[V] = opened and read this session or the earlier session (as marked opened:true in the evidence files). [M] = snippet or memory only.

- [V] Leontyev (1978/2009) Activity, Consciousness, and Personality. https://www.marxists.org/archive/leontev/works/activity-consciousness.pdf (a01-a05)
- [V] Vygotsky (1978) Mind in Society. https://uberty.org/wp-content/uploads/2016/01/Lev_S._Vygotsky_Mind_in_ (a06-a10)
- [V] Engestrom (2001) Expansive learning at work. https://www.tandfonline.com/doi/abs/10.1080/13639080020028747 (a11-a16)
- [M] Suchman (1987) Plans and Situated Actions. https://doi.org/10.1017/CBO9780511808418 (a17, b08, d21)
- [V] Hua et al. (2026) Designing Benchmarks for Knowledge Work. https://arxiv.org/abs/2605.23262 (a18)
- [V] Yao et al. (2023) ReAct. https://arxiv.org/abs/2210.03629 (a19, a20, b10, b11, c03, c04)
- [V] Valmeekam et al. (2023) PlanBench. https://arxiv.org/abs/2206.10498 (a21, b15)
- [V] Valmeekam et al. (2023) On the Planning Abilities of LLMs. https://arxiv.org/abs/2302.06706 (c11)
- [V] Valmeekam et al. (2024) LLMs Still Can't Plan; Can LRMs? https://arxiv.org/abs/2409.13373 (b16, d09)
- [V] PlanBench leaderboard. https://github.com/karthikv792/LLMs-Planning (d10)
- [V] Ahn et al. (2022) SayCan. https://arxiv.org/abs/2204.01691 (a22)
- [V] Huang et al. (2022) Inner Monologue. https://arxiv.org/abs/2207.05608 (a23)
- [V] Shinn et al. (2023) Reflexion. https://arxiv.org/abs/2303.11366 (a24, b13, c24)
- [V] Wang et al. (2023) Plan-and-Solve. https://arxiv.org/abs/2305.04091 (a25, b12)
- [M] Wood, Bruner and Ross (1976). https://doi.org/10.1111/j.1469-7610.1976.tb00381.x (a26)
- [M] Vera and Simon (1993) full journal page. https://doi.org/10.1207/s15516709cog1701_2 (a27, c27); [V] the copy read for b01, b02, b25: http://www.cs.ucf.edu/~lboloni/Teaching/EEL6938_2007/papers/Vera-Simon
- [V] Greeno and Moore (1993). https://pages.ucsd.edu/~scoulson/203/greeno.pdf (b03)
- [V] Clancey (1993). https://billclancey.name/CogSci93ResponseVeraSimonClancey.pdf (b04)
- [V] Wikipedia: Activity theory. https://en.wikipedia.org/wiki/Activity_theory (b05)
- [V] Wikipedia: Implementation intention (secondary). https://en.wikipedia.org/wiki/Implementation_intention (b06, b26); [M] Papies 2009 via same page (b27)
- [M] Gollwitzer and Sheeran (2006). https://doi.org/10.1016/S0065-2601(06)38002-1 (b07)
- [M] Engestrom (1987) Learning by expanding, via Wikipedia (b09)
- [V] Huang et al. (2024) LLMs cannot self-correct reasoning yet. https://arxiv.org/abs/2310.01798 (b14)
- [V] Kambhampati et al. (2024) LLM-Modulo. https://arxiv.org/abs/2402.01817 (b17, c25)
- [V] Prasad et al. (2024) ADaPT. https://arxiv.org/abs/2311.05772 (b18, c05, c06)
- [V] Yao et al. (2023) Tree of Thoughts. https://arxiv.org/abs/2305.10601 (b19)
- [V] Xie et al. (2024) TravelPlanner. https://arxiv.org/abs/2402.01622 (b20, c12)
- [V] Cemri et al. (2025) Why do multi-agent LLM systems fail? https://arxiv.org/abs/2503.13657 (b21, c13)
- [V] Laban et al. (2025) LLMs get lost in multi-turn conversation. https://arxiv.org/abs/2505.06120 (b22)
- [V] Zhou et al. (2024) WebArena. https://arxiv.org/abs/2307.13854 (b23)
- [V] Yao et al. (2024) tau-bench. https://arxiv.org/abs/2406.12045 (b24)
- [V] Plans They Abandon, Reports They Author (2026). https://arxiv.org/abs/2609.12205 (c01, c02)
- [V] Xu et al. (2023) ReWOO. https://arxiv.org/abs/2305.18323 (c07-c09)
- [V] Erdogan et al. (2025) Plan-and-Act. https://arxiv.org/abs/2503.09572 (c10)
- [V] Liu et al. (2026) From Plan to Action. https://arxiv.org/abs/2604.12147 (c14-c16, d06)
- [V] Oota et al. (2026) Do LLM Agents Execute the Plans They Declare? https://arxiv.org/abs/2609.38108 (c17)
- [V] Mehta and Datta (2026) Plans Fade Fast. https://arxiv.org/abs/2606.22953 (c18, d05)
- [V] Miro-Lopez-Feliu et al. (2026) Testing the Planning Claims of LLM-Based Agents. https://arxiv.org/abs/2610.22469 (c19)
- [V] He, Demartini and Gadiraju (2025) Plan-Then-Execute. https://arxiv.org/abs/2502.01390 (c20)
- [V] Zambrano et al. (2026) Does The Way You Plan Matter? https://arxiv.org/abs/2605.29927 (c21, d01, d02)
- [V] Jia et al. (2026) What Is Your Agent's GPA? https://arxiv.org/abs/2510.08847 (c22)
- [V] Wang et al. (2023) Voyager. https://arxiv.org/abs/2305.16291 (c23)
- [M] Agre and Chapman (1987) Pengi. https://cdn.aaai.org/AAAI/1987/AAAI87-048.pdf (c26; scanned)
- [M] Activity theory framework for workplace learning technologies and generative AI. https://doi.org/10.1108/IJILT-07-2024-0141 (c28)
- [M] TombWriter (2026). https://arxiv.org/abs/2605.19681 (c29)
- [V] Paglieri et al. (2026) Learning When to Plan. https://arxiv.org/abs/2509.03581 (d07, d08)
- [V] Li, Ning and Kong (2026) The Default Trap. https://arxiv.org/abs/2609.36829 (d03, d04)
- [V] Knowledge Model Prompting (TMK) (2026). https://arxiv.org/abs/2602.03900 (d11)
- [V] Sheeran, Listrom and Gollwitzer (2025) The when and how of planning. https://doi.org/10.1080/10463283.2024.2334563 (d12, d13)
- [V] Li et al. (2026) SkillsBench. https://arxiv.org/abs/2602.12670 (d14, d15)
- [V] Liu et al. (2026) How Well Do Agentic Skills Work in the Wild. https://arxiv.org/abs/2604.04323 (d16)
- [V] Lei et al. (2026) SkillEvolBench. https://arxiv.org/abs/2605.24117 (d17)
- [V] Chalef et al. (2026) Learning by Doing. https://arxiv.org/abs/2611.01386 (d18)
- [V] Dong et al. (2026) SkillBuffBench. https://arxiv.org/abs/2611.22017 (d19)
- [V] Balepur et al. (2025) A Good Plan is Hard to Find. https://arxiv.org/abs/2509.18632 (d20)
- [M] Search for contradiction-surfacing tests in multi-agent LLMs (no hits). https://export.arxiv.org/api/query (d22)

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 12 established claims: 7 confirmed as written, 5 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **F02.10-K02** (now single-source: the sources are not independent). b18, c05, c06 are all the same ADaPT paper (verified Table 1: ADaPT 71.6 vs ReAct 43.3, Plan-and-Execute 43.3 on ALFWorld with GPT-3.5); Plan-and-Act (c10) replans after every step and does not test replan-only-on-failure.
- **F02.10-K08** (now contested: a source does not say this). Reordering 38.3 to 38 verified (Liu), but the b=0.771 'repair' in Kraishan et al. is a report-similarity index (reports drift toward the abandoned plan), not agents repairing/changing course; the paper's evidence for divergence not equalling failure is that divergence did not predict later developer edits (OR 1.00).
- **F02.10-K14** (reworded: the sources support less). MAST (1642 traces; categories system design 41.8%, inter-agent misalignment 36.9%, task verification 21.3%; +15.6% is the maximum gain, from adding a verification step to ChatDev on ProgramDev) supports the multi-agent part, but TravelPlanner is a single-agent benchmark whose stated failure causes are staying on task, tool use and tracking constraints, so 'long-horizon failures are mostly spec/coordination/verification' is not supported. Corrected claim: In multi-agent LLM systems, failures cluster in system/specification design (41.8%), inter-agent misalignment (36.9%) and task verification (21.3%) of 1,642 traces; adding a high-level verification step to ChatDev raised ProgramDev task success by up to 15.6%. Separately, long-horizon single-agent planning (TravelPlanner) fails mainly on staying on task, tool use and tracking many constraints (GPT-4-Turbo ReAct 0.6% final pass).
- **F02.10-K18** (reworded: the sources support less). Paper exists (Crossref confirms title/authors); numbers d=.36, RoBMA d=.15, motivation d=.79 (k=8) and weak intentions about 0 were confirmed only via a secondary blog because the publisher page returned 403; the weak-intention d=0 is for physical-activity studies only and the d=.79 rests on 8 tests, so 'mainly when commitment is high' is stronger than the evidence. Corrected claim: An updated meta-analysis of if-then planning (642 tests; Sheeran, Listrom and Gollwitzer 2025) found d=.36 overall (bias-robust d=.15); the 8 tests that compared high versus low motivation gave d=.79, and in physical-activity studies people with weak intentions showed about zero effect, which suggests (but does not establish) that the benefit depends on goal commitment.
- **F02.10-K22** (reworded: the sources support less). All o1-preview numbers verified in the paper (587/600, 317/600, 224/600, 23.63% on 110 long problems), but the same leaderboard lists DeepSeek R1 at 53.6% on the long problems, so 'o1, R1 ... fail most long problems' is true only for o1-preview. Corrected claim: Reasoning models are far better than 2023 LLMs at planning but still fail many obfuscated and long problems: o1-preview 97.8% Blocksworld, 52.8% Mystery, 37.3% Randomized Mystery, and only 23.6% on 20-40 step problems; DeepSeek R1 scores 99.1%, 43.3%, 25.8% and 53.6% on the same four sets. 2025-26 models not measured here.
- **F02.10-K01** (now single-source: only one opened source, code check).
- **F02.10-K13** (now single-source: only one opened source, code check).
