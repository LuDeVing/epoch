# Cognitive neuroscience of creativity and insight: subfields

This field uses imaging, electrophysiology and behaviour to ask what happens when people produce new ideas or suddenly see a solution. It splits by task (divergent thinking, remote associates, insight problems, improvisation), by level (regions, large networks, the structure of semantic memory) and by phase (generating, evaluating, incubating). Most results are descriptive: they say where and when. A few imply procedures: generation and evaluation are separable phases, associative distance matters, and impasse followed by a change of representation is the core of insight.

## Subfields

| Subfield | What it studies | Key people or works | Useful for our agent | How |
|---|---|---|---|---|
| Network neuroscience of creative cognition | Default, executive control and salience networks cooperating; retrieval, inhibition of the obvious, inner attention | Beaty, Seli and Schacter 2019 (summary from search, PDF unreadable) | Med | Background; supports two phases, loose generation then control |
| Generation versus evaluation | Separate brain systems for producing and for judging ideas | Ellamil et al. 2012 | High | Selection: separate calls for generating and judging (G5, G8) |
| Insight as a process | Impasse, then restructuring; four-stage model (preparation, incubation, illumination, verification); dual-process view | Wikipedia "Insight" [V]: Duncker, Hadamard, Mednick, Davidson and Sternberg | Med | S6 impasse then operator O6; verification stage matches S8 |
| Insight neural signatures | EEG alpha and gamma burst before insight solutions, right-hemisphere and temporal activity | Bowden and Jung-Beeman 2003; Kounios and Beeman 2009 [V] | Low | Background; no usable online signal for a model |
| Metacognition of insight | People cannot tell how close they are on insight problems, unlike ordinary problems | Metcalfe and Wiebe 1987 [V] | High | Guardrail: no self-reported "warmth"; code detects impasse (matches SCHEMA S6 note) |
| Cognitive conflict and impasse | Information that clashes with the current representation causes impasse; resolving it needs a new view | Neuroscience 2019 open-access review (snippet only) | Med | S6 trigger: conflict between output and expected result |
| Semantic memory network structure | Associative distance; more creative people show shorter paths and more spread-out links, small effect, 139 people | Mednick 1962; Kenett, Anaki and Faust 2014 [V] | Med | O7 and S3 open mode: control the distance of seed concepts; replication needed |
| Cognitive control and creativity | Trade-off between prefrontal control and default-network activity | Chrysikou (review, snippet) | Low | Background; when to relax constraints (O4) |
| Incubation, sleep, mood | Breaks help only a little (4 minutes equals 12); sleep roughly doubled insight in one study; positive mood helps | Segal 2004; Wagner 2004; Subramaniam 2009 [V] | Low | Excluded by SCHEMA 4b for incubation; see B04 |
| Individual differences and stimulation | IQ, openness, tDCS | Various | Low | Background only |

## Deep research

One folder per subfield in `subfields/`. Read `DEEP.md` first; section 7 is what the agent should take, section 8 the tests. `UNKNOWNS.md` lists what we don't know and must test before adding.

| Subfield | Deep document | Status |
|---|---|---|
| Network neuroscience of creative cognition | [`subfields/01_network_neuroscience_of_creative_cognition/DEEP.md`](subfields/01_network_neuroscience_of_creative_cognition/DEEP.md) | done, batch 8 (2026-11-01) |
| Generation versus evaluation | [`subfields/02_generation_versus_evaluation/DEEP.md`](subfields/02_generation_versus_evaluation/DEEP.md) | done, batch 5 (2026-10-27) |
| Insight as a process | [`subfields/03_insight_as_a_process/DEEP.md`](subfields/03_insight_as_a_process/DEEP.md) | done, batch 8 (2026-11-01) |
| Insight neural signatures | [`subfields/04_insight_neural_signatures/DEEP.md`](subfields/04_insight_neural_signatures/DEEP.md) | done, batch 10 (2026-11-17) |
| Metacognition of insight | [`subfields/05_metacognition_of_insight/DEEP.md`](subfields/05_metacognition_of_insight/DEEP.md) | done, batch 6 (2026-10-31) |
| Cognitive conflict and impasse | [`subfields/06_cognitive_conflict_and_impasse/DEEP.md`](subfields/06_cognitive_conflict_and_impasse/DEEP.md) | done, batch 9 (2026-11-09) |
| Semantic memory network structure | [`subfields/07_semantic_memory_network_structure/DEEP.md`](subfields/07_semantic_memory_network_structure/DEEP.md) | done, batch 9 (2026-11-09) |
| Cognitive control and creativity | [`subfields/08_cognitive_control_and_creativity/DEEP.md`](subfields/08_cognitive_control_and_creativity/DEEP.md) | done, batch 10 (2026-11-17) |
| Incubation, sleep, mood | [`subfields/09_incubation_sleep_mood/DEEP.md`](subfields/09_incubation_sleep_mood/DEEP.md) | done, batch 11a (2026-11-25) |
| Individual differences and stimulation | [`subfields/10_individual_differences_and_stimulation/DEEP.md`](subfields/10_individual_differences_and_stimulation/DEEP.md) | done, batch 11b (2026-12-07) |

## Dig into next

**1. Generation versus evaluation.**
- Does a separate-call judge or a code check, applied after fresh generation, raise final-pick quality at equal tokens?
- Does mixed generate-and-judge in one call reduce novelty?
- Evidence needed: Ellamil et al. (not opened), NoveltyBench A/B.

**2. Impasse, conflict and representational change.**
- Can code detect "conflict" (output contradicts a stated expectation) and trigger O6 only then?
- Does the wiki's claim that people cannot sense nearness to a solution hold for models, justifying code-only triggers?
- Evidence needed: the 2019 Neuroscience review and Metcalfe and Wiebe, plus our impasse logs.

**3. Semantic distance.**
- Is there an optimal embedding distance for seeds in open mode?
- Evidence needed: Kenett network studies (effects small), distance sweep on our tasks.

## Does not transfer

Regions, networks, EEG bands, hemispheric findings, mood, personality and stimulation results are about brains. The felt "aha" must not be used as a signal: it is a human feeling and its report is not a record of cause (G10). Incubation breaks assume a continuing brain. The Wikipedia page notes that nearly 20% of one sample never reported insight, and that the evidence base is mostly small lab samples.

## Sources

[V] means the page was actually opened (fetched and read) this session. [M] means seen only in search results or from memory.

1. [V] Insight, Wikipedia https://en.wikipedia.org/wiki/Insight
2. [V] Kenett, Anaki and Faust 2014, Frontiers in Human Neuroscience https://www.frontiersin.org/articles/10.3389/fnhum.2014.00407/full
3. [M] Beaty, Seli and Schacter 2019 (fetched, PDF unreadable) https://library.scottbarrykaufman.com/uploads/2019/11/beaty2019.pdf
4. [M] Creativity under stress and cognitive control reviews (search snippets) https://pure.psu.edu/en/publications/network-neuroscience-of-creative-cognition-mapping-cognitive-mech/
5. [M] Neuroscience 2019 open-access review on impasse and conflict (search snippet) https://aimspress.com/aimspress-data/aimsn/2019/2/PDF/neurosci-06-02-060.pdf
6. [M] Ellamil et al. 2012, NeuroImage, generation and evaluation (no URL)
