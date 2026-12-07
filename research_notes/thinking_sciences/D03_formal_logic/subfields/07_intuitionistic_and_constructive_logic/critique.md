# Critique D03.07 Intuitionistic and constructive logic (cross-check)

## Corrections made (sources re-opened this session)
- TrialMaster (arXiv 2404.07382, PDF text): 88.7% OOD, 59.3% correct-only, 31,101 calls, 72% more, 109,887 train, 75.6% no-loss variant. All CONFIRMED.
- Typed CoT (arXiv 2510.01069, PDF text): 19.6 [14.7,25.7], 69.8 [63.1,75.8], 54.3, +50.3, +34.7, 87.2% (511/586), ablation 35.7 (-34.1), n=199. All CONFIRMED.
- MathConstruct (arXiv 2502.10197): 121 problems, o3-mini 60.54/41.32, o1 44.90/24.79 cost 415.33, two parser-feedback rounds. CONFIRMED. Text also says o3-mini reached 66.94% with feedback alone (a +6.4 on average accuracy; the +15 in c06/c23 is a different measure, likely on a failure subset; treat +15 as unverified).
- DeepSeek-Prover-V2 (arXiv 2504.21801 abstract, current version): 88.9% miniF2F-test confirmed, but PutnamBench is 49 of 658, not 47 as in a19. CORRECTION: use 49/658 (about 7.4%). 6 of 15 AIME confirmed.
- Kusumoto et al. 2018: the intuitionistic propositional logic RL prover is arXiv 1811.00796 (verified abstract). Any pointer to 1805.07563 is the wrong paper (rlCoP, Kaliszyk et al., classical connection prover).
- Not re-opened this run: Kusumoto exam-library percentages, Sekiyama counts, CoqPilot, Bayazit, LeanDojo, Baldur numbers (taken from earlier agents who opened them).

## Contradictions and weak spots
- PutnamBench count differs between a19 (47) and the paper abstract (49); b21 reports 640 problems for Lean while a19 says 658 (benchmark grew between versions).
- Typed CoT baseline (GPT-5 answer-only 19.6% on GSM8K) is implausibly low for a frontier model; likely a format or k=3 voting artefact. The 50-point gain is probably inflated. Single preprint, aligned subset n=199, no replication.
- TrialMaster is a 7B Llama-2 on a toy propositional fragment; in-distribution 100% means the domain is solved, so the OOD split carries all the signal. Generalisation to natural-language reasoning is unshown.
- Almost no study tests intuitionistic (as opposed to classical) reasoning by LLMs. Most "constructive" evidence is about proof assistants (Lean/Coq/Isabelle), which are not what Brouwer or Dummett meant. Lean/Mathlib is classical by default.
- Philosophical sources (SEP) are reviews, not experiments. Dummett and Brouwer are a background idea only (construction as witness).
- c15 (Aria), c16-c22 were only seen in search snippets or as background; opened:false. c10 and c08/c09 are 2026 preprints read once.
- No d-batch evidence existed; no evidence of human experiments on constructive reasoning.

## GAPS
1. Can LLMs tell classically valid from intuitionistically valid formulas (LEM, DNE, Peirce, Kripke countermodels)? No benchmark found; build one and test at equal tokens.
2. Does gating answers by a step-level checker replicate Typed CoT's gain against a strong answer-only and self-consistency baseline on GSM8K and harder sets?
3. Does keeping failed attempts in the trace (TrialMaster) help for general reasoning agents, not just Lean propositional logic, and at what trace length?
4. Which fraction of an agent's reasoning steps can be turned into checkable witnesses (construction as evidence) across task types?
5. Does requiring an explicit witness for existence claims reduce hallucinated answers in LLMs (existence property as guardrail)?
6. How do MathConstruct-style verifier-in-the-loop gains scale with newer models (2026) and what is cost per solved problem?
7. Does a three-valued verdict (true, false, unknown) with abstention improve calibration (bilateral reasoning, c10) in our agent?
8. Is the +15 point parser-feedback figure in MathConstruct measured on all problems or a subset? Re-read the paper's feedback section.
9. Are there human studies on how mathematicians or students read proofs constructively (witness-seeking) that predict error rates?
10. What are the post-2025 results on Rocq/Coq LLM provers (Rango successors, Aria) and do they hold under project-level distribution shift?

## Gap search results (evidence_d.jsonl, d01-d18)
Search APIs (Semantic Scholar, OpenAlex, arXiv export) were rate-limited; 6 WebSearch calls plus direct PDF reads were used.

1. LLM classical vs intuitionistic validity: STAYED OPEN. Two searches found no LLM benchmark. Only a CNN modal-countermodel system with a 99.99% synthetic score (d15, d16). Building the benchmark is original work.
2. Gated voting vs strong baseline: STAYED OPEN, sharpened. Typed CoT reports only answer-only k=3 as baseline; its own ablation shows 35.7 with ungated voting. No CoT+SC row (d06). Reference points: self-consistency +17.9 GSM8K (d04); PRM beats majority vote by 8.6 on MATH (d05). Expect gains well under 50 points.
3. Failed attempts in traces for general agents: PARTLY CLOSED. Stream of Search (d07, d08) confirms the direction in a second domain (51.27 vs 25.73) but for trained small models. No trace-length second source; no prompt-only evidence.
4. Fraction of steps turned into witnesses: OPEN. Only the earlier 43% (Typed CoT, K12) and EG-VAR formalizer error 1.7-3.3% on tables (d14).
5. Witness requirement reduces hallucination: PARTLY CLOSED for structured data (d14: 120/120 vs 114/120; counterfactual 100% vs 80-90%). Open for free text.
6. MathConstruct scaling to 2026 models: STAYED OPEN. No new scores found. Derived cost per point: o3-mini about 1.14 USD, o1 about 9.25 USD (d03).
7. Three-valued verdict calibration: STAYED OPEN. Only c10 and a qualitative survey (d17); self-consistency agreement works as a confidence signal (d04).
8. The +15 parser-feedback figure: CLOSED. The paper gives no measure; headline 60.54 already includes feedback; 15 equals the o3-mini over o1 margin. Oracle verifier feedback gives +6.4 (66.94 vs 60.54). K16 corrected (d01, d02).
9. Human proof-reading studies: PARTLY CLOSED. Inglis and Alcock 2012 and Panse 2018 found (d12, d13) but only abstract-level; no link to error rates; no witness-seeking study; full texts blocked (403).
10. Post-2025 Rocq provers: CLOSED. Adapt, AutoRocq, RAIN (d09-d11, d18). Gains are real but baselines are not like-for-like; per-trial success halves above 30 steps; a held-out recent project (Parcas) did not collapse RAIN.
