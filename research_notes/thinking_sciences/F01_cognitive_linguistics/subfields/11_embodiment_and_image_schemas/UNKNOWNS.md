# Embodiment and image schemas: what we don't know and should test

*Candidates for the schema that are not established. Nothing here goes into SCHEMA.md until its test passes. Source: DEEP.md, claims.jsonl, critique.md in this folder.*

## Test before adding

| ID | What we don't know | If it works, we add | Schema part | Evidence so far | Test (arms at equal tokens; items; metric) | Add if | Priority |
|---|---|---|---|---|---|---|---|
| F01.11-U1 | Do image-schema predicates beat generic predicates in solver translation? | Image-schema predicate set in the S2 translation for ordering and spatial puzzles | S2 / O6 | K15, b22, d09; contested, single paper, GPT-4 only | Arms: plain CoT; solver with generic predicates; solver with image-schema predicates. Items: LogicalDeduction, StepGame k=2..10, SparQA. Metric: accuracy, parse-failure rate | Schema arm beats generic arm by 3+ points on 2 of 3 sets, and beats CoT | High |
| F01.11-U2 | Does generic solver translation beat CoT on our backbone for spatial puzzles? | Solver-translation representation as a checked-mode option | S2 / O6 | K22, d07, d08; established on older models | Arms: CoT; LLM-to-solver generic. Items: StepGame k=2..10, LogicalDeduction. Metric: accuracy by k | Beats CoT by 5+ points at k>=5, setup tokens counted | High |
| F01.11-U3 | Does asking for emotion and internal-state properties of abstract concepts improve answers? | One-line property-elicitation slot at S2 for abstract items | S2 | K14, b24-b26; single-source, small SAE models | Arms: plain; forced emotion/internal/social properties; token-matched free elaboration. Items: 60 abstract policy and ethics questions. Metric: rubric or blind-judge score | Beats free elaboration by 3+ points on 2 item sets | Med |
| F01.11-U4 | Does stating concrete perceptual detail help on physical-scene items? | Perceptual-detail slot in S1 for physical items | S1 / S2 | K02, b02, b14; human-only, simulation is optional | Arms: plain; perceptual detail; token-matched generic restatement. Items: 50 physical or spatial-description questions. Metric: accuracy | Beats generic restatement by 3+ points | Low |
| F01.11-U5 | Does a schema-label step (container, path, force) beat generic decomposition on spatial benchmarks? | Label step in S2 | S2 | K22; no study found | Arms: CoT; CoT plus schema labels; generic decomposition. Items: StepGame, bAbI-spatial. Metric: accuracy by k | Beats generic decomposition by 3+ points | Low |
| F01.11-U6 | Does metaphor wording shift our model's answers on policy questions? | Frame-stripping in S1 input hygiene (code rewrites loaded metaphors to literal words) | S1 | K05, K06; contested in humans (four nulls), no LLM data | Arms: beast frame; virus frame; literal no-frame. 20 policy questions, matched length, 5 samples each. Metric: flip rate of chosen option | Frame flip rate 10+ points above sampling noise; then stripping must cut it to noise with no accuracy loss | Med |
| F01.11-U7 | Does our backbone show the motor-dimension gap (Xu) or none (Chen)? | Class-record flag: do not trust model self-ratings of motor or chemosensory properties | memory | K12, K13, c17, b27; contested, older vs newer models | Rate 200 words on 11 Lancaster dimensions; compare to human norms. Metric: Spearman and share of dimensions at or above human baseline | Motor or chemosensory 0.1+ Spearman below human baseline | Low |
| F01.11-U8 | Does metaphor-theory prompting (source/target mapping) help figurative items for strong models? | Mapping slot in O7 | O7 | K16, c10, c11; older and small models, gain 0.13 on a 4-point scale | Arms: plain; CMT mapping prompt; token-matched free explanation. Items: Fig-QA, metaphor-appropriateness. Metric: accuracy | Beats free explanation by 3+ points | Low |
| F01.11-U9 | Are schema-relatedness ratings a useful diagnostic of spatial knowledge? | Bench diagnostic probe (not a schema element) | memory | K10, c01; single-source, human norms N=24-27, originals not opened | Gibbs 1994 style 32 "stand" phrases, single-item prompts. Metric: Spearman vs human means | Spearman 0.5+ and correlates r>0.3 with spatial-puzzle accuracy across models | Low |
| F01.11-U10 | Is Olivier and Bouraoui reproducible with open models and a second dataset? | Raises confidence in U1 | O6 | K15; no reproduction found | Rerun their pipeline with an open model on LogicalDeduction and one more set, 3 attempts | Within 3 points of reported 91.00 on LogicalDeduction | Med |

## Open questions we cannot test on our bench yet

- Embodied or motion tasks (robot or embodied planning): we have no environment. A 2D grid world with containers and movement would let us test whether image-schema plans beat language plans (K23, GAP 10).
- Human reference norms: Gibbs 1994 and Beitel 2001 have no large-sample replication (K25). Needs a human study.
- Reaction-time simulation effects (shape, orientation, ACE) in LLMs: no latency. Only embedding proxies (Jones et al.). A benchmark linking implied-feature items to answer quality would unblock it (GAP 4).
- Which LLM mappings come from text statistics alone (GAP 9): needs Liu and Lupyan's four mechanisms turned into labelled item sets.
- Definition of "image schema": no agreed list or test (Mandler and Pagan Canovas), so a scaffold cannot reference a stable set.
- Beast/virus effects below f=.10 are not excluded in humans (power .27-.28), so an LLM null does not disprove a small real effect.

## Order to run

1. **F01.11-U1** (with U2 as its control): the one decisive test for the only live hook, image-schema predicates.
2. **F01.11-U6:** cheap, needs no scaffold; a measured flip rate decides whether S1 input hygiene should strip loaded metaphors.
3. **F01.11-U3:** prompt-only; targets the largest unexplained gap (generation 31.8% vs rating 78.4% of ceiling).
