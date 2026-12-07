# Cognitive linguistics: subfields

Cognitive linguistics holds that language reflects how people structure concepts, not a separate module. Wikipedia divides it into two areas: cognitive semantics (meaning as conceptual structure) and cognitive approaches to grammar (the language system). Its best-known ideas are conceptual metaphor and conceptual blending. Blending is described as a set of steps, which makes it the most procedural part. Claims that thought is grounded in the body are weaker, and the main critics say blending lacks testable hypotheses.

## Subfields

| Subfield | What it studies | Key people or works | Useful for our agent | How |
|---|---|---|---|---|
| Conceptual metaphor theory | Mappings from a source domain to a target domain (UP is GOOD) | Lakoff and Johnson 1980; Lakoff 1999 [V] | Med | O6 change representation: restate a problem in a source domain |
| Conceptual blending | Inputs, generic space, cross-space mapping, selective projection, blend with emergent structure via composition, completion, elaboration | Fauconnier and Turner; forerunner Koestler's bisociation [V] | High | O7 analogue and S3 open mode: stepwise combination, run the blend |
| Blend network types | Simplex, mirror, single-scope, double-scope | Fauconnier and Turner [V] | Med | Choose how to combine two frames; double-scope for novel ideas |
| Computational blending | Programs that blend concepts | Shrager (1980s); Guhe et al. 2011; Lieto; Pereira and Cardoso's Divago [V partly, Wikipedia; Divago from search snippet] | High | Existing designs to copy for a coded blend operator |
| Mental spaces | Temporary conceptual containers built during thought | Fauconnier [V] | Med | S2: keep hypotheses in separate scoped spaces |
| Frame semantics | Words evoke structured scenes with roles | Fillmore [V] | Med | S1/S2: write the task as a frame; look for empty roles |
| Force dynamics | Causal push and resistance patterns | Talmy [V] | Low | Background |
| Prototype theory and categorisation | Graded categories | Rosch, Lakoff | Low | Background |
| Cognitive grammar and construction grammar | Grammar as meaning-bearing form | Langacker; Fillmore; Goldberg; Croft [V] | Low | Background |
| Usage-based and connectionist models | Language learned from use | Elman, MacWhinney; Tomasello [V partly] | Low | Background |
| Embodiment and image schemas | Meaning grounded in bodily patterns | Lakoff and Johnson; Johnson 1987 | Low | Background; image schemas only named, not explained, on the opened page |

## Deep research

One folder per subfield in `subfields/`. Read `DEEP.md` first; section 7 is what the agent should take, section 8 the tests. `UNKNOWNS.md` lists what we don't know and must test before adding.

| Subfield | Deep document | Status |
|---|---|---|
| Conceptual metaphor theory | [`subfields/01_conceptual_metaphor_theory/DEEP.md`](subfields/01_conceptual_metaphor_theory/DEEP.md) | done, batch 8 (2026-11-01) |
| Conceptual blending | [`subfields/02_conceptual_blending/DEEP.md`](subfields/02_conceptual_blending/DEEP.md) | done, batch 7 (2026-11-01) |
| Blend network types | [`subfields/03_blend_network_types/DEEP.md`](subfields/03_blend_network_types/DEEP.md) | done, batch 9 (2026-11-09) |
| Computational blending | [`subfields/04_computational_blending/DEEP.md`](subfields/04_computational_blending/DEEP.md) | done, batch 7 (2026-11-01) |
| Mental spaces | [`subfields/05_mental_spaces/DEEP.md`](subfields/05_mental_spaces/DEEP.md) | done, batch 9 (2026-11-09) |
| Frame semantics | [`subfields/06_frame_semantics/DEEP.md`](subfields/06_frame_semantics/DEEP.md) | done, batch 10 (2026-11-17) |
| Force dynamics | [`subfields/07_force_dynamics/DEEP.md`](subfields/07_force_dynamics/DEEP.md) | done, batch 10 (2026-11-17) |
| Prototype theory and categorisation | [`subfields/08_prototype_theory_and_categorisation/DEEP.md`](subfields/08_prototype_theory_and_categorisation/DEEP.md) | done, batch 11a (2026-11-25) |
| Cognitive grammar and construction grammar | [`subfields/09_cognitive_grammar_and_construction_grammar/DEEP.md`](subfields/09_cognitive_grammar_and_construction_grammar/DEEP.md) | done, batch 11b (2026-12-07) |
| Usage-based and connectionist models | [`subfields/10_usage_based_and_connectionist_models/DEEP.md`](subfields/10_usage_based_and_connectionist_models/DEEP.md) | done, batch 11b (2026-12-07) |
| Embodiment and image schemas | [`subfields/11_embodiment_and_image_schemas/DEEP.md`](subfields/11_embodiment_and_image_schemas/DEEP.md) | done, batch 11b (2026-12-07) |

## Dig into next

**1. Conceptual blending as an operator.**
- Can the blending steps be coded: take two inputs, find cross-space matches, project selectively, complete, then run the blend (elaboration) with a check?
- Which network type (single-scope or double-scope) helps in open mode?
- Evidence needed: Wikipedia page [V] lists the steps but not the optimality principles; need Fauconnier and Turner 2002 and the Divago papers, then an A/B at equal tokens, judged by running (G8).

**2. Critics of blending.**
- Gibbs says the theory lacks testable hypotheses; Ritchie says simpler processes explain many blends. Is there any controlled test that blends produce better solutions?
- Evidence needed: the critique papers and computational blending evaluations.

**3. Frame semantics for understanding.**
- Does writing a task as a frame with roles, and listing unfilled roles, help S1?
- Evidence needed: FrameNet frames, a restated-versus-original comparison.

## Does not transfer

Historical word change, grammar facts, embodiment claims, gesture, and the debate on linguistic relativity are about human language. The Wikipedia overview notes that image schemas and usage-based models were barely explained there. Blending examples are hand-picked riddles and phrases, not tests of reasoning gains. SCHEMA O7 already says unaided analogy rarely transfers, so any mapping needs a code check.

## Sources

[V] means the page was actually opened (fetched and read) this session. [M] means seen only in search results or from memory.

1. [V] Cognitive linguistics, Wikipedia https://en.wikipedia.org/wiki/Cognitive_linguistics
2. [V] Conceptual blending, Wikipedia https://en.wikipedia.org/wiki/Conceptual_blending
3. [M] Pereira and Cardoso, Divago; Pereira 2007 book (search results) https://old.cisuc.uc.pt/publication/show/1628
4. [M] Evans, core domains of cognitive linguistics (blog, search result) https://www.vyvevans.net/post/which-core-domains-of-inquiry-currently-define-cognitive-linguistics-how-have-these-domains-evolved
5. [M] Lakoff and Johnson 1980; Fauconnier and Turner 2002; Fillmore, FrameNet (no URL)
