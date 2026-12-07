# Formal learning theory: what we don't know and should test
*Candidates for the schema that are not established. Nothing here goes into SCHEMA.md until its test passes. Source: DEEP.md, claims.jsonl, critique.md in this folder.*

## Test before adding
| ID | What we don't know | If it works, we add | Schema part | Evidence so far | Test (arms at equal tokens; items; metric) | Add if | Priority |
|---|---|---|---|---|---|---|---|
| D02.07-U1 | Does simplest-first hypothesis order cut answer changes and tokens? | "Rank candidate rules by length; test in that order" | S2/S3/S7 | K04, K30; d11 r=-0.31/-0.25 on 2 of 4 tasks; d12 three tasks; theory only (a09) | A simplest-first vs B random order, same hypotheses; 60 ARC-like and list-function items, 3 seeds; accuracy, answer changes, tokens to first pass | A has 20%+ fewer answer changes or tokens and accuracy not lower by over 1 point | High |
| D02.07-U2 | Does propose-filter-refine beat direct answering with 2025-26 models at equal tokens? | Keep or drop the rule loop in S3/S4 for induction items | S3/S4 | K15 contested; c11 28.0 to 59.0 (2023 era); d09 refinement 39.06 vs 43.81 for Gemini-2.5-Flash | A direct + k votes vs B N rules executed, T rounds; ACRE, MiniSCAN, List Functions, 1D-ARC; held-out accuracy | B beats A by 3+ points with 95% CI above 0 on at least 3 of 4 sets | High |
| D02.07-U3 | Does code-applied rules beat model-applied rules in our stack? | Hard rule: never let the model apply a rule it proposed | G3/G5 | K16 established on older models; c22, d10 | A code executes vs B model applies, same rules; same items as U2 | A beats B by 10+ points (expected; confirms existing guardrail) | Med |
| D02.07-U4 | Do worked traces with examples improve rule induction? | "Show a worked trace per example" in S2 | S2 | K11 theory only (d06, a22); no LLM test; b22/b23 snippet only | A examples only vs B examples + trace of how each output is produced; 60 string-transform items | B beats A by 5+ points, CI above 0 | Med |
| D02.07-U5 | Does a tolerant filter (allow k misses) help when some examples are wrong? | "Accept rules that fit all but k examples when none fits all" | G3/S4 | K09, K27; d08 43.1 to 30.5 at 30% noise; d05 theory | A strict fit vs B tolerant fit (k=1,2); 0, 10, 20% wrong examples | B beats A by 4+ points at 20% noise and loses under 1 point at 0% | Med |
| D02.07-U6 | Does filter strictness trade validity for breadth in LLM sampling? | A strictness knob for open mode, tuned per class | S7/open mode | K06 theory; d13 has no strictness sweep; no LLM test | Three strictness levels on a toy-grammar generation task; validity rate vs distinct coverage | Monotone curve with validity gain 10+ points costing under 10 points coverage at some level | Low |
| D02.07-U7 | Does holding a rule until refuted beat re-proposing at each item in a stream? | "Hold the answer until a failing output" over item streams | G2/S5 | K04; Kelly mind-change theory; no LLM test | A hold-until-refuted vs B re-propose each item; streams of 20-50 items from one rule family | A has fewer changes and accuracy at least equal | Med |
| D02.07-U8 | Is hypothesis generation, not verification, the bottleneck in our tasks? | Shift tokens from refining to diverse proposals | S3/G12 | c12: correct hypothesis in 49 of 100 ARC tasks with 64 proposals; GPT-4 era, single source | Vary N (4, 16, 64) with verification fixed; fresh-context proposals; coverage of a correct rule vs accuracy | Coverage rises with N and accuracy follows up to at least 16 | Med |
| D02.07-U9 | Do rare facts predict our hallucinations, and does lookup help? | Rare-fact flag that triggers lookup in S0/memory | S0/memory | K13; c09 theory only; needs corpus counts | A answer vs B answer with lookup on rare-fact items; closed-book QA with fact-frequency labels | Hallucination tracks singleton fraction (r over 0.5) and lookup cuts it 20%+ relative | Low |
| D02.07-U10 | Does one wrong example break a mix of rule families? | A guard that tests held-out examples across families | G3/S4 | K09; a18, d04 theory only | Mixed-family items with 1 injected wrong example; with and without held-out check | Held-out check recovers 10+ points | Low |
| D02.07-U11 | Which problem classes benefit from the rule loop, and can S0 tell in advance? | Class-based routing in S0 | S0 | c11 MiniARC down 33.1 to 18.7; c12 up; d09 mixed | Run U2 per class; fit a rule from class traits to gain | Predictor fit on half the classes gets the sign of gain right on the other half in 75%+ | High |

## Open questions we cannot test on our bench yet
- Empirical generation in the limit: no benchmark exists. Needs a finite class of languages, an adversarial enumeration, and a validity-and-breadth readout over time. Unblock: build a toy benchmark with a membership oracle.
- Reasoning-model replication of Qiu et al. at matched tokens: no published run. Unblock: our own U2 on four public sets.
- Primary texts of Gold 1967, Angluin 1980, Kelly 1996: paywalled. Unblock: library access or a legal copy.
- Earman's conjecture beyond two evidence items: pure theory, no bench link.
- Finite-sample counts for Kleinberg-Mullainathan style algorithms: only the t(C) = m+1 bound for finite classes. Unblock: implement the algorithm on small classes and count.
- Bhattamishra et al. 2026 (automata learning, ICLR): only second-hand. Unblock: open the paper.
- Privacy and safety results: no bench link.

## Order to run
1. U2 with U3 and U11 folded in (same items): decides whether the rule loop deserves its tokens on current models. Cheap, high stakes.
2. U1: simplest-first vs random order on the hypothesis sets from U2. Reuses the proposals, so near-free.
3. U7: hold-until-refuted vs re-propose on item streams. Cheap and tests the mind-change idea directly.
