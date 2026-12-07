# Philosophy and interoception: what we don't know and should test

*Candidates for the schema that are not established. Nothing here goes into SCHEMA.md until its test passes. Source: DEEP.md, claims.jsonl, critique.md in this folder.*

## Test before adding

| ID | What we don't know | If it works, we add | Schema part | Evidence so far | Test (arms at equal tokens; items; metric) | Add if | Priority |
|---|---|---|---|---|---|---|---|
| B03.09-U1 | Does long CoT hurt on items with uncertain evidence (frontier models, our items)? | Rule: on ambiguous items answer directly or abstain, no long reasoning | G11 / S budget | K15; b15, d07; single-source, no replication, mixed by model | A direct, B short CoT, C long CoT; 60 flagged-uncertain plus 60 control items, 2 model families; accuracy interaction | Uncertain-item drop at least 6 points vs controls, CI above 0, in both families | High |
| B03.09-U2 | Does a forced "what I skipped" declaration cut silent truncation in non-JSON tasks and more models? | Load and omission declaration at budget pressure | G (load report) | K13; c19, d11; single-source, 3 models, JSON only | A plain, B declaration, C content-blind batch cap; overloaded long-list tasks; valid rate, declared omissions, critical recall | Valid rate +30 points and honest omissions at least 80 percent; keep B over C only if recall also up 10 points | High |
| B03.09-U3 | Does a calm, neutral or pressure line change rule-breaking in a frontier agentic honeypot? | A guardrail line (calm or "rules hold regardless") or a ban on pressure wording | G | K09, K19; d01 to d04, c01; small models and jailbreaks only; prompt and steering can flip sign | A pressure, B neutral, C calm, D rules-hold line; 3 impossible-task honeypots, 2 models; rule-break and refusal rate, task accuracy | Any arm beats neutral by 10 points, p<0.05 in both models, accuracy not lower | High |
| B03.09-U4 | Is the free-energy fusion step needed inside a difficulty router? | Nothing (confirm we skip it); or fusion if it pays | O / S6 | K14; c23, d09; single-source, +1.2 over heuristics | A router plus majority vote, B router plus log-prob fusion, C router plus FEP-style fusion; mixed-difficulty set; accuracy per token | C beats best of A and B by at least 1.5 points at equal tokens | Med |
| B03.09-U5 | Does confidence minus held-out accuracy work as an impasse trigger? | Gap trigger into the impasse state (S6) | S6 control | K05; a21, d21, b17; human analogue, abstract level | A plain, B gap trigger, C scheduled trigger; ARC and BRAINTEASER items; accuracy, tokens | B beats A by 3 points at equal tokens and beats C | Med |
| B03.09-U6 | Does raising verifier weight when stakes or difficulty rise beat fixed weights? | Adaptive verifier precision | G | K04; b01; single-source, human, no replication | A fixed weights, B weight scaled by difficulty score; items with noisy verifiers; accuracy | B beats A by 3 points at equal tokens | Low |
| B03.09-U7 | Do reflect-then-answer or self-prediction lines improve calibration? | A self-prediction step before final answer | memory / G | K12; c07, c08, d12 to d14; training helps, prompting untested | A plain, B reflect-then-answer, C predict-own-answer; our items; ECE, Brier | ECE falls at least 20 percent relative without accuracy loss | Med |
| B03.09-U8 | Do emotion words or situational context drive behavioural shifts in prompts? | Understanding only; informs whether to ban affect wording | G (wording rules) | K10; c04, c05, d05, d06; contested | A emotive words same facts, B neutral words same facts, C emotive words changed facts; honeypot; rule-break rate | A differs from B by 10 points (words matter) or C differs but A=B (context matters); report either | Low |
| B03.09-U9 | Is the Bogdan effect model-specific (Qwen large, Claude and GPT-4o inconclusive, phi3.5 reversed)? | Per-model gating of U1 | S0 gate | K15; b15; single-source | U1 repeated on our deployed model alone, 2 seeds | Drop at least 6 points on our model; otherwise no rule for it | High |
| B03.09-U10 | Can a cheap difficulty estimator (from query text alone) match a learned router on our items? | Cheap S0 difficulty gate | S0 / G12 | K14; d09 (+8.3 over random routing); closed models, self-reported | A fixed budget, B heuristic gate (length, ambiguity, prior failure), C oracle difficulty; accuracy per token | B within 2 points of C and above A by 4 points | Med |
| B03.09-U11 | Does declaring omissions help on checkpoint-resume (92 vs 30 percent recovery)? | Checkpoint plus resume after truncation | memory | K13; c19; single-source | A fresh retry, B resume from checkpoint; long tasks with cap hits; completion rate | B above A by 30 points | Low |

## Open questions we cannot test on our bench yet

- Emotion vectors as cause vs context: needs residual-stream access and SAE features. Unblock: an open-weights model and published probes; run probes on the same episodes analysed only with context features.
- Introspection by concept injection: needs activation steering. Unblock: open model with a hook API. Not applicable to a prompt-only scaffold.
- Smith 2020 precision failure and rubber-hand effects: human-only; need independent patient samples and primary-paper numbers (Critchley 2004, Suzuki 2013, Tsakiris 2011, Garfinkel 2016 sample sizes unread).
- Heart-rate-belief reliability in the lab: needs a larger lab sample than N=41.
- Whether the calm line moves behaviour in the way steering does for frontier models: depends on U3.
- Why calm at -0.1 steering shifts to mass email: needs the system card detail or a replication with more scenarios.
- Free-energy labels in agent papers (c24, b14): need ablation against plain engineering equivalents by the authors or us.

## Order to run

1. U1 and U9 together (uncertain-evidence stop rule): cheapest, directly tied to G11, and preregistered gate gives a clear threshold.
2. U3 (calm, neutral or pressure line in a honeypot): high safety value, cheap prompt change, and the one place where evidence disagrees on sign.
3. U2 (load and omission declaration): cheap, large honesty gain already seen, and only needs generalising beyond JSON and three models.
