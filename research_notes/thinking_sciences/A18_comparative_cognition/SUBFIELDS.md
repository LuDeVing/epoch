# Comparative cognition: subfields

Comparative cognition studies thinking in non-human animals. Wikipedia lists its areas as neurobiology, learning and conditioning, insight and problem solving, communication, tool use and memory, and the evolution of cognition. It carries an old methods debate: anthropomorphism against parsimony (Morgan's canon). Emery and Clayton argue that corvids and apes share a "tool kit" of causal reasoning, flexibility, imagination and prospection. For us the methods debate is the most useful part, since it shows how to tell flexible reasoning from trained habit.

Marks: (V) = confirmed in a source opened this session; (M) = from memory.

## Subfields

| Subfield | What it studies | Key people or works | Useful for our agent | How |
|---|---|---|---|---|
| Causal reasoning and transfer tasks | Do animals grasp causes or learn cues? Crows kept avoiding a trap after arbitrary cues were removed, and solved a visually different trap-table at first trial | Taylor, Hunt, Medina, Gray 2009, Proc. R. Soc. B 276 (V) | High | S4/G3: tests the answer was not fitted to |
| Alternative-explanation controls | Authors ruled out chance, associative learning on cues, visual and tactile generalisation, prior dispositions | Taylor et al. (V) | High | G3: how to build held-out checks |
| Limits found | Crows failed a two-hole tube and did not use the trap base as a feature, so no inference of gravity | Taylor et al. (V) | High | Warns against over-reading transfer |
| Tool manufacture and use | Hook and stepped tools made to a standard; tool use in crows | Emery and Clayton 2004, Science 306 (V) | Med | Library of helper tools |
| Prospection and mental time travel | Planning for future needs, scrub jay caching | Emery and Clayton 2004 (V); Raby et al. 2007 (M) | Low | Background only |
| Social cognition in animals | Corvid social cognition; what others know | Emery and Clayton (V); Hare, Call, Tomasello (M) | Low | Background only |
| Insight in animals | Kohler argued insight, against Thorndike's puzzle-box trial and error | Kohler; Thorndike (V via Wikipedia) | Low | Background only |
| Learning theory | Classical and operant conditioning, law of effect | Pavlov, Skinner, Thorndike (V via Wikipedia) | Low | Background only |
| Methods: parsimony | Morgan's canon: prefer simpler explanations | Morgan (V via Wikipedia); Heyes, Shettleworth (M) | High | G3 and contamination tests |
| Evolution and convergence | Corvids and apes evolved similar cognition separately | Emery and Clayton (V) | Low | Background only |
| Relational reasoning gap | Whether animals do relational reasoning like humans | Penn, Holyoak, Povinelli 2008 (M) | Med | O7 background |

Correction from the first draft: the crow trap-tube paper is Taylor et al. in Proc. R. Soc. B 276 (published online 2008). Their claim is cautious: crows were "slower and less abstract" than humans.

## Deep research

One folder per subfield in `subfields/`. Read `DEEP.md` first; section 7 is what the agent should take, section 8 the tests. `UNKNOWNS.md` lists what we don't know and must test before adding.

| Subfield | Deep document | Status |
|---|---|---|
| Causal reasoning and transfer tasks | [`subfields/01_causal_reasoning_and_transfer_tasks/DEEP.md`](subfields/01_causal_reasoning_and_transfer_tasks/DEEP.md) | done, batch 6 (2026-10-31) |
| Alternative-explanation controls | [`subfields/02_alternative_explanation_controls/DEEP.md`](subfields/02_alternative_explanation_controls/DEEP.md) | done, batch 5 (2026-10-27) |
| Limits found | [`subfields/03_limits_found/DEEP.md`](subfields/03_limits_found/DEEP.md) | done, batch 7 (2026-11-01) |
| Tool manufacture and use | [`subfields/04_tool_manufacture_and_use/DEEP.md`](subfields/04_tool_manufacture_and_use/DEEP.md) | done, batch 8 (2026-11-01) |
| Prospection and mental time travel | [`subfields/05_prospection_and_mental_time_travel/DEEP.md`](subfields/05_prospection_and_mental_time_travel/DEEP.md) | done, batch 10 (2026-11-17) |
| Social cognition in animals | [`subfields/06_social_cognition_in_animals/DEEP.md`](subfields/06_social_cognition_in_animals/DEEP.md) | done, batch 10 (2026-11-17) |
| Insight in animals | [`subfields/07_insight_in_animals/DEEP.md`](subfields/07_insight_in_animals/DEEP.md) | done, batch 11a (2026-11-25) |
| Learning theory | [`subfields/08_learning_theory/DEEP.md`](subfields/08_learning_theory/DEEP.md) | done, batch 11b (2026-12-07) |
| Methods: parsimony | [`subfields/09_methods_parsimony/DEEP.md`](subfields/09_methods_parsimony/DEEP.md) | done, batch 7 (2026-11-01) |
| Evolution and convergence | [`subfields/10_evolution_and_convergence/DEEP.md`](subfields/10_evolution_and_convergence/DEEP.md) | done, batch 11b (2026-12-07) |
| Relational reasoning gap | [`subfields/11_relational_reasoning_gap/DEEP.md`](subfields/11_relational_reasoning_gap/DEEP.md) | done, batch 8 (2026-11-01) |

## Dig into next

**1. Control logic for causal transfer.**
- Questions: How do researchers build tests where a fitted rule and understanding give different answers? Can we write the same kind of transfer test (visually different, same structure) for our items?
- Evidence needed: Taylor et al. (opened); our mutated held-out inputs.

**2. Parsimony methodology.**
- Questions: What is the least set of controls that shows a model reasons instead of recalls? Which can code build?
- Evidence needed: Heyes and Shettleworth on parsimony (to be found); contamination tests.

**3. Tool making as a model for a helper library.**
- Questions: What do tool-use findings suggest about how a solved subgoal should be stored and adapted?
- Evidence needed: Weir et al. hook-making (to be found); library learning papers.

## Does not transfer

Species differences, ecology, brains, sociality and the evolutionary story are about animals. Animal tasks are physical, slow and small-sample. The value for us is method (controls), not findings about thinking operators.

## Sources

[V] = opened this session. [S] = seen in search results only. [M] = from memory. Opened count: 3. The extra searches could not be run (search budget used up).

1. [V] Taylor, Hunt, Medina, Gray, New Caledonian crows (PMC): https://pmc.ncbi.nlm.nih.gov/articles/PMC2674354
2. [V] Emery and Clayton 2004, The Mentality of Crows (PDF text read): https://chd.ucsd.edu/_files/winter2009/emery.04.pdf
3. [V] Wikipedia, Comparative cognition: https://en.wikipedia.org/wiki/Comparative_cognition
4. [S] CAUSCOG project summary: https://www.cordis.europa.eu/project/id/339993/reporting/fr
5. [M] Penn, Holyoak, Povinelli 2008; Shettleworth 2010; Raby et al. 2007
