# Critique: B03.07 Precision weighting and attention (cross-check)

Evidence read: evidence_a (27 lines), evidence_b (26), evidence_c (25). No evidence_d.jsonl existed. Claims: 21 (claims.jsonl, K01-K21).

## Numbers re-opened this session (PDF text or PubMed abstract)
Confirmed:
1. Wang et al. 2023 (arXiv 2203.11171): GSM8K greedy 56.5, self-consistency 74.4 (+17.9), MultiArith 94.7 to 99.3. Weighted sum unnormalised 59.9, normalised 74.1. Matches b12, b22, c05.
2. Lightman et al. 2023 (2305.20050): best-of-1860, 78.2 (PRM), 72.4 (ORM), 69.6 (majority). Matches b20.
3. Fu et al. 2025 DeepConf (2508.15260): 99.9% vs 97.0% (cons@512) vs 91.8% (pass@1), GPT-OSS-120B, AIME 2025; up to 84.7% fewer tokens. Matches c19.
4. Kendall et al. 2018 (1705.07115): 59.4 single task, 62.8 equal weights, 63.4 weighted. Matches c20.
5. Taubenfeld et al. 2025 CISC (2502.06233): 41% (budget 5) and 46% (budget 10, 18.6 samples), WQD 62.3% for P(True). Matches b13, c03, c04.
6. Liu et al. 2024 Lost in the Middle (2307.03172): closed-book 56.1% for GPT-3.5-Turbo; worst middle position falls below it. Matches c17.
7. Shi et al. 2023 (2302.00093): no more than 18% of solved problems stay solved across all irrelevant-sentence types. Matches c16.
8. Haarsma et al. 2021 (PubMed 32576965, abstract): n=59, n=74 (20+30+24), combined n=133, signed-PE null in midbrain and striatum. Matches b07, b09. An erratum exists (Mol Psychiatry 2021;26:5334); I did not read what it corrected.

Corrections and flags:
9. Kuhn et al. 2023 (2302.09664): the abstract-level text says 92.7% and 95.5% (TriviaQA, CoQA) for the entailment check, but the appendix says 92.7% and 95.3%. b19 uses 95.5. Keep, but note the paper disagrees with itself.
10. Powers et al. 2017 (a15): the line gives F(1,53)=6.50 with p=0.045. F(1,53)=6.50 corresponds to p of about 0.014. Either the F or the p is mis-copied (or a corrected p). Not re-opened; treat that one statistic as unverified. Group sizes (15+14+15+15=59) fit the df of 55.
11. Wang et al. wording: b12 compares "weighted by model probability" to plain vote. Correct only for the normalised variant; the unnormalised variant is far worse (59.9). K08 states both.

## Contradictions between sources
- Self-consistency (Wang 2023) found probability weighting no better than plain vote; CISC (2025) found confidence weighting helps. Resolved by normalisation and by the confidence source: P(True) with within-question normalisation, not raw sequence probability. Not a true contradiction, but readers can misread it.
- Verbal confidence: Xiong 2024 says weak and overconfident; Tian 2023 says better than token probabilities for RLHF models; CISC says verbal 0-100 gives a smaller gain (30%) than P(True) (46%). Depends on model, task and metric (ECE vs failure prediction).
- Attention-as-precision: the theory predicts attended-expected errors are amplified; Walsh 2020 says empirical results are mixed. Kok 2012 (seen only in a conference abstract) reports the interaction.
- Dopamine: the Haarsma study supports dopamine modulating precision weighting of UNSIGNED errors in cortex but failed to replicate it for SIGNED errors in midbrain and striatum, which is the place dopamine theory predicts it.

## Weak spots
- Almost the whole neuroscience core (Friston 2012, 2014; Feldman and Friston 2010; Parr and Friston 2017; Adams 2013) is simulation. Only Haarsma, Powers, Cassidy are human data, with small samples (N=15 per group in Powers).
- No large preregistered replication of "dopamine = precision" was found. The only replication-like item is Haarsma's partial failure.
- The LLM side tests confidence weighting, which is a code-side analogue of precision weighting. No study tests the active-inference definition (precision as a gain on prediction errors in a hierarchy) in an LLM.
- Most LLM gains are in samples-to-equal-accuracy, not at equal total tokens including the cost of obtaining confidence. Only some papers count that cost.
- Many LLM numbers are from older models (PaLM-540B, 7B/8B open models). Frontier-model transfer is unknown.
- c21 (predictive coding networks review) and c22 (conceptual AGI framework) contribute nothing measured; c22 should not be cited as evidence.
- Several 2026 items (Lin, Zhang, Dutta, Suri, Matsnev) are preprints; I did not re-open them.

## Seen only in snippets or not opened
b23 (Kok 2012, conference abstract only), b24 (Walsh 2020 primary text blocked; review a21-a23 is the opened version), b25 (Fiorillo 2003), b26 (duplicate of a15), c23, c24, c25 (Moran 2011). These have no numbers and are not used as the sole basis for any claim.

## GAPS
1. At equal total tokens (including the confidence call), does CISC-style normalised confidence weighting still beat plain majority vote for current frontier models and for our agent's own answer types?
2. Which confidence source (P(True), verbal, sampling consistency, step checker) has the best within-question discrimination on our agent's tasks, and is it stable across prompt formats?
3. Does trajectory-level confidence over long agent runs (10 to 50 steps) track success, given that step-level calibration does not carry over?
4. Can a prompted (not trained) step-level verifier match the process reward model advantage (78.2 vs 69.6 majority) at small token cost?
5. Is there a human or animal study that cleanly separates dopamine-as-precision from reward-prediction-error accounts (a preregistered test with N above 100)? What did the Haarsma erratum change?
6. Does an explicit relevance filter before reasoning (an attention-gating step) recover the loss from irrelevant context (GSM-IC) and from middle-position evidence, at equal tokens?
7. Does weighting by source reliability (a precision-ratio update of belief, HGF style) beat a fixed update rule when the agent integrates tool outputs of varying noise?
8. Does confidence-weighted multi-agent debate (ReConcile, DebUnc) keep its gain over unweighted debate with frontier models, and when does it hurt?
9. Do any studies show over-weighting of own confidence (the strong-prior failure) in LLM agents, and what prompt controls reduce it?
10. Which of the Powers 2017 statistics is correct (F(1,53)=6.50 vs p=0.045), and has the strong-prior hallucination result replicated in larger samples?

## Gap search results (evidence_d.jsonl, d01 to d21; claims K22 to K31 added)
Status key: closed = answered with measured numbers; partly = some evidence, key part untested; open = no usable evidence found.

1. Equal total tokens, frontier models (CISC-style weighting): OPEN. Only 8B-class results found: self-calibration saves 39.8% to 94.2% of samples (d20) and self-certainty with Borda voting beats plain voting (d21), both need logits or training. No frontier-model, token-matched test found. K31.
2. Best confidence source on our tasks: PARTLY. Reasoning models give better verbalised confidence than non-reasoning ones in 33 of 36 settings (d19); logit-based confidence is free but needs logits; no head-to-head on agent answer types. K11, K31.
3. Trajectory-level confidence in long runs: PARTLY. Trajectory features beat last-step (HTC AUROC 0.64 to 0.82, d09), but within a task AUROC drops to 0.60 vs 0.74 pooled (d10), and untrained step confidence is near chance (0.46 to 0.58, d11). Use it for routing, not for choosing attempts. K27.
4. Prompted step verifier vs PRM: PARTLY. Prompted critics beat open PRMs on ProcessBench, but only strong reasoning models (o1-mini 87.9, QwQ 71.5, GPT-4o 61.9 average F1, d07); small ones poor, and cost per critique is high. Best-of-N gain of a prompted verifier at small token cost was not measured. K28.
5. Dopamine-as-precision test, N above 100, and the Haarsma erratum: OPEN. Marshall N=128 pharmacology points to dopamine acting on response use of uncertainty (d13); a preregistered L-DOPA study N=75 was mostly null (d14). The erratum exists (online 2020-10-14) but its changes could not be read (d12). K29.
6. Relevance filter before reasoning: PARTLY. S2A recovers about 10 to 12 GSM-IC points and 62.8 to 80.3 factual QA (d06); equal-token comparison and frontier models untested. Middle-position loss was not re-tested. K26.
7. Source-reliability weighting (HGF-style precision update) vs fixed rule: OPEN for the precision-ratio update itself. Related: models do not use prompt-supplied credibility without fine-tuning (d05), and a prior-confidence threshold rule helps with clashing evidence (d04). K22, K23.
8. Confidence-weighted debate with frontier models: PARTLY. With real signals the gain is 1 to 2 points on 7-8B models and within error; only an oracle gives big gains (d01); weighted vote adds 1 to 3 points in ReConcile (d02); at equal responses plain voting beat debate (d03). No frontier-model test. K24, K25.
9. Over-weighting own confidence in LLM agents: PARTLY. Direct evidence is for revision over-trust (self-correction lowers GPT-4 GSM8K 95.5 to 89.0, d03). ClashEval shows the opposite failure (weak prior, context bias 0.157 to 0.313; prior bias only 0.021 to 0.037, d04). Prompt controls: gate revisions on an external signal (K25), prior-confidence threshold (K23).
10. Powers statistics and replication: CLOSED. The p=0.045 is a cerebellar T(57)=2.05 test; the headline behavioural result is F(1,55)=19.59, p=5.82e-5 (d15). No F(1,53)=6.50 found; a15 likely merged two tests. Replicated at larger N (Kafadar N=458, d16; Benrimoh N=88, d17; Leptourgos, d18). K30.

New caveats: Haarsma numbers should be treated as provisional until the correction is read. Several 2026 agent-confidence papers (d09 to d11) are preprints; d08 and d13 to d14, d16, d18 were read as abstracts only.
