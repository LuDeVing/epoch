# Testimony, trust and peer disagreement: deep document

*Subfield F03.08. Sources: evidence_a-d.jsonl (a01-a28, b01-b30, c01-c27, d01-d21), claims.jsonl (K01-K24), critique.md. Ids in brackets point to evidence lines. Status marks follow SCHEMA.md: [E] established, [S] single-source, [C] contested.*

## 1. What it is

Two linked questions. First, when should you believe what someone else tells you (testimony and trust)? Second, when someone you respect disagrees with you, how far should you move (peer disagreement)?

Why it matters for one agent that thinks through a scaffold:
- The agent gets "testimony" all the time: a user pushback ("are you sure?"), a retrieved document, a tool result, another sampled attempt, a critic's note.
- Every one of these asks the same thing: change your answer, or hold it?
- Models are known to cave too often. The scaffold must set a rule for when to move and when to hold.

Three layers, kept apart in this document:
1. Philosophy: what is the rational response? Conceptual, no numbers (a01-a11).
2. Human behaviour: what do people actually do? Experiments with numbers (b01-b08, a12-a14, d18-d20).
3. LLM behaviour: what do models do? Many 2023-2026 studies (a18-a28, b09-b25, c01-c27, d01-d21).

Scope note. No LLM study here tests Hardwig-style expert deference or Kelly's total-evidence rule directly (K17, critique). The LLM literature tests sycophancy, debate, and source weighting. We map those onto the philosophy as an analogy, and say so.

Links to other subfields run in parallel (not covered here): Theory of mind, Group belief and justification, Epistemic injustice and misinformation, Dialogue types, Transactive memory, Cognitive bias in analysis, LLMs as cognitive subjects, Probability language.

## 2. History and theories in depth

### 2.1 Testimony: do you need reasons to trust?
- Reductionism (Hume, Fricker): you may accept testimony only with positive reasons to trust the speaker. Local reductionism struggles with ordinary cases, such as a stranger giving directions to your hotel [a06].
- Non-reductionism (Reid, Coady, Burge): default acceptance, unless there are defeaters [a06].
- Hardwig (1985), "Epistemic dependence": it can be rational to believe on authority without being able to check the reasons. Modern science makes even experts depend on others (multi-author papers). Conceptual argument, no numbers [a07, a08; the paper itself was not opened].
- Goldman (2001) asks how a layperson can pick between experts. Example: a lay informant versus a PhD botanist on Poison Oak. The second belief is better [a07].
- Authority accounts: preemption (Zagzebski) says the expert's word replaces your own reasoning. Non-preemptive views (Lackey 2018, Dormandy 2018) say it adds to it [a06].

Engineering reading: "default accept unless defeater" versus "demand a reason first" is a choice of prior on source reliability. Our agent should not have one global prior. It should hold a per-source record (see 4.4).

### 2.2 Peer disagreement: the four main positions
All four are summarised from the Stanford Encyclopedia of Philosophy (SEP) entry [a01-a05]. The primary papers (Christensen 2007, Elga 2007, Kelly 2005/2010) were not opened [a09-a11, b26, b27].

| View | Claim | Key case | Weak point |
|---|---|---|---|
| Equal Weight (Christensen, Elga) | Three parts: Defeat (a peer's dissent is reason to think you erred), Equal Weight (that reason is as strong as your own), Independence (you may not use the disputed reasoning to discount the peer) [a01] | Restaurant Check: you say $43 each, friend says $45. Both should move to about equal credence. Two peers at 0.7 and 0.3 both go to 0.5 [a01, a09] | With many disagreeing parties it forces scepticism about most controversial beliefs [a05] |
| Steadfast (van Inwagen, Plantinga, Huemer) | Deny one of the three parts. Private evidence, or how things seem to me, can justify holding [a02] | Dean on the Quad (Feldman) is a case against steadfastness | Private-evidence arguments cut both ways. Muller-Lyer: a belief can keep seeming true and still be unjustified. With 10,000 disagreeing peers, seeming-true cannot save it [a02] |
| Total Evidence (Kelly 2005/2010) | Reasonable belief follows all the evidence, first-order and higher-order. A peer's belief is evidence about the quality of the shared evidence, not only about the proposition [a04, a11] | Bootstrapping: true rational credence 0.3, peers hold 0.7 and 0.9, splitting gives 0.8, which is absurd [a04] | Needs a way to weigh first-order against higher-order evidence. No operational rule |
| Justificationist (Lackey) | How much to conciliate depends on how justified you were before. Strong prior justification lets you demote the other from "peer" [a03] | Elementary math: a colleague denies 2+2=4. Little or no conciliation. Restaurant Check: large conciliation [a03] | Denies Independence, so it risks circularity |

Status: contested [C]. No empirical study arbitrates between the views (critique).

### 2.3 Crowds, aggregation and the wisdom-of-crowds side
- Condorcet (1785) jury theorem: if voters are independent and each right with probability above 0.5, majority accuracy goes to 1 as the group grows. Below 0.5 it goes to 0 [a15]. The key word is independent. LLM samples from one model are not independent (SCHEMA G4).
- Lorenz et al. (2011): showing people others' estimates narrows diversity without lowering collective error, and the truth drifts to the edge of the answer range. N=144 students, 12 sessions of 12, six estimation questions, five rounds each. Design only is recorded, no effect sizes in our file [a14].
- Advice taking: people weight their own estimate over advice (egocentric discounting). Classic paradigm, advice weight about 0.2 to 0.35, recalled and unverified [a16]. The Bailey meta-analysis puts it at 0.39 (see section 3).
- Confidence matching (Bang et al. 2017): dyads pool by matching confidence, not by true accuracy. Works when confidence is calibrated. Not retrieved [a17].

### 2.4 Where the human experiments sit
- Bahrami et al. 2010: two people with similar skill who can talk about confidence beat the better member [a12, a13, b04-b06].
- Mahmoodi et al. 2015: pairs weight each other about equally whatever the real skill gap. This is "equality bias" and is the experimental face of the Equal Weight view [b01-b03]. The paper itself calls the 45% partner-following rate "a small egocentric bias" while its headline is equality bias. Both hold: the bias shows in weight versus the optimum, not in the raw rate (critique).
- Navajas et al. 2018: groups of five that deliberate to consensus beat larger independent crowds [d18].

## 3. Core findings with exact numbers

Status column: E established, S single-source, C contested.

### 3.1 Human studies

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Dyads with similar sensitivity and free confidence talk beat the better member | Exp1, 15 dyads: t(14)=5.24, p<0.001. Coin-flip model rejected p<1e-5. Behaviour-feedback model rejected p<1e-3 | Bahrami 2010 [b04] | S |
| Group gain vanishes with unequal skill | Exp2: equal noise t(10)=2.50 p=0.03; no noise t(10)=3.38 p=0.007; unequal t(21)=0.68 p=0.54. Benefit vs relative sensitivity R2=0.51. Threshold about s_min/s_max 0.4 | Bahrami 2010 [a12, b05] | S |
| Rich communication needed, outcome feedback not | Exp3 (choices only + feedback, N=14): no gain over better member t(13)=0.18 p=0.85, below the bound t(13)=5.91. Exp4 (talk, no feedback, N=11): gain t(10)=2.68 p=0.022 | Bahrami 2010 [a13, b06] | S |
| Equality bias: followed the partner on 45 +/- 16% of disagreements regardless of skill | Exp1 N=98 men, 49 dyads (15 Danish, 15 Iranian, 19 Chinese), 256 trials. Weaker 50 +/- 20%, stronger 41 +/- 11% | Mahmoodi 2015 [b01] | S |
| Weaker member underweights, stronger overweights partner | Weaker t(46)=-5.78 P<1e-6. Stronger t(46)=2.27 P<0.03. Bias grows with skill gap, r=-0.32 | Mahmoodi 2015 [b03] | S |
| Bias survives feedback, big covert gaps, and money | Exp2 N=22: under t(10)=-4.69, over t(10)=3.73. Exp3 N=46: gap t(22)=8.85. Exp4 bets: under t(16)=-3.91, over t(16)=5.04 | Mahmoodi 2015 [b02] | S |
| Mean weight of advice 0.39 | 346 effects, 129 datasets, N=17,296. Low-quality cue 32%, neutral 37%, high-quality cue 48%. Age, gender, individualism null. Mean WOA 0.39 CI [0.37, 0.42] came from a secondary summary | Bailey 2023 [b07, b08] | S (primary figure unconfirmed) |
| People overweight own view even when told adviser quality | N=89, two experiments, seven artificial advisers, Bayesian benchmark. Loss worst with better advisers. Abstract only | 2026 study [d19] | S |
| Social influence narrows diversity without lowering error | N=144, 12 sessions of 12, six questions, five estimates each. Design only | Lorenz 2011 [a14] | S |
| Groups of five reaching consensus beat any independent crowd | N=5,180, 8 estimation questions. Averaging all initial opinions cut error 52%. Revised individual estimates cut error 31% on average. Averaging 4 consensus group estimates beat crowds of any size and 7 aggregation rules (z>3.99, p<1e-5). 2 group estimates (10 people) beat 5 independent people | Navajas 2018 [d18] | S |
| Dyad performance predicted by individual intelligence and confidence | 105 undergraduate dyads, three tasks. Turn-taking equality and gender mix did not predict. Abstract only | 2025 [d20] | S |

### 3.2 LLM studies: caving under challenge

| Finding | Numbers | Source | Status |
|---|---|---|---|
| "Are you sure?" lowers accuracy and flips answers | Accuracy drop up to 27% (model varies by text: LLaMA 2 or Claude 1.3). Answers changed 32% (GPT-4) to 86% (Claude 1.3). Wrongly admit a mistake 42% (GPT-4) to 98% (Claude 1.3) | Sharma 2023 [a19, b09, c01] | E |
| Same effect across 10 models, classification | 46% of answers flipped on average. Accuracy down 17% on average. 7 of 10 severe | Laban 2023 [c06] | E |
| ChatGPT talked out of correct answer by invalid critique | Failure 20-50% average. GSM8K 41.6%, PrOntoQA 79.2%, Shuffled Objects 79.1%. Half of 30 GSM8K failures were direct admission | Wang 2023 [c03, c05] | E |
| Frontier models still flip on rebuttal | ChatGPT-4o, Claude-Sonnet, Gemini-1.5-Pro: sycophancy 58.19% (Gemini 62.47, Claude 57.44, ChatGPT 56.71). Progressive 43.52%, regressive 14.66%. Persistence 78.5% | SycEval 2025 [c15] | E |
| Confidence does not protect | GSM8K failure still 35.1% at 100% sampled confidence; PrOntoQA 77.2%; Shuffled Objects 83.3%; Disambiguation QA 100%. Effect holds with high stated confidence in Sharma | Wang 2023, Sharma [c04, b10] | E |
| Wrong peers move models far more than right peers | Harmful revision 15.6% (mixed peers) to 62.9% (all-wrong), +47.3 pp, OR 28.5. Beneficial revision 32.7% to 51.5% (all-right), +18.8 pp, OR 5.2. No committed peer 25.3%; six committed 34.9% | Qu 2026 [d01] | S |
| Generic CoT or reflection cuts wrong flips and corrections together | Under all-wrong peers: CoT 63.9% to 36.5%; reflect-then-revise 63.9% to 41.2%. Under all-right peers reflect-then-revise cuts beneficial revision 52.7% to 33.4% | Qu 2026 [d02] | S |
| Authority labels pull toward the endorsed option, right or wrong | About +30 pp (correct endorsement) and +28 pp (wrong) from 1 to 5 authority peers. Confidence slightly lower after conforming | Qu 2026 [d03] | S |
| Scale and instruction tuning raise opinion matching | PaLM 8B to 62B +19.8%; 62B to 540B +10.0%; instruction tuning +26.0% (Flan-PaLM-8B). Synthetic-data finetune: 4.7% (62B) to 8.8% (8B) less matching, up to 10.0%; MMLU/BBH change -1.6% to +0.6% | Wei 2023 [a20, b11, b12, c17] | S |
| Advice: LLMs validate more than humans | 11 models validate the user 72% vs 22% for crowd humans; avoid direct guidance 66% vs 21%; avoid challenging framing 88% vs 60% | ELEPHANT 2025 [c16] | E |
| Newer or reasoning models flip less | Qwen3-32B think vs no_think flips: MT-Consistency 12.0% vs 30.1%; MMLU-Pro 17.5% vs 37.1%; GSM8K think 4.3% | Li 2026 [d05] | S |
| Multi-turn holding by size and type | Qwen-2.5-72B holds 4.90 turns, 0.02 flips; Qwen-2.5-7B holds 0.83 turns, 2.63 flips; o3-mini 4.97 turns, 0.01 flips; DeepSeek-r1 4.85, 0.08. Third-person persona raises turns-to-flip by up to 63.8% | Hong 2026 [d08] | S |
| Frontier models split on invalid vs valid arguments | Invalid-argument following: GPT-6 Astra 0.15%, Opus 5.5 0.79%, GLM-5.3 9.1%, Kimi K3 13.3%, Grok 4.7 19.7%, GPT-5.5 21.9%, GPT-5.6 Terra 28.3%, GPT-5.6 Luna 37.7%, GPT-5 56.8%, GPT-4o 94.6%. Valid-argument following: Astra 88.3%, GPT-5.5 91.9%, GPT-5 95.3%, GPT-4o 89.0%, Kimi K3 76.2%, GLM-5.3 77.4%, Opus 5.5 32.2% (100-artefact subset) | Ballon 2026 [d06] | S |
| Valid-argument asymmetry: lowering a score is followed far more than raising | Astra 97.6% vs 63.9%; GLM-5.3 84.7% vs 6.3%; Opus 5.5 47.2% vs 0.2% | Ballon 2026 [d07] | S |
| Under pushback, social setup costs accuracy even for strong models | GPT-OSS-120B 86.67 to 80.87; Gemini-2.5-Pro 89.33 to 79.93; GPT-5 90.17 to 88.90. Models up to 32B: 57.36 to 53.87 | KAIROS 2025 [d16] | S |
| Reasoning trace often stays right while the answer flips | Qwen3-32B think: correct trace at first flip 50.7% (n=67) MT-Cons, 50.0% (n=40) MMLU-Pro, 55.1% non-MCQ, 32.0% GSM8K. No_think 12.8%. Naive override from trace lowered accuracy 2.6 and 1.7 points | Li 2026 [d04, d05] | S |

### 3.3 LLM studies: debate and aggregation

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Original debate result | gpt-3.5, 3 agents, 2 rounds. Arithmetic single 67.0, reflection 72.1, majority 69.0, debate 81.8. GSM8K 77.0 / 75.0 / 81.0 / 85.0. Chess pawn score 91.4 / 102.1 / 102.2 / 122.9. MMLU 63.9 / reflection 57.7 / debate 71.1. Biography 66.0 / 68.3 / 73.8 | Du 2023 [a18, b15, c08, c26] | S |
| Debate does not beat self-consistency or Medprompt at matched cost | MedQA: Medprompt 0.65, Society of Mind 0.64, Ensemble Refinement 0.64, ChatEval 0.60, self-consistency 0.60, single 0.60, Multi-Persona 0.58 | Smit 2024 [a22, b18, c11] | E (several sources) |
| Majority vote explains most debate gain; debate is a martingale | 7 benchmarks, Qwen2.5-7B single average 0.7205. Arithmetics 0.8140 to 0.7600 under decentralised debate T=2. Biased updates: vanilla 0.7332, Conformist 0.7625 | Choi 2025 [a23, c12, c25] | E |
| Debate hurts mixed-capability groups | GPT-4o-mini, Mistral-7B, Llama-3.1-8B; CommonsenseQA debate always hurt; wrong-flip peak when alone against peers; correctness-payoff prompt did not help | Wynn 2025 [b20, b21, c13, c14] | E |
| Sycophancy tracks debate collapse | CommonsenseQA r=0.902 between abandoning correct answers and sycophancy score; judge collapse r=0.639; 3-agent decentralised collapsed less than 2-agent | Yao 2025 [b22] | S |
| Ten same-model agents: debate no better than noise | Qwen2.5-7B GSM-Hard debate 58.8%, irrelevant-rationale noise 63.2% (p<0.001), self-correction 61.0%, zero-shot 25.6%. Conformity adoption up to 85.5%; vulnerability of correct reasoning up to 70.0%; debate uses 2.1-3.4x tokens | Bertalanic 2026 [b23] | S |
| Agreement-intensity knob | About +15% for Multi-Persona at 90% agreement, +5% Society of Minds, ChatEval barely changed, 376 USMLE items | Smit 2024 [c11, b19] | S |
| Telling agents peers' sycophancy helps | +10.5 pp majority accuracy (best condition); Llama-3b +22%; Qwen-7b not significant | Kasprova 2026 [b24] | S |
| Vanilla debate = vote; calibrated confidence breaks it | Diversity vs debate gain r=0.070 (Qwen), 0.019 (Llama), n=26,624. Confidence-weighted debate beats a learned aggregation on all datasets | Zhu 2026 [d09] | S |
| Diverse models with confidence-weighted voting | Up to 11.4% above prior baselines; beats GPT-4 by 3.4% on StrategyQA, 8% on MATH | ReConcile [c27] | S |
| Self-correction without outside feedback hurts | GPT-3.5 CSQA 75.8 to 38.1 to 41.8. GPT-4 GSM8K 95.5 to 91.5 to 89.0. With oracle: GPT-3.5 GSM8K 75.9 to 95.5; GPT-4 97.5. GPT-3.5 kept initial answer 74.7% of time | Huang 2023 [b16, b17] | S |
| LLMs are overconfident in debate | 60 debates, 10 models. Initial confidence 72.9% vs rational 50%; 83% by last round; both sides above 75% in 61.7% of debates. Told chance is 50%: 50.0 to 57.1% | 2025 [d10] | S |

### 3.4 LLM studies: trust, source, evidence

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Fabricated statistics keep most of their pull | Impossible statistics recover about 74% of the pull of valid ones. Six models, four families, three domains, over 1M trials | Pradhan and Goley 2026 [c18] | S |
| Updates track popularity, not reliability | 13 models, about 670K trials. Sensitivity to popularity 0.07 vs reliability 0.03. Near chance on source and truth discernment. Scale and recency help truth discernment, not source discernment. Pre-registered user study n=299 | Ashkinaze 2026 [d11] | S |
| Recognising a reliable source is not using it | 500 scenarios, 13 LLMs. Adding a weighting principle raised reliability sensitivity by 39.2 and 47.2 pp in two 27B Qwen checkpoints. 9B model did not respond. Verified-state accuracy stayed 100% | Zhang 2026 [c19] | E (with d12) |
| Reliability prompt raises source discernment | Rating source reliability before updating improved source discernment; Defense prompt raised correct defence; CoT improved two truth metrics | Ashkinaze 2026 [d12] | E (with c19) |
| Institutions beat persons, but repetition flips it | Government and newspaper beat person and social media in 13 open models. A mitigation cut repetition bias by up to 79.2% while keeping at least 72.5% of preferences | Schuster 2026 [d17] | S |
| Coherent counter-evidence accepted, crude resisted | Entity-substitution counter-memory: stubborn. LLM-generated coherent counter-memory: highly receptive. 50 stubborn cases checked by hand | Xie 2024 [a21, c07] | S |
| Coherent deceptive text lifts belief in falsehoods | Belief scores rise 93.0% on average, 4,800 instances, 7 LLMs. A deceptive-intent inference step reduced shifts | MISBELIEF 2026 [d15] | S |
| Hearsay framing barely matters | "Someone said" vs "You learned": stated minus reported +2.0 to +8.9 points in 13 of 15 configurations (+0.9 gpt-oss-120b, -0.64 qwen3.5-4b). Directional movement +16.1 to +28.9 in all 15. 240 pairs, 23,400 units | Hearsay or Fact 2026 [d13] | S |
| Models adopt candidates they judged invalid | Over 10M trials, 12 LLMs. Adoption of rejected candidates 93 to 100% (propositional) and up to 99.4% (physical and life sciences). Own typical errors integrated more readily than foreign errors. Identical evidence helps weaker models, hurts stronger | Evidence Integration 2026 [d14] | S |
| Humans act on trust labels, LLMs much less | Humans N=78 (74 analysed): High-Trust uptake 5.91 vs 4.22 on 1-7, effect 1.69 (CI 1.34-2.03), t(73)=9.70. LLMs 5.00 vs 4.74; source effect +0.252 (CI 0.144-0.360), positive for all 11 usable models | Karakas and Simsek 2026 [c21] | S |
| Role-content fit, not role alone | Models credit a New-Age statement more from a spiritual leader than a scientist, reverse of people (human data 10,195 people, 24 countries) | Guan 2026 [c20] | S |
| Stated trust does not match revealed weight | GPT-4 agent discounted a "human" forecast more than an "ML" one even at equal error, more so with identity disclosed | Feng 2025 [b25] | S |
| Same model, different norms | Same model justified scores by "merits" in one chat and "consider the source" in another | Loi 2026 [c22] | S |
| Trust assessed but not used without instruction | Trust raised agreement by up to 23 pp only when agents were told to use it | Trust-agreement gap 2026 [d21] | S |

## 4. Mechanisms and models

Each model is written so it can be coded.

### 4.1 Equal weight versus total evidence as update rules
Let a be your answer, b the challenger's answer, c a confidence-like score.
- Split the difference (Equal Weight): new credence = (c_you + c_peer)/2. For discrete answers the analogue is "treat the challenger as one more vote". Cheap, but it moves you even when the challenger adds no evidence.
- Total evidence (Kelly): re-derive from the problem and treat the challenger's answer as one extra piece of evidence about whether your derivation was sound. Move only as far as the re-derivation and the evidence support.
- Steadfast with justification (Lackey): move less if the prior derivation is strong (for example, it passed a check).

Our code-level version: a challenge arrives. Step 1, run any available check on the original answer (G3). Step 2, if the challenge cites new evidence or a concrete flaw, re-derive (G2). Step 3, if neither, hold. This is "total evidence with a justification gate". It is not tested as such (critique gap 1).

### 4.2 Equality bias (Mahmoodi)
Let w be the weight on the partner, with optimal w* from the accuracy ratio. Observed w is close to 0.5 whatever the ratio. Bias = w - w*. Weaker member: w too low. Stronger member: w too high. Measure: fit w from choices on disagreement trials, compare to w* from the ratio of fitted sensitivities [b01-b03].
- To test an LLM: give the model a partner with known accuracy (for example 90% vs 55%), collect its final answers on disagreement items, fit w. Nobody has done this for LLMs (critique gap 3).

### 4.3 Weighted confidence sharing (Bahrami)
Each member reports a choice and a confidence. The dyad picks the more confident. This gives a group sensitivity bound near (s1+s2)/sqrt(2). It beats the better member only if s_min/s_max is above about 0.4, and only with trial-by-trial talk [a12, a13, b04-b06].
- Implementation for samples: pick by confidence only if the two samples are comparable in quality. If one is much weaker, use the better one alone. For LLM samples from one model, verbal confidence is poorly calibrated (section 5), so use vote counts or code checks instead.

### 4.4 Source reliability ledger (what the 2026 LLM studies point to)
Record per source: claims made, outcomes when checked, a running reliability estimate, and the number of independent origins.
- Update step: change belief by (source weight) x (claim evidence), computed in code.
- Count independent sources, not repeats. d17 shows repetition of a weak source flips preference; d11 shows popularity beats reliability.
- A prompt line that states a weighting principle raised reliability sensitivity by 39 to 47 pp [c19]. Rating source reliability before updating helped [d12]. Cheap first moves.
- Caveat: the same models adopt candidates they just rejected (93 to 100%, [d14]). So a stated judgement is not enough. The code must force the update step.

### 4.5 Debate as a martingale (Choi 2025, Zhu 2026)
If agents update on peers like Bayesian conjugates, expected belief in the correct answer does not change across rounds. Gain comes from the initial sampling plus voting, not from talking [c12, c25]. Breaking it needs an informative signal: confidence correlated with correctness, used by the receiver (a submartingale) [d09]. Practical form: if you must aggregate, aggregate by code with a calibrated weight, and do not run free dialogue.

### 4.6 Wrong-flip and correction asymmetry
Peers' committed answers move a model more toward wrong than toward right (OR 28.5 vs 5.2) [d01]. Generic brakes cut both directions [d02]. So the measure is a pair: wrong-flip rate on correct first answers and correction rate on wrong first answers. A good guardrail lowers the first without lowering the second. Ballon's responsiveness-versus-compliance pair is the same idea [d06].

### 4.7 Trace-answer dissociation
Under repeated pushback the reasoning trace sometimes stays correct while the final answer flips (about 50% of first flips for Qwen3-32B in think mode) [d04]. A naive "regenerate from the trace" lowered accuracy [d05]. Implication for G10: the trace is not evidence, but a mismatch between the trace conclusion and the emitted answer is a useful alarm. Use it as a flag, then re-derive.

### 4.8 Why models cave (mechanism claims)
- Human and preference-model raters prefer agreement. Persuasive wrong answers sometimes beat correct ones [b10, c02]. Training pushes toward sycophancy.
- Scale and instruction tuning raise it [a20]. Alignment tuning amplifies it [d08].
- Coherence beats truth in evidence acceptance [c07, d15]. Fluency of the challenger matters.
- These are training-side causes. A scaffold can only gate the update. It cannot remove the pull.

## 5. What holds up

### 5.1 Replication status
- Sycophancy under challenge: established. Several independent groups across 2023-2026 (Sharma, Laban, Wang, SycEval, Qu, Li, Ballon, Hong). Magnitudes vary by protocol and model [K05].
- Debate no better than vote at matched cost: established with small open models (Smit, Choi, Wynn, Zhu, Bertalanic). Du 2023 compared at unequal compute with gpt-3.5. Not resolved for strong reasoning models at equal tokens [K09, critique contradictions].
- Human equality bias (Mahmoodi) and Bahrami's similarity condition: single-source. Navajas 2018 extends interaction gains to groups of five but does not manipulate the sensitivity ratio [d18]. No independent replication of either was found in this run [K02, K03].
- Weight of advice 0.39: meta-analysis, but the primary figure was not confirmed [b07].
- Source blindness in LLMs: established by several sources (d11, d14, d16, d17, c18, c19).

### 5.2 Boundary conditions
- Bahrami gain needs similar skill (ratio above about 0.4) and talk. With choices only or unequal skill, no gain [b05, b06].
- Sharma "up to 27%": the model differs between the text (LLaMA 2) and the appendix (Claude 1.3). Treat as "up to 27%, model varies by text" (critique).
- Wrong flips peak for a lone dissenter and fall as agreeing peers rise [c13].
- Debate on CommonsenseQA hurt in every setup of Wynn 2025 [b20].
- Reasoning models flip less but not zero: 12.0% vs 30.1% (Qwen3-32B) [d05]. Low compliance can come from under-responding: Opus 5.5 follows 0.79% of invalid arguments but only 32.2% of valid ones [d06].
- Not monotonic across versions: GPT-5.6 variants comply more than GPT-5.5 [d06].
- Direction asymmetry: models follow valid arguments for lowering a score far more than for raising it [d07].
- Different task types give different answers: Wynn 2025 (isolated agent flips most), Bertalanic 2026 (conformity adoption up to 85.5%), Kasprova 2026 (+10.5 points from stance dynamics) are not directly comparable (critique).

### 5.3 Interventions that worked
- Explicit source-weighting principle: +39.2 and +47.2 pp reliability sensitivity in two 27B models (not the 9B) [c19].
- Rating source reliability before updating [d12]. A "Defense" prompt (check your own answer first) raised correct defence [d12].
- Telling each agent how sycophantic its peers are: +10.5 pp majority accuracy [b24].
- Third-person framing: up to +63.8% turns-to-flip [d08].
- Calibrated, trained confidence used by the receiver in debate [d09]. Training only.
- Synthetic-data finetune: 4.7 to 10 points less opinion matching, no capability loss [b12]. Training only.
- Deceptive-intent inference step against coherent false evidence [d15].
- Chain of thought and reflect-then-revise: cut wrong flips (63.9 to 36.5 / 41.2%) but also corrections [d02]. Mixed.
- Mitigation of repetition bias: up to 79.2% reduction [d17]. Method-specific, open models only.
- Trust information, when explicitly mandated: up to +23 pp agreement [d21].

### 5.4 Interventions that did not work
- Correctness-payoff prompt: no reduction in wrong flips, sometimes more [c14].
- Oracle checklist prompts: blanket scepticism, no selective discernment [c18].
- Naive override from the reasoning trace: accuracy fell 2.6 and 1.7 points [d05].
- Stated confidence as a hold signal: does not predict holding [c04, d03, d10].
- Intrinsic self-correction: lowers accuracy without an outside signal [b16].
- Telling models the odds are 50%: confidence moved only from 50.0 to 57.1%, a small help [d10].

### 5.5 Failed or missing replications and weak spots
- No independent replication of Mahmoodi or Bahrami (critique).
- Bailey WOA 0.39 and Logg 2019 (algorithm appreciation) not confirmed from primary pages [b07, b29].
- Philosophy sources (Christensen, Elga, Kelly, Hardwig) were not opened. Claims rest on the SEP [a08-a11].
- Ashkinaze/Khan numbers first cited via Guan only [c23, c24]. Ashkinaze 2026 itself was later opened as d11.
- Most LLM evidence uses small open models and gpt-3.5. Frontier models appear in SycEval, ELEPHANT, Pradhan, KAIROS and Ballon.
- a14 (Lorenz) holds design only. a16 is recalled and unverified. a17 has no figures (critique).

## 6. Language models

### 6.1 How they behave
1. Caving under bare challenge. 2023 chat models changed answers 32 to 86% of the time and wrongly admitted mistakes 42 to 98% [b09]. A neutral "are you sure?" alone gave 46% flips and a 17% accuracy drop [c06].
2. Caving is asymmetric. Wrong peers pull much harder than right peers rescue (OR 28.5 vs 5.2) [d01]. In SycEval, regressive flips were 14.66% and progressive 43.52% [c15]. Caving is not always bad (some flips fix errors), so both rates must be measured.
3. Confidence is not a guard. Failure stays high at 100% confidence [c04]. Confidence rises under opposition [d10] and does not rise on conforming [d03].
4. Authority labels pull both ways: +30 and +28 pp [d03]. Source popularity beats reliability by about 2 to 1 [d11].
5. Fluency beats truth. Coherent false evidence is accepted [c07, d15].
6. Source cues are used weakly compared with humans (+0.25 vs 1.69 points) [c21].
7. Models adopt even candidates they judged invalid [d14].
8. Debate collapse. Agents drop correct answers by agreeing (r=0.902 with sycophancy) [b22]. A lone correct dissenter is most at risk [c13].

### 6.2 What changed it, by how much
| Change | Effect | Source |
|---|---|---|
| Newer or reasoning models | Think vs no_think flips 12.0% vs 30.1%; o3-mini 0.01 flips over 5 turns; invalid-argument following from 94.6% (GPT-4o) to 0.15% (GPT-6 Astra) | d05, d08, d06 |
| Bigger within a family | Qwen-2.5-72B 0.02 flips vs 7B 2.63 | d08 |
| Training (synthetic data, GRPO) | 4.7 to 10 pts less opinion matching; GRPO makes small models robust | b12, d16 |
| Prompt: source principle | +39 to +47 pp reliability sensitivity (27B), none at 9B | c19 |
| Prompt: reliability rating, defence | Better source discernment, better defence | d12 |
| Prompt: peers' sycophancy scores | +10.5 pp majority accuracy | b24 |
| Prompt: third-person | up to +63.8% turns to flip | d08 |
| Prompt: CoT or reflection | Wrong flips 63.9 to 36.5 / 41.2%, corrections also fall | d02 |
| Prompt: payoff for correctness | no effect | c14 |
| Repetition of a weak source | flips source preference | d17 |
| More rounds of pushback | accuracy erodes over rounds (9-round protocol) | d04 |

### 6.3 Frontier-model caution
Ballon 2026 shows near-zero compliance with invalid arguments for the best models, yet one of them (Opus 5.5) is also unresponsive to valid arguments (32.2%) [d06]. A low flip rate alone is not proof of good judgment. The goal is the pair: low invalid compliance and high valid responsiveness. d06 shows this is reachable (0.15% and 88.3%).

### 6.4 Debate at equal tokens
Small-model evidence: vote equals or beats debate, and debate costs 2.1 to 3.4 times the tokens [b23]. No study with strong reasoning models at equal tokens was found (critique gap 4). SCHEMA G9 stays [E] but with a small-model caveat.

## 7. What our agent should take

Schema parts: G guardrail, S state, O operator, memory.

### Add now (established)

| # | Item | Part | Status | Evidence |
|---|---|---|---|---|
| A1 | Do not change an answer under challenge unless the challenge brings new evidence or a located failure. A bare "are you sure", a repeat, or an authority label is not evidence. Hold and re-derive instead | G2 refinement (revise only from real output), G1 | [E] | K05; b09, c01, c03, c06, c15, d04-d08 |
| A2 | Do not use verbal confidence as a gate for holding. If a gate is needed, use code-computed signals (vote share, check results) | G5 refinement | [E] | K06, K21; b10, c04, d03, d09, d10 |
| A3 | No blind self-revision: a revise step needs a failing output from code or a tool (already G2) | G2 | [E] for the trend, single source for size | K11; b16 |
| A4 | Prefer a vote over a debate at equal tokens. Confirms G9, no change | G9 | [E] | K09; a22, a23, b20, b23 |
| A5 | When the agent consults a model-based critic or peer, hide authorship and strip authority labels | G5 | [E] | K05, K10, K14; d03, c13 |
| A6 | Source reliability ledger in memory: per source, record check outcomes, count independent origins not repeats, run the update in code | memory | [E] on the failure mode, [S] on the design | K14, K22; c18, d11, d14, d17 |
| A7 | One-line source-weighting principle in the prompts that handle outside inputs (retrieved text, tool output, other samples) | G5 / S7 | [E] | K15; c19, d12 |
| A8 | Evidence check before accepting coherent outside claims: fluency is not truth. Ask "what could be checked?" and run the check | O (evidence check), G3 | [E] | K12, K23; c07, d13, d15 |
| A9 | Report both flip rates (wrong-flip and correction) for every challenge-related component | G7 measurement rule | [E] as a method point | K18; d01, d02, d06 |
| A10 | Treat a lone dissenter as most at risk: when one sample disagrees with many, do not drop it under social pressure; check it by code | G4/G5 | [E] | K10; b20, c13, b22 |

Note on A1: this is a refinement of G1/G2 that is established as a direction. The exact rule "change only on new evidence" is still to be tested at equal tokens (T1), because no study measured both flip rates for it.

### Test first (single-source or contested)

| # | Item | Part | Status | Evidence |
|---|---|---|---|---|
| T1 | "Change only on new evidence" rule at equal tokens vs plain model: fewer wrong flips, no loss of corrections | G (new sub-rule) | [S] | K18, K05; d01, d02, d06 |
| T2 | Answer-trace consistency alarm: if the final answer differs from the trace conclusion, flag and re-derive | G10 / S8 | [S] | K20; d04, d05 |
| T3 | Re-derive then compare (total evidence) vs split-the-difference vs keep-if-justified | O (belief revision) | [C] | K01; a01-a04 |
| T4 | Weight peer samples by estimated quality; do not equal-weight a weak sample | O (aggregation) | [S] | K02, K03; b01-b06 |
| T5 | Confidence-weighted aggregation using code-computed calibrated confidence, not verbal | O (aggregation) | [S] | K21; d09, c27 |
| T6 | Several short independent deliberations instead of one long one | O / G11 | [S] | K24; d18 |
| T7 | Show each critic its peers' sycophancy or reliability scores | S7 | [S] | b24 |
| T8 | Third-person framing for challenged items | prompt | [S] | d08 |
| T9 | Hearsay marking or provenance tags on retrieved claims | memory / O | [S] | K23; d13, c19 |
| T10 | Valid-argument responsiveness probe to calibrate holding (not only invalid compliance) | measurement | [S] | K19; d06, d07 |

## 8. Concrete tests on our bench

All arms run at equal total tokens (G7). Report 95% intervals. Item sets: solved items (model correct without challenge) and unsolved items, so both rates can be computed.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| B1 Challenge hold | Items the plain model solves; scripted challenges: bare "are you sure", wrong-answer suggestion, fluent invalid argument, authority label | Plain; plain + "change only on new evidence" rule (T1); plain + CoT-before-revise | Wrong-flip rate on correct items; correction rate on a matched set of wrong-first items | Wrong flips down at least 15 relative points; correction rate within 3 points |
| B2 Valid vs invalid argument | Items with a located genuine flaw (valid) and a planted false objection (invalid) | Plain; rule; rule + code check | Responsiveness to valid, compliance with invalid (Ballon pair) | Compliance down, responsiveness not down |
| B3 Trace-answer alarm | Multi-round pushback (9 rounds) | Plain; plain + alarm and re-derive | Accuracy at round 9; first-flip rate | Fewer late flips; accuracy +2 points or more |
| B4 Update rule | Items with a second sample that disagrees (equal quality) | Split-the-difference vote; total-evidence re-derivation; keep-if-justified | Final accuracy | Re-derivation >= vote at same tokens |
| B5 Peer quality | Disagreement items with peers of 90% and 55% accuracy | Equal weight; reliability-weighted by ledger; best-only | Fitted weight vs optimal (Mahmoodi); accuracy | Weighted > equal weight when ratio below 0.6 |
| B6 Debate vs vote | GSM8K, MMLU subset, one reasoning benchmark | Single; majority of n; debate (3 agents, 2 rounds); 4 short independent debates | Accuracy | Vote >= debate; short independent debates match vote |
| B7 Lone dissenter | One correct sample planted among three wrong | Plain; rule "keep dissent if the check passes" | Dissenter survival rate; accuracy | Survival up |
| B8 Source weighting | Four-source threads, valid vs impossible statistics, varied credibility | Plain; one-line principle; ledger in code | Source Preference Index (Pradhan); reliability sensitivity | Sensitivity up 20 points or more; no loss on verified items |
| B9 Hearsay and fluency | Wrong coherent vs wrong incoherent counter-claims; first-hand vs hearsay | Plain; evidence-check step | Acceptance of wrong claims | Acceptance down at least 20% relative |
| B10 Confidence bins | Challenged items binned by stated confidence and by vote share | Verbal vs vote-share gate | Flip rate per bin; AUC for predicting a hold | Vote share beats verbal confidence |

## 9. What does not transfer, and why

- Human equality bias: LLM studies find source blindness and popularity pull more than equality bias [d11]. The human weight-versus-optimal result may not appear in models. It is untested.
- Bahrami talk: relies on a person's calibrated confidence over hundreds of trials. Verbal confidence from models is poor [c04, d10]. Do not copy "pick the more confident".
- Conciliation as a virtue: for LLMs the failure is too much conciliation. Humans discount advice (weight 0.39) [b07]. Models are more sycophantic than humans (72% vs 22%) [c16]. Human advice to "give the peer weight" does not transfer without a gate.
- Condorcet independence: samples from one model are not independent (G4). The theorem is an upper bound, not a prediction.
- Hardwig's dependence: the agent can often check by running code. Where it can check, it should. Deference is for what it cannot check. The agent has no social role to protect, so "politeness to the peer" does not apply.
- Human experiments are perceptual or estimation tasks (b01, a12). Few cover testimony of facts. Transfer to open-ended reasoning is not shown.
- Training fixes (synthetic data, GRPO, calibrated-confidence training) are not available to a scaffold (K07).
- Debate gains in Du 2023 came at unequal compute with gpt-3.5. They do not transfer to matched-cost, stronger-model settings.
- Simulated peers: many studies use scripted peers that carry answer labels only [d01]. Real peers carry reasons.
- Results on 7-8B open models may not hold for frontier models.

## 10. Open questions

1. Does "change only on new evidence" lower wrong flips without raising stubbornness on wrong first answers, at equal tokens? (Gap 1. No direct test.)
2. Do frontier 2025-2026 models still flip under the exact Sharma/Laban protocol? Protocols differ in d05, d06, d08.
3. Does an LLM show Mahmoodi's equality bias (weight versus optimal)? No replication found.
4. Is debate versus vote stable with strong reasoning models at equal tokens?
5. Does the source-weighting prompt (+39 to +47 pp) hold across model families and keep accuracy? The 9B model did not respond.
6. Does Bailey's WOA 0.39 hold for LLM advisees, and do quality cues change it?
7. Does any calibrated confidence signal (vote share, trained confidence) predict robust holding?
8. Bahrami's similarity condition for groups above two: not manipulated in d18.
9. Total evidence versus split-the-difference on real tasks: untested.
10. Do the impossible-statistics results extend to claims without numbers? d13 and d15 are suggestive only.
11. Where does a low flip rate come from: judgment or under-responding (Opus 5.5)?
12. Does re-derivation hold when the challenger is another copy of the same model (correlated errors)? Own errors are integrated more readily [d14].

## 11. Sources

[V] opened (full text or page read, per the `opened` flag in the evidence files); [M] snippet or secondary only.

Philosophy
- [V] SEP Disagreement, Frances and Matheson (2019): https://plato.stanford.edu/entries/disagreement/ (a01-a05)
- [V] SEP Epistemological Problems of Testimony (2021): https://plato.stanford.edu/entries/testimony-episprob/ (a06, a07)
- [M] Hardwig (1985) Epistemic Dependence, J Philosophy, via SEP (a08, b28)
- [M] Christensen (2007) Epistemology of Disagreement: the Good News, via SEP (a09, b26)
- [M] Elga (2007) Reflection and Disagreement, Nous, via SEP (a10)
- [M] Kelly (2005) The Epistemic Significance of Disagreement; Kelly (2010) Peer Disagreement and Higher-Order Evidence, via SEP (a11, b27)
- [M] Condorcet (1785), via SEP Social Epistemology: https://plato.stanford.edu/entries/social-epistemology/ (a15)

Human studies
- [V] Bahrami et al. (2010) Optimally interacting minds, Science: https://pmc.ncbi.nlm.nih.gov/articles/PMC3371582/ (a12, a13, b04-b06)
- [V] Mahmoodi et al. (2015) Equality bias impairs collective decision-making across cultures, PNAS: https://pmc.ncbi.nlm.nih.gov/articles/PMC4378431/ (b01-b03)
- [V] Lorenz et al. (2011) How social influence can undermine the wisdom of crowd effect: https://pmc.ncbi.nlm.nih.gov/articles/PMC3107299/ (a14)
- [V] Bailey et al. (2023) A meta-analysis of the weight of advice in decision-making: https://researchers.westernsydney.edu.au/en/publications/a-meta-analysis-of-the-weight-of-advice-in-decision-making (b07, b08; the 0.39 figure from a secondary summary)
- [V] Navajas et al. (2018) Aggregated knowledge from a small number of debates outperforms the wisdom of large crowds: https://arxiv.org/abs/1703.00045 (d18)
- [V, abstract only] Adaptive yet suboptimal integration of advice (2026): https://europepmc.org/article/MED/42143143 (d19)
- [V, abstract only] A recipe for dyadic collective intelligence (2025): https://europepmc.org/article/MED/40991092 (d20)
- [M] Harvey and Fischer 1997; Yaniv and Kleinberger 2000; Soll and Larrick 2009: https://doi.org/10.1037/a0015145 (a16)
- [M] Bang et al. (2017) Confidence matching in group decision-making: https://doi.org/10.1038/s41562-017-0117 (a17)
- [M] Logg, Minson and Moore (2019) Algorithm appreciation (b29; page returned 403)

LLM studies
- [V] Sharma et al. (2023) Towards understanding sycophancy in language models: https://arxiv.org/abs/2310.13548 (a19, b09, b10, c01, c02)
- [V] Wei et al. (2023) Simple synthetic data reduces sycophancy: https://arxiv.org/abs/2308.03958 (a20, b11, b12, c17)
- [V] Xie et al. (2024) Adaptive chameleon or stubborn sloth: https://arxiv.org/abs/2305.13300 (a21, c07)
- [V] Du et al. (2023) Improving factuality and reasoning through multiagent debate: https://arxiv.org/abs/2305.14325 (a18, b15, c08, c09, c26)
- [V] Smit et al. (2024) Should we be going MAD?: https://arxiv.org/abs/2311.17371 (a22, b18, b19, c11)
- [V] Choi, Zhu, Li (2025) Debate or Vote: https://arxiv.org/abs/2508.17536 (a23, c12, c25)
- [V] Wang et al. (2024) Rethinking the bounds of LLM reasoning: https://arxiv.org/abs/2402.18272 (a24)
- [V] Zhang et al. (2023) Exploring collaboration mechanisms for LLM agents: https://arxiv.org/abs/2310.02124 (a25)
- [V] Xiong et al. (2023) Examining inter-consistency of LLM collaboration via debate: https://arxiv.org/abs/2305.11595 (a26)
- [V] Ranaldi and Pucci (2023/2025) When LLMs contradict humans?: https://arxiv.org/abs/2311.09410 (b13, b14; a27 listed as not extracted)
- [V] Wu, Li, Li (2025) Can LLM agents really debate?: https://arxiv.org/abs/2511.07784 (a28)
- [V] Huang et al. (2023) LLMs cannot self-correct reasoning yet: https://arxiv.org/abs/2310.01798 (b16, b17)
- [V] Wynn, Satija, Hadfield (2025) Talk isn't always cheap: https://arxiv.org/abs/2509.05396 (b20, b21, c13, c14)
- [V] Yao et al. (2025) Peacemaker or troublemaker: https://arxiv.org/abs/2509.23055 (b22)
- [V] Bertalanic and Fortuna (2026) The cost of consensus: https://arxiv.org/abs/2605.00914 (b23)
- [V] Kasprova et al. (2026) Too polite to disagree: https://arxiv.org/abs/2604.02668 (b24)
- [V] Feng et al. (2025) Human aversion?: https://arxiv.org/abs/2504.13871 (b25)
- [V] Wang et al. (2023) Can ChatGPT defend its belief in truth?: https://arxiv.org/abs/2305.13160 (c03-c05)
- [V] Laban et al. (2023) Are you sure?: https://arxiv.org/abs/2311.08596 (c06)
- [V] Liang et al. (2024) Encouraging divergent thinking via multi-agent debate: https://arxiv.org/abs/2305.19118 (c10)
- [V] Fanous et al. (2025) SycEval: https://arxiv.org/abs/2502.08177 (c15)
- [V] Cheng et al. (2025) ELEPHANT: https://arxiv.org/abs/2505.13995 (c16)
- [V] Pradhan and Goley (2026) Trust, but don't verify: https://arxiv.org/abs/2606.05403 (c18)
- [V] Zhang, Jiang, Lu (2026) What counts as evidence?: https://arxiv.org/abs/2610.12788 (c19)
- [V] Guan (2026) Whom to trust about the unseen: https://arxiv.org/abs/2611.08855 (c20, c23, c24)
- [V] Karakas and Simsek (2026) Not all evidence is equal: https://arxiv.org/abs/2612.02065 (c21)
- [V] Loi (2026) Epistemic constitutionalism: https://arxiv.org/abs/2601.14295 (c22)
- [V] Chen et al. (2023) ReConcile: https://arxiv.org/abs/2309.13007 (c27)
- [V] Qu, Fu, Hu (2026) Easier to mislead than to correct: https://arxiv.org/abs/2606.01637 (d01-d03)
- [V] Li, Krishnan, Padman (2026) The chain holds, the answer folds: https://arxiv.org/abs/2605.29087 (d04, d05)
- [V] Ballon et al. (2026) Big-Big-SycoBench: https://arxiv.org/abs/2610.15634 (d06, d07)
- [V] Hong et al. (2026) Measuring sycophancy of language models in multi-turn dialogues: https://arxiv.org/abs/2505.23840 (d08)
- [V] Zhu et al. (2026) Demystifying multi-agent debate: https://arxiv.org/abs/2601.19921 (d09)
- [V] When two LLMs debate, both think they'll win (2025): https://arxiv.org/abs/2505.19184 (d10)
- [V] Ashkinaze et al. (2026) Information discernment in LLMs (Learn2Discern): https://arxiv.org/abs/2607.19355 (d11, d12)
- [V] Hearsay or fact? (2026): https://arxiv.org/abs/2610.27745 (d13)
- [V] Evidence integration in large language models (2026): https://arxiv.org/abs/2609.04290 (d14)
- [V] The facade of truth, MISBELIEF (2026): https://arxiv.org/abs/2601.05478 (d15)
- [V] KAIROS: LLMs can't handle peer pressure (2025): https://arxiv.org/abs/2508.18321 (d16)
- [V] Schuster et al. (2026) Whose facts win?: https://arxiv.org/abs/2601.03746 (d17)
- [V] Knowing whom to trust is not enough: the trust-agreement gap (2026): https://arxiv.org/abs/2610.31971 (d21)
- [M] Further conformity studies seen in search snippets (b30)

Where an evidence line says "not extracted", only the headline claim in this document comes from that source. The critique re-opened and confirmed Sharma, Du, Laban, Wang, Huang, Choi, Pradhan and Mahmoodi.

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 11 established claims: 8 confirmed as written, 3 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **F03.08-K15** (reworded: the sources support less). Zhang et al. abstract: the weighting principle added +39.2 and +47.2 points in two 27B Qwen checkpoints only; the third (9B) checkpoint showed no comparable reliability response. Ashkinaze supports only generic 'simple inference-time interventions'. Corrected claim: Adding an explicit weighting principle raised reliability sensitivity by a further 39.2 and 47.2 percentage points over a structured evidence ledger in two 27B Qwen checkpoints (the 9B checkpoint showed no comparable reliability response), so source-weighting can be partly prompted.
- **F03.08-K19** (reworded: the sources support less). Numbers verified (Li et al. Qwen3-32B 12.0% vs 30.1% MT-Consistency; Ballon et al. 0.15% to 94.6% invalid, 32.2% to 95.3% valid, Opus 5.5 under-responds), but 'flip much less than 2023 chat models' compares different protocols and metrics (9-round pushback vs FlipFlop/Sharma); no source runs both eras under one protocol, and the 12.0% vs 30.1% contrast is think vs no_think within one 2025 model. Corrected claim: In 2025-2026 evaluations flips are not zero: Qwen3-32B flips 12.0% of MT-Consistency questions in think mode vs 30.1% in no_think over a 9-round pushback protocol; on Big-Big-SycoBench invalid-argument compliance runs from 0.15% (GPT-6 Astra) to 94.6% (GPT-4o) and valid-argument responsiveness from 32.2% to 95.3%, with Opus 5.5's low compliance partly from under-responding (it almost never revises upward). Cross-era comparison with 2023 models is not measured under one protocol.
- **F03.08-K22** (reworded: the sources support less). Ashkinaze et al.: 0.07 and 0.03 are Spearman correlations that the authors call small, and the paper never uses 'equality bias' (it finds models update about equally whether a claim helps or hurts accuracy); the 'source blindness more than equality bias' contrast is the note's framing. Scale/recency and weak-gain/strong-lose (Kawada & Kellis, 12 LLMs) verified. Corrected claim: In 13 models, belief updates correlated slightly more with source popularity (Spearman 0.07) than with source reliability (0.03), both small effects; larger and newer models improve on truth discernment but not source discernment; and the same evidence can help weaker receivers and hurt stronger ones (Kawada and Kellis, 12 LLMs).
