# Model selection links: deep document

*Subfield C11.06. Scope: BIC, Lasso and Ridge penalties. Why it matters for our agent: mostly background, with a few testable ideas. Evidence files: evidence_a-d.jsonl (ids a01-d17). Claims: claims.jsonl (C11.06-K01 to K29). Gaps and corrections: critique.md. Status marks: [E] established, [S] single-source, [C] contested.*

## 1. What it is

This subfield links three ways to stop a model from fitting noise.
- BIC counts parameters. Score = k ln(n) - 2 ln(L-hat). Lower is better.
- Ridge (L2) shrinks all coefficients toward zero. It keeps every variable.
- Lasso (L1) shrinks and sets some coefficients to exactly zero, so it fits and selects at once.

All three are one idea: a price on complexity. Under the Bayesian reading, ridge is a Gaussian prior (MAP), lasso is a Laplace prior (MAP), and BIC is a large-sample approximation to the log evidence of a model (a05, a02). Under the MDL reading, the price is code length: the cost of describing the model plus the data given the model (a18, c14).

Why this sits in an agent project. An agent with a scaffold has the same problem a regression has. It sees noisy evidence (samples, traces, checks) and must decide how many hypotheses to keep, how hard to trust each, and when extra detail is only fitting noise. The statistics literature gives exact answers for linear models. For LLM agents, almost none of it has been tested. Honest summary: the classical results are solid; the link to LLM reasoning is by analogy, and only a handful of 2022-2026 LLM studies touch it.

Nothing here changes the schema's core. Section 7 lists a few items that confirm existing guardrails and several that need a test first.

## 2. History and theories in depth

**Ridge (Hoerl and Kennard 1970).** An L2 penalty stabilises estimates under collinearity. Not opened this session (b20, [M]). It later got the Gaussian-prior reading.

**Lasso (Tibshirani 1996).** An L1 constraint gives selection and shrinkage together (d05, d06, opened). The paper's four simulations show that no penalty wins everywhere (section 3). On the Stamey prostate data lasso and best subset both chose lcavol, lweight and svi; lasso shrinkage was s = 0.44, chosen by generalised cross-validation (d06). The method first appeared in geophysics in 1986 (a04, Wikipedia).

**BIC (Schwarz 1978).** Derived by a Laplace approximation of the model evidence: p(x|M) ~ exp(-BIC/2 + O(1)) (a02). The penalty ln(n) per parameter exceeds AIC's 2 once n > 7 (a01), so BIC picks smaller models. Raftery's scale reads a BIC difference: 0-2 weak, 2-6 positive, 6-10 strong, over 10 very strong (a03). Limits: valid only when n is much larger than k; cannot cope with the huge model collections of high-dimensional selection (a03, a22). Schwarz's own paper was not opened (b05 used Wikipedia).

**Lasso consistency (Zhao and Yu 2006).** One condition, the irrepresentable condition, is almost necessary and sufficient for lasso to select the true model (a10, a11). If irrelevant variables are well correlated with relevant ones, lasso fails however large n gets. Toy case: n = 1000, x3 = (2/3)x1 + (2/3)x2 + (1/3)e; lasso cannot recover the true pair.

**Repairs.**
- Adaptive lasso (Zou 2006): reweight each penalty by 1/|beta-hat|^gamma from a first fit; oracle properties under conditions (d04, read via lecture slides only).
- Stability selection (Meinshausen and Buhlmann 2010): run selection on many half-samples, keep variables chosen in a large fraction; false-positive bound E(V) <= q^2 / (p(2 thr - 1)) (b07, b25).
- Extended BIC (Chen and Chen 2008): BIC's flat prior over models favours big model classes when p is large. EBIC adds 2 gamma log(number of models of that size). Consistent if gamma > 1 - 1/(2 kappa) when p = O(n^kappa); plain BIC is consistent only for kappa < 0.5 (d03, slides). Confirmed in graphical models by Foygel and Drton (d02).
- Relaxed lasso and L0-L2 (Hastie et al. 2017; Mazumder et al. 2022): fix best subset's overfitting at low SNR (a08, b04).

**Best subset versus lasso (Bertsimas 2016, then Hastie, Tibshirani, Tibshirani 2017).** Bertsimas et al. said best subset beats lasso, using SNR about 2-8 (low-dim) and 3-10 (high-dim). Hastie et al. re-ran and widened the grid (SNR 0.05 to 6, 10 log-spaced values). Result: neither dominates; the winner depends on SNR (a06, b01).

**Double descent and tuned ridge (2019-2022).** Min-norm interpolation shows double descent; optimally tuned ridge beats it at every aspect ratio (b08, b09).

**Transformers as regressors (2022-2023).** Trained transformers do in-context least squares, ridge and lasso-like selection (a12-a15, b14). This is the bridge from penalties to language models: the algorithm in the forward pass is a penalised regression.

**MDL and compression (2023-2025).** Deletang et al. show LLMs are strong compressors; Huang et al. link compression to benchmark scores; Elmoznino et al. show in-context learning minimises prequential code length (a17, a19, c14).

**LLMs using penalties (2024-2026).** LLM-Select (feature scoring from names), LLM-Lasso (LLM sets per-feature penalty weights), BoxLM and AutoStan (LLM writes models, picks by held-out score) (b17, a20, c18, c20).

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| BIC penalty per parameter exceeds AIC's when n > 7 | BIC = k ln n - 2 ln L; AIC penalty 2k; Gaussian: n ln(RSS/n) + k ln n | Schwarz 1978 via a01, b05 | [E] |
| BIC reading scale | Delta-BIC 0-2 weak, 2-6 positive, 6-10 strong, >10 very strong | Raftery 1995 via a03 | [E] |
| Best subset is not uniformly better than lasso | Crossover SNR about 1.22 (low setting n=100,p=10) and 0.42 (medium n=500,p=100) | Hastie et al. 2017 (a06, b01) | [E] |
| In p > n, no reason to prefer best subset or forward stepwise over lasso | Settings high-5, high-10; SNR 0.05-6; some PVE below 0 at low SNR | b03 | [E] |
| Realistic SNR is low | PVE 0.2 called typical; SNR 1 gives PVE about 0.45 (max 0.5); SNR 0.25 gives 0.1; SNR 6 gives 0.86 | a07, b21 (author judgement) | [S] |
| Relaxed lasso matches lasso at low SNR and best subset at high SNR | 50 lambda x 10 gamma grid; path under 0.01 s vs best subset up to 126 min (n=50, p=1000) | a08, b02 | [S] |
| Lasso needs the irrepresentable condition | n=100, p=32, q=5, beta=(7,4,2,1,1): margin eta > 0.2 gives near 100% correct; eta < -0.3 gives almost none | Zhao and Yu 2006 (a10) | [S] |
| Best penalty depends on signal structure | Ex.2 (all beta 0.85, SNR 1.8): ridge best, lasso CV 5.30, LS 6.50. Ex.3 (one beta 5, SNR 7): ridge worse than LS (3.53 vs 2.89). Ex.4 (n=100, p=40, SNR 9): ridge 57.4, lasso GCV 64.9, LS 137.3 | Tibshirani 1996 (d05) | [S] |
| Best subset overfits at low SNR; L0-L2 fixes it | L0 deteriorates relative to L1, L2 as k grows; L0-L2 much sparser at similar error | Mazumder et al. (b04) | [E] (with Hastie) |
| Optimally tuned ridge removes double descent | Proved for isotropic linear regression; tested SNR 1 and 5 | b08, b09 | [E] |
| Stability selection bound | E(V) <= q^2 / (p(2 thr - 1)) | b07, b25 | [S] |
| EBIC controls false discoveries in large p | gamma = 1 controls FDR; gamma = 0 slightly better power but much worse FDR; Case 3 GWAS 1414 SNPs, n=233 | d02, d03 (slides) | [E] (2 sources) |
| Exhaustive or stochastic BIC best in simulation; stepwise often returns null model | Compared BIC, AIC, lasso path, lasso CV, stepwise | Xu et al. 2025 (c23, c24) | [S] |
| Trained transformers do ridge in context | 2-4 layers match ridge; 8+ match OLS; best-fit ridge weight = sigma^2/tau^2; SPD 3.30e-05 at ratio 1/4 | Akyurek et al. 2023 (a12-a14, c17) | [E] |
| Trained transformers learn sparse functions near lasso | d=20: 0.58 vs lasso 0.62 (k=5); 0.09 vs 0.08 (k=10) | Garg et al. 2022 (a15) | [E] |
| Robustness limits of that | 40 examples: errors 0.0012, 0.0008, 0.0016, 0.0278 (one set) and 0.30, 0.013, 0.043, 0.58 (other set); scale labels not recorded | b22 | [S] |
| Weight decay in deep nets is not classical regularisation | GPT-2-124M, wd 0.1 and 0.3 give lower training loss than 0; vision: loss stabilisation | Andriushchenko et al. (a16, a23, b10) | [E] |
| LLM plus arithmetic coding compresses well | Chinchilla 70B: ImageNet 43.4%, LibriSpeech 16.4% vs PNG 58.5%, FLAC 30.3%; enwik9 raw 8.3% (Llama 2 7B 8.9%, gzip 32.3%) | Deletang et al. 2024 (a17, c10, c11) | [E] |
| Counting model size removes big-model advantage on small data | 2 bytes per float16 parameter; critical model size per data size | a18, c12 | [S] |
| Compression tracks benchmark score across models | 31 LLMs, 12 benchmarks; Pearson -0.93, RMSE 3.1%, about -0.95 per domain | Huang et al. 2024 (a19, c13) | [S] (correlational) |
| ICL minimises prequential code length; beats SGD with L2 at small data | small transformers and Mamba, 5 seeds | Elmoznino et al. 2025 (c14, c15) | [S] |
| LLM-Lasso beats lasso and 8 baselines | Plots only; lymphoma 161 x 1592; lung 516 LUAD vs 501 LUSC; RAG recall@1 90.74, @3 87.04, @10 85.19, @50 79.24 | Zhang et al. 2025 (a20, c03, c04) | [S] |
| LLM-Lasso under corruption | 800 most relevant of 1592 genes replaced by random strings; LLM-Lasso near lasso; LLM-only scoring below random; one rate, one task, GPT-4o | d01 | [S] |
| LLM-only selection from names rivals lasso | GPT-4 matches best data-driven baseline at top 30%; beats lasso on YouTube, ties on NBA; Llama-2 7B near random on NBA | Jeong et al. 2025 (b17, c05, c06) | [E] |
| Prompt tricks do not help feature scoring | 6 prompt designs x 2 decoding modes; CoT sometimes hurts | c07 | [E] |
| LLM-written models roughly match experts | ELPD: eight schools -30.42 vs -30.70; surgical -38.03 vs -40.29; peregrine -173.11 vs -142.19 | BoxLM (c18, c19) | [E] with AutoStan |
| Agent that gates changes on held-out NLPD | NLPD 2.16 to 1.2256; oracle 1.1442; TabPFN 1.2501; 3-segment model gave 15 divergences and was rejected | AutoStan 2026 (c20, c21) | [S] |
| MDL-guided formula search | About 50 of 133 formulas recovered; 43.92% above state of the art | SR4MDL (c22) | [S] |
| Same-model samples are correlated | GSM8K c = 0.60 (Qwen2.5-7B), 0.53 (Llama-3.1-8B), 0.45 (Mistral-7B); K_eff ceiling about 1.7-2.2; MV@32 81.9% vs 100% predicted if independent; template diversity lowers c in 55 of 60 cells (mean -16%) | Diversity Combining 2026 (d07) | [S] |
| Easy-task agreement is high | 60 GSM8K problems, K=40: 59/60 certified, median stop 7 samples, one wrong plurality | d08 | [S] |
| Raw likelihood is a weak verifier within a model | MATH, Llama-3.1-8B: majority 58.60 (N=8), 63.40 (N=64); mean self-certainty 46.92, 32.94; Borda p=1.2 64.10 at N=64 | Kang et al. 2025 (d09) | [E] (with d11, d14) |
| Cross-sample consistency beats own probabilities for hallucination | AUC-PR NLI 92.50, Prompt 93.42 vs Avg(-logp) 83.21, Max(-logp) 87.51; random 72.96 | SelfCheckGPT (d11) | [E] |
| Trace confidence filtering | AIME 2025, GPT-OSS-120B: 99.9% vs 97.0% majority; up to 84.7% fewer tokens | DeepConf (d10) | [S] |
| Longer instruction lists degrade following | 20 models, 500 instructions: best 68%; o3 62.8, grok-3 61.9, claude-3.7-sonnet 52.7, claude-opus-4 44.6, claude-sonnet-4 42.9, deepseek-r1 30.9, qwen3 26.9 | IFScale (d13) | [E] |
| Padding lowers reasoning | Accuracy 0.92 to 0.68 by 3000 tokens; next-word accuracy correlates negatively with reasoning accuracy | Levy et al. 2024 (d14) | [E] |
| Token-budgeted sample-then-judge | Llama-3.1-8B at 4k: BOSS 60.5 vs Adaptive-Consistency 58.6; best in 22 of 24 cells; judging same pools lifted plurality 58.4 to 60.3 | BOSS 2026 (d15) | [S] |
| Pretrained LLMs do in-context regression, noise-free | 50 examples, 100 seeds; Claude 3 MAE 0.14 vs linear regression 0.12 (1-of-3 informative) | Vacareanu et al. 2024 (d12) | [S] |

## 4. Mechanisms and models

**4.1 Penalised regression in one frame.** Minimise loss + lambda x penalty.
- Ridge: penalty = sum of beta squared. Closed form beta = (X'X + lambda I)^-1 X'y. Never exactly zero.
- Lasso: penalty = sum of |beta|. No closed form; solve by coordinate descent or LARS. Exactly zero for weak signals.
- Best subset (L0): penalty = number of non-zero. Needs mixed-integer search; minutes to hours (a08).
- Elastic net: both L1 and L2 (a04). With p > n plain lasso selects at most n variables.
- Bayesian reading: ridge lambda = sigma^2 / tau^2 (noise variance over prior variance). A bigger prior variance means weaker shrinkage (a13, c17).

**4.2 BIC as a rule.** For each candidate model compute n ln(RSS/n) + k ln(n). Pick the minimum. A difference above 10 is very strong evidence. Use only when n >> k and all models see the same response (a03). For large model spaces use EBIC: add 2 gamma ln(C(p,k)); gamma = 0.5 is a common compromise, gamma = 1 for strong false-discovery control (d02, d03).

**4.3 Choosing lambda.** Options: cross-validation (prediction), BIC (identification), generalised CV (Tibshirani used s = 0.44), or stability selection (fix expected false positives first, then derive the threshold) (b25). Hastie et al. used an independent validation set; at low SNR in p > n settings all methods tuned poorly (b02).

**4.4 Relaxed lasso.** Step 1: lasso to get the support. Step 2: refit on that support with shrinkage mixed back by factor gamma (10 values from 1 to 0 in the paper). Tune lambda and gamma on validation data. Cost: a second tuning parameter and inflated degrees of freedom near gamma = 0 (a08).

**4.5 Adaptive and weighted lasso.** Weight w_j = 1 / |beta-hat_j|^gamma from a pilot fit. Large pilot coefficients get light penalties. LLM-Lasso replaces the pilot with an LLM score (c01, c02).

**4.6 LLM-Lasso recipe.** (1) For each feature, prompt the LLM (optionally with retrieval over OMIM) for a score from 0.1 to 1; most should be near 1. (2) Penalty factor = score^alpha. (3) Choose alpha in {0..max} by k-fold CV. alpha = 0 is plain lasso, so CV loss cannot be worse than lasso (the guarantee is on CV loss, not test loss). (4) Fit the weighted lasso. Few-shot for small sets, zero-shot for large. Robust to bad priors because CV drives alpha toward zero (c02, d01).

**4.7 Stability selection recipe.** Repeat B times: draw a half-subsample, run the selector, record the chosen variables. Keep variables whose selection frequency exceeds thr (above 0.5 is required by the bound; 0.6 to 0.9 typical). Expected false positives are bounded by q^2 / (p(2 thr - 1)). Assumes exchangeability and a better-than-random selector; conservative (b07).

**4.8 Compression as code length.** Code length of data under a model = sum of -log2 p(token). With arithmetic coding it is achievable within a few bits. Two-part MDL adds the model's own description (2 bytes per float16 parameter in Deletang et al.). Prequential coding avoids counting parameters by coding each point with the model fit to earlier points; Elmoznino et al. show ICL's next-token loss is exactly this (a18, c14).

**4.9 Correlated-sample voting.** K_eff = K / (1 + (K-1) c). With pairwise correctness correlation c, effective size caps at 1/c. Estimate c from a small labelled pilot of about four paths (d07). Under equal correlation uniform weights are GLS-optimal, so soft weighting helps only when paths differ.

**4.10 Held-out gate for revisions (AutoStan pattern).** Loop: propose an edit, run it, compute the held-out score and diagnostics (divergences), keep it if the score improves, else revert. Caveat: repeated selection on one held-out set overfits mildly (c20).

## 5. What holds up

**Held up.**
- No penalty wins everywhere. Tibshirani 1996 (four simulations) and Hastie et al. 2017 (grid over SNR) agree in kind: the winner is set by signal strength and structure (d05, b01).
- Bertsimas's best-subset advantage did not survive a widened SNR range. It holds only above SNR about 0.4-1.2, depending on setting (b01). Mazumder et al. agree and repair it with an L2 term (b04). These are consistent, not in conflict.
- Tuned shrinkage beats no shrinkage: ridge beats min-norm interpolation at every aspect ratio (b08, b09).
- Trained transformers match ridge and lasso on synthetic tasks, in two independent labs (Garg et al.; Akyurek et al.) plus a proof by construction (Bai et al.).
- LLM-only feature scoring rivals lasso, and prompt tricks do not help (c05, c07).
- Large-p BIC needs the EBIC fix; two independent sources (d02, d03).
- Within one model, raw likelihood does not verify correctness (d09, d11, d14).

**Did not hold up or failed.**
- Best subset as the gold standard: failed at low SNR and in p > n (b03).
- Plain lasso consistency: fails when the irrepresentable condition fails (a10).
- Stepwise selection: often returns the null model (c24).
- The across-model compression-accuracy link does not carry within a model: perplexity does not separate correct from incorrect answers; next-word accuracy correlates negatively with reasoning accuracy across input lengths (d09, d14).
- "Weight decay as explicit regulariser" in deep nets is not the mechanism (b10). The authors' wording "never useful as explicit regulariser" is a strong generalisation.
- Model size is not monotone for LLM-Lasso: o1 was worse than GPT-4o; RAG hurt DeepSeek-R1 (c04). Domain metadata hurt BoxLM on peregrine (c19).

**Moderators.** SNR; correlation among predictors; p versus n; model size (Llama-2 7B near random on NBA, c06); meaningful feature names (c09); sample correlation among LLM paths (d07); task easiness (d08).

**Interventions that worked.** Prompt-template diversity cut correlation c in 55 of 60 cells (d07). Held-out gating rejected useless complexity (c21). Judging a shortlist under a token cap gave +1.9 points on small models (d15). Trace-confidence filtering saved up to 84.7% of tokens (d10).

**Did not work.** CoT and example prompts for relevance scoring (c07). Self-certainty weighting added only 0.3-0.7 points over majority at N=64 (d09). Soft weighting over correlated paths (d07).

**Unverified.** Zou 2006 and Chen and Chen 2008 were read through slides only; Hoerl and Kennard 1970 and Schwarz 1978 were not opened. Zou's simulation values were not extracted (d04).

## 6. Language models

**No study directly tests a BIC, lasso or ridge rule as a prompt or control rule for LLM reasoning.** b24 and d17 say so; the negative search is weak because the shared search budget ran out.

What exists:
1. *Trained small transformers* behave as ridge and lasso learners. Depth sets the algorithm (1 layer one gradient step; 2-4 ridge; 8+ OLS). Hidden size 16 (8-D) is enough for ridge-like behaviour (a14). Not pretrained LLMs.
2. *Pretrained LLMs on in-context regression* (Vacareanu et al.): Claude 3 MAE 0.14 vs linear regression 0.12 on the 1-of-3 task, rank 3 of 31 models, noise set to 0. Shrinkage under noise is untested (d12).
3. *LLM as prior* (LLM-Lasso, LLM-Select). Large gain from semantic knowledge when names are meaningful; model size matters; CV protects from a bad LLM (a20, b17, d01).
4. *LLM as model builder.* BoxLM matched experts on some datasets and lost on peregrine (-173.11 vs -142.19). AutoStan improved NLPD from 2.16 to 1.2256 by held-out gating, against an oracle of 1.1442.
5. *Compression.* LLMs compress images and audio better than PNG and FLAC. Across 31 LLMs benchmark score is nearly linear in compression (Pearson -0.93). Within one model, likelihood does not verify answers (d09, d14).
6. *Sample structure.* Samples from one model are strongly correlated; K_eff ceiling about 1.7-2.2; prompt-template diversity helps more than more samples (d07).
7. *Length costs.* Instruction following falls with instruction count (68% best at 500); padding lowers accuracy from 0.92 to 0.68 by 3000 tokens.

**What changed behaviour, by how much.** Template diversity: mean -16% in c. Judging a shortlist: +1.9 points (60.5 vs 58.6). Self-certainty Borda: +0.7 points (64.10 vs 63.40). Confidence filtering: +2.9 points on AIME 2025 and up to 84.7% fewer tokens (single report). Held-out gating: NLPD down 0.93 (2.16 to 1.2256).

## 7. What our agent should take

Part codes: G guardrail, S state, O operator, memory = memory section. Evidence ids refer to the evidence files; claim ids are C11.06-Kxx.

### Add now (established)

1. **Do not use a model's own likelihood or perplexity of a chain as a verifier.** Use code-run checks and cross-sample consistency. Part: G5 and G10 (confirms existing). Status [E]. Evidence d09, d11, d14; K24.
2. **Keep the scaffold short; put key rules first.** Each added instruction costs accuracy (68% at 500 instructions; 0.92 to 0.68 with padding; bias to earlier items). Part: G7 (the schema must pay for itself). Status [E]. Evidence d13, d14; K26.
3. **Accept a revision only if a held-out score improves; reject added complexity otherwise.** Part: G3 and S5/S8 (confirms existing). Status [E]. Evidence c18-c21; K18. Caveat: reuse of one held-out set overfits mildly.
4. **Same-model samples are correlated; more samples are not more independent evidence.** Part: G4 (confirms existing). Status [E] in the schema (F12), [S] for the numbers here. Evidence d07, d08; K22, K23.
5. **Do not use chain-of-thought or example prompts to improve relevance scoring of items.** Part: none (note in S2 or memory). Status [E]. Evidence c07; K17.
6. **Tuned shrinkage beats none, and which rule wins depends on signal structure.** Background only; no schema change. Status [E]. Evidence b01, b08, d05; K02, K08.

### Test first

| Item | Part | Status | Evidence |
|---|---|---|---|
| Penalty on number of branches or hypotheses (ln n style) vs fixed cap | G11/G12 | [S], no LLM study | K01, d17 |
| Breadth-aware acceptance threshold (EBIC idea: more candidates tried, higher bar) | S4/S7 | [S], untested in LLMs | K21, d02, d03 |
| Keep claims that recur across resampled runs (stability selection) | S4, S7 | [S] | K07, d11 |
| Diversify prompts before adding samples; pilot to pick K | S3, G4 | [S] | K22, d07 |
| Two-stage: broad shortlist, then judge under token cap | S6/S7 | [S] | K04, K27, d15 |
| LLM-proposed priors with data fallback (alpha chosen by held-out check) | G, S1 | [S] | K16, d01 |
| Route soft vs hard aggregation by estimated noise | S6/S7 | [C] | K02, K03, K29, d07 |
| Confidence-filter branches during generation | O (generation) | [S] | K25, d10 |
| Scaffold length vs accuracy on a real scaffold | G7 | [S] | K26, d13 |
| Few worked examples in memory vs summaries at small data | memory | [S] | K15, c15 |
| Correlated decoy facts in context | G | [S] | K05, a10 |

## 8. Concrete tests on our bench

All arms at equal total tokens, counting setup. Report mean and 95% interval over at least 3 seeds.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 branch penalty | ARC and BrainTeaser items with a checker | A: fixed cap of 4 branches. B: keep adding branches only while the gain in checker pass fraction exceeds a cost that grows with evidence size | Accuracy at equal tokens; branches kept | Small gain (0 to 3 points) or null; likely saves tokens on easy items |
| T2 stability filter | Multi-claim answers (fact lists, hypotheses) | A: single run. B: majority across runs. C: keep claims in at least 60% of 5 half-context reruns | False-claim rate and recall | Fewer false claims than A; small or no gain over B |
| T3 prompt diversity | GSM8K-like and ARC items | A: 8 samples, one prompt. B: 8 samples over 4 templates | Vote accuracy; estimated c | c drops about 16%; +1 to 3 points |
| T4 shortlist then judge | Items with weak checkers | A: sample plus code vote. B: 60% sample, 40% blind judge on shortlist | Accuracy | +1 to 2 points (BOSS size) |
| T5 prior with fallback | Evidence ranking over a context of facts, some corrupted or irrelevant | A: flat relevance. B: LLM prior alone. C: LLM prior mixed by held-out check | Recall of true evidence at fixed k | C close to A when the prior is bad, above A when good |
| T6 soft vs hard aggregation | Items split by agreement level (SNR proxy) | A: hard top-1. B: majority. C: weighted | Accuracy by stratum | Likely null; a stratum effect would be new |
| T7 scaffold length | Same items, scaffold at 25%, 50%, 100%, 200% of current length | One arm per length | Accuracy and tokens | Flat then decline; find the knee |
| T8 held-out gate | Revision loops (S5) | A: always accept revision. B: accept if held-out check improves | Accuracy; wrong accepts | B better on items with a mutated-input check |
| T9 decoy robustness | Context with correlated decoys (a fact that mixes two true facts) | A: sparse top-k evidence. B: diversified evidence | Correct evidence chosen | B resists decoys |
| T10 confidence filter | Open model with log-probs | A: full parallel. B: drop lowest 50% of traces by confidence | Accuracy and tokens | Token savings; accuracy flat or up |

## 9. What does not transfer, and why

- Closed-form results (BIC consistency, irrepresentable condition, EBIC gamma bounds) assume linear or generalised linear models with a fixed parameter count. An LLM chain has no k.
- SNR is defined for regression noise. Agent "signal" (agreement across samples) is not Gaussian and is correlated across samples (d07).
- BIC needs n >> k and the same response data across models (a03). Reasoning branches are few and not nested.
- Weight decay and classical penalties do not describe how pretrained LLMs generalise (b10). Do not import the analogy.
- In-context ridge and lasso were shown for small transformers trained on that function class, with proofs of existence (a12, b14, b24). Pretrained LLMs on text are not covered.
- Compression-accuracy linearity is across models (31 LLMs) and correlational; it gives no within-model verifier (d09, d14).
- LLM-Lasso needs a data matrix with many named features and a CV loop. Our agent has few items per task.
- LLM-Select needs meaningful names and a large model (c09, c06).
- Held-out gating needs held-out data; many tasks have only a few examples (G3 constraint).

## 10. Open questions

1. Does a ln(n)-style cost on branches beat a fixed cap at equal tokens? No LLM study found (d17, weak negative).
2. Do pretrained LLMs shrink toward a prior under noisy in-context data, and at what noise level? Vacareanu et al. used noise 0 (d12).
3. What is the agent's own SNR per task type, and is it low enough for soft weighting to win? On easy tasks agreement is near unanimous (d08); correlation limits gains (d07).
4. LLM-Lasso corruption: does the result hold at other rates, models and datasets? One rate, one task, GPT-4o only (d01).
5. Stability selection at equal tokens against majority vote: only SelfCheckGPT-like evidence on biographies (d11).
6. Does a relaxed shortlist-then-commit design beat single-stage selection? BOSS is close but is not that design.
7. What do Zou 2006, Chen and Chen 2008, Hoerl and Kennard 1970 and Schwarz 1978 report in their own text? Not opened.
8. Is scaffold length analogous to model complexity? IFScale and Levy et al. show a cost; no real scaffold has been tested.
9. Is the compression link causal or confounded by model scale (Huang et al.)?

## 11. Sources

Marks: [V] opened this session (text read), [M] snippet or memory only.

1. [V] Wikipedia, Bayesian information criterion. https://en.wikipedia.org/wiki/Bayesian_information_criterion (a01-a03, a22, b05)
2. [V] Wikipedia, Lasso (statistics). https://en.wikipedia.org/wiki/Lasso_(statistics) (a04, a05)
3. [V] Hastie, Tibshirani, Tibshirani (2017/2020), Extended comparisons of best subset selection, forward stepwise selection, and the lasso. https://arxiv.org/abs/1707.08692 (a06-a09, a24, b01-b03, b21)
4. [V] Mazumder, Radchenko, Dedieu (2022), Subset selection with shrinkage. https://arxiv.org/abs/1708.03288 (b04)
5. [V] Zhao and Yu (2006), On model selection consistency of Lasso. https://www.jmlr.org/papers/volume7/zhao06a/zhao06a.pdf (a10, a11)
6. [V] Akyurek et al. (2023), What learning algorithm is in-context learning? https://arxiv.org/abs/2211.15661 (a12-a14, b11, b12, c17)
7. [V] Garg, Tsipras, Liang, Valiant (2022), What can transformers learn in-context? https://arxiv.org/abs/2208.01066 (a15, b13, b22, c16)
8. [V] Bai et al. (2023), Transformers as statisticians. https://arxiv.org/abs/2306.04637 (b14, b24)
9. [V] Andriushchenko, D'Angelo, Varre, Flammarion (2023/2024), Why do we need weight decay in modern deep learning? https://arxiv.org/abs/2310.04415 (a16, a23, b10)
10. [V] Deletang et al. (2024), Language modeling is compression. https://arxiv.org/abs/2309.10668 (a17, a18, a25, c10-c12). Table 1 text extraction was scrambled; do not quote 215.8, 228.2, 224.0.
11. [V] Huang et al. (2024), Compression represents intelligence linearly. https://arxiv.org/abs/2404.09937 (a19, c13)
12. [V] Zhang et al. (2025), LLM-Lasso. https://arxiv.org/abs/2502.10648 (a20, a21, b15, b16, c01-c04, d01)
13. [V] Jeong, Lipton, Ravikumar (2025), LLM-Select. https://arxiv.org/abs/2407.02694 (b17, c05-c09)
14. [V] Meinshausen and Buhlmann (2010), Stability selection. https://arxiv.org/abs/0809.2932 (b07, b25)
15. [V] Hastie, Montanari, Rosset, Tibshirani (2022), Surprises in high-dimensional ridgeless least squares. https://arxiv.org/abs/1903.08560 (b08, b23)
16. [V] Nakkiran, Venkat, Kakade, Ma (2021), Optimal regularization can mitigate double descent. https://arxiv.org/abs/2003.01897 (b09)
17. [V] Elmoznino et al. (2025), In-context learning and Occam's razor. https://arxiv.org/abs/2410.14086 (c14, c15)
18. [V] Li, Fox, Goodman (2024), BoxLM. https://arxiv.org/abs/2402.17879 (c18, c19)
19. [V] AutoStan (2026). https://arxiv.org/abs/2603.27766 (c20, c21)
20. [V] Yu et al. (2025), SR4MDL. https://arxiv.org/abs/2411.03753 (c22)
21. [V] Xu, Ferreira, Tegge (2025), What is in the model? https://arxiv.org/abs/2510.02628 (c23, c24)
22. [V] Foygel and Drton (2010), Extended BIC for Gaussian graphical models. https://arxiv.org/abs/1011.6640 (d02)
23. [V, slides only] Chen and Chen (2008), Extended BIC. https://pdfs.semanticscholar.org/88a2/f5129a01f5a7b1a2bb4e802d046822f6 (d03); journal https://doi.org/10.1093/biomet/asn034 [M] (b06)
24. [V, slides only] Zou (2006), Adaptive lasso. https://pages.stat.wisc.edu/~shao/stat992/pres9.pdf (d04); journal https://doi.org/10.1198/016214506000000735 [M] (b18)
25. [V] Tibshirani (1996), Regression shrinkage and selection via the lasso. https://websites.umich.edu/~jizhu/jizhu/wuke/Tibs-JRSSB96.pdf (d05, d06); journal https://doi.org/10.1111/j.2517-6161.1996.tb02080.x [M] (b19)
26. [M] Hoerl and Kennard (1970), Ridge regression. https://doi.org/10.1080/00401706.1970.10488634 (b20)
27. [V] Yu et al. (2026), Diversity Combining for Multi-Path LLM Reasoning. https://arxiv.org/abs/2609.38829 (d07)
28. [V] Agbeyegbe and Agbeyegbe (2026), Sequential Stopping Rules for LLM Reasoning. https://arxiv.org/abs/2612.04034 (d08)
29. [V] Kang, Zhao, Song (2025), Scalable Best-of-N Selection via Self-Certainty. https://arxiv.org/abs/2502.18581 (d09)
30. [V] Fu et al. (2025), Deep Think with Confidence. https://arxiv.org/abs/2508.15260 (d10)
31. [V] Manakul, Liusie, Gales (2023), SelfCheckGPT. https://arxiv.org/abs/2303.08896 (d11)
32. [V] Vacareanu et al. (2024), From Words to Numbers. https://arxiv.org/abs/2404.07544 (d12)
33. [V] Jaroslawicz et al. (2025), IFScale. https://arxiv.org/abs/2507.11538 (d13)
34. [V] Levy, Jacoby, Goldberg (2024), Same Task, More Tokens. https://arxiv.org/abs/2402.14848 (d14)
35. [V] Chang et al. (2026), BOSS. https://arxiv.org/abs/2610.26383 (d15)
36. [M] Huang et al. (2026), Adaptive Self-Consistency. https://arxiv.org/abs/2609.38931 (d16; numbers from a search listing, treat as unverified)
37. [M] Negative search for a ln(n) branch penalty. https://arxiv.org/search/ (d17)

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 8 established claims: 7 confirmed as written, 1 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **C11.06-K08** (reworded: the sources support less). Hastie et al. show tuned ridge dominates min-norm least squares at all aspect ratios and SNRs in their studied (linear and random-feature) models; Nakkiran et al. prove monotone risk (no double descent) only for isotropic Gaussian linear regression and give counterexamples to sample-wise monotonicity in other settings. Corrected claim: In the studied linear and random-feature models, optimally tuned ridge dominates minimum-norm interpolation at every aspect ratio and SNR, and in isotropic well-specified linear regression optimal L2 regularisation removes double descent (not in general: counterexamples exist); regularisation strength should be tuned, not zero.
- **C11.06-K01** (now single-source: only one opened source, code check).
- **C11.06-K09** (now single-source: only one opened source, code check).
- **C11.06-K11** (now single-source: only one opened source, code check).
- **C11.06-K12** (now single-source: only one opened source, code check).
