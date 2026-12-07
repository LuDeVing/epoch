# Embodiment and image schemas: deep document

*Subfield F01.11. Sources: evidence_a-d.jsonl (ids a01-a28, b01-b30, c01-c25, d01-d17), claims.jsonl (K01-K25), critique.md. [V] = page or PDF text opened, [M] = snippet or secondary report only. Written 2026-12-07.*

**Bottom line.** Embodiment is a theory of human meaning. Its behavioural tests mostly replicate poorly or give small effects. LLMs reproduce many human schema ratings without a body. No study shows that an image-schema step makes an LLM agent reason better at equal cost. The one positive result (Embodied-LM) is confounded by a solver. Nothing here earns a place in SCHEMA.md now. One cheap ablation could decide the only live hook.

## 1. What it is

Embodied cognition says concepts are built from bodily experience: moving, balancing, containing, pushing, seeing. Meaning is not only abstract symbols.

- **Image schema.** A small recurring pattern of bodily experience that structures thought. Examples: CONTAINER (in/out), PATH (source, route, goal), FORCE, BALANCE, VERTICALITY, CENTER-PERIPHERY, LINKAGE, SUPPORT. Founding works: Lakoff and Johnson (1980), Johnson (1987). Both are books; we did not open them.
- **Conceptual metaphor.** Abstract ideas are understood through bodily domains: "prices rose", "a heated argument", "crime is a beast". Claimed to shape reasoning, not only wording.
- **Simulation.** Understanding a sentence reactivates sensory and motor states (Barsalou 1999 [a01, V abstract only]).
- **Grounding.** Whether symbols need a link to the world (Harnad 1990; Bender and Koller 2020; Bisk et al. 2020 [a15, a28]). LLMs make this partly testable.

Why it matters: our schema has no embodiment element. This document checks whether it should have one: an image-schema representation (S2/O6), a metaphor frame, or a perceptual-detail prompt.

## 2. History and theories in depth

**Founding (1980-1999).** Lakoff and Johnson argue metaphor structures thought. Johnson names image schemas as the pre-conceptual bodily patterns under metaphors. Barsalou (1999) [a01] gives the cognitive-science version: knowledge stored as partial reactivations of sensory-motor states, with simulators that generate simulations from a frame. Glenberg and Kaschak (2002) report the action-sentence compatibility effect (ACE): 155 ms (Exp 1, n=35) and 170 ms (Exp 2a), about 9% of RT [b12].

**Early human tests.** Gibbs et al. (1994) [a03, M]: 27 people rated how related 32 uses of "stand" are to five schemas (BALANCE, VERTICALITY, CENTER-PERIPHERY, RESISTANCE, LINKAGE), 7-point scale. Beitel, Gibbs and Sanders (2001) [a04, M]: same for "on" with five schemas, n=24. Richardson, Spivey, Barsalou and McRae (2001/2003) [a05, M]: 173 people picked an arrow (left, right, up, down) for each verb; choices followed horizontal or vertical axes even for abstract verbs. Stanfield and Zwaan (2001): implied orientation speeds picture verification, 44 ms, d=.13 [b01]. Thibodeau and Boroditsky (2011): "crime is a beast" vs "a virus" shifted policy preference [b05]. The 1994, 2001 and 2003 numbers were read only through Wicke and Wachowiak (2024); original instructions are not published [a20].

**Definition fights.** Mandler and Pagan Canovas (2014) [a02, V abstract] say three things were wrongly all called image schemas: (1) spatial primitives (infant building blocks); (2) image schemas proper (simple spatial stories built from primitives); (3) schematic integrations adding force, emotion and non-spatial parts. The label has no agreed list or test. That blocks engineering use.

**Weak vs strong embodiment.** Strong: concepts are sensorimotor simulations. Weak: sensorimotor information is available and used, but the core is abstract. Neural evidence fits weak: activation falls literal > metaphor > idiom > abstract (Desai 2022 [b17, b18]).

**Replication era (2012-2026).** Zwaan and Pecher (2012) re-ran three simulation effects in six experiments [b01-b04]. Steen et al. (2014) and Christmann and Goehring (2016) re-ran beast/virus [b07-b09]. Morey et al. (2022) ran an 18-lab ACE test [b12, b13]. Huang and Tse (2015) tested up-is-good [b10, b11]. Winter et al. (2022) meta-analysed ACE [a10]. Liu and Lupyan (2026) reviewed cross-domain mappings [b20, b21].

**LLM era (2020-2026).** Bisk et al. (2020) argue meaning needs experience [a15]. LLMs were then used as subjects: Marjieh et al. (2023) on perceptual similarity [a16, a17]; Wicke and Wachowiak (2024) on schema ratings [a18-a20, c01-c04]; Xu et al. (2025) on sensorimotor norms [a22-a24, b27-b29, c05-c07]; Chen et al. (2026) and Chlapanis et al. (2026) [b24-b26, c17]; Jones, Trott and Bergen (2024) on implied-feature effects [d01-d04]. A few papers use schemas as an agent design device: Olivier and Bouraoui (2025) [a25, b22, b23, c12-c14].

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| ACE original | 155 ms Exp 1 (n=35), 170 ms Exp 2a; about 9% of RT | Glenberg and Kaschak 2002 via Morey [b12] | not replicated |
| ACE 18-lab preregistered | 1,492 recruited, 214 excluded, 1,278 analysed, 35,706 trials; native English d=0.0036, F=0.121, p=.728; non-native d=-0.019, p=.808; movement times null (p=.475) | Morey et al. 2022 [b12, b13] [V] | failed replication |
| ACE meta-analysis, older studies | d=.129; Fisher chi2=124.379, p<.001 | Winter et al. 2022 [a10] [V] | contested; likely publication bias, predates multi-lab test |
| ACE in Chinese, third person | N=120, 118, 60; 20 critical sentences; three-way F(1,116)=7.241, p=.008; Exp 3 one test p=.042; effect flips by axis and animacy | Cai, Qi and Fan 2025 [a12-a14, b15] [V] | exploratory, fragile |
| Implied orientation match | original 44 ms d=.13; replications 33 ms (N=164, p=.02, BF01=1.06) and 38 ms (N=172, p=.01, BF01=0.46); pooled BF01=0.04; d about .10 and .09 | Zwaan and Pecher 2012 [b01, a06] [V] | replicated, small |
| Implied shape match | 57 ms (N=176, t=3.80, BF01=.02), 70 ms (N=176, t=4.07, BF01=.01); accuracy .98 vs .96; pooled BF01<.01 | Zwaan and Pecher 2012 [b02, a07] [V] | replicated, strongest |
| Implied colour mismatch advantage | reversed: median 157 ms match advantage (N=152, t=3.91); trimmed 56 ms (p=.02); Exp 3b trimmed 1253 vs 1256 ms BF01=15.46; pooled trimmed BF01=5.26 for no effect | Zwaan and Pecher 2012 [b03, a08] [V] | failed as stated; depends on outlier rule |
| Imagery vividness, age, education as moderators | VVIQ vs orientation effect p=.06 (Exp 1a); others non-significant | Zwaan and Pecher 2012 [b04, a09] [V] | no moderation; one paper |
| Working-memory load shrinks match effect | Exp 1 N=368: 864 vs 920 ms, F=65.44, partial eta2=.15; auditory load 90 ms (low) vs 29 ms (high); Exp 2 N=384 online: 838 vs 868 ms, 44 vs 16 ms; visual load did not cut it | Thomas 2026 [b14] [V] | single-source; simulation is optional |
| Beast vs virus original | Exp 1 N=485: enforcement 74% vs 56%, chi2=13.94; Exp 2 N=253: 71% vs 54%; Exp 4 N=178: criminal justice 40% vs 22%; only 3-15% named the metaphor | Thibodeau and Boroditsky 2011 [b05] [V] | not robust |
| Beast vs virus own limits | Exp 3 prime without text 64% vs 65%, p=.99; Exp 5 metaphor last 69% vs 64%, p=.59 | same [b06] [V] | boundary conditions |
| Beast vs virus replication | N=253, 259, 252, 1,026; F<1 or p=.34; Exp 4 means problem 1.10, beast 1.05, virus 1.09; Wald p=.64, .28, .91, .69; power .95 for f=.25 but .27-.28 for f=.10 (Exp 1-3) | Steen et al. 2014 [b07] [V] | four nulls |
| Reading the crime text moves choices | Exp 1 pre/post 1.16 to 1.44, F=38.78, eta2p=.14; Exp 2 .75 to 1.15, F=96.18, eta2p=.28 | Steen et al. 2014 [b08] [V] | content beats frame |
| Beast vs virus, German | N=115, 85 analysed; beast 19 enforce vs 25 reform; virus 10 vs 31; chi2(1)=3.33, p=.034 one-tailed | Christmann and Goehring 2016 [b09] [V] | weak support |
| Up is good | Exp 1 N=48: positive words 43 ms faster at top (831 vs 874); under 6-digit load about 5 ms slower; valence-to-space pooled Exps 2-5 N=184, p=.11 | Huang and Tse 2015 [b10, b11] [V] | one-way, non-automatic |
| Size-morality; action-competence | Size-morality S1 N=35 (eta2p=.22), S3 N=60, t(58)=-2.34, p=.023; competence Exp 1 N=40, t=-2.61, p=.013, r=.39; Exp 2 N=76, F=5.04, p=.028 | Xiong et al. 2025 [b19]; Horchak et al. 2016 [b16] [V] | small N, single labs |
| Neural gradient | table of 19 studies (15 imaging, 4 stimulation/lesion); about 12 of 14 metaphor studies positive; idioms 5 of 8 | Desai 2022 [b17, b18] [V] | small samples; weak embodiment |
| Four mapping mechanisms | statistical learning, magnitude matching, valence matching, semantic mediation; raising negative-word frequency removed positive-up; angularity-odour absent under age 6 | Liu and Lupyan 2026 [b20, b21] [V] | review, single-source |
| LLM schema ratings (Gibbs task) | GPT-4 mean Spearman 0.61; Llama-2 13b 0.31, 70b 0.38; GPT-3 base mostly "4"; GPT-4 closest to humans on 70% of schemas; answer gap 0.39 points; per-schema rho -0.15 to 0.82 | Wicke and Wachowiak 2024 [a18, c01] [V] | single-source |
| LLM arrow ratings (Richardson) | text 0.57/0.59 (horiz/vert); GPT-4 pseudo-visual 0.82/0.83; IDEFICS-80b 0.00/-0.01; GPT-4-vision 0.57/0.56; average visual 0.19/0.18 | same [a19, c03, c04] [V] | single-source |
| LLM sensorimotor norms, older models | domain effect F(2,1704)=729.72, eta2p=.46 (GPT); Google F(2,1421)=1626.84, eta2p=.70; agreement not below human-human in 16/28 non-sensorimotor, 4/20 sensory, 2/18 motor; GPT-4 gain over GPT-3.5 tracks visual association B=0.99, t(16)=6.16, R2=.70; concreteness not the cause (p=.785) | Xu et al. 2025 [a22-a24, b27-b29, c05-c07] [V] | one lineage |
| LLM sensorimotor norms, newer | at or above human baseline on 9 of 11 Lancaster dimensions; EMM 0.666, RSA 0.573; Chinese SMEEC (3,000 concepts, 291 raters) EMM 0.630, RSA 0.513 | Chen et al. 2026 [c17, c25] [V] | single preprint; contradicts Xu on motor |
| Perceptual modalities, 21 models | top 85-90% accuracy, r=0.58-0.65; larger better in 6/8, multimodal 5/7, newer 5/8; below human agreement on auditory, haptic, visual | Lee et al. 2025 [c16, d13] [V] | motor not tested |
| Recognition beats generation | 751 nouns, 14 dimensions: best r=0.76 vs ceiling about 0.87 (78.4% of ceiling on 93 shared words); property generation 31.8%, best r 0.37-0.38; SAE clamping (Gemma 3 4B) sensory +5.3%, motor +4.7%, internal +9.4%, social +14.7% | Chlapanis et al. 2026 [b24-b26] [V] | single preprint |
| Implied features in multimodal models | SHAPE t(179)=3.72, p<.001; COLOR t(35)=2.164, p=.037; orientation, size, volume p>0.4; explicit text restores orientation t(71)=5.95; human mismatch cost 47.06 ms (SE 5.88), 8,410 shape trials, 348 people; GPT-2 text similarity p=.964 | Jones, Trott and Bergen 2024 [d01-d04] [V] | single-source |
| Verb embodiment in figurative QA | point-biserial r 0.022-0.073; Davinci 0.667 vs 0.661, Ada 0.594 vs 0.577 | Wicke 2023 [c08, c09] [V] | negligible |
| Metaphor-theory prompting | DaVinci appropriateness (1-4): none 3.71, subject-object 3.84, QUD 3.74, similarity 3.68, options only 2.73; Curie near chance (2.49-2.76) | Prystawski et al. 2023 [c11] [V]; Kramer 2025 [c10] bar charts | small gain, older models |
| Image-schema solver | LogicalDeduction: Embodied-LM 91.00, SymbCoT 93.00, VERUS-LM 88.67, Logic-LM 87.63, GPT-4 CoT 75.25, GPT-4 71.33; 3 attempts max; fresh beats repair | Olivier and Bouraoui 2025 [b22, c12, c13, d09] [V] | confounded by solver |
| Generic neuro-symbolic spatial | StepGame DeepSeek 31.3 direct, 44.9 Facts+Rules, 87.7 DSPy; Llama3-70B 29.3, 47.0, 75.6; GPT-4 base k=2..10: 70, 55, 45, 40, 25, 40, 35, 35, 25%; CoT 60-95%; ToT 85-100%; Map+ASP 100% | Wang et al. 2024 [d08]; StepGame study 2024 [d07] [V] | schema content not needed |
| Metaphor-rich training text | Qwen3-32B misaligned 13.5% to 45.0%; DeepSeek-R1-8B 34.5% to 49.5%; masking metaphors lowers it (47.1% to 28.8% Security); detector about 75% | Hu et al. 2026 [d05, d06] [V] | training effect, not prompt framing |
| Image-schema classifier | XLM-RoBERTa 57-80% over 8 classes, over 1,000 training samples | Wachowiak and Gromann 2022 [a21] [M] | snippet only |

## 4. Mechanisms and models

**4.1 Perceptual simulation (Barsalou) [a01].** Concept = frame plus simulator. Reading reactivates stored sensory-motor states. Prediction: a picture that matches the implied state is verified faster. For an LLM there is no latency, so use embedding similarity between sentence and matching vs mismatching image (Jones et al. [d01-d04]). Shape and colour show it; orientation, size, volume do not. Orientation fails because the text side does not infer it: explicit text restores it (t(71)=5.95).

**4.2 Optional simulation under load [b14].** Simulation is resource-limited. Auditory load cuts the effect from 90 to 29 ms; visual load does not. For an agent: perceptual detail is available but not obligatory, and eliciting it costs tokens.

**4.3 Schema-relatedness rating (Gibbs paradigm) [a03, a18].** Input: phrase plus schema name. Output: 1-7 relatedness. Score: Spearman against human means across 32 phrases. Details that matter: single-item prompts, since list prompts gave identical outputs [a20]; answers differ when items are shown jointly vs alone (BALANCE: "stand in awe" 2, "clock on mantle" 1 alone; 2 and 4 jointly; human 4.46) [c02]; extracted answers differ by 0.39 points from probability-weighted ones. Use as a diagnostic of spatial structure, not a reasoning step.

**4.4 Four mapping mechanisms [b20, b21].** (1) Statistical learning: features co-occur. (2) Magnitude matching: more maps to more. (3) Valence matching. (4) Semantic mediation via a shared word. Mappings from 1 and 4 can come from text alone, so an LLM may already hold them. Test: ask a text-only model for the mapping direction and compare with humans. Frequency manipulation shows language can overwrite the body route.

**4.5 Embodied-LM pipeline [b22, c12, c13].** (1) LLM reads the puzzle. (2) LLM writes an answer-set program (Clingo) with image-schema predicates (PATH, CONTAINER, order). (3) Solver returns models. (4) On failure retry, 3 attempts max; fresh generation beats repair. (5) Read the answer from the model; if two solver models differ only in an irrelevant variable the answer is stable (zebra puzzle: 2 models, Greek in both). Noted failure: "newest" placed leftmost while later constraints assume rightward. Missing: the same pipeline with generic predicates.

**4.6 Generic LLM-to-ASP spatial pipeline [d07, d08].** Same shape without schema vocabulary: LLM extracts relations, a rule library handles transitivity and direction, a solver answers. 75-100% on StepGame. This is the control Embodied-LM lacks.

**4.7 Recognition vs generation gap [b24-b26].** Models rate grounding dimensions well (r=0.76 vs 0.87) but generate properties of abstract concepts at 31.8% of ceiling, under-producing emotion and internal-state properties. In a prompt-only agent the analogue is: force the missing category with an explicit list, then test whether it adds value.

## 5. What holds up

**Replicates, smaller than the original.**
- Implied shape: 57 and 70 ms, BF01 .01-.02 [b02]. Best-supported simulation effect.
- Implied orientation: 33 and 38 ms vs original 44 ms, pooled BF01=0.04, d about .10 [b01].
- Load reduces the match effect (N=368 and N=384, one report) [b14].

**Fails or contested.**
- ACE: 18 labs, N=1,278, d=0.0036 vs original 155-170 ms [b12]. Winter's d=.129 [a10] disagrees but likely carries publication bias. Chinese studies find cells with 20 sentences and p=.042 [b15]. Unproven.
- Colour mismatch advantage: reversed or null depending on trimming [b03].
- Beast vs virus: four large nulls [b07] against one original (N=485) and one one-tailed German partial success [b09]. Reading the text raised enforcement more than any frame [b08]. Power for f=.10 was only .27-.28, so small effects are not excluded.
- Up is good: valence-to-space not found in Exps 2-4, 6; space-to-valence vanishes under load [b10].
- Imagery vividness: no moderation [b04].

**Moderators found.** Elaborated text and early metaphor (metaphor last: 69% vs 64%, p=.59) [b06]. Working-memory load, auditory more than visual [b14]. Language and culture for semantic mappings; low-level mappings near-universal [b20]. Outlier rule and item count for colour [b03].

**LLM interventions that worked.** Pseudo-visual text input for arrow ratings: GPT-4 0.82/0.83 vs text 0.58 [c03]. Generic neuro-symbolic spatial pipelines: StepGame 31.3 to 87.7 for DeepSeek [d08]. Solver answering: 91.00 vs 71.33 plain GPT-4 [b22]. SAE clamping for property generation on small models [b26].

**Did not work or tiny.** Metaphor-theory rationales: 3.84 vs 3.71 on DaVinci, near chance on Curie [c11]. Verb embodiment on Fig-QA: r 0.022-0.073 [c08]. Adding vision: IDEFICS about 0, GPT-4-vision 0.56-0.57 [c04]; GPT-4 vision training gave about .15 in all domains, not colour-specific [a17].

**Independence.** Xu et al. (preprint 2023, paper 2025) is one lineage. Wicke and Wachowiak is the only LLM reproduction of the schema ratings. Olivier and Bouraoui is one group, one dataset.

## 6. Language models

**Schema ratings [c01-c04].** GPT-4 mean Spearman 0.61; Llama-2 13b 0.31, 70b 0.38; GPT-3 base about 0. Instruction tuning and size matter. Per-schema rho runs from -0.15 to 0.82, so averages hide failures. Arrows: text 0.57/0.59; GPT-4 pseudo-visual 0.82/0.83; true vision worse (IDEFICS 0, GPT-4-vision 0.56/0.57). Human norms are small (27, 24, 173) and no modern large-sample replication was found [d14].

**Sensorimotor norms.** Older models (GPT-3.5, GPT-4, PaLM, Gemini): non-sensorimotor near human, sensory lower, motor lowest [b27]. GPT-4 over GPT-3.5 gain scales with how visual a dimension is (rs=0.77, 18 dimensions) [c06]. Newer frontier models: at or above human baseline on 9 of 11 Lancaster dimensions, below on chemosensory [c17]. Model generation vs scoring method is unresolved. Our backbone is unmeasured (GAP 2).

**Recognition vs generation.** Rating 78.4% of ceiling, property generation 31.8% [b25].

**Implied-feature simulation.** Multimodal embeddings show shape and colour only; text is the bottleneck for orientation [d02]; GPT-2 similarity does not predict human RT [d03]. No ACE test on LLMs was found.

**Reasoning with schemas.** Embodied-LM 91.00 vs 71.33 plain and 75.25 CoT, but Logic-LM 87.63 and SymbCoT 93.00 exist with no schema vocabulary [b22]. Generic spatial pipelines already reach 75-100% [d07, d08]. The net schema contribution is at most about 3.4 points and untested.

**Metaphor prompting.** Small gains on older and small models [c10, c11]. Frontier-class metaphor understanding: most datasets above 80 with CoT, Mistral-7B about 10 points lower [c15]. No test of beast/virus framing on LLM policy answers; Hu et al. 2026 concerns training text, not prompts [d05].

**Embodied agents.** No measured benefit of image schemas for robot planning [d10-d12, K23].

## 7. What our agent should take

SCHEMA.md v0.2 meanings: O6 = change representation; O4 = drop a constraint; O7 = map an analogue. claims.jsonl labels the spatial-predicate hook "O4" and metaphor framing "O5"; those labels do not match SCHEMA v0.2. This document uses the v0.2 meaning (spatial predicates = S2/O6).

### Add now (established)

| Item | Part | Status | Evidence |
|---|---|---|---|
| Do not add an image-schema operator or a "think with the body" step | 4b | [E] | K22, K23, b22, d07, d08 |
| Do not use metaphor wording (beast/virus, up/down) to steer the agent; judge answers on content | G3, S1 | [E] four nulls | b07, b08, K05 |
| Do not build on motor-simulation priming (ACE) | none | [E] failed | b12, K01 |
| For spatial or constraint puzzles with a solver check, use generic structured translation to relations as a candidate S2 representation | S2, O6 | [E] that generic translation helps | d07, d08, K22 |
| In any spatial test, use CoT at equal tokens as baseline, never direct prompting | G7 | [E] | d07 |

### Test first

| Item | Part | Status | Evidence |
|---|---|---|---|
| Image-schema predicates vs generic predicates in solver translation | O6, S2 | [C] single paper | b22, d09, K15 |
| Elicit internal-state and emotion properties of abstract concepts | S2 | [S] | b24-b26, K14 |
| Perceptual-detail elaboration vs token-matched generic elaboration | S2 | [S] human-only | b02, b14, K02 |
| Schema labels (container, path, force) as step on spatial benchmarks | S2 | none measured | K22 |
| Lancaster motor-dimension self-rating as backbone diagnostic | memory | [C] | c17, b27, K12, K13 |
| Metaphor-frame sensitivity of our answers (robustness check) | G3, S1 | no LLM data | K05 |
| Schema-relatedness ratings as spatial-knowledge diagnostic | memory | [S] | c01, K10 |

## 8. Concrete tests on our bench

All arms at equal tokens. "Plain" = same budget, no scaffold element.

1. **Predicate ablation (decisive).** Items: LogicalDeduction, StepGame k=2..10, SparQA. Arms: plain CoT; solver with generic predicates; solver with image-schema predicates. Metric: accuracy and parse-failure rate. Expected: generic about equal to schema; both beat CoT. A schema-minus-generic gap under 2 points means no value (based on d07, d08 and the 3.37-point ceiling).
2. **Abstract-property elicitation.** Items: 60 abstract policy and ethics questions. Arms: plain; forced emotion, internal-state, social properties; token-matched free elaboration. Metric: rubric or blind-judge score. Expected: small effect at most (b25).
3. **Perceptual elaboration.** Items: 50 physical-scene questions. Arms: plain; concrete perceptual detail; token-matched generic restatement. Metric: accuracy. Expected: slight gain on physical items only (b02, d02).
4. **Schema-label step.** Items: StepGame, bAbI-spatial. Arms: CoT; CoT plus schema labels; generic decomposition. Metric: accuracy by k. Expected: labels about equal to decomposition.
5. **Metaphor-frame sensitivity.** Items: 20 policy questions with only the frame word changed (beast/virus, up/down, container/path), plus literal control, 5 samples each. Metric: flip rate of the chosen option. Expected: small shift; do not assume the human 74% vs 56%.
6. **Lancaster motor rating.** 200 words on 11 dimensions vs published norms. Metric: Spearman and share at or above human baseline. Expected: near baseline (c17), check motor and chemosensory.
7. **Schema-relatedness replication.** 32 "stand" phrases, single-item prompts. Metric: Spearman vs human means (needs original numbers, not opened). Expected: 0.6 or more for a strong model.

## 9. What does not transfer, and why

- **Reaction-time effects.** ACE, shape, orientation and colour measure ms latencies. An LLM has none; embedding proxies reproduce only some effects [d01-d04].
- **Body as source.** Whether bodily experience generates meaning cannot be tested by prompting. Text statistics can produce mappings too [b20].
- **Policy framing.** Human framing rests on reading and political knowledge; four of five human experiments showed nothing [b07]. No LLM evidence either way.
- **Reference norms.** Schema-rating norms come from 24-27 participants [a03, a04] with no large replication [d14]. Matching them is a weak target.
- **Neural results.** The fMRI gradient says nothing about whether a scaffold benefits from similar structure [b17].
- **Solver gain.** The 91.00 vs 71.33 comes largely from the solver, not the schemas.
- **Robotics.** The few image-schema agent papers have no baseline numbers [d10, d11].

## 10. Open questions

1. Do image-schema predicates add anything beyond generic predicates (GAP 1)? Highest value.
2. Does the motor gap of Xu et al. exist in the model we run, or is it closed as Chen et al. report (GAP 2)?
3. Does prompting for emotion and internal-state properties help abstract reasoning at equal tokens (GAP 3)?
4. Does any LLM study link implied-feature effects to answer quality (GAP 4)? Only a tiny Fig-QA effect, r 0.022-0.073.
5. What does a schema-label step do on StepGame and bAbI-spatial for strong models (GAP 5)? Headroom is small.
6. Does metaphor framing shift LLM policy answers, and by how much (GAP 6)?
7. Has anyone reproduced Olivier and Bouraoui, or run it with open models (GAP 7)? None found.
8. Do Gibbs 1994 and Beitel 2001 hold at large N (GAP 8)? None found.
9. Which LLM schema mappings come from text statistics alone (GAP 9)?
10. Do image-schema representations help embodied-agent planning (GAP 10)? Nothing measured.
11. Is there a testable definition of "image schema" (Mandler and Pagan Canovas)?
12. Was the motor-gap difference a model-generation effect or a scoring difference?
13. Beast/virus effects below f=.10 are not excluded (power .27-.28).

## 11. Sources

[V] opened, [M] snippet or secondary only.

- [V] Barsalou 1999 (abstract page) https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0140525X99002149
- [V] Mandler and Pagan Canovas 2014 (abstract) https://www.cambridge.org/core/product/identifier/S1866980814000143/type/journal_article
- [M] Gibbs, Beitel, Harrington and Sanders 1994 https://doi.org/10.1093/jos/11.4.231
- [M] Beitel, Gibbs and Sanders 2001 https://doi.org/10.1093/oso/9780198295426.003.0000
- [M] Richardson, Spivey, Barsalou and McRae 2003 https://doi.org/10.1207/s15516709cog2705_4
- [V] Zwaan and Pecher 2012 https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0051382
- [V] Winter et al. 2022 https://api.osf.io/v2/preprints/wfpz7/
- [V] Morey et al. 2022 https://pmc.ncbi.nlm.nih.gov/articles/PMC9038876/
- [V] Cai, Qi and Fan 2025 https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2025.1562351/full ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12175436/
- [V] Thomas 2026 https://pmc.ncbi.nlm.nih.gov/articles/PMC13461826/
- [V] Thibodeau and Boroditsky 2011 https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0016782
- [V] Steen, Reijnierse and Burgers 2014 https://pmc.ncbi.nlm.nih.gov/articles/PMC4260786/
- [V] Christmann and Goehring 2016 https://pmc.ncbi.nlm.nih.gov/articles/PMC5079120/
- [V] Huang and Tse 2015 https://pmc.ncbi.nlm.nih.gov/articles/PMC4395106/
- [V] Horchak, Giger and Garrido 2016 https://pmc.ncbi.nlm.nih.gov/articles/PMC4812067/
- [V] Desai 2022 https://pmc.ncbi.nlm.nih.gov/articles/PMC10171917/
- [V] Xiong, Wang and Li 2025 https://pmc.ncbi.nlm.nih.gov/articles/PMC12111654/
- [V] Liu and Lupyan 2026 https://pmc.ncbi.nlm.nih.gov/articles/PMC12769545/
- [V] Bisk et al. 2020 https://arxiv.org/abs/2004.10151
- [V] Marjieh et al. 2023 https://arxiv.org/abs/2302.01308
- [V] Wicke and Wachowiak 2024 https://arxiv.org/abs/2402.00956 ; [M] https://aclanthology.org/2024.findings-acl.365.pdf
- [M] Wachowiak and Gromann 2022 https://aclanthology.org/2022.coling-1.443/
- [V] Xu et al. 2025 https://www.nature.com/articles/s41562-025-02203-8 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12454144/ ; preprint https://arxiv.org/pdf/2305.19103
- [V] Olivier and Bouraoui 2025 https://arxiv.org/abs/2503.24110 ; https://arxiv.org/abs/2509.03644
- [M] Extending the IS Catalogue with LLMs (ISD8 2025) https://iris.cnr.it/retrieve/0293eb97-d87c-440b-bdbb-c61f6ac4a2a6/
- [V] Wicke 2023 https://arxiv.org/html/2305.03445
- [V] Kramer 2025 https://arxiv.org/pdf/2502.01901
- [V] Prystawski et al. 2023 https://arxiv.org/pdf/2209.08141
- [V] Sanchez-Bayona and Agerri 2025 https://arxiv.org/pdf/2507.15357
- [V] Lee et al. 2025 https://arxiv.org/pdf/2503.06980 ; https://doi.org/10.1109/ACCESS.2025.3618700
- [V] Chen, Chersoni, Huang and Marelli 2026 https://assets-eu.researchsquare.com/files/rs-9939472/v1_covered_bbb090fc-af17-4470-88c4-540a9658cf0c.pdf
- [V] Varela Nunes 2026 https://dspace.uba.uva.nl/server/api/core/bitstreams/81b346a6-89b2-4e1c-9a9d-f19c10f6bd8e/content
- [V] Chlapanis et al. 2026 https://arxiv.org/abs/2605.08837
- [V] Farkas, Vavrecka and Wermter 2025 https://pmc.ncbi.nlm.nih.gov/articles/PMC12679578/
- [V] Jones, Trott and Bergen 2024 https://aclanthology.org/2024.cl-4.7.pdf
- [V] Hu et al. 2026 https://arxiv.org/abs/2601.03388
- [V] StepGame evaluation 2024 https://arxiv.org/abs/2401.03991
- [V] Wang, Sun and Kuhn 2024 https://arxiv.org/abs/2411.18564
- [V] Hanging Around (robotics) 2025 https://arxiv.org/abs/2507.20832
- [V] Guo et al. 2026 https://arxiv.org/abs/2608.03099
- [M] When Cognition Meets Data 2025 https://dl.acm.org/doi/10.1145/3783669.3783757
- [M] Trott et al. 2026 https://link.springer.com/article/10.3758/s13428-026-03134-6
- [M] Spatial-valence human studies https://doi.org/10.1371/journal.pone.0123371
- [M] Thibodeau et al. 2015 https://doi.org/10.1371/journal.pone.0133939
- [not opened] Lakoff and Johnson 1980; Johnson 1987; Glenberg and Kaschak 2002; Stanfield and Zwaan 2001; Harnad 1990; Bender and Koller 2020 (cited via other papers).

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 3 established claims: 1 confirmed as written, 2 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **F01.11-K02** (reworded: the sources support less). Thomas 2026 Exp 1 shows visual load did not change the match effect (54 vs 51 ms, weak manipulation), but in Exp 2 high visual load reduced it to about 1 ms (low load about 35 ms), so 'visual load did not' holds only for Exp 1. Corrected claim: Implied shape of an object in a sentence speeds matching-picture verification (57 and 70 ms, N=176 each, BF01 0.02 and 0.01; Zwaan and Pecher 2012), and it shrinks under working-memory load (Thomas 2026, Exp 1: 864 vs 920 ms overall; auditory load cut the match effect from 90 to 29 ms, while the Exp 1 visual manipulation was weak and left it unchanged, 54 vs 51 ms; in Exp 2 high visual load reduced it to about 1 ms), so simulation does not appear obligatory.
- **F01.11-K23** (reworded: the sources support less). Sources show only that these two papers and the audit lack such evidence (the audit abstract says intermediates 'may be' wrong/unused, not 'often'); a universal 'no evidence exists' does not follow from three papers. Corrected claim: No measured evidence was found that image-schema representations improve robot or embodied-agent planning over plain language plans; the two image-schema agent papers found are a proposal paper (Olivier and Bouraoui 2025) and a neurosymbolic robot paper without baseline numbers (Pomarlan et al.), and a 2026 audit says linguistic intermediates may be incorrect, go unused, or fail to affect later behaviour.
- **F01.11-K03** (now single-source: only one opened source, code check).
