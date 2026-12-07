# Psycholinguistics, language and thought: subfields

This field asks how language and thought affect each other. One branch tests whether the language you speak shapes cognition (linguistic relativity). Another studies how wording changes judgement within one language (framing, question wording). A third studies how sentences are understood. Casasanto divides relativity work into effects of thinking for speaking and effects beyond language use, which he calls Whorfian psychophysics. The current view, per the Wikipedia summary, is that the strong form is rejected and a weaker, domain-specific form has experimental support. For us, wording effects matter most, because a model only reads words.

Marks: (V) = confirmed in a source opened this session; (M) = from memory.

## Subfields

| Subfield | What it studies | Key people or works | Useful for our agent | How |
|---|---|---|---|---|
| Risky-choice framing | Equivalent options described as gains or losses shift choices | Tversky and Kahneman 1981, Asian disease: 72% vs 78% (V via Wikipedia) | High | S1 input hygiene; second wording of a problem |
| Valence framing | "I oppose" vs "I support" changes resistance and certainty | Bizer and Petty 2005; Bizer, Larsen, Petty 2011 (V via Wikipedia) | Med | S1: neutral restatement |
| Moderators of framing | Credible information removes it; load and time pressure change it; weaker in a second language | Druckman 2001; others (V via Wikipedia) | High | Shows when a cleaned prompt is enough |
| Question wording and presupposition | Leading verbs alter recalled facts | Loftus and Palmer 1974 (M) | High | S1 input hygiene |
| Thinking for speaking | Language shapes attention while encoding a message | Slobin 1996 (V via Casasanto); Bowerman (V via Wikipedia) | Low | Background only |
| Whorfian psychophysics | Language effects on non-linguistic tasks: time, space, pitch metaphors | Casasanto 2016, Routledge Handbook of Semantics (V) | Low | Background only |
| Cross-language domains | Colour, space, time, number classifiers, gender, tense | Brown and Lenneberg; Berlin and Kay; Levinson; Lucy; Boroditsky (V via Wikipedia) | Low | Background only; several results failed replication or are contested |
| Language as a tool for relations | Labels and relational words support comparison | Gentner; Lupyan (M) | Med | S2: naming relations |
| Language of thought | Thought as a mental language with structure | Fodor; Fodor and Pylyshyn 1988 (V via SEP) | Low | Background only; SEP entry does not cover wording effects |
| Pragmatics and shallow comprehension | Inferring what is meant; "good enough" processing | Grice; Ferreira (M) | Med | S1: what makes an answer correct |

Corrections from the first draft: the Wolff and Holmes seven-category scheme was from a search snippet and could not be opened (certificate error). Bilingual foreign-language effects are supported only by the Wikipedia framing page statement ("seems to diminish in a non-native language"), so the Keysar citation stays (M).

## Deep research

One folder per subfield in `subfields/`. Read `DEEP.md` first; section 7 is what the agent should take, section 8 the tests. `UNKNOWNS.md` lists what we don't know and must test before adding.

| Subfield | Deep document | Status |
|---|---|---|
| Risky-choice framing | [`subfields/01_risky_choice_framing/DEEP.md`](subfields/01_risky_choice_framing/DEEP.md) | done, batch 6 (2026-10-31) |
| Valence framing | [`subfields/02_valence_framing/DEEP.md`](subfields/02_valence_framing/DEEP.md) | done, batch 8 (2026-11-01) |
| Moderators of framing | [`subfields/03_moderators_of_framing/DEEP.md`](subfields/03_moderators_of_framing/DEEP.md) | done, batch 7 (2026-11-01) |
| Question wording and presupposition | [`subfields/04_question_wording_and_presupposition/DEEP.md`](subfields/04_question_wording_and_presupposition/DEEP.md) | done, batch 5 (2026-10-27) |
| Thinking for speaking | [`subfields/05_thinking_for_speaking/DEEP.md`](subfields/05_thinking_for_speaking/DEEP.md) | done, batch 10 (2026-11-17) |
| Whorfian psychophysics | [`subfields/06_whorfian_psychophysics/DEEP.md`](subfields/06_whorfian_psychophysics/DEEP.md) | done, batch 10 (2026-11-17) |
| Cross-language domains | [`subfields/07_cross_language_domains/DEEP.md`](subfields/07_cross_language_domains/DEEP.md) | done, batch 11a (2026-11-25) |
| Language as a tool for relations | [`subfields/08_language_as_a_tool_for_relations/DEEP.md`](subfields/08_language_as_a_tool_for_relations/DEEP.md) | done, batch 8 (2026-11-01) |
| Language of thought | [`subfields/09_language_of_thought/DEEP.md`](subfields/09_language_of_thought/DEEP.md) | done, batch 11a (2026-11-25) |
| Pragmatics and shallow comprehension | [`subfields/10_pragmatics_and_shallow_comprehension/DEEP.md`](subfields/10_pragmatics_and_shallow_comprehension/DEEP.md) | done, batch 9 (2026-11-09) |

## Dig into next

**1. Framing and wording effects on a model.**
- Questions: Which wording changes (option order, loaded verbs, gain or loss) move a model's answers on our classes? Can code build a neutral second wording and treat disagreement between wordings as an impasse signal (G1)?
- Evidence needed: paired item sets; our paired runs at equal tokens. Wikipedia reports that credible information removes framing in people; test whether it does in models.

**2. Presupposition and suggestive cues.**
- Questions: Does moving a stated guess or leading phrase to a marked block cut anchoring? Which cue types matter most?
- Evidence needed: Loftus-type studies (to be opened); our planted-hint tests.

**3. Pragmatic misreading.**
- Questions: Which misreadings are common (nearby question, missed negation)? Does code-checked restatement catch them?
- Evidence needed: Ferreira on shallow processing (to be opened); our error logs.

## Does not transfer

Claims that speakers of different languages see colour, space or time differently depend on lifetime learning of one language. A model has seen many languages at once. Cross-language effects are modest even in people. Developmental language acquisition and bilingual emotional distance do not apply.

## Sources

[V] = opened this session. [S] = seen in search results only. [M] = from memory. Opened count: 4. The extra searches could not be run (search budget used up).

1. [V] Casasanto 2016, Linguistic relativity (PDF text read): https://casasanto.com/papers/Casasanto_Linguistic_Relativity_Routledge_2016.pdf
2. [V] Wikipedia, Linguistic relativity: https://en.wikipedia.org/wiki/Linguistic_relativity
3. [V] Wikipedia, Framing effect (psychology): https://en.wikipedia.org/wiki/Framing_effect_(psychology)
4. [V] Stanford Encyclopedia, The Language of Thought Hypothesis: https://plato.stanford.edu/entries/language-thought/
5. [S] Wolff and Holmes 2010 (fetch failed): https://sites.socsci.uci.edu/~lpearl/courses/readings/WolffHolmes2010_LinguisticRelativity.pdf
6. [M] Loftus and Palmer 1974; Ferreira, Bailey, Ferraro 2002; Keysar, Hayakawa, An 2012
