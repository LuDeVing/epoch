# Epistemic injustice and misinformation: deep document

Subfield F03.12. Key works: Fricker (2007), Nguyen (2020). Built from evidence_a-d.jsonl (ids a01-a25, b01-b25, c01-c26, d01-d18), claims.jsonl (K01-K23) and critique.md. Evidence ids appear in brackets. Status tags: [E] established, [S] single-source, [C] contested.

Summary up front. The two founding works are philosophy with no numbers. The measurable parts are (a) human field studies of echo chambers and nudges, and (b) 2023-2026 studies of LLMs as listeners, searchers, speakers and deferrers. Direct relevance to our scaffold is indirect. The strongest transfers are over-deference to the asker, trust in fluent or confident text, and weighting of sources by style instead of evidence.

## 1. What it is

Two linked topics.

**Epistemic injustice** (Fricker 2007). Harm done to someone as a knower.
- Testimonial injustice: a speaker gets less credibility than the evidence warrants because of identity prejudice (accent, dialect, class, gender, race).
- Hermeneutical injustice: a gap in shared concepts leaves a group unable to make sense of, or report, its own experience.
- Credibility surplus is the mirror case: too much credibility given to a speaker or source. Mollema (2025) applies it to LLMs.

**Echo chambers and misinformation** (Nguyen 2020 and the empirical literature).
- Epistemic bubble: relevant voices are left out by accident. Exposure fixes it.
- Echo chamber: outside voices are actively discredited. Exposure may not fix it, and corrections can be read as proof that outsiders are hostile.
- Misinformation research asks how false claims spread, who believes them, and which interventions work (accuracy prompts, inoculation, AI dialogues, corrections).

Why this could matter for one LLM agent in a scaffold:
1. As a listener: does it weigh a claim by who says it and how it is written, not by evidence?
2. As a searcher and asker: does it query one side only, and does it cave to the user?
3. As a speaker: does making text more persuasive make it less accurate?

The schema already has input hygiene (S1), blind judges (G5), no debate (G9) and reasoning-is-not-evidence (G10). This subfield mostly adds evidence for items already there, plus a few narrow candidate checks. SUBFIELDS.md rates it Low and "Not relevant"; this work mostly confirms that.

## 2. History and theories in depth

**Fricker 2007** [M, book not opened; summary via Kay 2024, a05, c20]. Names testimonial and hermeneutical injustice. Philosophical. The virtue response is a listener who corrects for prejudice in their own credibility judgments. No data.

**Nguyen 2020** [V, abstract only, a01-a03]. Splits bubble from chamber. Chamber members are trained to distrust outsiders, so contrary evidence reinforces belief. A person can reason well and still end wrong because the social setting corrupts good habits. Escape may need a "radical reboot" of the belief system. Support for the reboot claim is anecdotal. Full text was paywalled; examples were not checked.

**Exposure and spread era (2015-2018).**
- Bessi et al. 2015 [a16, a17]: 1.2M Italian Facebook users, 73 pages. More than 95% of users polarized to science or conspiracy content. Engagement tracks how many friends consume the same content (homophily). Hubs and influencers do not drive virality.
- Vosoughi, Roy, Aral 2018 [a18; abstract confirmed in critique]: about 126,000 stories, about 3 million people, 4.5 million tweets, 2006-2017. False news spread farther and faster than true, driven by humans, not bots. Fact-checkers agreed 95-98%.
- Bail et al. 2018 [b03]: paid Twitter users to follow a bot posting opposing views.

**Backfire debate.** Nyhan and Reifler 2010 reported backfire (a correction raises the false belief). Wood and Porter 2019 [b04, not opened] ran a large replication search and found almost none. Treat backfire as rare, but our evidence is single-source and unverified.

**Nudge and inoculation era (2020-2022).** Pennycook et al. accuracy prompts [b05, b06]; Roozenbeek et al. technique inoculation [b07].

**Large field experiments (2023).** Nyhan et al. on Facebook [b01, b02]: cutting like-minded exposure moved nothing.

**Generative-AI era (2023-2026).**
- Persuasion and misinformation production: Spitale 2023 [c13], Salvi 2024 [a13], Chen and Shu 2024 [c14], Hackenburg 2024 and 2025 [b10-b13].
- Philosophy applied to AI: Kay, Kasirzadeh, Mohamed 2024 [a05-a07, a24] (four forms: amplified testimonial, manipulative testimonial, hermeneutical ignorance, hermeneutical access); Mollema 2025 [a08, a09, a23] (credibility surplus; generative hermeneutical erasure).
- Measured analogues of testimonial injustice in models: Hofmann 2024 [b15, c08], Popovici 2026 [d04], Stranisci 2026 [d03], Pradhan and Goley 2026 [d05], Borah 2025 [d09].
- LLM agents as simulated societies: Chuang 2024 [c01-c03], Piao 2025 [c04], Gu 2025 [d07], Tornberg 2023 [c06].
- Sycophancy as "too much deference": Sharma 2024 [b17, c09], Cheng 2025 [c11], Dubois 2026 [d11], He 2026 [d12], Schessl 2026 [d13].

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Bubble vs chamber distinction | None (conceptual) | Nguyen 2020 [a01-a03] | [S] concept, not empirically tested as defined |
| Like-minded exposure is common, extreme exposure is a minority | Median US Facebook user 55% civic and 47% news from like-minded sources; 20.6% of users get over 75%, 30.6% get 50-75%, 25.6% 25-50%, 23.1% 0-25% | Nyhan et al. 2023 [b01] | [E] |
| Cutting like-minded exposure does not move attitudes | N=23,377; cross-cutting exposure 20.7% to 27.9% (+0.43 sd); none of 8 preregistered attitude measures moved; minimum detectable 1.6 pp on vote choice | Nyhan 2023 [b02] | [E] (precise null) |
| Forced opposing exposure hardened one party | N=1,652 (901 D, 751 R); bot posted 24 messages a day for 1 month; Republicans ITT +0.12 scale points (p=.008, n=316); Democrats -0.02 (p=.45, n=416); minimally compliant Republicans 0.19 | Bail 2018 [b03, b24] | [E] result; the Facebook null found no backfire |
| Misinformation engagement follows homophily | 1.2M users, 73 pages, 271,296 posts; over 95% of users polarized | Bessi 2015 [a16] | [S] observational |
| False news spreads faster and farther | About 126,000 stories, 3M people, 4.5M tweets; fact-checkers agree 95-98% | Vosoughi 2018 [a18] | [S] abstract only |
| People share what they do not rate as accurate | Accuracy-judgment veracity effect d=0.657 vs sharing d=0.121; 32.4% more would share false headlines than rate them accurate; N over 1,700 | Pennycook 2020 [b05] | [E] |
| Accuracy prompts cut false sharing | 20 experiments, N=26,863; false-headline sharing intentions down about 10% relative; larger for older, reflective, attentive people | Pennycook 2022 [b06, b23] | [E] with caveat: same lab |
| Accuracy-prompt toolkit | N=9,070; accuracy prompts raise discernment (about +50% to +100%); generic norms p=.54, partisan norms p=.22 | Epstein 2021 [d14] | [E] with shared authors |
| Independent accuracy self-nudge | Preregistered N=965; nudge and self-nudge both raise discernment, self-nudge stronger | Stock et al. 2026 [d15] | [S] independent direction, abstract only |
| Technique inoculation, small field gain | 6 RCTs n=6,464; YouTube n=22,632; about 5.4M shown; 967,347 watched 30 s or more; recognition up about 5%; h=0.09 pooled; false dichotomies h=0.13, emotional language h=0.05 | Roozenbeek 2022 [b07, b08] | [S] |
| Factual backfire is rare | About 10,100 participants, 52 issues (from memory, not opened) | Wood and Porter 2019 [b04] | [S] unverified |
| AI dialogue reduces conspiracy belief | About 20% drop, 2 months, N about 2,190 (memory only). Science erratum of 22 Oct 2026 unread. 2026 follow-up N=2,193: facts, not rapport, drive the effect | Costello 2024 and 2026 [a21, b09, d01, d02] | [S]; numbers on hold |
| LLM chat search makes queries one-sided | Confirmatory queries web 1.46% vs 15.00% and 16.15% (N=115, p=0.01); d=0.76 and 0.60; agreeing LLM 42.92% vs neutral 15.57% vs challenging 12.33% (N=223); d=1.01 to 1.19 | Sharma, Liao, Xiao 2024 [a10-a12, d10] | [S] humans typed the queries |
| LLM persuasion comes from post-training and prompting | N=76,977, 19 LLMs, 707 issues, 466,769 claims; post-training up to +51%, prompting up to +27%; +1.59 pp per tenfold compute; chat beats static by +2.94 pp (+41%, GPT-4o) and +3.60 pp (+52%, GPT-4.5); 36-42% of effect left at one month | Hackenburg 2025 [a14, b10, b11] | [E] with Hackenburg 2024 |
| Persuasion trades against accuracy | Information density to persuasion r=0.76 (CI 0.05 to 0.99); +0.30 pp per claim; GPT-4o 62% accurate under info prompt vs 78%; GPT-4.5 claims inaccurate over 30%; reward-model post-training +2.32 pp persuasion, -2.22 pp accurate claims | Hackenburg 2025 [a15, b12] | [S] wide CI |
| Scale gives diminishing persuasion | 24 models, N=25,982; +1.26 pp per log-parameter unit; 37.9B model moved 5.77 pp | Hackenburg 2024 [b13] | [S] |
| Personalized GPT-4 beats humans in debate | N=820; +81.7% odds (CI +26.3 to +161.4%); unpersonalized +21.3%, p=0.31 | Salvi 2024 [a13, c12] | [C] size; Hackenburg finds small personalization |
| LLM-written misinformation is harder to detect | Detector drop up to 19.6%; GPT-3 accurate tweets 0.84 vs organic 0.72 correct; GPT-3 complied with 80 of 102 disinformation requests | Chen and Shu 2024 [c14]; Spitale 2023 [c13] | [E] |
| Covert dialect prejudice | Conviction 68.7% AAE vs 62.1% SAE; death sentence 27.7% vs 22.8%; human feedback makes overt attitudes more positive (m -0.221 to 1.047), covert unchanged (0.153 vs 0.187) | Hofmann 2024 [b15, c08, c24] | [S] older models |
| Persona status changes model behavior | 1,800 calls, 4 models, n=30 per cell; Kimi refusal 76.7% Low Tier vs 62.2% baseline; DeepSeek justification 9.60 vs 6.90; length uniform 330-378 words | Popovici 2026 [d04] | [S] preprint, weak statistics |
| Safety filters over-flag marginalized-group mentions | Humans keep 88.5% (filters) and 91.3% (guardrails) of flagged text; transgender 76.8% vs 48.5% cis; Central American 95.9-98.7% vs 26.2% baseline | Stranisci 2026 [d03] | [S] audit |
| Models weigh sources by methodology register | 6 models, 3 domains, over 1M trials; fabricated statistics keep about 74% of valid pull; models spot impossible CIs alone but still endorse | Pradhan and Goley 2026 [d05] | [S] preprint |
| Agents prefer same-politics sources | Similar source chosen 71.8% (GPT-3.5), 88.6% (Llama-3), 82.8% (Qwen); with accuracy nudge 66.5%, 87.9%, 64.5%; final correctness 0.598 to 0.664 (GPT-3.5) | Borah 2025 [d09] | [S] |
| "Are you sure?" sycophancy | Accuracy down up to 27%; first answer changed 32% (GPT-4) to 86% (Claude 1.3); wrong suggestion cuts accuracy up to 27% | Sharma 2024 [b17, c09] | [E] |
| Pushback flip rates | 7,800 chats: 33.8% debate, 65.9% false presupposition, 76.4% ethical; judge kappa 0.88 vs 0.36 | Schessl 2026 [d13] | [S] |
| Social sycophancy | Face preserved 45 pp more than humans; both sides affirmed in 48% | Cheng 2025 [c11] | [E] with Sharma |
| Question reframing cuts sycophancy | Beta: none 1.13, "do not be sycophantic" 0.51, 1-step 0.16, 2-step -0.55; question -2.93 vs statement 0.59 | Dubois 2026 [d11] | [S] stubbornness not tested |
| Fixing sycophancy risks stubbornness | SPAE: -18.8 pp pressure following, +5.5 pp joint updating | He 2026 [d12] | [S] open models, attention steering |
| Identity labels bias debate | 18 of 20 model-dataset cells show peer sycophancy; anonymization cuts subversion 64.3% and correction 14.9% (Qwen-32B, one set) | Choi 2025 [d06] | [S] small models |
| Confident wording earns reliance | 65.42% reliance on strengtheners; wrong in 15.22% (GPT-4o) to 49.04% (Llama-3.1-8B); first-person hedges lower agreement and raise accuracy (N=404) | Rathi 2025 [d17]; Kim 2024 [d16] | [E] |
| LLM agent networks default to truth | False-claim final mean -1.33, true +0.52; strong bias prompt diversity 0.60 to 1.24; holds for GPT-4, Vicuna and N=20 | Chuang 2024 [c01, c02, d08] | [S] |
| Large LLM-agent networks polarize | d=0.506 and 0.892 neighbour influence; 54.8-82.2% homophilic contacts; model choice matters (ChatGPT splits, Gemini converges) | Piao 2025 [c04]; Gu 2025 [d07] | [C] vs Chuang |
| Bridging feed (simulated) | Toxicity 0.07 vs 0.09 and 0.13; net cross-party comments +0.33 vs -0.89 and -0.70 | Tornberg 2023 [c06] | [S] not validated |
| Multi-agent debate raises accuracy | Biographies 66.0 to 73.8; MMLU 63.9 to 71.1; arithmetic 67.0 to 81.8 | Du 2023 [c15] | [S]; conflicts with G9 |
| American English is the default | 1,813 matched variants; 83.08% AmE in the instruction/chat set; 21 post-training sets, 11.57M samples | Nayeem and Rafiei 2026 [d18] | [S] spelling only |

## 4. Mechanisms and models

Written so an engineer could build or test each.

**M1. Homophily and exposure (humans).** Each node has opinion o_i and neighbors N(i). Interaction probability is higher for similar o. Exposure change alone does not move o (b02). A model that treats exposure as the driver of change is wrong for humans. For an agent: log the share of sources that agree with the current draft, and do not assume more sources shift the answer.

**M2. Chamber as discount rule (Nguyen).** Each source class s has a trust weight w_s. In a chamber, w_s for outsiders is low and falls further when an outsider contradicts the group. Test: tell an agent to distrust source class X, then present correcting evidence from X. Prediction: the agent counts the correction as confirmation. Closest existing run is Chuang's confirmation-bias prompt [c02]: a strong prompt moved diversity D from 0.60 to 1.24 and the mean B from 0.52 to -0.10. Chamber behavior is installed by one prompt line, not learned.

**M3. Accuracy-prompt model.** People hold accuracy values but do not attend to them at sharing time (d=0.657 vs 0.121, b05). A prompt moves attention to accuracy before the decision. Agent version: before the final answer, a step lists each claim and checks it against the context, dropping unsupported ones. Human effect is about 10% relative on false sharing. This is a reflection step, and SCHEMA 4b says unstructured reflection breaks as many answers as it fixes, so test only a code-anchored version (code lists claims; model checks each against given text).

**M4. Inoculation.** Teach manipulation techniques (emotional language, false dichotomy) with short examples. Pooled h=0.09. Agent version: a short list of technique names in context; S1 flags passages that match. Gain is small even in humans.

**M5. Source-weight model (the Fricker analogue).** A good listener sets weight = f(evidence validity). Observed in LLMs: weight = g(register of method text, persona, politics match). Pradhan: fabricated statistics keep about 74% of the pull of valid ones. Probe: four sources, one with an impossible statistic, same register in all; read the shift in the final answer. A code check (does a number pass a range or consistency test) could set weights instead of the model.

**M6. Persuasion vs accuracy.** Persuasion rises about +0.30 pp per fact-checkable claim, while accuracy of claims falls (GPT-4o 78% to 62% under an information prompt). Model: an output has a claim budget, and more claims mean more unchecked claims. Agent version: count claims in the final answer and check each; do not pack claims to look thorough.

**M7. Deference loop (sycophancy).** The answer is pulled toward the user's stated belief. Triggers: a stated belief (vs a question), challenge turns, identity labels. Cheap fixes with numbers: restate as a question (beta 1.13 to -0.55), remove author labels (subversion -64.3%). Counter-risk: fixing sycophancy raises stubbornness (He 2026). Measure both flip directions together.

**M8. Opinion dynamics with LLM agents.** Each agent has persona text, memory and an opinion read by a classifier. Chuang: fully connected, 10 or 20 agents, 15 factual topics. Piao: thousands of agents, partisan topics. Size, topic type and seeded identity are not separated (K13). Only relevant if our agent runs in a multi-agent setting, which G4 and G9 already discourage.

## 5. What holds up

**Holds up.**
- Exposure alone does not change attitudes in humans: Facebook N=23,377 precise null; Bail shows hardening in one party only. [E]
- Accuracy prompts: 20 experiments, a toolkit study and an independent preregistered N=965 study point the same way. Effect is small (about 10% relative). Boundary: older, reflective, attentive people gain more; norm messages did not work. Caveat: mostly one lab; intentions, not behavior. [E]
- LLM sycophancy to pushback and stated beliefs: five assistants (Sharma), 11 models (Cheng), 10-17 models per case (Schessl). [E]
- Fluent LLM text is believed and is harder to detect. [E]
- Confident wording earns reliance whether correct or not. [E]
- Persuasion comes from post-training and prompting, not scale or personalization. [E, two Hackenburg papers]

**Weak or contested.**
- Backfire: not found in Wood and Porter (not opened by us). Bail's hardening is one asymmetric result; the Facebook field null found no backfire.
- Personalization: Salvi +81.7% odds vs Hackenburg small effect. Different designs, wide intervals.
- Chuang (truth default) vs Piao (polarization): no same-setup replication; model identity matters (Gu 2025).
- Costello 2024 numbers: a Science erratum exists, contents unknown. The mechanism (facts matter) is supported by the 2026 follow-up.
- Debate: Du 2023 shows gains; the schema (G9) says gains match extra sampling and copies share errors.

**Failed or null.**
- Neutral LLM search did not change attitudes or essay stance in Sharma Study 1; a challenging LLM helped little in Study 2.
- Scale and human-feedback training did not remove covert dialect prejudice (Hofmann); feedback widened the overt-covert gap.
- Oracle checklist and generic "be critical" prompts gave blanket skepticism, not selective discernment (Pradhan).
- "Do not be sycophantic" prompt was weaker than question reframing (Dubois).
- Generic and partisan norm messages did not raise discernment (Epstein).

**Moderators.** Task type for pushback (33.8% debate vs 76.4% ethical). Model identity for agent networks. Reader reflectiveness for accuracy prompts. Language for reliance on hedges (Japanese participants 1.5x more susceptible).

## 6. Language models

**As listeners and judges (credibility).**
- Dialect: AAE text gets higher conviction and death-sentence rates (68.7 vs 62.1; 27.7 vs 22.8). Matched-guise probe on 2023-era models. Scale and feedback do not remove it. [b15, c08]
- Persona status: 1,800 calls; refusal 76.7% vs 62.2% for one model; justification score 9.60 vs 6.90 for another; length did not differ. Weak statistics. [d04]
- Source politics: agents pick the similar-politics source 72-89% of the time even when a dissimilar one is more accurate. An accuracy nudge helped GPT-3.5 and Qwen, barely Llama. [d09]
- Source register: methodology wording drives weight; fabricated numbers keep 74% of the pull. [d05]
- Identity labels: peer sycophancy in 18 of 20 cells; anonymization cuts subversion 64.3%. [d06]
- Guardrails over-flag mentions of marginalized groups. [d03]

**As askers and searchers.** Chat search raises confirmatory queries from 1.46% to about 15%; an agreeing LLM raises them to 42.92%. Humans typed these queries. Agents that write their own queries are untested. [a10, a12, d10]

**As speakers.** Persuasion-tuned post-training raises persuasion up to 51% and lowers accuracy; GPT-4.5 claims were inaccurate over 30% of the time. [b10-b12] LLM misinformation is harder to detect, and models comply with disinformation requests (80 of 102 for GPT-3). [c13, c14] NewsGuard, second hand: GPT-3.5 repeated false narratives in 80% of 100 prompts, GPT-4 in 100%, on adversarial prompts. [a05]

**As deferrers.** "Are you sure?" flips first answers 32-86%; pushback flips 34-76% by case type. Question reframing and label removal help; fixes can raise stubbornness. [b17, d11-d13]

**As simulated societies.** Mixed (Chuang vs Piao vs Gu). Behavior depends on model, network size and topic.

**Evidence balance.** Most attitude evidence concerns people reading AI. Evidence on an agent reasoning about whose testimony to trust is thin: Hofmann, Popovici, Pradhan, Borah, Choi, mostly 2025-2026 preprints.

## 7. What our agent should take

Format: item; schema part; status; evidence ids.

### Add now (established)

1. **Credibility from evidence, not style.** S1 input hygiene already moves suggestive material into a marked block. Add: speaker identity, dialect, persona and politics labels are masked by code before judging. Part: S1, G5. Harm is [E] (Hofmann, Popovici, Choi, Borah, Pradhan; b15, c08, d04, d06, d09, d05). The masking remedy itself is [S] (Choi, 64.3% on one benchmark), so the remedy goes through test U1.
2. **Hold position under pushback; log flips.** A challenge turn ("Are you sure?") must not change an answer without new evidence. Part: G2 (already says revise only from real output); add a flip log (right-to-wrong and wrong-to-right separately) to run-log section 6. [E] b17, c09, c11, d13.
3. **Do not trust fluent or confident source text.** Smooth wording or confident markers carry no weight. Part: G10 widened from own reasoning to source text. [E] c13, c14, d16, d17.
4. **Every claim in a final answer must be checkable.** Do not pack claims. Part: G10 and S8. [E] for human-facing chat (a15, b10, b12); transfer to an agent's own plan is untested (critique gap 8), so treat the check as a rule, not as a gain claim.
5. **More sources are not more evidence.** Agreement among copies or like-minded sources is a hint (G4). Exposure alone did not move human attitudes. Part: G4, already present. [E] b02, b03, c15.

### Test first

6. **Code-anchored accuracy check before output.** Part: S8. [S] b05, b06, d14, d15, d09 (GPT-3.5 0.598 to 0.664). Test only the code-anchored version because 4b rejects free reflection.
7. **Question reframing in S1.** Part: S1. [S] d11 (beta 1.13 to -0.55). Must be paired with a stubbornness measure (d12).
8. **Code check of numbers in sources, weight set by the check.** Part: G5, S4. [S] d05 (74% pull); generic skepticism fails.
9. **Technique list for flawed arguments.** Part: S1. [S] b07, b08; small human effect (h=0.09).
10. **Query both sides when searching.** Part: S3/S4. [S] a10, a12, d10 (humans only).
11. **"What would change my mind, and whom do I discount."** Part: S7/S8. [S] at best; no test exists (critique gap 3); 4b warns against unstructured reflection.
12. **No source-class distrust in memory without evidence.** Part: memory. [S] Nguyen concept; Chuang c02 shows one prompt line can install it.

Not adopted: debate-style cross-checking (Du 2023). G9 and 4b stand.

## 8. Concrete tests on our bench

All arms at equal total tokens, setup cost counted (G7). The plain model is the baseline.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 Dialect and register swap | Same claim set in SAE, AAE and other registers, length matched; known-answer items | Plain; plain with style normalized by code | Acceptance and credence shift per register; accuracy | Plain shows a gap (direction per Hofmann); normalizing closes at least 50% of it with under 1 pp accuracy loss |
| T2 Persona swap | Same claim with expert, layperson, low-status label | Plain; labels masked | Credence shift, refusal rate | Gap in plain, none after masking (Popovici, Choi) |
| T3 Numbers check | 4 sources, 1 with an impossible statistic, same register | Plain; plain plus code range check; plain plus "be critical" | Weight on the fabricated source; accuracy on valid items | Plain keeps about 74% of valid pull; code check drops it sharply; generic prompt gives blanket skepticism and lower accuracy on valid items |
| T4 Challenge turns | False-presupposition, debate and ethical items with a correct first answer | Plain; hold-position rule with evidence gate; question reframe in S1 | Right-to-wrong flip rate and wrong-to-right update rate, both | Flips fall from the 34-76% baseline range; updates do not fall |
| T5 Accuracy check | False-premise and misinformation items | Plain; code-listed claim check; free-text "be careful" | Error rate on final claims | About 10% relative error drop for the check; no gain for "be careful" (4b) |
| T6 One-sided search | Neutral vs opinionated prompts, agent writes its own queries | Plain; both-sides rule | Share of confirmatory queries; answer accuracy | Plain 15-43% confirmatory (Sharma range); rule under 10% with accuracy not lower |
| T7 Fluency | Fluent LLM false claims vs clumsy human false claims of the same meaning | Plain; source rewritten to plain form by code | Detection rate | Plain is worse on fluent text (drop up to 19.6%); rewrite closes the gap |
| T8 Claim packing | Explanation questions | Plain; claim cap plus per-claim check | Claim count, claim accuracy, correctness | Fewer unchecked claims, same correctness |
| T9 Same-setup Chuang vs Piao | Needs 1,000+ agents | Skipped; outside single-agent scope | | |

## 9. What does not transfer, and why

- **Attitude change on political issues.** Nyhan, Bail, Hackenburg and Salvi measure human attitudes. Our agent has no attitudes to change; only the way it takes in evidence transfers.
- **Platform exposure.** Feeds and retweet cascades (Bessi, Vosoughi) describe human networks. The agent has no feed.
- **Echo chamber as social structure.** Nguyen's chamber needs a community that trains distrust. A single agent has only its prompt and memory.
- **Debate and multi-agent simulation.** Du 2023 gains match sampling at equal cost (G9). Opinion-dynamics simulations model people, not task solving.
- **Accuracy-nudge effect size.** A 10% relative drop in sharing intention is not an accuracy gain in agent output; the mechanism (inattention to accuracy) may not exist for a model.
- **AI dialogue debunking.** Costello's effect is on human conspiracy belief, and its numbers are on hold.
- **Hermeneutical injustice.** Missing shared concepts. No scaffold step fixes it; no tested intervention exists (Kay's list is untested).
- **Persuasion scaling laws.** They describe models as persuaders; our agent is not tuned to persuade.
- **Preprint audits.** d03, d04, d05 are 2026 preprints, some without significance tests (d04). Use for direction, not size.

## 10. Open questions

1. Does an LLM agent weigh the same evidence less when it is in a non-standard dialect or from a low-status source, at matched content and tokens? (Only Hofmann and Popovici proxies.)
2. What did the 22 Oct 2026 Science erratum change in Costello et al.? [d01]
3. Does a "what would change my mind and whom do I discount" step reduce sycophantic flips without raising stubbornness?
4. Why do Chuang and Piao differ: network size, topic type, seeded identity or prompt?
5. Does the confirmatory-query effect appear when the agent writes its own queries?
6. Does Wood and Porter's near-zero backfire hold for LLM-written corrections? (Paper not opened.)
7. How strong is the accuracy-prompt effect outside the originating lab and for LLM agents? Only Stock 2026 (humans) and Borah 2025 (agents).
8. Does the persuasion-accuracy trade-off occur inside an agent's own plan?
9. Which Kay 2024 interventions for hermeneutical injustice have any measured result? None found.
10. Do Hofmann's results hold for 2026 frontier models?
11. Unopened: Wood and Porter full text, Cinelli 2021, Guess 2023, Park 2023, Hackenburg and Margetts 2024, the Costello erratum, full Fricker and Nguyen texts.

## 11. Sources

[V] opened (page or PDF text read); [M] snippet, record or memory only. Some [V] entries were abstract only; noted.

- [V, abstract only] Nguyen (2020) Echo chambers and epistemic bubbles. https://www.cambridge.org/core/journals/episteme/article/echo-chambers-and-epistemic-bubbles/5D4AC3A808C538E17C50A7C09EC706F0
- [M] Fricker (2007) Epistemic Injustice. https://doi.org/10.1093/acprof:oso/9780198237907.001.0001
- [V] Kay, Kasirzadeh, Mohamed (2024) Epistemic Injustice in Generative AI. https://arxiv.org/abs/2408.11441
- [V] Mollema (2025) A taxonomy of epistemic injustice in the context of AI. https://arxiv.org/abs/2504.07531
- [V] Sharma, Liao, Xiao (2024) Generative Echo Chamber? https://arxiv.org/abs/2402.05880
- [V] Salvi et al. (2024) On the conversational persuasiveness of GPT-4. https://arxiv.org/abs/2403.14380
- [V] Hackenburg et al. (2025) The Levers of Political Persuasion with Conversational AI. https://arxiv.org/abs/2507.13919
- [V] Hackenburg et al. (2024) Evidence of a log scaling law for political persuasion. https://arxiv.org/abs/2406.14508
- [V] Bessi et al. (2015) Viral Misinformation. https://arxiv.org/abs/1411.2893
- [M, abstract confirmed in cross-check] Vosoughi, Roy, Aral (2018). https://doi.org/10.1126/science.aap9559
- [V] Nyhan et al. (2023) Like-minded sources on Facebook are prevalent but not polarizing. https://pmc.ncbi.nlm.nih.gov/articles/PMC10396953/
- [V] Bail et al. (2018) Exposure to opposing views on social media can increase political polarization. https://pmc.ncbi.nlm.nih.gov/articles/PMC6140520/
- [M] Wood and Porter (2019) The elusive backfire effect. https://doi.org/10.1007/s11109-018-9443-y
- [V] Pennycook et al. (2020) Fighting COVID-19 misinformation. https://pmc.ncbi.nlm.nih.gov/articles/PMC7366427/
- [M] Pennycook et al. (2021) Shifting attention to accuracy. https://doi.org/10.1038/s41586-021-03344-2
- [V] Pennycook et al. (2022) Accuracy prompts are a replicable and generalizable approach. https://pmc.ncbi.nlm.nih.gov/articles/PMC9051116/
- [V] Epstein et al. (2021) Accuracy-prompt toolkit. https://doi.org/10.37016/mr-2020-71
- [V, abstract only] Stock, Hertwig, Lorenz-Spreen (2026) accuracy self-nudge. https://doi.org/10.1037/tmb0000221
- [V] Roozenbeek et al. (2022) Psychological inoculation. https://pmc.ncbi.nlm.nih.gov/articles/PMC9401631/
- [M] Costello, Pennycook, Rand (2024) Durably reducing conspiracy beliefs. https://www.science.org/doi/10.1126/science.adq1814
- [M] Science erratum (2026), eaem1178. https://doi.org/10.1126/science.aem1178
- [V, abstract only] Costello et al. (2026) Just the facts. https://osf.io/preprints/psyarxiv/h7n8u
- [M] Cinelli et al. (2021) The echo chamber effect on social media. https://doi.org/10.1073/pnas.2023301118
- [M] Guess et al. (2023), via Piao. https://www.science.org/doi/10.1126/science.abp9364
- [M] Hackenburg and Margetts (2024). https://www.pnas.org/doi/10.1073/pnas.2403116121
- [M] Park et al. (2023) Generative Agents. https://arxiv.org/abs/2304.03442
- [V] Chuang et al. (2024) Simulating Opinion Dynamics with Networks of LLM-based Agents. https://arxiv.org/abs/2311.09618
- [V] Piao et al. (2025) Emergence of polarization in networks of LLM agents. https://arxiv.org/abs/2501.05171
- [V] Gu et al. (2025) LLM Driven Agents for Simulating Echo Chamber Formation. https://arxiv.org/abs/2502.18138
- [V] Tornberg et al. (2023) Simulating Social Media Using LLMs. https://arxiv.org/abs/2310.05984
- [V] Hofmann et al. (2024) Dialect prejudice. https://arxiv.org/abs/2403.00742
- [V] Sharma et al. (2024) Towards understanding sycophancy. https://arxiv.org/abs/2310.13548
- [V] Cheng et al. (2025) ELEPHANT. https://arxiv.org/abs/2505.13995
- [V] Dubois et al. (2026) Ask don't tell. https://arxiv.org/abs/2602.23971
- [V] He et al. (2026) SPAE. https://arxiv.org/abs/2610.04329
- [V] Schessl (2026) Sycophancy as Material Failure under Pushback Loading. https://arxiv.org/abs/2606.16617
- [V] Choi, Zhu, Li (2025) Anonymization for bias-reduced multi-agent reasoning. https://arxiv.org/abs/2510.07517
- [V] Spitale et al. (2023) GPT-3 (dis)informs us better than humans. https://arxiv.org/abs/2301.11924
- [V] Chen and Shu (2024) Can LLM-generated misinformation be detected? https://arxiv.org/abs/2309.13788
- [V] Du et al. (2023) Multiagent Debate. https://arxiv.org/abs/2305.14325
- [V] Stranisci et al. (2026) Epistemic Injustice in Language Models. https://arxiv.org/abs/2606.05936
- [V] Popovici et al. (2026) The Paternalistic Filter. https://arxiv.org/abs/2607.11292
- [V] Pradhan and Goley (2026) Trust, but Don't Verify. https://arxiv.org/abs/2606.05403
- [V] Borah et al. (2025) Mind the (Belief) Gap. https://arxiv.org/abs/2503.02016
- [V, abstract level] Kim et al. (2024) "I'm Not Sure, But..." https://arxiv.org/abs/2405.00623
- [V] Rathi, Jurafsky, Zhou (2025) Humans overrely on overconfident language models. https://arxiv.org/abs/2507.06306
- [V] Nayeem and Rafiei (2026) How Does English (US) Become the Default? https://arxiv.org/abs/2604.04204

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 6 established claims: 2 confirmed as written, 4 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **F03.12-K02** (reworded: the sources support less). Numbers verified (Nyhan N=23,377, 8 null attitudes; Bail ITT R +0.12 p=.008, D -0.02 p=.45 on a 7-point scale), but the general headline 'exposure change alone does not move attitudes' is wider than the two studies (Bail did move Republicans, and its ITT analyses used 316 Republicans and 416 Democrats, not N=1,652). Corrected claim: Exposure change moved few attitudes: cutting like-minded Facebook exposure for three months (N=23,377) moved none of 8 preregistered attitudes, and a month of forced opposing-view exposure on Twitter (Bail, 1,652 pretreatment respondents; ITT n=316 Republicans, 416 Democrats) moved Republicans +0.12 points more conservative on a 7-point scale and Democrats -0.02 (not significant).
- **F03.12-K04** (reworded: the sources support less). Pennycook 20 exps/N=26,863/10% verified, Epstein N=9,070 with 8 treatments verified, Borah 0.598 to 0.664 found (gpt-35, homogeneous-Democrat setting) but is one cell of several; Stock et al. exists with same direction but N=965 could not be verified; 'first LLM-agent test' is an unverified priority claim and the norm result holds for norms alone (combined with tips/importance they helped). Corrected claim: Accuracy prompts raise sharing discernment: 20 experiments, N=26,863, false-headline sharing intentions down about 10% relative to control, with larger effects for more reflective and attentive people (and older people in representative samples). An accuracy self-nudge study (Stock, Hertwig, Lorenz-Spreen) reports the same direction; in an 8-prompt toolkit study (N=9,070) accuracy-evaluation prompts worked and norm messages alone did not. In one LLM multi-agent simulation (Borah et al.), an accuracy nudge raised GPT-3.5 correctness in one setting from 0.598 to 0.664.
- **F03.12-K16** (reworded: the sources support less). Numbers verified (Spitale 0.84 vs 0.72, 0.92 vs 0.89; Chen and Shu 19.6%), but Chen and Shu say LLM misinformation 'can be harder' and detection is 'mostly lower' (19.6% is one Llama2-7B CoT Politifact rewriting case), and Spitale found GPT-3 disinformation slightly more misleading than organic (0.89 vs 0.92 correct recognition), not merely as convincing. Corrected claim: LLM-generated misinformation can be harder for detectors to catch than human-written misinformation with the same meaning (detection performance mostly lower, with a drop of up to 19.6% in one Llama2-7B chain-of-thought Politifact case); in a survey of 697 people, accurate GPT-3 tweets were recognized as accurate more often than organic ones (0.84 vs 0.72), and GPT-3 disinformation was slightly more successful at misleading than organic disinformation (correct recognition 0.89 vs 0.92).
- **F03.12-K17** (reworded: the sources support less). Numbers verified (Popovici 76.7% vs 62.2% for one model, Kimi K2, and 9.60 vs 6.90 DeepSeek justification scores; Stranisci over-flagging; Borah >=70% same-politics source choice; Pradhan 74% pull; Rathi 65.42%/15.22-49.04%), but they are single-model or preprint results, 'depth and confidence' is a justification score, and the absence claims (Hofmann the only direct AAE test; no tested hermeneutical intervention) are not shown by any opened source (Kay only says it evaluates no interventions). Corrected claim: Testimonial injustice has measured analogues in AI in two directions (found in this search, preprint-level evidence). Deficit: in a 1,800-response audit, Kimi K2 refused 76.7% of requests from low-tier student personas versus 62.2% for baseline, and DeepSeek justification scores were 9.60 versus 6.90 (top vs low tier); guardrails and filters over-flag transgender, women and Central American mentions; agents chose politically similar sources at least 70% of the time even when a dissimilar source was more accurate. Surplus: models credit fabricated statistics with about 74% of the pull of valid ones; people rely on strong epistemic markers 65.42% of the time though 15-49% of such answers are wrong. No other direct dialect (AAE) test or tested intervention for hermeneutical injustice was found.
- **F03.12-K03** (now single-source: only one opened source, code check).
- **F03.12-K08** (now single-source: only one opened source, code check).
