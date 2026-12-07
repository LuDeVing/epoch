# Prediction as compression, critique: deep document

*Subfield C11.10. Background only for our agent: the schema already forbids most of what this field could tempt us to add. Evidence ids (a01 to d23) are in evidence_a-d.jsonl; claim ids (C11.10-K01 to K25) are in claims.jsonl; corrections are in critique.md. Every number below was read in a source opened this session unless marked [M].*

## 1. What it is

Two ideas are often fused under one slogan, "prediction is compression".

1. **The identity (a theorem).** Any model that gives a probability to the next symbol can drive an arithmetic coder. The code length is the model's log-loss plus about 2 bits for the whole message. So training a language model on next-token log-loss is the same as training a lossless compressor. Nobody disputes this (K01; Deletang 2024 a01; LLMZip a11; Wan a07; Mazor 2026 d08 proves a formal version with a gap of 2 bits).
2. **The strong claims (empirical or philosophical).**
   - (a) A model that compresses well is intelligent or generalises well (the Hutter Prize slogan, Sutskever 2023 talk [M]).
   - (b) LLM training approximates Kolmogorov complexity, or Solomonoff induction (Wan 2025; Wan and Mei 2025; Young and Witbrock 2024; Ebtekar, Hutter, Sutherland 2026).
   - (c) More test-time tokens are more "execution steps" toward a shorter description (Wan 2025).

The critique has three parts. First, the raw compression rate depends on how you count the model's own size (Deletang). Second, statistical code length is not the same as the shortest program (Yoran 2025, SuperARC, Zenil 2026). Third, the link between compression and ability is real but weaker than the headline once corpus, size and model type are controlled (Huang 2024 versus Xuyang 2025 and Yuan 2026).

Key works named in the subfield row: arXiv 2501.06802 (Wan 2025) and "Zenil et al. 2025 [M]". The Zenil paper is resolved: it is arXiv 2601.05280 (first posted January 2026, v6 dated 28 Sep 2026), "LLMs are Shannon Lossy Compressors Not Solomonoff Induction Estimators". The companion paper is SuperARC (arXiv 2503.16743).

Overlap with earlier files: MDL itself (Rissanen) and Solomonoff theory are in the earlier C11 subfield files (statistical MDL and algorithmic information); not repeated. This file covers only the LLM-as-compressor claim and its critics. Links to parallel subfields (not covered here): Computability and complexity; Structure learning and model reduction; Link to variational methods; LLMs as cognitive subjects.

## 2. History and theories in depth

**Shannon 1951 [M].** Prediction of the next letter of printed English gives an estimate of the entropy of English. This is the first link between prediction and code length. LLMZip (a11, a27) reports a new upper bound below the older human-guess estimates.

**Rissanen 1978 [M].** Minimum description length: the best model gives the shortest total code for model plus data. This is the honest accounting that later critics use.

**Solomonoff, Kolmogorov, Levin (1960s-70s).** Universal prediction weights every program by 2 to the minus its length. It is uncomputable. Everything in this subfield is a statement about how close a trained network gets to it.

**Hutter Prize 2006 [M].** Pays for lossless compression of a fixed Wikipedia file (enwik8, 100 MB; enwik9, 1 GB), on the claim that compression equals intelligence (a06, c27). No test showed that prize winners reason better.

**Bellard NNCP 2019-2021 [M].** Neural compressors trained online on the stream they compress. This is the model of training that Wan uses (a26).

**Blier and Ollivier 2018 (a12, a13, b16, b17, c17).** The key move for honesty about weights. A deep net can be coded in three ways: two-part (send weights, then residuals), variational, or prequential (send each data point with a model trained on the points before it). They tested this on image classification. Two-part float32 for a 1M-parameter model costs 32 Mbit, about 200 times the uniform code. The prequential code is the one that is short. Prequential code length is what a training run pays while learning, which is why it fits LLM training. The catch-up problem: large models overfit early on small data, so the best size changes as data grows.

**Voita and Titov 2020 (c18).** MDL probes on ELMo. Accuracy picked the wrong probe in 8 of 10 settings; code length picked the right one in all 10. This is the best case for code length as a model-comparison tool.

**Deletang et al. 2023 and 2024.** Two papers.
- *Neural Networks and the Chomsky Hierarchy* (2023, d17): 20,910 models, 15 tasks, trained on lengths 1 to 40, tested to 500. Transformers fail on non-regular tasks and on some regular tasks.
- *Language Modeling Is Compression* (ICLR 2024, a01-a05, b10-b12, c05-c10, d01): the central empirical paper for the strong view and, through its own adjusted rates, for the critique.

**Huang et al. 2024 (COLM).** "Compression represents intelligence linearly". 31 base LLMs, 12 benchmarks. This is the strongest pro-evidence.

**Wan 2025; Wan and Mei 2025.** Theory that training and test-time scaling both approximate conditional Kolmogorov complexity and Solomonoff induction. No experiments in the first; one small experiment in the second.

**Critics 2025-2026.** Yoran et al. (Kolmogorov Test), Hernandez-Espinosa et al. (SuperARC), Zenil, Uthamacumaran, Ozelim (2601.05280), plus independent re-tests of Huang (Xuyang 2025; Yuan 2026).

**Competing explanation of generalisation.** Goldblum et al. 2024 (b18, b27): real data have low Kolmogorov complexity and nets have a built-in simplicity bias. Even a randomly initialised GPT-2 beats chance at completing structured bit strings. So the compression-like behaviour is partly in the architecture, not created by training. Ebtekar et al. 2026 (d10) argue that no-free-lunch theorems force a short-program bias and "evidence suggests" frontier AI approximates it. That is a position, not a measurement.

## 3. Core findings with exact numbers

Always quote the setting. Deletang's abstract and Table 1 use different settings (critique.md, correction 2).

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Next-token log-loss plus arithmetic coding is an exact lossless compressor | code length = log-loss + about 2 bits; monotone-compression equivalence gap 2 bits | a01, a11, c19, d08 | Established (theorem) |
| Large text LLMs beat PNG and FLAC on raw rate | Abstract: Chinchilla 70B ImageNet 43.4% vs PNG 58.5%; LibriSpeech 16.4% vs FLAC 30.3%. Table 1 (1 GB, chunk 2048): 48.0% vs PNG 58.5%; 21.0% vs FLAC 32.2%. Text enwik9: Chinchilla 70B 8.3%, Llama 2 7B 8.9%, gzip 32.3%, LZMA2 23.0% | a02, b10, c05, d01 | Established; raw rate ignores parameters |
| Counting parameters reverses it | Adjusted rate (2 bytes per parameter) on 1 GB: Chinchilla 70B enwik9 14008.3%, ImageNet 14048.0%, LibriSpeech 14021.0%; Llama 2 7B enwik9 1408.9%. The 21.9% figure belongs to Transformer 800K, not Chinchilla (earlier lines b22, c06 are wrong). Float16 weights barely compress (gzip 92.2%, LZMA2 89.1%, 38M model) | a03, d01 | Established |
| Small Transformers trained on enwik8 overfit to text | 61.7 to 62.4% on ImageNet, about 38% on LibriSpeech (near gzip); random data about 100%. Each test-set size has an optimal model size when bytes are counted | b11, b12, c07 | Established (small models only) |
| Tokenisation is a pre-compressor, effect not neutral | enwik9 raw: ASCII 22.9/13.6/6.4% vs BPE-20K 19.3/16.4/9.0% for 200K/6.4M/38M models | a04, c08 | Established (small models) |
| LLMZip: LLaMA-7B on text8 | 0.7101 bits per character with arithmetic coding over 1M tokens; bound 0.7093; paq8h about 1.2; zlib 2.8 on Gutenberg text | a11, c19 | Established; possible leakage |
| FineZip makes this practical but costly | LLMZip with Llama3-8B about 227 h for 10 MB; FineZip about 4 h (54x faster); about 50% better than classical | c20 | Single-source |
| LMCompress claims 2x JPEG-XL/FLAC/H.264, 4x bz2 | audio beats FLAC by 25-94%; +8.5% MeDAL, +38.4% Pile of Law over raw Llama-3-8B | b21 | Single-source; weights not counted; authors propose the thesis |
| Prequential code beats other codes for deep nets | MNIST labels prequential 4.10 kbit (ratio 0.021, 99.5% acc) vs variational 24.1 kbit (0.12, 95.5%); CIFAR10 45.3 kbit (0.27, 93%) vs 89.0 kbit (0.54, 61.6%) | a12, b16 | Established (images only) |
| Next-token loss of in-context learners is prequential code length | prequential ICL infers simpler functions than train-risk ICL (regression, sinusoids, Boolean) | c15, c16 | Single-source theory plus small tests |
| Compression rate tracks benchmark score across base models | 31 LLMs, 12 benchmarks. Overall Pearson -0.93, RMSE 3.1%; per domain about -0.95; DS-1000 -0.946; TriviaQA -0.951; MMLU (textbook corpus) -0.930; HellaSwag -0.881 | a14, d02, d12 | Established for base models, 2020-2024 |
| The link weakens with mismatched corpus | text says only "significantly weaker"; figure fragments suggest about -0.68 (math vs Common Crawl) and about -0.83 (knowledge vs code); not read from the image | c12, d11 | Single-source, value unverified |
| Compression versus code score is logarithmic, not linear | Pearson -0.956 on log score; RMSE 5.7% (open set), 9% (closed set); linear fits on modern code models show no clear correlation | d06 | Single-source |
| With size held at 7-12B activated parameters the link is weaker | Pearson with MMLU 0.715 (English), 0.456 (code), 0.407 (Chinese); 56 open models | d07 | Single-source |
| Contamination breaks the line | 3 Qwen models removed (Min-K% k=20); DeepSeek-coder above the line on HumanEval and MBPP | b14, c13, d12 | Established |
| Compression on time-sliced fresh data detects overfitting | 14 LLMs, 83 months (Jan 2017 to Nov 2023); rates worsen after cutoff | b20 | Established with Huang's fresh-text logic (K15) |
| Prompted LLMs fail at shortest-program writing | GPT-4o fails 40%, Llama-3.1-405B 78% on natural sequences; 45% and 66% on synthetic. Accuracy audio-16bit: GPT-4o 35.6, Llama 18.0 | a16, b07, d03 | Single-source (one lab) |
| Accuracy falls with length while gzip improves | gzip rate (Audio-8-bit) 0.966, 0.846, 0.736, 0.622 at lengths 16, 32, 64, 128 (0.398 at 1M); Llama-405B accuracy 47.1, 29.9, 20.9, 14.2 | b09, d03 | Single-source |
| Models hard-code the input | more than 30% of cases; more than 99% of failing programs err in the first 16 characters, while 27.2% are correct at that length | a17, b24, c23, d03 | Single-source |
| Training on synthetic programs does not transfer | SeqCoder-1.5B trained on the target: audio-16bit 69.5, MFCC 83.8, DNA 50.3, text 54.2, synthetic 44.7; synthetic-only training scores under 0.1 on real audio, DNA, text | b08 | Single-source |
| Execution feedback does not close the gap | SeqCoder-1.5B: synthetic 86.6 to 77.6 to 75.9; audio 6.5 to 8.6 to 8.7. o1-mini 57.2 overall vs GPT-4o 56.5. CoT: Llama-8B -1.3, 70B -5.1, 405B +2.1 | d13, d14 | Single-source; no frontier repair loop tested |
| SuperARC: LLMs near zero on recursive compression | CTM/BDM 1.000; best LLM ChatGPT-4.5 0.042; Gemini, Cursor-Small, GPT-4o-mini 0.008; Mistral, Qwen, DeepSeek 0.007; Gemini-3-Pro, Claude-4.5, ChatGPT-5.2, Grok-4.1 0.000; R1 98% valid instances yet far below CTM/BDM | b03, b05, d04, d22 | Contested; one group, own metric and reference method |
| Time-series models only help where a pattern exists | binary climbers: Lag-Llama 70%, TimeGPT-1 and Chronos about 50%; random about 50% | b04 | Single-source |
| Good next-bit coding is not mechanism discovery | 26 checkpoints, 5 families, 0.8-35B; none within 3.32-bit bound; at 24 symbols best trails by 4.5 bits, median 36.5, worst 128; at 256 three settle at 7-13 bits | a19, d05 | Single-source |
| Small test of coding versus extrapolation | 48 environments. Extrapolation: Transformer 0.544 [0.511, 0.579]; uniform mixture 0.748; pyCDM 0.717; finite-program 0.654; pyBDM 0.643. Mechanism recovery: Transformer 0%, pyCDM 37.5%, pyBDM 27.1%, mixture 16.7%. Context-tree CTW-D8 log loss 0.814 vs Transformer 6.890, extrapolation 0.538 vs 0.544 (q = 0.7523) | a20, a21, d05 | Single-source; small task-local Transformer |
| Closed self-training is flat, verified recursion improves | 3 loops, 14 cycles, from 8 bits | a22 | Single-source |
| Intrinsic self-correction lowers accuracy | GPT-3.5 GSM8K 75.9 to 74.7; CommonSenseQA 75.8 to 41.8; HotpotQA 26.0 to 25.0; with oracle 84.3/89.7/29.0. GPT-4 GSM8K 95.5 to 89.0; oracle 97.5 | d15, d16 | Established (2022-2024 models) |
| Transformers fail length generalisation on some regular tasks | Even Pairs 96.4; simple modular arithmetic 24.2; Parity 52.0; Cycle Navigation 61.9; only stack or tape RNNs solve context-free or context-sensitive tasks | d17 | Established (small models from scratch) |
| Recognition of context-free languages in context | RELIC-500 (chance 50%): o3 70.4 +-1.9, gpt-4.1-mini 63.4, o4-mini 59.2, gpt-4.1-nano 54.1, gpt-4.1 53.9; gemma-3-1b 48.8; DSR1-7B 47.9; at the largest grammars all at or below chance | d18 | Single-source |
| Reasoning effort falls near collapse | puzzles collapse at N of 8 and up; thinking tokens peak then fall with up to 64k budget | d19, d20 | Contested (Lawsen: output limit and impossible instances) |
| Non-vacuous bounds for LLMs need heavy compression | GPT-2 small: bits-per-dim 12.12 (SubLoRA), 13.09 LoRA, 14.59 subspace, 70.76 original, 15.62 random; top-1 error bound 96.41%, top-100 58.34% | b19 | Single-source |
| gzip classifier claim weakens after fixing ties | kNN gzip 0.730 vs bag-of-words 0.744; error up to 9 points from tie handling; 100-shot sentiment 0.549 in 244.9 s vs 0.581 in 7.9 s | c21 | Single-source (a correction) |
| Hallucination as coding | facts seen fewer than 508 times consistently hallucinated (7.2M-parameter toy) | a18, b15, b26 | Single-source; synthetic |
| Wan and Mei low-confidence few-shot picking | Qwen 3B SMS 76.62 (high) to 90.07 (low); Emotion 55.21 to 56.03; Qwen 7B SMS 92.73 to 94.60; Llama 3.2 3B SMS 64.94 to 73.22, Emotion 36.40 to 41.86; Llama 3.1 8B SMS 85.22 to 85.56 | a09, d09 | Single-source; no random baseline |
| Transformer simplicity bias | random-init GPT-2 beats the 0.5 chance on structured length-10 bitstrings | b18 | Established (two sources) |

## 4. Mechanisms and models

**4.1 Code length from a language model (implementable).** For a string x of n tokens under model P: bits = sum over t of minus log2 P(x_t given x before t). An arithmetic coder turns this into a real file with about 2 bits of overhead in total. Bits per character = bits divided by character count (not token count, or tokenisers are not comparable). Fix the context window across models, as Huang did.

**4.2 Three ways to count a trained model's cost.**
- *Two-part:* code length = bytes of the weights + log-loss of the data. Deletang used 2 bytes per parameter. This punishes big models unless the dataset is of the order of a terabyte.
- *Variational:* a bound built to be short; in practice a loose bound (Blier: MNIST ratio 0.12 at 95.5% accuracy).
- *Prequential:* train on the first k points, code point k+1, repeat. Total = the learning curve summed. Implementation: choose block sizes (for example doubling), continue training, sum losses. For LLM pretraining it is the sum of the training loss over the stream, which is why Wan treats the weights as free. Catch-up cost: large models pay a lot early; use model switching.

**4.3 Why raw rate and prequential rate differ.** Raw rate hides the learning cost; the prequential code includes it. A frozen pretrained model applied to new data is "free" only because its learning cost was paid earlier, on other data. In-context adaptation (no gradient step) is the real source of the gain on images and audio (c10): rates fall fast with sequence length, and a model trained on enwik8 only does well on text-like data.

**4.4 In-context learning as prequential coding (Elmoznino, c15).** The loss of next-token prediction over a context equals the prequential code length of the context under a learner. Minimising it jointly minimises the fit error and the complexity of the function inferred from context. Engineer's reading: when examples go in a prompt, prefer sets that make later examples cheap to predict (cumulative loss), and prefer the simplest rule that fits all of them.

**4.5 Statistical versus algorithmic compression.** A statistical code shortens data using frequencies in the distribution. An algorithmic code is a program whose output is the data. Statistical compression can be excellent without ever finding the generator (Zenil: context tree log loss 0.814 and Transformer 6.890 give the same extrapolation 0.538 vs 0.544; Transformer mechanism recovery 0%). The test for the second kind is the Kolmogorov Test: give a sequence, require the shortest program in a fixed language, count the compression rate only if the program runs and reproduces the data exactly. Implementation: sandbox, exact match check, rate = program length divided by sequence length, gzip as the baseline.

**4.6 Mechanism-search baseline (Zenil).** Enumerate small programs (CTM and BDM give a complexity score by running small Turing machines and counting output blocks), weight by 2 to the minus length, keep those consistent with the observed prefix, predict by the mixture. On 48 environments this beat the small Transformer on extrapolation (0.748 versus 0.544). Our scaffold's "hypothesis, run, check" loop (S2 to S4 to S7) is the same idea with the LLM proposing the programs.

**4.7 Wan's step-count argument (theory).** Claim: a decoder-only transformer M(t, x, y) exists whose limit over t equals the conditional complexity C(x given y); more execution steps (bigger model or more intermediate tokens) approach it. The proofs need infinite-precision rationals and hardmax attention. Corollary 4.3: you cannot tell, for a given x and t, how much error is left. Corollary 4.5 uses Subset Sum: with NP not equal to P, a polynomial-time model cannot solve all instances. Practical content that survives: a fixed single forward pass cannot solve hard problems, so search and verification outside the pass help. No measured effect (b25).

**4.8 Compression as a contamination screen.** Huang's recipe (c14): collect fresh text, compute bits per character at a fixed context, regress benchmark mean on it, remove outliers above the line. Min-K% Prob (k = 20) flags training exposure. Li et al. use time slices after the cutoff.

## 5. What holds up

**Holds (established).**
- The identity between log-loss and code length (theorem, several sources).
- The accounting dependence: raw rate favours large LLMs; two-part adjusted rate ruins them (14008.3% for Chinchilla 70B on 1 GB); prequential codes sit between and favour the learner (Blier; Elmoznino).
- Compression on fresh matched text ranks base models (r about -0.93 across 31 models). It also detects contamination.
- Intrinsic self-revision does not help; external feedback does (Huang 2024, Kamoi survey; Zenil's small closed-recursion test agrees from a different group).
- Transformers trained from scratch fail length extrapolation on some regular and on non-regular tasks (Deletang 2023).

**Weakens on re-test.**
- Huang's line: a different group found a log shape for code (Pearson -0.956 on log score; linear fit shows no clear correlation on modern code models) and r of only 0.41 to 0.72 with MMLU when size is held at 7-12B activated parameters. Huang's own data have no control for size or tokens, so scale may drive much of the -0.93. Not tested on reasoning models; chat models were excluded by the authors.
- gzip text classifier (Jiang 2023 [M]): after tie-break correction, 0.730 versus 0.744 for bag of words (Opitz). A failed replication of the compressor-as-classifier headline, though gzip stays competitive few-shot.
- Deletang's own caveat: image and audio leakage into web text judged unlikely, not excluded.

**Contested.**
- SuperARC and the 26-checkpoint test: strong claims, one group, own reference method, own metric. Citation scans (d22) find no replication. The Kolmogorov Test has 7 citing works, none a replication with frontier or reasoning models.
- Reasoning effort decline (Illusion of Thinking against Lawsen): evaluation design may explain the collapse. Lawsen's preliminary result that asking for a generating function rescued Tower of Hanoi is a small point for compression as capability.

**Interventions that worked.** Independent verification in a recursion (Zenil's small test); oracle or external feedback in self-correction (GPT-3.5 CommonSenseQA 41.8 after self-correction, 89.7 with oracle); training a model on real-data targets (SeqCoder-1.5B).

**Interventions that did not work.** Execution feedback given to a model trained only on gold programs (synthetic 86.6 to 75.9); chain of thought on the Kolmogorov Test (-1.3, -5.1, +2.1 points); an o1-mini reasoning model (57.2 vs 56.5); training on synthetic only (under 0.1 on real data); self-correction without feedback.

**Moderators.** Corpus match (domain); base versus fine-tuned model; contamination; sequence length (program accuracy falls, gzip improves); natural versus synthetic data; model size; whether the model has a stack or tape (Chomsky).

**Open replications.** No independent group has run SuperARC or 2601.05280 with frontier models and a scaffold at equal tokens (gap 1, K25). The Huang line is untested on reasoning models (gap 2, K21).

## 6. Language models

**As compressors.** Chinchilla 70B reaches 8.3% on enwik9 against gzip's 32.3%. LLaMA-7B gets 0.71 bits per character on text8. These are raw rates. Cost: LLMZip about 227 h for 10 MB with Llama3-8B; FineZip cut it to about 4 h.

**As short-program writers.** GPT-4o and Llama-3.1-405B fail 40% and 78% of natural sequences. Accuracy falls with length (Llama-405B 47.1 to 14.2 from 16 to 128 symbols) while gzip improves (0.966 to 0.622). More than 30% of failures hard-code the input. A trained 1.5B model reaches 69.5 on audio-16bit when trained on audio. o1-mini is no better than GPT-4o (57.2 vs 56.5). Chain of thought: -1.3, -5.1, +2.1.

**On SuperARC.** The best LLM is 0.042; recent frontier models (Gemini-3-Pro, Claude-4.5, ChatGPT-5.2, Grok-4.1) score 0.000 because they print the input. Newer versions often score no better than older ones. Single group.

**As Solomonoff approximators.** 26 served checkpoints (0.8-35B, 1.9-8.5 bits per weight): none within the 3.32-bit bound against a mixture. Young and Witbrock list evidence for and against; the Grau-Moya meta-training result [M] shows Transformers best at training length and often worst on longer sequences.

**On context-free recognition.** o3 70.4% against 50% chance on RELIC-500; at the largest grammars all models are at or below chance. Reasoning models shorten their reasoning as difficulty rises and guess.

**On self-revision.** GPT-4 GSM8K 95.5 falls to 89.0 after two rounds of intrinsic correction. Oracle labels give 97.5, which is not real self-correction.

**What changed the result.** Matched fresh corpus (raises Huang's correlation); chat tuning (breaks it); size control (drops it to 0.41-0.72); external feedback (rescues revision); training on the target modality (large gains, no transfer); asking for a generator instead of a move list (Lawsen's reading of Hanoi). Nothing in the evidence shows that a reasoning scaffold raises program-length approximation. That test is missing.

**In-context example choice.** Wan and Mei: low-confidence few-shot examples beat high-confidence ones, large only for SMS on small models (Qwen 3B 76.62 to 90.07); other cells move 0.1 to 0.8 points; no random baseline.

## 7. What our agent should take

Background only. Nothing here changes SCHEMA.md without a test. Status marks: [E] established, [S] single-source, [C] contested. Parts: G guardrail, S state, O operator, memory.

### Add now (established)

| Item | Part | Status | Evidence |
|---|---|---|---|
| Do not use code length, log-loss or "it fits the data" as proof an answer is right; the identity says nothing about correctness. This supports G3 (check on something the answer was not fitted to) and G10 | G3, G10 | [E] | K01, K10 shape; a21, d05 |
| Revise only with an outside check or the real failing output; intrinsic revision lowers accuracy (GPT-4 95.5 to 89.0). Already G2 and 4b; add this evidence line to the G2 record | G2 | [E] | K11; d15, d16 |
| Where a task needs length generalisation (counting, parity, long string manipulation), give the scaffold code execution or external memory instead of bare reasoning; Transformers fail parity (52.0) and modular arithmetic (24.2) | S3, S4 (code tool) | [E] for small models, assumed for ours | K16; d17 |
| When benchmarking or choosing a base model by loss, use fresh text after the cutoff and matched domain; contamination makes loss and score drift apart | bench method, not schema | [E] | K05, K15; b14, b20, c13 |
| Do not add a "compress your notes" or "find the shortest description" operator on the strength of the compression slogan. Add to 4b: no measured gain from prompting a model to compress or find the shortest rule | 4b | [E] by absence of any scaffold test | K09, K25 |

### Test first

| Item | Part | Status | Evidence |
|---|---|---|---|
| S7 tie-break "shortest rule" using program length, and rejection of copy-the-input programs (hard-coded answers) | S7, S4 | [S] | K07, K08; a17, b24 |
| Reasoning-effort monitor: if reasoning tokens fall as difficulty rises, force code or an external checker | G11, S6 | [C] | K22; d18, d19, d20 |
| Execution-feedback repair loop for program-writing tasks (not shown to help a small model; untested for frontier models) | S5 | [S] | K23; d13, d14 |
| Low-confidence few-shot example choice in lessons or demos | memory, O1 | [S] | K13; d09 |
| Order in-context lessons by cumulative loss (prequential) | memory | [S] theory only | K04; c15 |
| Use a program-search tool outside the model for rule induction on SuperARC-like items | O3, S3 | [C] | K09, K10; b06, a20 |
| Ask for a generating function or program instead of an enumerated answer when the output is long (Hanoi-style) | S1, O6 | [C] | d20 |

## 8. Concrete tests on our bench

All tests: both arms at equal total tokens (setup counted, G7). Report a 95% interval.

1. **Sequence-to-program (Kolmogorov Test items).** Item type: 100 binary or digit sequences, lengths 16 to 128, natural (audio, text, DNA) and synthetic. Arm A: plain model, one program. Arm B: scaffold with sandbox execution, reject programs that contain the input literal, S7 prefers shorter exact programs. Metric: exact-match rate and compression rate versus gzip on correct programs. Expected: B above A on exact rate by 5 to 15 points; the main readout is the hard-coding rate (above 30% in the original).
2. **SuperARC-style items.** Item type: binary sequences of rising complexity from a public script. Arm A: plain. Arm B: scaffold with program-search tool. Metric: SuperARC score and fraction of "print the input" answers. Expected: plain near 0.04 or below; the tool arm higher if the critics are right that search, not prediction, is missing. This is also the missing independent replication (gap 1).
3. **Reasoning-effort monitor.** Item type: RELIC-style grammar items in size bins. Arm A: plain reasoning. Arm B: same plus a code check that, when reasoning length drops below a floor on large items, sends the item to a parser tool. Metric: class-balanced accuracy by size bin. Expected: B above A at large sizes; no difference at small sizes.
4. **Repair loop with execution.** Item type: the 100 program-writing items of test 1. Arm A: one shot. Arm B: up to 2 repair rounds showing the real failing output (G2). Metric: exact-match rate. Expected: gain on natural data; the 1.5B model gained only 6.5 to 8.7 on audio, so the effect may be below 5 points.
5. **Length generalisation.** Item type: parity, modular arithmetic, string reversal at lengths 10 times the examples. Arm A: chain of thought. Arm B: code execution. Metric: accuracy by length. Expected: A falls with length; B flat.
6. **Low-confidence few-shot examples.** Item type: 3 classification sets, 10 shots. Arms: low-confidence, high-confidence, random (the missing baseline). Metric: accuracy over 5 seeds. Expected: low beats random only for small models on SMS-like tasks; about zero for our model.
7. **Intrinsic versus external revision.** Item type: GSM8K-style and ARC items. Arm A: self-revision. Arm B: revision with a checker. Metric: net corrected minus broken. Expected: A at or below 0; B above 0.
8. **Compression proxy sanity.** Item type: our own pool of candidate base models. Metric: Pearson of fresh-text bits per character with bench score, after regressing out parameter count. Expected: r in 0.4 to 0.7, not -0.93. Background; useful only to choose among base models.

## 9. What does not transfer, and why

- **Raw compression rates.** They measure a frozen model on a static stream and ignore weights. Our agent is not a compressor.
- **Huang's line.** Base models only; chat models excluded; no reasoning models. Our agent uses a fixed chat or reasoning model, so there is nothing to vary.
- **Wan's theory.** No experiment; assumes infinite precision and hardmax attention. It cannot justify any schema element.
- **Zenil's 48 environments.** A small Transformer trained on the task, not a frontier model. SuperARC uses the authors' own metric.
- **SeqCoder training results.** Training a 1.5B model on programs is not available to a scaffold.
- **Chomsky results.** Small models trained from scratch; our model is pretrained and has tools and chain of thought, which play the role of the stack or tape.
- **Toy hallucination threshold (508 times).** A 7.2M-parameter synthetic model.
- **Prequential code details.** Needs retraining in stages; we do not train.
- **Hard-coding failure.** True of prompted code generation on arbitrary sequences; our checks (G3) already reject answers fitted to the examples.

## 10. Open questions

1. Has any independent group replicated SuperARC or 2601.05280 with frontier models plus a scaffold at equal tokens? (Not found; gap 1.)
2. Does Huang's r of -0.93 survive for reasoning models and after regressing out parameters and training tokens? (Gap 2; partly answered for base models: 0.41 to 0.72 with a size band.)
3. What is the cross-domain correlation in Huang Fig 6? Fragments suggest -0.68 and -0.83; needs the image. (Gap 3.)
4. Does a verify-by-execution repair loop with a frontier model close the Kolmogorov Test gap, or does hard-coding persist? (Gap 4.)
5. Is the Wan and Mei low-confidence effect real against a random baseline, on other tasks and models? (Gap 5.)
6. Do test-time reasoning tokens measurably improve program-length approximation? Wan's central claim is untested. (Gap 6.)
7. Does closed self-revision stay flat for current reasoning models? (Gap 7; closed for 2022-2024 models only.)
8. Does the Chomsky result hold for frontier models with chain of thought on length generalisation? RELIC tests recognition, not extrapolation. (Gap 8.)
9. Not opened: the Time-for-Accuracy (logical depth) work and Solomonoff theory beyond abstracts; Shannon 1951, Rissanen 1978, NNCP, Grau-Moya, Jiang 2023 and Min-K% were second-hand.

## 11. Sources

[V] = opened and read this session; [M] = snippet or second-hand only.

- [V] Deletang et al. (2024) Language Modeling Is Compression. https://arxiv.org/abs/2309.10668
- [V] Deletang et al. (2023) Neural Networks and the Chomsky Hierarchy. https://arxiv.org/abs/2207.02098 (re-read in d17; a24 was second-hand)
- [V] Huang, Zhang, Shan, He (2024) Compression Represents Intelligence Linearly. https://arxiv.org/abs/2404.09937
- [V] Wan (2025) Unifying Two Types of Scaling Laws from the Perspective of Conditional Kolmogorov Complexity. https://arxiv.org/abs/2501.06802
- [V] Wan and Mei (2025) LLMs as Computable Approximations to Solomonoff Induction. https://arxiv.org/abs/2505.15784
- [V] Zenil, Uthamacumaran, Ozelim (2026) LLMs are Shannon Lossy Compressors Not Solomonoff Induction Estimators. https://arxiv.org/abs/2601.05280
- [V] Hernandez-Espinosa, Ozelim, Abrahao, Zenil (2025/2026) Can Complexity and Uncomputability Explain Intelligence? SuperARC. https://arxiv.org/abs/2503.16743
- [V] Yoran et al. (2025) The KoLMogorov Test: Compression by Code Generation. https://arxiv.org/abs/2503.13992
- [V] Young and Witbrock (2024) Transformers As Approximations of Solomonoff Induction. https://arxiv.org/abs/2408.12065
- [V] Valmeekam et al. (2023) LLMZip. https://arxiv.org/abs/2306.04050
- [V] Mittu et al. (2024) FineZip. https://arxiv.org/abs/2409.17141
- [V] Blier and Ollivier (2018) The Description Length of Deep Learning Models. https://arxiv.org/abs/1802.07044
- [V] Voita and Titov (2020) Information-Theoretic Probing with MDL. https://arxiv.org/abs/2003.12298
- [V] Elmoznino et al. (2025) In-Context Learning and Occam's Razor. https://arxiv.org/abs/2410.14086
- [V] Pan, Wang, Liao, Li (2025) Understanding LLM Behaviors via Compression. https://arxiv.org/abs/2504.09597
- [V] Goldblum, Finzi, Rowan, Wilson (2024) No Free Lunch Theorem, Kolmogorov Complexity, and Inductive Biases. https://arxiv.org/abs/2304.05366
- [V] Lotfi et al. (2024) Non-Vacuous Generalization Bounds for LLMs. https://arxiv.org/abs/2312.17173
- [V] Li, Guo, Guerin, Lin (2024) Evaluating LLMs for Generalization and Robustness via Data Compression. https://arxiv.org/abs/2402.00861
- [V] Li et al. (2025) Understanding is Compression (LMCompress). https://arxiv.org/abs/2407.07723
- [V] Opitz (2023) Gzip versus bag-of-words for text classification. https://arxiv.org/abs/2307.15002
- [V] Xuyang et al. (2026 v5) Is Compression Really Linear with Code Intelligence? https://arxiv.org/abs/2505.11441
- [V] Yuan, Shao, Li (2026) Information Capacity. https://arxiv.org/abs/2511.08066
- [V] Mazor, Morgan, Pass (2026) Language Modeling is Monotone Compression. https://arxiv.org/abs/2610.11031
- [V] Ebtekar, Hutter, Sutherland (2026) Understanding Generalization Requires Universal Induction. https://arxiv.org/abs/2609.34458
- [V] Shaw et al. (2026) Bridging Kolmogorov Complexity and Deep Learning. https://arxiv.org/abs/2509.22445
- [V] Huang et al. (2024) Large Language Models Cannot Self-Correct Reasoning Yet. https://arxiv.org/abs/2310.01798
- [V] Kamoi et al. (2024) When Can LLMs Actually Correct Their Own Mistakes? https://arxiv.org/abs/2406.01297
- [V] Petty et al. (2026) RELIC: Recognition of Languages In-Context. https://arxiv.org/abs/2506.05205
- [V] Shojaee et al. (2025) The Illusion of Thinking. https://arxiv.org/abs/2506.06941
- [V] Lawsen (2025) The Illusion of the Illusion of Thinking. https://arxiv.org/abs/2506.09250
- [V] Semantic Scholar citation scans (SuperARC, 2601.05280, Kolmogorov Test, Wan, Huang). https://api.semanticscholar.org/graph/v1/paper/arXiv:2503.16743/citations
- [M] Grau-Moya et al. (2024) Learning universal predictors. https://arxiv.org/abs/2401.14953
- [M] Bellard NNCP. https://bellard.org/nncp/
- [M] Shannon (1951) Prediction and entropy of printed English. https://doi.org/10.1002/j.1538-7305.1951.tb01366.x
- [M] Rissanen (1978) Modeling by shortest data description. https://doi.org/10.1016/0005-1098(78)90005-5
- [M] Jiang et al. (2023) gzip + kNN classification. https://aclanthology.org/2023.findings-acl.426/
- [M] Sutskever (2023) An observation on generalization. https://simons.berkeley.edu/talks/ilya-sutskever-openai-2023-08-14
- [M] Shi et al. (2024) Min-K% Prob. https://arxiv.org/abs/2310.16789
- [M] Hutter Prize. http://prize.hutter1.net

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 7 established claims: 3 confirmed as written, 4 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **C11.10-K05** (reworded: the sources support less). -0.93 and RMSE 3.1% over 31 LLMs, weaker mismatched-corpus correlation, exclusion of fine-tuned/contaminated Qwen models, and Pearson -0.956 on log score (Xuyang et al., open and closed sets) are confirmed; but the r 0.41-0.72 with MMLU at 7-12B activated parameters could not be found in Yuan et al., which uses 'information capacity' (compression relative to compute), not bits per character; Huang et al. also have no size-controlled analysis. Corrected claim: Across 31 base LLMs, bits per character on matched fresh text correlates with the benchmark mean at about -0.93 (RMSE 3.1%). The link weakens with a mismatched corpus, and fine-tuned or contaminated models are excluded from the fit; for code the relation is logarithmic rather than linear (Pearson -0.956 against log score). A separate study of 'information capacity' (compression relative to compute) among 7-12B activated-parameter models reports a weaker, corpus-dependent link to MMLU, but the specific r values 0.41-0.72 were not verified.
- **C11.10-K14** (now single-source: the sources are not independent). Only Goldblum et al. (listed twice as b18 and b27) supports the claim: random-init GPT-2 does beat chance on low-complexity sequences, but the 'simplicity bias helps generalisation' step is the authors' own contention; Young and Witbrock's abstract does not address simplicity bias or random-init GPT-2.
- **C11.10-K15** (reworded: the sources support less). Li et al. do show compression worsening after cutoff for many models (e.g. LLaMA-65B 20% worse on 2023 Wikipedia) but not on arXiv/images, and they only 'believe' 2023 data is not in pretraining since most cutoffs are unknown, so 'contamination-free' is an assumption; the second source (Huang et al., Min-K% note) does not support the claim. Corrected claim: Compression rate on time-sliced data from after a model's training cutoff is a contamination-resistant test (assuming the slice postdates pretraining); rates worsen after the cutoff for many models (not on arXiv text), e.g. LLaMA-65B 20% worse on 2023 Wikipedia.
- **C11.10-K16** (reworded: the sources support less). Table 2 numbers match (Transformer parity 52.0, modular arithmetic simple 24.2; training lengths 1-40, test 41-500; all trained from scratch), but Transformers and LSTMs do solve the context-sensitive Bucket Sort (91.9, 99.3), and Tape-RNN fails Binary Multiplication and Compute Sqrt while Solve Equation is unsolved by all, so 'fail on non-regular tasks' and 'only stack or tape RNNs solve' are slightly too absolute. RELIC (frontier LLMs) is a different study and does not bear on the claim. Corrected claim: Chomsky-hierarchy tests (small models trained from scratch, lengths 1-40, tested on 41-500): Transformers fail on nearly all non-regular tasks (except Bucket Sort, 91.9) and also on some regular ones (parity 52.0, simple modular arithmetic 24.2); only stack- or tape-augmented RNNs generalise on context-free or context-sensitive tasks, and not on all of them. Not tested on pretrained frontier LLMs in that paper.
- **C11.10-K02** (now single-source: only one opened source, code check).
- **C11.10-K03** (now single-source: only one opened source, code check).
