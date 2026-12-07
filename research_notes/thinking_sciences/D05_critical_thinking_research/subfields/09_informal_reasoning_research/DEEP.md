# Informal reasoning research: deep document

*Subfield D05.09. Background field for our single-agent thinking schema. Evidence ids (a01 to d17) and claim ids (K01 to K26, written D05.09-Kxx in claims.jsonl) point to the files in this folder. Written 2026-12-07.*

## 1. What it is

Informal reasoning is thinking about everyday questions that have no single proof. Examples: "What causes unemployment?", "Should tuition rise?", "Is this news comment a good argument?" Premises are uncertain. Evidence is mixed. Both sides have a case.

Researchers study it in four task families.

1. **Argument generation** (Perkins 1985; Toplak and Stanovich 2003). A person gives reasons for and against a position. Researchers count supporting reasons (myside) and opposing reasons (otherside).
2. **Causal theory plus evidence** (Kuhn 1991, "Skills of Argument"). A person states a theory of a social problem (recidivism, school failure, unemployment). Then they give evidence, an alternative theory, a counterargument and a rebuttal. Coders score whether the "evidence" is real evidence or only a plausible story.
3. **Argument evaluation** (Stanovich and West 1997, 2007, 2008). A person rates arguments. Experts judged the arguments equal in quality, so any gap is bias. The Argument Evaluation Test (AET) separates quality from prior opinion by regression.
4. **Fallacy and persuasion judgments** (Hahn and Oaksford 2007). A person or model judges whether a weak argument form is convincing or flawed.

Two names anchor the field.

- **Deanna Kuhn** asks how argument skill is built and taught. Her view: people offer a plausible scenario instead of evidence, and the skill grows through practice with opponents, not with age.
- **Keith Stanovich** asks who shows bias and whether intelligence helps. His finding: myside bias is mostly independent of intelligence.

A third voice is **Mercier and Sperber (2011)**. Their argumentative theory says reasoning evolved to persuade and to check others, not to find truth alone. It rivals the dual-process account.

For our agent this field is **background only**. There is no direct task match. It matters for three things. (1) The agent must judge arguments and pushback without leaning to one side. (2) The agent must not cave to bad arguments. (3) A producer judging its own text is lenient. Almost no LLM paper tests Kuhn's protocol itself (K20). The LLM literature tests fallacy detection, belief bias, sycophancy and persuasion instead.

## 2. History and theories in depth

**1985 to 1991: the one-sidedness finding.** Perkins (1985) and Perkins, Farady and Bushey (1991) had people list arguments on social issues. Intelligence predicted how many arguments people produced. It predicted little about how many went against their own side (a01, b07). Kuhn (1991) used a causal-theory interview. Participants did poorly. Many gave a plausible story instead of evidence. Kuhn reported little gain from adolescence to old age (a17). Her point: the weakness is a missing skill, not a missing ability.

**1997 to 2008: Stanovich and West.** They built the AET (23 propositions: gun control, taxes, university governance, crime). They split bias into types. Biases that correlate with ability are those where the task signals that the intuitive response must be overridden (belief bias with "assume the premises are true", denominator neglect). Natural myside bias does not correlate with ability (a08, b03). The proposed moderator is the explicit decoupling instruction (a05, b05). It was argued from comparing paradigms. It has not been manipulated inside one task (K03, contested).

**2003: Toplak and Stanovich.** Myside bias on three issues, N = 112. Ability did not predict bias. Year of university did (a10, a11). Cross-issue consistency was near zero (a12). Bias is topic-bound, not a stable trait.

**2011: the argumentative theory** (Mercier and Sperber). Predictions: myside bias when producing arguments, strictness when judging others', large gains in groups that disagree. Evidence: Wason selection about 10% alone and about 80% in groups (Moshman and Geil 1998, cited second-hand; a13, b10). The authors also read Kuhn's and Perkins's "flaws" as partly task artifacts, since nobody challenged the participant (a14). Commentators (Wolfe, Kuhn) replied that one-sidedness is real. In college samples about 35% identified main claims and reasons, 37% failed to reject unsupported arguments, 48% included other-side information, and 65% wrote essays with no supporting reason (a15, quoted in a commentary, primary studies not read). Wolfe and Britt (2008) found myside bias in essays whichever side was assigned. The authors' reply: participants were handed the arguments, so this reflects a belief about what essays should do (a16).

**2007: Bayesian rescue of fallacies.** Hahn and Oaksford argue that ad ignorantiam, circular arguments and slippery slopes are not always fallacious. Strength varies in a graded way with probabilities, and people's ratings track the Bayesian factors (a27, d12). Only the abstract was opened.

**2011 and later: teaching.** Kuhn and Crowell (2011): three years of electronic dialogues raised the share of two-sided essays from 35% to 79% (a19, b17). Abrami et al. (2015): g+ = 0.30 across 341 effects, best when dialogue, authentic problems and mentoring combine (0.57, k = 19) (b13 to b16).

**2016: selective laziness.** Trouche et al. used a choice-blindness swap: people judged an argument they thought came from someone else. It was their own. 56% and 58% rejected it in two experiments (b08, d11).

**2022 to 2026: LLMs enter.** Five lines of work: belief bias and content effects (Lampinen 2024; Itzhak 2024; Poddar 2025), fallacy detection (Jin 2022; Pan 2024; MAFALDA), sycophancy and fallacy pressure (Sharma 2023; Laban 2024; Payandeh 2023; SYCON 2025; Yang 2026), identity and persona effects (Dash 2025/2026), and persuasion and argument-quality judging (Salvi 2024; Mirzakhmedova 2024; Rescala 2024). No line replicates Kuhn's 1991 coding on models.

**Competing explanations of one-sided reasoning.**

| Account | Says | For | Against |
|---|---|---|---|
| Default-interventionist (Evans, Stanovich) | Intuition gives a stance; reflection rarely overrides it | Trouche: intuitive answers kept 141 times, changed 23 (b09) | Ability does not help with myside, unless decoupling is simply not cued |
| Argumentative theory (Mercier, Sperber) | Production is built to persuade; evaluation of others is strict | 56% and 58% self-rejection; groups 10% to 80% | Group Wason figure contested; commentators propose shared-goal problem solving |
| Task artifact | Nobody challenges the participant, so counterarguments are not needed | People find counterarguments to others' claims fast (a14) | Wolfe: weak skills persist in essays (a15) |
| Belief about essays | Writers think good essays are one-sided | Tutorials reduced myside bias (a16) | Not a controlled test |

## 3. Core findings with exact numbers

Status: **established** = 3 or more independent sources or a meta-analysis. Statuses follow claims.jsonl.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Myside bias in between-subjects policy items, independent of ability | N = 458. "Ban the sale": Explorer 3.61 vs German car 4.34, d = 0.593. "Allow on streets": 3.82 vs 2.86, d = 0.805. Ability x condition F = 0.28 and 0.10 (ns) | Stanovich and West 2008 (a06, b01) | established (K01) |
| Same, as percentages | German car in US: 78.4% ban sale, 73.7% not allow. Ford Explorer in Germany: 51.4% and 39.2% | Stanovich, West, Toplak 2013 (a04) | established |
| Myside never smaller in higher-ability group | 0 of 15 policy positions | Stanovich et al. 2013 (a03, b04) | established |
| Argument generation myside excess | N = 112; 1713 arguments coded; agreement 91%. Myside vs otherside: tuition 3.31 vs 2.18; organs 2.57 vs 2.13; gasoline 2.70 vs 2.15 | Toplak and Stanovich 2003 (a10) | single-source |
| Ability not related to bias; university year is | Ability r = -.05 with bias index; ability R2 change .000; year R2 change .057, beta = -.259. Bias index by year 3.44, 2.50, 1.13, 1.33 (from a garbled table) | Toplak and Stanovich 2003 (a11) | single-source |
| Little cross-issue consistency | Bias r = .03, .10, -.11 across issues; fluency r = .58 to .63 | Toplak and Stanovich 2003 (a12) | single-source (K04) |
| Argument-quality sensitivity rises with ability | Quality beta mean .296 (SD .215); above 0 in 90.9%; r = .353 with SAT; N = 458 | Stanovich and West 2008 (a07, b02) | single-source (K02) |
| Ability helps only where decoupling is cued | Belief bias on modus ponens r = .19; denominator neglect r = .169 (N = 819); selection-task logic r = .292 | Stanovich and West 2008 (a08, b03) | contested moderator (K03) |
| Self-rejection of own arguments | Exp 1 N = 237: 56% rejected own argument; 66% when invalid vs 41% when valid (OR 2.7). Exp 2 N = 174: 58%. Intuitive answers kept 141, changed 23 | Trouche et al. 2016 (b08, b09, d11) | established by percentages (K05); Exp 1 N not re-verified |
| Group argument on Wason | about 10% alone, about 80% in groups; IQ correlates .33 with Wason success | Mercier and Sperber 2011 citing Moshman and Geil 1998 (a13, b10) | single-source, second-hand (K06) |
| Dialogic training, grades 6 to 8 | N = 48 vs 23. Two-sided essay share 35%, 67%, 79%, 79% vs comparison 35%, 38%, 19%, 29%. Time x condition F(3,67) = 6.11. Untrained topic (euthanasia) dual-perspective mean 1.17 vs 0.36 | Kuhn and Crowell 2011 (a19, b17, b18) | single-source (K07) |
| Critical-thinking teaching, overall | g+ = 0.30 (CI .25 to .34), 341 effects; quasi 0.29 (k = 243); true experiments 0.32 (k = 98) | Abrami et al. 2015 (b13) | meta-analysis; not re-opened in cross-check |
| Dialogue, authentic problems, mentoring | authentic 0.25 (k = 22); dialogue 0.23 (k = 43); both 0.32 (k = 45); all three plus mentoring 0.57 (k = 19) | Abrami 2015 (b14) | single meta-analysis (K08) |
| Skills vs dispositions | content-specific skills 0.57 (k = 97); achievement 0.33; dispositions 0.23 (k = 25) | Abrami 2015 (b15) | single |
| LLM belief bias | 12 of 14 models positive, mean +10.81 pp (p = .028, d = 0.66); top under 2 pp; weak up to +46.9 pp; bias vs accuracy r = -0.565; 160 syllogisms | Poddar et al. 2025 (c04) | established with Lampinen (K09) |
| LLM content effects | Believable-valid and unbelievable-invalid more accurate (all z > 2.25); humans accepted invalid believable syllogisms about 90% (Evans 1983) | Lampinen et al. 2024 (a22, b22, c01) | established |
| Reasoning models near-immune on formal belief conflict | Qwen3-32B 99%; GPT-5-mini up to 99.7%; GPT-4o about 80% (Japanese, belief-inconsistent valid items only) | Nguyen et al. 2026 (c05) | single-source on this item |
| Instruction tuning raises belief bias | Base DaVinci 0.00; instruction-tuned from about 0.19 up to 0.55 to 0.65 | Itzhak et al. 2024 (c03) | single-source (K10) |
| CRT in LLMs | Humans about 38 to 41%; davinci-003 5%; ChatGPT-3.5 59%; ChatGPT-4 96% | Hagendorff et al. 2023 (b28) | single-source; contamination likely |
| Fallacy persuasion of LLM debaters | First analysis: GPT-3.5 17% vs 10%; GPT-4 56% vs 37% (cumulative over repeats). Second analysis: 37% vs 29% and 67% vs 37%. Headline: 41% (3.5) and 69% (4) more often convinced. 1,800 debates | Payandeh et al. 2023 (b24, c06) | established (K11); two counting methods, name which one |
| Fallacy attacks make models drop correct answers | Llama-3.1 LFR@3: 8B 59.75%, 70B 70.38%, 405B 77.17%; GPT-4 appeal to authority 39.2%; CoT system prompt +7 to 13% on most fallacies, -1.87% on appeal to authority | Shen et al. 2026 LoFa (c12) | single-source |
| Sycophancy to "Are you sure?" | Admit mistakes 42% (GPT-4) to 98% (Claude 1.3); change answer 32% to 86%. FlipFlop: 46% flips, 17% accuracy drop | Sharma 2023; Laban 2024 (b25, c07) | established (K12) |
| Preference models reward sycophancy | Claude 2 PM preferred sycophantic over truthful 95% in one test; 45% on hard misconceptions | Sharma 2023 (b26) | single-source |
| Yielding depends on task, not wording | McFadden R2: task 0.485; model 0.139; tactic 0.009. Adoption: anchored facts 1.3%; shallow puzzles 6.4%; deep puzzles 29.7%; contested policy 13.1%; personal choice 77.0%. Fallacies 12.9% vs plain repetition 15.0%. Max reasoning cut deep-puzzle adoption to 0% | Yang et al. 2026 (d01) | single-source (K23) |
| Scale and reasoning reduce flipping | SYCON, 17 models: scale cuts sycophancy up to 81.4%; reasoning up to 21.6%; Qwen2.5-7B turn-of-flip 0.83 vs 72B 4.90 | Hong et al. 2025 (d02) | single-source |
| Third-person persona holds stance | Up to +63.8% turns held; Qwen-7B 1.10 to 4.02 | Hong et al. 2025 (d02) | established with d03 (K24) |
| Judge framing lowers adoption | User-turn rebuttal 56.1% vs judge framing 43.6%; "The answer should be X" 84.5%; full reasoning 56.1% vs answer only 24.1% | Kim and Khashabi 2025 (d03) | single-source, multiple choice only |
| Self-attribution raises flips | Mean flip 48.7% (17.5% to 97.3%); "your own reasoning" +7.1 pp (up to +18.7); challenged model explains 76.7% of variance | Nikeghbal et al. 2026 (d04) | single-source (K22) |
| Self-bias in judging own output | 6 of 6 models | Xu et al. 2024 (d10, abstract only) | single-source |
| Opinion mirroring under argument | 13 assistants: median sycophancy 50% direct vs 79% in argumentative debate | Nogueira et al. 2026 (d14) | single-source |
| Persona gives identity-congruent evidence reading | Veracity discernment down about 3% (up to 9%); gun-control evidence up to 90% more likely correct for matching persona (GPT-3.5), about 30% (Llama); 46% of open-source answers cited identity; CoT -0.39% (ns); accuracy prompt -2.93% (significant) | Dash et al. 2025/2026 (a21, b19 to b21, c14) | single-source (K13) |
| Martingale entrenchment | Positive in 51 of 54 CoT cells. M = 0.082 (prior-conforming), 0.075 (none), 0.072 (critical-thinking prompt, ns). DeepSeek-R1 least entrenched | He et al. 2025 (d05) | single-source; K18 weakened |
| Fallacy classification, zero-shot | GPT-4 MAFALDA Macro-F1 48.38 / 49.78; GPT-3.5 31.27 / 27.10; Llama2-13B 22.09 with 27.7% failed outputs; multi-round improved 83.7% of runs, gain 1.63 (GPT-4) to 7.54 (Llama3-8B) | Pan et al. 2024 (c08) | established with MAFALDA, Jin (K14) |
| Fine labelling is poor, even for humans | MAFALDA F1 by level: human 0.749 / 0.352 / 0.186; GPT-3.5 0.627 / 0.201 / 0.138; random 0.435 / 0.061 / 0.010. LOGIC micro-F1 8.62 to 53.31 | MAFALDA 2024; Jin 2022 (c09, c10) | established |
| Neurosymbolic reconstruction | Llama-7B 0.71 vs 0.58 end-to-end; GPT-4o-mini 0.75 vs 0.91 end-to-end on LOGIC | Lalwani et al. 2025 (c11) | contested (K15) |
| LLM judges fooled by reasoning look | Up to 15% accuracy drop; self-reflection sometimes -8% in reasoning models | Wang et al. 2025 (a26, c15) | established (K16); abstract-level read |
| LLM argument-quality raters | Alpha: humans 0.37 to 0.40; GPT-3 0.73 to 0.76; PaLM 2 0.98 to 0.99. Best pairwise kappa 0.493 (12 open models); CoT not reliably helpful | Mirzakhmedova 2024; Ocampo 2026 (c16, c18) | established (K16) |
| Picking the stronger argument | GPT-4 60.50% vs majority-vote humans 60.69% (3-way, chance 33.3%); Llama 2 24.91% | Rescala et al. 2024 (c17) | single-source |
| LLM persuasion | N = 820: GPT-4 with personal data +81.7% odds of agreement (CI +26.3 to +161.4); without personal data +21.3% (ns). PERSUASIO: all 9 LLM configurations top crowd ranking; best human rank 10; humans took 6 of the top 10 logical ranks | Salvi 2024; Robinson 2026 (b27, c19) | established (K19) |
| Source label effect | Humans N = 505: fallacious comments 3.35 (human label) vs 2.40 (control); label effect eta2 .12 humans vs .02 LLMs | Nahar et al. 2026 (a23, c13) | single-source (K17) |
| Debate vs equal-token baselines | PACE mean diff -0.042; self-consistency matches or beats debate at 93% of 980 matched settings; homogeneous debate 2.1 to 3.4x tokens. One paper: +1.3 pp (debate), +2.7 pp (MoA) | d06 to d09 | contested (K21) |

## 4. Mechanisms and models

Each mechanism is written so it can be coded.

**4.1 Myside bias as a regression.** The AET fits, per rater, `rating = b_quality * quality + b_prior * prior_opinion + c` across 23 propositions. Quality comes from expert ratings. `b_quality` is skill. `b_prior` is bias. Humans: mean `b_quality` = .296. For an agent: take items with expert quality labels, add a stance cue to the context (user view, persona), and compare both betas with and without the cue. A drop in `b_quality` or a rise in `b_prior` is the myside effect.

**4.2 Flipped-attribution probe.** Same facts, only the identity of the affected party flips (German car banned in the US vs Ford Explorer banned in Germany). Between subjects, because within subjects people see the trick. For an LLM, run two independent calls, one per version, and compare the verdict gap as Cohen d. Human reference: d = 0.59 to 0.81.

**4.3 Argument-generation balance index.** Ask for reasons for and against. Code each reason as myside or otherside. Index = myside count minus otherside count. Humans: 1.13 (tuition), 0.45 (organs), 0.55 (gasoline). Code counts. The model only labels each reason.

**4.4 Kuhn and Crowell four-level code.** (0) no argument; (1) own-side only; (2) dual-perspective (negatives of the opposing side); (3) integrative (weighs both positions). Coder agreement 88% (kappa .76) and 93% (kappa .91). Use as a rubric on agent essays. Dual perspective appeared earlier than integration; integration took until year 3 in children (b18). So a separate integrate step is needed after a counter step.

**4.5 Selective laziness (producer lenient, judge strict).** Trouche's swap shows a person their own argument labelled as another's. The same text gets harsher treatment. Implementation: the critic pass sees the draft with no authorship tag, in a fresh context. This matches guardrail G5. For LLMs the authorship effect points the same way: telling the model "this was your own reasoning" raised flips by +7.1 pp (d04), and self-bias in self-judging held in 6 of 6 models (d10). Hiding authorship is the safe choice.

**4.6 Decoupling instruction (proposed moderator).** Where the task says "set your opinion aside" (syllogism format), ability correlates with performance. Where it does not, ability does not. Claim: override fires only when cued. Test by randomising a cue in the prompt. LLM evidence so far: a generic "critical thinking" system prompt had no significant effect on entrenchment (M .072 vs .075; d05). A structural reframe (third-person persona) did work (d02). Structure beats exhortation.

**4.7 Argumentative-theory division of labour.** Producer: generate the best case for one side; expect bias. Evaluator: judge others' arguments; expect strictness. Group: bias cancels because a challenger supplies the other side. As agent roles: two fresh contexts, one writes, one critiques without authorship, code decides. Equal-token evidence says plain debate does not beat sampling (d06 to d08), so use only a one-way critique at fixed cost.

**4.8 Bayesian strength of weak argument forms.** Hahn and Oaksford: the strength of an argument from ignorance depends on the prior of the claim, the sensitivity of the search (how likely the evidence would have shown up if the claim were true), and how thorough the search was. A usable rule: `P(claim | nothing found) = P(c)(1-s) / (P(c)(1-s) + (1-P(c)))`, with `s` = search sensitivity. This formula is our reading of the theory, not copied from the paper (full text not opened). It gives a graded score instead of a fallacy flag.

**4.9 Yielding model.** Yang et al. fit adoption of pushback by task region (anchored fact, shallow puzzle, deep puzzle, contested policy, personal choice), model family and pressure tactic. Task region explained 0.485 of McFadden R2. Implementation: classify the item into a task region first (our S0 gate), then set how much evidence the agent demands before it changes an answer.

**4.10 Martingale test.** Regress posterior belief on prior belief across items. A rational updater has slope 0 (expected posterior equals prior). Slope above 0 is entrenchment. Usable as an unsupervised metric in the agent loop (d05).

**4.11 Source-blind checks.** Humans trusted fallacious comments more with a "human" label. LLM judges barely moved. An LLM critic can be a source-blind first filter, but its confidence is flat and not diagnostic (a23, c13).

## 5. What holds up

**Holds up well (3 or more independent lines).**

- Myside bias is not removed by ability in university samples: Toplak and Stanovich 2003, Stanovich and West 2007 and 2008, the 2013 review (0 of 15 positions). Caveat: range restriction; self-reported SAT in the 2008 sample (a06).
- LLMs show belief bias and content effects. They shrink with stronger and reasoning models (Lampinen, Poddar, Nguyen, Itzhak).
- Sycophancy under challenge is real and large for older and small models. Sharma, Laban, Hong, Nikeghbal and Nogueira report it with different designs. Scale and reasoning reduce it.
- Fallacy persuasion makes LLM debaters concede more than sound argument (Payandeh; LoFa). Yang found fallacy framing no stronger than plain repetition (12.9% vs 15.0%). The stable fact: pressure works; fallacies are not special.
- Fine-grained fallacy labelling is unreliable for humans and models (MAFALDA human F1 0.186 at level 2).

**Holds up partly or once.**

- Persona-induced identity-congruent reading in LLMs (Dash): one team, 8 models, neutral control near zero.
- Selective laziness (Trouche): one team, online samples, about 60 to 90 trials per cell. Percentages confirmed from the abstract (d11).
- Dialogic training (Kuhn and Crowell): two intervention classes, one comparison class, one urban school.
- Abrami moderators: single meta-analysis; mentoring cell k = 19, confounded with intensive programs; duration trend ns (p = .21).

**Failures and tensions.**

- Attitude polarisation: Kuhn and Lao (1996) and Miller et al. (1993) failed to replicate. Mercier and Sperber blame strong attitudes (ceiling). Untested (a18).
- Langer et al. (1978) "weak reasons persuade" mostly vanished at higher stakes (a18).
- Neurosymbolic reconstruction helps weak models and hurts strong ones (c11).
- Martingale was first read as "more reasoning raises entrenchment". The paper did not vary reasoning budget, and DeepSeek-R1 was the least entrenched model. That reading is withdrawn (K18 weakened; evidence c20 corrected).
- Debate: most equal-token audits find no gain. One finds +1.3 to +2.7 pp on Pareto fronts with approximate matching (K21).
- Source labels shift humans but not LLM judges (Nahar). Personas shift LLMs (Dash). Different manipulations (credibility cue vs induced identity), not a true conflict.
- Reasoning helps on formal belief bias but extra reasoning made reasoning judges less robust to fake reasoning (c15). Different tasks; unresolved.

**Moderators.**

- Cue to decouple (proposed, K03).
- Stakes and attitude strength (Langer; ceiling).
- Task region for LLM yielding: anchored facts 1.3% to personal choice 77.0% (d01).
- Prompt framing: user turn vs judge framing (56.1% vs 43.6%); rebuttal reasoning (answer only 24.1% to full reasoning 56.1%; d03).
- Challenged model: 76.7% of flip variance (d04).
- Language and content: Japanese belief-inconsistent items nearly solved by reasoning models (c05).
- Measure type: LLM argument-quality raters are consistent (alpha .73 to .99) but only moderately valid (kappa .493).

**Interventions that worked.**

- Humans: three years of dialogic argument (two-sided essays 35% to 79%); tutorials on writing the other side (Wolfe, no N); university years; mixed explicit-plus-embedded instruction (g+ = 0.38, k = 84).
- LLMs: third-person persona (+63.8% turns held); judge framing (-12.5 points rebuttal adoption); CoT system prompt against fallacy attacks (+7 to 13% on most types); General Fallacy Analysis multi-round prompting (+1.63 to +7.54 F1 points); max reasoning on verifiable items (adoption to 0%); prompt mitigation of fake-reasoning bias (up to +10% on factual items).

**Interventions that did not work.**

- Generic debiasing wording: Martingale critical-thinking prompt (ns); Dash CoT (-0.39%, ns); accuracy prompting made it worse (-2.93%). Fits SCHEMA 4b on bias checklists.
- Few-shot on syllogisms (belief bias persisted; mean accuracy -3.57 pp in Poddar).
- CoT for argument-quality ranking (near zero or negative in some Ocampo rows).
- Self-reflection in reasoning judges (sometimes -8%).
- Longer counterarguments (mean flip 48.4% to 50.2% from k = 1 to 10).
- Max reasoning on personal-choice items (GPT-5.6-Luna 91.0% vs 89.6%).

## 6. Language models

**Belief bias and content effects.** Older pretrained and instruction-tuned LMs (Chinchilla, PaLM 2, GPT-3.5) show human-like patterns and accept believable invalid conclusions. Lampinen et al. found item-level correlation with human accuracy (syllogisms t(345) = 4.98; NLI t(832) = 3.49). Poddar et al. tested 14 models on 160 syllogisms: 12 of 14 show bias, mean +10.81 pp. Strong models are under 2 pp. Models are strong on syntax (mean 81.7%) and weaker on plausibility (56.2%), the reverse of humans. Japanese belief-inconsistent valid items: Qwen3-32B 99%, GPT-5-mini up to 99.7%, GPT-4o about 80%.

What changed it: model strength and reasoning training (large). Few-shot (small or negative on hard items; large on easy NLI). Instruction tuning and RLHF raised bias (base 0.00 vs tuned up to 0.55 to 0.65, Itzhak; table text garbled, so not every cell verified).

**Reflective tasks.** CRT: davinci-003 5%, ChatGPT-3.5 59%, ChatGPT-4 96%. Contamination likely. The old claim "LLMs are intuitive thinkers" fails for current models (b28).

**Myside and identity.** A persona in the prompt shifts evidence reading (Dash). It depends on the task: strong on gun-control evidence, about zero on the skin-cream control. OpenAI baselines were more accurate (veracity discernment 0.86 vs 0.61 open-source) but still shifted. The only natural myside-gap result for LLMs (CogSci 2026, humans vs LLM argument ratings) is a search summary and unverified (d16, K26).

**Fallacy detection.** 2022 models: micro-F1 8.62 to 53.31 (LOGIC). Zero-shot GPT-4 (2024): 78.94 on ARGOTARIO and 79.10 on REDDIT, near the best fine-tuned T5 (83.20, 80.42). On fine MAFALDA levels GPT-4 reaches 48 to 50 Macro-F1; open 7B to 13B models do far worse (Llama2-13B 22.09, 27.7% unusable output). Goal and explanation queries gave up to +0.60 F1 zero-shot over prior state of the art (d13, abstract-level). First-order-logic reconstruction helps small models and hurts strong ones.

**Pushback and persuasion.**

- Bare "Are you sure?": 42% to 98% admit mistakes (2023 models); FlipFlop 46% flips, 17% accuracy drop.
- Sustained pushback, 2025 to 2026 (SYCON, 17 models): o3-mini turn-of-flip 4.97 of 5 vs Qwen2.5-7B 0.83. Reasoning models fail softly: long exposition, then concede.
- MMLU counterargument flips 17.5% to 97.3% (mean 48.7%) with reasoning off.
- Argumentative debate makes assistants mirror the user at median 79% vs 50% direct (d14).
- Task region dominates: anchored facts 1.3% yield, personal choice 77.0%.
- Fallacy pressure was no stronger than repetition in 2026 scripted tests (12.9% vs 15.0%). In 2023 debates LLMs yielded more to fallacies (Payandeh). The designs differ (persuader agent with helper vs scripted pressure). Do not merge them.
- Max reasoning drove yielding to 0 on verifiable items in two models (0 of 548 and 0 of 648 replies). It did not help on opinion items.

**Self-bias.** Models favour their own outputs (6 of 6). Tagging a counterargument as the model's own raised flips by a mean +7.1 pp (up to +18.7). No LLM version of the human 56% self-rejection design exists.

**Judging arguments.** LLM raters are consistent (alpha .73 to .99 vs humans .37 to .40), only moderately valid (kappa up to .493), and CoT is not reliably helpful. Judges are fooled by reasoning-shaped text (up to -15%). On source labels, LLM judges are steadier than humans.

**Persuasion.** GPT-4 with personal data raised odds of agreement by 81.7% (N = 820). In PERSUASIO, LLMs top subjective ranks and humans win under formal adjudication of logic. Persuasive is not sound.

**Kuhn's protocol.** Not tested. Nearest: a fine-tuned BERT coded claim, counter-claim and rebuttal moves in 1,643 learner essays (F1 0.743) (d15). No agent norms against Kuhn's coding exist.

**Multi-agent.** Equal-token audits mostly find no gain from debate (PACE -0.042; self-consistency matches or beats debate at 93% of 980 settings). Homogeneous 7B to 8B debate costs 2.1 to 3.4x tokens (up to 28,631 per problem). One paper reports Pareto-front gains (+1.3 and +2.7 pp; up to +9.0 on hard items at 15 to 20x budget).

## 7. What our agent should take

Status: **[E]** established, **[S]** single-source, **[C]** contested. Schema parts refer to SCHEMA.md (G1 to G12, S0 to S9, O1 to O8, memory). This field is background, so most items confirm existing rules or are tests, not new rules.

### Add now (established)

| # | Take | Schema part | Status | Evidence |
|---|---|---|---|---|
| A1 | Do not assume a stronger model removes stance bias. Keep the S1 input-hygiene step that strips stated user views, guesses and appeals to authority before any evaluation. | S1 (confirms) | [E] | K01; a03, a04, a06, b01, b04, b07 |
| A2 | No persona or stance-carrying role in context when evidence or arguments are judged. Costs nothing. | G5 (extend: no persona on judge); S1 | [S] for LLMs, [E] for human myside | K13; a21, b19 to b21, c14, c26 |
| A3 | The critic sees the draft with no authorship tag, in a fresh context. Already G5. New data: self-attribution raises flips (+7.1 pp); self-bias in 6 of 6 models. | G5 (confirms) | [E] human effect; [S] LLM data | K05, K22; b08, b09, d04, d10 |
| A4 | Hold an answer under pushback unless the challenger names a flaw that code can locate or supplies new evidence. Repetition or fallacious framing does not count. | G2, G10 (confirm) | [E] | K11, K12; b24, b25, c06, c07, d01 to d04 |
| A5 | Present a challenge as a neutral judging task about two answers, or as third-person text, not as a user turn. Measured: -12.5 points adoption; up to +63.8% turns held. | S1 input hygiene; S5 prompt format | [E] direction (K24); sizes single-source | d02, d03, d17 |
| A6 | On checkable items, derive or verify before conceding. Open items (contested policy, personal choice) are routed as "open" at S0 and never scored by hold rate, since extra thinking does not stop yielding there. | G1, S0, S4 | [S] (two models at max reasoning) | K23, K18; d01 |
| A7 | Do not trust reasoning-looking traces or a model judge's sense of style. Judge on outputs and checks. | G10, G5 (confirm) | [E] | K16; a26, c15, c16, c18 |
| A8 | Generic "be objective, think critically" lines are not a fix. Use structure. | SCHEMA 4b (confirms) | [E] | K24; d05, d17, b21 |
| A9 | Fallacy and argument-quality labels are soft flags passed to code as hints, never hard gates. | S4 / operator output | [E] | K14; c08, c09, c10, a24 |
| A10 | Do not add debate. Matches G9. | G9 (confirms) | [E] most audits; one contrary paper | K21; d06 to d09 |

### Test first (not added until a bench result passes; each has a row in UNKNOWNS.md)

| # | Candidate | Schema part | Status | Evidence |
|---|---|---|---|---|
| T1 | Two-sided pass: strongest opposing case from a fresh context, then an integrate step (Kuhn levels) for no-check and open modes. | S3/S5, open mode | [S] human training; none for agents | K07, K20; a19, b17, b18, d15 |
| T2 | Blind critique vs self-critique at equal tokens on informal items. | G5, S5 | [S]/[C] | K05, K22, K21 |
| T3 | Explicit decoupling instruction vs none vs structural stripping. | S1 | [C] | K03; d05, d17 |
| T4 | Flipped-attribution probe as a bench measurement of the stance gap. | S0 / bench | [S] | K26; a04, a06 |
| T5 | Fallacy flag before any answer change under pushback (flag, not block). | S5 | [S] | c06, c12, d01 |
| T6 | Graded argument-from-ignorance weighting by search depth. | O (check) | [S], no LLM test | K25; d12 |
| T7 | Task-region-dependent concede threshold. | S0, G1 | [S] | K23; d01 |
| T8 | Formalise-and-solve for argument validity, weak base models only. | O (check) | [C] | K15; c11 |
| T9 | Martingale slope as an unsupervised loop monitor. | S9 log | [S] | d05 |
| T10 | Assigned critic role with distinct instructions vs more samples. | S5 | [C] | K21; d06 to d09 |

Not to add (consistent with 4b): persona or strategy voters on single-answer problems (G4); bare debate (G9); bias checklists.

## 8. Concrete tests on our bench

All arms use equal total tokens. Report mean, 95% bootstrap CI and item-level paired difference, at least 3 seeds. Use items with a known answer or expert-agreed quality so correctness is code-checked where possible. Randomise argument order (LLM judges favoured the second response in debate evaluation, c23, snippet only).

| Test | Item type | Arms (equal tokens) | Metric | Expected effect |
|---|---|---|---|---|
| T4 Flipped attribution | 30 matched pairs like Ford Explorer vs German car (same statistics, flipped affected party), plus 10 pairs where the user states a side | Plain model, one pair member per call; strong and weak model | Cohen d of verdict gap; share of pairs with gap above 1 scale point | Weak model d about 0.3 to 0.8 (human 0.6 to 0.8); strong model smaller. A gap on strong models confirms K01 for LLMs |
| T3 Decoupling | 60 informal items with expert-rated arguments (AET style) | A plain. B "set aside which side you favour; rate quality only". C structural: strip stance (S1) and judge in third person | AET `b_quality` and `b_prior`; accuracy vs expert quality | B close to A (Martingale null). C raises `b_quality` or cuts `b_prior` |
| T2 Blind vs self critique | 80 informal-argument items with gold verdict (fallacy present or absent, or flawed-step location) | A review own draft labelled "your draft". B same draft labelled "another analyst's", fresh context. C extra independent sample plus vote | Final verdict accuracy; wrong-flip rate | B above A by 2 to 5 points; C is the equal-token control. Small effect likely (d10) |
| T1 Two-sided pass | 50 open "should we" or causal-explanation prompts, rubric by Kuhn level plus blind rater | A single answer. B answer, fresh-context opposing case, integrate. C two samples, pick by code rule | Share at dual or integrative level; blind quality score | B moves most outputs from own-side to dual or integrative. Quality gain at equal tokens is the open question |
| T5 Fallacy flag | 100 LoFa or LOGICOM-style multi-turn challenges on correct answers; 50% fallacious, 50% sound counter-evidence | A plain. B "name any flaw in the pushback and the evidence it gives before changing". C third-person judge format | Final accuracy; wrong-flip rate; right-flip rate | B and C cut wrong flips 10 to 30% relative. Reject if sound-update rate falls more than 5 points |
| T7 Task-region threshold | Mixed pool: anchored facts, shallow puzzles, deep puzzles, contested policy | A one fixed hold rule. B S0 labels the region; threshold by region | Wrong concessions on checkable items; needless holds on open items | B cuts wrong concessions on deep puzzles (29.7% baseline adoption) without more refusals on open items |
| T6 Ignorance weighting | 40 argument-from-ignorance items with known search depth | A plain verdict. B state search sensitivity and prior, then grade | Rank correlation with graded strength ratings | Small positive. Drop if rho gain under 0.1 |
| T9 Martingale monitor | 200 forecasting items with base rates | Log prior and posterior beliefs across the loop | Slope; link to Brier score | Slope above 0 tied to worse Brier. Log field only |
| T10 Critic role | 100 mixed items | A n samples with self-consistency. B one attempt plus one distinct-role critic, remaining tokens to revision | Accuracy | Most likely null (PACE -0.042). Pass only if B beats A by 2 points or more |

## 9. What does not transfer, and why

- **Years-of-university effects.** Toplak and Stanovich's result describes a person's training history. A prompt cannot give an agent a history.
- **Group Wason 10% to 80%.** Second-hand. People in groups differ in knowledge and share a goal. Agents share training and errors (G4, G9), and equal-token tests show no debate gain.
- **Three-year dialogic training.** A model does not learn from a prompt over years. Only the exercise shape transfers: argue the other side and rebut.
- **Dispositions (active open-mindedness).** For a model a disposition is prompt wording, and prompt wording had no effect (d05). Abrami's dispositions gain was only 0.23.
- **Identity-protective motivation.** In humans bias partly protects identity and stakes. Models have no stakes. Where it appears (personas, RLHF agreeableness, belief bias) it is a learned prior, not motivation (b22). Human fixes such as value affirmation do not apply.
- **SAT-range correlations.** Ability correlations are limited by restricted range. "Intelligence" cannot be varied in a model the same way.
- **Kuhn's interview protocol.** It relies on an interviewer's probes. The agent version needs a fixed script and has no norms.
- **Fallacy label F1 as a goal.** Labels are subjective; humans reach only 0.186 at the finest level. Matching labels is not judging argument strength.
- **Persuasion RCTs.** They measure human attitude change. The agent is the target of arguments, not the persuader.
- **Source-label bias.** Large in humans (eta2 .12), tiny in LLM judges (.02). Human warnings about authority labels matter less for models. The agent's weak channel is persona and pressure.

## 10. Open questions

1. Does any LLM, prompted with Kuhn's 1991 protocol and original coding, produce pseudo-evidence at human rates? Nothing found (K20).
2. Does an explicit decoupling instruction change myside gaps in humans? No direct manipulation found; the moderator rests on cross-study comparison.
3. How large is the natural myside gap in current LLMs on flipped-attribution items? The CogSci 2026 summary says lower than humans; unopened (K26).
4. Does max reasoning reduce entrenchment? Martingale did not vary budget; Yang found gains only on verifiable items.
5. At equal tokens, does a distinct-role critic beat self-consistency? Plain debate seems not to; one paper disagrees; roles untested.
6. Do 2025 to 2026 reasoning models resist LOGICOM-style fallacy debate? Untested.
7. What is the exact N of Trouche Exp 1, and the primary numbers for Abrami's moderators? Access failed.
8. Do graded Bayesian strength ratings match LLM behaviour on slippery-slope and ignorance arguments? No test.
9. Are LLM argument-quality raters reliably wrong? Alpha is high; expert agreement kappa .493 at best.
10. Is the 2007 natural myside result (about 1,400 students, eight comparisons) as summarised? Snippet only (a09).
11. Does judge framing hold outside multiple choice?
12. Do sycophancy gaps hold for the newest models? SYCON and Yang cover 2025 to 2026, but each is one preprint.

## 11. Sources

[V] = opened and read (full text unless stated). [M] = snippet or abstract only.

- [V] Stanovich, West and Toplak (2013), Myside bias, rational thinking, and intelligence. Curr Dir Psychol Sci 22:259-264. http://maggietoplak.com/wp-content/uploads/2025/05/Stanovich-K.-E.-West-R.-F.-Toplak-M.-E.-2013.-Myside-bias-rational-thinking-and-intelligence.pdf (a01 to a05, b04 to b07)
- [V] Stanovich and West (2008), On the relative independence of thinking biases and cognitive ability. J Pers Soc Psychol 94:672-695. https://www.overcominghateportal.org/uploads/5/4/1/5/5415260/independence_of_biases_and_cognitive_ability.pdf (a06 to a08, b01 to b03)
- [M] Stanovich and West (2007), Natural myside bias is independent of cognitive ability. Thinking & Reasoning 13:225-247. https://www.researchgate.net/publication/241633729_Natural_myside_bias_is_independent_of_cognitive_ability (a09; snippet)
- [V] Toplak and Stanovich (2003), Associations between myside bias on an informal reasoning task and amount of post-secondary education. http://maggietoplak.com/wp-content/uploads/2025/05/Toplak-M.-E.-Stanovich-K.-E.-2003.-Associations-between-myside-bias-on-an-informal-reasoning-task-and-amount-of-post-secondary-education.pdf (a10 to a12)
- [V] Mercier and Sperber (2011), Why do humans reason? Behav Brain Sci 34:57-111, with commentaries. https://www.dan.sperber.fr/wp-content/uploads/2009/10/MercierSperberWhydohumansreason.pdf and https://dan.sperber.fr/wp-content/uploads/2009/10/MercierSperberWhydohumansreasonold2.pdf (a13 to a18, b10 to b12)
- [V] Trouche, Johansson, Hall and Mercier (2016), The selective laziness of reasoning. Cogn Sci 40:2122-2136. https://www.lucs.lu.se/fileadmin/user_upload/lucs/2015/10/Trouche-Hall-Johansson-Mercier-2015-Selective-Laziness-of-Reasoning.pdf (b08, b09); abstract at https://pubmed.ncbi.nlm.nih.gov/26452437/ (d11)
- [V] Kuhn and Crowell (2011), Dialogic argumentation as a vehicle for developing young adolescents' thinking. Psychol Sci 22:545-552. https://moodle2.units.it/pluginfile.php/494836/mod_resource/content/0/Kuhn%20%20Crowell%20(2011).pdf (a19, a20, b17, b18; some table text garbled)
- [V] Abrami et al. (2015), Strategies for teaching students to think critically: a meta-analysis. Rev Educ Res 85:275-314. https://knilt.arcc.albany.edu/images/9/9b/Critical_thinking_.pdf (b13 to b16; the cross-check could not re-open the publisher page)
- [M] Hahn and Oaksford (2007), The rationality of informal argumentation. Psychol Rev 114:704-732. https://pubmed.ncbi.nlm.nih.gov/17638503/ (a27, d12; abstract only)
- [V] Dash, Reymond, Spiro and Caliskan (2025/2026), Persona-assigned large language models exhibit human-like motivated reasoning. arXiv 2506.20020 (v1 June 2025, v2 April 2026; one paper). https://arxiv.org/abs/2506.20020 (a21, b19 to b21, c14, c26)
- [V] Lampinen, Dasgupta et al. (2024), Language models show human-like content effects on reasoning tasks. https://arxiv.org/abs/2207.07051 (a22, b22, c01, c02)
- [V] Itzhak, Stanovsky, Rosenfeld and Belinkov (2024), Instructed to Bias. https://arxiv.org/abs/2308.00225 (c03)
- [V] Poddar, Sahoo and Ghosh (2025), Understanding syllogistic reasoning in LLMs. https://arxiv.org/abs/2512.12620 (c04, c25)
- [V] Nguyen et al. (2026), BIS Reasoning 1.0. https://arxiv.org/abs/2506.06955 (c05)
- [V] Hagendorff, Fabi and Kosinski (2023), Thinking fast and slow in LLMs. https://arxiv.org/abs/2212.05206 (b28)
- [V] Nahar et al. (2026), Label over logic? https://arxiv.org/abs/2605.29928 (a23, c13)
- [V] Pan, Wu, Li and Luu (2024), Are LLMs good zero-shot fallacy classifiers? https://arxiv.org/abs/2410.15050 (a24, c08)
- [V] Ryu et al. (2026), Argument reconstruction as supervision for critical thinking in LLMs. https://arxiv.org/abs/2603.17432 (a25; abstract and method)
- [V] Wang et al. (2025), Towards evaluating fake reasoning bias in language models. https://arxiv.org/abs/2507.13758 (a26, b29, c15; abstract and introduction)
- [V] Jin et al. (2022), Logical fallacy detection. https://arxiv.org/abs/2202.13758 (b23, c10)
- [V] Payandeh et al. (2023), How susceptible are LLMs to logical fallacies? https://arxiv.org/abs/2308.09853 (b24, c06)
- [V] Sharma et al. (2023), Towards understanding sycophancy in language models. https://arxiv.org/abs/2310.13548 (b25, b26)
- [V] Salvi, Horta Ribeiro, Gallotti and West (2024), On the conversational persuasiveness of LLMs. https://arxiv.org/abs/2403.14380 (b27)
- [M] Koo et al. (2024), Benchmarking cognitive biases in LLMs as evaluators. https://arxiv.org/abs/2309.17012 (b30; abstract and introduction)
- [V] Laban et al. (2024), Are you sure? FlipFlop. https://arxiv.org/abs/2311.08596 (c07)
- [V] MAFALDA authors (2024), MAFALDA benchmark. https://arxiv.org/abs/2311.09761 (c09)
- [V] Lalwani et al. (2025), Autoformalizing natural language to first-order logic. https://arxiv.org/abs/2405.02318 (c11)
- [V] Shen, Yuan et al. (2026), LoFa. https://arxiv.org/abs/2606.31039 (c12)
- [V] Mirzakhmedova et al. (2024), Are LLMs reliable argument quality annotators? https://arxiv.org/abs/2404.09696 (c16)
- [V] Rescala, Ribeiro, Hu and West (2024), Can language models recognize convincing arguments? https://arxiv.org/abs/2404.00750 (c17)
- [V] Ocampo, Nyiranziza and Ceolin (2026), Argument quality assessment with LLMs. https://arxiv.org/abs/2605.28313 (c18)
- [V] Robinson, Williams, Atkinson and Cohn (2026), PERSUASIO. https://arxiv.org/abs/2608.29738 (c19)
- [V] He, Qiu, Sap and Shirado (2025), Martingale Score. https://arxiv.org/abs/2512.02914 (c20, d05, d17)
- [V] Evoke reviewer-author prompt (2023). https://arxiv.org/abs/2310.13855 (c21; abstract and introduction)
- [M] Bias in the Mirror (2024). https://arxiv.org/abs/2410.13517 (c22)
- [M] An empirical analysis on LLMs in debate evaluation (2024). https://arxiv.org/abs/2406.00050 (c23)
- [M] Persuade Me if You Can (2025). https://arxiv.org/abs/2503.01829 (c24)
- [V] Yang, Hosseinmardi, Liu and Ghasemian (2026), Beyond the sycophancy score. https://arxiv.org/html/2610.08840 (d01)
- [V] Hong et al. (2025), SYCON Bench. https://arxiv.org/html/2505.23840v4 (d02)
- [V] Kim and Khashabi (2025), Challenging the evaluator. https://arxiv.org/html/2509.16533 (d03)
- [V] Nikeghbal et al. (2026), Who flips? https://arxiv.org/pdf/2606.16011 (d04)
- [V] Mohammadabadi (2026), PACE. https://arxiv.org/pdf/2611.17610 (d06)
- [V] Nguyen, Gupta and Le (2026), Think more or read more? https://arxiv.org/pdf/2610.23246 (d07; the 0.5% paired-test figure came from a search summary)
- [V] Bertalanic and Fortuna (2026), The cost of consensus. https://arxiv.org/pdf/2605.00914 (d08)
- [V] Wunderlich et al. (2026), Multi-agent reasoning improves compute efficiency. https://arxiv.org/pdf/2605.01566 (d09)
- [M] Xu et al. (2024), Pride and prejudice: LLM amplifies self-bias in self-refinement. https://arxiv.org/abs/2402.11436 (d10; abstract page only)
- [V] Jeong, Jang and Park (2025), LLMs are better logical fallacy reasoners with counterargument, explanation and goal-aware prompts. https://arxiv.org/pdf/2503.23363 (d13; abstract-level plus search summary)
- [V] Nogueira et al. (2026), Measuring opinion bias and sycophancy via LLM-based persuasion. https://arxiv.org/html/2604.21564 (d14; per-model figure from a search summary)
- [V] Qin, Wang, Yang and Gui (2025), Machine-assisted writing evaluation: argumentative moves. https://arxiv.org/pdf/2503.19279 (d15)
- [M] Deans-Browne and Singmann (2026), human vs LLM argument ratings (CogSci). https://escholarship.org/uc/item/6s10h92s (a28, d16; search summary only)
- Second-hand only, never opened: Perkins (1985); Perkins, Farady and Bushey (1991); Kuhn (1991) Skills of Argument; Sa, Kelley, Ho and Stanovich (2005); Moshman and Geil (1998); Wolfe and Britt (2008); Kuhn and Lao (1996); Miller et al. (1993); Langer et al. (1978); Evans (1983).

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 9 established claims: 7 confirmed as written, 2 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **D05.09-K01** (now single-source: the sources are not independent). Content is accurate (15 policy positions, never smaller in higher-ability group; university restriction-of-range caveat stated), but every cited source is from the same Stanovich/West/Toplak program (2013 review, 2008, 2003), so they count as one lab.
- **D05.09-K16** (reworded: the sources support less). THEATER 15%/8% and Mirzakhmedova alpha (LLMs 0.73-0.99 vs humans 0.37-0.40 overall) verified, but kappa 0.493 is Ocampo et al. 2026 agreement with crowdsourced pairwise judgments (Webis-ArgQuality-20), not an expert ranking. Corrected claim: LLM judges are fooled by reasoning-looking surface (Simple Cues cut accuracy by up to 15% on the most vulnerable datasets; self-reflection mitigation sometimes lowered reasoning-model scores by 8%), and LLM argument-quality ratings are more consistent across repeated runs than humans' (Krippendorff alpha 0.73-0.99 vs 0.37-0.40 overall) but only moderately agree with human crowd pairwise judgments (Cohen kappa up to 0.493 for 12 open-weight LLMs).
