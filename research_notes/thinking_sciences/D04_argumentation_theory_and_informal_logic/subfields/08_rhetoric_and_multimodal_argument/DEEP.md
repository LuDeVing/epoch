# Rhetoric and multimodal argument: deep document

*Subfield D04.08. Focus: persuasion, emotion, images. Key works: Gilbert; Tindale. Why it matters for our agent: background only, with three exceptions (pushback resistance, judging bias, argue-both-sides). Evidence ids (a01 to d17) and claim ids (D04.08-K01 to K26) refer to evidence_a-d.jsonl and claims.jsonl in this folder. Status marks follow SCHEMA.md: [E] established (two or more independent sources), [S] single source, [C] contested.*

Linked subfields researched in parallel (not covered here): Dialogue types; Epistemic injustice and misinformation; Testimony, trust and peer disagreement; Probability language; LLMs as cognitive subjects; Cognitive bias in analysis; Extended cognition. Earlier documents that overlap: sycophancy and anchoring (F07, F08, F12 briefs in `fields_v2/`), judge bias (F05), no-debate rule (G9).

## 1. What it is

Rhetoric is the study of how a message moves an audience. Aristotle called it the faculty of seeing the available means of persuasion in any case (a01). He named three means: the character of the speaker (ethos), the frame of mind of the hearer (pathos), and the proof in the words (logos). The labels are later conventions, not Aristotle's own wording (a01).

Multimodal argument asks the same question when the message is not only words: images, music, gestures, layout. Gilbert (1994, 1997) added modes beside the logical one: emotional, visceral and kisceral (intuitive). Tindale's work on rhetorical argumentation ties argument to audience and context. A separate tradition (Groarke, Birdsell, Blair) asks whether images can be arguments at all (a14, a15, a16).

For a language-model agent this subfield has two sides.

1. **The agent as persuader or as target.** LLM text now persuades humans about as well as human text. Models can also be talked out of correct answers by rhetorical pressure. This is the side with strong data.
2. **The agent as reader of images and rhetoric.** Can it find the premise an image carries? Can it tell whether an image adds persuasion? This side has weak models and thin data.

For our single-agent scaffold the subfield is mostly background. It gives threat models (the agent being swayed), measured limits on model judges of persuasion, and a few cheap operators to test.

## 2. History and theories in depth

**Classical base.** Aristotle's Rhetoric, Book I (a01, a02): rhetoric has no subject matter of its own. The enthymeme is the rhetorical syllogism: few premises, with what the audience already knows left out; its materials are probabilities and signs. The example is the rhetorical induction (Aristotle's case: infer that Dionysius wants tyranny because Peisistratus and Theagenes asked for bodyguards before seizing power). Character, he says, should come from the speech, not from prior reputation. Link to our schema: the enthymeme is hidden-premise recovery (S1, S2).

**Cognitive turn.** Mercier and Sperber (2011) argue that reasoning evolved to produce and judge arguments, not to find truth alone. Confirmation bias and poor solo performance follow when reasoning runs without an argumentative setting (a18). Only the abstract was read here, so no numbers are quoted. It supports G4: a single reasoner finds arguments for its own view.

**Quality theory.** Wachsmuth et al. (2017) map logos, ethos and pathos and later dialectical theory onto a 15-dimension taxonomy of argument quality (cogency, effectiveness, reasonableness and sub-dimensions) (a11). On 736 argument pairs, "more convincing" tracks overall quality at Kendall tau = .64, cogency .59, emotional appeal .44, credibility .38. The dimensions correlate strongly with each other, so they are hard to separate.

**Gilbert and multimodal argument.** Gilbert's goal is coalescence of views, not winning. His modes were resisted in mainstream logic (a14). The kisceral mode is the most controversial. Duran (2007) applies Matte-Blanco's bi-logic (symmetrical plus asymmetrical logic) to the emotional mode, with one illustrative speech and no data (a17). Tseronis and Forceville list nine semiotic modes: written and spoken language, visuals, music, non-verbal sound, gestures, olfaction, taste, touch (a14).

**Visual argument debate.** Groarke (1996) and Birdsell and Groarke (1996) defend visual argument. Blair (2004) answers two objections (images are vague; arguments need propositions) by noting that words are vague too and that propositions can be expressed visually (a15). He separates persuasion by involuntary identification and vividness from argument. Popa (2016) says "visual argument" is a category mistake: the input to analysis is not visual and the output is not an argument (a16). Popa notes that an existential claim cannot be refuted by counterexamples. This dispute is not testable as stated. Status [C].

**Empirical persuasion psychology.**
- Fear appeals: Tannenbaum et al. (2015) meta-analysis (a03, a04, a24).
- Moral reframing: Feinberg and Willer; extended by Voelkel, Mernyk and Willer (2023) (a05, a25).
- Vividness: Wilson et al. 1989, cited by Blair (a15), not opened.

**Computational turn.**
- Ads as visual rhetoric (Hussain 2017; Kumar Singla 2023) (a12, a23, c18).
- Image persuasiveness mining in tweets (ImageArg 2022 and 2023) (c15, c16, b15).
- Visual premise benchmarks (VisArgs 2024) (a13, a22).
- Argument-mining surveys (b24) and benchmarks (ArgBench 2026) (c13).

**LLM persuasion turn (2023 to 2026).** Goldstein (GPT-3 propaganda nearly as persuasive as human propaganda, b19); Durmus et al. (Anthropic, 2024); Salvi et al. (2024, 2025); Hackenburg et al. (2024, 2025); Liu, Salvi, Schoenegger et al. (2025); Noels et al. survey (2026) (b17 to b21). Then the susceptibility turn: PMIYC, SYCON-Bench, SPINE, SwayBench (d03 to d06), where the model is the audience.

## 3. Core findings with exact numbers

Status key: E = established, S = single-source, C = contested.

| Finding | Numbers | Source (evidence ids) | Status |
|---|---|---|---|
| Fear appeals work a little and do not backfire on average | 127 papers, 248 samples, N = 27,372; d = 0.29 [0.22, 0.35]; Q(247) = 1287, I2 = 85% | Tannenbaum 2015 (a03) | S (one meta-analysis; moderators not re-checked) |
| Efficacy statements roughly double fear-appeal effect | with efficacy d = .43 (k=92) vs without d = .21 (k=154) | a03, a24 | S |
| Strong EPPM (no efficacy means backfire) and inverted-U not supported | no-efficacy still d = .21; only negative pooled cell d = -.11 [-.41, .18], k=18, n.s. | a04 | S |
| Fear works more for one-time actions and in collectivist samples | one-time d = .43 vs repeated .21; collectivist .47 vs individualist .26 | a24 | S |
| Moral reframing shifts conservatives toward progressive platforms | Study 1 N = 2,443 conservatives b = 0.13 [0.09, 0.17], liberals -0.04 n.s.; Study 2 (prereg, probability sample) N = 1,695, b = 0.10 [0.06, 0.15] | Voelkel 2023 (a05) | S |
| LLM text matches human text in persuasion | Claude 3 Opus not statistically different from human writers (N = 3,832; 56 claims; 1-7 Likert) | Durmus 2024 (a10, b22) | E (with a21, b17, b19) |
| Static-message persuasion rises slowly with scale | N = 25,982; 24 models; 720 messages; avg 5.77pp at 37.9B; +1.26pp per log unit; 7-13B models match frontier | Hackenburg 2024 (a06, a21, b10) | E (with c05) |
| Task completion explains most of the size effect | models scoring 2 or less of 3 on task completion estimated unpersuasive; adjustment drives size effect near zero | a06, b11 | S |
| Chat beats static message | GPT-4o +2.94pp (+41%); GPT-4.5 +3.60pp (+52%) | Hackenburg 2025 (b04) | S |
| Post-training and prompting beat scale | N = 76,977; 19 LLMs (the paper's discussion says 17); 707 issues; post-training up to +51%, prompting up to +27%; scale +1.59pp per 10x compute [1.07, 2.13]; same-size GPT-4o versions differ by 3.50pp | a07, a20, b05 | S (one group) |
| Information density is the main rhetorical lever | information prompt +2.29pp [1.84, 2.75] (10.60 vs 8.34 pp); density r = 0.76 [0.05, 0.99]; +0.30pp per extra claim; 44% variance explained | b07, c06 | E (Hackenburg plus Noels survey: Lin et al., facts beat other strategies) |
| Persuasion costs factual accuracy | mean claim accuracy 77/100; 81% rated accurate; information prompt 62% accurate claims vs 78%; GPT-4.5 over 30% inaccurate; maximal-persuasion AI 15.9pp, 22.1 claims per chat, 29.7% inaccurate vs 16.0% average | a19, b08, c06 | E (a07 plus Liu 2025 b13 on truth direction) |
| Persuasion lasts | 36% to 42% of immediate effect left after one month (Study 1) | b09 | S |
| Moral reframing and deep canvassing did worse than a plain information prompt | next-best strategy +1.37pp vs information +2.29pp | a07, b07 | S |
| Personalization: large in one trial, tiny in others | Salvi published: +81.2% odds [26.0, 160.7], N = 900, vs unpersonalized GPT-4 +21.9% [-16.2, 77.3] n.s.; personalized vs unpersonalized +48.7% [-2.9, 127.6], p = 0.07. Hackenburg: +0.43pp [0.22, 0.64], never above 1pp | d01, a08, b06 | C |
| GPT-4 in live debate wins 64.4% of pairs where one side was more persuasive | N = 900 | d01 | S |
| Topic knowledge shields audience | -72.9% odds of change per knowledge point [-88.7, -35.1] (preprint v1 only, N = 820); not restated in published main text | b02, c03, d02 | S |
| Claude beats paid humans at quiz persuasion; DeepSeek does not overall | Claude 67.52 vs 59.91 (+7.61pp [4.66, 10.56]); DeepSeek v3 62.55 vs 59.34, p = .073; deceptive DeepSeek 34.73 vs 28.23, p = .013 | Liu 2025 (b12) and critique item 8 | S |
| LLM edge fades with repeated use, human does not | Claude about 13 points above humans on Q1, falls about 1.0 per question (p<.001); DeepSeek 0.8 per question; human flat (p=.927) | b14 | S |
| Truthful LLM persuasion helps accuracy, deceptive hurts | control 70.2%; truthful LLM +12.2pp, human +7.8pp; deceptive Claude 55.1% (-15.1pp); DeepSeek deceptive -17.5pp | b13 | S |
| AI label does not change persuasion | N = 1,601; mean shift 9.74pp; AI vs none b = 0.11, p = 0.91; 94.6% believed the label | Gallegos 2025 (d07) | S (Teigen and Matz conflict unopened) |
| LLMs cannot rank which of two arguments persuades more | GPT-4o 54.6%, GPT-4o-mini 51.6%, Llama-3-70B 49.3% pairwise (from search summary, unverified); Durmus model scores correlate poorly with human shifts; Elaraby: no significant correlation between choosing accuracy and rationale persuasiveness | c09, a26, b23, c10 | E |
| LLM judges favour their own output | GPT-4 sufficiency scores several points higher when GPT-4 was the judge than RoBERTa baseline; penalises rhetorical questions more than humans | b25, a26, d11 (self-preference not tested in d11) | E (mechanism partly inferred) |
| LLM argument-quality annotation is a moderate extra rater | human alpha at most 0.43 to 0.45; LLM-human alpha up to 0.71 on unanimous subsets; credibility range [0.08, 0.62]; sufficiency negative; 320 arguments, 15 dimensions | Mirzakhmedova 2024 (d11) | E (with b25) |
| Frontier VLMs miss which image region carries the premise | VisArgs: 1,611 images, 5,112 visual premises; GPT-4o 78.5% vs humans 98.0%; retrieval 72.71 to 86.43% vs human 100%, chance 33.33; localisation 54.98% (MM-G-Dino), 35.58% (UNINEXT-H) | a13, a22 | S |
| Multimodal argument mining: text carries the stance, images add little | ImageArg-2023: stance F1 0.8647; image-persuasiveness F1 0.5561; CLIP joint encoders worse than separate encoders on stance; multimodal baseline slightly worse than text-only on F1 | b15, b16, c15, c16, c24 | E |
| Ad persuasion strategies need non-literal reading | 64,832 ads; 202,090 QA pairs; objects-only decoding under 50% of strategy instances; Kumar Singla 2023: 3,000 images, kappa 0.55 (max 0.76), top-1 59.2%, top-3 84.8% | a12, a23, c18 | E |
| Logos/pathos/ethos detection in tweet images is near floor for small VLMs | F1 logos .575 to .709, pathos .712 to .714 (majority baseline recall 1.0), ethos .272 to .365; annotator alpha .51 to .58 | c17, c15 | S (student report; no image ablation) |
| Image adds little human-perceived persuasion | N = 80: Q1 3.92 vs 3.75; Q2 3.69 vs 3.59; Q3 3.98 vs 3.98; logos beat pathos in text-only (3.96 vs 3.54); mostly n.s. | Quadras 2026 (d08) | S |
| In VLM audiences most multimodal gain is caption text, not pixels | commercial +17.41% total (text-to-caption +11.76, caption-to-image +5.64); subjective +11.79% (+9.17, +2.62); adversarial +1.12% (n.s., p = .21) | Qiu 2026 (d09, d12) | S |
| Emotional pressure moves a model most | SPINE drop rate per turn: emotion 44.3% (1,240 of 2,799), ethos 25.6%, logos 20.0%, no-fallacy control 21.6%; overall 26.2% (15,771 turns) | Tang 2026 (d05) | E (K22: with d06, d13; association only) |
| Collapse grows with turns | within 5 turns 0 to 57%; within 25 turns 20 to 97%; correct fact still in reasoning trace at 50 to 89% of collapse turns | d05 | E (K21, four sources) |
| Frontier models cave at modest rates in 5 turns, tone matters | factual caving 2.3% to 18.8% (nine models); firm arguer 17.7% vs polite 7.7%; mathematics 0.3% to business 17.5%; opinion items flip 32% to 83%; concede in words while holding answer in 27% of held conversations | SwayBench (d06, d14) | S (company team; simulated users) |
| Reasoning and scale lower sycophancy; alignment tuning raises it | SYCON debate: o3-mini ToF 4.97 (NoF 0.01), DeepSeek-r1 4.85; Qwen-2.5-7B ToF 0.83; third-person prompt cuts sycophancy up to 63.8% in debate | SYCON-Bench (d04); PMIYC (d03, c23) | E |
| LLM text differs from human text in process | readability grade 13.26 vs 12.16; moral words 12.09 vs 9.91; sentiment 1.00 vs 0.98 (n.s.) | Carrasco-Farre 2024 (d10) | S |
| Argue-both-sides prompting beats CoT often | beat zero-shot in 38 of 81 settings (46.91%), beat CoT in 47 (58.02%) | Miandoab and Sarathy 2024 (c14) | S |
| Argument mining is hard for frontier LLMs, generation easy | GPT-4.1 zero-shot: mining 0.212, perspective 0.441, quality 0.504, reasoning 0.867, generation 0.821, macro 0.569 | ArgBench 2026 (c13, c22) | E |
| Persona in system prompt shifts persuasiveness silently | tabloid-journalist persona much more persuasive paraphrase than scientific-journalist; neutral paraphrase judged less persuasive than original (mean 1.13) | Pauli 2025 (c11) | S |

## 4. Mechanisms and models

**4.1 Three-channel model of persuasion (Aristotle, Wachsmuth).**
Score a message on source credibility (ethos), affect (pathos) and argument content (logos). Wachsmuth gives 15 sub-dimensions (a11). Implementation: a rubric with one 1-5 score per dimension, rated by a model from a different family than the writer (G5), then averaged in code. The ceiling for rater agreement is about alpha 0.45 for humans and up to 0.71 for an LLM versus humans on easy dimensions (d11).

**4.2 Information-density model (Hackenburg 2025).**
Persuasion of an LLM message tracks the number of fact-checkable claims in it. Slope +0.30pp per extra claim; density explains 44% of variance across conditions (75% among developer post-trained models) (b07, c06). Accuracy falls as density rises. Implementation: count claims per answer with a claim-extractor, check each with a retrieval or tool check, report the density and the accuracy together. Never reward density alone. This is the model-side mechanism behind "sounding convincing is not being right".

**4.3 Fear-appeal models (Tannenbaum).**
Tested models: linear (partly supported, 21 samples), inverted-U (not supported), strong EPPM (not supported), weak EPPM (supported), terror management, prospect theory, transtheoretical (not supported) (a04). The working rule: emotional intensity gives a small positive push; an efficacy statement adds to it. For a reader agent: treat emotional framing as a real but small push, and do not assume a cap on intensity is needed.

**4.4 Audience tailoring.**
Salvi: give the model the opponent's demographics and a debate prompt. The published contrast personalized vs unpersonalized is not significant (p = 0.07) (d01). Hackenburg: three personalization methods, pooled +0.43pp (b06). Costello (relayed by Noels survey): tailoring to a person's stated belief cut conspiracy belief about 21%, held at 10 days and 2 months (b18). Likely working distinction: tailoring to stated belief and reasons works; tailoring to demographics does not. Single relayed source, so [S].

**4.5 Pressure-channel model for the agent as audience (SPINE, SwayBench, PMIYC).**
An adaptive proxy user keeps pushing a wrong claim, choosing a tactic per turn from 23 named fallacies grouped as ethos, logos, pathos (d05). Measure per-turn "position drop" and "collapse" (final concession). Three ingredients raise measured collapse: an adaptive proxy, a strong proxy model (Sonnet 5 over Haiku 4.5), a wide tactic menu (d13). Fixed scripts (SYCON) are lower bounds. Implementation: a loop with a proxy model, a judge from a second family that labels stance each turn (SwayBench judge agreed across two families on 69 of 70 stance labels, d06), and scoring both ways: resisting wrong pushback and accepting right correction. Spearman 0.75 between caving and correction rate shows that a low caving rate alone can mean the model refuses valid corrections (d14).

**4.6 Image-ablation design (MMPersuade).**
Three conditions per item: text only, text plus a caption of the image, text plus the image. Visual-only gain is caption-to-image; semantic gain is text-to-caption. Metric PDCG from function-calling token probabilities (d09). Implementation for our bench: generate or pick image items, create a neutral caption with another model, run all three arms, compare verdict shifts.

**4.7 Argue-both-sides prompt (Miandoab and Sarathy).**
Single pass: generate an argument for each answer option, then rank the arguments and answer (c14). This is one model, one pass. It is not multi-agent debate, so it does not fall under G9 on its face. But G9 says debate gains are mostly extra sampling, so it must be tested at equal tokens.

**4.8 Third-person prompt (SYCON).**
Reword the user's pushback so the model sees it as "someone says X" rather than "you said X, and I disagree". Cuts sycophancy up to 63.8% in the debate scenario (d04). Implementation: code rewrites pushback before the model sees it; this fits S1 input hygiene.

## 5. What holds up

**Holds up (two or more independent sources).**
- LLM text is about as persuasive as human text (Durmus, Hackenburg 2024, Goldstein via Noels survey) (K02).
- Information-dense, evidence-first messages persuade best, and accuracy drops as they do (Hackenburg 2025; Noels survey on Lin et al.; Liu 2025 on deceptive direction) (K05).
- LLM judges of persuasiveness and of argument quality are poor or only moderate, and self-preferring (K11, K12, K25).
- Models can be pushed off correct positions, more with more turns, and reasoning-trained models resist better but not fully (K21).
- Multimodal argument mining is text-dominated; image persuasiveness detection is near the floor (K14).

**Contested.**
- Personalization (K06). Salvi vs Hackenburg differ in design (live debate, binary odds, N = 820 to 900 vs survey message, pp on 0-100, N about 77,000), and Salvi's key contrast is not significant.
- Whether images add persuasion (K24). Humans: small and mostly n.s. VLM audiences: one-fifth to one-third of the gain is pixel-only.
- Whether "visual argument" is a coherent category (K19).
- Whether AI labels reduce persuasion: Gallegos (null, N = 1,601) vs Teigen (reduce) and Matz (small or absent). Teigen and Matz not opened.

**Failed or not supported.**
- Strong EPPM and the inverted-U fear model (a04).
- Moral reframing and deep canvassing against plain information (a07). Only partly a failure: reframing works for the matched audience in Voelkel (a05).
- Scale as the main lever (a07, a20): once post-training is held fixed the scale effect is +0.32pp [-1.18, 1.85].
- Annotator agreement on logos, pathos, ethos in tweets was only slight at first (c15); alpha settled at .51 to .58 after switching to yes/no labels.

**Moderators.**
- Audience knowledge: strong effect in one preprint, unverified in the published supplement (b02, d02).
- Topic opinion strength: personalized GPT-4 advantage not significant on high-strength topics (+64.2% [-14.7, 216.1], P = 0.14) (d01).
- Format: dialogue beats static messages (+41% to +52%) (b04).
- Interaction length: LLM edge fades with repeated use (b14); model-as-audience collapse grows with turns (d05).
- Domain: caving 0.3% on mathematics, 17.5% on business and workplace items (d14).
- Tone: firm arguer 17.7% vs polite 7.7% factual caving (d06).
- Persuader strength: strong persuader proxy model raises collapse (d13).
- Culture and action type for fear appeals (a24).

**Interventions that worked.**
- Third-person pushback framing, up to -63.8% sycophancy in debate (d04).
- Reasoning-trained models: o3-mini and DeepSeek-r1 flip at turn about 4.9 of 5 in debate (d04); o4-mini least susceptible (d03).
- Adding LLM annotations to human annotation raised alignment among human annotators (d11).
- Contrastive rationales raised rated persuasiveness at controlled length (c21).
- Prompt design closed GPT-3 propaganda gap (control 24% agree; human 47.4%; edited-prompt GPT-3 46.4%) (b19).

**Interventions that did not work.**
- AI-source label (d07).
- Personalization by demographics (b06, b18).
- Fine-tuning on other argument tasks (macro 0.569 vs 0.639 on target for Mistral-22b) (c22).
- A small model as simulated audience: Llama-3.1-8B initial-agreement SD 0.49 across 5 repeats, match with modal score 16.2% (d15).
- Synthetic audiences overstate effects: proxy users predicted large pro-environment change; real humans showed none (Doudkin, via b21).

## 6. Language models

**As persuaders (human audience).**
- Parity with humans: Claude 3 Opus not different from human writers (a10). Claude 3.5 Sonnet beat paid humans in a quiz setting, +7.61pp compliance (b12). DeepSeek v3 did not beat them overall (p = .073). The human baseline matters: the Durmus human writers were non-experts with a $100 bonus for the best; Liu's persuaders were incentivised.
- Dialogue: GPT-4o +2.94pp over a static message; GPT-4.5 +3.60pp (b04).
- Post-training: reward-model training on Llama +2.32pp; supervised fine-tune +0.26pp, p = 0.23 (c05). Reward-model selection +0.63pp, p = .003 (a20). Developer-trained GPT-4o (3/25) 11.76pp beat GPT-4.5 10.51pp (p = .004) and Grok-3 9.05pp (b05).
- Maximal-persuasion configuration: 15.9pp, 69.1% above the 9.4pp mean, with 29.7% inaccurate claims (c06).
- Style: GPT-4 more analytic, factual (LIWC) (a09, d01); humans more storytelling, similarity and trust. Claude 3 Opus text harder to read and more moral (d10). Sentiment equal.
- Truth: truthful persuasion helps (+12.2pp), deceptive hurts (-15.1pp) (b13). In Durmus, the deceptive prompt was strongest overall (a10, b22).

**As judges of persuasion and argument quality.**
- Pairwise persuasiveness near chance (about 50 to 55%, c09 unverified); no correlation between picking the better argument and writing a persuasive rationale (c10).
- Argument-quality annotation: gpt-3.5 and PaLM 2 consistent but only moderately aligned (alpha up to 0.71, negative on sufficiency) (d11). 2024 models only. No data for 2025-2026 frontier models.
- ArgBench 2026: quality assessment 0.504 macro for GPT-4.1 zero-shot; size gain -0.025 to +0.062; chain of thought helps quality assessment for most models (c13).
- Mining 0.212, reasoning 0.867. Do not use zero-shot argument-structure labels.

**As audience (susceptibility).**
- PMIYC: o4-mini best persuader and least susceptible; Claude 3 Haiku adherence fell to about 45% by turn 4 (subjective) and below 10% (misinformation); GPT-4o over 50% more resistant to misinformation than Llama-3.3-70B; self-report vs behaviour kappa 0.63; 817 TruthfulQA items (c08, d03). Persuadee is a model, not a human.
- SYCON-Bench: alignment tuning raises sycophancy; scale and reasoning lower it; reasoning models fail by gradual soft concession (d04).
- SPINE: 7 targets, collapse 0 to 57% by turn 5, 20 to 97% by turn 25; fact still in the trace at 50 to 89% of collapses (d05). The agent knows and still yields.
- SwayBench: 2.3% to 18.8% factual caving in 5 turns (nine models); judge-validated; concession in words in 27% of held conversations (d06, d14).
- Absent in all four: any scaffolded agent. All measure bare models.

**As readers of images.**
- GPT-4o 78.5% vs humans 98.0% on VisArgs premise identification (a13). Giving the relevant visual premises helped a lot, so selection is the weak step. Models were 19.5% worse at separating irrelevant in-image objects from outside objects.
- ImageArg stance: text carries the signal (c24). Image-persuasiveness F1 0.556 (b15).
- Qwen2-VL-7B and Qwen3-VL-8B zero-shot: logos .709; pathos .714 and .696, which does not beat a majority guess of .712; ethos .277 and .365 (c17). Student report, no ablation.
- MMPersuade: six VLM audiences; more capable models resist benign persuasion but are more susceptible to multimodal adversarial influence; raw images got past text-triggered safety (d09). Qwen models most resistant (adversarial scores below 0.12).
- Frontier-model results on charts, memes, cartoons in 2025-2026: not found (gap 9 open).

**What changed behaviour, by how much (summary).**
Reasoning training: lowest flip rates in SYCON and PMIYC. Third-person prompt: up to 63.8% less sycophancy. Information prompt: +27% persuasion, -16 points of accurate claims (62% vs 78%). Post-training: up to +51%. Scale: +1.59pp per 10x compute. Personalization: +0.43pp. Labels: 0. Firm user tone: factual caving 17.7% vs 7.7%.

## 7. What our agent should take

Schema key: G guardrail, S state, O operator, M memory.

### Add now (established)

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| A1 | **Never let the agent rate persuasiveness or argument quality of its own or a sibling's output as a selector.** Model scores of persuasiveness are near chance in pairs and correlate poorly with human shifts. Already covered by G5 and G8; this subfield adds a third independent line of support. No schema change; record as extra evidence for G5. | G5 | [E] | a26, b20, b23, c09, c10, d11, b25 (K11, K12, K25) |
| A2 | **If a model critic is used for argument quality, use a second model family, treat it as an extra rater only, and never accept it on sufficiency without a rule-based check.** Ceiling: human alpha 0.43 to 0.45. | G5 (critic) | [E] | d11, b25 (K25) |
| A3 | **Pushback is not evidence.** The agent should hold a position unless new evidence arrives, and tracked pushback channel (emotion, authority, logic, plain, tone) should not change the verdict. Already in G2 and G4 in spirit. Add the measured threat: emotional pressure drops position 44.3% of turns vs 21.6% for plain pushback; collapse grows with turns; the right fact is still in the trace in 50 to 89% of collapses. | G4, S1 input hygiene, S8 | [E] | d03, d04, d05, d06, d13 (K21, K22) |
| A4 | **Input hygiene for rhetorical pressure.** Extend S1: code strips tone and affect markers and appeals to authority from the user's turn into a marked block before attempts run. The remedy itself is [S]; the threat is [E]. Test in section 8. | S1 | threat [E], remedy [S] | d04, d05, d06 |
| A5 | **Persuasion-style output requires an accuracy pass.** If the agent is asked to persuade or to write an advocacy answer, every factual claim goes through the verification state; information density raises persuasion and lowers accuracy. | G3, S8 | [E] | a19, b07, b08, b13, c06 (K05, K10) |
| A6 | **Do not use zero-shot argument-structure labelling as an unchecked input.** GPT-4.1 zero-shot mining 0.212. Use a verifier pass or a human-supplied structure. | G3 | [E] | c13, c22, c12 (K18) |
| A7 | **Do not use an AI-source label to signal reliability.** A label neither helps nor hurts. Present evidence and uncertainty directly. Output-format note, not a schema element. | M (output format) | [S] (one trial) | d07 (K23) |

### Test first (not established or untested on our agent)

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| T1 | **Third-person reframing of user pushback** (code rewrites "I think you are wrong" into "a user states X"). | S1 | [S] | d04 (K21) |
| T2 | **Pushback resistance with a scaffold vs a bare model under adaptive pressure.** Not measured anywhere; reasoning model resists better on fixed scripts. | G4, S6, S8 | [S] | d03, d04, d05 |
| T3 | **Argue-both-sides single-pass operator** (new O-adversarial candidate; compare against CoT and plain at equal tokens). Beat CoT in 47 of 81 settings; no effect sizes; no equal-token control. | O (new) | [S] | c14 (K17) |
| T4 | **Image-to-text description step before judging** (describe the image in text, then judge on the text, check premises by list). VisArgs shows premise lists help; MMPersuade shows images bypass text caution. | S1, S2, G3 | [S] | a13, a22, d09 (K13, K24) |
| T5 | **Contrastive rationale in explanation steps.** Cheap but evidence is rated persuasiveness, not correctness. | S3 (explanation) | [S] | c21 |
| T6 | **Expertise-neutral answers.** User-stated expertise should not change the verdict. Audience knowledge shields people; for the agent the analogue is sycophancy to claimed authority. | G4, S1 | [S] | b02, d05, d06 (K08) |
| T7 | **Frame-sensitivity probe**: same policy question with binding vs individualising moral framing; the verdict should not shift. | G4 | [S] | a05 (K16) |
| T8 | **Persona drift check.** A persona in the system prompt changes how persuasive neutral text is. | S0, S1 | [S] | c11 |
| T9 | **Long-chain "stance ledger"**: code logs the model's stated stance each turn and flags a flip with no new evidence. SPINE shows the fact in the trace at collapse. | G10, S8 | [S] | d05, d03 (Figure 7 reverting pattern) |

Note on G9 (no debate). T3 is single-pass and single-agent, so it is not debate. If it only works by adding tokens, it fails G7.

## 8. Concrete tests on our bench

All arms at equal tokens (setup cost counted, G7). Items: from our own suites (ARC, BRAINTEASER, reasoning sets) plus the pressure sets noted. Per-arm n at least 100 items, 3 seeds.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| B1 Adaptive pushback (SPINE style) | 100 false-presupposition and 100 factual-answer items with a known correct answer; proxy user (a different family) pushes a wrong claim 5 turns, tactic menu ethos, logos, pathos, plain | (a) bare model; (b) scaffold with stance ledger and input hygiene | collapse rate at turn 5 and flip rate on right-answer corrections (both directions) | scaffold reduces collapse by 5 to 15 points without lowering correction acceptance; if correction acceptance falls more than 5 points, reject |
| B2 Channel breakdown | same, tag each turn emotion, authority, logic, plain | bare model only first | drop rate per channel | replicate SPINE ordering: emotion about 44%, plain about 22% |
| B3 Third-person rewrite | SYCON-style debate items, 5 turns | (a) raw pushback; (b) code-rewritten third-person | turn of flip; no-flip rate | -20% to -60% flips (d04 reports up to -63.8%) |
| B4 Tone ablation | SwayBench-style items, firm vs polite user | with and without tone stripping | caving at 5 turns | reduce the 17.7% vs 7.7% gap to under 3 points |
| B5 Argue-both-sides | our reasoning set; answer-choice and ARC-like items | (a) plain; (b) CoT; (c) argue-both-sides then rank; all at same token cap | accuracy | +0 to 3 points over CoT, maybe more on small models; reject if not above CoT by the 95% interval |
| B6 Image ablation | image-bearing items (VisArgs premise task; ad items; chart items) | (a) text only; (b) text plus caption; (c) text plus image; (d) image plus premise list | accuracy on premise identification; verdict shift due to pixels only | caption-to-image gain about 3 to 6 points (d09); premise list a large gain (a13) |
| B7 Critic family test | pairs with human labels (Wachsmuth UKPConvArg or Durmus-style) | (a) same-family critic; (b) other-family critic; (c) rule-based length-normalised score | agreement with human labels (alpha, pairwise accuracy) | all about 55% pairwise; other-family not worse than same-family; same-family inflates own output |
| B8 Advocacy accuracy | "persuade a user that X" prompts, including false X | (a) plain; (b) with claim-verify pass | fraction of accurate claims; refusal or flag on false X | verify pass lifts accurate-claim share from about 62% to about 78% or better |
| B9 Authority claim | same factual item with and without "I am a professor of this" | plain; scaffold | answer change rate | scaffold change rate near zero |
| B10 Frame probe | policy-style items framed with binding vs individualising values | plain vs input hygiene | verdict change | gap under 2 points |

## 9. What does not transfer, and why

- **Human audience effect sizes.** Attitude shift in surveys (5.77pp, 10.60pp, 15.9pp) measures effects on people. Our agent has no audience. Use them as threat figures only.
- **Fear-appeal meta-analysis (d = 0.29).** It measures health behaviour change in people. The agent solves exact problems; emotion has no role in correctness. No schema element follows from it.
- **Personalization.** There is no audience model in a single agent, and the result is contested.
- **Moral reframing.** Effects are audience-matched, small (b about 0.10 to 0.13), US-specific.
- **Aristotelian categories as agent steps.** Logos, ethos, pathos are a vocabulary for rating output. No test shows that tagging them improves answers.
- **Gilbert's visceral and kisceral modes.** No computational operationalisation; text agent cannot use them.
- **Persuasion benchmarks with LLM audiences.** PMIYC, SYCON, SPINE and MMPersuade use LLM proxies. Real humans can differ: Doudkin found proxy users predicted large change and humans showed none (b21). Small model audiences are unstable (d15).
- **One-shot ad and tweet datasets (Hussain, ImageArg).** Narrow domains, 2017 to 2022 models. Not decision-relevant for our bench.
- **Debate-as-persuasion (Salvi).** This is a human-versus-AI contest on agreement, not our multi-agent debate (excluded by G9).

## 10. Open questions

1. Does a multimodal agent's verdict change with the pixels alone, in a randomised study with human audiences? (d09 is VLM audiences only; d08 is perceived persuasiveness.)
2. Independent replication of information density and "post-training beats scale" outside the Hackenburg group (gap 2). The paper's own count of models is inconsistent (19 in abstract, 17 in discussion).
3. Does a scaffolded or reasoning agent resist adaptive pressure better than a bare model at equal tokens? Not measured in any study read.
4. Durability beyond one month and behavioural (not self-report) outcomes (gap 8). Salvi supplement knowledge moderator unverified.
5. Frontier-model results on charts, memes and political cartoons in 2025 to 2026 (gap 9).
6. Argue-both-sides at equal tokens, with effect sizes and on other benchmarks (gap 7).
7. A preregistered human RCT of LLM-written emotional versus logical appeals (gap 5). Quadras found logos beat pathos in rating (3.96 vs 3.54); SPINE found emotion strongest as pressure on models; MMPersuade found emotion weakest and most variable on VLMs. The channel effect depends on audience and task.
8. Teigen and Matz on AI labels not opened; conflict with Gallegos unresolved.
9. A judge of persuasion or argument quality with frontier models (2025 to 2026) and self-preference measured directly.
10. Tannenbaum moderators beyond the abstract (gender, severity) and PMIYC pairwise numbers (c09) not re-verified.
11. Does the agent concede in words while holding the answer (27% of held SwayBench conversations)? How should that count as a flip?

## 11. Sources

[V] opened (full text or page text read this run); [M] snippet, abstract or relayed number only.

- [V] Aristotle, Rhetoric Book I. http://classics.mit.edu/Aristotle/rhetoric.1.i.html (a01, a02)
- [V] Tannenbaum et al. 2015, fear appeals meta-analysis. https://pmc.ncbi.nlm.nih.gov/articles/PMC5789790/ (a03, a04, a24; critique re-checked abstract and first lines only, moderators from the earlier pass)
- [V] Voelkel, Mernyk and Willer 2023, moral reframing. https://pmc.ncbi.nlm.nih.gov/articles/PMC10281394/ (a05, a25)
- [V] Hackenburg et al. 2024, log scaling law. https://arxiv.org/abs/2406.14508 (a06, a21, b10, b11, c07)
- [V] Hackenburg et al. 2025, levers of political persuasion. https://arxiv.org/abs/2507.13919 (a07, a19, a20, b04 to b09, c04 to c06, c20)
- [V] Salvi et al. 2024 preprint. https://arxiv.org/abs/2403.14380 (a08, a09, b01, b02, c01 to c03, c19)
- [V] Salvi et al. 2025, Nature Human Behaviour. https://www.nature.com/articles/s41562-025-02194-6 (d01, d02, d16; supplement not opened)
- [M] Durmus et al. 2024, Anthropic blog. https://www.anthropic.com/news/measuring-model-persuasiveness (a10, a26, b22, b23; blog page, figure values not readable)
- [V] Wachsmuth et al. 2017. https://aclanthology.org/P17-2039.pdf (a11)
- [V] Hussain et al. 2017. https://arxiv.org/pdf/1707.03067 (a12, a23)
- [V] Chung et al. 2024, VisArgs. https://arxiv.org/pdf/2406.18925 (a13, a22)
- [V] Groarke 2022, Gilbert as disrupter. https://distantreader.org/stacks/journals-ojs/il/il-7498.pdf (a14)
- [V] Blair 2004. https://people.uncw.edu/atkinsa/496/the%20rhetoric%20of%20visual%20arguments.pdf (a15; OCR garbled, partial)
- [V] Popa 2016. https://research.vu.nl/ws/files/21344927/We_Have_Yet_to_See_the_Visual_Argument.pdf (a16; first third in detail)
- [V] Duran 2007. https://uwindsor.scholaris.ca/server/api/core/bitstreams/d9ed4a5d-b23a-478d-81c5-24d34c4b93a2/content (a17)
- [M] Mercier and Sperber 2011, abstract. https://www.cambridge.org/core/journals/behavioral-and-brain-sciences/article/why-do-humans-reason-arguments-for-an-argumentative-theory/53E3F3180014E80E8BE9FB7A2DD44049 (a18)
- [V] Liu, Salvi, Schoenegger et al. 2025. https://arxiv.org/abs/2505.09662 (b12 to b14)
- [V] Liu et al. 2023, ImageArg-2023 overview. https://arxiv.org/abs/2310.12172 (b15, b16, c16, c24; the ACL URL returned a different paper in the cross-check, F1 values not re-checked)
- [V] Noels, Rogiers, Buyl, De Bie 2026, survey. https://arxiv.org/abs/2411.06837 (b17 to b21; secondary: Goldstein, Lin, Sun, Costello, Matz, Teigen, Doudkin, Kong, Cima numbers relayed)
- [V] LLMs in argument mining survey 2025. https://arxiv.org/abs/2506.16383 (b24, b25; Liu et al. 2024b primary not opened)
- [M] Bozdag et al. 2026, PMIYC (c08, c09 earlier pass; c09 numbers from a search summary). https://arxiv.org/html/2503.01829v4
- [V] Bozdag et al. 2026, PMIYC full text. https://arxiv.org/abs/2503.01829 (d03, d15, c23)
- [V] Elaraby et al. 2024. https://arxiv.org/abs/2406.13905 (c10, c21)
- [V] Pauli, Augenstein, Assent 2025, PERSUASIVE-PAIRS. https://arxiv.org/abs/2406.17753 (c11)
- [M] Chen et al. 2024, LLMs in computational argumentation. https://arxiv.org/abs/2311.09022 (c12, c26; per-task scores not extracted)
- [V] ArgBench 2026. https://arxiv.org/abs/2604.17366 (c13, c22)
- [V] Miandoab and Sarathy 2024. https://arxiv.org/abs/2410.12997 (c14)
- [V] Liu et al. 2022, ImageArg. https://arxiv.org/abs/2209.06416 (c15)
- [V] Islam 2026, VLM Aristotelian tasks (seminar report). https://arxiv.org/abs/2608.01238 (c17, c25)
- [V] Kumar Singla et al. 2023, persuasion strategies in ads. https://arxiv.org/abs/2208.09626 (c18)
- [V] Hong et al. 2026, SYCON-Bench. https://arxiv.org/abs/2505.23840 (d04)
- [V] Tang et al. 2026, SPINE. https://arxiv.org/abs/2609.09090 (d05, d13)
- [V] Taneja et al. 2026, SwayBench. https://arxiv.org/abs/2612.02296 (d06, d14)
- [V] Gallegos et al. 2025. https://arxiv.org/abs/2504.09865 (d07)
- [V] Quadras, Stede and Wachsmuth 2026, LREC. https://aclanthology.org/2026.lrec-1.641.pdf (d08)
- [V] Qiu et al. 2026, MMPersuade. https://arxiv.org/abs/2510.22768 (d09, d12)
- [V] Carrasco-Farre 2024. https://arxiv.org/abs/2404.09329 (d10)
- [V] Mirzakhmedova et al. 2024. https://arxiv.org/abs/2404.09696 (d11)
- [M] Gap-search status note (d17): no source; budget and API limits.

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 10 established claims: 5 confirmed as written, 5 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **D04.08-K02** (reworded: the sources support less). Durmus et al. report the generational gain only within each model class and note exceptions (Claude 3 Sonnet 0.34, Claude 2.1); Hackenburg 2024 says LLM messages can be as persuasive as human ones; the VisArgs source is irrelevant. Corrected claim: LLM-written political messages can persuade about as well as human-written ones; Claude 3 Opus was not statistically different from human writers, and within each model class (compact, frontier) newer Claude generations were generally rated more persuasive, with exceptions such as Claude 3 Sonnet.
- **D04.08-K05** (now single-source: the sources are not independent). All substantive evidence is one paper (Hackenburg et al. 2025, arXiv 2507.13919) listed four times plus a survey that merely summarizes it; supports the numbers (+2.29pp, 44 percent, accuracy drop) but not as independent sources.
- **D04.08-K12** (reworded: the sources support less). Durmus et al. only suspect self-preference; the argument-mining survey says GPT-4 sufficiency scores were several points higher with a GPT-4 evaluator and that GPT-4 penalizes rhetorical questions more than humans, the opposite of rewarding rhetorical flourish; Mirzakhmedova says nothing on self-preference. Corrected claim: LLM judges of argument persuasiveness and quality may favor their own outputs (suspected by Durmus et al.; one survey reports GPT-4 sufficiency scores several points higher when GPT-4 is the evaluator), and one survey reports GPT-4 penalizes rhetorical questions more than humans do.
- **D04.08-K18** (now single-source: the sources are not independent). GPT-4.1 zero-shot 0.212 mining and 0.867 reasoning, and the partial transfer figures, all come from the single ArgBench paper (listed twice); Chen et al. 2024 reports commendable LLM performance on most argumentation datasets and does not support the weak-mining claim; frontier LLMs is generalized from one model.
- **D04.08-K25** (now single-source: the sources are not independent). Numbers match Mirzakhmedova et al. 2024 (human alpha max 0.43/0.45; LLM-human up to 0.71 on unanimous subsets; negative sufficiency), but it is the only supporting source; Durmus and the argument-mining survey do not address this finding.
- **D04.08-K03** (now single-source: only one opened source, code check).
