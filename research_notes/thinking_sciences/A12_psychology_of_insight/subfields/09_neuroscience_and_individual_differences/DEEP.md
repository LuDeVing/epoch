# Neuroscience and individual differences: deep document

*Subfield A12.09 of the psychology of insight. Evidence ids (a01-a30, b01-b28, c01-c26, d01-d19) point to the four evidence files in this folder. Claim ids (A12.09-K01 to K25) point to claims.jsonl. Importance for the agent: background only. Nothing in this document is a schema change; section 7 lists what could be tested.*

## 1. What it is

This subfield asks what the brain does when a person has an "aha" solution, and how people differ in how often and how they get there.

Three strands:

1. **Brain signature of insight.** Imaging and EEG work that compares solutions the solver calls "insight" (sudden, with a feeling of surprise) against solutions called "analytic" (step by step). The founding result is the right anterior superior temporal gyrus (RH aSTG) in fMRI and a right temporal gamma burst in EEG (Jung-Beeman et al. 2004; a01-a05, b01-b03).
2. **Right-hemisphere theory.** The idea that the right hemisphere keeps broad, weak links between distant meanings, and the left keeps narrow, strong links. Insight is the moment a weak right-side link wins (Beeman and Bowden; Kounios and Beeman 2014; b14).
3. **Individual differences.** Habitual insight versus analytic style (resting EEG), mood, reward sensitivity, and task type (Kounios 2008; Subramaniam 2009; Oh 2020; Webb 2016).

Where it touches our agent: almost nowhere directly. A language model has no hemispheres and no brain signature. No LLM study uses neural measures of insight (critique; c24, a29). The link is by analogy only: broad versus narrow search, set-breaking at an impasse, an uncertainty signal that gates a re-think, and the gap between generating a candidate and endorsing it. The LLM literature that does exist (2023-2026) uses "aha" as a label for mid-trace changes of mind, or uses insight riddles and remote-associate tests as benchmarks. Section 6 covers it.

Key headline for the reader: **the right-hemisphere claim is real in the founding data but small, from one lab network, and contested. The best reading is a distributed network with a right anterior temporal part, not a right-brain module** (a17, a18, d05, d10, b20).

## 2. History and theories in depth

### 2.1 Coarse semantic coding (Beeman, Bowden)

- Right hemisphere: neurons with larger input fields and longer axons in superior temporal cortex. They give broad, weak activation of remote associates (b14).
- Left hemisphere: fine coding around the dominant meaning. Strong, narrow activation (a05, b14).
- Evidence cited: solution-word priming is bigger when the word is shown to the left visual field (right hemisphere). Bowden and Jung-Beeman (2003, N=44): after unsolved remote associate problems, solutions rated as giving an insight experience were primed more than others, more so in the left visual field-right hemisphere (a06; snippet only).
- Insight story: the left hemisphere's strong candidates fail (impasse). Weak right-hemisphere links then rise above threshold and the solution surfaces suddenly (a05).

### 2.2 The founding study: Jung-Beeman et al. 2004 (PLoS Biology)

Two experiments with compound remote associate (CRA) problems, same paper. See section 3 for numbers. Key design point: both solution types ended in the same button press, so differences cannot come from the response alone (a01). The authors also found the same RH aSTG area active when the problem first appeared (469 mm3 cluster, peak t=4.37), read as early weak semantic activity (a03).

EEG story (a04, b02, b03): right posterior alpha burst (9.8 Hz, PO8) first, read as a short shut-out of visual input. Then a right temporal gamma burst (39 Hz, T8) about 0.3 s before the solution button. Insight only. No effect at the left homologue T7.

### 2.3 The prepared mind and style (2006-2009)

- Kounios et al. 2006 (EEG and fMRI, two experiments): brain activity before the problem predicts later insight solving. More medial frontal (control) and temporal (semantic) activity before insight solutions, more occipital activity before analytic ones (a07, d12; abstract only, N not read).
- Kounios et al. 2008: people who habitually solve anagrams by insight (High Insight, HI) have a different resting EEG from analytic solvers (LI). HI show more right-hemisphere and more diffuse visual activity at rest (a08, b13).
- Subramaniam et al. 2009: positive mood goes with more insight solving, and with anterior cingulate (ACC) activity in the preparation interval (a11, b15; abstract only).

### 2.4 Challenges to the right-hemisphere story

- **Dietrich and Kanso 2010** review: ACC consistent, STG reliable for at least one verbal type, no support for right dominance (a17).
- **Sandkuhler and Bhattacharya 2008:** insight went with parieto-occipital gamma, not right temporal gamma; right temporal upper alpha rose before hints that led to a solution (a10, b04).
- **Sprugnoli et al. 2017:** 13 fMRI studies, 11 clusters in both hemispheres. No right dominance (a18).
- **Tik et al. 2018 (7 T, N=29):** cortical peak in left anterior middle temporal gyrus; the 2004 region appears at cluster p<.05; strong subcortical story (VTA, nucleus accumbens, hippocampus, thalamus) (a13, d05).
- **Shen et al. 2018 ALE** (abstract only): right medial frontal gyrus, left inferior frontal gyrus, left amygdala, right hippocampus. Differs by Wallas stage (b22, d10).
- **Task specificity:** separate ALE meta-analyses for CRA, prototype heuristic and character decomposition found largely non-overlapping insight activations (a19; snippet).
- **2023 French EEG (N=23):** Eureka went with left temporal alpha and gamma rises plus frontal theta; a partial failure to replicate the right-sided signature (b20).

Best reading (a30): the right anterior temporal region matters for some verbal remote-association problems. The general insight network is bilateral and includes ACC, hippocampus, frontal control regions and reward circuitry.

### 2.5 Reward and timing models (2020-2026)

- Oh et al. 2020: prefrontal gamma about 500 ms before the button; an anterior/orbitofrontal reward signal about 100 ms after. Higher reward sensitivity gave a stronger signal (a14, d11, a23; abstract only).
- Malach 2024 (hypothesis): insight is a large slow spontaneous fluctuation (1-5 s) that crosses a threshold and "ignites". Predicts a 1-3 s buildup; people differ in how sluggish or choppy their fluctuations are (a22). Not tested on LLMs (K19).
- Kim 2026 (theory, no data): collects timings and lists tensions, such as left-sided gamma before response (Bieth 2024) against strict RH accounts (a23, a24).
- Eye and pupil signals: more and longer blinks and fewer fixations before insight solutions (Salvi 2015; a12). Pupil rises about 500 ms before insight solutions, microsaccades rise only before analytic ones (Salvi 2020, N=38; b16). Both abstract only.

## 3. Core findings with exact numbers

Status key: **EST** established (two or more independent groups agree), **SS** single source, **CON** contested, **HO** human only.

| Finding | Numbers | Source (evidence id) | Status |
|---|---|---|---|
| RH aSTG shows more fMRI signal for insight solutions (CRA) | N=13 analysed (18 recruited). Peak voxel +0.25% over 6 s, +0.30% at one TR. 12 of 13 subjects +0.03 to +0.35%; one +0.02% for non-insight. Region 96.8% of brainwide signal. Solved 59%; insight 56% (sd 18.2), non-insight 41% (sd 18.9). Solution time 10.25 s vs 11.28 s, t<1 | Jung-Beeman 2004 (a01, a02, b01) | SS, HO; re-opened in critique and confirmed |
| Same region active at problem onset | Cluster 469 mm3, peak t=4.37, Talairach (41,-6,-12) | Jung-Beeman 2004 (a03) | SS |
| Right temporal gamma burst before insight solutions | Exp 2 N=19. Solved 46% (sd 8.2). Insight 56% (sd 8.4) vs 42% (sd 9.0), t(18)=3.47, p=.003. Gamma 39 Hz at T8, -0.30 to -0.02 s: interaction F(1,18)=8.11, p=.011; T8 t(18)=3.48, p=.003; none at T7 | Jung-Beeman 2004 (a04, b02) | SS |
| Right posterior alpha burst before the gamma | 9.8 Hz at PO8; early window t(18)=2.42; PO7 t=2.32 | Jung-Beeman 2004 (a04, b03, critique) | SS |
| Distributed network, no right dominance | 13 fMRI studies, 11 clusters in both hemispheres (left premotor/SMA, left and right MTG, precunei, cingulate, insulae, etc.) | Sprugnoli 2017 (a18) | CON against RH |
| 7 T partial replication: left aMTG peak | N=29 (30 recruited), 15f/14m, mean age 27.7. High>Low insight cluster FWE p<.05, CDT p<.001. Bilateral VTA more active for insight (p<.01 vs unsolved and vs non-insight left; p<.05 right). DLPFC connectivity +0.095 (sd 0.121) at high insight vs -0.051 | Tik 2018 (d05, a13) | EST (partial), HO |
| ALE meta-analysis: not right-lateralised | Right medial frontal, left IFG, left amygdala, right hippocampus; stage-specific | Shen 2018 (d10) | CON; counts not read |
| Task-specific insight networks | Separate ALEs for CRA, prototype heuristic, character decomposition: little overlap | a19 | SS; snippet |
| Partial failure to replicate the RH signature in EEG | N=23 French speakers (2 excluded). Left temporal alpha and gamma rise; remoteness cluster 1.29-1.99 s, 11 electrodes, sum(t)=-1523, p corr=.006; beta cluster did not survive Bonferroni | b20, b21 | SS |
| Sandkuhler EEG: gamma is parieto-occipital | 21 recruited (2 excluded). Solved 38.8% (sd 9.6); 55.6% (sd 18.2) of correct no-hint solutions sudden. Impasse N=163 vs timeout N=100; post-hint correct N=89 vs unsuccessful N=156 | a10, b04 | SS; differs from 2004 |
| Restructuring and suddenness rated negatively related | Exact r not extracted | Sandkuhler 2008 (b05) | SS |
| Resting EEG predicts insight style | N=26 (13 HI, 13 LI). 180 anagrams, 16 s. Solved 70.0%, 56.1% by insight. Accuracy HI 68.9% vs LI 70.9% (p=.55); RT 5.19 vs 5.10 s. High-alpha AP x group F(3,72)=4.81, p=.004; beta-1 F=7.01, p<.001 | Kounios 2008 (a08) | SS |
| Insight-style behavioural correlate rests on one outlier | r=-.528 (p=.0035 one-tailed) errors share; r=.387 (p=.028) timeouts; r=-.327 (p=.055). Before outlier removal all p .097-.255 | a09 | Weak; flagged |
| Pre-problem brain state predicts insight | EEG and fMRI, two experiments; N not read | Kounios 2006 (a07, d12) | SS; abstract only |
| Positive mood and ACC | N=79 behavioural, 27 fMRI | Subramaniam 2009 (a11, b15) | SS; abstract only |
| Reward signal ~100 ms after insight; prefrontal gamma ~500 ms before | I>A effects only; N not read | Oh 2020 (a14, d11) | SS; abstract only |
| Pupil rises ~500 ms before insight solutions | N=38 | Salvi 2020 (b16) | SS; abstract only |
| Aha rating predicts accuracy; non-insight link unstable | Exp 1 (N=184): r=0.50 classic insight, 0.41 CRA, 0.02 non-insight (BF10<1). Exp 1a (N=74): 0.40, 0.40, 0.24 (p=.04). Exp 2: 0.495, 0.39, 0.19 (BF10=40). Exp 1 accuracy: insight .51, non-insight .54, CRA .37 | Webb 2016 (b17, d13) | EST within paper; replicated across 3 experiments |
| Insight reported on about half of correct trials | 56% (JB 2004), 55.6% (Sandkuhler), 51.9% (Salvi via Webb) | a01, a10, b18 | EST |
| Gamma tACS over right temporal lobe helps CRA | N=31 within-subject. Sham CRA 55% (8.25 correct, 63% by insight). 40 Hz vs sham t(30)=3.54; vs 10 Hz t(30)=3.17; CRA t(30)=5.98 p<.0001. Gain about 19% vs sham, 27% vs 10 Hz parietal. Rebus t(30)=0.49 (null). Insight-style rise only a trend (p .066-.096). Responsiveness tracked right ATL connectivity r(31)=0.56 | Santarnecchi 2019 (a20, b06-b08) | SS; task-specific |
| tDCS (matchsticks) | 60 analysed of 67; 1.6 mA. Hardest problem: sham 20% vs L-cathodal/R-anodal 60%, p=.022 Fisher; about 3x overall, p=.011. Easier problem 45% vs 85%, p=.019. Reverse montage vs sham p=1 | Chi and Snyder 2011 (b09, d07) | CON |
| tDCS (nine-dot) | 0 before or with sham; 14 of 33 (42.4%) active; 10 min | Chi and Snyder 2012 (a21, d06) | CON; abstract only |
| HD-tDCS right ATL positive replication | N=36 rATL / 36 sham / 37 left frontopolar. 120 CRAs. rATL pre vs during t(35)=-4.32, d=-0.41; insight solutions t(35)=-4.10, d=-0.68; insight vs analysis during t(35)=-3.7, d=-0.62 | Salvi 2020 (d09) | Supports; same lab network |
| tDCS failed replication | N=66, within-subject, two days, two montages. No active vs sham effect for verbal or non-verbal insight; non-verbal null inconclusive (low power) | Aihara 2017 (d08) | Contrary; abstract only |
| Working memory by stage | N=32. Insight problems load storage; non-insight load control. Probe RT 1.67 s (sd 0.42) | Korovkin 2018 (b19) | SS |
| Magic-trick fMRI conflict | N=30 analysed, 20 tricks, 600 observations. Left hippocampus, temporal cortex, thalamus, FEF, DLPFC | Danek and Flanagin 2019 (a16) | SS |

Notes on the table:

- The founding effect is small (0.25%) and N=13. The right aSTG was the only region over the strict threshold in 2004; in the larger replication (Subramaniam 2009, as reported by Kounios and Beeman 2014) the whole network exceeded threshold (b12). That is a widening of the finding, not a clean confirmation of right-only.
- "Insight" is a self-report. Nothing in the neuroscience tests whether the report matches the process.

## 4. Mechanisms and models

Explained so an engineer can map them. All are human models. None has been implemented as a causal part of an LLM scaffold.

### 4.1 Coarse versus fine semantic coding (Beeman)

- Two parallel readouts of the same cue. **Fine channel:** top few candidates, high confidence. **Coarse channel:** many weak candidates, low confidence.
- Normal behaviour: fine channel wins. If it produces no accepted answer (impasse), coarse candidates are allowed to compete.
- Engineer's version: sample k answers at low temperature (fine). On a failed check, sample a wider or differently-prompted set (coarse), then test all candidates by code. This is already how S3 plus S4 "harvest" works. There is no direct test that this mapping gives gains (d19; K23).

### 4.2 Alpha gate then gamma burst (Jung-Beeman EEG)

- Posterior alpha rise (shut-out of visual input) about 1.4 s to 0.4 s before response, then right anterior temporal gamma at about 0.3 s (a23).
- Reading: a brief "internal focus" step that lets a weak candidate surface.
- Engineer's version: none. A model has no input stream to shut out. Do not build this (section 9).

### 4.3 Prepared mind

- Pre-problem state (medial frontal control plus temporal semantic activity) predicts whether the solve will be insight-like (a07).
- Engineer's version: the state at the start of a run (which mode S0 picked, what memory was loaded) predicts the style of solution. Testable only as a logged correlation.

### 4.4 Slow-fluctuation threshold (Malach 2024)

- Accumulating slow signal; ignition when it crosses a threshold. Sluggish versus choppy individuals (a22).
- Engineer's version: an uncertainty signal that builds over a trace and triggers an action at a threshold. This matches the entropy gate in d'Aliberti and Ribeiro (section 6.2).

### 4.5 Reward after insight

- Orbitofrontal reward signal about 100 ms after solution; stronger with higher reward sensitivity (a14, a23). Tik 2018: VTA and nucleus accumbens for strong Aha (d05).
- Engineer's version: the "aha" feeling tags a result as correct. In humans Aha rating predicts accuracy (r about 0.4 to 0.5 for insight and CRA tasks; b17). In LLMs the self-labelled shift goes with lower accuracy (d01). So the feeling is not a safe signal for an agent; code-checked outputs are (G10).

### 4.6 Association-network search (Valba 2020)

- RAT solution as first-passage search on a word association network built from data of over 90,000 test subjects. Easy items follow strong direct links; medium and hard items need chains of moderately weak links (c22; 138 of 144 normed problems).
- Engineer's version: a graph search over associations is a testable computational model of difficulty. Human item difficulty may be predicted from network structure. An agent could use graph-distance as a difficulty flag. Untested.

### 4.7 Working memory by stage (Korovkin 2018)

- Early stage: insight problems load storage (hold relevant material). Later stage: control. Non-insight is the opposite (b19).
- Engineer's version: none direct. Suggests keeping the cue material visible while generating and putting control (checking) after.

## 5. What holds up

### 5.1 Replications and meta-analyses

| Claim | Replicated? | Detail |
|---|---|---|
| Right anterior temporal involvement in insight | Partly | Same area appears in the 7 T study at cluster p<.05 (d05); in the larger fMRI replication the whole network passed threshold (b12); but the 7 T cortical peak is left (d05), the French EEG study is left (b20), and ALE meta-analyses are bilateral (a18, d10) |
| Right temporal gamma burst | No clean replication in our evidence | Sandkuhler found parieto-occipital gamma (a10, b04); French EEG found left temporal alpha and gamma (b20) |
| Aha feeling predicts accuracy | Yes, three experiments | r 0.50/0.41 (Exp 1), 0.40/0.40 (Exp 1a), 0.495/0.39 (Exp 2) for insight and CRA; non-insight link unstable 0.02, 0.24, 0.19 (d13) |
| Sudden insight on about half of correct trials | Yes | 56%, 55.6%, 51.9% (a01, a10, b18) |
| Right ATL tDCS helps insight | Mixed | Chi and Snyder 2011, 2012 positive; Salvi 2020 HD-tDCS positive (N=109); Aihara 2017 failed (N=66, within-subject) (b09, a21, d09, d08) |
| Gamma tACS helps CRA | One study | Santarnecchi 2019, N=31, not rebus (a20) |
| Resting EEG style | One study | Kounios 2008, N=26; behavioural correlate depends on one outlier (a08, a09) |

### 5.2 Weak spots

- Founding fMRI N=13, effect 0.25%, self-reported label (critique).
- The neuroscience evidence is concentrated in one lab network (Beeman, Kounios, Jung-Beeman, Bowden, Salvi, Grafman). Many claims have independent_sources=1 (claims.jsonl).
- Santarnecchi 2019: the insight-style rise was only a trend (p .066-.096); the effect is specific to CRA, not rebus (b06-b08).
- tDCS: electrical montage claims are fragile. Salvi 2020 effect size for the group x style interaction: partial eta2=0.004 despite p=.015 (d09).
- Several key papers were seen as abstracts or snippets only: Bowden and Jung-Beeman 2003, Kounios 2006, Subramaniam 2009, Salvi 2015/2020, Oh 2020, Shen 2013/2018, Aihara 2017, Chi and Snyder 2012 (critique; section 11).
- Webb 2016 shows Aha-accuracy links depend on task type and that the feeling is "not in the problem" but in the person and task (b17, d13).

### 5.3 Moderators and boundary conditions

- **Task type:** CRA benefits from temporal tACS, rebus does not (b08). Insight networks differ by task (a19).
- **Stage of solving:** Shen 2018 finds different areas for the four Wallas stages (d10); Korovkin 2018 finds working-memory demands change by stage (b19).
- **Individual:** resting alpha/beta style (a08), reward sensitivity (a14), mood and anxiety (a11), connectivity of right ATL predicts tACS gain r=0.56 (b07).
- **Montage polarity:** reverse tDCS montage had no effect (p=1; b09).

### 5.4 Interventions: what worked and what did not (humans)

- Worked in at least one study: right-lateralising anterior temporal tDCS (Chi and Snyder 2011, 2012; Salvi 2020); 40 Hz right temporal tACS on CRA (Santarnecchi 2019).
- Did not work: right ATL tDCS in Aihara 2017 (N=66); 40 Hz tACS on rebus; 10 Hz parietal tACS (t(30)=0.34; b08); reverse tDCS polarity.

## 6. Language models

No LLM study uses a neural measure of insight or tests the right-hemisphere idea (c24, d19). All LLM studies below are indirect.

### 6.1 Benchmarks on insight-like tasks

| Study | Task | Result |
|---|---|---|
| Speed 2023 (c01, c02, b25, b26) | RAT and 5 classic insight problems | Humans solve each triplet 9-85%. GPT-3.5 9-45% across four sessions; GPT-4 50% and 59% on two. Per-item correlation with humans r=0.39. In one session 10 of 22 answers had the right word and a wrong explanation. Insight problems: humans 44-61%, GPT-3.5 25-75% per item, r=-0.63 on 4 items; GPT-4 4.5 of 5 in one session. Both models scored 0 on two analytic problems humans solve at 55% and 61% |
| Goldstein 2023, stumpers (c03) | One-step riddles | 81 humans solved 38.15%. Chat models mean 57.8% (original) and 43.4% (enhanced). Verification: humans 100% when they had solved it, 63.8% when not; most models below chance (mean 41%) |
| NazoNazo (c07, c08, d14, d15) | 201 Japanese riddles, 38 models | Human mean 52.9% (95% CI 46.6-59.2; n=126; 120 items). Non-reasoning 7.6%, reasoning 17.6% on that subset. Full set OR 2.29 (95% CI 1.99-2.64); pooled 9.42% vs 19.25%. Parameter count did not predict accuracy; release date did. GPT-5 within human CI. Verification failures: 5.23% (Gemini 2.5 Flash), 30.57% (DeepSeek-R1), 25.00% (Claude Opus 4), 39.34% (Grok 4) of wrong answers had the right answer in the thought log. Few-shot reasoning demos improved all four models, two significantly |
| Han 2025 brainteasers (c09-c11) | Braingle math and logic with a short insight route | o3 math 79.6 (CoT), 82.8 (hint); logic 68.4 to 74.4 (Math+Hint, +6.0). R1 logic 44.6 to 50.6. R1-Distill-1.5B math 17.2 vs 17.6 (+0.4), logic 4.0 vs 3.6. Judge agreement 99.3% (correctness), 97% (creative vs brute force). Larger models use less brute force |
| Alavi Naeini 2023, Only Connect (b27) | Grouping with red herrings | Humans about 80%; best few-shot GPT-4 41-45% F1 on naming connections; exact match under 15%; more examples did not help |
| CresOWLve 2026 (c12) | 2,061 retrieve-then-connect puzzles | Creative minus factual drop from -6.08% (Gemini-3.1-Pro high) to -17.21% (Mistral-Large-3-675B). Thinking models far above non-thinking. Exact match about 2% to 49-51% |
| CREATE 2026 (c14, c15) | 155 visual RAT puzzles | Humans (N=25, 80 puzzles): 16.5% first try, 22.8% by third. Only Claude-Opus-5.5 beat humans (32.5%); next 12.5%. Text version raised every model by 30+ points (best 90%). Models wrong answers: 22.8% literal descriptions vs 8.9% for humans. Humans gave up on 37.5%; models answered every puzzle. Labelling two images lifted cue-word accuracy 21.3% to 88.3% (Claude Opus 5) and 26.3% to 75.4% (GPT-5.6 Sol) |
| MacGyver 2024 (c19) | 1,600+ constrained physical problems | Humans 79.3% vs GPT-4 73.3%; models rarely say "impossible" correctly; step-wise reflection and divergent-convergent prompts shifted answer shares |
| Schapiro 2026a KOMBINE (b28, c16) | Association, analogy, blend; 35 LLMs, 75 humans | LLMs 10-16 points better on association and analogy than blends; humans below nearly every LLM. One in five invented concepts reuses another model's properties; 14x more on blends than analogies; same-provider 2.3x |
| Schapiro 2026b (d16) | 55 LLMs, RAT validity | RAT validity on creative writing r=+0.62/+0.44/+0.51 falls to r given g of +0.08 to +0.28 (not significant) after controlling for general capability. Instruction tuning: DAT 77.4 to 81.4, distinct words across 40 responses 296 to 97 |
| Deshpande 2026 (c13) | Codenames RL training of Qwen3 | RAT accuracy improved at every scale; Qwen3-8B improved on 20 of 23 creativity metrics. Reasoning cost scale-dependent: 1.7B AIME24 0.4333 to 0.5667; 8B 0.8000 to 0.6667 |
| PACE (c17) | Association-chain metric | Spearman rho=0.739 with Chatbot Arena creative rank over 30 models |
| Kumar 2025 (c18) | 1,100 people after LLM help | LLM help raises assisted performance; later unassisted originality and diversity not raised, sometimes lowered |

Reading:

- LLMs are weak on riddles whose answer is a reframe. Reasoning models are better (OR 2.29), but still far below humans on NazoNazo.
- Item difficulty does not map onto human difficulty (r=0.39 on RAT; r=-0.63 on four insight items), so human norms are not a safe guide to which problems are "insight-hard" for a model (K14).
- The RAT mostly measures general capability in models (d16, K22). Do not use it as an insight metric.
- Human strength: verification. Humans recognise the right answer far better than models (c03). Models often write the right answer and do not commit to it (d14). This is the single most consistent gap.

### 6.2 "Aha" in reasoning traces (d'Aliberti and Ribeiro 2026)

Scale: over 1M traces, 80 checkpoints, 3 domains (cryptic crosswords as representation change, MATH-500, Rush Hour), 4 temperatures, 2 model families (b23, d01).

- Spontaneous mid-trace shifts are rare: 6.31% pooled; about 7.6% for Qwen2.5-1.5B. The strict formal detector fired on only 1.79%. Shifts do not grow with training. Judge agreement kappa 0.79.
- Shifted traces are less accurate: 2.57% vs 16.44% (Qwen2.5-1.5B pooled, N=723,200). Math: 7B 28.2% vs 66.1%; GPT-4o 33.8% vs 65.8%. Crosswords reversed in one model: P(correct) 0.096 without shift vs 0.201 with (1.22% of traces). 8B math: 0.457 vs 0.282. Under high entropy the pooled regression gave p=0.070 (weak evidence; c25). The association is confounded with item difficulty (critique).
- Spontaneous shifts under high entropy: raw effect -7.40 pp; low entropy -22.88 pp (Table 4; a26).
- **Forced reconsideration** (Pass 2: re-query with appended "Wait, we need to reconsider. Let's think this through step by step."): MATH-500 32.21% to 40.62% (+8.41 pp; 50,574 wrong-to-right vs 23,500 right-to-wrong; N=320,000). Crosswords 9.70% to 10.15% (+0.45 pp; 5,380 vs 5,004; N=83,200). Rush Hour about +0.01 pp (near-zero base rate). Same decoding and token budget per pass (d02).
- **Entropy gate** (Table 29): Math all +7.74 (N=464,000); math high-entropy 19.70 to 35.09 (+15.38, N=92,800) vs low +5.82. Overall all +4.07; high +8.09 (N=178,993); low +3.07 (d03).
- **Limits:** Pass 2 is a second full generation. No best-of-N, majority vote or longer-chain arm. So the +8.41 pp is not shown to beat the same extra compute spent otherwise. Nothing is gated at run time; the gate was a post-hoc stratification.

Independent support for "Wait": s1 (Muennighoff 2025; d04). AIME24 / MATH500 / GPQA with a 2x extrapolation: no string 50.0/90.2/55.1; "Wait" 53.3/93.0/59.6; "Hmm" 50.0/93.0/59.6; "Alternatively" 50.0/92.2/59.6. Abstract: AIME24 50% to 57%. The authors report that majority voting on the base model could not catch up; REBASE tree search with a process reward model scaled better than both.

### 6.3 Is aha language a mechanism?

Yang et al. 2025 (a27, c04, c26): R1-distilled 1.5B-14B models versus instruct pairs on Knights and Knaves and Count Down. Aha models open with conversational tokens, use more first-person language, and show less collapse (language mixing, repetition) at harder levels. Embedding silhouette scores near zero (aha 1.5B from -0.0053 to -0.0291). Claim: aha behaviour is not a clean causal cluster. It is a confound of distillation recipe. No ablation of the tokens at equal compute (K11).

### 6.4 Neural alignment

Ismayilzada, Beaty et al. 2026 (a28): LLM states against fMRI of 170 people on the Alternate Uses Task (divergent thinking, not insight). Bigger models (270M to 72B) align better, only in the default mode network. More original ideas showed more alignment; a reasoning-trained Llama-3.1-8B variant had negative alignment to high-creativity responses. This is the closest neural link in the corpus and it concerns divergent thinking.

### 6.5 What changed the numbers, and by how much

| Lever | Change | Where | Caveat |
|---|---|---|---|
| Reasoning models vs not | OR 2.29; 7.6% to 17.6% (NazoNazo) | c07 | Still far below humans 52.9% |
| Forced reconsideration cue | +8.41 pp math; +0.45 pp crosswords | d02 | No equal-compute arm |
| Entropy stratum | +15.38 vs +5.82 pp (math) | d03 | Post-hoc stratification |
| "Wait" at budget forcing | AIME24 50.0 to 53.3 | d04 | 2x tokens |
| Hint plus math prompt | o3 logic +6.0; 1.5B +0.4 | c11 | Small models gain nothing |
| Text instead of images | +30 points (visual RAT) | c14 | Perception, not association, is the bottleneck |
| Label two images | 21.3% to 88.3% | c15 | Only on the stage tested |
| Instruction tuning | DAT +4.0; distinct words 296 to 97 | d16 | Quality up, diversity down |
| Temperature | Weak with novelty, moderate with incoherence | d17, d18 | No equal-token CRA test |
| Few-shot reasoning demos | Improved all four models, two significantly | d14 | NazoNazo supplement |

## 7. What our agent should take

Importance is background. Almost every item below is single-source and by analogy. Status key: [E] established, [S] single-source, [C] contested.

### Add now (established)

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| Do not trust a self-labelled "aha" or "wait, actually" in the trace as a sign of a correct answer. Decide from checked outputs. Already covered by G10; add the aha case to its examples | G10 (no change to rules) | [E] direction; the number itself is [S] | d01, b23, c25; K09 |
| Do not use RAT or CRA accuracy as a proxy for insight quality in agent evaluation: it tracks general capability | Bench design, G7 | [S] but cheap and safe to follow | d16; K22 |
| Verification is the weak step for models; keep S8 check and score the explanation as well as the answer on insight-type items | G3, S8 | [E] that models underperform on verification (NazoNazo, stumpers); [S] on the check stage fixing it | c03, c08, d14, c01; K12, K13 |
| Brute-force use is common on brainteasers; larger models do it less. Nothing to add; keep G12 (spend by difficulty) | G12 | [E] | c09-c11; K15 |

Nothing in this subfield is strong enough to add a new rule or operator. These four are confirmations of rules already in SCHEMA.md.

### Test first (not yet established; see UNKNOWNS.md)

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| Uncertainty-gated forced reconsideration against best-of-2 and one longer chain at equal tokens | S5/S6; G1 (a signal, not a schedule) | [S] | d02, d03, d04; K10 |
| Log mid-trace shifts as a difficulty flag, never as a correctness signal | S9 log | [S] | d01; K09 |
| Describe-then-associate step for cue material in non-text form | S2 | [S] | c14, c15; K18 |
| Explicit check stage that stops a model from dropping a right candidate in its own trace (harvest already catches dropped candidates) | S4 harvest, S8 | [S] | d14; K13 |
| Candidate diversity measure on best-of-N; widen only if distinct answers collapse | S3, G4 | [S] | d16, b28; K17, K25 |
| Wide-versus-narrow generation (temperature, association width) on remote-associate type items | S3/S6 | [C]; analogy to hemispheric theory | d17, d18, d19; K23 |
| Per-problem-type strategy portfolio | S0 gate, memory | [S] human-only; nothing on agents | a08, b17, d13, d19; K04, K06, K24 |

Do not add (already in SCHEMA 4b or contradicted here): "tell the model to think like the right hemisphere", unstructured "wait" self-reflection with no signal (see 4b: unstructured self-reflection breaks as many answers as it fixes; d02 shows 23,500 right-to-wrong flips beside 50,574 wrong-to-right).

## 8. Concrete tests on our bench

All arms at equal total tokens, including setup and any second pass.

| # | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 | Code-checked math (MATH-500 style) plus a crossword-like representation-change set | (a) one long chain; (b) best-of-2 with code selection; (c) two passes with the reconsideration cue on all items; (d) cue only when entropy or consistency signal is in the top 20% | Accuracy; wrong-to-right and right-to-wrong flip counts | If gate works: (d) beats (b) and (a) on math by 2-5 pp; no effect on crosswords-like items (+0.45 pp in the paper) |
| T2 | 300 items with checkable answers across 3 difficulty bands | Log whether a mid-trace shift occurs (judge plus string detector, kappa target 0.79); compare accuracy within difficulty band | Accuracy gap shifted vs non-shifted after stratifying by plain-model pass rate | If the gap vanishes inside a band, shifts are only a difficulty flag |
| T3 | CRA (compound remote associate) items, own set of 100+ with known human norms | (a) one sample at default temperature; (b) 5 samples low temperature; (c) 5 samples with explicit "list 10 distant associates first" then test by code | Accuracy; distinct-answer count; item-level correlation with human norms | Weak. Expect (c) over (a) by a few points; temperature alone adds noise (d17) |
| T4 | NazoNazo-style riddles or stumpers (Japanese or English) | (a) plain; (b) plain plus an explicit check stage that lists every candidate the model considered and picks by a verification prompt; (c) majority of 3 | Final accuracy; share of wrong answers where the right answer appeared in the trace | If (b) lowers the 5-39% verification-failure share by a third, add the stage; G4 warns same-model agreement is a hint |
| T5 | Insight items scored by answer and explanation | Same runs, score both | Answer-only minus answer-plus-explanation gap | Gap reproduces 10-of-22 magnitude (about 45% of right answers wrong-explained in one session) or smaller |
| T6 | Visual or table-in-image remote associate items, if any | (a) direct; (b) describe each cue then associate | Accuracy | Large (CREATE: 21% to 88% on labelled cue words) |
| T7 | Our own bench item pool | Compute item-level correlation of agent pass rate with human difficulty where norms exist | Spearman rho | Low (r=0.39 and -0.63 on small sets); need more than four insight items |
| T8 | Mixed-provider vs single-provider ensemble | Best-of-N with same model vs different models, equal tokens | Distinct answer count; accuracy | Mixed adds diversity (same-provider 2.3x property reuse); gain not known |

## 9. What does not transfer, and why

- **Hemisphere labels.** An LLM has no left and right hemispheres. A right-brain prompt is a persona, and G4 forbids persona voters on single-answer problems.
- **Brain signal timing** (alpha then gamma, 300 ms, 500 ms, 100 ms reward). There is no equivalent signal in an autoregressive trace that is read by code. Hidden-state probing is out of scope for a scaffold.
- **tDCS and tACS findings.** Interventions on tissue have no scaffold analogue. The only analogy used here (damp the dominant prior) is untested and the human result is mixed (N=66 failed replication).
- **Resting EEG style.** A single agent has no fixed trait. Per-problem style can be a state, not a person. No human result says which style to use on which problem.
- **Aha feeling as a confidence signal.** In humans Aha predicts accuracy (r about 0.4-0.5). In LLM traces the self-labelled shift goes with lower accuracy (d01). Do not carry the human relation over.
- **Human item difficulty.** LLM item difficulty diverges from human difficulty (d15, b25, b26).
- **Mood, reward sensitivity, anxiety.** No agent equivalent beyond prompts, and we have no evidence for such prompts. SCHEMA 4b already lists "be careful" prompts as not helping.
- **Slow fluctuations and ignition (Malach).** Interesting as an uncertainty-threshold model, but not tested in humans enough to guide a design, and untested in LLMs.

## 10. Open questions

1. Does the frequency of mid-trace reconsideration events predict correctness in a general agent at equal tokens once difficulty is controlled? (d'Aliberti's association is confounded.)
2. Does uncertainty-gated reconsideration beat the same tokens spent on best-of-N or a longer chain? (+8.41 pp has no equal-compute arm.)
3. Does a wider generation pass (temperature or association widening) help on remote-associate items at equal tokens? Nobody has tested it (d19).
4. Does an explicit check stage shrink verification failures (5-39% of errors)? Suggested by NazoNazo, not tested.
5. How many of the right answers in insight tasks come with wrong explanations in modern models? The only number is 10 of 22 in one GPT-3.5 session.
6. What is the item-level correlation between LLM and human difficulty on a larger set? NazoNazo has the shapes but no correlation.
7. What are the exact N and statistics of Kounios 2006, Subramaniam 2009, Oh 2020, Aihara 2017, Chi and Snyder 2012 and the Shen 2018 meta-analysis? All abstract-only here.
8. Is the right-hemisphere signature real after multiple replications? Evidence now: one original study (N=13, N=19), one partial 7 T replication with a left peak, bilateral meta-analyses, one partial EEG failure.
9. Do individual-difference findings map to agent configurations (strategy portfolios, prompts per problem type)? No study exists (K24).
10. Is cross-model property reuse (1 in 5 concepts; 14x on blends) a hard limit on ensemble diversity for our agent?
11. Does forced "wait" generalise to representation-change tasks? Crosswords gain was +0.45 pp.

## 11. Sources

[V] = opened this run (full text or full page); [M] = snippet or abstract only.

**Human neuroscience and individual differences**

- [V] Jung-Beeman et al. (2004) Neural activity when people solve verbal problems with insight. PLoS Biology. https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.0020097 (a01-a05, b01-b03; re-opened in critique)
- [M] Bowden and Jung-Beeman (2003) Aha! Insight experience correlates with solution activation in the right hemisphere. https://pubmed.ncbi.nlm.nih.gov/14620371/ (a06)
- [M] Kounios et al. (2006) The prepared mind. https://pubmed.ncbi.nlm.nih.gov/17100789/ (a07, d12)
- [V] Kounios et al. (2008) The origins of insight in resting-state brain activity. https://pmc.ncbi.nlm.nih.gov/articles/PMC2293274/ (a08, a09)
- [V] Sandkuhler and Bhattacharya (2008) Deconstructing insight: EEG correlates of insightful problem solving. PLoS ONE. https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0001459 (a10, b04, b05)
- [M] Subramaniam et al. (2009) A brain mechanism for facilitation of insight by positive affect. https://pubmed.ncbi.nlm.nih.gov/18578603/ and https://doi.org/10.1162/jocn.2009.21057 (a11, b15)
- [M] Salvi et al. (2015/2016) Sudden insight is associated with shutting out visual inputs. https://pubmed.ncbi.nlm.nih.gov/26268431/ (a12)
- [M] Salvi et al. (2020) Oculometric signature of switch into awareness. https://doi.org/10.1016/j.neuroimage.2020.116933 (b16)
- [V] Tik et al. (2018) Ultra-high-field fMRI insights on insight. https://pmc.ncbi.nlm.nih.gov/articles/PMC6055807/ (d05; a13 snippet at https://pubmed.ncbi.nlm.nih.gov/29665228/)
- [M] Oh et al. (2020) An insight-related neural reward signal. https://pubmed.ncbi.nlm.nih.gov/32194279/ (a14, d11)
- [M] Shen et al. (2013) Neural pathway in the right hemisphere underlies verbal insight problem solving. https://pubmed.ncbi.nlm.nih.gov/24161281/ (a15)
- [V] Danek and Flanagin (2019) Cognitive conflict and restructuring: the neural basis of two stages of insight problem solving. https://pmc.ncbi.nlm.nih.gov/articles/PMC7179339/ (a16, a17, a18, a30; reviews Dietrich and Kanso 2010 and Sprugnoli 2017)
- [M] Meta-analysis of CRA, prototype heuristic and character decomposition (2016). https://pubmed.ncbi.nlm.nih.gov/27720998/ (a19)
- [M] Shen et al. (2018) Tracking the neurodynamics of insight: a meta-analysis. https://pubmed.ncbi.nlm.nih.gov/30165082/ and https://doi.org/10.1016/j.biopsycho.2018.08.018 (b22, d10)
- [V] Santarnecchi et al. (2019) Gamma tACS over the temporal lobe increases the occurrence of Eureka moments. Sci Reports. https://pmc.ncbi.nlm.nih.gov/articles/PMC6453961/ and https://www.nature.com/articles/s41598-019-42192-z (a20, b06-b08)
- [V] Chi and Snyder (2011) Facilitate insight by non-invasive brain stimulation. PLoS ONE. https://pmc.ncbi.nlm.nih.gov/articles/PMC3032738/ (b09, b10, d07)
- [M] Chi and Snyder (2012) Brain stimulation enables the solution of an inherently difficult problem. https://pubmed.ncbi.nlm.nih.gov/22440856/ (a21, d06)
- [M] Aihara et al. (2017) Anodal tDCS of the right ATL did not significantly facilitate insight problem solving. PubMed search listing (d08)
- [V] Salvi, Beeman, Bikson, McKinley and Grafman (2020) tDCS to the right anterior temporal lobe facilitates insight problem solving. https://pmc.ncbi.nlm.nih.gov/articles/PMC6976642/ (d09)
- [V] Kounios and Beeman (2014) The cognitive neuroscience of insight. https://psychology.northwestern.edu/people/faculty/core/professors/kounios/ (b11-b14; c23 marked [M] at https://doi.org/10.1146/annurev-psych-010213-115154)
- [V] Webb, Little and Cropper (2016) Insight is not in the problem. Front Psychol. https://pmc.ncbi.nlm.nih.gov/articles/PMC5035735/ (b17, b18, d13)
- [V] Korovkin et al. (2018) How working memory provides representational change during insight problem solving. https://www.frontiersin.org/articles/10.3389/fpsyg.2018.01864 (b19)
- [V] Time course of EEG power during creative problem-solving with insight or remote thinking. Hum Brain Mapp 2023. https://doi.org/10.1002/hbm.26547 (b20, b21)
- [V] Malach (2024) The neuronal basis of human creativity. https://pmc.ncbi.nlm.nih.gov/articles/PMC10929679/ (a22)
- [V] Kim (2026) Illumination Onset. https://pmc.ncbi.nlm.nih.gov/articles/PMC13701766/ (a23, a24)

**Language models and AI**

- [V] d'Aliberti and Horta Ribeiro (2026) The Illusion of Insight in Reasoning Models. https://arxiv.org/abs/2601.00514 and https://arxiv.org/html/2601.00514v2 and https://aclanthology.org/2026.findings-acl.47.pdf (a25, a26, b23, b24, c05, c06, c25, d01-d03; re-opened in critique)
- [V] Yang et al. (2025) Understanding Aha Moments: from external observers to internal mechanisms. https://arxiv.org/abs/2504.02956 (a27, c04, c26)
- [V] Muennighoff et al. (2025) s1: Simple test-time scaling. https://arxiv.org/abs/2501.19393 (d04)
- [V] Ismayilzada, Beaty et al. (2026) LLM and brain alignment on creativity. https://arxiv.org/abs/2604.03480 (a28)
- [V] Speed (2023) Assessing the nature of large language models: a caution against anthropocentrism. https://arxiv.org/abs/2309.07683 (b25, b26, c01, c02)
- [V] Goldstein et al. (2023) Decoding Stumpers. https://arxiv.org/abs/2310.16411 (c03)
- [V] NazoNazo Benchmark authors (2025/2026) Japanese riddles. https://arxiv.org/abs/2509.14704 (c07, c08, d14, d15)
- [V] Han et al. (2025) Creativity or Brute Force? https://arxiv.org/abs/2505.10844 (c09-c11)
- [V] Ismayilzada et al. (2026) CresOWLve. https://arxiv.org/abs/2604.03374 (c12)
- [V] Deshpande et al. (2026) Playing with Words, Improving with Reasoning. https://arxiv.org/abs/2605.27832 (c13)
- [V] Yang, Jangra and Muresan (2026) CREATE. https://arxiv.org/abs/2610.18569 (c14, c15)
- [V] Schapiro et al. (2026) Measuring combinatorial creativity. https://arxiv.org/abs/2509.21043 (b28, c16)
- [V] Schapiro, Gladstone, Black and Ji (2026) Do semantic distance tests measure creativity? https://arxiv.org/abs/2605.13450 (d16)
- [V] Qiu and Hu (2025) PACE. https://arxiv.org/abs/2510.12110 (c17)
- [V] Kumar et al. (2025) Human Creativity in the Age of LLMs. https://arxiv.org/abs/2410.03703 (c18)
- [V] Tian et al. (2024) MacGyver. https://arxiv.org/abs/2311.09682 (c19)
- [V] Alavi Naeini et al. (2023) Large language models are fixated by red herrings (Only Connect). https://arxiv.org/abs/2306.11167 (b27)
- [M] Olteteanu and Falomir (2015) ComRAT-C. https://doi.org/10.1016/j.patrec.2015.06.005 (c20)
- [V] Schon, Furbach and Ragni (2022) Modeling associative reasoning. https://arxiv.org/abs/2201.00716 (c21)
- [V] Valba et al. (2020) English free association networks and RAT. https://arxiv.org/abs/2008.12219 (c22)
- [V] Peeperkorn et al. (2024) Is temperature the creativity parameter of LLMs? https://arxiv.org/abs/2405.00492 (d17)
- [V] Parupudi et al. (2026) Before and After Temperature. https://arxiv.org/abs/2606.01451 (d18)
- [M] Gap-search notes a29, c24, d19 (search results; no single paper).

Source-opening caveat (critique): Santarnecchi 2019, Chi and Snyder 2011, Webb 2016 and NazoNazo were marked opened by earlier agents and not re-opened in the cross-check. Jung-Beeman 2004 and d'Aliberti 2026 were re-opened and confirmed.

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 3 established claims: 2 confirmed as written, 1 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **A12.09-K06** (now single-source: the sources are not independent). All r values and sample sizes match Webb et al. 2016 (193-9=184, 82-8=74, third sample 129-12), but the two listed Webb entries are the same paper and Jung-Beeman does not address the Aha-accuracy correlation, so there is no independent second source.
