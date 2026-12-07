# Science of science: subfields

Science of science uses large datasets of papers, patents and careers to study how science works. The 2018 review in Science (14 coauthors, including Fortunato, Bergstrom, Börner) covers six topics: knowledge networks, problem selection, novelty, career dynamics, team science and citation dynamics. The Wikipedia page on metascience adds methods, reporting, reproducibility, evaluation and incentives, and the evolution of science. A parallel strand, the psychology and philosophy of scientific discovery, studies one thinker. Most opened findings are correlational and describe populations, so few speak to a single agent.

## Subfields

| Subfield | What it studies | Key people or works | Useful for our agent | How |
|---|---|---|---|---|
| Problem selection | Which questions get picked | Fortunato et al. 2018 topic list [V]; Foster et al. 2015 [M] | Med | S0 gate; open mode |
| Novelty and atypicality | Distant combinations versus disruption within a topic; the two metrics measure different things | arXiv 2506.15959 [V, abstract]; Uzzi et al. 2013 [M] | High | Selection; operator choice |
| Knowledge networks | Links among concepts and gaps | Fortunato et al. [V topic list] | Med | Memory; analogue retrieval |
| Team science | Team size grows about 17 per cent per decade; complementary co-author "super-ties" linked to productivity | Metascience page [V], correlational | Low | Background only |
| Mentorship and success | Protégés of later prizewinners do best, especially when they pursue original topics | Metascience page [V] | Low | Background only |
| Disruption trends | Papers grow faster than highly disruptive work (CD index); debated; citations concentrate on well-cited papers | Metascience page [V] | Low | Background only |
| Reproducibility and methods | Replication crisis, misuse of p-values, publication bias | Metascience page [V] | Med | Guardrail G3 |
| Funding and incentives | Risk-averse funding favours incremental work | Metascience page [V] | Low | Background only |
| Scientific discovery as reasoning | Hypothesis and experiment spaces, anomalies | Klahr and Dunbar 1988; Langley's BACON [M] | High | State (generate, test) |
| Automated discovery | Machine scientists, LLM hypothesis search | (page not found, [M]) | Med | Whole schema |

## Deep research

One folder per subfield in `subfields/`. Read `DEEP.md` first; section 7 is what the agent should take, section 8 the tests. `UNKNOWNS.md` lists what we don't know and must test before adding.

| Subfield | Deep document | Status |
|---|---|---|
| Problem selection | [`subfields/01_problem_selection/DEEP.md`](subfields/01_problem_selection/DEEP.md) | done, batch 8 (2026-11-01) |
| Novelty and atypicality | [`subfields/02_novelty_and_atypicality/DEEP.md`](subfields/02_novelty_and_atypicality/DEEP.md) | done, batch 5 (2026-10-27) |
| Knowledge networks | [`subfields/03_knowledge_networks/DEEP.md`](subfields/03_knowledge_networks/DEEP.md) | done, batch 9 (2026-11-09) |
| Team science | [`subfields/04_team_science/DEEP.md`](subfields/04_team_science/DEEP.md) | done, batch 10 (2026-11-17) |
| Mentorship and success | [`subfields/05_mentorship_and_success/DEEP.md`](subfields/05_mentorship_and_success/DEEP.md) | done, batch 11a (2026-11-25) |
| Disruption trends | [`subfields/06_disruption_trends/DEEP.md`](subfields/06_disruption_trends/DEEP.md) | done, batch 11b (2026-12-07) |
| Reproducibility and methods | [`subfields/07_reproducibility_and_methods/DEEP.md`](subfields/07_reproducibility_and_methods/DEEP.md) | done, batch 9 (2026-11-09) |
| Funding and incentives | [`subfields/08_funding_and_incentives/DEEP.md`](subfields/08_funding_and_incentives/DEEP.md) | done, batch 11b (2026-12-07) |
| Scientific discovery as reasoning | [`subfields/09_scientific_discovery_as_reasoning/DEEP.md`](subfields/09_scientific_discovery_as_reasoning/DEEP.md) | done, batch 6 (2026-10-31) |
| Automated discovery | [`subfields/10_automated_discovery/DEEP.md`](subfields/10_automated_discovery/DEEP.md) | done, batch 10 (2026-11-17) |

## Dig into next

1. **Scientific discovery as reasoning (Klahr and Dunbar).** Questions: Does the two-space model (hypotheses, experiments) map onto S3 and S4? What did their studies find about confirming versus disconfirming tests, and does it support S7 counterexample search? Evidence needed: the 1988 paper and Dunbar's lab studies (neither opened).
2. **Novelty and atypicality.** Questions: Is a mix of mostly conventional work with a small atypical share a usable rule for attempts in open mode? How does the atypicality versus disruption split guide which attempts to favour? Evidence needed: the full 2025 paper and Uzzi et al.
3. **Reproducibility practices.** Question: Which practices (preregistration, held-out checks) map to G3? Evidence needed: meta-research reviews with measured effects.

## Does not transfer

Funding, peer review, citation economics, hiring, prestige and team structure are institutional. Large-team and mentorship findings concern groups and people. Publication data describe what gets published, not how people thought. Incentive problems such as p-hacking have no counterpart in a program.

## Sources

[V] means opened this session with WebFetch. [M] means memory or search snippet only.

1. [V] Wikipedia, Metascience (first 100,000 characters read): https://en.wikipedia.org/wiki/Metascience
2. [V] Indiana CNetS note on the Science of Science review: https://cnets.indiana.edu/news/cnets-in-science
3. [V] arXiv abstract, Can Recombination Displace Dominant Scientific Ideas: https://arxiv.org/abs/2506.15959
4. [M] Fortunato et al. (2018), Science of science, Science 359(6379).
5. [M] Klahr and Dunbar (1988), Dual space search during scientific reasoning, Cognitive Science.
6. [M] Uzzi et al. (2013), Atypical combinations and scientific impact, Science.

Opened sources: 3.
