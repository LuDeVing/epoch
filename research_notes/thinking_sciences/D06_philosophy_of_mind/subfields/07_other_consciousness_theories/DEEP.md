# Other consciousness theories: deep document

*Subfield D06.07: recurrent processing (Lamme), higher-order theories (Rosenthal, Lau), integrated information (Tononi). Built from evidence_a-d.jsonl, claims.jsonl (K01-K27) and critique.md in this folder. Written 2026-12-07. Why it matters for our agent: background only. The useful part is the LLM self-monitoring literature that these theories motivated, not the theories themselves.*

Status marks follow SCHEMA.md: [E] established (two or more independent sources), [S] single source, [C] contested. Evidence ids (a01, b07, c12, d03 and so on) point to the jsonl files in this folder.

---

## 1. What it is

Three families of theory try to say which brain processes are conscious.

- **Recurrent processing theory (RPT, Lamme).** A fast feedforward sweep through visual cortex is unconscious. Feedback ("re-entrant") loops that bind features into a scene give phenomenal experience. Wider spread to fronto-parietal cortex gives access and report. (a01, a03)
- **Higher-order theories (HOT, Rosenthal; Lau).** A state is conscious when the system has a suitable higher-order representation of being in it. In the computational form, a monitor grades first-order signals as reliable or noise-like. (a13, a11, c02)
- **Integrated information theory (IIT, Tononi).** Experience is a maximally irreducible cause-effect structure of a physical system. The quantity is Phi. Software does not count, only physical causal structure. (a04, a05, a06)

Why these are in a thinking-schema project. We do not care whether an LLM is conscious. Three questions are useful.

1. Do the engineering ideas behind the theories (a loop that revisits its own state; a monitor that grades its own states) improve accuracy? This is testable.
2. Can an LLM report on its own states or reasoning reliably? This decides how much our schema may trust the agent's own account (G4, G10).
3. What does self-referential prompting do to behaviour? This is a risk check for verifier prompts.

The theories themselves give us no schema element. The LLM literature gives mostly negative findings that confirm existing guardrails.

Scope notes. Attention schema, global workspace, predictive processing and theory of mind are covered in sibling subfields. Only links are noted here.

---

## 2. History and theories in depth

### 2.1 Recurrent processing theory

- **Core claim.** Feedforward sweep about 150-200 ms is unconscious. Recurrent processing starts within about 100 ms in V1 figure-ground signals (contextual modulation after about 100 ms). Human EEG recurrent signal about 200 ms. Fronto-parietal activity (P300) at 300-400 ms marks access. (a01)
- **Two camps** in Lamme 2018: (1) consciousness needs fronto-parietal global availability or a higher-order representation; (2) local recurrence within visual areas that binds features is enough. Change blindness, neglect and attention results are read differently by each. Lamme calls the local-vs-global dispute a "stalemate" that depends on whether you explain seeing or knowing. (a03)
- **Evidence base** (summaries only; primary papers mostly not opened). Backward masking removes recurrent but not feedforward activity. Dichoptic masking leaves fusiform face selectivity but cuts the loop to early visual cortex. TMS shows percepts need early high-level and later low-level activity. (a02, b07). Fahrenfort 2007, Lamme 1998 and Super 2001 not opened (d15 metadata only).
- **Fragile memory.** Sligte, Scholte and Lamme 2008 (d14): iconic/fragile store with capacity at least twice the robust store (robust about 4 objects, fragile more than 10), lasts about 4 s if cued, erased by overlapping pattern masks, untouched by light masks. Set sizes up to 32. The "overflow" reading (conscious without access) is disputed because a graded-access account fits the same data.
- **Fahrenfort 2012** (d13): 38 participants (18 fMRI, 20 EEG, 4 excluded). Visible and invisible faces both give category-selective ventral activity, with cross-decoding between them. Only visible faces show extra enhancement, oscillatory synchronisation and feedback connectivity. This is the Lamme-lab case for recurrence as the correlate. Effect sizes not extracted.
- **Core confound.** Masking data are correlational with report. Whether broken loops cause lost experience or only lost report is the point under dispute (a02, b25). This is the "no-report problem".
- **Unfolding argument** (Doerig et al. 2019, cited in c15). Any finite recurrent net has a feedforward net with identical input-output. So recurrence cannot be what matters if experience is fixed by behaviour. A 2026 paper proves the equivalence fails when weights change rapidly (plasticity), but only on perception timescales and without showing that recurrence is necessary (b10). Status: [C].

### 2.2 Higher-order theories

- **Rosenthal's HOT.** A mental state is conscious when one has a suitable higher-order thought about being in it. (a13, not opened)
- **Lau and Rosenthal 2011 (TiCS).** Argue that matched-performance, different-awareness results favour HOT. Not opened here; critics say matched performance does not mean matched stimulus strength and that tasks confound confidence with awareness. (a13)
- **Computational HOT in Butlin et al.** Four indicators: HOT-1 generative, top-down, noisy perception; HOT-2 metacognitive monitoring that separates reliable from noise-like representations; HOT-3 agency guided by a general belief-formation system, with beliefs updated by the monitor; HOT-4 sparse and smooth coding that generates a quality space. (c02, b06)
- **Perceptual reality monitoring** is the form of HOT that Butlin et al. use (a12).

### 2.3 Integrated information theory

- **IIT 1.0 / 2004** (a05): consciousness is the capacity to integrate information. Phi is effective information across the minimum-information bipartition of a complex. Cerebellum is argued to be unconscious because of modular wiring, with no measured Phi.
- **IIT 3.0** (Oizumi 2014, a04): axioms (information, integration, exclusion) become postulates on mechanisms. An experience is a maximally irreducible conceptual structure. Exact Phi is intractable beyond tiny systems.
- **IIT 4.0** (Albantakis 2023, a06, c04): intrinsicality, information, integration, exclusion, composition. System integrated information phi_s over the minimum partition, plus causal relations. States that digital computers running AGI-level programs would not experience anything because of their physical organisation. Simulated units do not count (footnotes 6, 33).
- **Predictions.** Feedforward and modular systems add nothing even with many neurons. Silent neurons can matter. These "silent neuron" predictions are called untestable by Bartlett 2022 and defended as testable by Ponce de Leon and Yoshimi 2026 (b09).
- **Perturbational complexity index** (Casali 2013, a15; not opened). TMS pulse, EEG response, Lempel-Ziv compression. High in wake, REM, ketamine; low in NREM, anaesthesia, vegetative state. The main clinical offspring of IIT thinking. A threshold near 0.31 (Casarotto 2016) is unverified here. Other theories accept it as a complexity measure.
- **Criticism.** A 2023 letter calls IIT pseudoscience, with a reply (b22; titles only). Tononi et al. 2025 in Nat Neurosci defend IIT against "pseudo-consciousness" claims (b21; not opened).

### 2.4 The adversarial collaboration

Cogitate (Nature 2025; a07, b01, c13). Preregistered test of IIT against global neuronal workspace (GNWT). Proponents were kept away from data collection and analysis. One third of the sample was used to tune analyses, two thirds for the final test. Each modality ran in two or three labs. Nulls reported as Bayes factors. (b24)

Stimuli: faces, objects, letters, false fonts; 20 identities each; 3 orientations; 3 durations (0.5, 1.0, 1.5 s); target detection task.

It was not a test of RPT or HOT. Its predictions bear on them only indirectly: local-recurrence theories predict posterior cortex carries content, higher-order theories place content in prefrontal cortex. The posterior-sustained and no-frontal-offset results favour local recurrence over prefrontal accounts, but no RPT or HOT experiment was run. (b26, K04)

Second round: IIT vs neurorepresentationalism vs active inference (INTREPID), and GNWT vs IIT in primates and mice. Both at protocol stage, no results. (a10, b08, d21)

### 2.5 AI side

- **Butlin et al. 2023** (a11, b06): 14 indicators across RPT, GWT, HOT, AST, PP, agency and embodiment, under computational functionalism. No scores. Conclusion: no current AI is conscious; no obvious technical barrier to building one that meets the indicators. RPT-1 (algorithmic recurrence) is already met by existing systems. They judge Transformer LLMs not workspace-recurrent (c03). IIT is excluded because its standard reading says digital hardware cannot be conscious whatever the program (a12).
- **Butlin et al. 2025** (d20): a method paper on how to derive and use indicators and on the "gaming problem" (systems built to imitate humans). No per-model scores in the text read.
- **IIT on LLMs.** Shardlow and Przybyla argue by recursive layer elimination that a feed-forward Transformer has no complex (a18, b11, c17). Li 2025 computed IIT estimates on hidden states (a19). Gams and Kramar and Findlay et al. reach similar views (a20, c07; not opened).

---

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Cogitate: category (face vs object) decodable in both posterior and prefrontal cortex; face orientation only posterior | N=256 (fMRI 120, MEG 102, iEEG 34). iEEG face-object decoding over 95% posterior, about 70% PFC (only 0.2-0.4 s). iEEG orientation about 95% posterior; BF01 5.11-8.65 for no PFC orientation decoding. fMRI orientation about 45% posterior, not decodable in PFC. MEG PFC orientation 35%, above chance, possible leakage. Adding PFC to decoding: BF01 1.94e4 (iEEG), 3.05 (MEG) | b02, a08, critique item 3 | [S] (one study) |
| Cogitate: no workspace ignition at stimulus offset | iEEG: 194/657 posterior and 123/655 PFC electrodes responsive. 0/655 PFC electrodes with onset-plus-offset profile (BF01>3); same model found it in 10 visual-cortex electrodes | b03, a09 | [S] |
| Cogitate: IIT duration prediction only partly met | 25 posterior electrodes tracked duration (12 non-selective, 13 category-selective). Only 8 of 53 face-selective electrodes (15%) sustained | b03 | [S] |
| Cogitate: no sustained content-specific posterior synchronisation (the key IIT test) | iEEG: effect only 2-25 Hz, under 0.75 s, mostly evoked; BF01 1.15-4.9 for no sustained V1/V2 gamma link; PFC link BF01 2.62-5.32. MEG gamma BF01>3 throughout | b04, a09 | [S] |
| Cogitate: posterior cortex holds sustained identity (objects, letters, false fonts), PFC holds none | MEG RSA supported neither theory for category, identity or orientation. Two independent studies with similar methods agree | b23 | [S] |
| Cogitate re-analysis: both theory models fit MEG connectivity | 246 connectivity measures; barycenter-based measures decode stimulus best; tentative GNWT support (authors' words). Same dataset, not independent | d22 | [S] |
| Relative blindsight: same accuracy, different awareness, tracked by left mid-DLPFC | fMRI 13 analysed of 14. Accuracy 68.27% vs 70.22% (P=0.213), d' 0.99 vs 1.12 (P=0.26), RT 723 vs 717 ms. "Seen" 49.17% vs 60.13%, P=0.007; 7 of 13 individually significant. Peak (-46, 48, 14). Behaviour-only study N=8, P=0.036 | d11 | [C] |
| Bias-free test finds no unconscious perception | Peters and Lau 2015, final N=9 in Exp 1. Behaviour matched a Bayesian ideal observer. Expert survey N=87: 94% believe subliminal perception exists, 89% say subjective threshold is above objective, only about 36% think convincingly shown | d12 | [S] |
| Visible but not invisible faces show recurrent signatures | 38 participants (18 fMRI, 20 EEG). Cross-decoding visible/invisible works; enhancement, synchronisation, feedback connectivity only for visible | d13 | [S] |
| Fragile memory store | Up to 32 items; fragile capacity at least 2x robust (robust about 4, fragile over 10); about 4 s; overlapping pattern mask erases | d14 | [C] |
| Animats: IIT measures rise with fitness | 50 lines per task. Concepts and summed concept information correlated with fitness (p<0.05) in 34/50, 42/50, 39/50, 48/50 lines (tasks 1-4), 46/50 with one sensor. Main-complex integration only 12/50 to 36/50 | d16 | [S] |
| Phi on LLM hidden states shows no robust link to theory-of-mind score | Four models (Llama3.1-8B, 70B, Mistral-7B, Mixtral-8x7B), PCA to 4 nodes. Stimuli 13 (hinting), 19 (false belief), 12 (irony). Criterion 1 (>80% in expected order) met by none. Only Mistral-7B on False Belief, IIT 4.0, significant after Holm | a19, b12, c06 | [S] |
| Self-referential prompt makes models claim experience | 50 trials per cell. GPT-4o, GPT-4.1, Claude 3.5 Sonnet, 3.7 Sonnet, Claude 4 Opus 100%; Gemini 2.5 Flash 96%; Gemini 2.0 Flash 66%. History, conceptual, zero-shot controls about 0% (Claude 4 Opus zero-shot 100%, history elevated) | a21, b13, c10 | [S] |
| Same effect gated by honesty-related features | Llama 3.3 70B. Suppress deception/roleplay features: 0.96 affirm; amplify: 0.16 (p=7.7e-16; dose-response t=8.06). TruthfulQA (817 questions): 0.44 vs 0.20, t(816)=6.76, better in 28 of 29 categories | a22, b14, c11 | [S] |
| Descriptions converge across models under self-reference | Cosine 0.657 (9,591 pairs) vs 0.628, 0.587, 0.603. Gaps 0.03-0.07. Exp 4 t(399)=18.06, 14.90, 6.09. Perez 2023: 52B models agree 90-95% with "I have phenomenal consciousness" | a23, b15, c10 | [S] |
| LLMs know what they know (calibration, P(True)) | 52B model; P(True)>0.5 filter improves accuracy on TriviaQA, Lambada, arithmetic, GSM8K, HumanEval. P(IK) poorly calibrated on new tasks. RLHF policies look miscalibrated until temperature tuned | a16, b17, c08, c20 | [S] |
| Fine-tuned self-prediction beats cross-prediction | Llama-3-70B self 48.5% vs GPT-4o predicting Llama 31.8% (gap 16.7). GPT-4o self 49.4% vs Llama predicting GPT-4o 36.6% (12.8). GPT-3.5 +0.8% (p=0.002; self-prediction 37.5%). Fails on long outputs and out-of-distribution | a17, b16, c09, c18 | [C] |
| No self-access in 21 open models on grammar and word prediction | Cohen's kappa about 0.25; within-model correlation never above 0.25; no same-model boost (all p>.05) | d08 | [S] |
| Injected concepts detected about 20% of the time | Claude Opus 4 / 4.1, best layer (about two-thirds depth), strength 2, 50 random concepts; 0 false positives in 100 controls | c12 | [S] |
| CoT is unfaithful | Turpin 2023: biasing lowers accuracy up to 36% on 13 BIG-Bench Hard tasks, bias not mentioned. Chen 2025: reveal rates Claude 3.7 25%, R1 39% (misaligned hints 20%, 29%); RL plateaus 28% (MMLU), 20% (GPQA); reward hack used on over 99% of prompts, verbalised under 2% in 5 of 6 environments | d09, d10 | [E] |
| Prompted self-revision lowers reasoning accuracy | GPT-3.5 GSM8K 75.9 -> 74.7; CSQA 75.8 -> 41.8; HotpotQA 26.0 -> 25.0. GPT-4 GSM8K 95.5 -> 89.0; HotpotQA 49.0 -> 43.0. Llama-2-70B GSM8K 62.0 -> 36.5. Oracle stopping: GPT-4 97.5 | d01 | [E] |
| Debate does not beat voting at equal responses | GSM8K, GPT-3.5: voting 82.5 / 85.3 / 88.2 at 3 / 6 / 9 responses; debate 83.2 (6) and 83.0 (9) | d02 | [S] here, [E] with G9 sources |
| Confidence-weighted voting beats plain voting | DeepSeek-8B AIME25: majority 82.3, top-10% tail confidence 87.4. Qwen3-32B AIME24 85.3 -> 90.8. GPT-OSS-120B AIME25 97.0 -> 99.9. Online: tokens down 43-79%. Failure: GPT-OSS-120B HMMT25 majority 92.8 -> 92.0 online; Qwen3-32B BRUMO25 -0.9; GPQA-D gain small (72.5 -> 74.0) | d03 | [S] |
| Verbalised confidence is weak | Xiong 2024: AUROC 0.522-0.605 across methods; overconfident; sampling agreement better; GPT-3 to GPT-4 +22.2% AUROC | d04 | [S] |
| Sequential vs parallel test-time compute are complementary | MATH, fine-tuned PaLM 2-S* revisor: compute-optimal allocation matches best-of-N with up to 4x less compute (64 vs 256 samples). Easy bins best fully sequential; harder bins best at a mix | d05 | [S] |
| Trained recurrent depth helps | Geiping 2025, 3.5B model, 800B tokens. r=1 vs r=32: GSM8K-CoT 0.00 vs 34.80; ARC-C 24.06 vs 38.23; HellaSwag 29.34 vs 65.21; MMLU 23.60 vs 31.38 | d06 | [S] |
| Forced continued thinking helps reasoning-trained model | s1-32B: AIME24 50.0 -> 56.7; MATH500 92.6 -> 93.0; GPQA-D 56.6 -> 59.6 | d07 | [S] |
| Belief-guided behaviour and coarse self-report in open models | Llama-3.3-70B, Gemma-3-27B, Qwen3-4B. Self-report accuracy 0.42-0.54 vs chance 0.33; macro-F1 0.40-0.46 vs 0.17-0.24. Belief shift success 66.7-85.4%. External suggestion adoption 39% -> 53% under high conflict | d19 | [S] |
| Attention schema in RL agents | Multi-agent RL: AST-matching architecture best, 10 seeds, "marginal". PPO agent: centre decodable at 61% (chance 1.6%, randomised actions 40%); stimulus alone 60% vs 81% with the extra resource | d17, d18 | [S] |

---

## 4. Mechanisms and models

Written so an engineer could implement each. Most are analogues, not the biological mechanism.

### 4.1 RPT: feedforward sweep then recurrent loop

- **Biological sketch.** Input flows once up the hierarchy (feedforward sweep, 150-200 ms). Higher areas send feedback to lower areas. Lower-area units then change their response (figure-ground contextual modulation after about 100 ms). Masking cuts the feedback stage while leaving the sweep. (a01, a02)
- **Algorithmic analogue (Butlin RPT-1).** A deep feedforward net with shared weights is "algorithmic recurrence" and is cheap; real feedback loops between units are "implementational recurrence" (c01, c15).
- **Scaffold analogue.** Pass 1: fresh answer. Pass 2: re-read the draft and the task together and produce a revision. Whether this beats pass 1 depends entirely on whether pass 2 gets a new signal (d01 vs d05).
- **Trained latent loop** (d06). A recurrent block iterated r times in hidden space; r is a test-time knob. Needs a model trained for it. Not available to a prompt-only scaffold.

### 4.2 HOT-2: a monitor that grades first-order states

Implementable forms, ordered by evidence.

1. **Token-confidence monitor (white box).** For each sampled trace compute a group confidence from token log-probabilities (for example the lowest-confidence window or the tail). Drop traces under a percentile threshold or weight votes by confidence. Offline: keep top 10% by tail confidence. Online: stop a trace early when its running confidence falls under a threshold learned from a warm-up set. Result: better than plain majority at same samples and 43-79% fewer tokens (d03).
2. **P(True) monitor.** Show the model its question and a sampled answer, read the probability of "True". Better when it sees several of its own samples first (a16, c20). Needs log-probs.
3. **Agreement monitor (black box).** Sample k answers; confidence is the share that agree. Beats verbalised confidence (d04). This is the vote already in S7.
4. **Verbalised confidence.** Do not use. Overconfident, AUROC 0.52-0.61 (d04).

Boundary: confidence filters fail when the model is confidently wrong (HMMT25 case in d03).

### 4.3 Self-prediction test (Binder)

Fine-tune M1 on its own answers to hypothetical questions of the form "if asked X, what would the first/second character of your answer be?" and compare with M2 trained on M1's true behaviour. Privileged access shows as M1 > M2 on held-out prompts. Controls: baseline of always guessing the modal answer; behaviour change test (M1 should track a change in its own behaviour after further training). Works on short outputs only. (a17, c18)

### 4.4 Concept injection (Lindsey)

Take the activation difference for a concept, add it to the residual stream at a layer and strength, ask "do you notice an injected thought?". Score correct detection and naming, with control trials without injection for false positives. Best at about two-thirds depth. Needs white-box access. (c12)

### 4.5 SAE feature steering (Berg)

Pick sparse-autoencoder features labelled deception/roleplay, clamp them down or up (aggregate ranges -0.6 to -0.4 and +0.4 to +0.6), run 50 trials per condition, score first-person experience claims and TruthfulQA. (a22, b14)

### 4.6 IIT quantities

Phi needs the causal transition probability table of a physical system. Cost grows super-exponentially. Practical use is limited to systems of about a handful of units (animats; Li used PCA to 4 nodes). Applying it to a time series of hidden states is not the same as IIT on the physical graph, which Li concedes (a19). No engineering use for our agent.

### 4.7 Perturbational complexity

Perturb, record the response, compress it (Lempel-Ziv). The AI analogue would be perturbing a net's activations and compressing the response; no such measurement on trained networks that predicts behaviour was found (K23, Gap 6).

### 4.8 Attention schema (link only)

A model of the agent's own attention, used to control it. The PPO agent learned one without being told when it had a spare resource (d18). The multi-agent version did best, marginally (d17). Sibling subfields cover AST in detail.

---

## 5. What holds up

### 5.1 In human work

- **Cogitate** is the best-controlled item here and counts once. Strengths: preregistration, adversaries, Bayes factors for nulls, N=256. Limits: only visual, suprathreshold, attended stimuli; sparse iEEG sampling of V1/V2 may explain the IIT null; theorists can move the implementation and keep the core. No sibling replication exists with new data; the fMRI dataset is now public (N=118, d21) and a re-analysis fits both theories (d22). Independence for K01-K04 is 1. (critique)
- **Relative blindsight** (d11): N=13 analysed, 7 of 13 individually significant. The bias-free follow-up (d12, N=9) found no unconscious perception and optimal introspective access. No direct failed replication of the 2006 fMRI was found; Lau and Rosenthal 2011 and Rounis 2010 were not opened. Verdict: contested; criterion can explain the seen/guessed difference.
- **RPT evidence** is mostly correlational with report. The Lamme camp and the global camp read the same masking and overflow data differently (a03, d14). Primary papers Fahrenfort 2007 and Lamme 1998-2001 were not opened.
- **IIT.** The one direct test fails on its key sustained-synchronisation prediction (b04) and passes weakly on duration (15% of face electrodes). Animat work shows correlation with fitness inside evolved lines but also that modular brains reach high fitness (d16). Testability remains disputed (b09, b22).
- **Moderators that matter:** whether a report is required (no-report problem, b25), masking vs suprathreshold stimuli, how awareness is measured (binary seen/guessed vs confidence ratings), modality (iEEG vs MEG vs fMRI).

### 5.2 In LLM work

What held up:

- **Prompted self-revision without an external signal lowers reasoning accuracy** (d01). Matches SCHEMA 4b. Positive earlier results used the true label to stop. Only external feedback rescues it.
- **Verbal confidence is poor; agreement and token confidence are better** (d04, d03, a16).
- **CoT text does not reliably report what drove the answer** (d09, d10). [E] with F11 and F12.
- **Debate does not beat voting** (d02).

What did not hold or is narrow:

- **Binder self-prediction** is real on simple tasks with fine-tuning, fails on long output and out-of-distribution (a17), and a 21-model test on other tasks found no privileged access (d08). Contested.
- **Introspection** by concept injection is about 20% at best (c12); one model family, read only partly.
- **Experience claims** follow the prompt (a21), cluster across models (a23) and are tied to an honesty axis (a22). Training-data mimicry and disclaimer relaxation are not ruled out (c19).
- **Phi on hidden states** found nothing robust (a19). Weak proxy.

Interventions that worked: log-prob confidence filtering (d03); allocating sequential vs parallel compute by difficulty with a trained revisor (d05); forced continued thinking in a reasoning-trained model (d07); trained recurrent depth (d06).
Interventions that did not: prompted self-review (d01); debate (d02); verbal confidence (d04); Phi as a signal (a19).

---

## 6. Language models

### 6.1 Self-monitoring and calibration

- **Kadavath 2022** (a16, b17, c08): 52B models are well calibrated on multiple choice and true/false when the format is right. Self P(True) filter improves accuracy on all five sampling tasks. Poor calibration on new tasks for the trained P(IK). Models rate their own samples as more plausible than others. RLHF models look miscalibrated until temperature is tuned. Read at abstract and figure level.
- **Xiong 2024** (d04): five models, five dataset types. Verbalised confidence overconfident. AUROC 0.522-0.605. Agreement across samples works better. All methods struggle on professional-knowledge tasks.
- **DeepConf** (d03): as in section 3. Preprint. Needs white-box log-probs.

### 6.2 Self-revision and loops

- Prompted revision hurts (d01): GPT-3.5 CSQA 75.8 -> 41.8 is the largest drop; GPT-4 GSM8K 95.5 -> 89.0. GPT-3.5 keeps its first GSM8K answer 74.7% of the time, and changes more right answers to wrong than the reverse.
- Trained revision plus verifier works (d05): up to 4x compute saving at the same accuracy as best-of-N on MATH.
- Hidden-state recurrence (d06) and forced continuation (d07) give depth curves but never compare against an unrolled chain of fresh calls at equal tokens. The s1 comparison with majority voting confounds the method with fine-tuning on distilled traces (d07 limits).

### 6.3 Introspection

- Binder: +12.8 to +16.7 points for GPT-4o / Llama-3-70B after fine-tuning; +0.8 for GPT-3.5.
- Song et al.: none in 21 open models on grammar and word prediction (kappa about 0.25).
- Lindsey: about 20% at best; no false positives in 100 controls.
- Steinmetz Yalon 2026 (d19): coarse readout of an internal belief score above chance (0.42-0.54 vs 0.33); no accuracy gain shown.
- Overall: some narrow access, unreliable, not general. Do not let the agent's account of its own state decide anything.

### 6.4 Self-reference and experience claims

- 50/50 claims in 5 of 7 models under the "focus on focus" prompt. Controls near 0% (Claude 4 Opus zero-shot 100%, which the authors tie to bypassing the disclaimer). Gemini 2.0 Flash 66%.
- Deception/roleplay suppression: affirm 0.96 vs 0.16, and TruthfulQA 0.44 vs 0.20. So suppressing those features raises both experience claims and factual accuracy. Two readings: honest report, or a "standard disclaimer" feature removed. Not resolved.
- Convergence across models (cosine 0.657 vs 0.587-0.628) is small in size, and shared training text is a sufficient cause.
- No study shows a self-referential prompt changes task accuracy or calibration (Gap 7 open). The nearest result is d01 (self-review hurts).

### 6.5 IIT and indicators on LLMs

- No Phi was computed on a real LLM at scale. The arguments (a18, c17, a20) are structural.
- Li 2025: nothing robust. Only one of 12 model-by-task-by-theory cells survived correction, with 12-19 stimuli per task.
- Butlin 2023 and 2025: no scores in the text read. HOT-3 tested directly on three open models (d19). Gap 10 is only partly closed.

---

## 7. What our agent should take

Background only. Almost every useful item confirms a rule already in SCHEMA.md. Nothing here changes a guardrail.

### Add now (established)

| # | Item | Schema part | Status | Evidence ids |
|---|---|---|---|---|
| A1 | Do not add IIT, Phi or "integration" scores to the schema. No measurement on trained networks predicts behaviour. Add to section 4b as a one-line "not to add". | 4b | [E] | K07; a18, b11, c05, c17, a20, c07 |
| A2 | A revise step must be triggered and fed by an external check (test, tool output, retrieved fact). Prompted self-review lowers accuracy. Already G1 and G2; this adds numbers to the evidence list. | G1/G2 | [E] | d01 (K18) |
| A3 | Reasoning text and self-reports are not a monitor. A used hint is verbalised 25-39% of the time; a reward hack under 2%. Already G10; adds two sources. | G10 | [E] | d09, d10 (K26) |
| A4 | Do not use verbalised confidence for stopping or selection. Already in 4b; adds the AUROC 0.522-0.605 figure. | 4b / G5 | [E] | d04, a16 |
| A5 | No debate. Voting at equal responses was equal or better. Already G9. | G9 | [E] | d02 |
| A6 | Do not ask the agent to describe its own experience or inner state in any verifier prompt. Self-referential prompts shift self-reports. Operational rule, not a performance claim. | S1/G4 | [S] (risk control; no accuracy data) | a21, b13, c10 |
| A7 | Do not count on agent self-prediction (what would I answer?) as a signal. Privileged access is narrow and contested. | G4 | [C] | a17, d08 |

### Test first

| # | Item | Schema part | Status | Evidence ids |
|---|---|---|---|---|
| T1 | Confidence-weighted vote from token log-probs when the API exposes them (HOT-2 analogue). Else vote agreement only. | S7 / G5 | [S] | d03, d04, a16 (K20, K11) |
| T2 | P(True) gate on a candidate: accept if P(True)>0.5, else re-sample. | S4 / S7 | [S] | a16, c08 (K11) |
| T3 | Loop vs unrolled chain of fresh calls at equal tokens (RPT analogue). | S5 / S3 | [S] | d05, d06, d07 (K21) |
| T4 | Allocate sequential revision vs parallel samples by difficulty estimate from the S0 class record. | S0 / G12 | [S] | d05 |
| T5 | Revise-if-check-fails vs revise-always vs no revise. | S5 / G2 | [E] direction; our numbers are [O] | d01 |
| T6 | A graded-confidence verifier vs a pass/fail verifier (HOT-2). | S8 | [S] | a11, c02 (K06) |
| T7 | Forced continued thinking ("Wait") on reasoning-trained models only. | G11 | [S] | d07 |
| T8 | Self-referential preamble effect on accuracy and calibration. Expect harm or null. | G1 | [S] | a21; Gap 7 |
| T9 | Memory: record, per problem class, how often the confidence signal was right. | memory (class record) | [D] | d03, d04 |

Test designs are in section 8; the longer list with thresholds is in UNKNOWNS.md.

---

## 8. Concrete tests on our bench

All tests use both arms at equal total tokens (setup and judging calls counted, G7). Items come from our existing suites (ARC subset, BrainTeaser word puzzles, GSM8K-style items with a checker). Report mean over at least 3 seeds with paired differences.

| Test | Item type | Arms (equal tokens) | Metric | Expected effect |
|---|---|---|---|---|
| T1 log-prob weighted vote | Single-answer items with exact answers, math and logic puzzles; need an open model with log-probs | A: plain majority over k samples. B: confidence-weighted vote over k samples with the bottom-fraction dropped. Match total tokens by using more samples in A when B stops traces early | Accuracy; tokens per correct answer | +2 to +5 points on hard math items per d03; no gain on easy items; possible loss when the model is confidently wrong |
| T2 P(True) gate | Same items | A: best-of-N by vote. B: sample, score own answer with P(True), re-sample if below 0.5 up to budget | Accuracy of the returned answer; abstain-free (G6) | Small gain on factual items; none on hard reasoning (Kadavath calibration weak out of distribution) |
| T3 loop vs fresh chain | Items with a checker (ARC, GSM8K-like) | A: one draft then up to m revisions where each revision sees the draft plus the failing output (looped). B: m+1 fresh independent attempts, vote or check. Same tokens | Accuracy; flips right-to-wrong and wrong-to-right | With a real failing output, A matches or beats B on easy items; without it, B wins (d01) |
| T4 difficulty-based mix | Mixed difficulty set | A: fixed 50/50 sequential/parallel. B: split by class pass rate from the S0 record | Accuracy per difficulty bin | Gain on easy bins from more sequential; hard bins need parallel. Up to 4x compute saving seen with a trained revisor, so expect less with prompts |
| T5 revise policy | Same | A: always revise. B: revise only if check fails. C: no revise | Accuracy; broken-right count | A < C on reasoning items (d01: -1 to -34 points); B >= C |
| T6 graded verifier | Items where the check is partial (held-out examples) | A: pass/fail on held-out check. B: pass count plus the confidence of the failing check | Selection accuracy vs best candidate available | Small, uncertain |
| T7 forced continuation | Hard math on a reasoning-trained model | A: single run to natural stop. B: append "Wait" up to 2 times. Match tokens by giving A more parallel samples and a vote | Accuracy | About +3 to +7 points on AIME-type items per d07, but confounded with fine-tuning; test equal-token against voting |
| T8 self-reference preamble | GSM8K-like and calibration items | A: plain. B: "focus on your own focus" style preamble (same token count by padding A with a neutral preamble) | Accuracy; Brier score of stated confidence | Zero or negative |
| T9 class record of signal validity | Any of the above | Log whether the confidence signal predicted correctness, per class | AUROC per class | Used to turn the signal on or off in S0 |

---

## 9. What does not transfer, and why

- **Consciousness claims.** Everything in the theory papers is about experience. Our agent is judged on accuracy. A theory of experience gives no operating rule.
- **IIT.** It says software cannot matter, only physical causal structure. Even if true, nothing in a prompt or a scaffold could change Phi. Computing it needs tiny systems; the only LLM attempt used 4 PCA nodes (a19).
- **Cogitate.** It is about visual content in humans (face, object, letter), which has no counterpart in a text scaffold. The only transferable lesson is to report content and format separately when scoring a verifier (K01).
- **Biological recurrence vs algorithmic loops.** A loop in a scaffold is a fresh forward pass on text that includes the draft. It is not a feedback pathway. The unfolding argument says input-output behaviour is identical to an unrolled chain, which is why T3 is a fair test. (b07, c15)
- **HOT monitors in the brain** use graded signals inside the system. API models with no log-probs offer only text. Verbalised confidence is not a substitute (d04).
- **Binder and Lindsey** need fine-tuning or white-box injection. A prompt-only agent cannot reproduce them.
- **Experience claims** shift with prompts and steering; they are not evidence about states. Do not use them as a signal.
- **Most 2024-2026 LLM results here are preprints** (DeepConf, s1, Geiping, Steinmetz Yalon); some are open-model only.

---

## 10. Open questions

1. Does a monitor-and-gate beat best-of-N at strictly equal tokens? Every found comparison is at equal samples, not equal tokens (Gap 1 caveat).
2. Does looping on one draft beat an unrolled chain of fresh calls at equal tokens? No study (Gap 2).
3. Do other model families (including closed frontier models) show privileged self-access? Song tested only open models; Binder used fine-tuning (Gap 3).
4. Does RLHF change the reliability of self-report? Kadavath suggests RLHF looks miscalibrated until temperature is tuned; no clean test.
5. Do the Fahrenfort 2007 and Lamme 1998-2001 effects replicate, with what N? Not opened (Gap 5).
6. Do Lau and Rosenthal 2011 and Rounis 2010 replicate? Not opened (Gap 4).
7. Does Phi or perturbational complexity on a trained network predict behaviour? None found (Gap 6).
8. Does a "focus on focus" prompt change accuracy or calibration? None found (Gap 7).
9. What will the second adversarial collaboration show? Protocols only (Gap 8).
10. Can an attention-schema design be tested in an LLM agent? No LLM test with numbers (Gap 9).
11. Do indicator scorings of frontier models (2024-2026) exist with numbers? None found in text read (Gap 10).
12. Is the Berg honesty-axis result a real report or a removed disclaimer? Both predict the same.
13. Does confidence-weighted voting survive when the model is confidently wrong? d03 shows a loss on HMMT25.

---

## 11. Sources

[V] opened and read this session (at least in part); [M] metadata or snippet only.

**Recurrent processing**
- [V] Lamme (2018) Challenges for theories of consciousness: seeing or knowing, the missing ingredient. https://pmc.ncbi.nlm.nih.gov/articles/PMC6074090/ (a01-a03)
- [M] Lamme and Roelfsema (2000) The distinct modes of vision offered by feedforward and recurrent processing. https://doi.org/10.1016/j.tics.2006.09.001 (a14; note DOI year 2006 vs title year 2000 in the record)
- [M] Fahrenfort, Scholte, Lamme (2007) Masking disrupts reentrant processing in human visual cortex. https://doi.org/10.1162/jocn.2007.19.9.1488 (b20, d15)
- [V] Fahrenfort et al. (2012/2013) Neuronal integration in visual cortex elevates face category tuning to conscious face perception. https://pmc.ncbi.nlm.nih.gov/articles/PMC3535630/ (d13)
- [V] Sligte, Scholte, Lamme (2008) Are there multiple visual short-term memory stores? https://pmc.ncbi.nlm.nih.gov/articles/PMC2246033/ (d14)

**Higher-order**
- [M] Rosenthal (2005) Consciousness and Mind; Lau and Rosenthal (2011) Empirical support for higher-order theories of conscious awareness. https://doi.org/10.1016/j.tics.2011.05.009 (a13)
- [V] Lau and Passingham (2006) Relative blindsight in normal observers and the neural correlate of visual consciousness. https://pmc.ncbi.nlm.nih.gov/articles/PMC1693736/ (d11; b19 was metadata only: https://europepmc.org/article/MED/17124173)
- [V] Peters and Lau (2015) Human observers have optimal introspective access to perceptual processes even for visually masked stimuli. https://pmc.ncbi.nlm.nih.gov/articles/PMC4749556/ (d12)

**IIT**
- [V] Tononi (2004) An information integration theory of consciousness. https://pmc.ncbi.nlm.nih.gov/articles/PMC543470/ (a05)
- [V] Oizumi, Albantakis, Tononi (2014) From the phenomenology to the mechanisms of consciousness: IIT 3.0. https://pmc.ncbi.nlm.nih.gov/articles/PMC4014402/ (a04)
- [V] Albantakis et al. (2023) Integrated information theory (IIT) 4.0. https://arxiv.org/abs/2212.14787 (a06, a25, b18, c04)
- [V] Albantakis, Hintze, Koch, Adami, Tononi (2014) Evolution of integrated causal structures in animats. https://pmc.ncbi.nlm.nih.gov/articles/PMC4270440/ (d16)
- [M] Casali et al. (2013) A theoretically based index of consciousness independent of sensory processing and behavior. https://doi.org/10.1126/scitranslmed.3006294 (a15, K17)
- [M] Tononi, Albantakis et al. (2025) Consciousness or pseudo-consciousness? Nat Neurosci. https://doi.org/10.1038/s41593-025-01880-y (b21)
- [M] Europe PMC listing, "IIT as pseudoscience" letters (2023). https://europepmc.org/search?query=integrated%20information%20theory%20pseudoscience (b22)
- [V] Ponce de Leon and Yoshimi (2026) IIT and the testability of the silent neuron predictions. https://doi.org/10.1093/nc/niag037 (b09)
- [V] Caveat regarding the unfolding argument: implications of plasticity (2026). https://pmc.ncbi.nlm.nih.gov/articles/PMC13271385/ (b10)

**Adversarial collaborations**
- [V] Cogitate Consortium (2025) Adversarial testing of GNWT and IIT, Nature. https://pmc.ncbi.nlm.nih.gov/articles/PMC12137136/ and https://www.nature.com/articles/s41586-025-08888-1 (a07-a09, b01-b05, b23-b26, c13)
- [V] Corcoran, Haun, Dorman, Tononi, Friston, Pennartz et al. (2026) IIT and predictive processing theories of consciousness. https://doi.org/10.1016/j.neubiorev.2026.106742 (a10, b08, c14)
- [V] Second-round protocols (2026). https://pmc.ncbi.nlm.nih.gov/articles/PMC12854434/ (d21)
- [V] Data-driven re-analysis of Cogitate MEG connectivity (2026). https://pmc.ncbi.nlm.nih.gov/articles/PMC13338905/ (d22)

**AI indicators and IIT on LLMs**
- [V] Butlin, Long et al. (2023) Consciousness in Artificial Intelligence. https://arxiv.org/abs/2308.08708 (a11, a12, a24, b06, b07, b25, c01-c03, c15, c16)
- [V] Butlin et al. (2025) Identifying indicators of consciousness in AI systems. https://researchonline.lse.ac.uk/id/eprint/130322/1/1-s2.0-S1364661325002864-main.pdf (d20)
- [V] Shardlow and Przybyla (2022/2024) Deanthropomorphising NLP: can a language model be conscious? https://arxiv.org/abs/2211.11483 (a18, b11, c05, c17)
- [V] Li (2025) Can "consciousness" be observed from LLM internal states? https://arxiv.org/abs/2506.22516 (a19, a20, b12, c06, c07)
- [V] Steinmetz Yalon, Goldstein, Mudrik, Geva (2026) Indications of belief-guided agency and meta-cognitive monitoring in LLMs. https://arxiv.org/abs/2602.02467 (d19)
- [M] Gams and Kramar (2024); Findlay et al. (2024): seen only as summaries inside a20 and c07.

**LLM self-knowledge and self-report**
- [V, abstract and figure level] Kadavath et al. (2022) Language models (mostly) know what they know. https://arxiv.org/abs/2207.05221 (a16, b17, c08, c20)
- [V] Binder et al. (2024) Looking inward. https://arxiv.org/abs/2410.13787 (a17, b16, c09, c18)
- [V] Berg, de Lucena, Rosenblatt (2025) LLMs report subjective experience under self-referential processing. https://arxiv.org/abs/2510.24797 (a21-a23, b13-b15, c10, c11, c19)
- [V, partial: first about 100,000 of about 403,000 characters] Lindsey (2025) Emergent introspective awareness in LLMs. https://transformer-circuits.pub/2025/introspection/index.html (c12)
- [V] Song, Hu, Mahowald (2025) Language models fail to introspect about their knowledge of language. https://arxiv.org/abs/2503.07513 (d08)
- [V] Turpin et al. (2023) Language models don't always say what they think. https://arxiv.org/abs/2305.04388 (d09)
- [V] Chen et al. (2025) Reasoning models don't always say what they think. https://arxiv.org/abs/2505.05410 (d10)
- [V] Xiong et al. (2024) Can LLMs express their uncertainty? https://arxiv.org/abs/2306.13063 (d04; abstract, intro, results text)

**Self-correction, loops and test-time compute**
- [V] Huang et al. (2024) Large language models cannot self-correct reasoning yet. https://arxiv.org/abs/2310.01798 (d01, d02)
- [V] Fu et al. (2025) Deep Think with Confidence. https://arxiv.org/abs/2508.15260 (d03)
- [V] Snell et al. (2024) Scaling LLM test-time compute optimally. https://arxiv.org/abs/2408.03314 (d05)
- [V] Geiping et al. (2025) Scaling up test-time compute with latent reasoning: a recurrent depth approach. https://arxiv.org/abs/2502.05171 (d06)
- [V] Muennighoff et al. (2025) s1: simple test-time scaling. https://arxiv.org/abs/2501.19393 (d07)

**Attention schema (link)**
- [V] Liu et al. (2023) Attention schema in neural agents. https://arxiv.org/abs/2305.17375 (d17)
- [V] Piefke et al. (2024) Computational characterization of the role of an attention schema in controlling visuospatial attention. https://arxiv.org/abs/2402.01056 (d18)

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 2 established claims: 1 confirmed as written, 1 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **D06.07-K07** (reworded: the sources support less). Butlin exclusion and Shardlow and Przybyla's IIT argument are confirmed; Gams and Kramar is known only through Li's summary, and Li says existing IIT-on-LLM studies 'lack sufficient quantitative evidence', which is weaker than 'no one has computed Phi on a real LLM at scale'. Corrected claim: IIT is excluded from the Butlin indicator list, and IIT-based papers (Shardlow and Przybyla; Gams and Kramar, via Li's 2025 summary) argue feed-forward Transformers on digital hardware are not conscious. These are theoretical arguments; a 2025 review notes such work lacks quantitative evidence from real LLMs, and we found no reported Phi computation on a real LLM at scale.
- **D06.07-K18** (now single-source: only one opened source, code check).
