# Cognitive grammar and construction grammar: deep document

*Subfield F01.09. Evidence base: evidence_a-d.jsonl (a01-a25, b01-b25, c01-c27, d01-d20), claims.jsonl (K01-K21), critique.md. Status marks follow SCHEMA.md: [E] established, [S] single-source, [C] contested.*

**Honest summary up front.** The evidence is almost all about whether language models know constructions. Almost none of it tests a scaffold step built on construction grammar. No study found tests Langacker's own constructs (construal, profiling) on LLMs. The founding human studies were read only second-hand. So this document gives a firm picture of where models fail, and only proposals for what an agent should do about it.

## 1. What it is

Cognitive grammar and construction grammar treat grammar as pairs of form and meaning. They do not treat it as a rule system separate from meaning.

- A **construction** is a learned pairing of a form with a meaning or function. Size does not matter. It can be a morpheme, a word, an idiom, or a fully abstract frame (a02).
- Examples used in the studies: the ditransitive ("Tom gave Lyn an apple", transfer), caused-motion ("she sneezed the foam off the cappuccino", the object moves), the resultative ("hammered the metal flat"), the comparative correlative ("the more you think, the less it makes sense"), "let alone", "a lovely five days" (the AANN: article, adjective, numeral, noun), and "so ... that" (causal excess).
- The central claim for argument structure (Goldberg 1995, a01): the frame adds meaning the verb does not have. "Sneeze" does not mean "move something", but in the caused-motion frame the sentence says something moved.
- **Cognitive Grammar** (Langacker) is the sister theory. It says grammar is symbolic all the way down. Grammatical choices are choices of construal: how a scene is profiled, which participant is figure (trajector) and which is ground (landmark), and from what perspective. This part was not opened and has no LLM tests (d17).
- **Construction Grammar** (Fillmore, Goldberg, Croft) is the part that has been tested. Constructions form a network with fixed and open slots. Frequent and rare, regular and idiomatic patterns all sit in one inventory.

Why it matters for our agent: an agent reads instructions, problems and tool output. If a model reads the form of a sentence correctly but takes its meaning from the most frequent look-alike pattern, it will answer a different question from the one asked. The evidence says this happens on look-alike constructions (section 3). The open question is whether it happens on real tasks (section 10).

## 2. History and theories in depth

**Founding (1980s to 1995).** Fillmore and colleagues formalised constructions in the 1980s, with phrase-structure-like notation (Fillmore 1988, as described in a03). Langacker built Cognitive Grammar in parallel. Goldberg (1995, a01) made the argument-structure case: the ditransitive, caused-motion and resultative frames carry meaning of their own. Croft and Cruse (2004, a02) give the symbolic view: form (syntax, phonology) paired with function, at every level of size and abstraction. None of these books was read this session.

**Human tests of the frame-carries-meaning claim.**
- Sentence sorting (Bencini and Goldberg 2000, b01/a06). 17 people sorted 16 cards (4 verbs: throw, get, slice, take; 4 constructions: transitive, ditransitive, caused-motion, resultative) into 4 piles by overall meaning. On average the piles were closer to a construction sort than to a verb sort. Two runs differed only in instruction wording and gave significantly different results (d11). One secondary summary says Experiment 2 showed no significant difference between verb and construction sorting (d12). An ACT-R model using formal cues alone also reproduced the sorting, so the result may reflect form, not meaning (d12, unverified).
- Novel denominal verbs (Kaschak and Glenberg 2000, b04). "Tom crutched Lyn an apple" was read as a transfer event more often than "Tom crutched an apple". The frame gave a new word its meaning. No counts seen.
- Jabberwocky priming (Johnson and Goldberg 2013, b05/d13). Nonsense sentences in a construction ("He daxed her the norp") sped lexical decisions on verbs that match the construction meaning (gave, made, put, took). Design: 4 constructions by 3 verb types. Priming was strongest for high-frequency associates, then low-frequency associates, then semantic relatives. No RTs or N recovered.
- Structural priming (Bock and Loebell 1990; Ziegler, Bencini, Goldberg et al. 2019, b06). The rival question is whether priming reflects abstract syntax or whole constructions. Ziegler et al. argue Bock and Loebell did not control lexical overlap.

**Replications across languages and proficiency** (a07, a08, b02, b03, b24, d11, d20).
- Chinese learners (Liang 2002): 46 beginners, 31 intermediate, 33 advanced. Beginners sorted by verb. Advanced learners sorted by construction like natives.
- German natives (Gries and Wulff 2005): N = 22, construction sort.
- German natives (Kirsch 2019): N = 40, mostly verb sorts. Kirsch suspected carry-over from an earlier experiment the participants did.
- Spanish natives (Vazquez 2004): N = 16, split about evenly.
- Italian learners (Baicchi and Della Putta 2019): B1 N = 15, B2 N = 10, construction-leaning, with a proficiency trend.
- Stimuli were changed across languages (some constructions swapped because no equivalent exists, d20), so typology cannot be blamed or credited.
- Italian coercion study (Busso et al. 2021, d14): N = 39 (13 per group), construction-associated targets were recognised faster than verb-associated ones, except for the low-coercibility ditransitive. A German Jabberwocky study reportedly found no priming (d13, second-hand).

**Computational construction grammar.** Fluid Construction Grammar (FCG; Beuls and Van Eecke 2023, a03-a05; PyFCG, Van Eecke and Beuls 2025, c27). Comprehension is a branching search: constructions are applied to a transient structure until form and meaning match. Agents also learn constructions in grounded language games, and grammatical categories emerge as networks linking slots to fillers. No benchmark against LLMs exists.

**Construction grammar meets neural models (2020 to 2026).**
- Probing: CxGBERT (Tayyar Madabushi et al. 2020, a16/a17/c19), Li et al. 2022 (sorting and Jabberwocky in encoders), CxLM on Chinese (Tseng et al. 2022, b12).
- Position paper (Weissweiler et al. 2023, a24/c22): earlier probing did not test whole constructions with open slots, and probed constructions are the famous ones with strong meanings, so results are biased.
- Meaning tests: comparative correlative (Weissweiler et al. 2022), caused-motion (Weissweiler 2024), "so ... that" (Zhou et al. 2024), the CxNLI family (Scivetti et al. 2025; Mackintosh et al. 2025).
- Learnability: AANN (Mahowald 2023; Misra and Mahowald 2024), BabyLM constructions (Rozner et al. 2025).
- Theory turn: Weissweiler, Mahowald and Goldberg (2025, c26) argue that failures to follow strict rules may be a feature of a construction network, not a defect. Position paper, no data.
- Cross-linguistic: CALQUE and "constructional bleeding" (Nakai et al. 2026, c25/d15).

**Competing accounts.** (1) Form-only syntax with meaning supplied by words, versus form-meaning constructions (priming debate, b06). (2) Derivational rules versus analogy to frequent neighbours (the AANN results are compatible with both, c16). (3) Whether affinity (word co-occurrence strength) is evidence for a construction. Rozner et al. say it is neither necessary nor sufficient (d09).

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| People sort by construction more than by verb (English) | N = 17, 16 cards, 4 verbs x 4 constructions; two runs differed significantly by instruction wording alone | Bencini and Goldberg 2000 (b01, d11; second-hand) | [C] |
| German natives mostly sort by verb; Spanish split | German N = 40; Spanish N = 16 | Kirsch 2019; Vazquez 2004 (b03; second-hand) | [C] |
| Learners sort by construction only when proficient | Chinese: 46 beginner, 31 intermediate, 33 advanced; Italian B1 15, B2 10 | Liang 2002; Baicchi and Della Putta 2019 (b02; second-hand) | [S] |
| Smallest LM sorts by verb; larger LMs by construction | only 1M-word MiniBERTa prefers verbs; 10M words and up prefer constructions; p < .001 | Li et al. 2022 (a12, b07) | [S] |
| Nonsense verb in a frame moves toward the construction's verb | congruent distance lower, p < .001, high and low frequency verbs; low-frequency result less consistent | Li et al. 2022 (a13, b08) | [S] |
| Verb bias in the dative is gradient; transformers track it | 50K judgments, 5K pairs, 200 verbs; best Spearman r = 0.73 (larger GPT-2); preregistered | Hawkins et al. 2020 (a15) | [S] |
| BERT sees whether two sentences share a construction | 85.8 at 500 probe examples, 87.1 at 1,000, 89.3 at 5,000, 64.1 at 100; 93.5 full; frozen BERT 69.1; GloVe baseline 62.4 | Tayyar Madabushi et al. 2020 (c19, critique correction) | [S] |
| Specific constructions easier than general | 2-50 sentences about 93 to 95; over 10,000 sentences about 72.5 (bin values approximate) | same (a17, c20) | [S] |
| Construction-grouped pretraining does not help GLUE/SQuAD | CxGBERT never beat its clone; max of 5 runs; 500k steps | same (a16) | [S] |
| Comparative correlative: form easy, meaning at chance | syntax probe 80%+ from middle layers (9,710 positive, 533 negative C4 sentences); meaning about 50% for BERT, RoBERTa, DeBERTa even after 3 calibrations; DeBERTa-base flipped 99.66% of decisions when only the adjective changed | Weissweiler et al. 2022 (a18, b09, c08, c09) | [E] for 2022 encoders |
| "so ... that" look-alikes: models fail | CEC accuracy under 10%, AAP/EAP about 90% (GPT-4, Llama 2); trained probes 79.3 / 86.5 / 68.5 (GPT / Llama / Llama-adj) CEC vs EAP | Zhou et al. 2024 (c10) | [S] |
| Same, prompt wording swings results | GPT-3.5 direction-of-causality 4.55 to 74.46 by prompt; causality tasks 4% to 66%; Llama 2 says "causal" for over 90% in some prompts | Zhou et al. 2024 (c11, d06) | [S] |
| Untrained affinity separates "so ... that" types | threshold 0.78: 272/277 = 98.2%; any threshold 0.6 to 0.9 similar; 100% of EAP/AAP, 5 CEC misses; labels corrected after review (11 of 277 looked wrong; 3 mislabelled, 3 invalid) | Rozner et al. 2025 (b21, c12, d10) | [S] |
| Affinity generalises (with limits) | 5 of 6 partly fixed constructions; CC slot 95 of 99 at 100%; NPN 244 of 400 GPT-4 sentences rated 4; idioms AUC 0.71 | Rozner et al. 2025 (d08, d09) | [S] |
| Caused-motion with non-motion verbs | 765 sentences; Mixtral 8x7b-Instruct 69.75%, GPT-4 57.07%, GPT-3.5 43.20%, Gemini Pro 43.43%, Llama2 7b chat 21.93% (YY metric); Llama 2 13b chat 5.59% vs 53.00% base | Weissweiler 2024 (b17, c23) | [S] |
| Easy constructional NLI: top models near human | Exp 1, 435 items, 8 constructions, human 0.90: GPT-3.5 0.60, GPT-4o 0.88, o1 0.90, Llama3-8B 0.59, 70B 0.74 | Scivetti et al. 2025 (c01) | [E] |
| Same-form different-meaning (Distinction): large drop | Exp 2, 99 triples, human 0.83: GPT-3.5 0.26, GPT-4o 0.58, o1 0.46, Llama3-8B 0.38, 70B 0.52; chance about 0.33; Bayes factors for a drop: humans 4.31, Llama 2,684, GPT-4o 3.6e8, o1 8.2e16 | Scivetti et al. 2025 (c02, b20) | [E] |
| Targeted examples help easy items only | Exp 1 3-shot CxNLI: GPT-3.5 0.60 to 0.79, GPT-4o 0.88 to 0.96, Llama3-70B 0.74 to 0.91; 3-shot SNLI no gain. Exp 2 GPT-4o 0.58 to 0.57 | Scivetti et al. 2025 (c03, b19) | [E] |
| CoT lowers distinction accuracy | GPT-4o 0.43 to 0.46 vs 0.53 to 0.58; GPT-3.5 0.28 to 0.35; Exp 1 unchanged (GPT-4o 0.89 to 0.92) | Scivetti et al. 2025 appendix (c04, d02) | [S] |
| Adversarial split lowers accuracy | GPT-4o 88% naturalistic vs 64% adversarial (24 points); 80K templated sentences, 8 constructions | Mackintosh et al. 2025 (c06) | [S] |
| Fine-tuning does not fix distinction | Llama-3.1-8B CxN-NLI 57 to 66, distinction 33 to 39 (33 = chance); Mistral-8B 49 to 63, +1 on distinction; GPT-4o 3-shot 88 to 91, +1 on distinction | Mackintosh et al. 2025 (c07, d05) | [E] (two papers agree on ICL) |
| Rare AANN learned by analogy | accuracy 70% full corpus (chance 20%); 47% with all 2,448 AANNs removed (27 points above chance); related-pattern removal cuts unseen AANN likelihood by 36.5%; Llama-2-7B 83%, GPT-2 XL 78%, 4-gram 41%; AANN is 0.02% of utterances | Misra and Mahowald 2024 (a20, a21, b14) | [S] |
| GPT-3 AANN ratings match crowd | CoLA dev accuracy 84%, MCC 0.63 (human 86%, 0.697); one literature claim (adjective order) did not replicate: humans beta -.513, p > .05; GPT-3 beta .04, p < .01 | Mahowald 2023 (a19, c17, c18) | [E] for form; one claim failed in humans |
| BabyLM models learn constructions unevenly | GPT-BERT100M CEC 93.5, conative 94.7, CC slot 99.7; let-alone 52.2, much-less 62.3; 10M-word models near zero on let-alone and much-less; idiom AUC 55.3 | Rozner et al. 2025b (c14, c15) | [S] (table layout partly garbled) |
| Constructional bleeding | 39 models, 7 languages, 5,583 pairs; English-centric models fail less in English (Wald t, p = 3.05e-10); probability preference only | Nakai et al. 2026 (c25, d15) | [S] |
| LLM-in-the-loop corpus building | prompt 12 precision 83.75 / recall 50.37; prompt 17 (with GPT-4) 90.09 / 81.96; 127,955-sentence corpus | Weissweiler 2024 (b18, c24) | [S] |

## 4. Mechanisms and models

Each mechanism below is written so it can be built.

**4.1 Construction as a typed template.** A construction = (form pattern with slots, meaning template, slot constraints). Example: `[SUBJ V OBJ1 OBJ2]` means "SUBJ causes OBJ1 to receive OBJ2". Comprehension: match the form, instantiate the meaning template, check slot constraints. FCG implements this as search (a04): keep a transient structure, apply any construction whose form side matches, add its meaning side, repeat until all form is covered and meaning is a connected graph. PyFCG (c27) exposes this as a grammar object plus a `comprehend` call that returns a meaning graph. Cost: a hand-built or corpus-learned inventory. No evidence it beats an LLM.

**4.2 Frame-supplied meaning (the coercion mechanism).** If a verb lacks the meaning a frame needs, the frame supplies it ("sneezed the foam off"). Implementation as a check: replace the verb with a prototypical verb of the frame ("blew") and see whether the model's reading stays the same. The Weissweiler 2024 YY metric does exactly this: a model is correct only if it answers "yes, the object moves" for both versions (c23). This is a ready consistency test that code can run.

**4.3 Distinction of look-alikes.** When two constructions share a form, code lists the candidates and a model must pick by cues (state vs caused result, who is described). Failure is a bias toward the more entrenched meaning (K17, d03). A test needs triples: premise, hypothesis that fits one reading, hypothesis that fits the other (CxNLI-Distinction, 99 triples).

**4.4 Affinity score (untrained probe).** For a slot word w in context c, mask w and read the masked LM's probability of w given c. Rozner's global affinity is that probability normalised for the context (c12). Pick a threshold on a dev split (0.78 for "so" in causal excess). Needs masked-LM logits. A chat-API agent cannot run this directly (d08-d10 limits). It could be run by tool code on a small local encoder.

**4.5 Probe training.** BERT hidden states plus a linear or perceptron probe, trained on 500 labelled pairs, reach about 86% for same-construction detection (c19). Constructional information is linearly present in internal layers, not in the frozen output.

**4.6 Learning rare constructions by analogy.** The model learns AANN from related frequent patterns ("a few days", measure noun plural with singular verb). Counts in BabyLM: AANN 2,448; "a few/couple/dozen NNS" 55,373; measure NNS with singular verbs 62,744; article balance 571,874 (a21). Ablating the related patterns cut unseen-AANN likelihood by 36.5%; random removal of equal text hurt far less. Variable slot fillers improved generalisation (b15). Design lesson for prompts: show varied neighbours, not repeated copies.

**4.7 Sorting test for models.** Embed 16 sentences (4 verbs x 4 constructions, no lexical overlap between same-construction sentences), cluster agglomeratively into 4 groups, compare to a construction sort vs a verb sort (a12). Cheap, but it measures embeddings, not behaviour.

**4.8 Cost-aware LLM-in-the-loop labelling.** Dependency parse finds candidates, a cheap LLM prompt filters, humans check (b18). Choose the prompt by the ratio of human cost to API cost. At very low human cost the simplest prompt wins; precision matters as human cost rises.

**4.9 Slot-uncertainty signal.** Tseng et al. 2022 found negative log-likelihood is higher for variable than fixed slots (b12). Uncertainty at an open slot is a measurable cue for where a reading may be unstable.

## 5. What holds up

**Holds up well.**
- Models detect construction form easily: 80% or better for the comparative correlative from middle layers (c08); about 86% for same-construction detection with 500 examples (c19).
- Large chat models read easy, hand-written constructional items near human level (GPT-4o 0.88, o1 0.90 vs human 0.90, c01).
- Fine-tuning and in-context examples help easy items and do not move the distinction items (two papers: Scivetti and Mackintosh; Llama-3.1-8B 33 to 39 at chance 33; GPT-4o +1; d05).
- Failure is a bias toward the entrenched reading (K17), seen in two papers.

**Replications and failures.**
- The human sorting result is not uniform. English natives and German learners favour constructions. German natives (N = 40) mostly sorted by verb. Spanish (N = 16) split. Cause not settled: instruction wording changed the English result in two runs of the original; Kirsch blamed an earlier experiment; no pre-registered replication found (K09, [C]).
- One literature claim in the AANN work failed in humans (adjective order, Mahowald 2023). "Ground truth" from the linguistics literature can be weak.
- Zhou et al. (2024) reported trained probes at 68 to 87% on causal excess. Rozner et al. (2025) got 98.2% with an untrained score. The earlier "failure" was at least partly a method failure. The 98.2% rests on labels corrected after review, and Zhou's method was not rerun, so the comparison is not like for like (d10).
- Weissweiler 2022 (encoders at chance on comparative correlative meaning) coexists with Rozner 2025 (the same construction's slot follows category constraints almost perfectly: 95 of 99 at 100%). Form-level success and meaning-level failure sit together.
- CxGBERT: pretraining on construction-grouped text gave no GLUE gain.

**Moderators.**
- Human: proficiency, instruction wording, task order, language, stimulus set (b24, d20).
- Model: training data size (1M words vs 10M and up), construction frequency in training data, whether the construction's form is shared with a more frequent one, prompt wording (swings of tens of points, d06), adversarial vs natural items (88 to 64), whether the verb is a prototypical motion verb (caused-motion).
- Let-alone vs much-less in BabyLM: same model, very different success. Much-less is non-constructional in most of its uses in the data (about 13% constructional, c15).

**Interventions.**
- Worked: 3-shot targeted constructional NLI examples on easy items (+19 points for GPT-3.5, +8 GPT-4o, +17 Llama3-70B). Staged cheap filter then check for corpus building (b18).
- Did not work: generic SNLI examples (0.59 vs 0.60); CoT on distinction (GPT-4o 0.58 to 0.43-0.46); fine-tuning on distinction (+6 points on Llama-3.1-8B from a chance floor; +1 Mistral); instruction tuning on caused-motion (Llama 2 13b chat 5.59% vs 53.00% base); calibration of comparative correlative (stayed near 50%); construction-grouped pretraining.

**Weak points of this evidence base** (from critique.md).
- Founding human studies read second-hand, no exact effect sizes.
- Langacker's work and Goldberg 1995 and Croft not opened.
- Items are hand-written or templated, and constructions are famous ones, so scores may over- or under-state general skill.
- CoT harm comes from one paper's appendix, single run at temperature 0, no confidence intervals.
- o1 ran on an unstated subset in two settings only (d01).
- No 2026 frontier model score on CxNLI-Distinction was found (d16, d19).

## 6. Language models

**Trend by model era.**
- 2020 encoders (BERT): form linearly accessible (about 86% on same-construction with 500 examples), no benefit from construction-aware pretraining.
- 2022 encoders (BERT, RoBERTa, DeBERTa): comparative correlative form 80%+, meaning at chance about 50%, DeBERTa-base answer flipped on 99.66% of items by an adjective swap. Strong vocabulary and recency bias.
- 2023 GPT-3: acceptability ratings of AANN match crowd (84% on CoLA-calibrated prompt).
- 2024 chat models: caused-motion with non-motion verbs, best 69.75% (Mixtral 8x7b-Instruct), GPT-4 57.07%. "so ... that" under 10% on causal excess. Prompt wording swings accuracy by tens of points.
- 2025 GPT-4o, o1: easy items 0.88 and 0.90, distinction 0.58 and 0.46 (human 0.83). Adversarial split 88 vs 64.
- 2026: no frontier score found. CALQUE tests 39 models on cross-language constructional transfer, with a probability metric only.

**What changed performance, by how much.**
- Model scale and capability on easy items: GPT-3.5 0.60, Llama3-70B 0.74, GPT-4o 0.88 (Exp 1).
- Targeted 3-shot examples on easy items: +0.08 to +0.19.
- Same examples on distinction: -0.01 to -0.02 (GPT-4o 0.58 to 0.57; Llama3-70B 0.52 to 0.50).
- Plain CoT on distinction: about -0.10 to -0.15 for GPT-4o.
- Reasoning model (o1) on distinction: 0.46, within a few points of GPT-4o. This is not shown to be a reasoning effect (K16).
- Fine-tuning small models on construction NLI: +9 to +14 on in-distribution, +1 to +6 on distinction.
- Training data for small LMs: 10M words suffice to move from verb sorting to construction sorting (Li).
- Prompt wording: GPT-3.5 4.55 to 74.46 on one causality-direction task.

**Behaviours that matter for an agent.**
- Models lean toward "entailment" or "yes" for any sentence in the so-that tasks (Llama 2 said "causal" for over 90% of sentences in some prompts).
- Entrenchment bias: a depictive read as a resultative (state read as caused outcome). Example of an error: "X, let alone Y" read as "Y easier to accept" (gold: contradiction, c05).
- Weakest constructions in Exp 1 for GPT-4o: let-alone and comparative correlative (minimum 88%). GPT-3.5: 92% on conative at best, 67% on let-alone at worst.
- Models know more than prompts reveal. The untrained affinity score beat prompts and trained probes on causal excess (K06, [S]).
- Rare constructions are acquired from related frequent ones, so a rare frame in a familiar family is safer than a truly new frame.
- Small models of 1M words behave like beginner learners and sort by verb.

**Hand-offs to other subfields.** Usage-based and connectionist models (subfield 10), embodiment and image schemas (11), and frame semantics (06) are covered elsewhere in the series. Not covered here.

## 7. What our agent should take

Honest framing: the only measured prompt-level facts are negative or neutral (CoT hurt, examples do not transfer). Everything that would be a new scaffold step is a proposal. SCHEMA section 4b says not to add a construction operator, and nothing here overturns that.

### Add now (established)

Nothing here justifies a new schema element. The following use existing parts only.

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| When an unusual phrasing is read as the usual meaning, check against a held-out paraphrase (G3). Do not use model agreement as the check. | G3, G4 | [E] for the failure; the check is existing practice | K02, K17; c02, d03, d05 |
| Do not use plain "think step by step" as a fix for look-alike constructions. Short-thinking default stays. | G11 | [S] CoT lowered GPT-4o 0.58 to 0.43-0.46; consistent with G11 | K03; c04, d02 |
| Do not expect in-context examples or a memory of solved construction pairs to transfer to unseen distinction pairs. Memory may help easy items only. | memory | [E] two papers | K04; c03, c07, d05 |
| Use human crowd ratings, not textbook claims, as ground truth when checking grammar-style judgments. | G3 | [E] | K10; c18 |
| A reported model failure can be a probe or prompt failure. Confirm with a second method before acting. | G2 | [E] on this folder's evidence (Zhou vs Rozner; prompt swings up to 70 points) | K06, K16; b25, d06, d10 |
| Keep SCHEMA 4b closed: no construction inventory, no construction operator. | 4b | [S] CxGBERT showed no downstream gain | K11, K20; a16 |

### Test first (all candidates, none established)

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| A "name candidate readings, state each one's meaning, then choose with the cues" step at S1 or S2, used only when the S0 gate flags unusual phrasing. | S1/S2, O3 | [S] untested | K13, K19; d19 |
| A frame-substitution consistency check on odd phrasing: replace the verb by a prototypical verb of the frame, compare readings (the YY test). Code runs it. | S1, G3 | [S] | K05; b17, c23 |
| Graded rather than binary judgments on alternations (dative-type). | S1 | [S] | K12; a15 |
| Provide varied neighbouring frames, not repeated copies, when a rare frame must be used or understood. | S2 | [S] | K07; a21, b15 |
| Token-probability evidence from a local masked LM as a diagnostic on hard pairs. | S8 | [S], low relevance to an API-only agent | K06, K18; c12, d08 |
| Constructional bleeding check for non-English output. | G4 | [S] | K14; c25 |
| Construal and profiling checks (perspective in passives, figure-ground). | none | no evidence | K20; d17 |

## 8. Concrete tests on our bench

All arms at equal total tokens (count setup and thinking). Report confidence intervals. With 99 items, a 10-point gap near 0.5 accuracy is only about 1.4 standard errors for independent samples, so use repeated runs (at least 5 seeds) and McNemar tests on paired items.

1. **Frontier baseline on CxNLI-Distinction.** Item type: 99 NLI triples (depictive vs resultative and four more pairs). Arms: direct answer; plain CoT; direct with 3 targeted examples. Metric: accuracy vs human 0.83, per construction pair. Expected: direct about 0.5 to 0.6; CoT equal or lower; examples flat. Answers gap 1.
2. **Candidate-readings step.** Items: the 99 plus the CxNLI Exp 1 set (435) to guard against harm on easy items. Arms: direct; CoT; "list the constructions this form could be, state each one's meaning, choose" (matched token budget). Metric: accuracy on distinction, and accuracy change on Exp 1. Expected: gain 0 to +10 on distinction; no loss on Exp 1. If gain is under +5, drop.
3. **Prompt-wording variance.** Items: the 99. Arms: 5 paraphrases of the instruction, one reasoning and one non-reasoning model. Metric: range and standard deviation of accuracy. Expected: large spread if Zhou 2024 transfers; settles whether the o1 drop is real (K16).
4. **Frame-substitution check on caused-motion.** Items: a 100-item sample of the 765 sentences (Weissweiler 2024). Arms: direct yes/no on "is the object moving"; direct plus verb-swap consistency check (code compares answers); CoT. Metric: YY accuracy. Expected: 57 to 70% direct for 2024 models; a modern model probably higher; the check should flag disagreement cases.
5. **Entrenchment bias probe.** Items: distinction items where the rare reading is correct. Arms: baseline vs the candidate-readings step. Metric: share of errors matching the frequent reading (K17). Expected: most errors are frequent-reading errors; the step lowers that share.
6. **Memory transfer test.** Items: solved construction pairs stored in memory, tested on unseen pairs from the same and other families. Arms: no memory; 3 solved pairs; 3 solved pairs with rule text. Metric: held-out distinction accuracy. Expected: no gain (K04). A positive result would be a surprise.
7. **Graded alternation judgments.** Items: dative alternation pairs with human verb bias (Hawkins 2020 data, 200 verbs). Arms: binary choice vs graded 1 to 7 rating. Metric: Spearman correlation with human. Expected: graded closer to 0.73.
8. **Real-task misreading audit.** Items: 50 instructions or short legal or clinical clauses with a depictive/resultative-type ambiguity. Arms: plain vs candidate-readings step. Metric: task answer correct, judged by humans. Expected: unknown; the only test of real-task value (gap 7).

## 9. What does not transfer, and why

- **Human sorting and priming results.** They show people read meaning from frames. Our agent is a model; the model-side tests (embedding sorts) measure representations, not behaviour. The human evidence is also mixed (German natives).
- **Construction-aware pretraining (CxGBERT).** We do not train. It also gave no GLUE gain.
- **Affinity probes.** Need masked-LM logits. A chat API agent has none. At most a side diagnostic with a local encoder.
- **BabyLM learning curves, AANN counterfactual training.** These are about learning from scratch with 100M words. Our agent uses a fixed model.
- **Fluid Construction Grammar.** A symbolic grammar for hand-built inventories. No benchmark, no open-text evidence. The idea of search over analyses is sound, but no data shows it beats a model reading directly.
- **Fine-tuning gains.** Not available to a scaffold and did not help distinction.
- **Langacker's construal and profiling.** No LLM test exists, so nothing to transfer.
- **Constructional bleeding.** Measured by probability preference; says nothing about our agent's output unless it writes other languages.
- **NLI scores as task value.** All numbers are on NLI items written for the test. They do not show real-task harm (d18).
- **o1 as a "reasoning models are worse" finding.** o1 ran on a subset in two settings only (d01); do not treat it as a finding.

## 10. Open questions

1. How do 2026 frontier models score on CxNLI-Distinction, and does extended thinking close the 0.58/0.46 vs 0.83 gap? (No score found; Scivetti 2026 and Oba and Sugawara 2026 CxMP exist and were not opened, d16.)
2. Does a structured "name candidate constructions, state meaning, then choose" step help at equal tokens when plain CoT hurt?
3. What are the exact effect sizes and Ns of Bencini and Goldberg 2000, Kaschak and Glenberg 2000, Johnson and Goldberg 2013 (primary papers returned 403)?
4. Why did German natives sort by verb: instructions, typology, or prior experiment? Is there a pre-registered replication?
5. Does the untrained affinity measure work with an API-only model (for example from top-k logprobs)?
6. Do construal, profiling and perspective distinctions have any LLM test?
7. Does constructional misreading cause errors in real instructions, legal or clinical text?
8. Is the o1 drop a reasoning-model effect, a subset effect, or prompt sensitivity?
9. Does constructional bleeding hurt non-English agent output at a measurable rate?
10. Does the 98.2% affinity result survive without post-hoc label correction?
11. Do corpus frequency counts of the entrenched vs rare reading explain distinction failure? None were reported.

## 11. Sources

[V] = opened and read (this session or the earlier run). [M] = snippet or second-hand only.

- [M] Goldberg (1995) Constructions: A Construction Grammar Approach to Argument Structure. https://press.uchicago.edu/ucp/books/book/chicago/C/bo3683633.html
- [M] Croft and Cruse (2004) Cognitive Linguistics (via Tayyar Madabushi 2020). https://arxiv.org/abs/2011.04134
- [V] Beuls and Van Eecke (2023) Construction Grammar and Artificial Intelligence. https://arxiv.org/abs/2309.00135
- [V] Van Eecke and Beuls (2025) PyFCG: Fluid Construction Grammar in Python. https://arxiv.org/abs/2505.12920
- [M] Bencini and Goldberg (2000) J Mem Lang 43(4):640-651. https://doi.org/10.1006/JMLA.2000.2757 (summaries only; 403)
- [M] Gries and Wulff (2005); Liang (2002); Kirsch (2019); Vazquez (2004); Baicchi and Della Putta (2019), via Li et al. 2022. https://aclanthology.org/2022.acl-long.512/
- [M] Kaschak and Glenberg (2000) Constructing meaning, via Li et al. 2022. https://arxiv.org/abs/2202.12246
- [M] Johnson and Goldberg (2013) Lang Cogn Process 28(10). https://collaborate.princeton.edu/en/publications/evidence-for-automatic-accessing-of-constructional-meaning-jabber/
- [M] Bock and Loebell (1990); Ziegler et al. (2019), via Li et al. 2022. https://arxiv.org/abs/2202.12246
- [V] Busso et al. (2021) Constructional associations trump lexical associations in processing valency coercion. https://pure-oai.bham.ac.uk/ws/portalfiles/portal/177028839/10.1515_cog_2020_0050.pdf
- [V] Li, Zhu, Thomas, Rudzicz and Xu (2022) Neural reality of argument structure constructions. https://arxiv.org/abs/2202.12246
- [V] Hawkins, Yamakoshi, Griffiths and Goldberg (2020) Investigating representations of verb bias in neural language models. https://arxiv.org/abs/2010.02375
- [V] Tayyar Madabushi, Romain, Divjak and Milin (2020) CxGBERT: BERT meets Construction Grammar. https://arxiv.org/abs/2011.04134
- [V] Weissweiler, Hofmann, Koksal and Schutze (2022) The better your syntax, the better your semantics? https://arxiv.org/abs/2210.13181
- [V] Mahowald (2023) A discerning several thousand judgments: GPT-3 rates the article + adjective + numeral + noun construction. https://arxiv.org/abs/2301.12564
- [V] Weissweiler, He, Otani, Mortensen, Levin and Schutze (2023) Construction Grammar provides unique insight into neural language models. https://arxiv.org/abs/2302.02178
- [M] Tseng et al. (2022) CxLM, via Weissweiler et al. 2023. https://arxiv.org/abs/2302.02178
- [V] Tayyar Madabushi, Romain, Milin and Divjak (2024) Construction Grammar and Language Models. https://arxiv.org/abs/2308.13315
- [V] Weissweiler, Koksal and Schutze (2024) Hybrid human-LLM corpus construction and LLM evaluation for rare linguistic phenomena. https://arxiv.org/abs/2403.06965
- [V] Zhou, Weissweiler, He, Schutze, Mortensen and Levin (2024) Constructions are so difficult that even large language models get them wrong. https://arxiv.org/abs/2403.17760
- [V] Misra and Mahowald (2024) Language models learn rare phenomena from less rare phenomena: the case of the missing AANNs. https://arxiv.org/abs/2403.19827
- [V] Scivetti et al. (2025) Beyond memorization: assessing semantic generalization in LLMs using phrasal constructions. https://arxiv.org/abs/2501.04661
- [V] Weissweiler, Mahowald and Goldberg (2025) Linguistic generalizations are not rules. https://arxiv.org/abs/2502.13195
- [V] Rozner, Weissweiler, Mahowald and Shain (2025) Constructions are revealed in word distributions. https://arxiv.org/abs/2503.06048
- [V] Rozner, Weissweiler and Shain (2025) BabyLM's first constructions. https://arxiv.org/abs/2506.02147
- [V] Mackintosh, Tayyar Madabushi and Bonial (2025) Evaluating CxG generalisation in LLMs. https://arxiv.org/abs/2509.16422
- [V] Nakai et al. (2026) I play of the cello: evaluating constructional bleeding (CALQUE). https://arxiv.org/abs/2611.10266
- [V] Pith machine review of Scivetti et al. 2025 (prompts to check only). https://pith.science/paper/2501.04661
- [M] Scivetti et al. (2026) published version and Oba and Sugawara (2026) CxMP, cited in CALQUE, not located. https://arxiv.org/pdf/2611.10266

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 5 established claims: 3 confirmed as written, 2 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **F01.09-K01** (reworded: the sources support less). Probe numbers check out (BERT about 89 to 93.5 percent same-construction; CC syntax 80 percent or better, semantics at chance for BERT/RoBERTa/DeBERTa), but 'not their meaning when the construction is rare' is contradicted by Scivetti et al.: GPT-4o 0.88 and o1 0.90 vs human 0.90 on rare-but-transparent constructions; failures are for syntactically identical constructions and the schematic comparative correlative in small encoders. Corrected claim: BERT-type models pick up the form of constructions easily (same-construction probe about 89 to 93 percent; comparative-correlative syntax probe 80 percent or better) but BERT, RoBERTa and DeBERTa show no above-chance grasp of the comparative correlative's meaning, and LLMs fail to separate constructions that share a form but differ in meaning (GPT-4o 0.58, o1 0.46 vs human 0.83), whereas GPT-4o and o1 interpret rare but transparent constructions near human level (0.88 and 0.90 vs 0.90).
- **F01.09-K17** (now single-source: the sources are not independent). Both papers share author Tayyar Madabushi (same lab, the second a follow-up built on the first); the 'bias toward the entrenched meaning' is the authors' interpretation (the first paper says results 'suggest' a bias; the follow-up lists several error types incl. ignoring scalar/negation cues), not a direct measurement excluding noise.
- **F01.09-K10** (now single-source: only one opened source, code check).
