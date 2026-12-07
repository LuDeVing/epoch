# Critique: Prediction as compression, critique (C11.10)

## Corrections made (sources re-opened this session)
1. Deletang et al. 2024, Table 1 (1GB, chunk 2048): Chinchilla 70B adjusted rate is 14008.3% on enwik9 (raw 8.3%), not 21.9%. The 21.9 belongs to Transformer 800K. Lines b22 and c06 are wrong on this. a03 is right (about 14,000%). Llama 2 7B adjusted 1408.9%.
2. Deletang abstract values (43.4% ImageNet, 16.4% LibriSpeech, PNG 58.5, FLAC 30.3) differ from Table 1 at chunk 2048 (48.0, 21.0; FLAC 32.2). Different settings. Quote the setting.
3. Huang et al. 2024: overall Pearson -0.93, RMSE 3.1%, per-domain about -0.95: confirmed. The cross-domain figure -0.68 (c12, c28) comes from a garbled figure label and is not in the text. Text says only "significantly weaker". Unverified.
4. Yoran et al. 2025 Table 2: gzip rates 0.966/0.846/0.736/0.622 are for lengths 16/32/64/128 (b09 said 32/64/128). Llama-405B accuracy 47.1/29.9/20.9/14.2. 40% and 78% failure on natural data confirmed; 27.2% and ">99% error in first 16 chars" confirmed.
5. SuperARC (arXiv 2503.16743v5) Table 1: CTM/BDM 1.000; ChatGPT-4.5 0.042 best LLM; Gemini-3-Pro, Claude-4.5, ChatGPT-5.2 and others 0.000. Confirmed. Zenil 2601.05280v6: 26 checkpoints, 0.544 vs 0.748, 0.814 vs 6.890: confirmed.
Corrections are also stored in evidence_d.jsonl (d01-d05).

## Contradictions between sources
- "LLMs compress well" (Deletang raw rates, Huang r = -0.93) vs "LLMs are not Kolmogorov compressors" (Yoran, SuperARC, Zenil 2026). These measure different things: statistical code length of data vs shortest program. Not a true contradiction, but papers talk past each other.
- Wan (2025) says LLM training approximates conditional Kolmogorov complexity; Zenil 2026 says cross-entropy fits supplied conditionals and does not give a program-weighted mixture. Wan has no experiments; Zenil's tests are small and synthetic.
- Deletang says counting parameters ruins LLMs as compressors; Blier and Ollivier (prequential codes) say the right code makes deep nets compress well. Both true under different code definitions.

## Weak spots
- The strongest critics (SuperARC, Zenil 2026, partly Yoran) come largely from one group (Zenil) with its own reference method (CTM/BDM). No independent replication found.
- Wan (2025) is theory only; proofs assume infinite precision.
- Huang correlation is across base models with different sizes, so it may reflect scale alone. Contamination removed by hand (3 Qwen models).
- Zenil 2026 uses 48 small synthetic environments; Transformer there is small.
- Wan and Mei claim (low-confidence few-shot examples win) was only seen as a table line; not independently tested.

## Seen only in snippets or not opened
a24, a25, a26, a27, a28, c24, c25, c26, c27 (second-hand: Deletang Chomsky tests, Grau-Moya, NNCP, Shannon 1951, Rissanen 1978, Jiang gzip, Sutskever talk, Min-K%, Hutter Prize). The earlier Zenil 2025 snippet-search gap (c29) is resolved: the paper is arXiv 2601.05280.

## GAPS
1. Has any group other than Zenil's replicated SuperARC or the 2601.05280 results, with frontier models and a reasoning scaffold, at equal tokens?
2. Does Huang's compression-benchmark line (r = -0.93) hold for reasoning models, or after controlling for parameter count and training tokens?
3. What is the true cross-domain correlation in Huang Fig 6 (the -0.68 value)?
4. Does a verify-by-execution or iterative-revision step close the Kolmogorov Test gap (40%/78% failure), or does hard-coding the input persist?
5. Is Wan and Mei's low-confidence few-shot selection effect real on other tasks and models?
6. Do test-time reasoning tokens act as extra "execution steps" with measurable gain in program-length approximation (Wan's claim), tested empirically?
7. Does closed self-revision stay flat on external accuracy for frontier LLMs, as in Zenil's small test, and does independent checking fix it?
8. Does the Deletang Chomsky-hierarchy result (regular vs higher tasks) still hold for current frontier models with chain of thought?

## Gap search results (evidence d06-d23)
Gap 1 (independent replication of SuperARC or 2601.05280 with frontier models, scaffold, equal tokens): OPEN. Citation scans (d22) show no citing replication; the Kolmogorov Test has 7 citing works, none a replication. No scaffold-at-equal-tokens test found anywhere.

Gap 2 (Huang r = -0.93 for reasoning models, or controlling for size and tokens): PARTLY CLOSED. Independent work shows the link is weaker or non-linear: code BPC vs score is logarithmic (Xuyang, d06, Pearson -0.956, RMSE 5.7%); with model size held at 7-12B activated parameters, r with MMLU is 0.715 (English), 0.456 (code), 0.407 (Chinese) (Yuan et al., d07). Huang's own data has no size or token control (d12). Nobody tested reasoning models (d23). Still open for reasoning models.

Gap 3 (Huang Fig 6 value): STILL OPEN. Text layer fragments suggest -0.68 (math vs web text) and about -0.83 (knowledge vs code) (d11), but the figure image could not be rendered here. Keep as unverified.

Gap 4 (execution or revision closes Kolmogorov Test gap): PARTLY CLOSED, answer is "not by itself". Execution feedback on the 1.5B SeqCoder gave small gain on audio (6.5 to 8.7) and loss on synthetic (86.6 to 75.9); o1-mini matched GPT-4o (56.5 vs 57.2); CoT did not help (d13, d14). No frontier model with a true repair loop was tested. Hard-coding persistence under a repair loop is untested.

Gap 5 (Wan and Mei low-confidence few-shot effect): OPEN. Re-reading Table 1 (d09): large gain only on SMS for small models; other cells move 0.1-0.8 points; no random baseline, no seeds. No independent test.

Gap 6 (test-time reasoning tokens as extra execution steps, measured): PARTLY ADDRESSED, evidence is negative or mixed. RELIC (d18): o3 70.4% vs 50% chance, reasoning-token use falls on hard grammars. Illusion of Thinking (d19): effort declines near collapse; contested by Lawsen (d20), who attributes it to output limits and impossible instances. Nothing measures program-length approximation. Wan's claim stays untested (d08, d10 are theory).

Gap 7 (self-revision flat, independent checking fixes): CLOSED for 2022-2024 models. Huang et al. (d15) and Kamoi et al. survey (d16) agree with Zenil's small test: no gain without external feedback, gains with reliable external feedback. Not tested on current reasoning models.

Gap 8 (Chomsky-hierarchy result for frontier models with CoT): PARTLY CLOSED. Deletang 2023 re-read (d17) shows Transformers also fail some regular tasks (parity 52.0), correcting K16. RELIC (d18) tests frontier reasoning models on context-free recognition: near chance at large sizes. Length generalisation with CoT for frontier models not found.

Other corrections: K16 reworded; K11 raised to established (three sources, 2022-2024 models only); new claims K19-K25 added. Not opened this session: Time-for-Accuracy (logical depth) and the Solomonoff-induction theory beyond abstracts. Two scrape limits: Semantic Scholar and OpenAlex rate-limited; arXiv API returned empty.
