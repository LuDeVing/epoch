# Feature integration and visual search: deep document

*Subfield A07.07. Sources: evidence_a-d.jsonl (ids a01-a28, b01-b28, c01-c28, d01-d15), claims.jsonl (K01-K35), critique.md, all in this folder. Written 2026-12-07. Evidence ids are cited in brackets. Nothing here has been run on our bench; section 8 lists the tests.*

---

## 1. What it is

Visual search is the task of finding one target among distractors. Feature integration theory (FIT; Treisman and Gelade 1980) says the visual system works in two stages.

- **Stage 1, pre-attentive.** Basic features (colour, orientation, size, simple shape parts) are registered in parallel, in separate feature maps, across the whole display. No attention is needed. A target that differs in one feature "pops out".
- **Stage 2, focused attention.** To know that a colour and a shape belong to the same object, attention must be placed on one location at a time. Attention is the "glue". Conjunction targets (defined by two features together) need this glue, so search is serial and slows with every added item.

The test is the **search function**: reaction time (RT) against display size. The slope in ms per item is the measure. Flat means parallel. Steep means item by item. In the founding study the conjunction slope for "target absent" was about twice that for "target present". This was read as serial self-terminating search: on present trials you find the target halfway through on average; on absent trials you must check everything.

The theory also predicts illusory conjunctions (features recombined wrongly when attention is overloaded), texture segregation by single features but not by conjunctions, and that feature information can be known without knowing where it is.

**Later history in one line.** The strict parallel/serial split did not survive. Search is graded and guided by features, with "serial" slopes ranging from near 0 to over 80 ms/item. What survives: **guidance by a few coarse features is cheap; binding and recognising individual items is costly and limited** [a10, a11, b10, b11].

**Why this matters for our agent.** The agent reads ARC grids as text. Finding "the one cell or object with property X among many" is an everyday step. The human work gives three things: (1) a difficulty ordering (feature < conjunction < relation or spatial configuration); (2) a theory of why dense, similar-looking items break holistic processing (binding interference); (3) a set of remedies (guide by features, decompose, zoom or crop, serialise one object at a time). Studies from 2024 to 2026 show vision-language models (VLMs) follow the same ordering. **No study tests this on text ARC grids.** The transfer is by analogy only [critique, d15].

---

## 2. History and theories in depth

### 2.1 Before 1980
Search slopes were known from the 1960s and 70s. The Duncan and Humphreys rules (target-distractor similarity, distractor variability) predate FIT [b13]. Treisman built on psychophysics of feature detection, physiology of separate feature maps, and the cognitive view of attention as a limited resource [b16, abstract only].

### 2.2 Treisman and Gelade 1980 (opened: a01-a09, b01-b04)
Eight experiments, 5 to 8 subjects each.

- **Exp I.** Green T among green X and brown T (conjunction) versus a blue letter or an S among others (feature). Six subjects, display sizes 1, 5, 15, 30, three blocks of 128 trials per condition. Conjunction slopes: 28.7 ms/item present, 67.1 absent (ratio 0.43). Feature slopes: 3.1 present, 25.1 absent (ratio 0.12); colour 3.8 and shape 2.5 on present trials. The linear part explained over 99% of display-size variance. Scan rate about 60 ms/item. At display size 1, conjunction RT (422 ms) matched feature RT (shape 426, colour 446), so the cost is search, not general slowness [a01, a02, b01].
- **Practice.** Four subjects ran 7 sessions and two ran 13. Slopes and intercepts fell over the first 7 blocks, then levelled. Search did not become parallel [b02].
- **Exp II.** Easier or harder single comparisons changed the slope but kept it linear and kept the roughly 2:1 ratio. Difficult (T among X, green vs blue): 55.1 present, 92.4 absent (ratio 0.60). Easy (red O among N, red vs green): 20.5 and 39.5 (ratio 0.52). Two of six subjects were dropped for over 30% false negatives [a03, b03].
- **Exp III.** A target in the middle of the distractor range (medium ellipse among large and small) was slow, but its function was negatively accelerated, not linear. This rules out "target centrality" as the cause of the conjunction effect [a04].
- **Exp IV.** R among P and Q (R can be rebuilt from parts of P and Q) behaved like conjunction search (ratio 0.45). R among P and B (similar, but no recombination) had ratio 0.26. So it is recombination of features, not similarity alone [a05].
- **Exp V and VI.** Texture-boundary card sorting (5x5 letters, 8 subjects). Colour and shape boundaries cost about the same as a line control (face-up: line 14.5 s, colour 15.9, shape 16.2). A conjunction boundary cost 24.4 s (about 430 ms per card more); F(2,14)=42.2, p<.001. A disjunction of two features was only about 61 ms per card slower than single features [a06, a07].
- **Exp VII.** Boundaries from separable parts were found faster than boundaries from recombined parts (779 and 799 ms vs 978 and 1114 ms; five subjects) [a08].
- **Exp VIII.** Identity and location, brief displays tuned to 80% correct identity. Conjunctions needed 414 ms, features 65 ms. When the location report was wrong, identity for conjunctions was at chance; for features it stayed above chance (t(5)=7.0, p<.001). Features can be registered without knowing where [a09, b04].

About 14,000 citations by 2021 [a10].

### 2.3 The challenge: Guided Search and shallow slopes
- **Wolfe, Cave and Franzel 1989** [b05, b06]. Near-replication with 20 naive MIT undergraduates (red O among green O and red X; set sizes 8, 16, 32; 260 trials each). Mean slopes were 7.5 ms/item present and 12.6 absent, not 28.7 and 67.1. Half the subjects were under 6.0 ms/item; several were 2 to 4. The mean ratio (1.8) was still near 2:1. Triple conjunctions (colour, size, form) were nearly flat: 0.4 ms/item present, 1.2 absent, versus 5.2 and 10.0 for standard conjunctions (F(1,30)=26.7, p<.001). Each feature guides, so more guiding features make search easier. A "conjunction means serial" rule predicts the opposite.
- **Guided Search** (GS1 1989 to GS6 2021). Parallel feature maps feed a priority map. Top-down and bottom-up signals boost likely locations. Attention visits the peaks in order [a10, a11, b11].
- **Other early challenges.** Egeth 1984, Nakayama and Silverman 1986, McLeod 1988 and Quinlan and Humphreys 1987 all found conjunction searches more efficient than FIT predicts [a10].

### 2.4 Tests of the serial self-terminating claim
- **Ward and McClelland 1989** [b07]. The standard 2:1 pattern replicated (one-target ratio 2.25:1). But a two-target test rejected serial self-terminating search for negative trials: single-search time was 25.5 ms from positives and 25.6 from negatives, variance grew faster than linear, and a resource-limited parallel diffusion model fit.
- **Wolfe, Palmer and Horowitz 2010** [b08, b09]. About 112,000 trials, 9 to 10 observers per task, 4000 trials per task, set sizes 3, 6, 12, 18. The ladder of slopes: colour feature near 0, colour-orientation conjunction about 10 ms/item, spatial configuration (2 among 5s) 30 or more. Misses outnumbered false alarms 2.9:1 and rose with set size. RT distributions falsify simple serial self-terminating models. Absent/present ratio "somewhat above 2" (t(9)=1.7, p=.12 for conjunction). This is also the human benchmark Wick 2026 uses (about 75,910 trials).
- **Memory for rejected items.** Horowitz and Wolfe 1998: redrawing the display every 100 ms left target-present slopes unchanged. FIT-style sampling without replacement is probably too strong; GS6 allows modest memory [b12].

### 2.5 Guided Search 6.0 (Wolfe 2021) [a10-a15, b10, b11]
- Five guidance sources: top-down features, bottom-up salience, history or priming, value or reward, scene syntax and meaning. They combine into a priority map.
- Selection about 20 times per second (every 50-60 ms). Selected items enter an asynchronous diffusion for binding and recognition that takes over 150 ms per item, so several items are processed at once. A target-present slope of 30 ms/item implies about 60 ms true time per item (about 17 items per second) if search ends halfway on average.
- Typical slopes: feature about 1 ms/item; T among L 20-50 present, about 90 absent; search needing foveation about 250-350 ms/item.
- If half the items share the guiding colour, the slope halves. Priming by target features takes about 200 ms to develop. Only a couple of dozen attributes can guide [b10].
- **Quitting rule.** Absent-target search stops when a quitting signal passes an adaptive threshold set from feedback. A false negative raises the threshold by a large step; a true negative lowers it by one step. Upward step = downward step / (error goal x prevalence x 2). Simulation: 10,000 trials at each of five prevalence levels (.1 to .9), set sizes 5 to 20, error goal 8%. It reproduces the prevalence effect (rare targets missed more, absent responses faster) with little change in d-prime; slope ratio about 3 when memory is under half the set size [a12, a13].
- **Guidance is coarse and categorical.** A half-degree tilt is seen by early vision but does not guide; about 10-15 degrees are needed (Foster and Ward 1991; Wolfe et al 1992). Duncan and Humphreys: larger target-distractor difference and smaller distractor-distractor difference give stronger guidance [a14].
- **Hybrid search.** People can hold up to 100 target templates in memory and still search a display efficiently, because a guiding template (few basic features) is separate from a target template (exact identity). RT grows with the log of memory-set size. Unrelated working-memory load did not impair it (Drew et al. 2015) [a15].

### 2.6 Other theories and refinements
- **Log-slope pop-out.** Even feature search is not flat: RT rises with the log of set size (Buetti, Cronin, Madison, Wang, Lleras 2016), explained by Target Contrast Signal Theory, a diffusion comparison of each item with the target. Heterogeneous distractors add cost [a16].
- **Familiarity** (Wang, Cavanagh and Green 1994) [a19]. Same low-level features, different slopes. Unfamiliar shapes 82 ms/item; the same shapes rotated into familiar 2 and S, 31; a familiar target (N or Z) among unfamiliar distractors about 46; an unfamiliar target among familiar distractors about 1.5 (parallel).
- **Relational search and CASPER** (Heaton 2023) [a17]. Relational search slope about 85 ms/item (Logan 1994), about 3 times the T&G conjunction slope, with no practice benefit. CASPER models rounds of parallel evaluation with serial attention (seven experiments: four main, three replications). Wolfe et al 1989 found conjunction functions negatively accelerated.
- **Rival accounts without serial attention** [b14, b15, b16: abstracts only]. Fixation-based search (Hulleman and Olivers 2017): the unit is the fixation; items inside the functional field are processed in parallel. Signal detection theory with noise per item (Palmer, Verghese and Pavel 2000): set-size effects without limited capacity or serial scanning; high-threshold theory fails in almost all cases.
- **Real images** (Petilli et al. 2025) [a18]. A seven-layer CNN (VGG-F) computed target-distractor and distractor-distractor similarity for real images and predicted human search (40 participants, set sizes 3, 6, 9). The Duncan-Humphreys principles hold for real objects, continuously, not as a switch.

---

## 3. Core findings with exact numbers

Status: **E** established (two or more independent sources), **S** single source, **C** contested. K ids are from claims.jsonl.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Conjunction search is steep and linear; absent slope about twice present | 28.7 (present), 67.1 (absent) ms/item, ratio 0.43; N=6; 3 blocks of 128 trials | Treisman and Gelade 1980 [a01, b01] | E (K01) |
| Feature search is near flat | 3.1 (present), 25.1 (absent) ms/item; colour 3.8, shape 2.5 | T&G 1980 [a01, b01] | E |
| Conjunction cost is not general slowness | Display size 1: conjunction 422 ms vs shape 426, colour 446 | T&G 1980 [a02] | E |
| Practice did not make conjunction parallel | 4 subjects 7 sessions, 2 subjects 13 sessions; slopes fell then levelled | T&G 1980 [b02] | S (K04) |
| Easier or harder comparisons change slope, keep linear and 2:1 | Difficult 55.1/92.4 (0.60); easy 20.5/39.5 (0.52) | T&G Exp II [a03] | E (K05) |
| Recombination of parts, not similarity alone, gives conjunction-like search | R in P+Q ratio 0.45 vs R in P+B 0.26 | T&G Exp IV [a05] | S |
| Texture boundary by one feature is immediate, by conjunction is not | Face-up: line 14.5 s, colour 15.9, shape 16.2, conjunction 24.4; F(2,14)=42.2 | T&G Exp V [a06] | S |
| Brief-display identity of conjunctions needs far more time | 414 ms vs 65 ms for 80% correct | T&G Exp VIII [a09, b04] | S |
| Conjunction identity at chance when location is wrong | Features stay above chance, t(5)=7.0, p<.001 | T&G Exp VIII [a09] | S |
| Later work finds much shallower conjunction slopes | 7.5 present / 12.6 absent (N=20); about 10 (about 112,000 trials) | Wolfe et al. 1989, 2010 [b05, b08, b09] | E (K02) |
| Triple conjunctions easier than double | 0.4/1.2 vs 5.2/10.0 ms/item | Wolfe et al. 1989 Exp 9 [b06] | E (K06) |
| Serial self-terminating model rejected | One-target ratio 2.25:1; 25.5 vs 25.6 ms single-search time | Ward and McClelland 1989 [b07] | E (K03) |
| Memory for rejected items is weak | Redrawing every 100 ms left slopes unchanged | Horowitz and Wolfe 1998 via GS6 [b12] | E |
| Guidance is coarse | 10-15 degree difference needed to guide | GS6 [a14] | S (K07) |
| Familiarity cuts slope with same features | 82 to 31 ms/item | Wang et al 1994 [a19] | S (K08) |
| Pop-out is not perfectly flat | RT rises with log of set size | Buetti et al 2016 via Wolfe 2020 [a16] | S (K09) |
| Relational search is steeper | About 85 ms/item | Logan 1994 via Heaton 2023 [a17] | S (K26) |
| Rare targets missed more; absent responses faster | 10,000 simulated trials x 5 prevalence levels; zROC slope 0.77 vs about 0.6 in literature | GS6 [a12, a13] | S (K27) |
| Hybrid search stays efficient to 100 templates (humans) | RT grows with log of memory set | Wolfe 2012 via GS6 [a15] | S |
| **Frontier VLMs: feature effort flat, conjunction effort rises** | Feature at most 0.5 tokens/item; conjunction present 4.98 (GPT-5.5, CI 3.91-6.06), 2.76 (Sonnet 4.6 thinking, CI 2.10-3.41), 0.90 (Opus 4.8, CI 0.34-1.46); 25 trials per cell, 400 displays | Wick 2026 [c01, a20] | S (K11) |
| VLM effort tracks human RT over 16 cells | GPT-5.5 r=0.73 (p=0.001, Spearman 0.91); Sonnet 4.6 thinking 0.63 (p=0.009); o4-mini 0.37 n.s.; Opus 4.8 0.21 n.s. | Wick 2026 [c03] | S |
| Models spend more on present than absent trials (humans the reverse) | Human 25.7 absent vs 9.2 present (2.8x); GPT-5.5 4.98 present vs 2.94 absent; Opus 4.8 0.90 vs 0.07 | Wick 2026 [c04, b18] | S (K10) |
| Weak or non-deliberating models fail conjunction at 32 items | GPT-4o 0.50, o4-mini 0.54, Sonnet 4.6 standard 0.90, Sonnet 4.6 thinking 0.98, Opus 4.8 0.98, GPT-5.5 0.98; feature perfect for all; errors were misses | Wick 2026 [c02, d04, d05]; Burden 2025 [d03] | E (K12) |
| Thinking adds accuracy at high load only | 0.90 vs 0.98 (22.5 vs 24.5 of 25; not significant alone) | Wick 2026 [d04] | S (K33) |
| Conjunction cost is not low resolution | Blurring did not break either frontier model; GPT-5.5 effort a shallow U | Wick 2026 [c05] | S (K14) |
| Spatial-configuration search (T among L): one model serial-like, one reflex | GPT-5.5 absent 80 tokens at 4 items to 422 at 32 (12.5 tokens/item, CI 10.0-15.0), present slope 3.8, accuracy 0.96 at 32; Opus 3-4 tokens at all sizes | Wick 2026 [c06] | S |
| Counting: no human-style subsequent-search miss | Exact count 0.967 (Claude), 0.993 (GPT-5.5); reported vs true slope 1.015 and 0.992 | Wick 2026 [c07] | S |
| Tilted-among-vertical asymmetry in models runs the other way from humans | GPT-5.5 100/100 both ways, median 241 vs 69 tokens, 7.0 tokens/item (CI 4.8-9.1); Opus hard-direction absent 51/100 (chance) vs 96/100 | Wick 2026 [c08] | S |
| Pop-out perfect and flat; conjunction falls from about 90% at 5 objects | GPT-4V, GPT-4o, Gemini Ultra 1.5, Sonnet 3.5; 1000 images per condition; 4-50 distractors | Campbell/Joshi et al. 2024 [a25, c09] | E (K15) |
| Independent human plus MLLM study confirms the ordering | Humans n=1,250, 157,042 trials; Spearman 0.91 (human RT vs MLLM error), 0.82 (human error); 18 cells; MLLM absent errors over 50% at 256 items vs 9% present | Delft 2026 [d01] | E (K32) |
| GPT-4o shows pop-out and conjunction cost like 90 humans | Disjunctive 85%, r=0.017 flat; shape conjunctive r=-0.267; shape-colour r=-0.244 (both p<.001); small circles only 43% | Burden et al 2025 [b21, d03] | E (K32) |
| Fine-tuning on conjunction helps but not to pop-out | 10, 100, 1000 examples; gains held at 50-99 distractors | Burden 2025 [b22] | S |
| VLM accuracy falls where human RT is long | Geometry r=-0.73 (p=3.5e-7); enumeration r=-0.97 (p=8.2e-5) | Budny et al 2025 [b24, c12] | S (K18) |
| CoT and reasoning help only if objects can be named one at a time | Distinct colours: CoT t=7.79, reasoning t=13.81, 99.7%; overlap: p>0.5 | Budny 2025 [c13] | S (K18) |
| Image tools help only when objects can be cropped apart | o3 with tools 100% separated; no gain overlapping (p>0.1) | Budny 2025 [c14] | S (K20) |
| Simple spatial relations: decoding failure, not encoding | Mean 58.07% over 4 VLMs, best 77.84%; linear probes 99.47%; slow-thinking 71.59 vs 72.75 | Rahmanzadehgervi 2024 [a27, c15, c16] | S (K17) |
| Visual distractors lower accuracy without longer reasoning | Mean tokens 397.4, 378.5, 370.7, 361.0 for 1-4 distractors; accuracy near zero when distractor attribute ratio is over 50% | Bae et al 2026 [d11] | S |
| Crop or zoom loop raises accuracy on small targets | LLaVA-1.5 V* 42.41 to 62.30; TextVQA 47.80 to 56.06; Zoom-Refine +3-5 on MME-Realworld; MIMO-Bench 39.5 to 48.2 (oracle crops) | [c17, c19-c22, d12] | E (K19); conditional (K34) |
| Object list nearly doubles GPT-4 on simple ARC | 13 to 23 of 50; 81 to 97 of 400; Mini-ARC 35 to 45 of 149 | [d06] | S (K30) |
| Text serialisation biases perception by direction | JSON average 86.00% over 5 ARC tasks; row-only 60.61, column-only 70.00, ASCII 87.32 on one task | [d06, d07] | E (K29) |
| ARC accuracy falls with grid size | Over 400 pixels (20x20): o3-mini solved 3, QwQ-32B none under baseline | KAAR [d08] | S (K31) |
| In-prompt skill selection decays with library size | Over 90% up to 20 skills, about 20% at 200; kappa 91.8, gamma 1.72 (GPT-4o-mini) | [d09] | C (K28) |
| CNNs and ViTs do not show human pop-out | d-prime falls with set size, exponent -0.5 to -1; ViT attention no better than feature maps | Poder 2017, 2021, 2023; Mehrani and Tsotsos 2023 [b25, b26, b28, c23, c24] | E (K21) |
| Guided, eccentricity-aware CNN matches asymmetry direction | 5 of 6 experiments | Gupta 2021 [b27] | S (K22) |
| Tilted-among-vertical asymmetry replicates in humans | N=78, oblique 1.24 s, vertical +0.26 s, t=25.82 | Beukelman 2024 [c25] | S (K23) |

---

## 4. Mechanisms and models

Written so an engineer can implement each piece. "Agent analogue" lines say what it would look like on a text grid.

### 4.1 FIT as a two-stage pipeline
1. Compute feature maps in parallel: one per feature dimension (colour, orientation, size). Each map says "feature F is present somewhere", with weak location information.
2. A master map of locations links to all feature maps.
3. A spotlight visits one location, binds the features there, and passes the object to recognition.
4. RT = intercept + (items checked) x (time per item). Target present: on average half the items checked. Target absent: all checked. Predicted ratio 1:2.
5. A pure feature target is detected by watching one feature map for activity, so cost is flat.

**Agent analogue.** Feature stage = a cheap programmatic filter (code selects all cells of colour c). Conjunction stage = a per-object check. This matches "code selects, model fills a slot" (SCHEMA section 1).

### 4.2 Guided Search as a priority-map algorithm [a10, a11, b11]
- Inputs per location: bottom-up salience, a top-down score per guiding feature (target colour, size, orientation), a history or priming boost, a reward boost, a scene-prior boost.
- Priority(location) = weighted sum of these plus noise.
- Loop: pick the highest-priority location (20 per second). Start an asynchronous recognition diffusion (over 150 ms); several are in flight at once. Stop when one reaches the target boundary (present) or the quitting signal reaches threshold (absent).
- Slope = (items examined before the target is found) x (time per item) / (parallel overlap). Guidance that removes half the distractors halves the slope [b10].
- Triple conjunctions work because three guiding signals raise the target's priority over distractors [b06].
- **Agent analogue.** Order candidate cells or objects by how many query features they share, and check those first. This is an explicit sort in code.

### 4.3 Quitting rule [a12, a13]
```
threshold T (adaptive); signal Q accumulates per item rejected
if Q >= T: respond "absent"
after a miss (false negative): T += big_step
after a correct absent:        T -= small_step
big_step = small_step / (error_goal * prevalence * 2)
```
With rare targets big_step is large, so the model turns conservative after misses; early misses are still frequent. This matches human prevalence effects.

**Agent analogue.** "No such object" answers need a minimum check budget set by code (for example, the number of candidate cells checked must pass a count). Not tested; see UNKNOWNS.

### 4.4 Similarity rules (Duncan and Humphreys) [a14, b13, a18]
Search efficiency depends on target-distractor (TD) similarity and distractor-distractor (DD) similarity. Large TD difference helps; large DD difference hurts. Petilli 2025 quantified this with CNN-layer similarity on real images.

**Agent analogue.** Near-identical colours in ARC are a TD-similarity problem. A mix of distractor colours is a DD-heterogeneity problem. Effort should scale with both, not with item count alone.

### 4.5 Target Contrast Signal Theory [a16]
Each distractor is compared with the target by a diffusion process. Total RT grows with the log of set size, with a larger term when contrast is low. Pop-out is log-flat, not flat.

### 4.6 CASPER and relational search [a17]
Rounds of parallel evaluation of all items plus serial attention to selected items. Relational targets (for example, "the item bigger than its neighbour") run at about 85 ms/item, about 3 times the T&G conjunction slope, with no practice gain. ARC rules are almost always relational.

### 4.7 Binding interference in neural networks [c26, c28, a25]
Greff, van Steenkiste and Schmidhuber 2020 split binding into segregation (form object representations from raw input), representation (keep them separate) and composition (reason over them). Networks that share features across objects get interference when many objects are present, unless something serialises them. Campbell and Joshi 2024 use this to explain why conjunction accuracy falls with object count and pop-out does not. Feature triplets (for example green X, green square, red X) drive scene-description errors [c10]. Counting capacity is near the human subitizing range (about 4 to 6 objects) and best in high-entropy (low-interference) scenes.

**Implementable form.** (1) Segment the grid into objects in code (connected components by colour). (2) Hold them in a list with a fixed record (id, colour, bbox, size, shape hash). (3) Apply the query over the list one record at a time, or by code. This is the object-list test in [d06].

### 4.8 Zoom and crop loops [c17-c22, d12, d13]
- **V*** [c17]. Ask, notice missing detail, search with language-based cues, store found targets in a visual working memory, answer. LLM world knowledge shortens search: 6.62 steps with the full method versus about 7-11 for sequential or random search [c18].
- **Training-free crop** [c19, c20]. Use the model's own attention map to choose a crop and zoom. LLaVA-1.5 V* 42.41 to 62.30; TextVQA 47.80 to 55.17 (relative attention) or 56.06 (gradient attention); POPE 85.27 to 87.25. Large-concept benchmarks (GQA, VQAv2) moved 1 point or less. Cause shown by a ground-truth crop control: accuracy fell 24 and 23 points (BLIP-2, InstructBLIP) and 11 and 12 (LLaVA-1.5, Qwen-VL) between large and small answer regions.
- **Zoom-Refine** [c22]. Propose a box from the first answer, crop at full resolution, refine. InternVL3-78B +3.60 weighted on MME-Realworld reasoning.
- **Adaptive zoom** [c21]. Zoom only when the global view is not enough: 75% fewer zoom operations on V* Bench, V* score 90.1.
- **Gating** [d13]. Crop gains were +21.0 and +19.2 points on HR-Bench single-object questions and small or negative elsewhere. A gate decides when to zoom.

**Agent analogue.** Zoom = give the model a text sub-grid (rows r0..r1, columns c0..c1) in place of the whole grid. The cheapest form: code prints the region around a located candidate.

### 4.9 Serialisation formats [d06, d07]
A 2D grid written as text is flattened to 1D. Row-only text makes horizontal structure salient and vertical structure hard; column-only text does the reverse. JSON or ASCII with separators does best on sparse features. Combining modalities raised median execution similarity from about 0.42 (image only) to about 0.69 [d07].

---

## 5. What holds up

### 5.1 Held up
- **Feature < conjunction < spatial configuration or relation ordering.** Replicated many times in humans (Wolfe 1989, 2010; Ward and McClelland 1989; Heaton 2023) and in VLMs (Campbell 2024, Burden 2025, Wick 2026, Delft 2026) [K01, K32].
- **Similarity and heterogeneity rules.** Hold in T&G Exp II, in real-image work (Petilli 2025), and in MLLMs, where heterogeneous or conflicting distractors hurt more than in humans [K05, d02, d11].
- **Guidance by several features.** Triple conjunctions are easier than double [b06, b10].
- **Practice reduces but does not remove the cost** in the founding study (7 to 13 sessions) [b02]. Single-source.
- **Asymmetry** (oblique among vertical harder) replicates in humans (N=78, 1.24 s vs +0.26 s) [c25] and appears in a guided CNN [b27].

### 5.2 Did not hold up, or needs a new reading
- **A clean parallel/serial dichotomy.** Conjunction present slopes range from 0.4 to 28.7 ms/item depending on stimuli and observers. Wolfe: graded guidance, not two modes [K02].
- **Serial self-terminating search without memory.** Rejected by the two-target test and by RT distributions [K03].
- **The strict 2:1 ratio.** Often near 2:1, but T&G's own ratios ran 0.26 to 0.60 (present over absent), and GS6 simulation gives about 3 when memory is under half the set [a12]. It does not mark one mechanism.
- **Perfectly flat pop-out.** It is log-like [a16].
- **Familiarity-free.** Familiar items change slope with identical low-level features [a19].

### 5.3 Contested
- **Whether "serial" describes anything real.** Fixation-based [b14] and signal-detection [b15] accounts reproduce set-size effects without serial attention [K24]. We only had abstracts.
- **Whether networks lack binding.** Greff's framework is a review [c26]. Decomposition helps Sonnet 3.5 but not Gemini Ultra [K16]. Not retested on 2025-26 models [K35].
- **Hybrid-search flatness for agents** [K28]. Human log growth up to 100 items does not carry to in-prompt LLM skill selection (above 90% to 20 skills, about 20% at 200) [d09]. The mechanisms differ; this is a difference, not a refutation.

### 5.4 Moderators
- **Target-distractor similarity** and **distractor heterogeneity** (the largest) [a03, a14].
- **Number of guiding features** (one versus three) [b06].
- **Observer and stimulus.** Naive observers and clearer stimuli gave shallower slopes (7.5 vs 28.7) [b05].
- **Familiarity** [a19]; **prevalence** [a12]; **fixation** (foveation gives 250-350 ms/item) [b11].
- **For VLMs: model type.** Adaptive-thinking models decline to deliberate (Opus 4.8 about 5 tokens per trial) [c27]. Weak or non-thinking models guess at chance at 32 items [c02]. Light MLLMs show large present/absent biases [d01]. Object overlap removes the benefit of CoT and tools [c13, c14].

### 5.5 Interventions that worked
| Intervention | Result | Where |
|---|---|---|
| Thinking enabled (Sonnet 4.6) | 0.90 to 0.98 on conjunction at 32 items (25 trials per cell) | [d04] |
| Reasoning training or CoT when objects can be named one at a time | 99.7% (distinct colours) | [c13] |
| Image tools (crop, rotate) when objects can be isolated | 100% on separated conditions | [c14] |
| Attention-guided crop | LLaVA-1.5 V* 42.41 to 62.30 | [c20] |
| Zoom-Refine | +3 to +5 on MME-Realworld; +2.9 to +5.0 on HR-Bench 8K | [c22] |
| Oracle crop on crowded similar instances | 39.5 to 48.2 (768 px), 48.9 (512 px) | [d12] |
| Object list instead of raw grid (GPT-4, ARC) | 13 to 23 of 50; 81 to 97 of 400 | [d06] |
| Combining serialisations or modalities | Median execution similarity about 0.42 to about 0.69 | [d07] |
| Fine-tuning on conjunctive search (GPT-4o) | Gains held at 50-99 distractors, below pop-out | [b22] |
| Spacing shapes apart (BlindTest) | Near 100%; simplified versions +63 on counting overlaps for Sonnet-3 | [c15, c16] |
| Splitting an analogy into separate images | Sonnet near ceiling; Gemini Ultra poor | [a26, c11] |

### 5.6 Interventions that did not work
- **Slow thinking for pixel-level relations.** Slow-thinking VLMs 71.59% vs regular 72.75% on BlindTest [c16].
- **CoT and reasoning on overlapping objects.** No significant gain (p>0.5) [c13].
- **Image tools on overlapping objects.** No gain (p>0.1) [c14].
- **Telling the model to focus on the target.** Gains of only 0.5-1.2 points (Idis-perception) and 1.8-4.0 (Waterbirds) [d11].
- **Fine-tuning transfer to shape-colour conjunction.** None [b22].
- **More reasoning against visual distractors.** Mean response length fell from 397.4 to 361.0 tokens as distractors rose from 1 to 4; accuracy fell with distractor share [d11]. Models do not automatically spend more.
- **Decomposition on Gemini Ultra** [c11].

### 5.7 Reading Wick 2026 critically
- One preprint supplies K11 (feature flat, conjunction rising in tokens), K10 (reversed absent/present order), K13 and K33. It is correctly marked single-source. Cells have 25 trials. CIs overlap for some models. Reasoning tokens as an RT proxy breaks for adaptive models [critique].
- Delft 2026 and Burden 2025 independently support the ordering but use older or light models and no reasoning-token measure [d01, d03].

---

## 6. Language models

### 6.1 Frontier VLMs on the T&G design (Wick 2026) [a20-a24, c01-c08, c27, d04, d05]
Task: red T among black Ts (feature) versus red T among red Ls and black Ts (conjunction). Set sizes 4, 8, 16, 32. 25 trials per cell, 400 displays. Human benchmark: Wolfe et al. 2010 (about 75,910 trials). Effort = reasoning tokens.

| Model | Feature slope (tokens/item) | Conjunction present slope (tokens/item) | Conjunction accuracy at 32 items |
|---|---|---|---|
| GPT-5.5 | at most 0.5 | 4.98 (CI 3.91-6.06) | 0.98 |
| Sonnet 4.6 with thinking | at most 0.5 | 2.76 (CI 2.10-3.41) | 0.98 |
| Opus 4.8 | at most 0.5 | 0.90 (CI 0.34-1.46); median about 5 tokens per trial | 0.98 |
| Sonnet 4.6 standard | not recorded | not recorded | 0.90 |
| o4-mini | at most 0.5 | no reliable rise | 0.54 |
| GPT-4o | at most 0.5 | no reliable rise | 0.50 |

- Feature search was perfect for every model at every size. Conjunction errors were misses; false alarms were near zero (K12).
- Effort tracks human RT across 16 matched cells only for models that really deliberate: GPT-5.5 r=0.73, Sonnet 4.6 thinking r=0.63; not o4-mini (0.37) or Opus 4.8 (0.21).
- **Reversal.** Humans work about 2.8 times harder to confirm absence (25.7 vs 9.2 ms/item). GPT-5.5 spent more on present trials (4.98 vs 2.94); Opus 4.8, 0.90 vs 0.07.
- **Blur control.** Neither frontier model broke at any blur level, so the cost is search, not seeing.
- **T among L (no colour cue).** GPT-5.5 absent-trial effort rose from about 80 to 422 tokens (12.5 tokens/item). Opus stayed at 3-4 tokens and stayed correct: it treats the task as a reflex.
- **Counting 1-4 Ts.** Exact count 0.967 (Claude) and 0.993 (GPT-5.5). No human-style subsequent-search miss; models pay in tokens (GPT-5.5 over 1000 tokens per trial on the hardest trials).
- **Asymmetry.** GPT-5.5 100/100 both ways but 241 vs 69 median tokens. Opus 4.8 51/100 on the hard absent direction (chance) vs 96/100 on the mirror. The prompt wording differed between directions, a confound.

### 6.2 Earlier VLMs by accuracy (Campbell and Joshi 2024) [a25, a26, c09-c11, c28]
GPT-4V, GPT-4o, Gemini Ultra 1.5, Claude Sonnet 3.5; 2D sprites and 3D Blender scenes; 1000 images per condition; 4 to 50 distractors; half target-present. Disjunctive: perfect at any count. Conjunctive: about 90% at 5 objects, then falling. Counting capacity near 4-6 objects; errors highest in low-entropy scenes and with many feature triplets. Decomposed relational match-to-sample (200 trials, 64 stimuli): Sonnet near 100% on most; Gemini Ultra 56% (CI 49-64) and 60% (CI 53-67) on analogy; GPT-4V 80% (CI 73-84) and 91% (CI 86-94).

### 6.3 Independent human-matched studies
- **Delft 2026** [d01, d02]. 1,250 humans (157,042 trials); light MLLMs (gemini-2.0-flash-lite, gemini-2.5-flash-lite with thinking budget 0, gemma-3-27b-it); 9 conditions x 7 set sizes (4-256) x 2D/3D; 6,300 images; 10 prompt variants, 188,998 calls. Spearman rho 0.91 (human RT vs MLLM error) and 0.82 (human error vs MLLM error) over 18 pooled cells. MLLM errors about 9% on present but over 50% on absent trials at 256 items. A heterogeneous conjunction (C8) hurt MLLMs more than the plain conjunction (C7), unlike humans. Triple conjunction (C9) gave misses but near-perfect absent accuracy.
- **Burden 2025** [b21, b22, d03]. GPT-4o follows 90 humans: disjunctive 85% flat (r=0.017, p=.249); conjunctive r=-0.267 and -0.244 (both p<.001). Circle sizes: large 83%, medium 72%, small 43%, so pop-out is not guaranteed for small circles. Claude Sonnet 3.5 disjunctive 68%, Llama 3.2 90B 55%. Fine-tuning gains held out to 99 distractors but stayed below pop-out.
- **Budny 2025** [b24, c12-c14]. GPT-4o, Claude Sonnet 3.7, Llama 4 Maverick, Qwen2.5-VL. Model accuracy against human RT: geometry r=-0.73, enumeration r=-0.97. Unique colours help models more than humans.

### 6.4 Distractor and grid-size effects
- Visual distractors reduce accuracy without longer reasoning (Bae 2026, over 277k images): tokens fell from 397.4 to 361.0 for 1 to 4 distractors; accuracy near zero once the distractor attribute ratio exceeds 50% [d11].
- Many same-category instances hurt attribute binding and counting (MIMO-Bench, 3,802 items; mean accuracy 39.5) [d12].
- ARC accuracy drops with image size: over 400 pixels, o3-mini solved 3 problems and QwQ-32B none under the baseline; KAAR reduces the loss [d08]. Grid size confounds every conjunction test.

### 6.5 ARC text-grid studies
- Object list (GPT-4, 2023): 13 to 23 of 50 simplest ARC tasks; 81 to 97 of 400; Mini-ARC 35 to 45 of 149; 1D-ARC move-3-pixels 16 to 49 of 50. The horizontal versus vertical gap disappears. Objects came from a task-tuned best-fit abstraction, so the gain is an upper bound; touching or overlapping objects were not tested [d06].
- Row-only text finds horizontal features, column-only finds vertical; JSON reached 100% on three of five ARC perception tasks (average 86.00%) [d07].

### 6.6 CNNs and ViTs
Pretrained CNNs do not pop out: d-prime falls with set size, exponent -0.5 to -1 (set sizes 1-8, 2000 images per run) [b26, c23]. A VGG16 guidance model underestimates human feature guidance [b25, c24]. ViT attention does not find singletons better than feature maps (scored at 15, 25, 50, 100 fixations) [b28]. Guided, eccentricity-aware CNNs match human asymmetry direction in 5 of 6 experiments [b27]. The Jain 2025 eccNET work was read only at abstract and introduction level [a28].

### 6.7 What this says
1. The ordering feature < conjunction < relation transfers to models, strongly in accuracy, and in tokens for models that deliberate.
2. Where the human stopping pattern differs, the model pattern is not stable (reversal in Wick, extreme biases in Delft).
3. Aids work when objects can be separated (crop, name one at a time, object list) and do not work under overlap.
4. Effort is an unreliable measure for adaptive models, so accuracy is safer.

---

## 7. What our agent should take

Schema part key: G = guardrail, S = state, O = operator, memory. Marks follow SCHEMA.md: [E] established, [S] single-source, [C] contested.

### Add now (established)

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| A1 | **Use feature < conjunction < relation as a difficulty ordering for the S0 gate.** Do not hard-code a serial/parallel switch; scale effort with how many guiding features the query offers (triple conjunctions are easier than double). | S0 / G12 | [E] | K01, K02, K06, K32; a01, b05, b06, b08, d01, d03 |
| A2 | **Do not model scanning as exhaustive with memory. Log checked cells to avoid loops, but allow revisits.** Strict serial self-terminating search is rejected for humans. | S4 bookkeeping | [E] | K03; b07, b12, a10 |
| A3 | **Count similarity and heterogeneity as difficulty.** Items similar to the target, or a mix of distractor colours, cost more than count alone predicts. | S0 / O6 | [E] | K05; a03, b03, b13, a14, d02, d11 |
| A4 | **Treat many similar objects as a binding risk and segment into an object list in code before reasoning (a standing S2 step, not a model operator).** The failure with many objects is [E]; the size of the gain from object lists (GPT-4, task-tuned tool) is [S] and needs our own test (U2). Touching objects are untested. | S2 / O6 | [E] failure; [S] gain size | K15, K30; a25, b23, c09, c28, b21, d01, d03, d06 |
| A5 | **Read grids in two serialisations (row-wise and column-wise, or JSON plus ASCII) and compare coordinates before acting.** Single-direction text biases perception. | S2 / S8 | [E] | K29; d06, d07 |
| A6 | **Do not run weak or no-thinking settings on dense grids; set the thinking floor by display density, not one flat value. Do not use token count as the difficulty proxy for adaptive-thinking models.** The failure at chance for weak models is [E]; the density scale rule is [S] (U7). | G11 / G12 | [E] failure; [S] rule | K12, K33, K13; c02, d04, c27, d11 |
| A7 | **Never assume the model gets free pop-out; measure single-feature search on our own inputs** (GPT-4o small circles 43%; CNNs and ViTs show no pop-out). | G7 | [E] | K21; b25, b26, c23, c24, b28, b21 |

Zoom or crop is established for natural images (K19) but has no ARC test, so it is in "Test first", not here.

### Test first (single-source or contested)

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| T1 | Agent tokens and accuracy per added cell for feature versus conjunction versus relational targets on ARC-like text grids (replicates Wick 2026 on our inputs; gap 1). | S0 gate input | [S] | K11, K26; a20, c01, a17 |
| T2 | Forced serial listing of objects by the model versus holistic answering, with touching or overlapping objects as the stress case. | S2 / O3 / O6 | [S] | K18, K25, K30; c13, c26, d06 |
| T3 | Crop or sub-grid zoom as text at equal tokens, with a break-even grid size, and a gate that skips touching objects. | O6 | [S] | K19, K20, K31, K34; c20, d08, d12, d13 |
| T4 | Minimum check budget before a "no such object" answer; vary the share of absent items. | G (stop) / S8 | [S] | K10, K27; a12, a13, d01, d05 |
| T5 | Decomposition into separate views, on two model sizes of the current family. | O3 | [C] | K16, K35; a26, c11, d14 |
| T6 | Stored rule library with indexed retrieval versus flat in-prompt listing (5 versus 50 templates). | memory | [C] | K28; a15, d09 |
| T7 | A one-line lesson of a conjunction scan lowering token use on repeated tasks. | memory | [S] | K04; a02, b02 |
| T8 | Near-identical colours: does the agent confuse them or overspend? | S2 / O6 | [S] | K07; a14, a15 |
| T9 | A programmatic check on pixel-level relations instead of reasoning alone. | S8 / G3 | [S] | K17; a27, c15, c16 |
| T10 | Search order guidance: check cells that share most query features first. | O6 / S4 | [S] | K06; b06, b10 |

---

## 8. Concrete tests on our bench

All tests: **both arms at equal tokens** (G7). Same model and same budget cap per item. Log tokens per state (SCHEMA section 6). With a thinking-capable model, also run with thinking off, to separate competence from effort. Control grid cell count in every test, since it confounds everything [d08].

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| **B1: feature versus conjunction effort** (U1) | Synthetic ARC-like text grids. Query "is there a cell or object that is [colour]" (feature), "[colour] and [shape or size]" (conjunction), and a relational query. Sizes 5x5 to 30x30, half target-absent, 25 or more items per cell. | Thinking off vs thinking on | Accuracy and tokens per added cell; slope with CI; absent versus present | Feature slope near 0; conjunction positive; relation steeper. Accuracy loss at large sizes with thinking off (as 0.90 vs 0.98 in [d04]). |
| **B2: object list first** (U2) | Real ARC tasks, with a touching-object subset. | A: raw grid. B: code-made object list plus grid. C: model writes its own list. | Solve rate; solve rate on the touching subset | B above A (the 2023 GPT-4 gain was +10 to +20 points with a task-tuned tool); gain drops on touching objects; C between A and B. |
| **B3: two serialisations** (U5) | ARC perception questions (find lines, give coordinates). | A: one serialisation. B: row-wise plus column-wise, mismatch triggers a code check. | Coordinate error rate; solve rate | B lowers coordinate errors on directional features, by about 8 points as in [d07]. |
| **B4: sub-grid zoom** (U3) | ARC tasks with grids over 15x15 where the rule concerns a small region. | A: full grid. B: code-located candidate region printed as a sub-grid plus a border, then answer. | Solve rate by grid cell count; tokens | Gain rises with grid size; break-even found by binning (baseline near zero above 20x20 in [d08]). No gain where objects touch. |
| **B5: minimum check budget** (U4) | Grids with 10% to 90% target-present. | A: free answer. B: code requires N checked candidates listed before an "absent" answer. | Miss rate on present trials, false-alarm rate, tokens | B lowers misses at some token cost; most at low prevalence. |
| **B6: decomposition** (U6) | Multi-object ARC items. | A: whole grid. B: per-object views. Two model sizes. | Solve rate per model size | Helps one size, not the other (as Sonnet versus Gemini [c11]). |
| **B7: retrieval cost** (U8) | 5, 20, 50, 100 stored rule templates. | A: all in prompt. B: code retrieves top 3 by similarity. | Right-template rate; tokens | A falls steeply past 20 (above 90% to 20 skills, about 20% at 200 [d09]); B stays flat. |
| **B8: distractor similarity** (U9) | Synthetic grids with near-identical colour distractors versus distinct. | One arm, vary similarity | Accuracy, tokens | Accuracy falls with similarity with no extra tokens (as [d11]). |
| **B9: worked-example memory** (U10) | Repeated conjunction items. | A: no memory. B: one-line lesson of the scan after the first attempt. | Tokens and accuracy on later items | Fewer tokens; may be no effect (practice effect is single-source [b02]). |

---

## 9. What does not transfer, and why

- **Reaction time.** An LLM has no ms. Reasoning tokens are a proxy and break for adaptive models (Opus 4.8 about 5 tokens whatever the load) [c27]. Use accuracy and tokens together.
- **The parallel retina.** The human feature stage is hardware parallelism. An LLM reads tokens in sequence. "Pop-out" on a text grid depends on how we serialise the grid, not on a pre-attentive map. A programmatic filter is the true parallel stage.
- **Eccentricity, fixation, eye movements.** No analogue. Foveation costs (250-350 ms/item) do not apply [b11].
- **Image properties.** All VLM studies use coloured sprites or scenes. Text grids have crisp cells, no blur and no occlusion. The blur control does not apply [c05].
- **Familiarity** (shapes rotated into digits) [a19]. ARC symbols are abstract. Low priority.
- **Pop-out in CNNs** [b25, b26]. A vision-encoder property, not relevant to text input.
- **The human absent-versus-present stopping pattern.** Humans and models differ, and models differ among themselves [c04, d01]. Do not copy the human quitting rule; measure our own check budget.
- **Search asymmetries** (tilted versus vertical) [c08, c25]. Background only. The prompt confound in Wick makes the model result uncertain.
- **Human hybrid-search flatness** [a15]. It does not carry to in-prompt LLM selection [d09].
- **Exact slopes.** The original FIT used 6 subjects. Treat slopes as illustrations, not constants [critique].

---

## 10. Open questions

1. Does an LLM agent on ARC-style text grids show a feature versus conjunction effort difference (tokens and accuracy per added cell) at equal budgets? No study found [d15].
2. Does forced serialisation of objects beat holistic answering on conjunction-type ARC items, and does it fail on touching or overlapping objects? Partly answered by [d06], with a task-tuned tool.
3. Does sub-grid zoom as text help ARC accuracy at equal tokens, and at what grid size?
4. Do frontier agents under-check before saying "no such object"? Failures are miss-dominated [d05], but a minimum-check test is missing.
5. Is decomposition model-dependent on the current model family [K35]?
6. Do relational searches cost much more than colour-shape conjunctions in agent tokens [K26]?
7. Does a stored rule library keep retrieval flat as it grows, if retrieval is indexed in code?
8. Is there a replication of Wick 2026 with reasoning-token effort? None found.
9. Does distractor similarity modulate agent effort on near-identical colours in ARC grids?
10. Do the theory disputes (fixation-based versus item-based, K24) matter for the agent? Probably not; "cost per item" is used as a metaphor.
11. Are the Wick token slopes stable across prompt wording, given the asymmetry confound?
12. For adaptive-thinking models, what is the right effort measure when tokens do not move?

---

## 11. Sources

[V] opened and read by the research agents; [M] snippet or abstract only.

**Founding and human work**
- [V] Treisman and Gelade (1980) A feature-integration theory of attention. https://iihm.imag.fr/blanch/teaching/infovis/readings/1980-Treisman_Gelade-Feature_Integration_Theory.pdf (a01-a09, b01-b04)
- [V] Wolfe, Cave and Franzel (1989) Guided Search: an alternative to the feature integration model. https://search.bwh.harvard.edu/new/pubs/GS1_JEPHPP89.pdf (b05, b06)
- [V] Ward and McClelland (1989) Conjunctive search for one and two identical targets. https://stanford.edu/~jlmcc/papers/PublicationFiles/80-89_Add_To_ONLINE_Pubs/WardMcClelland89ConjunctiveSearchForOne.pdf (b07)
- [V] Wang, Cavanagh and Green (1994) Familiarity and pop-out in visual search. https://link.springer.com/content/pdf/10.3758/BF03206946.pdf (a19)
- [V] Wolfe, Palmer and Horowitz (2010) Reaction time distributions constrain models of visual search. https://pmc.ncbi.nlm.nih.gov/articles/PMC2891283/ (b08, b09)
- [V] Wolfe and Horowitz (2017) Five factors that guide attention in visual search. https://pmc.ncbi.nlm.nih.gov/articles/PMC9879335/ (b10)
- [V] Wolfe (2020) Major issues in the study of visual search (40 Years of Feature Integration). https://link.springer.com/content/pdf/10.3758/s13414-020-02022-1.pdf (a16)
- [V] Wolfe (2021) Guided Search 6.0. https://link.springer.com/content/pdf/10.3758/s13423-020-01859-9.pdf and https://pmc.ncbi.nlm.nih.gov/articles/PMC8965574/ (a10-a15, b11-b13)
- [V] Heaton (2023) CASPER: a computational model of serial and parallel processing in visual search. https://arxiv.org/pdf/2310.10061 (a17)
- [V] Petilli, Rodio, Gunther and Marelli (2025) Visual search and real-image similarity. https://link.springer.com/content/pdf/10.3758/s13423-024-02583-4.pdf (a18)
- [V] Beukelman et al. (2024) Pop-out vs. Glue. https://arxiv.org/abs/2412.12198 (c25)
- [M] Hulleman and Olivers (2017) The impending demise of the item in visual search. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:26673054&resultType=core&format=json (b14)
- [M] Palmer, Verghese and Pavel (2000) The psychophysics of visual search. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:10788638&resultType=core&format=json (b15)
- [M] Kristjansson and Egeth (2020) How feature integration theory integrated cognitive psychology. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:31290134&resultType=core&format=json (b16)

**Language models and VLMs**
- [V] Wick (2026) Do vision-language models search like humans? Reasoning tokens as a reaction-time analog. https://arxiv.org/abs/2606.25066 (a20-a24, b17-b20, c01-c08, c27, d04, d05)
- [V] Campbell, Joshi et al. (2024) Understanding the limits of vision language models through the lens of the binding problem. https://arxiv.org/abs/2411.00238 (a25, a26, b23, c09-c11, c28)
- [V] Burden et al. (2025) I Spy With My Model's Eye. https://arxiv.org/abs/2510.19678 (b21, b22, d03)
- [V] Budny, Ghods, Campbell et al. (2025) Visual serial processing deficits explain divergences in human and VLM reasoning. https://arxiv.org/abs/2509.25142 (b24, c12-c14)
- [V] Human-like attention? A psychophysical comparison of visual search in humans and MLLMs (Delft 2026). https://arxiv.org/pdf/2610.05463 (d01, d02)
- [V] Rahmanzadehgervi, Bolton, Taesiri and Nguyen (2024) Vision language models are blind. https://arxiv.org/abs/2407.06581 (a27, c15, c16)
- [V] Bae et al. (2026) Understanding the effects of distractors on reasoning VLMs. https://arxiv.org/pdf/2511.21397 (d11)
- [V] Wu and Xie (2023) V*: guided visual search as a core mechanism in multimodal LLMs. https://arxiv.org/abs/2312.14135 (c17, c18)
- [V] Zhang et al. (2025) MLLMs know where to look. https://arxiv.org/abs/2502.17422 (c19, c20)
- [V] Zhang et al. (2025) Adaptive chain-of-focus reasoning. https://arxiv.org/abs/2505.15436 (c21)
- [V] Yu et al. (2025) Zoom-Refine. https://arxiv.org/abs/2506.01663 (c22)
- [V] What do MLLMs know about Waldo? MIMO-Bench (2026). https://arxiv.org/pdf/2610.38957 (d12)
- [V] Look Again, Then Trust: question-conditioned zooming (2026). https://arxiv.org/pdf/2612.05322 (d13)
- [V, abstract and introduction only] Jain (2025) eccentricity-based network for pop-out. https://arxiv.org/pdf/2507.05031 (a28)

**ARC and agent work**
- [V] Can a large language model solve simple abstract reasoning problems? (TMLR 2024). https://arxiv.org/pdf/2305.18354 (d06)
- [V] How modality shapes perception and reasoning: error propagation in ARC-AGI (2025). https://arxiv.org/pdf/2511.15717 (d07)
- [V] From reasoning to generalization: knowledge-augmented LLMs for ARC (KAAR, 2025). https://arxiv.org/pdf/2505.17482 (d08)
- [V] When single-agent with skills replace multi-agent systems and when they fail (2026). https://arxiv.org/pdf/2601.04748 (d09; d10 is a link note built on it and a15, not opened as a separate source)

**Vision networks and binding**
- [V] Poder (2017) Capacity limitations of visual search in deep CNNs. https://arxiv.org/abs/1707.09775 (b26, c23)
- [V] Poder (2021) CNN-based search model underestimates attention guidance by simple visual features. https://arxiv.org/abs/2103.15439 (b25)
- [V] Poder (2023) CNN-based search model fails to account for human attention guidance. https://doi.org/10.3758/s13414-023-02697-2 (c24)
- [V] Gupta et al. (2021) Visual search asymmetry: deep nets and humans share similar inherent biases. https://arxiv.org/abs/2106.02953 (b27)
- [V] Mehrani and Tsotsos (2023) Self-attention in vision transformers performs perceptual grouping. https://arxiv.org/abs/2303.01542 (b28)
- [V] Greff, van Steenkiste and Schmidhuber (2020) On the binding problem in artificial neural networks. https://arxiv.org/abs/2012.05208 (c26)

**Search coverage note**
- [M] arXiv API query used for the gap searches (d15; rate-limited, so "no study found" is not proof of absence). https://export.arxiv.org/api/query

Notes. Wick 2026, Campbell 2024 and Treisman and Gelade 1980 were re-opened and re-checked in the cross-check. Wolfe 1989 and Ward and McClelland 1989 numbers were not re-opened there (critique item 4). Correction from the critique: the 473 vs 500 ms figures in a02 are mean RTs at display size 1; the regression intercepts are 398 (conjunction present), 397 (conjunction absent), 448 (feature present) and 514 (feature absent). a25, b23, c09, c28 and a26/c11 are one paper (Campbell and Joshi 2024); a20-a24, b17-b20, c01-c08, c27 are one paper (Wick 2026); they count as one independent source each.

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 9 established claims: 7 confirmed as written, 2 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **A07.07-K03** (reworded: the sources support less). Ward & McClelland reject the blind serial self-terminating model on negatives, but GS6 says the 'no memory' (sampling with replacement) claim was controversial and 'probably too strong': there is modest memory for rejected distractors, not enough for sampling without replacement. Corrected claim: The strict serial self-terminating model (2:1 ratio, blind search) is not supported: Ward & McClelland's two-target test rejects it on negative trials; Wolfe (2021) holds that search is closer to memory-free than to sampling without replacement, but that pure 'no memory' is probably too strong, with a modest memory for about 4-6 rejected distractors.
- **A07.07-K12** (reworded: the sources support less). Numbers verified in Wick (GPT-4o 0.50, o4-mini 0.54 at 32 items; thinking-enabled mid-tier and both frontier models 0.98), but Wick describes o4-mini as a mid-tier reasoning model, so 'weak or non-deliberating' mislabels it; the 0.98 models are the ones with thinking enabled. Corrected claim: At 32 items on conjunction search, GPT-4o (0.50) and the mid-tier reasoning model o4-mini (0.54) fall to chance, while the standard mid-tier model with thinking enabled and both frontier models reach 0.98 (Wick 2026; single independent-researcher study; Campbell et al. 2024 report a similar collapse).
- **A07.07-K02** (now single-source: only one opened source, code check).
- **A07.07-K06** (now single-source: only one opened source, code check).
