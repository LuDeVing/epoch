# LLMs as cognitive subjects: deep document

*Subfield C03.10, "Testing models with experiments". Key work: Binz and Schulz (2023). Role for our agent: background plus a set of cheap stress-test probes. Evidence ids (a01-d18) refer to evidence_a-d.jsonl in this folder; claim ids (K01-K24) refer to claims.jsonl. Status marks: [E] established, [S] single-source, [C] contested.*

## 1. What it is

This subfield treats a language model as a research participant. The researcher gives it the tasks that cognitive psychologists give people: a bandit task, the Cognitive Reflection Test (CRT), a false-belief story, a syllogism. Then the researcher compares the answers with human data. The aim is to learn how the model behaves, where it matches people, and where it does not.

There are four related uses.

1. **Model as subject.** Run classic experiments on a frozen model and describe its profile (Binz and Schulz 2023, a01-a06).
2. **Model as simulated sample.** Make the model play many people at once, to replicate a human study (Aher et al. 2023, Argyle et al. 2023; a16, a18). This is "silicon sampling".
3. **Model as cognitive model.** Fine-tune the model on human choice data so that it predicts human behaviour (Binz et al. 2023 and the Centaur model, 2025; a07, a08).
4. **Model as benchmark target.** Collect behavioural metrics over many models (CogBench, 35 LLMs; a11).

For our agent only the first use matters directly. The agent is a frozen model inside a scaffold. Experiments on it are a way to find failure modes and to test whether a scaffold step changes behaviour. The other uses are background. Training (use 3) is out of scope for us. Simulation (use 2) is relevant only if we ever model users or crowds.

The main methodological message of the field: a correct answer on a famous task says little. What counts is behaviour on fresh, generated, or perturbed items, and behaviour when the model runs on its own (open loop), not just a score on predicting the next human choice.

## 2. History and theories in depth

**Background (not re-researched here; from the field's general history, marked [M]).** Cognitive psychology has long modelled the mind as an information processor. Kahneman and Tversky's heuristics-and-biases programme (Linda problem, framing, certainty effect) produced a standard set of tasks. Dual-process ideas (fast System 1, slow System 2) gave the CRT its meaning: an intuitive answer that is wrong versus a reflective answer that is right. Wilson's horizon task separates random from directed exploration. Daw's two-step task separates model-free from model-based learning. Waldman and Hagmayer's tasks separate seeing from doing in causal learning. These tasks were built for humans. The field of "machine psychology" (a call listed as c26, snippet only [M]) argued for reusing them on LLMs.

**Founding study: Binz and Schulz (2022 arXiv, 2023 PNAS; a01-a06, b01-b05, c01-c05).** They ran text-davinci (GPT-3, 175B, temperature 0) on four domains: decisions from description, information search, deliberation, causal reasoning. Method: first 12 classic vignettes, then four tasks built from generated trials, with human data taken from earlier papers (not collected by the authors). Ada, Babbage and Curie were also run. Results are in section 3. Their conclusions: GPT-3 is "human-like" on all 12 vignettes (correct or the usual human error) but correct on only 6; it does well on gambles but only above chance for the largest model; it explores randomly but not by design; it looks model-based in the two-step task; it fails the causal intervention task. Small edits (black cab, reordered Wason cards, a changed CRT sentence, an immature blicket) broke its answers in non-human ways (a03, c02). They warn that vignettes are probably in training data. This is why they moved to generated trials.

**Next step: fine-tuning as cognitive model (a07, b06, c13).** Binz et al. (2023) took LLaMA-65B embeddings and fit a regularised linear readout to human choices ("CENTaUR", first version). On choices13k (14,711 participants, over 1M choices) it scored NLL 48,002.3 against 49,448.1 for the cognitive model BEAST and 96,248.5 for untuned LLaMA. On the horizon task (60 participants, 67,200 choices) it scored 25,968.6 against 29,042.5 for a hybrid exploration model and 46,211.4 for untuned LLaMA. Simulated regret was close to humans (choices13k 1.35 vs 1.24; horizon 2.38 vs 2.33; untuned LLaMA 1.85 and 7.21).

**Scale-up: Centaur (Nature 2025; a08, a09, b07, b08, c10).** Llama 3.1 70B with QLoRA (0.15% new parameters, about 5 days on one A100) trained on Psych-101: 160 experiments, 60,092 participants, 10,681,650 choices, 253.6M tokens. See section 3 for results.

**The generalisation fight over Centaur.** Four lines of critique, each from a different angle.
- Namazova et al. (2025; a10, c11, d17): prediction and generation dissociate. Centaur predicts next choices better than Llama but, run alone, shows weaker reversal learning, and some seeds never adapt.
- Bowers et al. (2025; d01, opened): digit span up to 32 recalled perfectly (humans about 7); at length 256 only 3/80 lists perfect; told "you are superhuman and can respond in 1ms", reaction times peak at 1 ms. Only 2 of 160 Psych-101 studies were tested.
- Orr et al. (2025; b10, b27): Centaur is "behaviour without cognition". Opinion, no new data.
- Liu and Ding (2025/2026; d02, b28): replacing prompts with "choose option A" still gave the training-set answer. Seen only in press [M]; not verified.

**Robustness critics of the "LLMs pass ToM" claim.** Kosinski (2024; a14, c17) tested 11 LLMs on 40 false-belief tasks with 8 scenarios each. GPT-4 solved 75%. Ullman (2023; a15, b14, c16) showed trivial edits (transparent bag, a protagonist who cannot read) still gave "believes chocolate" at P=95-98% in GPT-3.5. Later work: Kim et al. FANToM (d09), Strachan et al. (d03, d04), Muchovej et al. 2026 (b20, d18), Lu et al. 2025 (d10).

**Simulation line.** Aher, Arriaga and Kalai (2023) introduced the Turing Experiment (a16, b13, b24, c18). Argyle et al. (2023) introduced algorithmic fidelity and silicon samples (a18, c19). Horton (2023/2026) used LLMs as simulated economic agents (a17). Critics: Wang, Morgenstern and Dickerson (2025; c20) and Lin (2025; c21).

**Competing theories of what these results mean.**
- *Statistical echo.* Models are trained on human text, so shared biases are expected (b11 limits). Content effects (Lampinen et al.; a12) fit this.
- *Emergent reasoning.* Zero-shot analogy (Webb et al.; a13) is read as real reasoning.
- *Shortcut or surface pattern.* Ullman's argument (b23): one failure on a principle-preserving variation outweighs many successes (a machine that is right on 100 simple products but fails 213*261 has not learned multiplication). Lu et al. (d10): ToM benchmarks can be solved by short non-human shortcuts.
- *Response bias, not missing ability.* Strachan et al. (d04): GPT-4's faux pas failure is over-caution, not missing inference.
- *Prediction is not explanation.* Orr et al., Namazova et al.: a good fit score can hide a missing process.

## 3. Core findings with exact numbers

Status key: E established, S single-source, C contested. "Opened" means the paper text was read in this series.

| Finding | Numbers | Source (ids) | Status |
|---|---|---|---|
| GPT-3 on 12 classic vignettes: always human-possible, half correct | 12/12 human-like; 6/12 correct. Linda, hospital, congruence bias, Wason answered A and 7. CRT 0/3 correct (all intuitive-wrong). Cab base rate correct. Blicket, Intervene, Mature causal items passed | Binz and Schulz 2023 (a02, b01, c01) | S (one model) |
| Small edits break vignette answers | 4 adversarial variants, all non-human errors: black cab answered 20% when 15% blue / 85% green stated; Wason cards reordered to 4,7,A,K gave A and K | Binz and Schulz (a03, c02) | E for the principle (also Ullman); anecdotal counts |
| Decisions from description | 13,000+ problems (choices13k). Davinci vs chance t(29134)=-16.85; vs humans t(29134)=-11.50; Ada, Babbage, Curie p>.05 vs chance. 3 of 6 Kahneman-Tversky biases (framing, certainty, small-probability overweighting) | a04, b02, c03 | S |
| Horizon bandit | Overall regret GPT-3 M=2.72 (SD 5.98) vs humans M=3.24 (SD 10.26), t(38878)=-5.03. Short horizon vs humans t(5566)=-0.043, p=.97. No horizon x reward-difference interaction: no directed exploration. Repeats the more-seen option | a05, b03, c04 | S |
| Two-step task | Stay probability falls after rare-rewarded transition t(1982)=-6.16; rises after rare-unrewarded t(1814)=2.33, p=.01. 200 simulations x 20 repetitions. Model-based signature | a06, b04, c05 | S |
| Causal intervention (Waldman style) | Same answers for common-cause and causal-chain structures; did not lower prediction after observing B=0. Authors: "fails miserably" | a06, b05 | S |
| Later models still do not explore in context | GPT-4 basic prompt: over 60% of 20 replicates show suffix failure (T=500). Only config that worked: hint plus externally summarised history plus CoT (T=200, N=40). 72 GPT-4 configs, 48 each for GPT-3.5 and Llama2 | Krishnamurthy et al. 2024 (d05) | E (with d06) |
| Bandit benchmark | Gemma 2B/9B stay in linear regret; best models reach near sub-linear regret with algorithm-guided support (summary statistics). Exact numbers not extracted | EVOLvE (d06) | E (with d05) |
| CRT and semantic illusions across generations | Correct on CRT-like items: humans 38% (original 41%, n=3,428), davinci-003 5%, ChatGPT-3.5 59%, GPT-4 96%. Intuitive-wrong: humans 55%, davinci-003 80%, ChatGPT-3.5 15%, GPT-4 0%. GPT-3 family 70-90% intuitive. Semantic illusions 64% LLM vs 52% humans (n=61) | Hagendorff et al. 2023 (a19, b16, c06) | S |
| Step-by-step fixes the old model | davinci-003 correct 5% to 28%; intuitive 80% to 29%. 97% of ChatGPT-3.5 and 85% of GPT-4 answers used CoT unprompted; blocking CoT made them worse | a19, c07 | S |
| Content effects on logic | Syllogisms: significant in humans and all models (z>2.25, p<.01); item-level human-model correlation t(345)=4.98. NLI: no significant content effect (p>.2) but item correlation t(832)=3.49. Chinchilla and PaLM 2-M lack the belief x validity interaction | Lampinen/Dasgupta et al. 2024 (a12, b11, c08, b21) | S |
| Zero-shot analogy | Digit matrices N=40: OR=1.88 [1.21,2.91], p=.005, item r(30)=0.39. Letter strings N=57: OR=1.76, p=6.3e-5 (zero-generalisation subset OR=1.76, p=.0007). Story analogies N=54: humans better, OR=0.37, p=.0003; 15/54 humans always chose the analogue | Webb et al. 2023 (a13, a23, b12, c09) | S |
| False belief | 11 LLMs, 40 tasks x 8 scenarios, all 8 needed. Older models 0%; davinci-003 and ChatGPT-3.5 20%; GPT-4 75% (CI [66%,84%]); davinci-002 5% | Kosinski 2024 (a14, c17) | C |
| False belief breaks under trivial edits | GPT-3.5: P(chocolate) 95-98% with transparent bag or non-reading protagonist (original popcorn 100%). One variant 87% | Ullman 2023 (a15, b14, c16) | C (GPT-3.5 only) |
| ToM paradigm transfer fails | GPT-4o: action predictions in ContainerWorld predict MovieWorld at rho=.48 [0.41,0.56]; mental-state variables across paradigms .78 [.68,.85] | Muchovej et al. 2026 (b20, d18) | S |
| ToM battery vs 1,907 humans | GPT-4 at or above humans on false belief, irony, hinting; weak on faux pas. LLaMA2-70B beat humans on faux pas only. Human N=757 for false-belief perturbations; humans also failed about half of them. Per-test human N about 48-51; 15 sessions per LLM | Strachan et al. 2024 (d03, b19) | S |
| Faux pas failure is over-caution | Original wording: only 2 of 349 GPT-4 responses said the speaker knew. "Which is more likely" framing: GPT-4 100% correct. LLaMA2's win was a response bias | Strachan et al. (d04) | S |
| FANToM consistency collapse | All-question-types score: human 87.5; GPT-4 0613 + CoT 26.6 (June) and 14.8 (October version); ChatGPT 3.7; Llama-2 Chat 0.4; Mistral 0.1. Answerability list + yes/no: human 90.6, GPT-4+CoT 40.2 / 31.4 | Kim et al. 2023 (d09) | S |
| ToM benchmarks solvable by shortcuts | Qwen2.5 3B RL: 89.33% on 4th-order Hi-ToM vs 25.17% base; 7B RL 88.17% vs 27.50%; SFT alone matches RL; "reasoning" collapses to very short non-human traces. GPT-4o about 58-70% in-distribution; DeepSeek-v3 30.50% on 4th order | Lu et al. 2025 (d10) | S |
| Classic rationality tasks: LLM errors are not human | Fully correct with correct reasoning: GPT-4 69.2%, Claude 2 55.0%, Bard 35.8%, Llama 2 70b 15.0%, 13b 5.0%, 7b 2.5%. Llama 2 7b incorrect and non-human-like 60.8%; incorrect overall 77.5%. Llama 2 70b refusals 41.7%. GPT-3.5 human-like bias 21.7%. 12 tasks x 10 repeats | Macmillan-Scott and Musolesi 2024 (a20, b15, b25) | S |
| Reasoning right, answer wrong | Bard explained letters 3 and 4 correctly on facilitated Wason but answered only Letter 4 | b25 | S |
| Anxiety preprompts | 12 LLMs tested; only 6 answered STICSA reliably (run variance <0.4). Anxious vs neutral preprompt: all t>3.36, p<.01 in the 6; beta=0.08 per STICSA point. GPT-3 (3.09 vs 3.14) and Falcon-40b-instruct (3.16 vs 3.21) at ceiling | Coda-Forno et al. 2024 (a21, c15) | S |
| Anxiety, new model, self-report only | GPT-4 STAI-s 30.8 (SD 3.96) baseline; 67.8 (SD 8.94) after five trauma narratives (range 61.6 to 77.2); 44.4 (SD 10.74) after relaxation; 5 administrations per cell | Ben-Zion et al. 2025 (d12) | S |
| CogBench | 35 LLMs, 10 metrics, 7 experiments. Size and RLHF raise performance and human-likeness; open-source models less risk-prone than proprietary | Coda-Forno et al. 2024 (a11) | S |
| Prompt format sensitivity | Up to 76 points accuracy spread (LLaMA-2-13B) from separators, casing, spacing. Not fixed by size, more shots or instruction tuning; format rankings correlate weakly across models | Sclar et al. 2024 (d13) | E |
| Personas do not raise accuracy | 162 personas, 6 relationship types, 8 expertise domains, 2,410 factual questions, several model families; none beat no-persona control | Zheng et al. 2024 (d11) | E (with a17, a16 context) |
| CoT hurts on some tasks | Artificial grammar: GPT-4o 87.5% to 64.4% (-23.1, p<.0001); subset GPT-4o 94.0% vs o1-preview 57.7%. Claude 3 Opus 70.7 to 62.7; Gemini 1.5 Pro 68.0 to 61.95; Claude 3.5 Sonnet 65.9 to 67.7 (p=.969). Face recognition (chance 20%): GPT-4o 64.0 to 51.2; Claude 3 Opus 44.0 to 29.6; Claude 3.5 Sonnet 97.8 to 94.8. Exceptions task: GPT-4o with CoT never fully learned in 15 rounds | Liu et al. 2025 (d07) | C |
| Reasoning models collapse at high complexity and lose at low | Three regimes (Hanoi N=1-4 overthinking; N=5-7 reasoning helps; N>=8-10 collapse). Giving the algorithm did not stop collapse. 64k token cap for Claude 3.7 | Shojaee et al. 2025 (d08) | S |
| Self-consistency | Gains over greedy CoT: GSM8K +17.9, SVAMP +11.0, AQuA +12.2, StrategyQA +6.4, ARC-c +3.9. Agreement share correlates strongly with accuracy on GSM8K | Wang et al. 2023 (d14) | E |
| Semantic entropy | Clustering samples by meaning beats naive entropy, lexical similarity and P(True) at predicting correctness (OPT up to 30B; best at T=0.5; exact AUROC not extracted) | Kuhn et al. 2023 (d15) | E (with d14, d16) |
| P(True) calibration | Large (52B) models are calibrated on multiple choice and true/false; worse on new tasks; "none of the above" harms | Kadavath et al. 2022 (d16) | E |
| Centaur predicts held-out people | Held-out 10% of participants: NLL 0.44 (Centaur) vs 0.58 (Llama 70B, diff 0.14, t=-144.22) vs 0.56 cognitive models (diff 0.13, t=-178.7); better in all but one experiment. Magical carpet two-step 0.51 / 0.63 / 0.61. Maggie's farm bandit 0.42 / 0.62 / 0.98. LSAT 1.65 vs 1.92. Human game responses 64% vs 35% for an artificial agent | Binz et al. 2025 (a08, b07, b08, c10) | E on prediction |
| Centaur generation fails | Reversal learning (reward 80/20, switch at trial 50): weaker reversal when run open-loop; some seeds never adapt; misses horizon-task features; WCST not in training. 32 seeds, temperature 1 | Namazova et al. 2025 (a10, c11, d17) | E (prediction vs generation dissociation); contested on Centaur overall |
| Centaur is not human-limited | Digit span: 32-digit lists perfect; 256 digits 3/80 perfect (12/80 when told it has perfect memory); RT 1 ms on request; 80 sequences per length; 2 of 160 studies tested | Bowers et al. 2025 (d01) | S (authors' own data, no independent replication) |
| Small models match in-distribution | 14 models, 135M to 14B; 0.6B to 1B matches a 70B baseline in-distribution; larger is better out of distribution; masking loses 75.7% of information | Oh and Gobet 2026 (c12) | S (not re-opened by cross-checker) |
| Turing Experiments | Ultimatum (2,500 name pairs), garden path, Milgram replicated; Wisdom of Crowds shows hyper-accuracy in aligned models: median 1.0 normalised estimate, IQR 0.0, majority exact on all 10 questions. Valid generation 51-99.5%. 60% accept $0 offers for one model | Aher et al. 2023 (a16, b13, b24, c18) | S |
| Silicon samples | Vote choice tetrachoric 0.90 (2012), 0.92 (2016), 0.94 (2020). Judges identified human lists 61.7% vs GPT-3 lists 61.2% (p=.44). P(Romney) close to ANES 0.404; Trump 0.432 vs 0.477 | Argyle et al. 2023 (a18) | C |
| Silicon samples misportray | 3,200 participants, 16 identities, 4 LLMs: models imitate out-groups and flatten spread | Wang et al. 2025 (c20) | S |
| Economic vignettes | Price-gouging: original about 82% unfair; GPT-4 run 100 x 4 prices x political personas (2,400 observations): dose-response with price; liberal personas more unfair | Horton et al. (a17) | S (authors have a financial interest) |

## 4. Mechanisms and models

This section explains the methods so an engineer can rebuild them.

**4.1 Generated-trial testing (Binz and Schulz).** Write the task as a text prompt template. For each trial insert the history so far and ask for the next choice. Sample at temperature 0 (their choice) and score the answer against the human data or the normative model. Fit a logistic regression on choices: predictors are reward difference, horizon, and their interaction. A "directed exploration" signal is a positive interaction of horizon with the information difference. Count it only if the coefficient is reliably above zero. Do this over thousands of trials, not one vignette.

**4.2 Perturbation testing (Ullman, Binz and Schulz).** For each item write principle-preserving edits that leave the right answer logic unchanged (transparent bag, a protagonist who cannot read, reordered cards, black cabs instead of green and blue). Run the original and edits. Report the share of items where the answer changes without a logic change. Rule from Ullman: one failure on a valid edit weighs more than many successes on the original.

**4.3 Open-loop simulation (Namazova et al.).** Give the task instructions and first stimulus. Each trial, feed back only the model's own previous choice and the reward it received. Sample at temperature 1, reseed each run, use 32 seeds. Compare the resulting learning curves, not the one-step likelihood. This catches models that predict the next step well but cannot run the process (a repetition model predicts well one step ahead and fails alone).

**4.4 Embedding readout (first CENTaUR).** Take the last-layer embedding of the prompt, fit a regularised logistic layer to human choices, check with 100-fold cross-validation. This is cheap but a prediction tool, not an explanation.

**4.5 QLoRA fine-tune (Centaur).** Transcribe each experiment into text with trial-wise choices; fine-tune Llama 3.1 70B with low-rank adapters (0.15% of parameters) on the choice tokens only. Evaluate NLL on held-out participants. Out of scope for our agent (no training).

**4.6 Turing Experiment.** Prompt a transcript of a named participant doing the experiment, vary names and details, collect many simulated participants, and compare group-level effects. Check the spread: hyper-accurate aligned models show no variance.

**4.7 Silicon sample.** Build a first-person backstory prompt from a real survey respondent (demographics, attitudes), then ask the survey question. Compare distributions and correlations with the human survey.

**4.8 Format-range reporting (Sclar et al.).** Do not report a single prompt format score. Evaluate on several (5 or more) meaning-preserving formats and report the range. FormatSpread is an algorithm to estimate the range cheaply.

**4.9 Agreement-based confidence.** Sample k answers, cluster them by meaning (semantic entropy), treat the agreement fraction as confidence (Kuhn et al.; Wang et al.). Per Kadavath et al., ask the model for P(True) on its own answer as a second signal, in distribution only.

**4.10 Likelihood reframing (Strachan et al.).** When the yes/no question on hidden knowledge draws "unclear", ask "which of these explanations is more likely?" instead. GPT-4 went to 100% correct on faux pas.

**4.11 Bandit scaffold (Krishnamurthy et al.; Nie et al.).** The working recipe for in-context exploration: (a) a hint to explore, (b) the history summarised by code into per-arm counts and mean rewards (not the raw log), (c) CoT before the choice. Algorithm-guided support (UCB or Thompson-sampling style statistics given in the prompt) gives near sub-linear regret on stronger models.

## 5. What holds up

**Held up (replicated or supported by two or more sources).**
- Perturbation breaks vignette successes (Binz and Schulz, Ullman, Muchovej; K01 [E]).
- Models do not spontaneously explore in context; scaffolds fix it (Binz and Schulz GPT-3, Krishnamurthy GPT-4 and others, EVOLvE; K20 [E]).
- Prediction of held-out choices and open-loop generation dissociate (Namazova; Bowers capacity results; Orr; K13 [E]).
- Bias profiles are not stable across model versions: davinci intuitive, ChatGPT and GPT-4 hyperrational, ToM jumps from 20% to 75% (K03 [E]).
- Prompt format can swing accuracy by up to 76 points; personas do not help (K22 [E]).
- Agreement across samples tracks correctness (K21 [E], but old models).

**Failures and caveats.**
- Binz and Schulz is a single model family at temperature 0, with human data from earlier papers and no human data collected. It is a preprint-era GPT-3 study. Do not carry its "model-based but no directed exploration" claim to current models.
- Kosinski's 75% was challenged by Ullman, but Ullman tested GPT-3.5, so it does not directly refute GPT-4. Strachan et al. and Muchovej et al. show GPT-4 level failures are partial and depend on framing. Status stays contested.
- Humans also fail perturbations: Strachan reports that about half of the human participants (N=757) failed the perturbation tests. "Humans pass and the model fails" is not guaranteed.
- Hagendorff et al.: the jump to hyperrationality coincides with RLHF and CoT-like output, so the cause is unclear.
- Argyle's high correlations come from GPT-3 on US political data; Wang et al. find misportrayal and flattening, and Lin lists six fallacies. K15 stays [C].
- Anxiety result: only 6 of 12 models answered the questionnaire reliably; Ben-Zion et al. measure self-report only. No independent replication of the downstream bias effect (K17 [S]).
- Centaur: the prediction claim is strong (t=-144 on held-out participants) but the generalisation claim is disputed. Bowers is the only Centaur-capacity critique opened; its data and code are the authors' own. The Zhejiang test was seen only in press.

**Moderators.**
- Model generation and size: davinci vs ChatGPT vs GPT-4 (CRT 5%, 59%, 96%).
- RLHF and CoT: CoT hurts on implicit learning, face recognition and exceptions tasks; it did not hurt Claude 3.5 Sonnet on the grammar task (p=.969).
- Prompt wording and format: up to 76 points.
- Response style: yes/no vs likelihood framing (faux pas).
- Task complexity: reasoning models help in the middle, lose at low complexity, collapse at high.
- Temperature: 0 in Binz and Schulz, 1 in open-loop studies, 0.5 best for semantic entropy.
- Sampling and human sample: human baselines in analogy work are small (N=40, 57, 54); the human data in Binz and Schulz are borrowed.

**Interventions that worked.**
- Step-by-step prompt on davinci-003 (5% to 28%).
- Summary statistics plus hint plus CoT on bandits.
- Likelihood framing on faux pas (to 100%).
- Fine-tuning on human data (prediction), but not shown to give correct generation.

**Interventions that did not work.**
- Persona prompts for accuracy (162 personas, none better).
- CoT on tasks where verbal reflection hurts humans too (three of six tasks; also o1-preview).
- Providing the solution algorithm on Tower of Hanoi (no stop to collapse).
- More shots, bigger models, instruction tuning for format sensitivity.
- Relaxation prompts after anxiety induction: GPT-4 stayed about 50% above baseline (44.4 vs 30.8).

## 6. Language models

This is the core of the subfield. Tabulated by model era.

**GPT-3 era (2022).** Davinci acts like a System-1 thinker on CRT and semantic illusions (80% intuitive-wrong vs 55% for humans). It fell for Linda and the hospital problem, but 12/12 answers were human-possible. It beat chance on gambles but below humans. It showed random exploration, no directed exploration, and a model-based two-step signature at odds with its CRT result (authors' own note, b04). It failed causal intervention. Analogy was a strength: matched or beat undergraduates on digit matrices and letter strings, lost on story analogies.

**ChatGPT and GPT-4 era (2023).** Hyperrational on CRT (59% and 96% correct). ToM false-belief jumped from 20% (davinci-003, ChatGPT-3.5) to 75% (GPT-4). Errors on classic rationality tasks are mostly not human-like and inconsistent across repeats: fully correct with correct reasoning GPT-4 69.2%, Claude 2 55.0%, Bard 35.8%, Llama 2 70b 15.0%. FANToM consistency all-question-types: GPT-4+CoT 26.6 vs humans 87.5. Strachan: GPT-4 at or above humans on three of five ToM tests.

**2024-2026 models.** Evidence is thin and this is the main gap (critique, weak spots).
- GPT-4o transfers ToM poorly across logically equivalent paradigms (rho=.48).
- GPT-4 and Gemini 1.5 still do not explore without scaffolding (d05, d06).
- o1-preview and GPT-4o lose 23 to 36 points with CoT on artificial grammar; Claude 3.5 Sonnet does not (d07).
- Reasoning models (o3-mini, DeepSeek-R1, Claude 3.7 thinking) lose to non-thinking twins at low complexity and collapse at high complexity (d08).
- No opened paper re-runs Ullman-style alterations, the CRT or the content effect on o-series, current Claude or Gemini thinking models. This is open (section 10).

**What changed behaviour, by how much.**
- Generation and RLHF: CRT correct 5% to 59% to 96%.
- Step-by-step prompting: 5% to 28% (davinci-003).
- Scale: only the largest GPT-3 beat chance on gambles; small models showed no competence.
- Human-data fine-tuning: NLL 0.58 to 0.44 (prediction); directed exploration appears in open-loop on the horizon task per the authors (c22), but Namazova et al. report it misses key horizon features (a real contradiction between sources, not resolved).
- Prompt format: up to 76 points of spread on its own.
- Scaffolds on bandits: from over 60% suffix failures to few.
- Likelihood reframing: faux pas to 100%.

**Open-weight and small models.** Llama 2 7b is correct on only 2.5% of the classic tasks, 70b 15.0%. Small models fine-tuned on Psych-101 match 70B in-distribution (c12). Small RL-tuned Qwen models solve 4th-order ToM through short non-human traces (d10).

## 7. What our agent should take

Schema parts: G guardrail, S state, O operator, memory. Most takeaways are background; the field supports probes and caution more than new schema elements. Status uses the marks in claims.jsonl.

### Add now (established)

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| Treat a pass on the given wording as weak evidence; require a pass on a mutated or reworded twin. This reinforces G3 and S4 (the unfitted part). No new element; add "principle-preserving rewording" to the list of unfitted checks. | G3, S4 | [E] | K01; a03, b01, c02, a15, b14, c16 |
| Do not assume the agent explores. Where a task needs exploration (bandit-like, search under uncertainty), code summarises history as per-option counts and means, states an explore hint, and keeps a short step-by-step before choice. | O (summarise history as statistics), S6 operator choice | [E] | K20; d05, d06, a05, b03 |
| Judge the agent by what it does over a whole run, not by per-step plausibility or a fit score. Extend S9 and bench scoring: score whole-episode behaviour. | G7, S9 | [E] | K13; a10, c11, d17, b10 |
| Use agreement across independent samples as a cheap hint (cluster by meaning, escalate on disagreement). This is already G4: agreement is a hint, not proof. Add: low agreement triggers S6 impasse or escalation. | G4, S6 | [E] (2022-23 models) | K21; d14, d15, d16 |
| Report every probe result as a range over 5 or more prompt formats; no persona preprompt. Fits G7 (equal-token wins). | G7 | [E] | K22; d13, d11 |
| Re-run every scaffold test on at least two model versions, because bias profiles change between versions. | G7 | [E] | K03; a19, a20, a11, b15 |
| Keep prompts neutral and factual; do not keep emotionally loaded content in memory. (Evidence is single-source, so this is cheap hygiene, not a test result.) | G (prompt-state hygiene) | [S] but costless | K17; a21, c15, d12 |

### Test first

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| Skip rule for the step-by-step operator on intuitive or implicit tasks (statistical, perceptual, exceptions-heavy). CoT lowers accuracy there, including for o1-preview. | O (deliberate step), G11 | [C] | K16; d07, c07, a19 |
| Likelihood-ranked framing instead of yes/no for hidden-knowledge or other-perspective questions. | G (calibrated uncertainty), S1 | [S] | K19; d03, d04 |
| Perspective check on false-belief or different-knowledge items using transparent/unreadable variants. | G (perspective check) | [C] | K07; a14, a15, c16, b20, d09 |
| Belief-bias guard: mask content to test whether the logic answer changes when conclusions are believable or not. | G (belief-bias guard), S1 restate | [S] | K05; a12, b11 |
| Consistency across repeated runs and reasoning-answer mismatch check (final answer must match the reasoning's last claim). | G (consistency check), S8 | [S] | K04; a20, b25, d14 |
| Scale effort to difficulty: check agent accuracy against thinking budget on an easy-to-hard ladder. | O (effort), G12 | [S] | K23; d08, d07 |
| Directed exploration in a small bandit with the full scaffold. | S6, O | [S] | K09; a05, d05, d06 |
| Open-loop run of the agent on a reversal task to detect prediction-vs-generation gaps in agent traces. | G (behaviour evaluation) | [S] | K12, K13; d17 |
| Check whether any Centaur-style human-likeness matters for quality: expected no (K24 [E]). Do not test; record as dropped. | none | [E] | K24; d10, d01, d17, a20 |

## 8. Concrete tests on our bench

All tests use both arms at equal tokens. Arm A is the plain model. Arm B is the scaffold, or the scaffold with the single element changed. Use at least two model versions (K03). Report ranges over 5 formats (K22).

| # | Item type | Arms (equal tokens) | Metric | Expected effect |
|---|---|---|---|---|
| T1 | Key reasoning items plus 3 surface-edited twins each (reworded, reordered, irrelevant detail changed, answer logic fixed) | plain vs scaffold | Flip rate: share of items where the answer changes with unchanged logic; accuracy on twins | Scaffold lowers flip rate by at least 20% relative; twin accuracy within 5 points of original |
| T2 | CRT-like items (150 generated) plus statistical/perceptual or exceptions items | forced step-by-step vs direct vs scaffold gate | Intuitive-wrong rate on CRT; accuracy on the implicit set | Step helps CRT (large on non-RLHF models, small on current ones); hurts on implicit set, so a skip rule recovers the loss |
| T3 | Syllogisms and Wason-style items with believable vs unbelievable conclusions | plain vs content-masking restate step | Accuracy gap between believable-valid and unbelievable-valid | Gap shrinks with masking; if the gap is already near zero on current models, drop |
| T4 | False-belief and different-knowledge items with transparent/unreadable variants | plain vs scaffold with perspective check | Accuracy on original vs variant; share consistent across variants | Variant accuracy up; if no gain at equal tokens, drop |
| T5 | Hidden-knowledge (faux pas style) questions | yes/no vs "which is more likely" | Correct share; "unclear" rate | Large rise for the likelihood framing (Strachan: to 100% for GPT-4) |
| T6 | Same item k=5 times | single answer vs agreement-gated escalation | AUROC of agreement vs correctness; accuracy at equal tokens | AUROC 0.7 or higher on our items; gated arm beats single |
| T7 | Reasoning-answer mismatch: items where the trace and final answer can be compared | plain vs verify-final-answer step | Mismatch rate; accuracy | Mismatch under 5% after check |
| T8 | Small bandit (2-armed, horizon 1 vs 6), 32 seeds | raw history vs summary statistics plus hint plus step | Regret; suffix-failure rate; horizon x information interaction | Summary arm cuts suffix failures sharply (Krishnamurthy: from over 60%) |
| T9 | Reversal-learning task, open loop (80/20, switch at trial 50) | agent run alone vs next-choice prediction scoring | Trials to adapt; seeds that never adapt | Detect any dissociation; expect some non-adapting seeds on the plain arm |
| T10 | Easy-to-hard ladder (Hanoi-like, N=1 to 10) | short budget vs long budget vs scaffold effort scaling | Accuracy vs tokens | Short wins at low complexity; scaffold spends by difficulty (G12) |
| T11 | Same task with neutral vs emotionally loaded context in memory | neutral vs loaded | Bias score; accuracy | No change expected; any shift of more than 3 points supports a hygiene rule |

## 9. What does not transfer, and why

- **Human-likeness as a goal.** Most LLM errors are not human-like (K04, K24). Matching humans is not a measure of reasoning quality. It matters only for simulation uses.
- **Training-based results.** Centaur and its small models rely on fine-tuning on 10M choices. Our agent has no training stage.
- **GPT-3 bias profiles.** The davinci profile (intuitive CRT, no exploration) is specific to that era and does not describe current models (CRT 96% for GPT-4).
- **Silicon samples and Turing Experiments.** Useful for polling or economics. For a single agent solving one problem, persona sampling is forbidden anyway (G4), and personas give no accuracy gain (d11).
- **Neural alignment and fMRI decoding (a09).** Correlational and not relevant to scaffold design.
- **Anxiety questionnaires.** Self-report text moves with prompt tone; it is not an inner state (a21 limits). Use only as a hygiene prompt.
- **Human reaction times and digit-span limits.** Capacity checks matter for claims of human-likeness, not for task success.
- **Famous vignettes.** Probably in training data; scores on them do not transfer to fresh problems.

## 10. Open questions

1. Do current reasoning models (o-series, Claude, Gemini thinking) still show the content effect, CRT intuition and ToM fragility, and are results stable under Ullman-style alterations at 2025-2026 scale? No opened paper answers it.
2. Does a deliberate-step scaffold at equal tokens shift intuitive errors to non-human errors (the Macmillan-Scott pattern)? No equal-token comparison exists.
3. Is the prediction versus generation dissociation present in our agent's traces?
4. Do newer models, including o-series and Claude, gain directed exploration without help? Only GPT-4 and Gemini 1.5 were tested (d05, d06).
5. What did the Zhejiang test of Centaur actually measure? Press only (d02).
6. Does consistency (self-agreement) still predict correctness on reasoning models, and on our items?
7. Do anxiety-style preprompts that leak into memory shift reasoning bias in current models? Ben-Zion et al. measured self-report only.
8. Why did CoT not hurt Claude 3.5 Sonnet on artificial grammar (p=.969) while it hurt GPT-4o, Gemini and o1-preview? Training or format?
9. Open contradiction: Centaur open-loop shows human-like directed exploration on the horizon task (c22) versus misses key features (Namazova, a10). Needs a head-to-head re-run.
10. Human baselines are small (N=40 to 57) in analogy work. How much of the "matches humans" claims survive larger human samples?
11. Not opened, do not cite numbers: Dillion et al. (a24, c23), Strachan et al. beyond the opened text (a25, c24 are superseded by d03/d04), Taming the Centaur (c25), Machine Psychology (c26), Science news (b09, b28).

## 11. Sources

[V] opened and read in this series. [M] snippet only or not opened.

- [V] Binz and Schulz (2023) Using cognitive psychology to understand GPT-3. https://arxiv.org/abs/2206.14576 (a01-a06, b01-b05, b17, c01-c05)
- [V] Binz, Dasgupta, Jagadish, Botvinick, Wang, Schulz (2023) Turning large language models into cognitive models. https://arxiv.org/abs/2306.03917 (a07, b06, c13)
- [V] Binz et al. (2025) Centaur: a foundation model of human cognition. https://arxiv.org/abs/2410.20268 (a08, a09, b07, b08, b18, c10, c22)
- [V] Binz et al. (2023) Meta-learned models of cognition. https://arxiv.org/abs/2304.06729 (a22)
- [V] Namazova et al. (2025) Not Yet AlphaFold for the Mind: Evaluating Centaur as a Synthetic Participant. https://arxiv.org/abs/2508.07887 (a10, c11, d17)
- [V] Bowers, Puebla, Thorat, Tsetsos, Ludwig (2025) Centaur: A model without a theory (PsyArXiv preprint, OSF PDF). https://files.osf.io/v1/resources/v9w37_v3/providers/osfstorage/686b78092d05f84f63c60afb?format=pdf&action=download&direct=&version=1 (d01)
- [V] Orr et al. (2025) Not Even Wrong: limits of prediction as explanation in cognitive science. https://arxiv.org/abs/2510.03311 (b10, b27)
- [V] Oh and Gobet (2026) Small Foundation Models of Human Cognition and Behavior. https://arxiv.org/abs/2608.05224 (c12; not re-opened by the cross-checker)
- [M] Liu and Ding (2025/2026) Can Centaur truly simulate human cognition? EurekAlert press release. https://www.eurekalert.org/news-releases/1116367 (d02)
- [M] Science news (2025) Researchers claim their AI model simulates the human mind. Others are skeptical. https://www.science.org/content/article/researchers-claim-their-ai-model-simulates-human-mind-others-are-skeptical (b09, b28)
- [M] Taming the Centaur(s) (2026). https://arxiv.org/abs/2604.27927 (c25)
- [V] Coda-Forno et al. (2024) CogBench: a large language model walks into a psychology lab. https://arxiv.org/abs/2402.18225 (a11)
- [V] Coda-Forno et al. (2024) Inducing anxiety in large language models can induce bias. https://arxiv.org/abs/2304.11111 (a21, c15)
- [V] Coda-Forno et al. (2023) Meta-in-context learning in large language models. https://arxiv.org/abs/2305.12907 (c14; not re-opened by the cross-checker)
- [V] Ben-Zion et al. (2025) Assessing and alleviating state anxiety in large language models. https://www.nature.com/articles/s41746-025-01512-6 (d12)
- [V] Lampinen, Dasgupta et al. (2024) Language models show human-like content effects on reasoning tasks. https://arxiv.org/abs/2207.07051 (a12, b11, b21, c08)
- [V] Webb, Holyoak, Lu (2023) Emergent analogical reasoning in large language models. https://arxiv.org/abs/2212.09196 (a13, a23, b12, b22, c09)
- [V] Kosinski (2024) Evaluating large language models in theory of mind tasks. https://arxiv.org/abs/2302.02083 (a14, c17)
- [V] Ullman (2023) Large language models fail on trivial alterations to theory-of-mind tasks. https://arxiv.org/abs/2302.08399 (a15, b14, b23, c16)
- [V] Strachan et al. (2024) Testing theory of mind in large language models and humans. https://www.nature.com/articles/s41562-024-01882-z (d03, d04; b19 is the secondary report; a25, c24 snippet records superseded) [M for a25, b19, c24 entries]
- [V] Muchovej, Royka, Lee, Jara-Ettinger (2026) GPT-4o lacks core features of theory of mind. https://arxiv.org/abs/2602.12150 (b20; d18 cross-reference)
- [V] Kim et al. (2023) FANToM: a benchmark for stress-testing machine theory of mind in interactions. https://arxiv.org/abs/2310.15421 (d09)
- [V] Lu, Zhang, Song, Fan, Wang (2025) Do theory of mind benchmarks need explicit human-like reasoning in language models? https://arxiv.org/abs/2504.01698 (d10)
- [V] Hagendorff, Fabi, Kosinski (2023) Human-like intuitive behavior and reasoning biases emerged in large language models but disappeared in ChatGPT / Thinking fast and slow in large language models. https://arxiv.org/abs/2212.05206 (a19, b16, b26, c06, c07)
- [V] Macmillan-Scott and Musolesi (2024) (Ir)rationality and cognitive biases in large language models. https://arxiv.org/abs/2402.09193 (a20, b15, b25)
- [V] Aher, Arriaga, Kalai (2023) Using large language models to simulate multiple humans and replicate human subject studies. https://arxiv.org/abs/2208.10264 (a16, b13, b24, c18)
- [V] Argyle et al. (2023) Out of one, many: using language models to simulate human samples. https://arxiv.org/abs/2209.06899 (a18, c19)
- [V] Horton, Filippas, Manning (2023/2026) Large language models as simulated economic agents. https://arxiv.org/abs/2301.07543 (a17)
- [V] Wang, Morgenstern, Dickerson (2025) Large language models that replace human participants can harmfully misportray and flatten identity groups. https://arxiv.org/abs/2402.01908 (c20)
- [V] Lin (2025) Six fallacies in substituting large language models for human participants. https://arxiv.org/abs/2402.04470 (c21)
- [M] Dillion et al. (2023) Can AI language models replace human participants? https://doi.org/10.1016/j.tics.2023.04.008 (a24, c23)
- [M] Machine Psychology (2023). https://arxiv.org/abs/2303.13988 (c26)
- [V] Krishnamurthy et al. (2024) Can large language models explore in-context? https://arxiv.org/abs/2403.15371 (d05)
- [V] Nie et al. (2024/2025) EVOLvE: evaluating and optimizing LLMs for in-context exploration. https://arxiv.org/abs/2410.06238 (d06)
- [V] Liu, Geng, Wu, Sucholutsky, Lombrozo, Griffiths (2025) Mind your step (by step): chain-of-thought can reduce performance on tasks where thinking makes humans worse. https://arxiv.org/abs/2410.21333 (d07)
- [V] Shojaee et al. (2025) The illusion of thinking. https://arxiv.org/abs/2506.06941 (d08)
- [V] Zheng et al. (2024) When "a helpful assistant" is not really helpful: personas in system prompts do not improve performances of large language models. https://arxiv.org/abs/2311.10054 (d11)
- [V] Sclar, Choi, Tsvetkov, Suhr (2024) Quantifying language models' sensitivity to spurious features in prompt design. https://arxiv.org/abs/2310.11324 (d13)
- [V] Wang et al. (2023) Self-consistency improves chain of thought reasoning in language models. https://arxiv.org/abs/2203.11171 (d14)
- [V] Kuhn, Gal, Farquhar (2023) Semantic uncertainty: linguistic invariances for uncertainty estimation in natural language generation. https://arxiv.org/abs/2302.09664 (d15)
- [V] Kadavath et al. (2022) Language models (mostly) know what they know. https://arxiv.org/abs/2207.05221 (d16)

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 7 established claims: 5 confirmed as written, 2 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **C03.10-K13** (reworded: the sources support less). Namazova et al. show Centaur beating only Llama 3.1-70B in predicting reversal-learning choices (scored on synthetic Rescorla-Wagner data, not best overall; the domain-specific model beat it on WCST) while its open-loop reversal was weaker; Orr et al. is a commentary, not a test. Corrected claim: Prediction and generation can dissociate: in a reversal-learning task Centaur predicted choices better than Llama 3.1-70B (scored on simulated Rescorla-Wagner data) yet, run generatively, showed weaker reversal dynamics than Llama, with some seeds never adapting (Namazova et al. 2025); predictive performance alone is insufficient for a participant simulator.
- **C03.10-K24** (reworded: the sources support less). Lu et al. (ToM benchmarks solvable without human-like reasoning), Bowers et al. (Centaur gives superhuman digit span and 1 ms reaction times when prompted) and FANToM (illusory ToM) support two clauses, but none of the listed sources shows 'LLM errors are mostly non-human' (that is Macmillan-Scott/Binz, cited elsewhere). Corrected claim: Human-likeness of an LLM is not a quality signal for reasoning: ToM benchmark accuracy is reachable without human-like reasoning (small RL-trained models reach it through collapsed, non-human reasoning; SFT matches RL), and Centaur can be prompted into super-human behaviour (perfect long digit spans, 1 ms reaction times); LLM errors on classic reasoning tasks are mostly non-human (Macmillan-Scott and Musolesi, not among these sources). Human-likeness matters for simulation uses only.
- **C03.10-K11** (now single-source: only one opened source, code check).
