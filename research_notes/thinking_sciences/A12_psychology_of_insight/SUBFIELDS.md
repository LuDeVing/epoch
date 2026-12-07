# Psychology of insight: subfields

Insight research studies the moment a stuck solver sees a problem differently and the solution follows. Knoblich et al. describe the sequence as exploration, impasse, insight, execution, first noted in scientific discovery (Helmholtz, Poincare) and brought into the lab by Gestalt psychologists (Duncker, Kohler, Wertheimer). The field divides mainly by theory: representational change, progress monitoring, dual-process and three-process accounts, plus method and neuroscience strands. It is close to our S6 IMPASSE and operators O4 and O6.

Marks: (V) = confirmed in a source opened this session; (M) = from memory.

## Subfields

| Subfield | What it studies | Key people or works | Useful for our agent | How |
|---|---|---|---|---|
| Representational change theory | Impasses broken by changing the representation, through two mechanisms | Knoblich, Ohlsson, Haider, Rhenius 1999 (V); Ohlsson 1992 (M) | High | S6 IMPASSE; O4, O6 |
| Constraint relaxation | Relaxing self-imposed limits on the solution; predicts which matchstick problems are harder | Knoblich et al. 1999 (V) | High | Operator O4 |
| Chunk decomposition | Breaking perceptual chunks; predicts differential transfer | Knoblich et al. 1999 (V) | High | O3, O6 |
| Progress monitoring theory | Solvers seek insight when the goal looks unreachable in the moves left | MacGregor, Ormerod, Chronicle 2001; tested by Jones 2003 (V via record) | High | Code-side impasse detector |
| Theory comparison | Two theories tested head to head; representational change predicted performance better in an unlimited-move task | Jones 2003, JEP:LMC 29(5) (V) | Med | Evidence weight for choosing triggers |
| Gestalt roots and fixation | Seeing the problem anew; releasing blocking past experience; functional fixedness, candle problem | Duncker, Kohler (V via Wikipedia) | Med | S1 and O6: fixation as the failure to name |
| Dual-process and three-process accounts | Analytic plus intuitive processes; selective encoding, combination, comparison | Davidson and Sternberg (V via Wikipedia) | Low | Background only |
| Stage model and incubation | Preparation, incubation, illumination, verification; sleep and breaks help | Hadamard; Wagner et al.; Segal (V via Wikipedia) | Low | Background only (our schema lists incubation as not to add) |
| Neuroscience and individual differences | Right-hemisphere findings, brain signature of aha | Bowden, Jung-Beeman, Kounios, Beeman (V via Wikipedia) | Low | Background only |
| Methods and measurement | Which tasks count as insight; reliance on subjective reports; naturalistic work shows insight is often gradual | Ash, Cushen, Wiley 2009 (M); Wikipedia notes lab tasks may not reflect real insight (V) | Med | Test sets for S6 |

Corrections from the first draft: the Jones 2003 record cites Knoblich, Ohlsson and Raney 2001 as the representational change source and gives the progress monitoring source as MacGregor et al. 2001. Evidence for sudden restructuring is described as inconclusive in search results (not opened).

## Deep research

One folder per subfield in `subfields/`. Read `DEEP.md` first; section 7 is what the agent should take, section 8 the tests. `UNKNOWNS.md` lists what we don't know and must test before adding. The field synthesis is [`SYNTHESIS.md`](SYNTHESIS.md).

| Subfield | Deep document | Status |
|---|---|---|
| Representational change theory | [`subfields/01_representational_change/DEEP.md`](subfields/01_representational_change/DEEP.md) | done, batch 3 (2026-10-26) |
| Constraint relaxation | covered in [`subfields/01_representational_change/DEEP.md`](subfields/01_representational_change/DEEP.md) | done, batch 3 (2026-10-26) |
| Chunk decomposition | covered in [`subfields/01_representational_change/DEEP.md`](subfields/01_representational_change/DEEP.md) | done, batch 3 (2026-10-26) |
| Progress monitoring theory | [`subfields/04_progress_monitoring_theory/DEEP.md`](subfields/04_progress_monitoring_theory/DEEP.md) | done, batch 3 (2026-10-26) |
| Theory comparison | [`subfields/05_theory_comparison/DEEP.md`](subfields/05_theory_comparison/DEEP.md) | done, batch 8 (2026-11-01) |
| Gestalt roots and fixation | [`subfields/06_gestalt_roots_and_fixation/DEEP.md`](subfields/06_gestalt_roots_and_fixation/DEEP.md) | done, batch 8 (2026-11-01) |
| Dual-process and three-process accounts | [`subfields/07_dual_process_and_three_process_accounts/DEEP.md`](subfields/07_dual_process_and_three_process_accounts/DEEP.md) | done, batch 10 (2026-11-17) |
| Stage model and incubation | [`subfields/08_stage_model_and_incubation/DEEP.md`](subfields/08_stage_model_and_incubation/DEEP.md) | done, batch 10 (2026-11-17) |
| Neuroscience and individual differences | [`subfields/09_neuroscience_and_individual_differences/DEEP.md`](subfields/09_neuroscience_and_individual_differences/DEEP.md) | done, batch 11a (2026-11-25) |
| Methods and measurement | [`subfields/10_methods_and_measurement/DEEP.md`](subfields/10_methods_and_measurement/DEEP.md) | done, batch 9 (2026-11-09) |

## Dig into next

**1. Constraint relaxation and chunk decomposition.**
- Questions: What constraints does a model assume without being told ("only add digits", "objects stay put")? Can code list stated constraints and offer one to drop at a time, and does that beat free reframing? Which are hardest for a model to drop?
- Evidence needed: the Knoblich problem sets graded by constraint type; our puzzles tagged by the blocking constraint.

**2. Progress monitoring as an impasse detector.**
- Questions: Which cheap counters (moves used, repeated errors, no change in best score) predict a stall? What should change when the detector fires?
- Evidence needed: MacGregor et al. and Jones move-count data at switch points; our run logs with trigger times.

**3. How common is true restructuring?**
- Questions: In our task classes, what share of items needs a restructure rather than more search?
- Evidence needed: Ash et al. 2009 (to be opened); our own tagging.

## Does not transfer

The felt aha, its speed, brain signature, sleep and incubation, and mood effects are human experience and physiology. Self-reported suddenness is unreliable even for people.

## Sources

[V] = opened this session. [S] = seen in search results only. [M] = from memory. Opened count: 3. The extra searches could not be run (search budget used up).

1. [V] Knoblich, Ohlsson, Haider, Rhenius 1999, JEP:LMC 25(6): https://www.kognition.uni-koeln.de/literature/Knoblich_etal_1999.pdf
2. [V] Jones 2003, Testing two cognitive theories of insight (record): https://irep.ntu.ac.uk/id/eprint/18103/
3. [V] Wikipedia, Insight: https://en.wikipedia.org/wiki/Insight
4. [S] Constraint relaxation and chunk decomposition (record): https://research.ceu.edu/en/publications/constraint-relaxation-and-chunk-decomposition-in-insight-problem-/
5. [S] MDPI Journal of Intelligence article on restructuring evidence: https://www2.mdpi.com/2079-3200/11/5/86
6. [M] Ohlsson 1992; MacGregor, Ormerod, Chronicle 2001; Ash, Cushen, Wiley 2009
