# Mentorship and success: what we don't know and should test
*Candidates for the schema that are not established. Nothing here goes into SCHEMA.md until its test passes. Source: DEEP.md, claims.jsonl, critique.md in this folder.*
## Test before adding
| ID | What we don't know | If it works, we add | Schema part | Evidence so far | Test (arms at equal tokens; items; metric) | Add if | Priority |
|---|---|---|---|---|---|---|---|
| E15.05-U1 | Does forcing a hint-free check beat copying a stronger model's hint? | Rule: advice must pass a check that does not use the advice | G2/G3 | K03, K25; human-only plus d10 (older models) | plain vs hint vs hint+hint-free check vs self-critique; ARC, BRAINTEASER; accuracy, copy rate | Check arm beats hint arm by 2+ points on items where the hint is wrong, no loss elsewhere | High |
| E15.05-U2 | Does consulting only on a failed check or disagreement match always-consult at lower cost? | Trigger-only consult state | G1/S6 | K28; single-source preprints | always vs on-trigger vs never vs best-of-N; ARC, BRAINTEASER; accuracy per token | On-trigger within 1 point of always at 60% or fewer calls | High |
| E15.05-U3 | Is a 4-8 token verified lookahead better than a full hint? | Sparse advice operator | O-advisor | K20, K26; single-source | full hint vs lookahead vs plain; math/code items; accuracy, hint share in output | Lookahead beats plain by 2+ points and beats full hint | Med |
| E15.05-U4 | Does an advisor help weak models more than strong ones? | Route advice by model strength | S0 gate | K26, d12, d14; single-source | 3 model sizes, hint vs none; gain vs baseline accuracy | Gain falls with baseline; advice switched off above a set ceiling | Med |
| E15.05-U5 | Does a trained or prompted advisor beat self-critique and best-of-N? | External advisor stage | O-advisor | K12 (authors' benchmarks only), K27; no equal-token best-of-N | advisor vs self-critique vs best-of-N; ARC, BRAINTEASER; accuracy | Advisor beats best-of-N by 2+ points | High |
| E15.05-U6 | Does one advisor shared across many items lose quality (attention dilution)? | Per-item advice budget rule | M/G12 | K08 (human, 3 datasets); no agent test | per-item vs pooled advice, batches of 20; accuracy | Per-item beats pooled by 2+ points | Low |
| E15.05-U7 | Can logged failures be turned into advice that transfers? | Memory of failures used as advice | M | K12 (HSAD, single group) | with vs without failure-derived advice on a held-out set; accuracy, cost | +2 points at no more tokens | Med |
| E15.05-U8 | Can the agent rank its own plans above chance without running them? | Nothing; supports G8 (no selector) | G8 | K16; Wen 2025 near chance | pick better of two plans vs run both; pick accuracy | Pick accuracy 60% or more (then a selector is worth testing) | Low |
| E15.05-U9 | Do irrelevant persona cues change advice quality? | Persona-stripping step | G-bias | K18; 3 profiles, 2 raters | same items with 3 persona cues; accuracy change | Accuracy changes by 2+ points | Low |
| E15.05-U10 | Is there an inverted U in how far to diverge from advice? | A target divergence level | G3/O-advisor | K04; human-only | vary required divergence (0, low, mid, high); accuracy | Mid beats both ends by 2+ points | Med |

## Open questions we cannot test on our bench yet
- Causal effect of prize-winning mentors or of independence: needs randomised or quasi-experimental human data; none exists.
- Effects on novelty, disruption and replication, and outside STEM: needs new data collection.
- Audit of METIS and Mentigo against human outcomes: needs a controlled student study.
- Independent replication of Ma 2020 in other databases: needs outside authors.
- Whether the 10-year reversal (early lead for non-prize protégés) has an agent analogue: needs multi-session memory runs.

## Order to run
1. U1 (hint-free check): cheapest, hits G2/G3 directly, and tests the only transferable lesson (do not copy).
2. U2 (consult on trigger): cheap, fits G1 and G12, and the cost saving is the clearest result in the literature.
3. U5 (advisor vs best-of-N): the main missing equal-token comparison; decides whether any advisor stage pays for itself under G7.
