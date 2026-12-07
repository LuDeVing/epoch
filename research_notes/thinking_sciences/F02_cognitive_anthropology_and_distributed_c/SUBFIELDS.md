# Cognitive anthropology and distributed cognition: subfields

This family studies thinking as it happens in real settings, across people, tools and time. Hutchins' study of Navy ship navigation, and of how a cockpit remembers its speeds, showed whole systems doing cognitive work no single person holds. Distributed cognition has a theory, a method (cognitive ethnography, often with video) and neighbours (extended cognition, activity theory, situated action). For one agent the group side is mostly irrelevant. The tool and representation side is relevant, because our agent already thinks with code, checks and stored state.

## Subfields

| Subfield | What it studies | Key people or works | Useful for our agent | How |
|---|---|---|---|---|
| Distributed cognition theory | Cognition spread over people, artefacts and time; internal plus external representations | Hutchins 1995 [V]; Hollan, Hutchins and Kirsh 2000 | Med | Frame: model plus program plus checks is one system |
| Cognitive ethnography | Observing cognition in work settings, coding video | Hutchins [V] | Low | Background; a method for people |
| Cognitive offloading | Moving tasks to objects such as lists and calculators | Salomon 1997 [V] | High | Memory: keep state and counts in code |
| Shared cognition | Cognition arising in interaction | Salomon 1997 [V] | Low | Not relevant (groups) |
| Cognitive artefacts and cockpit studies | How a cockpit remembers speeds; tools reshape the task | Hutchins 1995 [V]; Norman 1993 | High | Guardrails and checks as checklists |
| External representations | Representations in distributed tasks; moving cards or tokens improved Bayesian reasoning, insight results mixed | Zhang and Norman 1994 [V]; Larkin and Simon 1987 | High | S2/O6: choose the written form of the problem |
| Epistemic (complementary) actions | Acting to reveal hidden information rather than to progress; Tetris piece rotation | Kirsh and Maglio 1994 (search snippet, paper not opened) | High | S4: probe with code before a full attempt |
| Five domains of study | Cultural tools, environment, social scaffolding, embodied skill, internalised artefacts | Sutton 2006 [V] | Low | Background |
| Extended cognition | Mind extends into tools; grew from Hutchins' ideas | Clark; Clark and Chalmers 1998 [V partly] | Low | Background (philosophy) |
| Activity theory and situated action | Tool-mediated activity; plans as resources | Vygotsky, Leontiev, Engeström; Suchman 1987 | Low | Background; Suchman is a caution against rigid plans |
| Transactive memory | Who knows what in a group | Wegner 1985 | Low | Not relevant |

## Deep research

One folder per subfield in `subfields/`. Read `DEEP.md` first; section 7 is what the agent should take, section 8 the tests. `UNKNOWNS.md` lists what we don't know and must test before adding.

| Subfield | Deep document | Status |
|---|---|---|
| Distributed cognition theory | [`subfields/01_distributed_cognition_theory/DEEP.md`](subfields/01_distributed_cognition_theory/DEEP.md) | done, batch 8 (2026-11-01) |
| Cognitive ethnography | [`subfields/02_cognitive_ethnography/DEEP.md`](subfields/02_cognitive_ethnography/DEEP.md) | done, batch 10 (2026-11-17) |
| Cognitive offloading | [`subfields/03_cognitive_offloading/DEEP.md`](subfields/03_cognitive_offloading/DEEP.md) | done, batch 7 (2026-11-01) |
| Shared cognition | [`subfields/04_shared_cognition/DEEP.md`](subfields/04_shared_cognition/DEEP.md) | done, batch 11a (2026-11-25) |
| Cognitive artefacts and cockpit studies | [`subfields/05_cognitive_artefacts_and_cockpit_studies/DEEP.md`](subfields/05_cognitive_artefacts_and_cockpit_studies/DEEP.md) | done, batch 7 (2026-11-01) |
| External representations | [`subfields/06_external_representations/DEEP.md`](subfields/06_external_representations/DEEP.md) | done, batch 7 (2026-11-01) |
| Epistemic (complementary) actions | [`subfields/07_epistemic_actions/DEEP.md`](subfields/07_epistemic_actions/DEEP.md) | done, batch 7 (2026-11-01) |
| Five domains of study | [`subfields/08_five_domains_of_study/DEEP.md`](subfields/08_five_domains_of_study/DEEP.md) | done, batch 11b (2026-12-07) |
| Extended cognition | [`subfields/09_extended_cognition/DEEP.md`](subfields/09_extended_cognition/DEEP.md) | done, batch 11b (2026-12-07) |
| Activity theory and situated action | [`subfields/10_activity_theory_and_situated_action/DEEP.md`](subfields/10_activity_theory_and_situated_action/DEEP.md) | done, batch 11b (2026-12-07) |
| Transactive memory | [`subfields/11_transactive_memory/DEEP.md`](subfields/11_transactive_memory/DEEP.md) | done, batch 11b (2026-12-07) |

## Dig into next

**1. Epistemic actions.**
- Which tool calls reveal information cheaply (run on a probe input, list differences) versus move toward the answer?
- The follow-up literature is mixed: one study found these actions decline with expertise. Does cost matter at our scale?
- Evidence needed: the Kirsh and Maglio paper (fetch failed on a certificate error), tool-use logs.

**2. External representations.**
- Which written forms (grid as table, diff, sorted examples) raise pass rates for a class?
- Evidence needed: Zhang and Norman, Larkin and Simon (search budget ran out before I could check), our O6 tests.

**3. Cockpit-style artefacts.**
- Do fixed forced steps in the program reduce slips on routine problems?
- Evidence needed: Hutchins' cockpit paper, our per-state slip logs.

## Does not transfer

Crew coordination, culture, apprenticeship, communication and group memory are about people. Wikipedia flags some of its distributed-cognition claims as needing verification, especially the mother-fetus model. Team gains are not shown to arise when one model plays several roles, and SCHEMA G9 rejects debate. Extended mind is a philosophical thesis without a testable procedure.

## Sources

[V] means the page was actually opened (fetched and read) this session. [M] means seen only in search results or from memory.

1. [V] Distributed cognition, Wikipedia https://en.wikipedia.org/wiki/Distributed_cognition
2. [V] Edwin Hutchins, Wikipedia https://en.wikipedia.org/wiki/Edwin_Hutchins
3. [M] Kirsh and Maglio 1994 (fetch failed; seen in search) https://adrenaline.ucsd.edu/kirsh/Articles/CogsciJournal/DistinguishingEpi_prag.pdf
4. [M] Hutchins research page, UCSD (search result) https://pages.ucsd.edu/~ehutchins/research.html
5. [M] Larkin and Simon 1987; Clark and Chalmers 1998; Suchman 1987; Wegner 1985 (no URL)
