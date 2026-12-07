# Model selection links: what we don't know and should test
*Candidates for the schema that are not established. Nothing here goes into SCHEMA.md until its test passes. Source: DEEP.md, claims.jsonl, critique.md in this folder.*

## Test before adding
| ID | What we don't know | If it works, we add | Schema part | Evidence so far | Test (arms at equal tokens; items; metric) | Add if | Priority |
|---|---|---|---|---|---|---|---|
| C11.06-U1 | Does a complexity cost on number of branches beat a fixed cap? | Stop rule: add a branch only if its gain exceeds a cost | G11/G12 | K01; no LLM study (d17); single-source | Fixed cap 4 vs cost rule; ARC and BrainTeaser with checkers; accuracy and tokens | Accuracy up 2+ points, or same accuracy with 15%+ fewer tokens, over 3 seeds | High |
| C11.06-U2 | Does diversifying prompts before adding samples beat more samples of one prompt? | Template-diverse S3 sampling; small pilot picks K | S3, G4 | K22, d07; single-source, small open models | 8 samples one prompt vs 8 over 4 templates; GSM8K-like and ARC; vote accuracy and measured c | c lower by 10%+ and accuracy up 1+ point | High |
| C11.06-U3 | Does keeping only claims that recur across resampled runs cut false claims? | Stability filter at S4/S7 for multi-claim answers | S4, S7 | K07, d11; single-source, biographies only | Single run vs majority vs 60%-of-5 reruns; fact-list items; false-claim rate and recall | False claims down 20%+ with recall loss under 5 points | High |
| C11.06-U4 | Does a held-out gate on revisions beat always-accept on our items? | Make the gate explicit in S5 | G3, S5 | K18, c20, c21; established elsewhere, not on our bench | Always accept vs accept-if-held-out-improves; revision-loop items with mutated-input check | Fewer wrong accepts and accuracy up 1+ point | High |
| C11.06-U5 | Does reserving part of the budget to judge a shortlist beat sampling plus vote? | Shortlist-then-judge stage with blind judge | S6/S7, G5 | K27, d15; single-source, small Llama, +1.9 | 100% sampling vs 60/40 sample/judge; items with weak checkers; accuracy | Up 1.5+ points in at least 2 of 3 benchmarks | Med |
| C11.06-U6 | Does an LLM-proposed prior with a held-out fallback beat flat relevance for evidence ranking? | Prior-plus-safeguard evidence ranker | G, S1 | K16, d01; single-source, one rate, one LLM | Flat vs LLM prior vs prior mixed by held-out check; contexts with corrupted facts; recall at fixed k | Mixed arm never below flat by more than 2 points and above it by 3+ when the prior is good | Med |
| C11.06-U7 | How long can the scaffold be before it hurts? | A length budget in G7 | G7 | K26, d13, d14; general text, not a scaffold | Scaffold at 25, 50, 100, 200% length; same items; accuracy | Find the knee; add a cap if 200% is 2+ points below 100% | Med |
| C11.06-U8 | Is hard top-1 or soft weighting better when agreement is low? | Route aggregation by agreement level | S6/S7 | K02, K03, K29; contested; correlated paths limit gains (d07) | Hard vs majority vs weighted, split by agreement tertile; accuracy per stratum | Weighted beats majority by 2+ points in the low-agreement tertile | Low |
| C11.06-U9 | Does a threshold that rises with number of candidates tried (EBIC idea) cut false accepts? | Breadth-aware acceptance bar | S4/S7 | K21, d02, d03; classical only | Flat bar vs bar scaled by log(candidates); tasks with many candidate rules; false-accept rate | False accepts down 20%+ with accuracy loss under 1 point | Med |
| C11.06-U10 | Does dropping low-confidence traces save tokens without a loss? | Confidence filter in generation | O (generation) | K25, d10; single-source, open model with log-probs | Full parallel vs drop lowest 50%; reasoning items; accuracy and tokens | Tokens down 30%+ and accuracy within 1 point | Med |
| C11.06-U11 | Do correlated decoys fool a sparse evidence selector? | Diversified evidence selection | G | K05, a10; theory for linear models only | Top-k relevance vs diversified; contexts with a decoy mixing two true facts; right-evidence rate | Diversified wins by 5+ points on decoy items and ties elsewhere | Low |
| C11.06-U12 | Does a few-worked-examples memory beat summarised memory at small data? | Memory format rule | memory | K15, c15; small transformers only | Examples vs summary; repeated task families; accuracy | Examples up 2+ points at under 10 prior cases | Low |
| C11.06-U13 | Can code length of a chain (bits per token under a reference model) verify it within one model? | Likelihood verifier | G5 | K12, K14; mostly negative (d09, d14) | Bits per token vs consistency as a verifier; AUROC for correct vs wrong chains | AUROC beats sample-consistency by 3+ points (unlikely) | Low |

## Open questions we cannot test on our bench yet
- Shrinkage toward a prior by pretrained LLMs under noise: needs numeric or noisy in-context tasks with known noise variance, which our bench lacks.
- Estimating pairwise correctness correlation c needs labelled items with many samples per item; build a labelled pool first.
- Log-probability access is needed for U10 and U13; check whether our model endpoint exposes it.
- LLM-Lasso at other corruption rates and datasets needs a tabular feature-selection setup; out of scope unless we add one.
- Whether scaffold length acts like model complexity needs scaffolds of controlled content, not padding.
- The original texts of Zou 2006, Chen and Chen 2008, Schwarz 1978 and Hoerl and Kennard 1970 were not opened; open them before citing exact values.

## Order to run
1. U4 (held-out gate versus always-accept): cheapest, uses existing S5 loops, and decides whether to harden G3.
2. U2 (prompt diversity before samples): cheap, a clear measurable mechanism (c), and a direct effect on S3 sampling.
3. U1 (branch cost versus fixed cap): the main open gap in this subfield, with potential token savings across all modes.
