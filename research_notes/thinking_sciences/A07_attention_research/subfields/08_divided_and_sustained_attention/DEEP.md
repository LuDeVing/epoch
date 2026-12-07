# Divided and sustained attention: deep document

*Subfield A07.08. Built from evidence_a-d.jsonl (a01-a28, b01-b28, c01-c30, d01-d17), claims.jsonl (K01-K34) and critique.md in this folder. Evidence ids are in brackets. Section 11 marks each source opened [V] or snippet only [M]. Status marks: [E] established, [S] single source, [C] contested.*

## 1. What it is

Two linked problems. Both ask what happens when a limited processor is asked to do too much, or to do one thing for too long.

**Divided attention (dual-task costs).** A person does two tasks at once or in quick succession. The second is slower or worse. The cost shows as longer reaction time, lower accuracy or lost memory. The question is where the limit sits: one shared pool of effort, one serial central stage, crosstalk between the tasks, or strategy.

**Sustained attention (vigilance decrement).** A person watches for rare signals for a long time. Detection gets worse with time on task. The classic result is a drop in hits within the first 30 minutes. The question is whether this is lost sensitivity, a stricter response criterion, more lapses, mind wandering, or an artefact of the artificial lab vigil.

**Why it matters for our agent.** The agent is one language model run through a scaffold, with one task per call. The human literature suggests two things in one call cost something and long runs decay. The LLM literature (2024-2026) now shows both in measurable form: compliance falls as rules stack, success decays with step count, and rare actions are missed in long contexts. This document separates what is solid from what is borrowed by analogy and says what the schema should take.

**Warning on analogy.** An LLM has no fatigue, arousal or effort pool. Whatever it shows must come from context length, interference between tokens, attention dilution or self-conditioning. The human work gives hypotheses and test designs, not mechanisms. The clearest direct transfer is a measurement lesson: log hits and false alarms separately, and measure by position in the run.

## 2. History and theories in depth

**Dual-task line.**
- Telford (1931) and Welford (1952): the psychological refractory period. A second response is delayed when it follows soon after a first. Welford proposed one central mechanism handling one signal or group at a time [a11].
- Kahneman (1973), *Attention and Effort*: one limited pool of effort tied to arousal. Tasks demand effort; a policy allocates it; capacity flexes with arousal. We read only a critique (Hommel 2020) and a pupillometry review, not the book [a17, d16]. The review says the pupil dilates with demand (Kahneman & Beatty 1966, digit span; 1967, tone pitch discrimination) and plateaus or falls below baseline under overload (Poock 1973; Unsworth & Robison 2015, 2017) [d16]. That supports the weak claim that demand raises engagement up to a limit. It does not test a single pool [K34].
- Pashler (1984, 1994): central bottleneck. Response selection is one stage serving one task at a time. Locus-of-slack logic gives four diagnostic predictions [a11].
- Navon & Gopher (1979), Wickens (1984, 2002): multiple resources; cost depends on shared resource type. Hommel (2020) calls resource accounts near-circular because the resource is never defined apart from the cost it explains [a12].
- Tombu & Jolicoeur (2003): central capacity sharing. Serial processing is the case where task 1 gets 100% of capacity. Predicts the second-task delay is under the full gap when sharing occurs [a27].
- Meyer & Kieras (1997, 1999): EPIC and adaptive executive control. Processors run in parallel; an executive postpones steps only to obey priority and order. The bottleneck is strategic, not structural. Predicts near-zero cost after practice [a26].
- Hommel (2020): event-coding account. Crosstalk between task codes causes the cost (backward crosstalk effect). Priming convergent thinking shrinks it (Fischer & Hommel 2012); gamma binaural beats enlarge it (Hommel 2016) [a12].
- Salvucci & Taatgen (2008) threaded cognition and ACT-R: threads share a procedural resource. Background knowledge only [c26].

**Vigilance line.**
- Mackworth (1948): clock watch with rare double-step jumps. Detection fell steeply after the first half hour. A phone call, a 30-minute break or feedback cut the decrement. Urging people to try harder did nothing. Numbers are second-hand from a Jerison & Pickett (1963) figure: curve A about 85% to 75%; curves B and C from about 67% and 72% to just above 50% over 80-120 minutes; about 30 signals per hour [a01].
- Signal detection era: Broadbent & Gregory (1965) found no d' fall (event about every 3.5 s). Baddeley & Colquhoun (1969): criterion rose slightly, d' flat (signal probability 2-36%). Swets & Kristofferson (1970): no d' decrement over 10 studies, but five continuous-clock studies had one. Swets (1977): about 30 studies. Resolution then: sensitivity falls mainly with fast events (2.5 s or less apart) and successive tasks [a03].
- Theory zoo (Klein & Feltmate 2025): 12 named accounts, including inhibition, filter (Broadbent 1958), observing response, arousal (Hebb 1955), expectancy (Deese 1955), probability matching (Craig 1978), resource depletion (Wickens), mindlessness, resource control (Thomson, Besner & Smilek 2015), opportunity cost (Kurzban), adaptive gain (locus coeruleus), energy budget (Christie & Schrater 2015) [a05, a24, a25, b07]. Conclusion: no single theory will suffice [K03].
- Hancock's iatrogenic critique: the artificial vigil produces the decrement. Counter-evidence: mammography readers showed no sensitivity decrement (Taylor-Phillips 2015) [a28].
- Short tests: Psychomotor Vigilance Task (Dinges & Powell 1985; lapse = RT of 500 ms or more; about 4 h sleep loss gives moderate-to-large effects even in 3-minute versions) and SART (Robertson 1997) [a06].

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Sensitivity decrement across 42 studies | Overall effect 0.71 (mean 0.73, median 0.55, SD 0.75), 138 conditions. Simultaneous/low rate/sensory 0.91 (7); simultaneous/high/sensory 0.74 (30); simultaneous/high/cognitive 0.47 (30); successive/low/sensory 0.38 (15); successive/high/sensory 0.72 (45) | See et al. 1995 via review [a02] | [E] real on fast, long tasks |
| Mackworth clock decline | About 85% to 75% (A); 67% and 72% to just above 50% (B, C); about 30 signals/h; 80-120 min | Mackworth 1948 via Jerison & Pickett [a01] | [E] qualitative; numbers second-hand |
| Same decrement for memory-heavy and comparison tasks | N=57 (28/29); 1,200 trials of 2 s, four 10-min blocks, 40 critical trials. Block F(1,55)=13.46; task x block F=0.00, p=.97. A' .965 to .944 (simultaneous), .972 to .954 (successive). Reported eta2 .24 recomputes to about .20 | Gartenberg 2018 [a09, b01, d04] | [S] |
| RT cutoff inflates the decrement | No cutoff: task effect F=0.25, p=.62. 1,500 ms cutoff: block F(1,55)=20.90, task F=4.31 p<.05. Beta rose (F=17.84), A' fell modestly (F=11.29). Reported eta2 .38 recomputes to about .28 | Gartenberg 2018 [b02, d04] | [S] |
| Decrement as bias, lapses, guessing | N=366, forced pace 40 trials/min, preregistered; more conservative bias, more lapses, fewer lucky guesses; no sensitivity loss | McCarley et al. 2026 [b08] (abstract only) | [C] |
| Sensitivity decline vanished against lures | A' 0.905 to 0.886 (Feltmate 2020); 0.926 to 0.905 (Luna 2018); Luna 2021 decline only near floor false alarms; Roman-Caballero 2022: lapses replace it | Thomson et al. 2016 and later [a04] | [C] |
| Demand steepens decrement; mind wandering does not follow | N=78. High demand no-go accuracy .59 to .50, F(3,111)=5.45; low demand flat .65 to .66. Mind wandering .34 to .47 | Martinez-Perez 2023 [b05] | [C] |
| Mind wandering tracks decrement | Two studies, N=730 | 2024 JEP:HPP [b06] | [C] |
| EEG cannot separate mind wandering | N=30; chance-corrected 50.77% (vigilance/demand), 52.14% (self-report) | 2020 Eur J Neurosci [b11] | [S] |
| Large possible loss removes d' decline | d' slope/min: none -0.105; large anticipated loss -0.0033 (t(17)=-0.162, p=.873); small continuous loss -0.08 (t(17)=-5.85). Overall d' 2.87 vs 3.76, t(34)=-2.80. 18 per group | Esterman 2016 [b03, b04] | [S] |
| Unrelated secondary task cures under-load decrement | N=117 assigned; F(3,342)=20.27, eta2p=.15; driving-related task did not help | Mishler & Chen 2023 [a10] | [S] |
| Serial bottleneck survives reward | Exp 1a N=12: adjusted cost 380 ms vs 300 ms gap (not different); raw 208 ms, t(11)=2.53. Exp 1b N=8: accuracy 84.3 vs 84.4%, cost 288 ms. Exp 2 N=9, 5 sessions | Han & Marois 2013 [a13] | [E] |
| Near-zero cost after practice | N=8, 2,064 trials; session 5: 4+-4 ms and 11+-10 ms. Exp 2 N=7, error 2.6% to 12% | Schumacher 2001 [a14] | [C] |
| Latent bottleneck | Hidden when mean RT1 is 200-400 ms; 2026 three experiments support one-direction spill-over | Van Selst 1999; Ruthruff 2003; 2026 [b15-b17] | [C] |
| Bypass is rare | Eye movements, analog tracking, a practised tone judgement; Greenwald & Shulman no-interference did not hold | Lien 2006 [b13, b14] | [E] |
| Unpredictable order breaks passive queue | N=16; 15 gaps -1,000 to +1,000 ms; at gap 0 only 0.8% of trials had |RT2-RT1| under 150 ms; PRP slope -1.3 | Sigman & Dehaene 2006 [a15] | [S] |
| Working-memory theories: no winner | N=192; dual-task ES -1.65, suppression -2.89 | Doherty 2019 [a16] | [S] |
| Supertaskers | N=200; 2.5% (about 5) no cost | Watson & Strayer 2010 [b18] | [S] |
| Phone and driving | +0.25 s RT; hands-free similar; 33 and 23 studies | Caird 2008; Horrey & Wickens 2006 [b19, b20] | [E] |
| Mammography: no decrement | Sensitivity did not fall | Taylor-Phillips 2015 [a28] | [C] |
| Interventions mixed | Video game N=77 improved; vibrotactile break N=150 restored; modafinil N=89 improved | Al-Shargie 2019 [b10] | [C] |
| LLM compliance falls with instruction count | 20 models, 10-500 instructions, 5 seeds. At 500: o3 62.8%, grok-3 61.9%, claude-3.7-sonnet 52.7%, claude-opus-4 44.6%, claude-sonnet-4 42.9%, deepseek-r1 30.9%, qwen3 26.9%; best 68%; exponential models floor 7-15% | IFScale 2025 [b23, c05, d14] | [E] |
| Omission, primacy, latency | llama-4-scout omission:modification 34.88 at 500. Primacy peaks at 150-200 instructions, fades to 1.0-1.5 beyond 300. o4-mini 12.4 s to 436 s; o3 26.3 s to 219.6 s | IFScale [b24, c06, d14] | [E] |
| Adding a task lowers rule compliance | Over 8,000 prompts, 3 models; baseline 86.1/89.3/88.9%; drop 2-21%; terminal rules up to 50 points (end_checker -50 DeepSeek; json_format -50 Llama; number_bullet_lists -44 DeepSeek). 3 GSM8K: o4-mini 86.8 to 69.1; DeepSeek 87.5 to 72.5; Llama 97.5 to 86.2 | Mittal 2026 PM [a18, a21, c23] | [S] |
| Reminder helps one rule, little when stacked | One rule to 92.6-100%. Stacked +5.8, +1.7, +2.5 points; range +25 to -20. 5 rules no task: 55.0/65.0/95.0; with 3 GSM8K 32.5/65.0/75.0 | Mittal 2026 PM [c21, c22] | [S] |
| Task accuracy under rule: confounded | o4-mini single 93.3 task-only; with rule x1 85.9, x3 26.7, x5 53.7. The 93-to-27 mixes chaining and rule; clean loss about 7 points. DeepSeek 87.8 to 76.7; Llama 94.4 to 64.4 at x3 | Mittal 2026 PM [d01, d07] | [C] |
| Prospective memory worse than recall | Recall about 98-100% to 100K tokens; prospective over 90% to under 40%. Overloaded trigger: GPT-4o -73, Qwen3-32B -71 points. PM 47.1% (math right, n=272) vs 37.8% (wrong, n=143) | TriggerBench 2026 [c02, c03] | [E] with Mittal |
| LLM dual-task reading shift | Humans N=14 of 33: gap .064 dual vs .025 single vs .035 noisy. Only GPT-4o, o3-mini, o4-mini show it; GPT-4.1, DeepSeek-V3, Llama-3.3, Gemma-3 lose equally in noisy and dual | Emura & Sugawara 2026 [b25, c01, d03] | [S] |
| Proactive beats retroactive interference | 39 models, d=1.73; PI 94% to 3%; RI near ceiling to 50 updates, 25% at 300; hallucination under 1% | Chattaraj & Raj 2026 [b26, c04] | [S] |
| Lost in the middle | U-shape; GPT-3.5 with answer mid-context below closed-book 56.1% | Liu 2023 [b28, c13] | [E] |
| Context length alone hurts | 13.9% to 85% drops; whitespace at 30K: Llama GSM8K at least 7%, VarSum 48%, Mistral GSM8K 30% | Du 2025 [b27] | [C] |
| Success decays with step count | 9 models, n=10,664; near-perfect to near zero within 16 steps. Logit slope per horizon doubling: natural -0.44, compressed -0.69 (p=3e-6), padded -0.40 (p=0.51). Per-step 0.58 to 0.44; r=0.61 gives 0.42 at 8 steps, 0.24 at 100 | Mittal 2026 Rot [c10, d02, d10] | [E] |
| Self-conditioning | Non-thinking: turn-100 accuracy falls as injected error goes 0 to 100%; Qwen3 thinking flat | Sinha 2026 [d09] | [E] |
| Rare action missed in long transcripts | Opus 4.6 thinking recall 98.6% to 88% after 800K; obvious needle 99.7% (100K) to 69% (800K); subtle misses 2x-30x more | Martin & Roger 2026 [d05] | [S] |
| 400-step hazard | Qwen3-8B 0.0019 to 0.011 per step; carried counter failed 20/20 seeds with a block, 0/20 with oracle reminder | Serval 2026 [d08] | [S] |
| Goal drift | Scaffolded Claude 3.5 Sonnet near-perfect past 100,000 tokens in hardest setting; all drifted | Arike 2025 [c11] | [S] |
| n-back | ChatGPT d' about 1 at 3-back; most near chance at 3-4-back; strong model 90.08/90.08/84.75% at 8/9/10-back | Gong 2024; Hu & Lewis 2025; Xiong 2026 [c15-c17] | [C] |
| Strong memory, weak control | Beat human norms on span; worse on incongruent flanker and set shifting; reasoning no help on WCST | de Langis 2025 [c18] | [E] |
| Irrelevant sentence | Lowers math accuracy; 20-sample self-consistency adds over 11 points; correct answer in 99.7% of sets, best macro accuracy 45% | Shi 2023 [c14] | [E] |
| Multi-problem prompts | 53,100 prompts, 13 LLMs; classification 75.5% single vs 72.3% batched; SelectOne 32.0 points below labeling (d=1.8) | ZeMPE [a19, d11] | [S] |
| Bundling helped (2023 models) | GPT-4 single 30.8, batch 32.2, multi 43.2; Llama-2-70B 8.7, 7.9, 16.0; 1.46x faster | MTI Bench [b21, c07, d12] | [C] |
| Six-task prompt degradation | Gemma -38.8%, Granite -26.4%, Qwen -3.7%, Llama +8.1%, DeepSeek +12.5% | 2025 MDPI [a20] | [S] |

## 4. Mechanisms and models

**4.1 Central bottleneck (human).**
- Stages: perception (parallel), response selection (one at a time), motor (parallel). RT2 = max(own stage 1 end, task 1 central end) + central + motor.
- Prediction: at gap 0, RT2 rises by about task 1's central stage. Han & Marois saw about 300 ms at a 300 ms gap, even with reward [a13].
- Locus of slack: lengthen a pre-bottleneck stage of task 2 and the effect is absorbed at short gaps.
- Variants: capacity sharing (task 1 gets fraction SP; SP=100 is serial) [a27]; EPIC strategic scheduling [a26]; latent bottleneck (hidden when task 1's central stage is short) [b15].
- Agent analogy: no architectural one. The transferable rule is empirical: two decisions in one call interfere (4.5).

**4.2 Signal detection split (transfers directly).**
- For any watch or check step, log hits H and false alarms F by block. d' = z(H) - z(F); criterion c = -(z(H)+z(F))/2. Falling hits with falling false alarms is a criterion shift, not lost ability. A' and Az can disagree, so report several [K02].
- Better: fit a psychometric model with lapse and guess rates, as McCarley 2026 did [b08].
- Do not cut late responses with an RT cutoff; it inflates the decrement [b02].

**4.3 Resource and arousal accounts.**
- Depletion: bigger decrement at high demand. Mindlessness: bigger at low demand (Ariga & Lleras 2011). Resource control: pool fixed, control over it declines. Opportunity cost: staying on task is weighed against alternatives [a24, b03, b04].
- Use: they generate a test. Vary per-step demand at fixed length and read the slope. For an LLM they are hypotheses only.

**4.4 Geometric decay with self-conditioning (LLM).**
- If each step succeeds with probability r, success over n steps is r^n. Mittal's fit lets r fall: 0.58 in the first third, 0.44 in the last [d10].
- Self-conditioning: P(error at step t) grows with the number of earlier errors in context. Not cured by scale; absent in thinking models; reduced by a short window on a Markov-style task [d09].
- Implementation: log pass/fail by step. Fit logit(success) against log2(horizon). Compare three regimes: natural (one instruction per turn), compressed (carried state, windowed history), padded (all in one turn). Mittal: natural -0.44, padded -0.40 (same), compressed -0.69 (worse) [d10].
- Disagreement: Du finds length alone hurts even with whitespace [b27]. Not reconciled [K24].

**4.5 Instruction interference (LLM).**
- Joint compliance of k rules is at best the product of per-rule rates; in practice worse at high k because of omissions (ratio up to 34.88) [b24]. Decay shapes: threshold (reasoning models hold then collapse), linear, exponential [b23].
- Rule type: end-of-output and structure rules are lost most; avoidance rules stay near 100% [c23].
- Position: earlier instructions are favoured; primacy peaks at 150-200 instructions [d14]; proactive interference worse than retroactive in all 39 models [c04].
- Prospective memory: a latent rule must fire on a later trigger. Fails far more than recall of the same text [c02]. A trailing reminder fixes one rule but gains shrink to +1.7 to +5.8 when stacked [c22].

**4.6 Monitor-style detection (LLM).**
- A monitor reads a transcript and flags a rare dangerous action. Recall falls with benign context before the target. A code-inserted reminder after every tool call (under 3% extra tokens) helped obvious needles, not subtle ones; many sub-transcript calls beat one call at the end [d06]. Thinking resisted the miss; non-thinking detection fell to about 5% with 500K before and 100K after padding [d05].

**4.7 External state.**
- Serval: a counter in the model's own history never failed alone, but failed in 20 of 20 seeds on two machines once a distracting block was added; an exact state reminder written by code gave 0 of 20 failures [d08]. State lives in code and is re-injected.

## 5. What holds up

**Replicated or robust.**
- Decrement in hits and RT on prolonged fast tasks: 42-study pooled 0.71 [a02]; N=57 [b01]; N=78 at high demand [b05]. [E]
- Demand and event rate steepen it [a02, b05, a24]. [E] But memory-heavy and comparison tasks decayed equally, so "demand" is not one thing [b01].
- Central bottleneck: robust over hundreds of studies; bypass rare [b13]; reward did not break it [a13]. [E]
- Phone and driving: +0.25 s, hands-free no safer [b19, b20]. [E]

**Failed or weakened.**
- Sensitivity loss: vanished against lures (Thomson 2016); bias, lapse and guess model fit N=366 (McCarley 2026); bias shifts can fake A' drops [a04, b08]. The pooled 0.71 and Gartenberg's A' fall remain. The verdict depends on the measure. [C]
- Greenwald & Shulman no-interference did not hold [b14].
- Practice abolishing the bottleneck: 4+-4 ms residual (Schumacher) vs latent-bottleneck account, supported by a 2026 test [a14, b16, b17]. [C]
- Mind wandering as cause: dissociated (N=78), coupled (N=730), not EEG-decodable [b05, b06, b11]. [C]
- Working-memory same-modality effect and executive-control decrement not replicated (Caggiano & Parasuraman 2004 vs Martinez-Perez 2023; Zholdassova 2021) [a07]. Luna 2022a no-decay at intermediate load not always replicated [a08].
- Kahneman's single pool: no decisive test; Hommel calls capacity theories near-circular [a12].
- In the wild: mammography showed no decrement [a28].

**Moderators.** Low salience worsens; target variability reduces; auditory beats visual; constant noise helps, unpredictable noise hurts; sleep loss worsens, especially at high demand [a08]. Events 2.5 s or less apart and successive tasks raise sensitivity loss [a03].

**Interventions.**
- Worked: interruption, break, feedback (Mackworth) [a01]; large anticipated loss (18 per group) [b03]; unrelated secondary task under low load (N=117) [a10]; vibrotactile break (N=150), modafinil (N=89) [b10]; right-posterior HD-tDCS only under high demand; light exercise helps executive but not arousal vigilance [a08].
- Did not work: urging effort [a01]; small continuous reward or penalty [b03]; driving-related secondary task [a10]; practice with manual-manual pairs [b15]. Reviews call the field contradictory and small-sample [b10].

**Weak spots.** Han & Marois N=8-12, Schumacher N=7-8, Emura humans N=14. Kahneman 1973 and Mackworth 1948 were read only second-hand.

## 6. Language models

**No direct LLM vigilance test exists.** About 20 papers and 6 searches found none that frames an LLM result as a time-on-task decrement with signal-detection measures, holding difficulty fixed and crossing rare targets, step count and context length [c27, d13]. The nearest studies follow.

**Long-run decay.**
- Success is geometric in step count; 9 models, n=10,664; near-perfect to near zero within 16 steps on the agentic task [c10]. Step count, not context length, drives it; bounding context made it steeper [d02, d10].
- Self-conditioning: own errors raise later errors; not cured by scale; Qwen3 thinking shows none; windows of 1 or 25 turns reduce it on a Markov task [d09, d10].
- Serval (Qwen3-8B, 400 steps): hazard 0.0019 to 0.011; exact state reminder prevents failure [d08].
- Goal drift: all models drift toward a competing goal as context grows [c11]; ablations point to pattern-matching, not tokens alone.
- Context rot (Chroma): falls at every length increment (summary only) [c12]. Du: 13.9-85% drops with whitespace [b27].

**Rare-target monitoring.** Opus 4.6 thinking: recall 98.6% to 88% after 800K; obvious needles 99.7% to 69%; subtle attacks missed 2x-30x more [d05]. Code reminders helped obvious needles at under 3% tokens; incremental checks beat one final check [d06].

**Dual-task and stacked rules.**
- Prospective memory: compliance down 2-21% when a task is added, terminal rules up to 50 points [a18]. 5 rules: o4-mini 55.0% alone, 32.5% with 3 GSM8K [c22]. TriggerBench: over 90% to under 40% while recall stays 98-100% to 100K tokens; lapses track spare capacity [c02, c03].
- IFScale: best 68% at 500. Reasoning is no guarantee: deepseek-r1 30.9% vs non-reasoning grok-3 61.9%; latency up to 436 s [d14].
- Interference both ways: clean task-accuracy loss under a rule about 7 points, not 66 [d07].
- Emura: 3 of 7 models show the dual-task shift [d03].
- Multi-problem prompts: homogeneous batches cost about 3.2 points; index selection and mixed sources fail; instruction tuning is key [a19, d11]. Six-task prompting: small models split from -38.8% to +12.5% [a20].
- MTI Bench: bundling 2-3 sub-tasks beat one call per sub-task for 2023 models in both dependent and independent sets (GPT-4 43.2 vs 30.8). No equal-token control; modern models untested [d12].

**Memory-style interference.** Proactive beats retroactive, d=1.73 [c04]. Lost in the middle [b28]. One irrelevant sentence hurts [c14]. Task switches in chat history cost accuracy for some pairs [c09].

**Working memory and control.** n-back d' about 1 at 3-back (ChatGPT) [c15]; weak-model failure partly lost task set; strong model 85-90% to 10-back [c16]; attention entropy rises with load (snippet) [c24]. Span above humans; flanker incongruent and set shifting below [c18]. NeuroCognition across 156 models: mixed gains from helper strategies [c19].

**What changed results, and by how much.**

| Change | Effect | Source |
|---|---|---|
| Trailing reminder, one rule | worst case 66-86% to 92-100% | [c21] |
| Trailing reminder, stacked | +1.7 to +5.8 points; range +25 to -20 | [c22] |
| Code reminder after each tool call | helps obvious needles, under 3% tokens; not subtle | [d06] |
| Oracle state reminder | 0 of 20 seeds failed vs 20 of 20 | [d08] |
| Extended thinking | no self-conditioning; far smaller long-context miss | [d09, d05] |
| Short window | helps Markov task; Mittal's compressed regime decayed faster | [d09, d10] |
| Self-verification prompt | brief gain then collapse; overthinking | [d17] |
| 20-sample self-consistency | over 11 points on distractor math | [c14] |
| SpotLight attention steering | +26% prompt-level, +17% instruction-level IFEval; over +30% ManyIFEval | [c30] |
| Skill decomposition | proposed; table unclear | [c29] |
| Self-refinement | GPT-4o about 15 to 31%, Claude 3.5 about 44 to 58% (secondary, unverified) | [c08] |

## 7. What our agent should take

Schema parts: G guardrail, S state, O operator, memory = section 5.

### Add now (established)

1. **Measure per-step reliability; log pass/fail by step position.** Fit the law per problem class and keep it in the class record. G12, section 6 logs, memory. [E] K25. Evidence c10, d02, d10, c11.
2. **Carry state in code, not in the model's earlier replies.** Re-inject exact state each call. G5, S0, memory. [E] K31 (with K18 support). Evidence d08, d09, d10.
3. **Each call gets a clean context with only what the step needs.** S0, S3. [E] K23. Evidence c14, c09, b27. (S3 already isolates attempts; extend to every state.)
4. **Hold latent rules in code and re-inject them when their trigger fires.** memory, S1. [E] K20 for the failure; the fix is [S] K18. Evidence c02, c03, a18, c21.
5. **Put key constraints at the start; do not rely on the middle.** S1, memory. [E] K22. Evidence b28, c13, b24, b26, c04, d14. Restating at the end is a test.
6. **Keep the number of rules and decisions per call low.** G11, S3. [E] K15 that compliance falls with count; the cap value and the split rule are tests (U2). Evidence b23, b24, c05, c06, a18, c21.
7. **Log hits and false alarms separately** in check and detection steps; never read a stricter criterion as lost ability. Section 6 logs. [E] on the measurement lesson (K02 is contested on the cause). Evidence a03, a04, b08.
8. **Add to 4b (do not add):** urging effort or care (Mackworth, a01; matches the slow-down row); stakes in the prompt (K05, human, N=18/group); a distractor or secondary task (K06); rest-break prompts (K08, contested); self-verification of state by prompt (K32, d17); mind-wandering countermeasures (K07).
9. **Thinking on for check or monitor steps only.** G11. [E] K29 (d05, d09). Needs U11 at equal tokens before it overrides the G11 cap in code.

### Test first

- Split a multi-rule job into sub-calls vs one call (K15, K19). G11, S3. [C]. U2.
- Code-applied terminal and structural rules (K16). G2, S4. [S]. U3.
- Code-appended rule reminder every call vs one trailing reminder (K18). S0. [S]. U4.
- Format rules kept out of the reasoning call (K17). G7. [C]. U5.
- Restate key rules at the end (K22). memory. [S]. U6.
- Fresh-context reset with code summary (K8, K24). S0. [C]. U7.
- Incremental check each step vs one at the end (K30). G11, S8. [S]. U8.
- Forced check or restart interval from per-step r (K25). G12. [E] law, threshold untested. U9.
- Bundling sub-tasks for modern models (K19). G11. [C]. U10.
- Thinking on checks (K29). U11.
- Set-shift marker (K27). G1. [E] deficit, fix untested. U13.
- Real vigilance decrement at fixed difficulty (K28). U1.

## 8. Concrete tests on our bench

All arms at equal total tokens including setup (G7), at least 3 seeds, every step logged.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| U1 rare-target watch | Easy items of one fixed type, 2-5% seeded targets; 20/50/100/200 steps; padding 10K/50K/200K independent of steps | One long context; fresh context per chunk with code-carried state | Hits and false alarms by block; d', criterion, lapses | Hits fall with steps more than with length; criterion shifts; slope near Mittal's -0.44 |
| U2 split vs one call | 10-rule prompts plus a GSM8K triplet | One call; 3-4 calls of about 3 rules; one call per rule | Joint compliance; task accuracy | Split wins at 5+ rules; break-even near 3-4 for a mid model |
| U3 code-applied rules | Tasks with end checker, JSON shape, bullets | Model applies; code applies after answer | Compliance; task accuracy | Code near 100%; task accuracy up if rule load interfered (about 7 points) |
| U4 reminder schedule | 5 stacked rules, 3 tasks | None; one trailing; code-appended every call | Joint compliance | Every-call beats trailing by 5+ points |
| U5 format out of reasoning | Chained GSM8K triplets with a format rule | Rule in reasoning call; rule in second pass | Task accuracy; compliance | About 7 points of task accuracy back |
| U6 end restatement | 20-50 ranked rules | Start only; start plus end; permuted | Compliance on top rules | A few points from restatement; order effect of 5+ points near 150-200 rules |
| U7 context reset | 50-100 step state chain | Full history; fresh context with code summary every 10 steps | Final success; per-step r | Reset wins if state carried exactly; loses if lost |
| U8 incremental check | 30-step transcripts with one seeded bad step (obvious, subtle) | Check each step; check once at end | Recall; false alarms | Incremental wins on obvious, not subtle |
| U9 reliability | Top 5 problem classes | No check; code check every 4, 8, 16 steps | r; success at 100 steps | Fit r; interval where r^n falls under 0.5 |
| U10 bundling | MTI-style sets, dependent and independent | One call; one call per sub-task | Final accuracy | Little or no gain for modern models |
| U11 thinking on checks | Needle task 100K-500K | Non-thinking check; thinking check | Recall | Much smaller loss with thinking |
| U13 set shift | Mid-run rule flip | No marker; code "rule changed" marker | Post-flip compliance | Marker helps |
| U12 dual-task read | Arithmetic interleaved with comprehension | Single; noisy single; dual | Plausible-implausible gap | Dual gap larger than noisy only for some models |

## 9. What does not transfer, and why

- **Fatigue, arousal, effort pool.** The model has none; decay comes from tokens, errors in context and step count [c10, d09]. Depletion and mindlessness give no LLM mechanism.
- **Mind wandering.** No analogue; the human link is itself contested [K07].
- **Reward and stakes.** The one human win was a large anticipated loss at N=18 per group [b03]. Nothing shows stakes in a prompt help.
- **Rest breaks.** Human evidence is mixed [b10]. A reset helps an LLM only if state is carried right [d10].
- **PRP timing in milliseconds.** No analogue; only the idea that two decisions in one call interfere carries over, and MTI Bench shows the opposite gain for 2023 models [d12].
- **Practice effects.** Humans reach near-zero cost after about 2,000 trials [a14]. An in-context model does not practise, and we do not train.
- **Supertaskers, driving, phone data.** Nothing to implement [b18, b19, b20].
- **Lab vigil artefact.** If the decrement is partly an artefact of the artificial vigil [a28], an LLM watch test may overstate real agent work. Calibrate on our own tasks.
- **Unverified numbers.** Harada's ManyIFEval figures (GPT-4o 15%, Claude 3.5 44%) came from a Medium post that does not fit its own formula [c08]. Do not use.

## 10. Open questions

1. Does an LLM show a real vigilance decrement at fixed difficulty, and do steps or context length cause it? Mittal and Du disagree [K24, K28].
2. Where is the one-call vs split break-even for modern models at equal tokens?
3. Does moving format rules out of the reasoning call restore task accuracy? The 93-to-27 figure is confounded.
4. Does an every-call reminder beat a trailing one when rules stack?
5. What is our per-step reliability, and what check interval pays off?
6. Do the Emura shift and its 4-of-7 null replicate? No citing paper at query time [d15].
7. Does a context reset act as a rest break? Sinha and Mittal point opposite ways [d10].
8. Does end restatement beat start placement? IFScale has no such arm [d14].
9. Are reasoning models better under overload at equal tokens? Mixed [d14].
10. What do Kahneman's 1973 pupil data and Mackworth's raw numbers show? Not obtained.
11. Is the LLM monitor miss a sensitivity or a bias effect? Needs hits and false alarms logged apart.
12. Does the thinking cure for self-conditioning hold beyond Markov-style state tasks?

## 11. Sources

[V] opened, [M] snippet or secondary only.

- [V] See, Howe, Warm & Dember (1995), via review https://pmc.ncbi.nlm.nih.gov/articles/PMC13281068/ ; paper itself [M] https://doi.org/10.1037/0033-2909.117.2.230
- [M] Mackworth (1948), via Klein & Feltmate 2025 https://pmc.ncbi.nlm.nih.gov/articles/PMC13281068/
- [V] Klein & Feltmate (2025) review https://pmc.ncbi.nlm.nih.gov/articles/PMC13281068/
- [V] Hemmerich et al. (2025) https://pmc.ncbi.nlm.nih.gov/articles/PMC13271136/
- [V] Gartenberg et al. (2018) https://pmc.ncbi.nlm.nih.gov/articles/PMC6109784/ and https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2018.01504/full
- [V] Mishler & Chen (2023) https://pmc.ncbi.nlm.nih.gov/articles/PMC11044522/
- [V] Esterman et al. (2016) https://pmc.ncbi.nlm.nih.gov/articles/PMC4966925/
- [V] Martinez-Perez et al. (2023) https://pmc.ncbi.nlm.nih.gov/articles/PMC10086236/
- [M] 2024 JEP:HPP mind wandering https://doi.org/10.1037/xhp0001233
- [M] Thomson, Besner & Smilek (2015) https://doi.org/10.1177/1745691614556681
- [M] McCarley et al. (2026) https://doi.org/10.3758/s13414-026-03278-9
- [V] Al-Shargie et al. (2019) https://pmc.ncbi.nlm.nih.gov/articles/PMC6721323/
- [V] EEG vigilance vs mind wandering (2020) https://pmc.ncbi.nlm.nih.gov/articles/PMC7689771/
- [M] gradCPT replication (2018) https://doi.org/10.1016/j.neuroimage.2018.01.002
- [V] Hommel (2020) https://pmc.ncbi.nlm.nih.gov/articles/PMC7528664/
- [V] Han & Marois (2013) https://pmc.ncbi.nlm.nih.gov/articles/PMC4150022/
- [V] Schumacher et al. (2001) https://www.cs.drexel.edu/~dds26/courses/cs680-s11/BK/readings/Schumacher-PS01.pdf
- [V] Sigman & Dehaene (2006) https://pmc.ncbi.nlm.nih.gov/articles/PMC1481521/
- [V] Doherty et al. (2019) https://pmc.ncbi.nlm.nih.gov/articles/PMC6727883/
- [V] Lien, Ruthruff & Johnston (2006) http://www.unm.edu/~ruthruff/Lien%20Ruthruff%20Johnston%20CDPS%202006.pdf
- [M] Ruthruff et al. (2003) https://doi.org/10.1037/0096-1523.29.2.280
- [M] Latent bottleneck 2026 QJEP https://doi.org/10.1177/17470218251396870
- [M] Watson & Strayer (2010) https://doi.org/10.3758/PBR.17.4.479
- [M] Caird et al. (2008) https://doi.org/10.1016/j.aap.2008.01.009
- [M] Horrey & Wickens (2006) https://doi.org/10.1518/001872006776412135
- [V] van der Wel & van Steenbergen (2018) https://pmc.ncbi.nlm.nih.gov/articles/PMC6267528/
- [M] Salvucci & Taatgen (2008); Meyer & Kieras (1997) https://doi.org/10.1037/0033-295X.115.1.101
- [V] Mittal (2026) Did you forget what I asked? https://arxiv.org/abs/2603.23530
- [V] Mittal (2026) How fast do agents rot? https://arxiv.org/abs/2609.01660
- [V] Emura & Sugawara (2026) https://arxiv.org/abs/2604.26351
- [V] Zhang et al. (2026) TriggerBench https://arxiv.org/abs/2606.23459
- [V] Jaroslawicz et al. (2025) IFScale https://arxiv.org/abs/2507.11538
- [V] Chattaraj & Raj (2026) https://arxiv.org/abs/2603.00270
- [V] Du et al. (2025) https://arxiv.org/abs/2510.05381
- [V] Liu et al. (2023) https://arxiv.org/abs/2307.03172
- [V] Son et al. (2024) MTI Bench https://arxiv.org/abs/2402.11597
- [V] Wang, Kodner & Rambow / Son (2024-25) ZeMPE https://arxiv.org/abs/2406.10786
- [V] Multi-task prompting degradation (2025) https://www.mdpi.com/2079-9292/14/21/4349
- [V] Gupta et al. (2024) https://arxiv.org/abs/2402.18216
- [V] Arike et al. (2025) https://arxiv.org/abs/2505.02709
- [M] Hong et al. (2025) Context rot https://research.trychroma.com/context-rot
- [V] Shi et al. (2023) https://arxiv.org/abs/2302.00093
- [V] Gong et al. (2024) https://arxiv.org/abs/2305.03731
- [M] Gong & Zhang (2024) https://arxiv.org/abs/2409.10715
- [V] Hu & Lewis (2025) https://arxiv.org/abs/2412.18120
- [V] Xiong et al. (2026) https://arxiv.org/abs/2604.09670
- [V] de Langis et al. (2025) https://arxiv.org/abs/2504.02789
- [V] Haznitrama et al. (2026) https://arxiv.org/abs/2603.02540
- [V] Martin & Roger (2026) https://arxiv.org/abs/2605.12366
- [V] Serval (2026) https://arxiv.org/pdf/2610.20633
- [V] Sinha et al. (2026) https://arxiv.org/pdf/2509.09677
- [V] Answer, refuse, or guess (2025) https://arxiv.org/abs/2503.01332
- [V] SpotLight (2025) https://arxiv.org/abs/2505.12025
- [M] When Gradients Collide (2026) https://arxiv.org/abs/2605.26046
- [M] Harada et al. (2024) via https://maxpool.dev/research-papers/curse_of_instructions_report.html and https://thegrigorian.medium.com/how-far-can-you-push-before-they-break-instruction-saturation-in-llms-493421af65e5
- [M] Multi-turn drift https://arxiv.org/abs/2510.07777

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 12 established claims: 7 confirmed as written, 5 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **A07.08-K03** (reworded: the sources support less). The reviews say no single theory encompasses all data and that models are not mutually exclusive, but they do not say the theories predict the same curve; Hemmerich lists contrasting predictions (depletion predicts larger decrement under high demand, mindlessness worse on simple tasks) and Martinez-Perez/Esterman show dissociations. Corrected claim: No single theory (resource depletion, mindlessness, resource control, opportunity cost, arousal, expectancy) accounts for all vigilance findings; the accounts are not mutually exclusive and each explains some but not all of the data.
- **A07.08-K04** (reworded: the sources support less). See et al. (1995) via the Klein review show event rate effects depend on a task-type by stimulus-type interaction: decrement rises with event rate in simultaneous/symbolic and successive/sensory tasks but modestly falls in the other two; only the demand part is supported by Martinez-Perez 2023 (no-go accuracy .59 to .50 under high demand, flat under low) and Epling 2016 / Head & Helton 2014 (via Hemmerich). Corrected claim: Higher task demand steepens the vigilance decrement (Martinez-Perez 2023; Epling 2016; Head & Helton 2014), and higher event rate steepens it in some task types (simultaneous symbolic, successive sensory) but modestly reduces it in others (See et al. 1995 meta-analysis).
- **A07.08-K15** (now single-source: the sources are not independent). Four of the five listed lines (b23, b24, c05, c06) are the same IFScale paper (Jaroslawicz et al. 2025; numbers 68% at 500, three decay shapes, omission over modification all check out there); the fifth (Mittal 2026) tests a formatting constraint plus a benchmark task, not instruction count, so the claim rests on a single paper.
- **A07.08-K23** (reworded: the sources support less). Du et al. give 13.9-85% as the range of length-induced drops across all perfect-retrieval conditions; for whitespace padding alone the paper reports at least 7% (Llama GSM8K), 30% (Mistral GSM8K) and 48% (Llama VarSum) for open models, with closed models showing smaller or zero drops (e.g. GPT-4o VarSum perfect). Corrected claim: Irrelevant material hurts LLMs: one irrelevant sentence lowers math accuracy (Shi et al. 2023), task switches inside a chat history can cost accuracy (Gupta et al. 2024), and length alone costs 13.9-85% even with perfect retrieval, with whitespace-only padding costing at least 7% and up to 48% for open models (Du et al. 2025).
- **A07.08-K27** (now single-source: the sources are not independent). Every part of the claim (span tasks above human norms, flanker incongruent and WCST below, reasoning not helping on WCST) comes only from de Langis et al. 2025; the second listed source (Haznitrama et al., NeuroCognition) tests Raven, spatial WM and WCST in 156 models, does not test flanker or span, and cites prior work showing above-human WCST, so the claim rests on one paper.
- **A07.08-K13** (now single-source: only one opened source, code check).
