# Link to variational methods: what we don't know and should test
*Candidates for the schema that are not established. Nothing here goes into SCHEMA.md until its test passes. Source: DEEP.md, claims.jsonl, critique.md in this folder.*
## Test before adding
| ID | What we don't know | If it works, we add | Schema part | Evidence so far | Test (arms at equal tokens; items; metric) | Add if | Priority |
|---|---|---|---|---|---|---|---|
| B03.08-U1 | Does weighting sampled rationales by agreement or self-score beat a plain vote? | Weighted selection in code | G5, S7 | K18 d01 single-source: likelihood weights give 74.1 vs vote 74.4 | A: N-sample vote. B: same samples, weighted. Reasoning, GSM8K, brainteaser. Accuracy | B beats A by 2+ points on 2 model families, CI excludes 0 | High |
| B03.08-U2 | Does particle-filter resampling of partial steps with code checks beat vote? | Step-level resample-and-prune | S3, S4, S7 | K19 d02 single-source; needs trained PRM, counts generations not tokens | A: N full samples + vote. B: resample at fixed token intervals by code-verifiable checks. ARC and math with verifier. Accuracy | B +2 points on 2 model families on items with checkable steps | High |
| B03.08-U3 | Does expected-information-gain probe selection beat self-evaluation on our items? | Code-computed EIG probe choice | S3, S6, G5 | K24 d17-d19 established elsewhere (20 Questions, 3 groups); untested on ARC and brainteaser | A: model picks probe. B: 5 to 8 enumerated hypotheses, code scores entropy drop. Probing items. Questions to solve, accuracy | B +5 points or 20% fewer probes on 2 families | High |
| B03.08-U4 | Does an early-answering dependence test per task type save tokens? | S0 gate step: skip long CoT where answers ignore it | S0, G11 | K23 d14 (under 10% change on ARC, over 60% on AQuA); older models only | A: always CoT. B: early-answering test on 20 calibration items per type; if under 10% change use short answers and more samples. Accuracy at equal tokens | B equal or better accuracy at 20%+ fewer tokens | High |
| B03.08-U5 | Does extra sampling on hard items beat uniform sampling? | Difficulty-triggered resampling | G12 | K13 c23, c24 (training objectives only) | A: uniform N. B: cheap first pass, extra samples where agreement low or checks fail. Mixed-difficulty set. Accuracy | B +1.5 points, no loss on easy items | Med |
| B03.08-U6 | Does iterative refinement of a latent plan beat the same tokens spent on more samples? | Per-instance refine loop | O3, O6, S6 | K15, K25 b21, c14, d06 single-source; VAE and trained-model only | A: k samples. B: plan refined 2 to 3 rounds against failing output. Hard ARC and math. Solve rate | B +3 points on hard items, no loss on easy | Med |
| B03.08-U7 | Does goal-as-preferred-outcome phrasing beat goal-as-reward phrasing? | Prompt form for S1 | S1, O8 | K07 a13, a24 formal only; no LLM test | A: reward phrasing. B: target-observation phrasing then hypothesis prediction. Brainteaser. Accuracy | B +3 points on 2 families | Low |
| B03.08-U8 | Does deeper lookahead beat one-step selection at equal tokens? | Branch depth setting | S6 | K10 b15, b16 formal; tree cost grows | A: one-step best-first. B: depth 2 to 3. Planning-like items. Accuracy | B +3 points at equal tokens | Low |
| B03.08-U9 | Does stratified sampling (different restatements) raise coverage at large k over plain temperature sampling? | Diversity-spreading sampler | S3, G4 | K25, K21 d09, d11 RL and DPO only | A: temperature samples. B: restatement/operator-stratified samples. pass@k up to 64, distinct answers | B pass@64 +3 points | Med |
| B03.08-U10 | Does code-verifier selection from many samples beat a bigger vote when coverage keeps rising? | Spend extra budget on a verifier, not a larger vote | G5, G12 | K20 d03 established on one dataset (coverage 82.9 to 98.44 vs vote 40.50 to 41.41) | A: vote at K. B: code-verifier selection at K on items with checkers. Accuracy | B +5 points where a verifier exists | Med |
| B03.08-U11 | Is the stated latent step (plan, hypothesis) actually used by the answer in our scaffold? | Remove or force latent steps accordingly | G10, S2 | K04, K05 b04-b06, contested cause; VAE and text-VAE evidence only | Ablate or corrupt the plan in S2/S3 at equal tokens; measure answer change and accuracy | Drop the step if answer changes under 10% and accuracy within 1 point | Med |
| B03.08-U12 | Do any wins transfer across base model families? | Nothing; sets evidence standard for all rows | G7 | K22 d12, d13 contested | Re-run each winning arm on a second model family and a leakage-free set | Gain holds on both families | High (rule for all rows) |

## Open questions we cannot test on our bench yet
- Independent replication of TRICE, LaTRO and variational reasoning on AIME, GPQA and non-Qwen bases: needs training runs, which a scaffold bench does not do.
- Diversity collapse after variational self-training: needs trained checkpoints and pass@k at large k.
- IWAE-style K-trace bound token cost in LLMs: needs a trainable model.
- Markov-blanket claims of the free energy principle for artificial agents: no known operational test.
- Information gain with open-ended hypothesis sets: needs a cheap way to enumerate or sample hypotheses.
- Whether frontier reasoning models' hidden reasoning is a faithful latent: needs access to raw reasoning traces.

## Order to run
1. U1 (weighted vs plain vote): cheapest, reuses existing samples, closes the nearest open gap.
2. U3 (information-gain probe selection): strongest established effect elsewhere (54.4 vs 40.9 at matched tokens) and code-only to implement.
3. U4 (early-answering gate): cheap calibration that can save tokens on every item. U12 applies to all three.
