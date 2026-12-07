# Core knowledge: deep document

*Subfield A14.08. Relevance to our agent: background, with a few counting and representation lessons. Evidence ids (a01-d19) refer to evidence_a-d.jsonl; claim ids (K01-K31) refer to claims.jsonl in this folder. Parallel subfields (not covered here, links only): Intuitive theories and simulation, Language of thought, Prototype theory and categorisation, Formal learning theory, Replacement / dynamical approaches, Neural analogy and relation learning.*

## 1. What it is

Core knowledge is the claim that human infants start life with a few evolved systems for parsing the world. Spelke and Kinzler (2007) list four: objects, actions (agents), number, and space (geometry of layout and form), plus a possible fifth for social partners (a01, abstract only). Chollet (2019) turned this list into four priors for ARC: objectness, agentness, natural numbers, geometry and topology (c22).

The systems are said to be:
- present early (newborn to about 12 months),
- narrow (each handles one kind of input),
- shared with other animals,
- the base for later learning, such as maps, arithmetic and geometry.

Evidence comes mainly from looking-time tasks. Infants are shown an event, then a possible or impossible outcome. Longer looking at the impossible outcome is read as surprise. Other methods: habituation (look at one number until bored, then test a new number), cracker choice, reaching, pupil size and eye tracking.

For us the subfield has two uses.
1. It is a catalogue of simple abilities (count, track an object, follow an agent's goal, read a layout) that a thinking agent should have. It shows which ones current language models lack and what fixes them.
2. It is a case study in how a famous finding can shrink under controls and large replications (helper preference, Wynn arithmetic). That is a lesson in how much to trust one result (G3, G7).

Status for the schema: background only. No claim here changes SCHEMA.md directly. Section 7 lists the few items that match existing guardrails. UNKNOWNS.md lists what to test.

## 2. History and theories in depth

**Early number work (1980s).**
- Starkey and Cooper (1980): infants tell 1, 2, 3 apart but not 4 from 6. Read as subitizing, fast exact perception of small sets (a04).
- Starkey, Spelke and Gelman (1990): infants match 2 or 3 pictures to 2 or 3 drum beats (a04). Later work found mixed or reversed preferences for cross-modal matching, and positive reports could come from synchrony or familiar pairs (a16).

**Wynn (1992).** Five-month-olds saw 1+1 resolved to 1 object (impossible) or 2 objects. They looked longer at the impossible result. The reading was "infants add" (a05). McCrink and Wynn (2004) extended it to 5+5 (a05).

**The continuous-cue critique.** Mix, Huttenlocher and Levine (2002) argued many number results had total area, contour length, duration or tempo correlated with number (a07). Feigenson, Carey and Spelke (2002) repeated Wynn's design while holding volume, contour and density fixed. Infants looked longer at the novel continuous variable (surface area), not at changed number (a06). Brannon and colleagues replied that infants detect a 2x number change but need about a 4x change in area (3x not detected) (a07, b05).

**Two systems of number.** Feigenson, Dehaene and Spelke (2004) proposed (a10, d09):
- Object files: exact tracking of 1-3 individuals (cap 3 in infants, about 4 in adults), no ratio effect below the cap.
- Approximate number system (ANS): noisy magnitudes with a ratio limit. The distance effect (5 v 6 harder than 5 v 10) and size effect (9 v 10 harder than 2 v 3) apply.

Three formal models were in play (a09): the accumulator (analog counter with noise), the Dehaene-Changeux numerosity-detector network, and the object-file model.

Competing view: Cantrell and Smith (2013) argue the "amodal number system separate from continuous magnitude" view cannot be entirely right and propose a Signal Clarity hypothesis in which continuous dimensions help build number representations (d14, abstract only).

**Newborns.** Izard, Sann, Spelke and Streri (2009) tested newborns on heard syllable counts and seen item counts (a15). This was meant to rule out learning. The authors weigh two readings: innate abstract number masked by salient surface cues, or number built by language and culture. They say newborn data favour the first (a17).

**Space.** Hermer and Spelke (1994, 1996) found disoriented toddlers and rats search the two geometrically correct corners of a rectangle. This was read as an encapsulated geometric module (a19). Spelke, Lee and Izard (2010) restate it as two core systems: navigable layout (distance, direction) and object form (length, angle) (a18). Critics (Learmonth, Nadel and Newcombe 2002; Twyman and Newcombe 2010; Xu, Regier and Newcombe 2015) show cue use depends on room size, training and reliability, so the module is not encapsulated (b11, b21, d15).

**Agents.** Hamlin, Wynn and Bloom (2007) reported that infants prefer a helper to a hinderer. This became the flagship "social evaluation" finding. It then failed at scale (section 5, K08).

**Objects.** Violation-of-expectation tasks on permanence, solidity and continuity were the original basis for "object knowledge" at a few months of age. The original studies were not opened in this series. Later work questions what looking time means (b09, b20, b25).

**Language and culture.** Work on Munduruku and Piraha speakers argued approximate number is universal while exact number needs number words. Later work (Frank et al. 2008; Everett and Madora 2012) says performance depends on task structure (d16, read via an intro only).

**AI turn (2019-2026).** Chollet (2019) built ARC on the four priors and argued general systems should have them built in (c22). Benchmarks then recast infant paradigms for machines: AGENT, BIB, IntPhys, GRASP, InfLevel, CoreCognition, ConservationBench (section 6).

## 3. Core findings with exact numbers

Status: Est = established (independent confirmation), Single = one source or single lab, Contested = sources disagree, Refuted = failed at scale.

| Finding | Numbers | Source (evidence id) | Status |
|---|---|---|---|
| Infant ratio limit tightens with age | newborn 1:3; 6 mo 1:2 (8 v 16 yes, 8 v 12 no); 10 mo 2:3 (8 v 12 yes, 8 v 10 no); adults about 1:1.15 (7:8 in some tasks) | Xu & Spelke 2000; Xu & Arriaga 2007 via Nikoloska 2008 (a02, a03); Feigenson et al. 2004 (d09) | Est (K01); original N and statistics not obtained |
| 16 v 32 works, 16 v 24 fails at 6 months | ratio 1:2 pass, 2:3 fail | search summary and d09 | Contested (K30); Brannon 2004 replicated 8 v 16 (snippet) |
| Newborns match syllable number to image number, large sets | Exp1 4 v 12: 15/16, T(15)=5.3, P<.0001; Exp2 6 v 18: 15/16, T(15)=6.0; Exp3 4 v 8: 11/16, T(15)=1.9, P=.071; ratio effect F(1,46)=8.7, P=.005; 16 per experiment | Izard et al. 2009 (a15) | Single (K02), one lab |
| Small exact system caps at 3 | cracker choice (10 and 12 mo): 1 v 2 and 2 v 3 succeed; 3 v 4, 2 v 4, 3 v 6, 1 v 4 random; Xu 2003: 4 v 8 works, 2 v 4 fails under controls | Feigenson 2002; Xu 2003 (a08, d09) | Est (K03); group sizes not obtained |
| Early number results confounded with continuous cues | infants looked longer at novel area, not novel number (Feigenson 2002); needed 4x area change vs 2x number; area 3x not detected | a06, a07, b05 | Est (K04) |
| Wynn 1992 looking effect replicates | Slater 2010 Exp1, N=32 five-month-olds, t(31)=5.45, p<.001; 26 looked longer at impossible, 6 at possible, chi2=12.5; addition t(15)=4.67; subtraction t(15)=3.12 | b07 | Replicates (looking effect) |
| ... but a no-arithmetic control gives a novelty preference | Exp2, N=32: 9.58 s at novel vs 7.73 s at familiar, t(31)=3.76; 21 vs 11 infants | b07 | Contested (K05) |
| Bremner 2017 eye tracking | infants fixate the object that should not be there in 2-1=2 | d12 (abstract only) | Contested; favours object tracking |
| Exposure history reverses preference | Cohen & Marks 2002: familiarised to one doll looked longer at 1+1=2; two dolls, longer at 1+1=1 | b25 (secondhand) | Est (K06) |
| Pupil dilation: object expectation at 18, not 10 months | Exp1 (18 mo) dilation to unexpected empty outcome; Exp2 (10 mo) none; N not extracted | b09 | Single (K07) |
| Looking time cannot separate surprise from novelty | 6-month-olds looked longer at both violation and novel object; social looking did separate | Dunn & Bremner 2017 (b20, snippet) | Single |
| Helper preference fails at scale | ManyBabies 4: 1018 tested, 567 included, 37 labs; 49.34% chose helper (social); 55.85% chose the push-up character in nonsocial control; condition by age BF01=8.40 (7.35 noninformative); habituated only n=441: 47.88% vs 59.51% | Lucca et al. 2025 (b01) | Refuted at scale for hill paradigm (K08) |
| Same, 15 months | 16 of 32 reached for helper, p=.57; 20 of 37 with 5 inattentive added, p=.371; prediction interval 0.59-1.0 | Schlingloff et al. 2020 (b02) | Refuted |
| Prosocial-preference literature inflated | 26 manual-choice studies, about two thirds chose prosocial; lab effect; publication bias; 34.1% of 138 estimates Hamlin lab; mean age 253 days (MB4) vs 401 days (literature) | Margoni & Surian 2018; forecasting paper 2026 (b03, b04, b22) | Est (K09), secondhand |
| ANS to math link modest | meta-analyses r about .2-.4 (36, 19, 45 studies); symbolic comparison r=.30 (284 effects) | Szkudlarek & Brannon 2017; Schneider 2017 (b05, b10) | Contested (K10) |
| ANS training does not improve math | 33 effects, 11 studies, 754 people: g=.11 [-.01,.22]; PEESE g=-.04 [-.58,.50] | Qiu et al. 2021 (b06, snippet) | Contested; weak |
| p-curve of infant number studies | evidential value for small and large sets; large less robust and less powered; no preregistered multi-lab replication found | d13 (abstract) | Contested (K30) |
| Reorientation is input-gated | 2D lines: children search all four corners; tall walls: two correct corners. Room 8x12 ft: wall colour used; 4x6 ft: younger children do not. Adaptive model r2 .98 (large), .96 (small) vs geometry-only .40 | a19, b11 | Est (K11) |
| Geometry in untrained animals | chicks and fish reared in circular cages still reorient by shape | a20 (secondhand) | Single |
| Map skills link to specific core inputs | N=49 four-year-olds: side map vs reorientation r=.292, p=.042; corner map vs form r=.400, p=.014 (N=37); two map tasks r=.245, p=.09 | a21 | Single (K25) |
| Blind adults show geometric regularity effect | group x shape F(10,200)=3.56, p=.003 | Adriano et al. 2025 (d17) | Single |
| Awet (20 number words) match Portuguese on non-verbal number | N=12 v 12; ANS accuracy Portuguese M 84.38 SD 6.56, F(1,22)=1.879, p=.184; Weber fraction .241 (Awet) vs .190 | d16 | Contested (K31) |
| Untrained network shows number tuning | 8.52% of Conv5 units number-selective at random init (3.65% pretrained); comparison accuracy 85.1 +/- 1.7% | Kim et al. 2021 (b19) | Single (K12) |
| Self-supervised video model passes IntPhys | V-JEPA 98% (CI 95-99) IntPhys; 66% GRASP; 62% InfLevel-lab; 128 h video still above 70% | Garrido et al. 2025 (b12) | Contested (K16) |
| ... but not IntPhys 2 | GPT-4o 53.75, Qwen-VL 2.5 52.27, Gemini 1.5 Pro 52.27, Gemini 2.5 Flash 55.63, V-JEPA 2 57.51, Cosmos-4B 49.41, humans 96.44 (held-out 92.44); chance 50 | Bordes et al. 2025 (b13, c05, c06) | Est (K15) |
| CoreCognition: low-level abilities weaker | 230 models, 1,503 questions, 2,530 data points; best low-level o1 74.91, GPT-4o 69.25, Qwen2.5-VL-72B 68.29; human mean 86.98; 7 of 9 low-level abilities scale less than high-level | Li et al. 2025 (a23, b14, c01-c04) | Contested (K13) |
| CoreCognition re-run on frontier models | GPT-5 84.37, Grok-4 79.27, GPT-5-mini 77.77, Gemini-2.5-pro 76.70, Qwen2.5-VL-72B 69.22, random 37.70; below humans only on perspective taking (per paper text) | EASI (d06) | Single (third-party) |
| Concept Hacking | 45 items each with flipped twin; almost no model matches humans on both; GPT-4o in shortcut group | a24, b15, c03 | Est (K14) |
| Visual counting fails | ViLT 28%, BLIP-2 29.6%, DALL-E 2 38.7%, SD 2.1 33.3%, Qwen-72B 89%, Qwen 7B 82%, GPT-4V 74%, Gemini Pro 60% | b17, c07, c08 | Est (K17); knower labels unverified |
| Conservation defeats VLMs | 112 VLMs, 23,040 questions; 82 (73.2%) under 10% strict pairwise accuracy; human 98.35% (6 people); size R2=.019; CoT worse on number and length (F(3,333)=18.28, p<.001) | ConservationBench 2026 (c13, c14) | Single (K19) |
| Fine-tuning does not transfer | in-distribution towers 0.78-0.83 vs human 0.63; kappa with humans 0.23 same task, 0.15 photos, 0.09 other domain; RL: 0.943 (GRPO) vs 0.969 (SFT), little transfer | c17, c18 | Est (K20) |
| Structured agent models beat nets | AGENT leave-one-scenario-out BIPaCK .94 vs ToMnet-G .65; BIB preference BC-MLP 26.3, BC-RNN 48.3, Video-RNN 47.6 (chance 50); HBToM mostly 94.9-99.7 | a25, a26, c20 | Est (K22), not LLMs |
| Text counting collapses without help | GPT-4o-mini letter count, BPE string: 30.1% (len 10-20) to 6.4% (30-40) no CoT; item-separated + CoT: 96.8%, 81.6%, 56.1% | Zhang et al. 2024 (d01) | Est (K26) |
| Exact tool beats CoT for counting | binary count gpt-oss-120b: Plain .56, CoT .57, PoT 1.00; diagrams: TextCode 96% at 0.9k tokens vs Visual 63%, Code 93% at 1.7k, routing control 91% at 1.5k; extra-large grids TextCode 57/60 vs Visual 0/60 | Yu 2026; Liu 2026 (d02, d03) | Est (K27); different tasks |
| Structured decomposition for counting | Qwen2.5-7B 41-50 items .00 -> .24; Llama3-8B .00 -> .26; Gemma3-27B .00 -> .50; GPT-4o 81-90 items .18 -> .83; steps alone no gain | Hasani et al. 2026 (d04) | Single (K28), tokens not matched |
| LLM magnitudes are log-compressed | Weber fraction Llama-3-8B-Instruct .201, Qwen2.5-7B .179, Mistral-7B .529 (fails); human .10-.25; PCA rho .94-.97 in four models | c09, c10 | Single (K18) |
| Text entity tracking is not weak now | Pythia 53.5% (70M) to 89.6% (12B); humans 75.3% explicit, 79.3% implicit; older work: only code-trained GPT-3.5 | d07, d08 | Contested (K29) |
| Object re-encoding helps ARC | GPT-4 13/50 easiest tasks text grid vs 23/50 object JSON; 81 to 97 of 400 training tasks | Xu et al. 2024 (c21, d18) | Single (K23) |

## 4. Mechanisms and models

**4.1 Accumulator with scalar noise (ANS).** Each set maps to a noisy magnitude. The mean grows with n. The standard deviation grows in proportion to n (Weber's law). Two sets are discriminated if their magnitudes differ by more than the noise.
- Implementation: m(n) = n + N(0, (w n)^2). Compare m(a) and m(b). Accuracy is a function of the ratio a/b and the Weber fraction w.
- Fitted w: adults about .10-.25 (c09 gives the human range). Infant ratio limits (1:3, 1:2, 2:3) correspond to w shrinking with age.
- Log version: m(n) = log n + N(0, w^2). Same predictions.
- Predictions: distance effect, size effect, constant accuracy at a fixed ratio.

**4.2 Object files (parallel individuation).** Keep up to k tokens (k about 3 in infants, 4 in adults). Each token binds one individual and its features. Compare sets by one-to-one matching of tokens.
- Implementation: a list of slots with a hard cap. Beyond the cap the set cannot be held and falls back to 4.1.
- Predictions: exact up to the cap, no ratio effect below it, and the 3 v 4 cracker failure (d09).

**4.3 Cue combination for space.** Weight each cue (geometry, feature) by its estimated reliability, then combine (Xu, Regier, Newcombe 2015, b11).
- Implementation: estimate = sum(w_i x_i) with w_i proportional to 1/variance_i. Variance depends on room size, so cue weights shift with room size.
- Fit: r2 .96-.98 against .40 for geometry only (b11). This replaces the module with ordinary reliability-weighted combining.

**4.4 Violation-of-expectation as prediction error.** Surprise is the mismatch between a predicted and an observed outcome. In models (PLATO, V-JEPA) a learned predictor outputs the next state or latent. Surprise = prediction error. Test: possible vs impossible clip pairs, scored by pairwise accuracy.
- PLATO (Piloto et al. 2022, a27): object-centric, needs segmentation and tracking given. A flat object-agnostic version fails. About 28 hours of video.
- V-JEPA (b12): predict masked video in representation space. 98% on IntPhys, near chance on the harder IntPhys 2 (b13), so the result was benchmark specific.
- Engineering rule: a surprise signal only means something when compared with a matched control (b07, b20).

**4.5 Inverse planning for agents.** Hold a posterior over goals. Update by Bayes on each observed action, with an efficiency prior (agents take short paths to goals).
- Surprise score = how improbable the action is under the current goal posterior.
- Bayesian inverse planning (BIPaCK) reached .94 leave-one-out against .65 for a neural net (a25). HBToM solved most BIB subtasks few-shot (c20).
- Implementation in an LLM agent: a small code-held table of goal hypotheses with weights, updated by code after each observed action. Not tested with an LLM (gap 9).

**4.6 Counting inside a transformer.** Counting in 7-8B models runs through a layer-wise counter stored in the last item or separator token (d05). Each partition's final item holds a latent count that saturates with depth (d04). Errors cluster at the largest partition size (13% for Qwen2.5-7B, 43.6% for Llama3-8B equal the largest partition size) (d04). Tokenisation matters: pure BPE strings hide items (d01).
- Implementation: re-format lists to one item per line, partition into chunks of at most about 10-20, count each chunk, sum in code. Or run code.
- Reading and computing are separate failure points (d03): fix the transcription first, then count with code.

**4.7 Object-based input encoding.** Segment a grid or scene into objects with an external tool and give the model a list (colour, shape, position). Keep each object in one contiguous span of text. Splitting an object across non-adjacent rows hurts (d18). GPT-4: 13/50 (grid text) to 23/50 (objects), from a search summary (d18).

**4.8 Weber-like structure in language models.** Inside 7-8B models, number hidden states are log-compressed (c09, c10). Comparison accuracy for Llama-3-8B-Instruct rises from 75.2% at ratio 1.05 to 89.2% at ratio 3.00 (c09). Practical rule: close magnitudes (ratio near 1) are where errors cluster, so compare them with code.

## 5. What holds up

**Holds up (replicated or independently confirmed).**
- Infant ratio limits (1:2 at 6 months, 2:3 at 10 months) and the 3-item limit for exact small sets are confirmed by the authors' own review (d09). 8 v 16 was replicated by Brannon et al. 2004 (snippet only, d11). No multi-lab replication exists. A p-curve finds evidential value but says large-number results are less robust (d13).
- Controls for area, density and contour matter. Many early positive results were confounded (a04, a06, a07).
- Newborn ratio effect with 3:1 sets (a15). One lab, N=16 per experiment.
- Reorientation depends on input format and room size (a19, b11).
- Concept Hacking shortcut pattern in multimodal models (a24, b15).
- Visual enumeration failure in generative models (b17, c07).

**Failed or shrank.**
- Hamlin helper preference. ManyBabies 4: 49.34% chose the helper, BF01 8.40 against a condition-by-age effect (b01). A 15-month replication: 16 of 32 (b02). The pooled literature showed about two thirds and publication bias (b03). Caveat: MB4 tested only the hill paradigm with video stimuli and mostly younger infants (b23, b22).
- Wynn arithmetic reading. The looking effect holds (Slater 2010, 26 of 32). A no-arithmetic control shows a novelty preference (b07). Bremner 2017 eye tracking fits object tracking (d12, abstract).
- Early object permanence from looking time at 10 months. Pupil data show no effect at 10 months (b09).
- ANS training for math. g .11, bias-adjusted about 0 (b06, snippet).
- Strong geometric module. Contested by cue-combination fits and training effects (b11, d15). No clean failed direct replication of Hermer and Spelke was found (gap 10).
- "Scale will not fix core-knowledge gaps in multimodal models". True for 2025 models (o1 74.91 vs humans 86.98), but a third-party run gives GPT-5 84.37 (d06).
- V-JEPA 98% on IntPhys. Near chance on IntPhys 2 (57.51) (b13).

**Moderators.**
- Familiarisation exposure reverses looking direction (b25).
- Room size changes cue use (b11, b21).
- Number words available: Awet speakers match Portuguese speakers at N=12 each (d16). Piraha performance depends on task structure (d16, via an intro).
- Prompt wording changes multimodal answers (c08, c16), and CoT can hurt on conservation (c14).
- Counting accuracy depends on separators and tokenisation (d01, d05).

**Interventions that worked.**
- Exact code on a clean text description: 1.00 vs .57 (binary counting) (d02); 96% at 0.9k tokens vs 63% (d03).
- Item-separated tokens with CoT: 96.8% vs 30.1% for GPT-4o-mini (d01).
- Partition and count: GPT-4o 81-90 items .18 to .83 (d04).
- Object-based input for ARC (d18).
- Explicit Bayesian goal models on agent benchmarks (a25, c20).
- Converting a video to text before reasoning: GPT-4 on text descriptions 75.0% vs Video-LLaMA 7B 49.8% on GRASP (c12).

**Interventions that did not work.**
- Step-by-step prompting alone on counting (d04) and on conservation (c14: CoT worse than direct on number and length, p<.001).
- Fine-tuning or RL on block towers: strong in distribution, little transfer (c17, c18).
- Bigger model size on conservation (R2=.019) and on perspective taking (c04, c13).
- Prompt rewording as a general fix (most prompts did not help; one cognitive-instruction prompt helped over 6%, c03).

## 6. Language models

**What was measured (nearly all vision-language or video, not text-only).**

| Test | Models | Result | Id |
|---|---|---|---|
| CoreCognition (12 concepts) | 230 models | best low-level o1 74.91, GPT-4o 69.25, Qwen2.5-VL-72B 68.29; humans 86.98; Claude-3.5-Sonnet 61.92, Claude-3.7-Sonnet 61.44 (Mean column); perspective taking GPT-4o 43.06, Qwen-VL-Max 27.89 | a23, b14, c02 |
| CoreCognition, third-party re-run | frontier 2025 | GPT-5 84.37, Grok-4 79.27, GPT-5-mini 77.77, Gemini-2.5-pro 76.70; chance-adjusted CoT protocol: GPT-5 78.45 | d06 |
| Reasoning models vs base | same benchmark | not significantly better in 10 of 12 abilities; perspective taking worse (P=.0037) | c03 |
| IntPhys 2 | MLLMs, V-JEPA 2 | 49-57.5% vs humans 96.44% | b13 |
| GRASP | Video-LLaMA etc. | at or below chance; text description to GPT-4: 75.0% | c12 |
| Block towers, Jenga, intuitive psychology | GPT-4V, Claude-3, others | GPT-4V odds ratio 2.597 (p=.028); Claude-3 2.016 (p=.078); intuitive psychology best correlation about .19-.39 vs humans .83-.93 | b16, c15 |
| ConservationBench | 112 VLMs | 73.2% under 10% strict pairwise accuracy; only three models beat chance | c13 |
| Visual enumeration | ViLT to Qwen-72B | 28% to 89% naming accuracy; errors inside the subitizing range | b17, c07 |
| Quantifier choice | GPT-4o, o4-mini, Gemma 3, others vs 240 humans | thinking models closer to humans (slope contrast .112 vs .442); GPT-4o uses "most" at 40-70% proportions | c11 |
| NumerosityVLM | 7 VLMs | numerosity decodable early in the encoder; architecture partial eta2 .325 | b18 |
| LLM number geometry | 7-8B | log compressed; Weber fraction .18-.20 except Mistral .529; time and space at chance | c09, c10 |
| Text counting | GPT-4o-mini, Claude-3.5-sonnet | length 30-40: 6.4% without CoT; fix with item tokens | d01 |
| Text counting with partition scaffold | Qwen2.5-7B, Llama3-8B, Gemma3-27B, GPT-4o, Gemini-2.5-Pro | GPT-4o 81-90 items .18 -> .83; Gemini-2.5-Pro .42 -> .91 | d04 |
| Counting by code | gpt-oss-120b; Gemini | 1.00 vs .57; TextCode 96% at 0.9k tokens | d02, d03 |
| Entity tracking in text | Pythia, others | 89.6% at 12B vs humans 75.3%; human level at 410M | d07, d08 |
| ARC | GPT-4 | 13/50 grid, 23/50 object JSON | d18 |

**What changed results, and by how much.**
- Representation change (object list, item-separated tokens, text transcription) gave large gains (+20 to +65 points in text counting).
- An exact tool gave the largest absolute gain (.57 to 1.00).
- Scale and reasoning mode helped on some benchmarks in 2025-2026 (GPT-5 84.37 vs o1 74.91) but not on conservation (size R2 .019) or perspective taking.
- Generic CoT did little or hurt (conservation; counting without structure).
- Fine-tuning on a probe family raised in-distribution scores only.
- Prompt wording moved scores by several points and sometimes flipped outputs (c08, c16).

**Caveats for our use.**
- Almost all evidence is on images or video. No pure text-only test of permanence, solidity or conservation exists, and no text-described version of CoreCognition was run (gap 3).
- Many token costs are not matched (d01, d02, d04). Only d03 reports tokens per condition.
- Per-subtask numbers in several tables were garbled in extraction (b17, c13, d06). Use the prose figures.
- a22 is a position paper. Its "GPT-4o fails 1-digit counting" is a citation, not a measurement there.
- Some benchmarks are the authors' own, with MTurk human data (b14). The stated gaps (15.91 etc.) do not match the table (86.98 minus 74.91 is 12.07) (c02).

## 7. What our agent should take

Relevance of the subfield is background, so the list is short. Statuses: [E] established, [S] single-source, [C] contested.

### Add now (established)

1. **Route exact counts above a small size to code, and fix the reading first.** Part: G5 (code selects) and S4 (test). [E]. Evidence: d02, d03, d01; K26, K27. Plain and CoT counting sit near .57 on exact counts, code reaches 1.00, and on large grids code costs fewer tokens (0.9k vs 1.5-1.7k). The "small" threshold is open (U1); failures begin by 20-40 items for 4o-class models.
2. **Re-format list input to one item per line before counting or comparing.** Part: S1 input hygiene. [E]. Evidence: d01, d05; K26. Pure BPE strings drop GPT-4o-mini to 6.4% at length 30-40; item-separated CoT keeps 56.1%.
3. **A pass must hold on a mutated twin.** Part: G3 (already present). [E]. Evidence: a24, b15, c03; K14. This subfield adds a measured example: high on the original, below chance on the flipped twin.
4. **Do not treat model-written reasoning as proof of a basic skill.** Part: G10 (already present). [E]. Evidence: c14, c03; K21 (contested on details). CoT was worse than direct on conservation number and length (p<.001).
5. **Down-weight single-lab, unreplicated results when storing lessons.** Part: memory (lessons trusted only after two problems) and G7. [E]. Evidence: b01, b02, b03, b22; K08, K09. Matches the existing memory rule; keep it.
6. **Run a no-operation control arm when measuring whether a step helps.** Part: G7. [E]. Evidence: b07, b25; K05, K06. Slater 2010 shows a novelty preference with no arithmetic.

### Test first (not yet added; see UNKNOWNS.md)

1. **Partition-and-count scaffold vs plain CoT at equal tokens** (S4, O3 decompose). [S]. d04; K28. One lab, tokens not matched.
2. **Object-list re-encoding of the input before reasoning** (S2 REPRESENT, O6 change representation). [S]. c21, d18; K23. ARC only; keep each object contiguous.
3. **Explicit goal/preference state held by code and carried forward** (memory, S2). [E] on infant-style benchmarks, untested on LLM text tasks. a25, a26, c20; K22.
4. **Close-ratio magnitude comparisons routed to code** (G5). [S]. c09, c10; K18. 7-9B models only.
5. **Text-only conservation, permanence and perspective-taking probes** to find which basic invariances a text agent fails (S0 gate data). [S]. c13, d06; K13, K19. Nobody has run text versions.
6. **Object-state table in long tasks** (S2, memory). [C]. d07, d08; K29. Current models track well, so test only for long horizons.
7. **Prompt-wording robustness**: run each check under several phrasings at equal tokens (G7). [C]. c08, c16; K21.

## 8. Concrete tests on our bench

All arms get equal tokens. Use 3 or more seeds. The plain model is arm A in every test.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 Count by code | text lists of 10-200 items (words, letters, ARC cells) | A plain direct; B plain CoT; C model parses, code counts | exact match per length bin | C near 1.00; A and B below .6 above 40 items (d02, d03) |
| T2 Reformat lists | same lists, run-together vs one per line | A raw; B reformatted, same tokens | exact match | B > A by 20+ points at 30+ items (d01) |
| T3 Partition scaffold | lists of 40-100 items | A CoT; B partition into chunks of 10, count, sum in code; C partition in text only | exact match at equal tokens | B > A; C near A if structure without code does not help (d04) |
| T4 Ratio law | pairs of sets at ratios 1.05 to 3.0 | A direct answer; B code compare | accuracy by ratio; Weber fraction fit | smooth ratio curve in A, flat 100% in B (c09) |
| T5 Object re-encoding | ARC easy set and a non-grid text task | A raw text; B object list from code | solved fraction | B +10 points or more on grids; unknown outside (d18) |
| T6 Mutated twin | each bench item plus a flipped twin | A answer; B answer plus S8 check on twin | paired accuracy (both right) | paired accuracy below single-item accuracy in A; B narrows the gap (a24) |
| T7 Conservation text | text scenes where quantity is moved, merged or reshaped, half truly changing | A direct; B CoT; C explicit quantity table kept in code | accuracy on changed and unchanged items separately | A and B biased to "unchanged" (c13); C fixes it (new, untested) |
| T8 Goal-state items | text versions of BIB-like episodes (agent preferences, then a violation) | A implicit; B explicit goal posterior in memory | accuracy on preference-violation items | B better where a preference must bind to a specific agent (a26, c20) |
| T9 Control arm | any scaffold step X | A with X; B with a no-op step of equal length | pass rate | count only the gain of A over B (b07) |
| T10 Phrase robustness | counting and comparison prompts, 4 wordings | arms of T1-T3 | variance across wordings | scaffold narrows variance (c08, c16) |

## 9. What does not transfer, and why

- **Looking-time evidence.** Our agent has no looking time. The lesson is methodological: surprise and novelty are confounded (b20), so a control arm is needed.
- **Innateness claims.** Whether newborns have number or objects does not change what a prompted model should do. Rival learning accounts (random-network tuning b19, V-JEPA b12) show the claim is not needed.
- **Helper preference and social evaluation.** Failed at scale (b01, b02). Build nothing on it.
- **ANS training for math.** About zero bias-adjusted (b06). Irrelevant to a model with a code tool.
- **Geometric reorientation.** Models do not walk rooms. The only transferable point is that a skill can depend on input format (a19), already covered by testing off-format.
- **Video and image benchmarks (IntPhys 2, GRASP, ConservationBench).** Our agent reads text. Those numbers show perception failure (c12: a text description helped), not text reasoning failure.
- **Fine-tuning results.** We do not train (c17, c18). They support that choice.
- **Piraha and Awet number-language findings.** Human culture questions, N=12 per group (d16), no implication for scaffolds.
- **Entity-tracking worries.** Current text models track well (d08), so a heavy object-permanence scaffold is not warranted.

## 10. Open questions

1. Is there a text-only test of permanence, conservation or perspective taking with scaffold vs plain at equal tokens? None found (gaps 1, 3).
2. How large is the gain of code counting over CoT counting at fixed tokens on text lists, across lengths? (d02 and d03 are different tasks.)
3. Do 2026 frontier text models keep the log-compressed magnitude errors? (c09 covers only 7-9B.)
4. Does object-based re-encoding help outside ARC grids (gap 8)?
5. Does a persistent goal state help LLMs on text BIB/AGENT items (gap 9)? No study found.
6. Original statistics of Xu and Spelke 2000, Xu 2003, Feigenson 2004 (gap 4), and Bremner 2017 sample sizes (gap 6).
7. Is there any ManyBabies-style test of number or object permanence (gap 5)? None found.
8. Does the helper result survive other paradigms (box, ball, reaching) at large N? MB4 tested only the hill (b23).
9. Do CoreCognition gaps persist for text-described items, and for reasoning models other than GPT-5 (d06 is one third-party run)?
10. Is the Piraha and Munduruku exact-number finding replicated or refuted? Only an intro summary was read (d16).

## 11. Sources

[V] = opened and read this run (full or large part). [M] = snippet, abstract or search summary only. "Secondhand" = read through another paper.

- [M] Spelke and Kinzler (2007) Core knowledge. https://onlinelibrary.wiley.com/doi/abs/10.1111/j.1467-7687.2007.00569.x (a01)
- [M] Xu and Spelke (2000) Large number discrimination in 6-month-old infants. https://doi.org/10.1016/S0010-0277(99)00066-9 (a02, d10)
- [V] Nikoloska (2008) Infants' numerical abilities and models of early enumeration (secondhand for Starkey, Wynn, Feigenson, Mix, Brannon, Xu). https://hrcak.srce.hr/file/63740 (a03-a14)
- [V] Izard, Sann, Spelke, Streri (2009) Newborn infants perceive abstract numbers. https://pmc.ncbi.nlm.nih.gov/articles/PMC2700913/ (a15-a17)
- [V] Spelke, Lee, Izard (2010) Beyond core knowledge: Natural geometry. https://pmc.ncbi.nlm.nih.gov/articles/PMC2897178/ (a18-a20)
- [V] Core knowledge and the emergence of symbols: the case of maps (2015). https://pmc.ncbi.nlm.nih.gov/articles/PMC4308729/ (a21)
- [V] Luo, Li, Deng (2025) The philosophical foundations of growing AI like a child. https://arxiv.org/abs/2502.10742 (a22)
- [V] Li et al. (2025) Core Knowledge Deficits in Multi-Modal Language Models (CoreCognition). https://arxiv.org/abs/2410.10855 ; https://arxiv.org/html/2410.10855v4 (a23, a24, b14, b15, c01-c04)
- [V] Shu et al. (2021) AGENT. https://arxiv.org/abs/2102.12321 (a25); [M] second listing (c26)
- [V] Gandhi, Stojnic, Lake, Dillon (2021) Baby Intuitions Benchmark. https://arxiv.org/abs/2102.11938 (a26); [M] NeurIPS PDF https://www.cs.princeton.edu/~bl8144/papers/GandhiEtAl2021NeurIPS.pdf (c19)
- [V] Piloto et al. (2022) PLATO. https://pmc.ncbi.nlm.nih.gov/articles/PMC9489531/ (a27); [M] https://www.nature.com/articles/s41562-022-01394-8 (c25)
- [M] Wikipedia: Number sense. https://en.wikipedia.org/wiki/Number_sense (a28)
- [V] Lucca et al. (2025) ManyBabies 4. https://doi.org/10.1111/desc.13581 (b01)
- [V] Schlingloff, Csibra, Tatone (2020) 15-month-old helpers. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7211864/ (b02; b03 secondhand)
- [V] Forecasting Replication Study Results from Meta-Analyses (2026). https://arxiv.org/pdf/2611.10943 (b04, b22)
- [V] Szkudlarek and Brannon (2017). http://dx.doi.org/10.1080/15475441.2016.1263573 (b05)
- [M] Qiu et al. (2021) ANS training meta-analysis. https://pubmed.ncbi.nlm.nih.gov/34694827/ (b06)
- [V] Slater, Bremner, Johnson, Hayes (2010). https://pmc.ncbi.nlm.nih.gov/articles/PMC4524733/ (b07; b25 secondhand)
- [M] Wakeley, Rivera, Langer (2000). https://www.researchgate.net/publication/12137324_Can_Young_Infants_Add_and_Subtract (b08)
- [V] Pupillometric violation-of-expectation study (2020). https://pmc.ncbi.nlm.nih.gov/articles/PMC7182173/ (b09)
- [M] Schneider et al. (2017) meta-analysis. https://doi.org/10.1111/desc.12372 (b10)
- [V] Xu, Regier, Newcombe (2015) adaptive cue combination. https://www.cs.utoronto.ca/~yangxu/xu_regier_newcombe_2015_reorientation.pdf (b11)
- [V] Garrido et al. (2025) V-JEPA intuitive physics. https://arxiv.org/pdf/2502.11831 (b12)
- [V] Bordes et al. (2025) IntPhys 2. https://arxiv.org/html/2506.09849 (b13, c05, c06)
- [V] Schulze Buschoff et al. (2024/2025) Visual cognition in multimodal LLMs. https://arxiv.org/pdf/2311.16093 ; https://arxiv.org/html/2311.16093 (b16, c15, c16)
- [V] Testolin, Hou, Zorzi (2025) Visual Enumeration. https://arxiv.org/abs/2402.03328 (b17)
- [V] NumerosityVLM (2026). https://arxiv.org/pdf/2608.15425 (b18)
- [V] Kim et al. (2021) Visual number sense in untrained networks. https://pmc.ncbi.nlm.nih.gov/articles/PMC7775775/ (b19)
- [M] Dunn and Bremner (2017). https://onlinelibrary.wiley.com/doi/10.1111/desc.12452 (b20)
- [M] Twyman and Newcombe (2010) and related. https://onlinelibrary.wiley.com/doi/full/10.1111/j.1551-6709.2009.01081.x (b21, d15)
- [M] Open Mind commentary on MB4 (2025). https://direct.mit.edu/opmi/article/doi/10.1162/opmi.a.29/132954/The-Study-of-Early-Social-Evaluation (b23)
- [M] Weihs et al. (2022) InfLevel. https://openreview.net/forum?id=9NjqD9i48M (b24)
- [V] Large-scale Generative AI Models Lack Visual Number Sense (2024). https://arxiv.org/html/2402.03328v1 (c07, c08)
- [V] Weber's Law in Transformer Magnitude Representations (2026). https://arxiv.org/html/2603.20642v1 (c09)
- [V] Number Representations in LLMs (2025). https://arxiv.org/html/2502.16147 (c10)
- [V] Quantification and object perception in multimodal LLMs (2025). https://arxiv.org/html/2511.08126 (c11)
- [V] GRASP (2023). https://arxiv.org/html/2311.09048 (c12)
- [V] ConservationBench (2026). https://arxiv.org/html/2603.07109 (c13, c14)
- [V] Schulze Buschoff et al. (2025) fine-tuning limits. https://arxiv.org/html/2502.15678 (c17)
- [V] Can VLMs learn intuitive physics from interaction? (2026). https://arxiv.org/html/2602.06033 (c18)
- [V] Zhi-Xuan et al. (2022) HBToM on BIB. https://arxiv.org/pdf/2208.02914 (c20)
- [V, abstract] Xu et al. (2024) LLMs and ARC, object-based representations. https://arxiv.org/abs/2305.18354 (c21); [M] summary (d18)
- [V, partial] Chollet (2019) On the Measure of Intelligence. https://arxiv.org/html/1911.01547 (c22)
- [V, abstract] Moskvichev et al. (2023) ConceptARC. https://arxiv.org/abs/2305.07141 (c23)
- [M] Rate-distortion view of number sense (2025). https://arxiv.org/html/2512.19450 (c24)
- [M] Probing Mechanical Reasoning in LVLMs (2024). https://arxiv.org/pdf/2410.00318 (c27)
- [V] Zhang et al. (2024) Counting Ability of LLMs and Impact of Tokenization. https://arxiv.org/abs/2410.19730 (d01)
- [V] Yu (2026) Prompting and execution-based methods. https://arxiv.org/abs/2605.03227 (d02)
- [V, partial] Liu (2026) Seeing vs. Counting. https://arxiv.org/abs/2611.08998 (d03)
- [V] Hasani et al. (2026) Mechanistic interpretability of counting. https://arxiv.org/abs/2601.02989 (d04)
- [V, intro and captions] Hasani et al. Understanding Counting Mechanisms. https://arxiv.org/abs/2511.17699 (d05)
- [V] EASI, Has GPT-5 achieved spatial intelligence? https://arxiv.org/abs/2508.13142 (d06)
- [V] Kim and Schuster (2023) Entity Tracking in Language Models. https://arxiv.org/abs/2305.02363 (d07)
- [V] Drozdz and Heilbron (2026) Entity tracking in sub-billion models. https://arxiv.org/abs/2608.18083 (d08)
- [V] Feigenson, Dehaene, Spelke (2004) Core systems of number. https://www.idi.ntnu.no/emner/it3105/oberlin/mathcog/number-sense/spelke-2004.pdf (d09)
- [M] Brannon et al. (2004) number bias. https://www.sciencedirect.com/science/article/abs/pii/S0010027704000526 (d11)
- [M] Bremner et al. (2017) object tracking account. https://www.sciencedirect.com/science/article/pii/S0022096517303223 (d12)
- [M] p-curve of infant numerosity studies (2020). https://doi.org/10.31219/osf.io/5rcxm (d13)
- [M] Cantrell and Smith (2013). https://pubmed.ncbi.nlm.nih.gov/23748213/ (d14)
- [V] da Silva Sinha et al. (2026) Awet number words. https://pmc.ncbi.nlm.nih.gov/articles/PMC13128774/ (d16)
- [V] Adriano et al. (2025) Geometric regularity independent of vision. https://pmc.ncbi.nlm.nih.gov/articles/PMC12618013/ (d17)
- [M] Negative search record for gaps 5, 7, 9 (d19).

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 12 established claims: 9 confirmed as written, 3 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **A14.08-K06** (now contested: a source does not say this). Slater et al. attribute the one-doll versus two-doll reversal (8 familiarisation trials, 3- to 5-month-olds) to Clearfield and Westfahl (2006) Experiment 3, not Cohen and Marks (2002), who only proposed the perceptual-familiarity interpretation.
- **A14.08-K09** (reworded: the sources support less). Margoni and Surian (as reported by Schlingloff et al.) only cautioned about the possibility of publication bias and found larger effects in Hamlin-lab studies; the forecasting paper reports 34.1 percent of literature estimates came from the Hamlin lab, which is a share, not a measured inflation; 16 of 32 is correct. Corrected claim: The prosocial-preference literature shows signs of possible publication bias and a lab effect (Hamlin-lab studies gave larger effects; 34.1 percent of the 138 literature estimates came from that lab), and the 15-month-old replication by Schlingloff et al. found 16 of 32 infants reaching for the helper.
- **A14.08-K20** (reworded: the sources support less). Fine-tuning paper: 2-4 block training partially transfers to 5-7 blocks; in-distribution is 0.78-0.83 (above humans), not ceiling; RL paper (same lab) reaches near ceiling but does not test tower sizes. Both papers share first author and lab. Corrected claim: Supervised fine-tuning (QLoRA) of VLMs on block towers lifts in-distribution accuracy to 0.78-0.83 (above the human mean 0.63), and RL (GRPO) on towers reaches near ceiling (0.943); both transfer poorly to real photos and other tasks, and tower-size transfer is partial (2-4 to 5-7 blocks) in the fine-tuning study and untested in the RL study (same lab).
- **A14.08-K04** (now single-source: only one opened source, code check).
- **A14.08-K14** (now single-source: only one opened source, code check).
