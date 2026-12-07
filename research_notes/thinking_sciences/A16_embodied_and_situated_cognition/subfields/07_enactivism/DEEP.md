# Enactivism: deep document

*Subfield A16.07. Background only for our agent. Sources: evidence_a-d.jsonl (ids a01-a28, b01-b29, c01-c26, d01-d18), claims.jsonl (K01-K32), critique.md in this folder. Status marks follow SCHEMA.md: [E] established, [S] single source, [C] contested. Evidence marked [V] was opened and read in the research passes; [M] means snippet, abstract or second-hand only.*

## 1. What it is

Enactivism says cognition is not built from an inner picture of the world. Cognition is something a living body does while it acts in its surroundings. Mind and world shape each other through action.

There are three strands (b01, a12, a10, K10):

1. **Autopoietic (original) enactivism.** Varela, Thompson and Rosch (1991) and Maturana and Varela (1980). Living systems make themselves (autopoiesis) and keep themselves closed in their own organisation. They make sense of the world in terms of what matters for staying alive. Di Paolo and Thompson extend it.
2. **Sensorimotor enactivism.** O'Regan and Noe (2001). Seeing is not building an inner image. Seeing is mastery of the laws of sensorimotor contingency: how the input changes when the eye, head or body moves.
3. **Radical enactivism.** Hutto and Myin (2013, 2017). Basic mind has no content and no representation. It is organism-environment interaction. Content appears only with language and culture.

Why this is background only for us. The theory is mostly philosophy and reinterpretation of older data. Almost none of it makes a prediction that a prompt-versus-prompt test on a language model can check (critique.md, K01, c26). What it gives us is a set of framings and questions that later work has turned into measurable agent tests. Does choosing your own observations beat reading the same ones? Does acting and observing in a loop help? Does predicting an action's outcome before acting help? Does a short state summary stop long-horizon decline? Section 6 reports measured answers. Several are negative or small.

## 2. History and theories in depth

### 2.1 Roots
- **Autopoiesis (1972-1980).** Maturana and Varela define a living system as a network that produces its own components and its own boundary. Cognition equals living, in this view. Sense-making means evaluating events by their value for the system's continued existence (a12, a27).
- **The Embodied Mind (1991).** Varela, Thompson and Rosch coin "enaction": a world and a mind arise together from a history of action. They tie Buddhist mindfulness practice to cognitive science. No experiments; conceptual (a27, a10).
- **Ultrastability.** Ashby's homeostat and Taylor's inversion-goggle work are an older line. Di Paolo (2000) builds a simulated robot (8 fully connected neurons) that, after the visual field is inverted, adapts by homeostatic change of its own parameters. Evolved on 6 light sources, tested on 200+ sources, inversion test over 250. Of runs that were long-term stable, about half were also ultrastable under inversion (a14). This is the first computational model of "adapting to a changed sensorimotor loop".

### 2.2 The sensorimotor strand
O'Regan and Noe (2001, Behavioral and Brain Sciences, about 35 pages plus open commentary; a01, a02) say:
- Visual experience is not an inner picture. It is a way of acting. The world acts as its own external memory.
- Mastery: the perceiver knows, in practice, how input will change with movement. A ball seen from the front "has" a back, because turning your head would show it.
- Two features separate seeing from, say, hearing: **bodiliness** (input changes with body motion) and **grabbiness** (the sensor can capture attention when something changes abruptly).
- Tools they lean on, all older than the paper:
  - **Inverting goggles** (Stratton 1897, Kohler, Taylor): about two weeks to feel normal; Grill 18 days; Taylor's subject first saw a chair in its true place on day 8 and saw it in both places at once (a03). Single-subject reports, piecemeal adaptation (K02).
  - **Tactile-visual substitution (TVSS, Bach-y-Rita 1969).** A camera drives hundreds of skin vibrators. Early device: 400 vibrators in two ramps of 200 on the back. Arrays of at most 20 x 20. A gap in the tactile array was not felt as a gap in the visual field. With a fixed camera blind users could not identify objects; when they moved the camera themselves they could (a04). Simple shapes were recognised 100% after about 50 trials (a13). Original N not read (b29).
  - **Facial vision of the blind**: large objects at 30-80 cm felt as a light touch on forehead and cheeks (a06).
  - **Change blindness and inattentional blindness.** Large changes in natural scenes go unseen when a flicker, saccade, blink, cut or mudsplash hides the local transient. In one case 2 of 8 pilots missed an obstacle on the runway (Haines 1991; a05).
- Later direct tests. Bompas and O'Regan (2006) paired left-right saccades with a red-to-green shift and found a colour adaptation tied to eye movement (a08, abstract level only). Richters and Eskew (2009) found a partial replication, about d' = 0.4 after about 40 minutes (a09, search summary only). Philipona and O'Regan (2006) claimed that 3x3 matrices describing how surface colours change under illuminants predict unique hues (b10, second-hand). Witzel, Cinotti and O'Regan (2015) found the correlation holds for sensors unlike human photoreceptors, so it does not single out human sensorimotor structure (b11, abstract). Auvray, Hanneton and O'Regan (2007) trained blindfolded people on a camera-to-sound device: they could localise, walk to and point at targets, and recognise objects, with active camera use (b12, abstract).
- Held and Hein (1963) kitten carousel: 10 litter pairs, the active kitten walked, the passive littermate was carried in a gondola, same visual input. Active kittens developed normal visually guided behaviour; passive ones did not (about chance on a visual cliff). Numbers only from secondary summaries (a07, b13). Do not cite the figures.

### 2.3 Radical enactivism and critiques
Hutto and Myin keep two theses: the Embodiment Thesis (mind consists of organism-environment interaction) and a no-content thesis for basic minds (a26, b28). Standard critiques (a11, b02, a28):
- **Scale-up.** Sensorimotor loops look cognitively marginal; abstract thought, planning and language seem to need representation (Clark and Toribio 1994).
- **Extended cognition.** Enactivism relies on an agent/environment boundary that extended cognition dissolves.
- **Predictive processing.** Clark keeps internal models; Di Paolo, Thompson and others resist. The question is open (a28).
- **Evidence.** SEP calls behavioural support for embodiment "far from conclusive" (b03).

### 2.4 Formal and robotic models
- **Beer (2003)** evolved a minimal agent (7 distance sensors, 5 interneurons, 2 motor neurons) that categorises falling objects by active scanning. Best agent 99.83% on 24 evaluation trials after 80 generations, 97.08% on 10,000 random trials. 14 evolution runs; 7 reached an average above 90% (a15).
- **Laflaquiere et al. (2018)** show a naive agent can discover space, objects and a visual field from sensorimotor transitions alone, in simulation (a17, c19). Spectral clustering of the transition graph gives 3 predictable subgraphs (objects) and 1 weak one (environment, which changes randomly with 5% probability).
- **Weinstein, Sakcak and LaValle (2022)** formalise five tenets (embodiment, groundedness, emergence, attunement, perception) as a mathematical model with theorems. Section 4 defines a "degree of insufficiency" for a history summary and gives an algorithm for finite systems (a16, a24). Mathematical only.
- **Hadfi (2018)**: an enactive Markov decision learner with intrinsic valence on interactions and no external reward, compared with a classic learner in an 8 x 10 maze (18 food units, 1000 ticks per trial, 15 runs) (a18).
- **Maye and Engel**: Markov models of P(observation given action) for object perception and robot control (c20, [M]).

### 2.5 Enactivism and AI, 2022-2026 (position papers)
- **Rafiee and Sutton (2026)** argue AI should adopt four enactive ideas: experience, action-perception inseparability, autonomy, embodiment. LLMs imitate human text and cannot evaluate their own outputs without outsourced signals. Reinforcement learning has "structural resonance" but its reward is external. Passive observation (video models) only goes as far as the world keeps behaving like the data. Example from Goddu, Noe and Thompson (2024): predicting traffic-light regularities is not knowing how to change them. Open questions they list: how to measure action-perception coupling, skill benchmarks, whether a software agent with tools can be embodied. No experiments (a19, a23, a25, c18).
- **Barandiaran and Almendros (2024)** apply three agency criteria (individuality, normativity, interactional asymmetry). LLMs fall decisively short on the first two. Agentic add-ons (memory, planning, reflection, tools) shift asymmetry but do not create autonomy. A human in the loop makes the joint system fault-tolerant; without one, errors can accumulate (c16, c17).
- **Pezzulo, Parr, Cisek, Clark, Friston (2024)**: passive generative AI lacks the grounding of embodied agents (b20). **Lyre (2024)**: counter-view, grounding is gradual and LLMs show basic evidence in functional, social and causal grounding (b21). **Froese (2025)**: LLMs may be a novel non-biological sense-maker (c22, d18, not opened).
- **Hila (2025)** proposes an enactive HCI experiment (no data; a20). Others: Artificial Life and LLMs (c23), generative midtended cognition (c24), Interaction-Centered Intelligence (c25, [M]).
- Sweep result: no paper found that tests an enactive prediction on an LLM with a prompt-versus-prompt comparison (c26). Work is conceptual or about grounding.

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Adaptation to inverted vision takes days to weeks | about 2 weeks; Grill 18 days; Taylor subject saw chair correctly on day 8 | a03, a14 | [S] single-subject reports, K02 |
| Self-moved camera needed to identify objects with TVSS | fixed camera: no identification; moved camera: yes; simple shapes 100% after about 50 trials | a04, a13, b12 | [E] (3 sources, small N, old), K03 |
| Kitten carousel: active vs passive | 10 pairs; numbers unverified | a07, b13 | [S] unverified, K04 |
| Saccade-contingent colour adaptation | partial replication d' about 0.4 after 40 min | a08, a09 | [C] abstract only, K05 |
| Colour theory correlation does not single out human sensors | n/a (computational) | b10, b11 | [C] K06 |
| Change blindness in real conversation | Exp 1: 7 of 15 pedestrians noticed the person swap, all noticers student age; Exp 2 (construction-worker swappers): 4 of 12; film cut: 33% of 40 noticed (second-hand) | b08, b26, b27 | [E] robust, depends on social group, K07 |
| Action-sentence compatibility effect (ACE) fails a pre-registered replication | 18 labs, N = 1,278 (1,492 recruited, 214 excluded), 35,706 trials; 12 native-English labs: d = 0.0036, CI on log lift-off [-0.006, 0.004], equivalence test significant; 6 non-native labs: d = -0.019; no lab significant | b05, d12 | [E] K08 |
| ACE older meta-analysis | small, significant, delay-dependent, bias detected; k and g NOT read | b06, d13 | [C] abstract only |
| Post-Morey ACE study finds partial effects | Exp 1 N=120, backward key 202 ms (p=.003), forward 103 ms (p=.12); Exp 2 N=118; Exp 3 N=60 | b07 | [S] |
| Neuroimaging: conceptual processing uses same-modality regions | 212 experiments, 7 modalities, vs 1,582 on real action/perception | b04 | [S] K09 |
| Minimal agents categorise by active scanning | 99.83% (24 trials), 97.08% (10,000 trials); 7 of 14 runs above 90% | a15 | [E] model, K11 |
| ReAct over imitation/RL baselines | +34 pts ALFWorld, +10 pts WebShop | b23, c09 | [E] number, but see next rows |
| ReAct vs Act-only (same loop) | ALFWorld best of 6: Act 45%, ReAct 71%; ReAct-IM 53%; BUTLER 37%; WebShop SR 30.1 vs 40.0 | d05 | [C] K12 |
| ReAct gain tracks exemplar similarity | GPT-4 23.3 (base) vs 43.3 (thoughts upfront, not interleaved); GPT-3.5-Turbo 27.6 vs 46.6; GPT-3.5-Instruct 44.7 vs 61.9; Claude-Opus 56.6 vs 50.0 | d06 | [E] with d05, K28 |
| Voyager | 63 unique items in 160 iterations (3.3x), 2.3x distance, up to 15.3x faster milestones; wooden/stone/iron tools in 6/11/21 iterations vs AutoGPT 92/94/135; random curriculum -93% items; no self-verification -73%; GPT-3.5 for code 5.7x fewer items; diamond pickaxe in new world 19 +- 3 iterations with library vs 36 without | b24, c07, c08 | [S] one paper, no token-matched ablation, K13 |
| EmbodiedBench level split | 1,128 tasks, 24 models; GPT-4o 28.9% EB-Manipulation, 57.7% EB-Navigation; Claude-3.5-Sonnet 64.0% EB-ALFRED, 68.0% EB-Habitat | c01 | [S] |
| Vision matters only for low-level control | GPT-4o EB-Navigation 57.7 -> 17.4% without vision; EB-ALFRED and EB-Habitat text-only matches or beats vision | c02 | [S] K15 |
| Long-horizon collapse | EB-Habitat: Claude 96 -> 58%, GPT-4o 86 -> 64% | c03 | [E] with ENACT, K16 |
| Environment feedback worth 8-10 points | removing it: GPT-4o -10, Claude-3.5-Sonnet -8 (EB-ALFRED); 0-shot about 40%; mid resolution 500x500 beats 300 and 700 | c04 | [E] K14 |
| Replanning after execution feedback | GPT-4o BEHAVIOR task success 47.0 -> 59.0%, execution 53.0 -> 63.0%; additional-step errors 0.0 -> 3.0%; o1-preview 74.9% vs 64.2% next | c05, c06 | [E] K14 |
| ENACT forward vs inverse | 8,972 QAs; human accuracy about 92-97% at every horizon; alpha = 0.83. Real video, InternVL3.5-241B forward task accuracy 73.33, 50.00, 33.33, 13.33, 8.33, 3.33, 0, 0 (3 to 10 steps); inverse 90.00, 85.00, 55.00, 38.33, 21.67, 13.33, 6.67, 3.33 | b16, b17, b19 | [C] interpretation, K16, K17 |
| ENACT anthropocentric bias | aperture 60, 80 and fisheye worse; aperture 30 and low camera (-0.25 m) no difference (p > 0.1); right-hand preference | b18 | [S] K18 |
| Sensorimotor gap in LLM ratings (older models) | GPT-4 U=65, P=0.018, rank-biserial 0.69; GPT-3.5 U=67, P=0.010; PaLM U=76, P<0.001; Gemini U=77, P<0.001; GPT-4 matched humans in 16 of 28 non-sensorimotor, 4 of 20 sensory, 2 of 18 motor distributions | a21, b14, b15 | [C] K19 |
| Gap shrinks in frontier models | 1.17 M ratings, 4,442 concepts, 11 dims, 6 frontier LLMs; 9 of 11 dims meet human inter-rater baseline; text-only DeepSeek-v3 matches multimodal; chemosensory weak | d14 | [S] preprint |
| Spontaneous property generation stays poor | 21 LLMs, none above r = 0.37 with humans (human ceiling about 0.97 exp 1, 0.91 exp 2); named dimensions best r = 0.76 vs human ceiling about 0.89 | a22, c10, c11 | [S] K20 |
| SAE steering shifts grounding-style output | Gemma 3 4B: sensory +5.3%, motor +4.7%, internal +9.4%, social +14.7% | c12 | [S] |
| LLMs fail this/that contrast | 6,400 responses, 320 speakers, 5 LLMs, 2 languages | c15 | [S] K21 |
| Self-chosen probes vs oracle examples (text) | 50 hidden functions, T=15 turns: GPT5.4 single-turn 0.82 vs passive 0.78; GPT5.4-mini 0.74 vs 0.40; overall success 0.03 (Qwen3.6-35B), 0.20 (Mistral-Large-3), 0.64 (GPT5.4); 94.8% of Qwen failures never committed | d01 | [E] direction with d03, d17, K25 |
| Active vs passive views (vision) | GPT-5 View Hallucination 39.9 -> 68.1%; Rigid Containment 47.5 -> 67.5%; Spatial Distance 53.9 -> 49.1% with 30 random views; vs oracle views Rigid Containment 42.5 vs 95.0%, Physical Contact 64.2 vs 90.0% | d03 | [S] K23, K26 |
| Need-predict-review record | Qwen3.8-27B macro 72.8% vs 66.9% benchmark setup vs 73.5% oracle; other model 68.3 vs 65.8 vs 70.8 oracle; without extended reasoning 59.6 -> 60.1; vs ReAct-style record 68.4 vs 65.0 end to end (McNemar p < 0.001, CI +1.6 to +5.3) | d02, d04 | [S] same authors, one benchmark, K27 |
| Forward prediction before acting | WebArena GPT-4o: CoT 13.1, tree search 15.0, WMA 16.6; prompted next-state prediction 54.75% (Claude-3.5-Sonnet near random); WorldEvolver +2.24 ALFWorld, +3.33 ScienceWorld on a weaker model; GPT-5.4-mini better in 2 of 4 cells (+1.50, +3.33), worse in 2 (-2.99, -2.23); molecule agent loop alone 4.071 vs 4.088 one-shot vs 4.329 with prediction | d07, d08, d09 | [E] small and unreliable, K29 |
| Compact memory on long tasks | HiAgent: success 21% -> 42%, progress 38.61 -> 62.55, steps 26.41 -> 22.61, context 65% of baseline; no observation summary -30 pts (Tyreworld) | d10 | [C] small N, K30 |
| Masking vs summary | SWE-bench Verified, Qwen3-Coder 480B: masking 54.8% vs summary 53.8%; cost more than 50% below raw; Gemini 2.5 Flash turns 52 (summary) vs 44 (masking) vs 50 (raw); hybrid +2.6 pts | d11 | [C] K30 |
| Coupling can be measured | Qwen 765 wrong answers: 319 had sufficient evidence, 191 stopped too early, 20 out of budget, 234 indeterminate, 1 lost evidence; insufficient-to-sufficient 356 vs 322 | d16 | [S] K23 |

## 4. Mechanisms and models

Each is described so an engineer could build it. None is a theory result about enactivism; they are the measurable agent versions.

### 4.1 Sensorimotor contingency as a learned transition model
An agent learns, for each (state, action), what observation follows. That model is its "mastery".
- Data: tuples (o_t, a_t, o_{t+1}).
- Model: a predictor P(o_{t+1} | summary_t, a_t). Laflaquiere uses spectral clustering of the transition graph to find objects (highly predictable subgraphs) and environment (weakly predictable) (a17, c19). Maye and Engel use a Markov table (c20).
- Use: choose the action whose predicted outcome best reduces uncertainty, or compare predicted and actual next input to flag surprise.
- For a prompted LLM this becomes "predict the output of the next step, run it, compare". See 4.4 and 4.5.

### 4.2 Sufficiency of a history summary (Weinstein et al.)
Define how far a compact summary of history falls short of being a sufficient basis for predicting the future ("degree of insufficiency"). Section 4.5 of the paper gives an algorithm for finite systems (a24). Engineering reading: after you compress the history into a state line, test whether two histories mapped to the same summary lead to different future observations under the same actions. If yes, the summary dropped something that matters. Not tested on any LLM agent. [S]

### 4.3 Act-observe loop (ReAct family)
Loop: thought, action, observation, thought. Variants separate what matters (d05, d06):
- **Act-only**: actions and observations, no thoughts. Already a loop. ALFWorld best of 6: 45%.
- **ReAct**: adds interleaved thoughts. 71%.
- **ReAct-IM**: dense feedback thoughts. 53%.
- **Exemplar-CoT**: thoughts given upfront, not interleaved. In a replication it beat base ReAct for three models (GPT-4 43.3 vs 23.3).
Implementation point: control exemplar similarity to the test task, thought presence, and token budget separately, or the gain cannot be assigned to the loop.

### 4.4 Need-predict-review record (Lee, Mo, Han 2026)
A structured record the agent fills at each probe: (1) what evidence is needed for the question; (2) what it predicts the probe will show; (3) after the probe, a review of whether evidence is now sufficient. Compared with a free-form ReAct-style record (same model, actions, memory and reasoning budget): 68.4% vs 65.0% end to end, macro 72.8% vs 67.9%. Works only with extended reasoning on (Qwen 59.6 -> 60.1 without) (d02, d04). A re-analysis counts "insufficient to sufficient" episodes: 356 vs 322 (d16).

### 4.5 Predict-then-act with confidence gating (WorldEvolver, WMA)
Before choosing an action, simulate each candidate's next state. WMA trains a world model and uses it for choice (16.6 vs 13.1 vs 15.0 tree search, at 6.8x lower cost than tree search; d07). WorldEvolver is training-free: retrieve past transitions plus rules, predict, and gate by confidence; unreliable foresight can hurt, which the authors state (d08). Engineering rule: use the prediction only when its confidence passes a threshold, and log the net effect.

### 4.6 Active probe selection
ESI-Bench arms: passive single view, passive 30 random views, active exploration (max 30 steps), oracle trajectory (d03). Active beats equal passive when the model can pick well. The bottleneck is choosing the action, not seeing (oracle views 95.0 vs 42.5 on Rigid Containment). In text (d01) the model picks narrow, confirming queries. Fix candidates: forced diversity, a required disconfirming probe, code-chosen probes.

### 4.7 Working-memory compaction
- **HiAgent**: replace full history with subgoal chunks and summarised observations (d10).
- **Observation masking**: drop old observation text and keep actions and thoughts (d11).
Order of trial: masking first (cheap), summary only if it beats masking.

### 4.8 Coupling metrics (operational)
From d16. Per episode, label whether the evidence at stop was sufficient. Count: flip rate (answer changes after a probe, right-to-wrong and wrong-to-right), insufficient-to-sufficient rate, early-stop rate, budget-out rate. Needs ground-truth "sufficient evidence" labels; works for tasks with a known required view or test.

## 5. What holds up

### 5.1 Holds up
- **Real output feedback beats blind planning (K14, [E]).** Removing environment feedback costs 8-10 points on EB-ALFRED (c04). Replanning after execution feedback lifts BEHAVIOR 47.0 to 59.0% (c06). Matches schema G2 already.
- **Long-horizon decline is the main failure (K16, [E]).** EB-Habitat 96 to 58 (Claude), 86 to 64 (GPT-4o); ENACT forward 73.33% to 0% while humans stay at 92-97%.
- **Models choose probes badly (K25, [E]).** Two independent settings (text function induction; spatial vision) show premature stopping and narrow, confirming probes. Humans look for falsifying views.
- **ReAct's headline was not the loop (K28, [E]).** Act-only already loops. A replication ties ALFWorld to exemplar fit.
- **Forward prediction gives small, unreliable gains (K29, [E]).** +2 to +3.5 points where it works, negative cells for a stronger model, prompted next-state prediction 54.75%.
- **Change blindness is real but not simple (K07, [E]).** Group membership changes detection: 7 of 15 vs 4 of 12.
- **Action-language embodiment priming failed (K08, [E]).** 18 labs, zero significant, d = 0.0036 / -0.019. The authors warn it does not refute every embodiment effect.

### 5.2 Failures and corrections
- ACE: failed (b05, d12). Correction recorded in d12: the -0.019 figure belongs to the 6 non-native labs only; the 12 native labs are +0.0036. The older meta-analysis (b06, d13) found a small, delay-dependent effect with bias; its k and g were never read.
- Post-Morey partial ACE (b07): only one key or axis at a time, one condition reversed. Weak.
- Philipona and O'Regan colour theory weakened by Witzel et al. (K06).
- ReAct attribution: headline +34 and +10 over imitation/RL baselines, not over Act-only (K12, K28).
- b26 wording error ("all noticed") corrected in critique: 7 of 15 noticed.
- Xu et al. sensorimotor gap (older models) mostly gone in a 2026 preprint for frontier models (d14). Not peer reviewed; used rating prompts.

### 5.3 Moderators and boundary conditions
- ACE: delay between sentence and response sets the sign (d13); native vs non-native labs.
- Change blindness: social group of the swapper (b08, b26).
- Vision: helps low-level control, not high-level planning (c02).
- Reasoning on: the need-predict-review gain vanishes without extended reasoning (d02).
- Model strength: predict-then-act helps weak backbones more (d08).
- Passive views: random extra views can add noise (53.9 to 49.1; d03).
- Task type: Geometric Configuration and Specular Reflection did not benefit even from oracle views (d03).
- Sample: ESI results are two models, one benchmark, one real robot (8 tasks, 60.6 to 66.9%).

### 5.4 Interventions that worked and did not
Worked: environment feedback after execution; replanning (+12 points, cost +3% extra-step errors); subgoal chunking with observation summary (21 to 42%, small N); cheap observation masking (matches summary at half cost); need-predict-review with reasoning on (+3.4 points over ReAct-style); active view choice with a capable VLM; skill library in Voyager (single source).
Did not work or unclear: random passive extra views; self-directed text probes (below oracle examples); prompted next-state prediction without gating; longer image history (c04: models struggle with multi-step image history); LLM summarisation over masking (53.8 vs 54.8); Claude-Opus did not follow the exemplar pattern (d06).

## 6. Language models

How models behave and what moved results.

**Embodied planning benchmarks (c01-c06).**
- High-level household tasks: Claude-3.5-Sonnet 64.0% (ALFRED), 68.0% (Habitat). Low-level control is poor: GPT-4o 28.9% manipulation, 57.7% navigation.
- Without vision navigation falls 57.7 to 17.4%; text-only matches vision on high-level tasks.
- Long-horizon subsets are hardest. Environment feedback is worth 8-10 points. Zero-shot about 40%.
- Embodied Agent Interface: o1-preview 74.9% vs 64.2% next best; replanning 47.0 to 59.0%.

**ENACT (b16-b19).** Forward prediction collapses with step count in simulation and in real video (73.33 to 0). Inverse stays higher. Authors read this as language retrospection beating action-conditioned reasoning; no ablation separates that from other causes. Models show anthropocentric bias (fisheye, wide aperture, right hand).

**Agent loops.** ReAct and Voyager: see sections 3 and 5. The enactive reading of these is ours, not the authors' (critique.md).

**Active information gathering.**
- Text (d01): GPT5.4 0.82 (single-turn oracle output) vs 0.78 (passive) and lower active. GPT5.4-mini 0.74 vs 0.40.
- Vision (d03): GPT-5 View Hallucination 39.9 to 68.1% with active views. Models stop early with high confidence; humans do not.
- Scaffold change (d02, d04): a structured need-predict-review record plus reasoning on brings a frozen VLM within 0.7 and 2.5 points of oracle-view accuracy.

**Forward prediction (d07-d09).** Small, unreliable; gate by confidence.

**Memory (d10, d11).** Compact context helps or ties; masking is enough on SWE-bench.

**Grounding.**
- Xu et al. (2025, Nature Human Behaviour): gap grows from non-sensorimotor to sensory to motor for GPT-3.5, GPT-4, PaLM, Gemini.
- Chen et al. (2026 preprint): frontier models meet the human inter-rater baseline on 9 of 11 dimensions; text-only DeepSeek-v3 matches multimodal ones.
- Chlapanis et al. (2026): spontaneous property generation is far below humans (no model above r = 0.37) even though named-dimension ratings reach r = 0.76. The knowledge is present; it is not used unprompted. SAE clamping moves output +1.7% to +14.7%.
- Wang et al. (2026): this/that near-far contrast failed; no English-Chinese cultural difference.

**Enactive verdict.** Position papers (Rafiee and Sutton; Barandiaran and Almendros) judge LLMs non-autonomous; Froese and Lyre argue otherwise. No experiment decides it (K22).

What changed results, by rough size: oracle or sufficient evidence (up to +50 points on some ESI tasks); active views (up to +28); fitting exemplars to the test task (up to +20 on ALFWorld for GPT-4); memory chunking (+21, small N); environment feedback and replanning (8 to 12); structured prediction record (+3.4); forward prediction (+2 to +3.5, sometimes negative); masking vs summary (about 1).

## 7. What our agent should take

Enactivism is background only. Very little is new for the schema. Most of what survives confirms existing rules (G2, G10, S5). New items are small or must be tested first.

### Add now (established)

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| N1 | Keep S5 revision tied to real output from a run; environment feedback is worth 8-10 points and replanning about 12. Already G2/S5; this adds independent support, not a new rule. | G2 / S5 | [E] | c04, c06, K14 |
| N2 | Log accuracy by number of interaction steps for every multi-step task, so a long-horizon drop is visible. Logging only. | Section 6 logs | [E] | c03, b16, b17, K16 |
| N3 | Do not credit loop-only changes with ReAct-sized gains. When comparing arms, hold exemplar fit and thought tokens fixed. Add to the evaluation protocol. | G7 | [E] | d05, d06, K28 |
| N4 | Section 4b entry: do not design prompts from embodied-priming effects (ACE-type motor metaphors); the best test failed with d = 0.0036. | 4b | [E] | b05, d12, K08 |
| N5 | Do not trust a model's own stop or its choice of probe as evidence of sufficiency. Code decides stops, as G1/G10 already say; add "model-chosen probes tend to be narrow and confirming" to the reasons. | G10 / S6 | [E] | d01, d03, d17, K25 |
| N6 | Do not assume a text-only model lacks sensorimotor or situated knowledge for 2026 models; rating prompts show the gap mostly closed. Not a schema change: it removes a premise. | none | [C] | d14, c10, K31 |

### Test first

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| T1 | Require one disconfirming probe before commit (a probe whose result could rule out the leading answer). | O2 / O4 / S6 | [C] | d01, d17, K23, K25 |
| T2 | Predict-then-act step (predict the outcome of a run or candidate, run it, compare), gated by confidence. | O3 / S4 | [C] | d02, d04, d07, d08, d09, K17, K29 |
| T3 | Need-predict-review record at S5/S6 in place of free-form notes. | S5 / S6 | [S] | d02, d04, K27 |
| T4 | Masking old observations vs subgoal summary vs full history in long runs. | S / memory | [C] | d10, d11, K30 |
| T5 | Model-chosen vs code-chosen vs oracle probes at equal tokens (reasoning-task analogue of d01 and d03). | O2 | [C] | d01, d03, K23 |
| T6 | Subgoal library reuse (Voyager-style) with a token-matched ablation. | memory | [S] | c07, c08, K13 |
| T7 | Coupling metrics (flip rate, insufficient-to-sufficient rate, early-stop rate) as standard log fields. | Section 6 logs | [S] | d16, K23 |
| T8 | Periodic external check (human or code) vs unattended run. | G | [S] | c17, K24 |
| T9 | History-sufficiency check on state summaries (does the summary separate futures?). | S / memory | [S] | a24 |

Not additions: autonomy, individuality and normativity criteria (K22) have no operational test and stay out. Enactive formal models and minimal agents (K11) give no transfer to language-level reasoning.

## 8. Concrete tests on our bench

Bench items: ARC-style grid problems and BRAINTEASER-style puzzles (the harness in the repo), plus any multi-turn item with a checkable answer. All arms at equal total tokens (prompt, output and tool use). Report setup cost (G7). Same items per arm, at least 100 where the bench allows, paired differences with a confidence interval.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 disconfirming probe | ARC items with a runnable check; BRAINTEASER with a held-out variant | (a) plain; (b) model proposes probes freely; (c) model probes plus code requires one probe that could falsify the top candidate | accuracy; early-stop rate; wrong-commit rate | (c) beats (b) by 2-5 points; (b) about equal to (a) (d01, d17) |
| T2 predict-then-act | ARC items needing program execution; multi-step puzzles | (a) act directly; (b) predict output then run, always; (c) predict, gate by confidence, use only when passed | accuracy; right-to-wrong flip rate; extra tokens | (c) +1 to +3 points; (b) near zero or negative on strong models (d08) |
| T3 structured record | multi-turn items with 3+ probes | (a) free-form notes; (b) need / predict / review fields | accuracy; insufficient-to-sufficient rate | +2 to +4 points only with extended reasoning on (d04); none with reasoning off (d02) |
| T4 memory compaction | items needing 8+ steps | full history; mask old observations; LLM summary; subgoal chunks | accuracy by step count; tokens | masking about equal to summary; both beat full history on the longest items (d10, d11) |
| T5 who picks the probes | hidden-rule induction items (the d01 format on our grids) | self-chosen; code-chosen diverse probes; oracle-chosen examples | accuracy at turn budget T | oracle >= code-chosen > self-chosen (d01) |
| T6 skill library | repeated task family (same class, new instance) | no library; library; library with verified entries only | accuracy on later items; tokens per item | gain on later items; size unknown (c08) |
| T7 coupling logging | any multi-step run | none (logging only) | the four coupling counts | descriptive; guides T1 and T5 |
| T8 external check | long unattended runs | no check; code check every k steps | accuracy; error accumulation | small gain (K24 is conceptual) |
| N2 step-count curve | all multi-step items | single arm | accuracy by number of steps | decline expected; compare slope with ENACT (73 to 0) and EB-Habitat (96 to 58) |

## 9. What does not transfer, and why

- **Body, sensors and sensorimotor contingencies.** Our agent has no body. The contingency theory concerns the feel of seeing. Scaffolds have no analogue except tool outputs, which T2 and T3 already use.
- **Autopoiesis, autonomy, normativity, sense-making.** Position papers judge LLM agents non-autonomous (K22). No operational test. A scaffold cannot give the model its own viability.
- **Embodied priming effects.** Failed at scale (K08). Do not write "act as if you hold the object" prompts.
- **Human developmental evidence.** Kitten carousel, inverting goggles, TVSS: single-subject, small N, or unverified (K02, K04). They show learning needs self-produced action in biological perception. Our model does not learn at run time, so the claim does not carry.
- **Vision results.** Active views help VLMs on spatial tasks (d03). Our items are mostly text or grids. The text analogue is mixed (d01).
- **Minimal-cognition models.** Beer's 99.83% shows a 5-neuron agent can categorise by scanning, not that language reasoning works this way (K11).
- **"Situated input always helps."** False for high-level planning (c02).
- **Longer image history.** Models struggled with multi-step image history; more did not help (c04).
- **Benchmarks built for other aims.** ReAct, Voyager and EmbodiedBench were not designed to test enactivism. Calling them enactive tests is our reading (critique.md).

## 10. Open questions

1. At strictly equal tokens, does self-directed probing beat passive reading on a pure reasoning task? Evidence is split: text (d01) vs vision (d03).
2. How much of Voyager's gain is the loop, the skill library, or extra tokens? No token-matched ablation found.
3. Does a predict-then-act step close the ENACT forward/inverse gap? Nobody has run it on ENACT.
4. Does a compact state summary or masking stop the ENACT and EB-Habitat collapse? Not tested there.
5. Winter 2022 meta-analysis: k, g and per-lab spread not read. Does any embodied effect survive that could matter for prompts? Probably not.
6. Is the Chen et al. 2026 preprint result confirmed after peer review? Does spontaneous use (Chlapanis) improve with newer models?
7. Can coupling be measured without ground-truth sufficiency labels on open reasoning tasks?
8. Replanning added-step cost (0 to 3%) vs gain: measured only on BEHAVIOR; d07-d09 did not report cost.
9. Original numbers for Held and Hein 1963, Bompas and O'Regan 2006, Richters and Eskew 2009, Philipona and O'Regan 2006 ([M]); low priority.
10. Does Froese's "novel sense-maker" argument or Barandiaran's agency criteria yield any testable scaffold property? Not opened; the K22 criteria stand.
11. ENACT's inverse-over-forward reading is the authors' guess; which ablation separates language retrospection from other causes?

## 11. Sources

[V] = opened and read in this study; [M] = snippet, abstract, or second-hand only (as recorded in the evidence files). Evidence ids in brackets.

- [V] O'Regan and Noe (2001) A sensorimotor account of vision and visual consciousness, Behavioral and Brain Science - https://redwood.berkeley.edu/wp-content/uploads/2020/08/oregan-noe01.pdf [a01, a02, a03, a04, a05, a06]
- [M] Held and Hein (1963) Movement-produced stimulation in the development of visually guided behavior, J Comp Phys - https://www.simplypsychology.org/held-and-hein-1963.html [a07]
- [M] Bompas and O'Regan (2006) Evidence for a role of action in colour perception, Perception 35; and More evidence - https://jov.arvojournals.org/article.aspx?articleid=2192816 [a08]
- [M] Richters and Eskew (2009) Quantifying the effect of natural and arbitrary sensorimotor contingencies on chroma - https://jov.arvojournals.org/article.aspx?articleid=2193451 [a09]
- [V] Wikipedia: Enactivism (secondary; reviewed 2026-11) - https://en.wikipedia.org/wiki/Enactivism [a10, a11, a27]
- [V] Internet Encyclopedia of Philosophy: Enactivism - https://iep.utm.edu/enactivism [a12, a26, a28]
- [V] Wikipedia: Sensory substitution (Bach-y-Rita, Collins, Saunders, White, Scadden 1969 Nature, TVSS; tongue disp - https://en.wikipedia.org/wiki/Sensory_substitution [a13]
- [V] Di Paolo (2000) Homeostatic adaptation to inversion of the visual field and other sensorimotor disruptions, SA - https://users.sussex.ac.uk/~ezequiel/dp-erasmus.pdf [a14]
- [V] Beer (2003) The dynamics of active categorical perception in an evolved model agent, Adaptive Behavior 11(4):2 - https://www.cs.swarthmore.edu/~meeden/DevelopmentalRobotics/beer03.pdf [a15]
- [V] Weinstein, Sakcak and LaValle (2022) An enactivist-inspired mathematical model of cognition, arXiv 2206.06096 - https://arxiv.org/pdf/2206.06096 [a16, a24]
- [V] Laflaquiere (2018) Grounding the experience of a visual field through sensorimotor contingencies, arXiv 1810.0 - https://arxiv.org/pdf/1810.01871 [a17]
- [V] Hadfi (2018) Investigating enactive learning for autonomous intelligent agents, arXiv 1810.04535 - https://arxiv.org/pdf/1810.04535 [a18]
- [V] Rafiee and Sutton (2026) Toward enactive artificial intelligence, arXiv 2605.24238 - https://arxiv.org/pdf/2605.24238 [a19, a23, a25]
- [V] Hila (2025) An enactivist approach to human-computer interaction, arXiv 2509.07871 - https://arxiv.org/html/2509.07871 [a20]
- [V] Xu, Peng, Nastase, Chodorow, Wu and Li (2025) Large language models without grounding recover non-sensorimotor - https://www.nature.com/articles/s41562-025-02203-8 [a21, c13, d15]
- [V] Chlapanis, Menis Mastromichalakis and Papadimitriou (2026) The grounding gap: how LLMs anchor the meaning of a - https://arxiv.org/pdf/2605.08837 [a22, c10, c11, c12]
- [V] Stanford Encyclopedia of Philosophy, Embodied Cognition, section 2.4 enactivism - https://plato.stanford.edu/entries/embodied-cognition [b01, b02, b03, b04, b28]
- [V] Morey et al. (2022) A pre-registered, multi-lab non-replication of the action-sentence compatibility effect (A - https://pmc.ncbi.nlm.nih.gov/articles/PMC9038876 [b05, d12]
- [V] Winter, Dudschig, Miller, Ulrich, Kaup (2022) The ACE: meta-analysis of a benchmark finding for embodiment, Ac - https://pubmed.ncbi.nlm.nih.gov/36103797 [b06]
- [V] Cai, Qi, Fan (2025) ACE in third-person action sentences, Frontiers in Psychology - https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2025.1562351/full [b07]
- [V] Simons and Levin (1998) Failure to detect changes to people during a real-world interaction, Psychonomic Bulle - https://link.springer.com/article/10.3758/BF03208840 [b08, b26, b27]
- [V] Scholarpedia: Sensorimotor theory of consciousness - http://www.scholarpedia.org/article/Sensorimotor_theory_of_consciousness [b09, b10, b29]
- [V] Witzel, Cinotti, O'Regan (2015) What determines the relationship between color naming, unique hues, and sensor - https://pubmed.ncbi.nlm.nih.gov/26114682 [b11]
- [V] Auvray, Hanneton, O'Regan (2007) Learning to perceive with a visuo-auditory substitution system: 'the vOICe',  - https://pubmed.ncbi.nlm.nih.gov/17455756 [b12]
- [M] Held and Hein (1963) Movement-produced stimulation in the development of visually guided behavior - https://pubmed.ncbi.nlm.nih.gov/14050177 [b13]
- [V] Xu, Peng, Nastase, Chodorow, Wu, Li (2025) LLMs without grounding recover non-sensorimotor but not sensorimoto - https://pmc.ncbi.nlm.nih.gov/articles/PMC12454144 [b14, b15]
- [V] Wang, Huang et al. (2025) ENACT: Evaluating Embodied Cognition with World Modeling of Egocentric Interaction - https://arxiv.org/abs/2511.20937 [b16, b17, b18, b19]
- [V] Pezzulo, Parr, Cisek, Clark, Friston (2024) Generating meaning: active inference and the scope and limits of p - https://pubmed.ncbi.nlm.nih.gov/37973519 [b20]
- [V] Lyre (2024) 'Understanding AI': semantic grounding in large language models - https://arxiv.org/abs/2402.10992 [b21]
- [V] Toward Enactive Artificial Intelligence (2026 position paper) - https://arxiv.org/html/2605.24238 [b22, c18]
- [V] Yao et al. (2022) ReAct: synergizing reasoning and acting in language models - https://arxiv.org/abs/2210.03629 [b23, c09, d05]
- [V] Wang et al. (2023) Voyager: an open-ended embodied agent with large language models - https://arxiv.org/abs/2305.16291 [b24]
- [V] Ahn et al. (2022) SayCan: do as I can, not as I say - https://arxiv.org/abs/2204.01691 [b25]
- [V] Li et al. (2025) EmbodiedBench: benchmark of 24 MLLMs as embodied agents - https://arxiv.org/pdf/2502.09560 [c01, c02, c03, c04]
- [V] Li et al. (2024) Embodied Agent Interface (NeurIPS D&B) - https://arxiv.org/pdf/2410.07166 [c05, c06]
- [V] Wang et al. (2023) Voyager: open-ended embodied agent with LLMs - https://arxiv.org/html/2305.16291 [c07, c08]
- [V] Xu et al. LLM_grounding code (readme) - https://github.com/qxu1994/LLM_grounding [c14]
- [V] Wang, Chersoni, Huang (2026) Do LLMs capture embodied cognition and cultural variation? Demonstratives (ACL 20 - https://arxiv.org/abs/2604.25423 [c15]
- [V] Barandiaran and Almendros (2024) Transforming Agency: mode of existence of LLMs - https://arxiv.org/html/2407.10735 [c16, c17]
- [V] Laflaquiere, Hemion, Garcia Ortiz, Baillie (2018) Grounding perception: developmental approach to sensorimotor - https://arxiv.org/pdf/1810.01870 [c19]
- [M] Maye and Engel: discrete computational model of sensorimotor contingencies - https://www.researchgate.net/publication/224252430 [c20]
- [M] Laflaquiere et al. (2018) Discovering space - https://arxiv.org/pdf/1806.02739 [c21]
- [M] Froese (2025) Sense-making reconsidered: LLMs and the blind spot of embodied cognition (PsyArXiv) - https://osf.io/preprints/psyarxiv/w7hg4_v1 [c22]
- [V] From Text to Life: reciprocal relationship between Artificial Life and LLMs (2024) - https://arxiv.org/pdf/2407.09502 [c23]
- [V] Generative midtended cognition and Artificial Intelligence (2024, v2 2026) - https://arxiv.org/pdf/2411.06812 [c24]
- [M] Interaction-Centered Intelligence (2026) arXiv 2606.00807 - https://arxiv.org/pdf/2606.00807 [c25]
- [V] Sweep for direct enactive tests of LLMs, 2020-2026 - https://api.semanticscholar.org/graph/v1/paper/search [c26]
- [V] Mohiuddin, Chalamalasetti, Hakimov, Schlangen (2026) Don't Let Me Ask for It: LLM deficiencies in active multi - https://arxiv.org/abs/2608.03388 [d01]
- [V] Lee, Mo, Han (2026) Rethinking Active Perception with Passive VLMs (ESI-Bench evaluation) - https://arxiv.org/abs/2612.03306 [d02]
- [V] Hong, Liu, Yin, Li, Guibas, Fei-Fei, Wu, Choi (2026) ESI-Bench: embodied spatial intelligence that closes the  - https://arxiv.org/abs/2605.18746 [d03, d17]
- [V] Lee, Mo, Han (2026) ablation: goal-prediction-review record vs ReAct-style free-form reasoning - https://arxiv.org/pdf/2612.03306 [d04, d16]
- [V] Verma, Bhambri, Kambhampati (2024) On the Brittle Foundations of ReAct Prompting for Agentic LLMs - https://arxiv.org/abs/2405.13966 [d06]
- [V] Chae et al. (2025) Web Agents with World Models (WMA), ICLR 2025 - https://arxiv.org/abs/2410.13232 [d07]
- [V] Zhang, Zhang, Ng, Deng (2026) Self-Evolving World Models for LLM Agent Planning (WorldEvolver) - https://arxiv.org/abs/2606.30639 [d08]
- [V] Li et al. (2026) WMLLM: predict-then-act world modeling for optimization agents - https://arxiv.org/abs/2609.01608 [d09]
- [V] Hu et al. (2024) HiAgent: hierarchical working memory with subgoal chunks and summaries - https://arxiv.org/abs/2408.09559 [d10]
- [V] Lindenbauer et al. (2025) The Complexity Trap: observation masking vs LLM summarization for agent context - https://arxiv.org/abs/2508.21433 [d11]
- [V] Winter, Dudschig, Miller, Ulrich, Kaup (2022) ACE meta-analysis, Acta Psychologica 230:103712 (abstract record - https://doi.org/10.1016/j.actpsy.2022.103712 [d13]
- [V] Chen, Chersoni, Huang, Marelli (2026) Emergent sensorimotor representations in LLMs (Research Square preprint, - https://doi.org/10.21203/rs.3.rs-9939472/v1 [d14]
- [M] Froese (2025) Sense-making reconsidered: LLMs and the blind spot of embodied cognition (PsyArXiv); Held and He - https://osf.io/preprints/psyarxiv [d18]

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 10 established claims: 6 confirmed as written, 4 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **A16.07-K01** (reworded: the sources support less). O'Regan and Noe 2001 does lean on older results (Stratton, Kohler, TVSS, change blindness) but also states novel predictions (e.g. the eye-position-contingent colour armchair experiment, sec 5.8) and Scholarpedia presents TVSS-type predictions as confirmation; no listed source says predictions are post-hoc or that mastery/knowledge are not operationalised (Wikipedia critiques are scale-up and representation). Corrected claim: The sensorimotor-contingency theory (O'Regan and Noe 2001) draws much of its support from reinterpreting older data (inversion goggles, TVSS, change blindness) while also proposing untested predictions (e.g. eye-position-contingent colour experiment); critics (Clark and Toribio 1994; Clark 2006; Rowlands) argue it does not scale up to abstract thought and still needs mediating representation.
- **A16.07-K03** (reworded: the sources support less). The fixed-versus-self-moved camera contrast is Bach-y-Rita TVSS lore reported secondhand by O'Regan and Noe and Wikipedia; Auvray 2007 tested blindfolded sighted participants using a hand-held camera with the vOICe (auditory), had no fixed-camera condition, and O'Regan is a co-author of Auvray and of the main source. Corrected claim: Reports of tactile-visual substitution (Bach-y-Rita TVSS, as described by O'Regan and Noe 2001) say blind users could not locate or identify objects in space with a fixed camera and did so only when moving the camera themselves; Auvray, Hanneton and O'Regan 2007 (vOICe, blindfolded sighted participants, hand-held camera, no fixed-camera control) show object recognition and localisation through active sensorimotor interaction.
- **A16.07-K07** (reworded: the sources support less). 7 of 15 and 4 of 12 verified in Simons and Levin 1998, but Exp 2 swappers were dressed as construction workers, i.e. out-group for the student pedestrians, not 'in-group-looking'; in-group experimenters (Exp 1) were noticed by all younger pedestrians. Corrected claim: Change blindness occurs in real settings but depends on social group: in Simons and Levin 1998 only 7 of 15 pedestrians noticed a person swap (all those who noticed were student age, like the experimenters); when the swapped experimenters were dressed as construction workers (an out-group for students), only 4 of 12 student pedestrians noticed. It supports the 'no rich inner picture' view only loosely.
- **A16.07-K29** (number corrected). WMA paper (GPT-4o policy, WebArena): vanilla CoT 13.1, tree-search agent 19.2 (15.0 is the tree-search score without action selection), WMA 16.6, i.e. WMA is below tree search in absolute SR; WorldEvolver (+2.24/+3.33 on Gemma, GPT-5.4-mini -2.99 and -2.23 cells) and 54.75% next-state accuracy verified; WMLLM page has no such number and is not cited by these numbers. Corrected claim: Forward prediction before acting gives small and unreliable gains: the WMA web agent reaches 16.6% on WebArena vs 13.1% for vanilla CoT but stays below the oracle-state tree-search agent (19.2%); WorldEvolver adds about +2 to +3 success points on the weaker Gemma backbone but has negative cells (-2.99, -2.23) on GPT-5.4-mini; prompted-only LLM next-state prediction is near chance (54.75% average, Claude-3.5-Sonnet near random).
- **A16.07-K14** (now single-source: only one opened source, code check).
