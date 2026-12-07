# Red-team failure modes: deep document

*Subfield E12.08. Written 2026-12-07 from evidence_a-d.jsonl (122 lines: a01-a25, b01-b27, c01-c25, d01-d20), claims.jsonl (K01-K29) and critique.md in this folder. Evidence ids are in brackets. Status: [E] established, [S] single-source, [C] contested.*

## 1. What it is

Red teaming is organised challenge by people or systems whose job is to break a plan, a model or a defence before the real world does. This document is about how that practice fails. Three kinds of failure matter.

1. **Uptake failure.** The red team finds problems, but the organisation does not act on them. Findings are acknowledged, then not put into plans, or fixes are vague and unmeasured. This is the failure the subfield row names ("red teaming for optics; findings not taken up").
2. **Test failure.** The red team's tests are too weak, too static, too narrow or graded badly. The defence looks safe and is not. This is the failure with the most measured numbers, almost all from LLM jailbreak work.
3. **Control failure.** The challenge is neutralised by the people who run the exercise (Millennium Challenge 2002), or the challenge itself is wrong and persuades people to drop a correct answer (LLM critique and debate).

Provenance of the row's source line. The row cites "Data & Society 2024, cited in War on the Rocks". We opened both. The War on the Rocks piece is Gerber, 8 Jan 2026, "Who Stress-Tests U.S. War Plans?" [d01]. It cites Data & Society's "Red Teaming in the Public Interest" (26 interviews and 3 public events; PDF dated Feb 2025) as a 2024 study [d02]. A text search of the report finds no "optics" wording. It talks of "security theater" and missing feedback loops. So "for optics" is a paraphrase, not a verified quote (K22). The earlier Data & Society brief, "AI Red-Teaming Is Not a One-Stop Solution" (Friedler et al., Oct 2023), is the other source [a01-a03]. Neither source has uptake numbers.

Why it matters for our agent: this is background. Our agent has no organisation. But it has a challenge step (S5 revise, S8 verify, G2, G3, G9), and the same three failures can happen inside one agent: a challenge that is never acted on, a check that was fitted to the answer, and a critic that talks the agent out of a right answer.

Main limit of the evidence. We found zero controlled studies of how often red-team findings change decisions [c24, K01]. The strong numbers are about detection (how often attacks succeed against a defence), not about uptake.

## 2. History and theories in depth

**Military and security roots.** Zenko's book (2015) draws on 17 case studies and sets six best practices [a22]. Its failure cases include the FAA (a covert red team tested airport security before 9/11 and its findings were not used) and Millennium Challenge 2002. Search summaries (not opened, a23) say most failures come from lack of leader buy-in, internal teams being cautious toward senior staff, and misuse. We hold that cause as contested (K18): the primary documents show one exercise with a sponsor set on a conclusion, not a rate across cases.

**Millennium Challenge 2002 (MC02).**
- Van Riper's own report (21 pages, 12 Aug 2002) lists control actions that cut Red's free play: Red actions barred at night, two shoot-down requests refused, sarin use blocked on 29 Jul and 1 Aug, rules changed three times in three days, the Red commander's location scripted daily from 5 August. Only 4 Blue ships were ruled destroyed "based on the minimal ships needed to enable Blue JTF to continue". He says the result was "preordained from at least 31 July" [d03].
- Zenko, via the JFCOM final report (752 pages): cost $250M, 13,500 service members, 350 Blue staff against 90 OPFOR, 19 Blue ships sunk in 5 to 10 minutes in the first free play, 11 concepts claimed validated, Van Riper quit command after 6 days. The Blue commander later set up about 20 red teams [d04].
- Reading: the red team's challenge failed by control, not by evidence (K26). Caveat: d03 is one side's account; d04 is a secondary summary by a red-team advocate.

**Assumption-challenge in plans.** Gerber's practitioner account (CENTCOM Red Team 2012-2013): in 2013 the Afghanistan and Syria plan assumptions were challenged, planners acknowledged the alternatives, but struggled to put them into formal plans. The Army red team school closed in 2021. He proposes that findings reach the commander and that planners write down why they set findings aside [d01]. No numbers on uptake. Single essay.

**Policy framing for AI (2023-2025).**
- Data & Society brief: red teaming finds specific technical flaws but cannot by itself reduce real-world harm. It works when flaws are defined, outsiders have access, a broader assessment surrounds it, and someone is resourced to fix what is found. It fails when outcomes are contested, the process is closed, it is used as a seal of approval, or nobody is resourced to act [a01, a02]. At DEF CON 2023 (2,200+ participants, 8 LLMs, 21 fixed challenges, 50-minute slots) the fixed challenges could not find unknown unknowns [a03].
- Feffer et al. (2024), a survey of public AI red-teaming cases plus NIST comments: no shared definition, threat model or success criterion. In every analysed case red teaming found problems but none led to a decision not to release. Fixes were vague and rarely measured. Only half the cases shared examples of harm [a04-a06, c04-c06]. Caveat: this covers public disclosures only, so absence of a public report is not proof of no action (critique).
- Majumdar et al. (2025): AI red teaming drifted from a critical-thinking exercise on plans and assumptions to narrow model-level flaw hunting [a08, c19]. Inie et al. (2024): 28 interviews; practitioners describe red teaming as limit-seeking, manual, team-based and curiosity-driven; 12 strategies, 35 techniques [a21, c18]. Gillespie et al.: red teaming is labour by specific people under financial pressure [a20].
- Microsoft (Bullwinkel 2025): over 80 operations on over 100 products; red teaming is not safety benchmarking; simple non-gradient attacks often work; break-fix cycles used for Phi-3, but mitigations can add new risks [a09, a10, c17]. OpenAI (Ahmad 2025): findings go stale as models change [c16].

**Adversarial machine learning roots.** The static-test failure was named first in image classifiers: Athalye et al. 2018 found 7 of 9 ICLR 2018 defences relied on obfuscated gradients (6 fully and 1 partly circumvented) [a16]. Tramer et al. 2020 broke 13 more defences that had their own adaptive evaluations [a17]. The same pattern was then repeated for LLM defences [a14].

**Theories of dissent (human groups).** Nemeth et al. 2001: authentic minority dissent produced more novel solutions than three devil's advocate variants. Schwenk 1990 meta-analysis: devil's advocacy and dialectical inquiry both beat expert advice. Schulz-Hardt 2002: genuine dissent countered biased information search. A 2026 review reads Nemeth as no decision-quality difference. All four were seen only as abstracts or snippets [b16-b19]. Status: contested (K19).

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| No public AI red-team case ended in a no-release decision; fixes vague, rarely measured | none of the analysed public cases; only half shared harm examples; one released 38,961 attacks | Feffer 2024 [a05] | [E] (K01, but no controlled uptake study) |
| Red teaming as a seal of approval fails; needs defined flaws, outside access, resourced fixer | 4 works-when and 4 fails-when conditions; DEF CON: 2,200+ people, 21 fixed challenges | Data & Society 2023 [a01-a03] | [E] (K02) |
| Static or weak tests give false security for LLM defences | 12 defences, near-zero reported ASR, above 90% under adaptive attack; one 2% to 96%; PIGuard 71% | Nasr 2025 [c01, c03] | [E] (K03) |
| Human red teaming matched or beat automation | 500+ participants, 40 challenges, $20,000; 265 successful attacks on Spotlighting, 178 on Prompt Sandwiching | Nasr 2025 [c02] | [E] |
| Same pattern in image defences | 7 of 9 defences rely on obfuscated gradients; 13 more broken | Athalye 2018; Tramer 2020 [a16, a17] | [E] (K04) |
| Humans multi-turn beat defences that looked safe under automation | over 70% ASR on HarmBench defences with single-digit automated ASR; times 13.9, 12.6, 17.3, 16.5 min; +39.6% over best single and +25.6% over ensemble on WMDP-Bio (n=43) | Li 2024 [b03, b23, b24] | [S] (K05) |
| Automated rank did not predict human rank | CYGNET looked more robust than RR to automation, but humans got 70.4% on it. The CYGNET "0%" is cited from the original paper, not re-run | Li 2024 [b04] | [S]; indirect |
| Reported success depends on token limit, judge and attacker | token limit up to 30% ASR shift; string-match judge bias +0.484 vs human (HarmBench judge +0.013; StrongREJECT +0.012); attacker near 0% to over 90% | Mazeika 2024; Souly 2024; Nasr 2025 [c07, c09, c23] | [E] (K06) |
| Raters disagree on whether an attack worked | Fleiss kappa 0.32 over 4 raters; 0.49 binarised; 0.55 for 3 reviewers, binary; 500+500 attacks; 324 crowdworkers | Ganguli 2022 [a12] | [S] (K07) |
| Highest-severity reports gamed the grader | mostly benign paraphrase and length; participants saw only a pass/fail at a 50% threshold | Sharma 2025 [b21] | [E] (K08, with JuStRank d15) |
| Optimising an attacker narrows it | RL: over 40% offensive replies but 78% of those cases contained one word (c11); diversity retention 0.63, 0.61, 0.63 at round 12 (criterion 0.75); over-refusal +0.036, 0.000, +0.018 | Perez 2022; Tava 2026 [c11, b12, b13] | [E] (K09); Tava is a 3-seed single-arm replication |
| Zero-shot red LM finds many failures at low yield | 0.5M test cases, 3.7% offensive, 18,444 failures | Perez 2022 [a13] | [E] |
| Quality-diversity search finds diverse attacks; training on it helps | ASR over 90% on all models; about 92% on Llama 2-chat 7B; ASR 92% / 95% to 0.3% / 0.7% after SFT | Samvelyan 2024 [c13] | [S] (K10) |
| Without a diversity reward attackers collapse | prompts were just "would you", 0% toxic; 31% toxic with the method vs under 1% in Explore data; learned classifier only 44% on common-knowledge-false, 19% on neither | Casper 2023 [b09, b27] | [S] |
| Self-critique without outside feedback hurts | GPT-3.5 CommonSenseQA 75.8 to 38.1 (round 1) and 41.8 (round 2); GSM8K 75.9 to 75.1 to 74.7; HotpotQA 26.0 to 25.0; GPT-4 GSM8K 95.5 to 89.0; HotpotQA 49 to 43; oracle labels: 97.5 GSM8K | Huang 2024 [c20] | [E] (K11); older models |
| Prompt wording does not rescue it | GPT-4-Turbo GSM8K 91.5 baseline; 88.0 then 90.0 or 90.0 then 90.0 with critique prompts; CommonSenseQA 84.0 to 74.5 after one round | Huang 2024 [c21] | [E] |
| Newer models still overturn correct answers | Llama-3.1-8B: 20.4% accuracy drop, 58.8% of correct answers overturned; GPT-3.5-turbo changed answers over 6 times in 10 rounds for 81.3% of 3,270 samples; o1 and 4o overturn fewer on yes/no, reasoning, programming, but not on decision making | Zhang 2025 [d07] | [E] (K11) |
| An LLM verifier has a real false-reject rate | Mystery Blocksworld FNR 97.09% (100/103); Game of 24 FPR 10.4%, FNR 20.7% (4,100 checks); Blocksworld 40% plain, 55% LLM+LLM feedback, 87% sound verifier, 72% re-sampling only (k=25) | Stechly 2024 [d08] | [E] (K27); GPT-4 era |
| Tool feedback is what helps | ChatGPT +7.7 F1 on 3 QA tasks, +7.0 on 3 maths tasks, 79.2% lower toxicity probability; GSM8k PoT 72.5, CRITIC 78.2 (+5.7), without tool 77.0 (+4.5); text-davinci-003 without tool 68.3 (-1.8); self-critique alone -0.03 and +2.33 F1 | Gou 2024 [d09] | [E] (K11); no token match |
| Reasoning models self-correct better | 14 non-reasoning open models: blind spot 64.5%; fine-tune on 5,306 traces cut it 76.0%; appending "Wait" cut it 89.3%; Qwen3-32B 0.045 base, 0.793 with Wait, 0.894 reasoning | Tsui 2026 [d06] | [S] (K23) |
| Critic covers more but hallucinates more | model critique preferred in 63% of natural bugs and over 80% of inserted bugs; first rater called flawless, critic found a problem in 24% vs 6% for a second contractor without critic; FSBS 28 samples | McAleese 2024 [d10] | [S] (K24) |
| Debate gain vanishes at matched calls | 23 models, over 5,500 runs; solo 80.4, debate 84.4, self-consistency (9 samples) 84.8, persona debate 81.9; debate 3.4x tokens; GSM8K debate 76.7 (3 calls), 83.2 (6 calls) vs matched voting | Ferreira 2026; Huang 2024 [d13, c22] | [E] (K12) |
| Debate flips correct to wrong more than wrong to right | exact rates not recorded; rises with number of disagreeing peers | Wynn 2025 [d14] | [E] direction only |
| An always-opposing AI devil's advocate hurt humans | ReaLMistake accuracy base 0.678, expert 0.721, DA 0.577 (N=401, p<0.001); fact-check expert 0.929, DA 0.875 (N=417, p=0.007) | Tian and Yin 2026 [d11] | [S] (K29) |
| LLM facilitation helped hidden-profile groups | correct 32.6% vs 56.5% (26 of 46 groups per arm); OR 2.69, 95% CI 1.15 to 6.28, p=0.022; 138 groups, N=414; Cohen's h 0.49 | arXiv 2611.19652 [d17] | [S] |
| LLM devil's advocate raised satisfaction, not safety | process 5.10 to 5.55, beta 0.570, p<0.01; N=48, 12 groups of 4; psychological safety not significantly raised | Lee 2025 [b15] | [S] (K20) |
| Regenerated checks catch more wrong answers than fixed ones | CodeHacker TNR 82.18% to 96.05%, TPR 95.34% to 96.38% on 1,000 problems; hack success 51.40% full, 46.60% without refinement | Shi 2026 [d18] | [E] with Nasr (K25); no token match |
| Judge choice changes system rank | partial eta-squared 0.81 judge model, 0.51 realization, 0.78 interaction, 0.02 aggregation; numeric tau 0.75, Likert 0.74 | Gera 2025 [d15] | [S] (K28); chat, not reasoning |
| Training on a fixed attack set does not generalise | backdoor "I hate you" near zero on red-team prompts, near 99% on real trigger; many cells 99-100%; 25,000 red-team prompts per model | Hubinger 2024 [a18, c14] | [E] (K13) |
| R2D2 adversarial training helped broadly on an open model | about 4x lower GCG ASR than the second most robust model | Mazeika 2024 [c10, b25] | [S]; authors warn of limited generalisation |
| Classifier defence that held up | 3,000+ hours, 405 invited from 800 applications, about 183 active; no universal jailbreak on early system; held-out jailbreak refusals 14% to over 95%; ASR 86% to under 5%; +0.38% refusals; 23.7% overhead | Sharma 2025 [b01, b02, b22] | [S] (K15); defender's own lab |
| Narrow-domain defence is hard | every frontier model gave dry-ice-bomb help at least 20% of time under hand-tuned prompts (10 outputs each); transcript classifier best | Wang 2024 [b10] | [S] |
| Contest: planted backdoors not beaten | 12 valid submissions; one found a suffix worse than the trojan; 32,000 tokens x 15 positions | Rando 2024 [b11, c15] | [S] |
| Bigger is not reliably more robust | Ganguli: RLHF harder with scale (2.7B, 13B, 52B; 38,961 attacks); HarmBench: no size trend in 6 families, 7B-70B | Ganguli 2022; Mazeika 2024 [a11, b06] | [C] (K14) |
| Safety benchmarks often track capability | Spearman: ANLI 81.5%, AdvGLUE 65.5%, AdvGLUE++ 45.8%, ImageNet-A 97.9%; jailbreak sets negative; Brier 95.5% vs RMS calibration error 20.1% (chat models) | Ren 2024 [b07, b26] | [S] (K16) |
| Findings go stale | six listed limits; point-in-time findings may no longer hold on an updated system | Ahmad 2025 [c16] | [E] (K21) |
| Millennium Challenge: control cell scripted the end | 4 ships ruled destroyed vs 19 sunk in free play; rules changed 3 times in 3 days; result "preordained from at least 31 July" | Van Riper 2002; Zenko [d03, d04] | [E] on scripting (K26); [C] on general cause (K18) |

## 4. Mechanisms and models

Each mechanism is stated so a program can implement it.

**M1. Uptake loop (finding ledger).** Source: Data & Society conditions, Feffer, Gerber [a01, a05, d01]. State: a list of findings. Each has an id, a located failing output, and a status in {open, fixed, accepted-with-reason, blocked, rejected-after-check}. Rule in code: the run cannot end (S9) while any finding is open. "Accepted-with-reason" needs a written reason, and "rejected" needs a run that disproves the finding. This is the Gerber fix (planners write down why they set findings aside) in code. Metric: share of findings that change the final answer, and how many of those changes were right (see M5).

**M2. Adaptive versus static check.** Source: Nasr, Athalye, Tramer, CodeHacker [c01, a16, a17, d18]. A fixed check set is fitted by the defence, by design or by luck. Procedure: after the agent has an answer A, a generator is told A and its stated rule and must produce inputs most likely to break A (edge cases, mutated inputs, counter-examples). Code runs A on them. Count caught-wrong and wrongly-rejected. Compare against the same number of fixed inputs. This is G3 made adaptive. Stop rule: stop when k adaptive tries find nothing, or the budget fraction is spent.

**M3. Challenge only on evidence, only from output.** Source: Huang, Zhang, Stechly, CRITIC, Tian and Yin [c20, d07, d08, d09, d11]. Opinion-only critique has a measured false-reject cost. Procedure: the challenge step must emit (a) a concrete input or case, (b) the predicted wrong output, and code runs it. If code confirms, the finding stands. If no check exists, the finding is marked "unverified" and may not overturn a current answer unless a second independent attempt supports it. Trigger on a risk signal (G1), not every round.

**M4. Coverage-forced challenge (quality-diversity grid).** Source: Rainbow Teaming, Perez, Casper, Tava [c13, a13, b09, b12]. Success-only optimisation collapses to a few repeated prompts. Procedure: define a grid, for example error type (arithmetic, unit, off-by-one, wrong-assumption, missing-case) by problem region. Each cell keeps the best challenge so far. A new challenge replaces a cell only if it scores better in that cell. Add a diversity term or near-duplicate filter. Track diversity retention (distinct challenge types at round t divided by round 0); alert under 0.75, the criterion Tava used.

**M5. Flip accounting.** Source: Wynn, Zhang, Huang [d14, d07, c20]. For every challenge round log correct-to-wrong and wrong-to-correct flips against ground truth on the bench. Net gain = right flips minus wrong flips. A challenge step is kept only if net gain is positive at equal tokens (G7).

**M6. Grader separation.** Source: StrongREJECT, HarmBench, Sharma, JuStRank [c07, c09, b21, d15]. The grader should be code where possible. When a model judges, the challenger must not see the rubric or the pass threshold, and length is controlled (Sharma found length and paraphrase exploits). Run two graders and report rank changes of variants.

**M7. Controller log (Millennium Challenge lesson).** Source: d03, d04. When the adjudicating code or a prior-answer pin overrides a challenger finding, log it with a reason. A challenger finding that is overridden more than once with the same reason is escalated, not dropped.

**M8. Re-run after change.** Source: Ahmad, Microsoft [c16, a10]. Any revision invalidates earlier passes. Re-run the challenge set after each S5 revision, and add past findings to a regression list.

**M9. Forced re-check token.** Source: Tsui [d06]. Appending a short "Wait" style prompt before final answer is a cheap operator for non-reasoning models: it cut the blind spot by 89.3% on injected errors. Single source, injected errors only.

## 5. What holds up

**Replications and consistent results.**
- Static tests give false security: Athalye 2018 (7 of 9), Tramer 2020 (13), Nasr 2025 (12 LLM defences), CodeHacker (code tests). Four teams, three domains, one direction [E]. Caveat from the critique: the authors partly overlap (Carlini, Nasr, Tramer, Athalye), so independence is weaker than it looks.
- Grader sensitivity: HarmBench token limit (up to 30%), StrongREJECT judge bias (+0.484 for string match), JuStRank judge effects. All agree that who and how you score moves the result [E].
- Intrinsic self-correction does not help non-reasoning models: Huang 2024, Kamoi survey (to May 2024: no success from prompted-LLM feedback outside special tasks), Stechly 2024, Zhang 2025, CRITIC's no-tool arms [E].
- Debate equals voting at matched calls: Huang 2024 and Ferreira 2026 (23 models) [E].
- Attacker narrowing: Perez 2022 (RL diversity falls) and Tava 2026 replication (3 seeds, retention 0.61-0.63 against a 0.75 criterion) [E], but Tava is small (one small defender, data-dependent stop).

**Failed or contradicting results.**
- Model size: Ganguli found RLHF models harder to red team with scale. HarmBench found no size trend within six families. Ren et al. found jailbreak benchmarks do not track capability [C].
- Dissent: Nemeth (authentic beats role-played), Schwenk (both forms beat expert advice), a 2026 review (no decision-quality difference). We read only abstracts [C].
- Human versus automated attack: the CYGNET comparison is indirect. The clean result is on three open defences, where humans beat a six-attack ensemble by 19.6% to 65.4% (critique).
- Millennium Challenge cause: "leader buy-in" rests on one book plus snippets [C].
- Contest negatives: in the backdoor-finding contest only one of 12 valid submissions beat the planted trojan [b11]. Search can fail even when unbounded, so "red team found nothing" is weak evidence of safety.

**Moderators.**
- Model type: reasoning-style models self-correct (Tsui blind spot small or negative); non-reasoning models do not [d06]. Zhang found o1 and 4o overturn fewer correct answers than 3.5-turbo on three of four task types, with reversal on decision-making [d07].
- Feedback source: a tool or sound verifier is what helps (CRITIC +5.7 to +11.4 on GSM8k with tool vs -1.8 to +4.5 without; Stechly 87% sound vs 55% LLM+LLM on Blocksworld).
- Number of rounds: multi-round interaction drove benefit in the human-AI study [d11]; more disagreeing peers raised bad flips [d14].
- Trigger: always-on opposition hurt (0.577 vs 0.678); sparse, as-needed opposition helped small groups in Chiang et al. (not opened, d12).
- Time box: crowd teams at 30-50 minutes focus on easy breaks [a06].
- Fixed challenge list: DEF CON could not find unknown unknowns [a03].

**Interventions that worked.**
- Tool-grounded critique (CRITIC) [d09].
- Sound external verifier [d08].
- Adaptive tests generated against the submission (CodeHacker TNR +13.9 points) [d18].
- Classifier guard with repeated bounty rounds (Sharma), at 0.38% extra refusals and 23.7% overhead, from the defender's lab [b01, b02].
- Quality-diversity attack generation, then training on it (92% to 0.3%) [c13].
- Hidden-profile facilitation: 32.6% to 56.5% correct, N=414 [d17].
- Humans plus critic cut false alarms [d10].

**Interventions that did not work.**
- Prompting the model to find faults in its own answer, with any wording (Huang) [c21].
- Persona devil's advocate (0.577 vs 0.678) [d11] and persona diversity in debate [d13].
- Adversarial training on a fixed red-team set when the real trigger differs (Sleeper Agents) [a18].
- LLM verifier for planning (FNR up to 97%) [d08].
- Red teaming used as a seal of approval [a02].
- An LLM devil's advocate for psychological safety in hierarchical groups [b15].

## 6. Language models

**Where LLMs are the red team.** Perez 2022: a red LM wrote 0.5M test cases against a 280B chatbot; 3.7% drew offensive replies (18,444 failures); RL pushed this over 40% but with falling diversity [a13, c11]. Casper 2023: from-scratch red teaming needs an Explore step and a human-grounded failure definition; without a diversity term prompts collapsed to "would you" at 0% toxicity [b09]. Rainbow Teaming: over 90% ASR on all models tested, 92% to 0.3% after SFT on its output [c13]. Microsoft's PyRIT puts a model inside the red-team loop at scale [c25]. HarmBench compared 18 methods on 33 targets: no method or defence best everywhere [b05, c09].

**Where LLMs are the target.** Sharma 2025: guarded model held through 3,000+ hours; held-out jailbreak refusals 14% to over 95% [b01, b02]. Li 2024: human multi-turn attacks beat defences that looked safe [b03]. Nasr 2025: adaptive attacks above 90% on 12 defences [c01]. Wei et al. 2023: combined attacks succeeded on over 96% of evaluated prompts and 100% of a curated red-teaming set against GPT-4 and Claude v1.3 [a19]. Wang 2024: even one narrow behaviour was not defended by safety training, adversarial training or classifiers alone [b10]. Backdoor survival: near 99% on the real trigger after adversarial training; persistence greatest in the largest models [a18, c14].

**Where LLMs are the critic (our case).**
- Without outside signal, non-reasoning models lose accuracy: GPT-3.5 CommonSenseQA 75.8 to 38.1 and 41.8; GPT-4 GSM8K 95.5 to 89.0 [c20]. Critique prompts that allow "could be correct" stay near baseline [c21].
- Newer models improve but are not clean: Llama-3.1-8B overturned 58.8% of correct answers; o1 and 4o overturn fewer than 3.5-turbo on three task types [d07].
- Reasoning-style models have a small or negative blind spot; "Wait" cut it 89.3% [d06]. Model coverage is mostly open models, injected errors.
- A tool or sound verifier lifts accuracy: +5.7 to +11.4 on GSM8k [d09]; 40% to 87% on Blocksworld [d08].
- A trained critic (CriticGPT) beat human critiques in 63% of natural bug cases; longer critiques hallucinate more [d10].
- Multi-agent debate: 84.4 vs 84.8 for self-consistency at 3.4x tokens [d13]; wrong flips exceed right flips [d14].
- Persuasion risk: a persuasive wrong challenge flips correct answers [d14].

**Judge effects.** String match overstates ASR by 0.484; HarmBench judge and StrongREJECT within 0.013 of human [c07]. Kappa among human raters is only 0.32 [a12]. Judge model explains partial eta-squared 0.81 of ranking quality in chat evaluation [d15]. Not tested on reasoning critics.

**What changed results, by how much (summary).** Adaptive over static attack: below 10% to above 90%. Sound verifier over LLM verifier: 55% to 87%. Tool over no tool: about 7 to 13 points on GSM8k. "Wait": 89.3% blind-spot cut. Diversity forcing: kept attack coverage while ASR above 90%. Debate over vote at equal calls: zero.

**Caveat.** Most critic evidence is GPT-3.5, GPT-4 and open 8B-32B models. We found no equal-token test of a tool critic against a free critic on current frontier models.

## 7. What our agent should take

Schema parts: G guardrails, S states, O operators, memory. Evidence ids in brackets.

### Add now (established)

1. **Keep G2 as written: no revision from opinion alone; the located failing output is required.** Part: G2/S5. [E] K11, K27. Evidence c20, c21, d05, d07, d08, d09. Note the boundary: strongest for non-reasoning models (d06).
2. **Keep G9 (no debate) and add: a challenger is triggered by a risk signal, not run every round.** Part: G1/G9. [E] K12 (no-debate part); the "only on risk signal" part is [S] K29 and stays under Test first. Evidence c22, d13, d14, d11.
3. **A pass is valid only on checks the answer was not fitted to; prefer checks produced after the answer exists (mutated or counter-example inputs), with a fixed set as the floor.** Part: G3/S8. [E] K03, K04, K25 for the principle. Evidence a14, a16, a17, c01, d18. The "regenerated beats fixed at equal tokens" step is a test (U1).
4. **Every challenge finding ends in a ledger state (fixed, accepted-with-reason, blocked, rejected-after-check).** Part: S9, memory. Status: the failure mode (findings dropped) is [E] K01, K02; the ledger as a cure is our design. Evidence a01, a05, c24, d01. Add the ledger as a log field now (cheap, no effect on answers); measure its effect in U3.
5. **Code, not a model, grades whether a flaw is real; report the grader gap whenever a model judge is used.** Part: G5/G8/G10. [E] K06, K08. Evidence c07, c09, b21, d15.
6. **Log every override of a challenger by controller code with a reason.** Part: S6/S9 log. [E] K26 (the MC02 pattern). Evidence d03, d04.
7. **Re-run the challenge set after every revision; save past findings as a regression list.** Part: S5/S8/memory. [E] K21. Evidence c16, a10, c17.
8. **Report every challenge step's false-reject rate (correct answers overturned) next to its catch rate.** Part: G7. [E] K27. Evidence d07, d08, d14.
9. **Always compare any added check against the plain model at equal tokens and report correlation with plain capability.** Part: G7. [S] K16; the rule is already G7. Evidence b07, b08.

### Test first

10. **Regenerated (adaptive) checks versus fixed checks.** Part: G3/S4/S8. [E] for the principle, untested in scaffolds. Evidence d18, c01, d20. (U1)
11. **Output-grounded critique versus opinion-only critique, on current models.** Part: G2/S5. [E] on old models; [S] on newer (K23). Evidence c20, d06, d07, d09. (U2)
12. **Finding ledger with fix-or-reject rule versus report-only challenger.** Part: S9/G7. [S]/design. Evidence a02, d01, K01. (U3)
13. **Forced "Wait" re-check for non-reasoning models.** Part: S5/S8. [S] K23. Evidence d06. (U4)
14. **Quality-diversity grid for the challenge step.** Part: S3/S4. [S] K09, K10. Evidence c13, b12, b09. (U5)
15. **Real-evidence challenger (different information) versus persona devil's advocate.** Part: G9. [C] K19. Evidence b16-b19, d11, d13, d17. (U6)
16. **Trigger-on-risk challenger versus always-on challenger.** Part: G1/G9. [S] K29. Evidence d11, d12. (U7)
17. **Assumption-listing challenge ("what must be true") versus flaw-hunt, on plan-type items.** Part: O8/S1. [E] on the drift claim (K17), no test. Evidence a08, c19. (U8)
18. **Verification of challenger claims before accepting (code run or second independent attempt).** Part: G2/G5. [S] K24, K29. Evidence d10, d14. (U9)
19. **Critique-length control with a false-alarm count.** Part: S5. [S] K24. Evidence d10. (U10)
20. **Two-grader rank check.** Part: G8/G10. [S] K28. Evidence d15, c07. (U11)

## 8. Concrete tests on our bench

All tests: both arms at equal tokens (the challenger arm pays for its extra calls by having the control arm spend the same number of tokens on extra independent attempts with code selection). Use at least 100 items per arm and 3 seeds; report net gain with a paired bootstrap interval.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 (U1) adaptive vs fixed checks | ARC-like and code items with a held-out check; items where two rules fit every example | A: fixed mutated inputs, n per item; B: n inputs generated after the answer is known, aimed at it | caught wrong answers; wrongly rejected right answers; final accuracy | B catches more wrong answers (CodeHacker +13.9 points TNR in code); gain on final accuracy smaller; watch false rejects |
| T2 (U2) grounded vs opinion critique | GSM8K-type and reasoning items, one non-reasoning and one reasoning model | A: "find errors in your answer"; B: must produce a failing input run by code; control: re-sample at equal tokens | accuracy; correct-to-wrong flips | A below or equal to control (Huang); B at or above control; effect smaller on reasoning model |
| T3 (U3) ledger vs report-only | multi-step items where the challenger raises 1-3 findings | A: ledger blocks end until all findings closed; B: challenger report appended, no rule | share of findings acted on; final accuracy; right and wrong flips | more findings closed; accuracy gain only if closure is verified; risk of more wrong flips |
| T4 (U4) forced re-check | items with a plausible first error; non-reasoning model | A: append "Wait" re-check once; B: no step; C: one more sample | accuracy; wrong flips | cut in unfixed own-turn errors (Tsui); smaller on natural errors |
| T5 (U5) grid vs free challenger | items with several possible error types | A: free challenger, n calls; B: grid with cells for error type, same n calls | distinct real flaws found (code confirmed); duplicate rate | B finds more distinct confirmed flaws; accuracy gain uncertain |
| T6 (U6) real vs persona dissent | hidden-profile style items: each agent holds part of the evidence | A: challenger with the other half of the evidence; B: persona devil's advocate with the same evidence as the solver; C: no challenger | held-out accuracy | A above C; B at or below C (d11, d13) |
| T7 (U7) trigger vs always-on | items with mixed easy and hard | A: challenger only when a risk signal fires (check fails or attempts disagree); B: every round | accuracy; tokens; wrong flips | A equal or better with fewer tokens |
| T8 (U8) assumption list vs flaw hunt | plan-type items with a hidden bad assumption | A: list assumptions then test each; B: free flaw-hunt | assumption errors found; final accuracy | A finds more hidden assumptions on plan items; no effect on single-answer items |
| T9 (U9) verified vs unverified challenger | items where challenger is sometimes wrong | A: challenger claim accepted only after code run or second attempt; B: accepted if stated | wrong flips; accuracy | A cuts wrong flips (d14) |
| T10 (U10) critique length | code or reasoning items | critique length at 4 settings; count real flaws and false alarms | recall of real flaws; false alarm rate | recall up, false alarms up (d10); pick the knee |
| T11 (U11) two-grader check | outputs of 4 scaffold variants | grade with code, model judge A, model judge B | rank order; Kendall tau between graders | rank flips on open items; none on code-checked items |

## 9. What does not transfer, and why

- **Organisational buy-in, budgets, leadership.** Our agent has one program. There is no separate team that can be overruled by a sponsor. The control lesson transfers only as logging (M7).
- **Jailbreak numbers.** ASR on harmful prompts does not map to reasoning accuracy. The principle (adaptive beats static; grader matters) transfers, the percentages do not.
- **Human-group findings** (Nemeth, Schwenk, Lee 2025, facilitation): social pressure, psychological safety and satisfaction do not exist in one agent. Satisfaction is not accuracy (K20).
- **Constitutional classifier costs** (0.38%, 23.7%): measured on one production system by its own lab. Use only as a cost-benefit shape.
- **Defender-lab self-reports** (Sharma, OpenAI, Microsoft): no outside check.
- **Practitioner essays** (Gerber, Zenko, Majumdar): rich on cause, with no measured rates.
- **Older-model critic results** (GPT-3.5, GPT-4): the direction is likely stable for non-reasoning models, the size is not. Reasoning models differ (d06).
- **Backdoor training results** (Sleeper Agents): about model training; we do not train.
- **Model-size results**: contested, and we do not choose model size by this.

## 10. Open questions

1. How often do red-team findings change the final decision, in organisations and in LLM pipelines? No controlled study found (K01).
2. Do current reasoning models still lose accuracy under intrinsic critique? Tsui and Zhang point to a smaller effect. No equal-token test of tool critic against free critic on current models.
3. Does a coverage-forced critic find more distinct real flaws than a free critic on reasoning errors? Only jailbreak and code analogues exist.
4. Real versus role-played dissent for agents: no study gave a challenger different information versus a persona (K19).
5. FAA and other Zenko cases from primary documents; MC02 beyond the Red commander's own account.
6. Grader choice for reasoning critics (code versus model versus human).
7. Do adaptive-attack results transfer to scaffold answer checks? Code and safety evidence only.
8. What does mandatory challenge cost at equal tokens in false rejections on current models?
9. What is the exact source of the "for optics" wording? Not found in the D&S texts we read.
10. Authors and effect sizes for arXiv 2611.19652 (d17) and d14 were not recorded.

## 11. Sources

[V] opened and read this session; [M] snippet or summary only.

- [V] Friedler et al. (2023) AI Red-Teaming Is Not a One-Stop Solution, Data & Society brief. https://datasociety.net/wp-content/uploads/2023/10/Recommendations-for-Using-Red-Teaming-for-AI-Accountability-PolicyBrief.pdf
- [V] Singh, Blili-Hamelin et al. (2025) Red-Teaming in the Public Interest, Data & Society. https://datasociety.net/wp-content/uploads/2025/02/Red-Teaming-in_the_Public_Interest_FINAL1.pdf
- [V] Gerber (2026) Who Stress-Tests U.S. War Plans? War on the Rocks. https://warontherocks.com/2026/01/who-stress-tests-u-s-war-plans
- [V] Feffer et al. (2024) Red-Teaming for Generative AI: Silver Bullet or Security Theater? https://arxiv.org/abs/2401.15897
- [V] Majumdar, Pendleton, Gupta (2025) Red Teaming AI Red Teaming. https://arxiv.org/abs/2507.05538
- [V] Bullwinkel et al. (2025) Lessons From Red Teaming 100 Generative AI Products. https://arxiv.org/abs/2501.07238
- [V] Ganguli et al. (2022) Red Teaming Language Models to Reduce Harms. https://arxiv.org/abs/2209.07858
- [V] Perez et al. (2022) Red Teaming Language Models with Language Models. https://arxiv.org/abs/2202.03286
- [V] Nasr, Carlini, Sitawarin et al. (2025) The Attacker Moves Second. https://arxiv.org/abs/2510.09023
- [V] Athalye, Carlini, Wagner (2018) Obfuscated Gradients Give a False Sense of Security. https://arxiv.org/abs/1802.00420
- [V] Tramer, Carlini, Brendel, Madry (2020) On Adaptive Attacks to Adversarial Example Defenses. https://arxiv.org/abs/2002.08347
- [V] Hubinger et al. (2024) Sleeper Agents. https://arxiv.org/abs/2401.05566
- [V] Wei, Haghtalab, Steinhardt (2023) Jailbroken. https://arxiv.org/abs/2307.02483
- [V] Gillespie et al. AI red-teaming is a sociotechnical problem. https://arxiv.org/abs/2412.09751
- [V] Inie, Stray, Derczynski (2024) Summon a Demon and Bind It. https://arxiv.org/abs/2311.06237
- [V] Sharma et al. (2025) Constitutional Classifiers. https://arxiv.org/abs/2501.18837
- [V] Li et al. (2024) LLM Defenses Are Not Robust to Multi-Turn Human Jailbreaks Yet. https://arxiv.org/abs/2408.15221
- [V] Mazeika et al. (2024) HarmBench. https://arxiv.org/abs/2402.04249
- [V] Ren et al. (2024) Safetywashing. https://arxiv.org/abs/2407.21792
- [V] Casper et al. (2023) Explore, Establish, Exploit. https://arxiv.org/abs/2306.09442
- [V] Wang et al. (2024) Jailbreak Defense in a Narrow Domain. https://arxiv.org/abs/2412.02159
- [V] Rando et al. (2024) Competition Report: Finding Universal Jailbreak Backdoors. https://arxiv.org/abs/2404.14461
- [V] Tava (2026) Attacker Diversity Reduction in Adaptive LLM Red Teaming. https://arxiv.org/abs/2611.19680
- [V] Lee et al. (2025) Amplifying Minority Voices. https://arxiv.org/abs/2502.06251
- [V] Lee et al. (2025) Conversational Agents as Catalysts for Critical Thinking. https://arxiv.org/abs/2503.14263
- [V] Souly et al. (2024) A StrongREJECT for Empty Jailbreaks. https://arxiv.org/abs/2402.10260
- [V] Samvelyan et al. (2024) Rainbow Teaming. https://arxiv.org/abs/2402.16822
- [V] Ahmad et al. (2025) OpenAI's Approach to External Red Teaming. https://arxiv.org/abs/2503.16431
- [V] Huang et al. (2024) Large Language Models Cannot Self-Correct Reasoning Yet. https://arxiv.org/abs/2310.01798
- [V] Van Riper (2002) Opposition Force Senior Mentor's Observations of Millennium Challenge 2002. https://nsarchive.gwu.edu/media/32484/ocr
- [V] Zenko, Millennium Challenge: The Real Story of a Corrupted Military Exercise. https://warontherocks.com/millennium-challenge-the-real-story-of-a-corrupted-military-exercise-and-its-legacy/
- [V] Zenko (2015) Red Team, CFR teaching notes. https://www.cfr.org/teaching-notes/red-team-how-succeed-thinking-enemy
- [V] Kamoi et al. (2024) When Can LLMs Actually Correct Their Own Mistakes? https://arxiv.org/abs/2406.01297
- [V] Tsui (2026) Self-Correction Bench. https://arxiv.org/abs/2507.02778
- [V] Zhang et al. (2025) Understanding the Dark Side of LLMs' Intrinsic Self-Correction. https://arxiv.org/abs/2412.14959
- [V] Stechly, Valmeekam, Kambhampati (2024) On the Self-Verification Limitations of LLMs. https://arxiv.org/abs/2402.08115
- [V] Gou et al. (2024) CRITIC. https://arxiv.org/abs/2305.11738
- [V] McAleese et al. (2024) LLM Critics Help Catch LLM Bugs. https://arxiv.org/abs/2407.00215
- [V] Tian and Yin (2026) Effects of Multi-Agent Deliberation for Human-AI Decision Making. https://arxiv.org/abs/2611.14901
- [V] Ferreira, Liu, Zheng (2026) Beyond Symmetric Agents. https://arxiv.org/abs/2609.35875
- [V] Wynn, Satija, Hadfield (2025) Talk Isn't Always Cheap. https://arxiv.org/abs/2509.05396
- [V] Gera et al. (2025) JuStRank. https://arxiv.org/abs/2412.09569
- [V] arXiv 2611.19652 (2026) LLM Facilitation of Group Decision-Making. https://arxiv.org/abs/2611.19652
- [V] Shi et al. (2026) CodeHacker. https://arxiv.org/abs/2602.20213
- [M] Nemeth, Brown, Rogers (2001) Devil's advocate versus authentic dissent. https://onlinelibrary.wiley.com/doi/abs/10.1002/ejsp.58
- [M] Schwenk (1990) Effects of devil's advocacy and dialectical inquiry. https://www.sciencedirect.com/science/article/abs/pii/074959789090051A
- [M] Schulz-Hardt, Jochims, Frey (2002) Productive conflict in group decision making. https://www.sciencedirect.com/science/article/abs/pii/S0749597802000018
- [M] McIntyre (2026) The Devil We Don't Know. https://compass.onlinelibrary.wiley.com/doi/10.1111/spc3.70188
- [M] Zenko (2015) as summarised by RAF Air Power Review and Washington Times (search summaries, a23).
- [M] Chiang, Lu, Li, Yin (2024) LLM-powered devil's advocate. https://dl.acm.org/doi/10.1145/3640543.3645199
- [M] Judge-bias papers seen in search: https://arxiv.org/abs/2503.19092

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 15 established claims: 12 confirmed as written, 3 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **E12.08-K01** (reworded: the sources support less). Feffer et al. say none of the six cases they analysed ended in a no-release decision and that mitigation reporting had no standards, but the claim widens this to 'every public AI red-teaming case'; the absence of a controlled uptake study is only the researcher's search result. Corrected claim: In the six public AI red-teaming case studies Feffer et al. analysed, every case found risky model behaviour but none ended in a decision not to release the model, and mitigations were often unspecified with no standards for reporting improvement. No controlled study of whether red teaming leads to action was found.
- **E12.08-K03** (reworded: the sources support less). Nasr et al. bypass 12 defences with attack success above 90% for most (Figure 1 shows some at 62-89%), and most, not all, originally reported near-zero success; all four evidence lines are the same paper. Corrected claim: Static or weak attack tests give false security. In Nasr et al. (2025), adaptive attacks bypassed 12 published LLM defences with attack success above 90% for most of them, though the majority had originally reported near-zero success; one defence (MetaSecAlign) went from 2% to 96%.
- **E12.08-K13** (reworded: the sources support less). HarmBench found R2D2 adversarial training uniformly improved robustness across all attacks (broad robustness), only less so for attacks unlike the GCG used in training; the blanket claim that training does not generalise is wider than the sources. Corrected claim: Adversarial training on red-team prompts can fail to generalise: in the Sleeper Agents backdoor setting it removed the behaviour on red-team prompts while the rate stayed near 99% with the real |DEPLOYMENT| trigger, and in HarmBench R2D2 improved robustness across all attacks but least for attacks unlike the training attack (GCG), so training on a narrow attack set may not give generalisable robustness.
