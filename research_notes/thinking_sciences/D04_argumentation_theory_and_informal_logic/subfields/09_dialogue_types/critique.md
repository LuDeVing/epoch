# Critique: D04.09 Dialogue types (cross-check)

## Corrections and confirmations (sources re-opened this session)
1. Du et al. 2023 Table 1 (PDF text): single 67.0, reflection 72.1, debate 81.8 arithmetic; GSM8K 77.0 / 75.0 / 85.0; chess 91.4 / 102.1 / 122.9. Confirmed. MMLU 71.1 appears in the PDF; biographies debate 73.8 confirmed.
2. Khan et al. 2024 abstract: 76% (LLM) and 88% (human) with debate vs 48% and 60% naive. Confirmed.
3. Salvi et al. 2024 abstract: 81.7% higher odds, p<0.01, N=820; non-personalised effect not significant, p=0.31. Confirmed. Note: it is an odds figure, not a percentage-point gain.
4. Hackenburg et al. 2025 abstract: N=76,977, 19 LLMs, 707 issues, 466,769 claims, up to 51% (post-training) and 27% (prompting). Confirmed. Hackenburg 2024 (24 models, N=25,982, log scaling) confirmed.
5. Sharma et al. 2024 PDF: "Are you sure" accuracy drop up to 27% (Claude 1.3), answer changed 32% (GPT-4) to 86% (Claude 1.3), mistake admitted 42% to 98%. Confirmed. The separate "user suggests a wrong answer: up to 27% (LLaMA 2)" is a different figure; do not merge the two.
6. Smit et al. 2024, Zhang/Stop Overvaluing MAD 2025 (5 methods, 9 benchmarks, 4 models), Wynn et al. 2025, Kenton et al. 2024, Liang et al. 2023, Lewis et al. 2017, Bianchi et al. 2024: abstracts re-read; the qualitative claims match. Exact table numbers in b10, b12, b34 and c05 (win rate under 20% vs CoT) not re-derived.
7. PROBLEM: the PERSUASIO paper (evidence a18-a20, b21) is cited with arXiv id 2608.29738. The arXiv API returns no entry for that id and a title search for PERSUASIO found nothing. The numbers (192 debates, 22 interlocutors, 9,702 judgements) come from a local text file, not a verifiable page. Treat K14 as single-source and unverified until the id is resolved. Do not cite its numbers in the schema.
8. Evidence a11 (Walton and Krabbe 1995) was not opened; the typology is confirmed through Aberdein and Prakken instead.
9. b34 / c03 diversity columns were read from garbled table text (flagged by the authors of the evidence line). The 49.7 vs 19.3 figures are not independently confirmed.

## Contradictions between sources
- Du 2023 (debate beats self-consistency-like baselines) versus Smit 2024, Stop Overvaluing MAD 2025 and Wang 2024 (debate does not). Likely causes: weak baselines in the first paper, no hyperparameter tuning later, a worked demonstration in the single-agent prompt. K04 is established because four later studies agree, but the original paper was one model family (ChatGPT) and early.
- Liang 2023 (debate fixes Degeneration-of-Thought) versus Wynn 2025 (debate causes correct-to-incorrect flips). Different tasks (counter-intuitive reasoning vs MCQ) and different groups (homogeneous vs mixed capability). Marked contested.
- Khan 2024 (debate helps) versus Kenton 2024 (helps only when the judge lacks information that debaters hold). Not truly contradictory: a boundary condition.
- Interaction: Khan found static and interactive debate gave the same accuracy; Du found rounds help up to 4. Different settings.

## Weak spots
- Almost all LLM debate work uses 2023-2024 models; no evidence line covers 2025-2026 reasoning models with debate at equal tokens.
- Nothing in the evidence tests Walton and Krabbe types directly on an LLM (c19, c20 are null searches, three to five queries only).
- Only one human RCT of LLM persuasion in a dialogue (Salvi); Hackenburg is static or single-topic persuasion, not argumentative dialogue types.
- Negotiation evidence is about competitive play, not about improving a single agent's thinking.
- The conflict with G9 (no debate) is supported for homogeneous debate at equal compute, but heterogeneous-model debate (heterogeneity as "universal antidote", 2502.08788 abstract) is not ruled out. Our agent is a single model, so that route is closed unless we simulate it.
- No Walton critical-question study beyond one prompting paper (CQoT); its gains were measured on MT-Bench, a weak judge.

## Only seen in snippets or secondary summaries
- a11 (Walton and Krabbe 1995), b28 (slides), b30, c19/c20 (null searches), c14 (Persuasion for Good) partly, c16 and c17 (2026 preprints, abstract-level numbers).

## GAPS
1. Does single-model debate (or any multi-view step) beat self-consistency at strictly equal tokens on 2025-2026 reasoning models? (decides G9 with current models)
2. What is the verified source (arXiv id, venue) of the PERSUASIO study, and does the subjective vs logical persuasiveness gap replicate with another judge setup?
3. Does an explicit dialogue-type tag (inquiry vs persuasion vs deliberation) at each step change error rates of an LLM, and does a type-mismatch (eristic tactics in inquiry) cause measurable failures?
4. Does a single-agent adversarial-challenge step ("devil's advocate", critical questions per Walton scheme) match debate gains at one third of the cost?
5. How large is the correct-to-incorrect flip rate when an LLM is challenged by itself (self-challenge) versus by another instance, and does a commitment-store rule (no retraction without new evidence) cut it?
6. Do inquiry-dialogue protocols (Bezou-Vrakatseli et al. 2024 position) have any empirical test with LLMs, and what outcome measure would apply?
7. Does Walton-style critical-question prompting (CQoT) replicate on harder benchmarks with an unbiased scorer?
8. Do persuasion-boosting prompts degrade factual accuracy in single-agent answers to users (Hackenburg accuracy trade-off) and can a schema guardrail stop it?
9. Is the pattern "debate helps only under information asymmetry" reproducible in agent settings with tools (retrieval), which would give a role for debate in our schema?

## Gap search results

Evidence in evidence_d.jsonl (d01-d20). Note: arXiv API, Semantic Scholar and OpenAlex all returned HTTP 429 during this run; searching was done with WebSearch (6 calls) and WebFetch on arXiv pages.

1. Gap 1 (debate vs self-consistency at equal tokens, 2025-2026 models): MOSTLY CLOSED. d03 (23 open models incl. reasoning models, 5,500 runs): debate ties SC-9 on GSM8K, MMLU, GPQA, loses on CSQA (-2.3pp), costs 3.4x tokens. d04: SC matches or beats debate in 93% of 980 settings. d07: single-agent self-correction beats debate at 2-3x less cost. d08: matched thinking tokens, multi-agent -0.007 (96 contrasts). One small positive: d05 (+1.3 points at equal time budget, 8B models). Still open: closed frontier reasoning models (GPT-5-class, Claude) not tested with debate at matched tokens; K20 added.
2. Gap 2 (PERSUASIO source): CLOSED for existence. arXiv 2608.29738, Robinson, Williams, Atkinson, Cohn, submitted 30 Aug 2026, preprint (d01, d02). The earlier "not found" was due to API limits. Numbers (192 debates, 22 interlocutors, 9,702 judgements) confirmed. Replication with another judge setup: OPEN; only internal subgroup consistency (11 rater subgroups). Paper's own text says six of top ten logical ranks are human, its table shows five.
3. Gap 3 (dialogue-type tag changes error rates): OPEN. Nearest is d18 (readers recognise intended type 30.6%). No error-rate study.
4. Gap 4 (single-agent devil's advocate at a third of the cost): PARTLY. d07 shows isolated self-correction matches debate at 2.1-3.4x less tokens, but it is not a Walton critical-question step. RedDebate (not opened, d20) says self-critique trails debate on safety. No direct test of a critical-question devil's advocate.
5. Gap 5 (self- vs peer-challenge flip rate; commitment store): MOSTLY CLOSED for rates. d10: 48.7% mean correct-to-incorrect flip for self-generated wrong arguments, 48.6% cross-model, 55.7% when labelled as own; d11: 37% change under self-reflection alone, strict conformity net slightly beneficial; d12: follow-up framing 56.1% vs side-by-side 43.6%. Commitment-store rule: OPEN, no test found (d10 tests no mitigation; d13 gives a measure). K05 downgraded to contested.
6. Gap 6 (inquiry-protocol LLM test): OPEN. d19: only a formal game with a formative clinician study, no LLM. Suggested outcome measure: conclusion accuracy plus count of retractions without new evidence.
7. Gap 7 (CQoT replication): OPEN. d14 re-read: 5 models, 20 questions per task per model, GPT-4o judge, scores already 8-9.8 of 10; ablation shows part of the gain from plan-and-check structure. No replication found; only critical-question generation benchmarks (d15, not opened).
8. Gap 8 (persuasion prompts degrade accuracy; guardrail): PARTLY. d16: trade-off confirmed at abstract level (secondary figures 77/100 mean accuracy, r=0.77 density vs persuasion). d17: newer chatbot 95.7% of claims accurate, intent disclosure halves persuasion (12.6 to 6.3, N=1,500). No tested guardrail for single-agent answers.
9. Gap 9 (debate under information asymmetry with tools): OPEN. d08/d09: theory says communication adds nothing under shared evidence; tool-use study negative (-0.042); asymmetric-evidence routes are stated as untested. K24 added.

Corrections to earlier notes: K05 should not be read as "peer pressure only hurts" (d11); PERSUASIO K14 id is verified but the study stays exploratory and single-source. Not opened this session: d15, d20 (snippets), the debate-or-vote numbers (secondary).
