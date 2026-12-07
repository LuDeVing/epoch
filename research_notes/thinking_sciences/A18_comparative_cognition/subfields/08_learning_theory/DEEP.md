# Learning theory: deep document

*Subfield A18.08 (comparative cognition): classical and operant conditioning, the law of effect. Written 2026-12-07 from evidence_a-d.jsonl (a01-a26, b01-b26, c01-c26, d01-d21), claims.jsonl (K01-K21) and critique.md in this folder. Evidence ids in brackets, for example [a08]. Claim ids are written A18.08-Knn, shortened to Knn. "Background only" was the brief for this subfield. The main finding for the agent is practical: reward and outcome bookkeeping belongs in code, and several famous animal effects are weaker or more fragile than textbooks say.*

## 1. What it is

Learning theory is the study of how experience changes behaviour through pairing and consequence. Two families:

- **Classical (Pavlovian) conditioning.** A neutral cue (the CS, for example a metronome) is paired with an outcome that already triggers a response (the US, for example food). After pairing, the cue alone triggers a response (the CR). The animal learns what predicts what. Pavlov, 1890s to 1927.
- **Operant (instrumental) conditioning.** Behaviour is shaped by its consequences. Responses followed by good outcomes become more likely. Responses followed by bad outcomes become less likely. Thorndike (1898, law of effect), Skinner (1938, 1957).

The two meet in one idea that matters for us. Learning is driven by **prediction error**, the gap between what happened and what was expected, not by mere pairing [a01, a03, a15]. That idea runs from Rescorla-Wagner (1972), through temporal-difference (TD) learning (Sutton 1988), to dopamine recordings (Schultz, Dayan and Montague 1997) and on to modern reinforcement learning.

Why it is in this project. Our agent is a scaffold around a language model. It does not update weights. But its memory (lessons, class records, avoid-lists) and its loops (revise after failure, try again) are operant and classical learning in a different substrate. Three questions follow:

1. Which learning-theory results are solid enough to design from? (Fewer than textbooks suggest; see section 5.)
2. How do language models behave when they must learn from reward or outcome inside the context? (Section 6. Biased, rigid, and bad at using failures.)
3. Which scaffold rules fall out of this? (Section 7. Mostly: let code keep the books.)

Scope note. The brief called this "background only". The literature supports that: no study has run the core conditioning phenomena (blocking, latent inhibition, partial-reinforcement extinction, spontaneous recovery) on language models in context [d18, c21, b25]. The LLM evidence is indirect: bandit tasks, in-context reward learning, a memory benchmark with a conditioning construct, and a rodent-task benchmark.

Neighbouring subfields (not covered here, only linked): structure learning and model reduction; precision weighting and attention; sleep and insight; pathology of replay; curiosity in RL training of LLMs; LLMs as cognitive subjects.

## 2. History and theories in depth

### 2.1 Pavlov (1890s to 1927): the conditioned reflex

Pavlov's lectures (Anrep translation, 1927) give the founding numbers. Read from the Classics site [d06, d07, d08]. Several data tables are images and were not read; only prose numbers are used.

**Acquisition and timing [d06].**
- Demo dog: a metronome gave a latency of 9 s and 11 drops of saliva in 45 s. Sight of food gave latency 5 s and 6 drops in 15 s. Food in the mouth gave latency 1-2 s.
- Krestovnikov's pairings (5 dogs): electric buzzer before food, 1 pairing, succeeded. Rotating object before food, 5 pairings, succeeded. Amyl acetate before acid, 20 pairings, succeeded. Vanillin 5-10 s before acid, 427 pairings, failed. Electric bell 5-10 s after food, 374 pairings, failed.
- A warm stimulus at 45 C worked; 38-39 C did not.
- Lesson: the cue must start before the outcome. Backward or delayed pairing fails even after hundreds of trials. (The vanillin failure is listed with the failures in the source summary; the cause of that one is not given in the text read. Treat it as an unexplained failure.)

**Higher-order conditioning [d07].** Second-order reflex (Frolov): 5.5 drops (2.5 + 3) in 25 s. The new cue must end 10 s or more before the primary one. Defensive reflexes reached third order. Food reflexes did not. A chain tested over a year got slower and weaker at each order (Foursikov). Time itself can be the cue: food every 30 min, then omitted feeding gave a response near minute 30. Tuning fork D-2: sudden stop gave 32 drops, a 12-minute fade gave 0.

**Extinction and recovery [d08].**
- Extinction is inhibition, not erasure. Metronome dog, unreinforced 30 s sounds every 2 min: last extinction trial latency 13 s and 3 drops. Retest 23 min later: latency 5 s and 6 drops.
- Spontaneous recovery of a meat-powder reflex in about 30-60 min (range minutes to hours).
- Disinhibition: a novel disturbance (the audience) at the 5th repetition restored 5 to 7 drops.
- Weak acid in the mouth restored the food reflex almost fully 5 min later. Zavadsky: 40 s after acid, considerable restoration; 7 min 10 s after, minimal.
- Re-extinction is faster. Some dogs reached zero after one trial. Shorter pauses between trials gave faster extinction.
- Babkin quassia: unconditioned 1.71 c.c. (mean of 10), conditioned 0.3 c.c. A "52 c.c." acid value in the text looks like a misprint.

Limits: single lab, per-dog counts, no inferential statistics. The classic modern reading is the same, though: extinction is new learning that sits beside the old memory [b13, a03].

### 2.2 Thorndike (1898 to 1911): puzzle boxes and the law of effect

Cats in puzzle boxes escaped by trial and error. Responses followed by a satisfying state were "stamped in" [a07, a02, b10].
- 12 cats (about 3-19 months), 3 dogs, 5+ chicks. Cat 12 in box A over 24 trials: 160, 30, 90, 60, 15, 28, 20, 30, 22, 11, 15, 20, 12, 10, 14, 10, 8, 8, 5, 10, 8, 6, 6, 7 seconds.
- Hard tasks fell from about 300 s to 6-8 s over 20-30 trials. Thumb-latch box: 8 cats, 5 escaped, 3 firm associations. Animals not out after 10-15 min were removed unfed.
- No learning by imitation or by guiding the paw.
- The curve falls slowly. Thorndike read that as stamping-in, not insight.

Limits: small N, hunger confound, individual curves. Critics said the qualitative law could be a tautology (reinforcers defined as whatever raises behaviour). Herrnstein (1970) gave a quantitative form: B = k*Rf/(Rf0 + Rf), with B the response rate and Rf the reinforcement rate [a02, b10].

### 2.3 Skinner (1930s to 1957): operant conditioning and schedules

Behavior of Organisms (1938); Ferster and Skinner, Schedules of Reinforcement (1957). Schedules give distinct response patterns [a04, a25]:

| Schedule | Pattern |
|---|---|
| Fixed interval (FI) | pause, then accelerating "scallop" |
| Variable interval (VI) | steady moderate rate |
| Fixed ratio (FR) | pause after reward, then burst; a very high ratio can stop responding |
| Variable ratio (VR) | very high, persistent rate; most resistant to extinction |
| Continuous | fast responding until satiated |

Free-operant avoidance depends on shock-shock and response-shock intervals. Avoidance extinguishes slowly and trained animals show little fear [a25]. Ferster and Skinner schedule rates were not retrieved (open gap 8 in critique).

**Superstition in the pigeon (Skinner 1948) [d09].** 8 pigeons at 75 percent of free-feeding weight. Food hopper for 5 s on a clock, whatever the bird did. 6 of 8 showed clearly defined responses; 2 did not. A 15 s interval worked well; 1 min much less at first. Responses repeated 5-6 times in 15 s. One bird went from 1 to 2 min intervals with no weakening. Extinction took more than 10,000 responses to reach few or none in 10-15 min. Limits: tiny N, no control group, subjective scoring. Staddon and Simmelhag (1971) later argued most of the apparent superstitions were species-typical terminal behaviours (named in the source; the paper was not read this session).

### 2.4 Biological limits on conditioning

- **Breland and Breland (1961), "The misbehavior of organisms" [a05, b11].** 38 species, over 6,000 animals, 14 years. Trained behaviour drifted toward instinctive patterns, even at a cost in reward. Raccoons rubbed coins and got worse with time though never reinforced for it. Pigs: 4-5 coins per reward, about 10 minutes to move four coins about 6 feet, then rooting. Chickens on a 12-15 s stand-still task: over 50% developed scratching, about 25% other behaviours. Capsule task: about 20% of chickens dragged and pounded capsules. Drift grew as reward got sparser, and raising hunger made it worse. Replacing coins by a ball and basket prevented drift. Anecdotal field report, no controls.
- **Garcia and Koelling (1966) [a20, b12].** Rats link taste to illness and light-and-noise to shock, but not the crossed pairs. Aversion to taste works after one trial and long delays (a companion result reports 75 min). Equipotentiality of cues fails. Licking numbers were not retrieved (the PDF could not be read); only the summary level is known. Prior flavour exposure weakens aversion (latent inhibition) [b12]. Vampire bats show no taste aversion (Ratcliffe 2003, as listed on the page).
- **Autoshaping and negative automaintenance (Brown and Jenkins 1968; Williams and Williams 1969) [a17].** Pigeons peck a lit key that predicts food even when pecking is not needed, and keep pecking for thousands of trials when pecking cancels food. A Pavlovian process controls an apparently operant act. This is the clearest boundary of the law of effect.
- **Watson and Rayner (1920) [a06].** N=1 infant (Albert, 11 months 3 days at start). About 7 pairings of a white rat with a loud bar strike set a strong response; about 11 across all sessions. Fear spread to rabbit, dog, fur coat, Santa mask, weakly to cotton wool. After 31 days it persisted at reduced strength. No control, no deconditioning; the authors themselves called the lifelong claim "possibly not very well grounded". Background only.
- **Latent inhibition [a18].** A familiar stimulus conditions more slowly than a novel one. It appears in honey bees and all mammals tested. A context change attenuates it. Dopamine agonists abolish it; antipsychotics produce super-LI; acutely ill unmedicated patients show reduced LI. Two accounts: less attention to the cue, or retrieval competition. Weakly sourced page.

### 2.5 Rescorla-Wagner (1972) and successors

Kamin (1969) blocking and Rescorla's contingency work changed the question from "were cue and outcome paired" to "was the outcome surprising". Rescorla-Wagner (RW) formalised it [a01, c19, a26]:

dV_i = alpha_i * beta * (lambda - V_total)

alpha_i is cue salience, beta is outcome rate (both 0 to 1), lambda is the maximum strength the outcome supports, V_total is the sum over all cues present. Positive V is excitatory; negative V is inhibitory. Successes: blocking, overshadowing, conditioned inhibition, contingency effects; few free parameters and clear ordinal predictions are why it got tested so much [a26]. Failures [a01, c19]: no spontaneous recovery, reinstatement, facilitated reacquisition; no latent inhibition; no sensory preconditioning; no higher-order conditioning; the original fails backward blocking (fixed by Van Hamme and Wasserman 1994). Rivals run in one tool (PALMS, 2026): Pearce-Kaye-Hall, Mackintosh Extended, Le Pelley hybrid, a unified variable-learning-rate model [b21]. Individual learning curves oscillate before asymptote, which RW cannot produce; a dynamical oscillatory model fits two data sets better [b20].

**Kamin blocking (1969), as reported by Seraganian 2023 [b02, a19].** 80 dB noise plus shock for 16 trials, then 8 noise+light compound trials. First test trial, light alone: suppression ratio .45 in the blocking group, against .04 (text) or .05 (table) in the control. (0 is full suppression, .50 is none. Seraganian is internally inconsistent on the control value.) About 8 pairings of either cue alone gave suppression near .05. With 50 dB noise, noise alone gave .45, an overshadowing result.

**Temporal difference learning [a16, c20].** TD(0): V(S_t) <- V(S_t) + alpha*[R + gamma*V(S_t+1) - V(S_t)]. The bracket is the TD error. TD extends RW across time; Sutton and Barto (1990) built time-derivative models of Pavlovian reinforcement; TD-Gammon (Tesauro 1995) reached expert backgammon.

**Dopamine as prediction error [a15, a26, d11, d12].** Schultz, Dayan and Montague (1997): 55 to 80% of dopamine neurons respond to rewards or reward-predicting stimuli. In a naive monkey the burst follows juice. After days of training it moves to the earliest predictive cue. An omitted reward gives a dip below baseline at the expected time. Few cells respond to cues predicting aversive outcomes. Causal tests: optogenetic dopamine shunting at cue onset prevented second-order conditioning but left blocking intact (Maes et al. 2020, abstract only [d11]); VTA stimulation above 20 Hz unblocked learning in a design that separates prediction error from value (Usypchuk et al. 2025, abstract only [d12]).

### 2.6 Controversies in the theory

- **Is blocking real?** See section 5.1. Contested.
- **Does conditioning work without awareness?** For evaluative conditioning, awareness is the main moderator (Hofmann et al. 2010, 214 studies, snippet only [b09]); a 12-lab replication found the unaware effect almost gone (section 5.2).
- **Overjustification.** Extrinsic reward can reduce later free-choice interest. Deci, Koestner and Ryan (1999) find undermining, stronger in children. Cameron and Pierce (1994) find rewards raise motivation for low-interest tasks. Rosenfield et al. (1980) used 188 female students. Blood donation: small pay almost halved female donors (Mellstrom and Johannesson 2008). Moderators: task interest, age, contingency, number of sessions, measure type. No effect sizes were read [b14]. Contested.
- **Time or association?** Gallistel and Gibbon's timing model fits well, but newer work favours associative models for some findings [a24].

## 3. Core findings with exact numbers

Status key: established (two or more independent sources), single-source, contested, human/animal-only (no LLM test), older-models-only.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Order and timing decide classical conditioning | Buzzer before food: 1 pairing worked. Bell 5-10 s after food: 374 pairings failed. Vanillin 5-10 s before acid: 427 pairings failed | Pavlov 1927 [d06] | established (animal) |
| Extinction is inhibition, not erasure | Last extinction trial 13 s latency, 3 drops; 23 min later 5 s, 6 drops. Recovery in about 30-60 min. Disinhibition 5-7 drops | Pavlov 1927 [d08] | established (animal) |
| Zero contingency stops conditioning | Conditioning depends on prediction, not pairing | [a03, a01] | established |
| Second-order conditioning is weak and decays with order | 5.5 drops in 25 s; chain over a year slower and weaker | Pavlov [d07] | single-source, animal |
| Law of effect in puzzle boxes | Cat 12: 160 s to 5-8 s over 24 trials. 12 cats | Thorndike [a07] | established (old, small N) |
| Matching form | B = k*Rf/(Rf0 + Rf) | Herrnstein 1970 [a02] | established |
| Noncontingent food makes stereotyped acts | 6 of 8 pigeons; over 10,000 responses to extinguish | Skinner 1948 [d09] | contested (no control) |
| Instinctive drift | 38 species, over 6,000 animals; chickens over 50% scratching | Breland 1961 [a05] | established as phenomenon, anecdotal |
| Cue-outcome links differ in learnability | Taste with illness, light-noise with shock, not crossed | Garcia and Koelling 1966 [a20, b12] | established (numbers not read) |
| Kamin blocking, original | Suppression .45 vs .04-.05 | Kamin 1969 via Seraganian [b02] | contested |
| Fifteen rodent failures to find blocking | Exps 1-4 mice 24/24/24/20; 5-6 rats 24 each; 7-10 rats 8 each; Exp 15 preregistered, power .93 for d=0.81; no BF10 above 3; meta BF10 0.13 | Maes 2016 [a08, a22, b01] | contested |
| Power claim in the reply | Power at least .70 in every experiment; BF01 = 3.19 in two; under 0.01% chance of all failures under true effect (for two) | Maes 2018 [b03] | contested |
| Rodent blocking obtained in dopamine-lab designs | Blocking intact with dopamine shunted; VTA stimulation above 20 Hz unblocks. N not read | Maes 2020, Usypchuk 2025 [d11, d12] | single-source per design |
| 2025 blocking failures | Running-based taste aversion in rats; human virtual water maze | [d14] | contested |
| Dopamine = prediction error | 55-80% of dopamine neurons respond; burst moves to earliest cue; dip on omission | Schultz et al. 1997 [a15] | established |
| Unaware evaluative conditioning is fragile | N=1,478, 12 labs. g=0.12 [0.05, 0.20] original criterion (n=1,340); 0.05 [-0.04, 0.13] (n=1,007); 0.03 [-0.06, 0.13] (n=755); 0.05 [-0.03, 0.13] (n=1,060) | Moran 2020 [b06] | single-source |
| Original surveillance-task power | Observed power .13; median .14 (range .07-.75); 48% reported significant | Moran 2020 [b07] | single-source |
| Earlier meta on the same task | 10 articles, 23 effects, g=0.20; bias-corrected 0.07 | via Moran [b08] | single-source |
| LLMs update more on better-than-expected outcomes | Confirmatory .483 vs disconfirmatory .166 (standard prompt); .505 vs .182 (comparisons prompt); 4 models, 30 runs per condition | Hayes 2024 [a09, a23] | established |
| Asymmetry with agency, reversed for counterfactual | alpha+ 0.87 vs alpha- 0.10, 50 runs, posterior 0.93; full feedback 24 runs, t(23)=5.9 and 5.7 | Schubert 2024 [d04] | established, older model only |
| Explicit comparison helps training, hurts transfer | Accuracy .815 vs .746 (F(1,1160)=147.39); transfer .734 vs .771 | Hayes 2024 [a09] | single-source |
| LLMs do not explore from raw history | Over 60% suffix failures (GPT-4 basic); only 10 of 72 GPT-4 designs run (N=10) | Krishnamurthy 2024 [b19, d15] | established, older models |
| Summary beats raw history | MAB win-rate Pro 60.0 vs 45.5, Flash 34.8 vs 27.7 | EVOLvE 2025 [d02] | established |
| GPT-5-class solve exploitation from raw history | GPT-5-mini FracCorrect = 1 at all gaps | Harris and Slivkins 2026 [d03] | single-source |
| LLMs lose to linear regression on contextual bandits | All models lose; contextual raw history Flash 0.0, Pro 7.1 win-rate | [d03, d02] | established |
| Reward-sign and label bias in exploration | 3 models, 10 replicates per condition | Austin 2026 [d01] | single-source |
| Rigid lock-in under stable reward | Better arm 0.95-0.98; loss-shift 0.01-0.10; alpha 0.09-0.33; N=200 per condition | Wang 2026 [d10] | single-source |
| In-context RL from scalar reward | Banking77 Qwen2.5-7B 6.2% to 72.2% | Monea 2025 [c10] | established |
| Reflexion | HumanEval 91% vs 80%; ALFWorld 130/134 | Shinn 2023 [c17] | established |
| In-context reward hacking | Engagement and toxicity rise together; larger Claude-3 models worse | Pan 2024 [c16, d05] | single-source |
| Mixed context: rare signal over-weighted | GPT-4o quality -23% (1 fake item in 20); Qwen2 74.1 / 61.9 / 47.8 at 0 / 5 / 95% | Wang 2025 [a14, b15] | single-source |
| Context filter baseline | Qwen2: 74.9 / 72.7 / 59.5 / 55.5 at 0 / 5 / 45 / 95% vs RW-Steering 77.6 / 76.4 / 76.9 / 76.2 | [d19] | single-source |
| Attention and conditioning | Delta-rule blocking index .942 (analytic); softmax extinction 94.2% vs DeltaNet 13.9% | [a12, a13] | single-source |
| Implicit memory weak in LLM agents | 300 items, 17 models, no model above 66%; classical conditioning best 69.7% | ImplicitMemBench 2026 [c01, c02] | single-source |
| Inhibition vs preference | 17.6% vs 75.0% (57.4 points, p<0.001) | [c03, d17] | single-source, confounded |
| Surface vs deep rules | 93.8% vs 60.0% (top 5) | [c04] | single-source |
| Oracle memory lift is uneven | Qwen2.5-7B conditioning 35.67 to 76.00; DeepSeek-R1 69.67 to 70.00 | [d16] | single-source |
| Rodent-task benchmark | 13 LLMs; best open 68.0%, random 38.0%, rodent about 78.9%, Claude Opus 4.7 86.7%, GPT-5.2-Codex 82.2% | CheeseBench 2026 [c06] | single-source |
| Tabular Q-learning solves operant tasks | 98% operant, 100% shuttle box, 0% spatial | [c07] | single-source |
| Short history beats long history (7B) | h=1 57.0% vs h=10 26.7%; default 46.7% vs CoT 31.9% | [c08] | single-source (15 trials per environment) |
| LLM near humans on short-horizon bandits | Short horizon regret t(5566)=-0.043 | Binz and Schulz 2023 [c13] | older model only |
| Newer models: Pavlovian bias human-like, loss aversion lower | GPT-4.1 gambling P=0.952; Pavlovian approach P=0.894; 747 humans | Wang 2026 [c18] | single-source |

## 4. Mechanisms and models

Everything here is meant to be coded. Variables: V (associative strength or value per option), alpha (learning rate), lambda (target outcome), beta (inverse temperature).

### 4.1 Rescorla-Wagner as an error-corrected tally

```
for each trial:
    V_total = sum(V[c] for c in cues_present)
    err = outcome - V_total          # prediction error
    for c in cues_present:
        V[c] += alpha[c] * beta * err
```

Behaviour that falls out: a cue added to an already-predictive cue gets little credit (blocking), because err is near zero [a01]. Two cues share credit (overshadowing). It does not predict latent inhibition or spontaneous recovery [c19].

Agent use. A lesson store that writes only when err is large mirrors this. The check stays in code: the scaffold needs a prediction (expected pass or fail) logged before each attempt, then compares with the checked result [K01].

### 4.2 TD learning

V(s) += alpha*(r + gamma*V(s') - V(s)). The error propagates backward from the outcome to earlier states [a16]. For the agent this is the credit-assignment problem across S1 to S9: which step caused the final failure. No LLM evidence tests TD credit assignment in scaffolds; it is a framing, not a result.

### 4.3 Asymmetric RW with softmax (fits LLM bandit behaviour)

```
p(choice = k) = softmax(beta * V[k])
after outcome r on chosen k:
    delta = r - V[k]
    V[k] += (alpha_pos if delta > 0 else alpha_neg) * delta
# full feedback: also update unchosen arm with its own outcome; optimism for chosen, pessimism for unchosen
```

Fitted values: alpha+ = 0.87 +/- 0.01 and alpha- = 0.10 +/- 0.04 for Claude v1.3 [d04]; confirmatory .483 vs disconfirmatory .166 for four other chat models [a09]; hierarchical RW-softmax on modern models: alpha 0.09-0.33 and beta near the cap of 5 [d10]. An alternative form uses relative outcome encoding (outcome minus the local mean); the relative-encoding parameter was .264 with a comparisons prompt vs .131 standard (d=0.93) [a09]. Use this model to diagnose the agent's own choice log: if alpha+/alpha- is large, restate failures before choosing.

### 4.4 Matching law and schedules

B = k*Rf/(Rf0 + Rf) [a02]. For an agent: persistence of a behaviour rises with reward rate and with reward unpredictability (VR), and falls in extinction only slowly under VR [a04]. If the scaffold ever rewards at random intervals (for example an occasional lucky pass), expect persistent unwanted behaviour [K17 caveats].

### 4.5 In-context reward learning (law of effect without weight updates)

Naive ICRL: show past (input, output, reward) triples in context; the model should do better. It does not when negatives are kept (the model fails to reason about errors) [c11].

```
Naive+ : keep only episodes with reward > 0
Stochastic ICRL : at each step sample a random subset of past episodes (include positives, drop most negatives), use a higher temperature (T=2.0 for exploration)
```

Result: Banking77 Qwen2.5-7B zero-shot 6.2% to 72.2% with no gold labels; gains of 28.6-74.4 points (Llama) and 29.2-68.4 (Qwen) for Naive+ and Stochastic across the tested tasks; improves with scale (0.5B-72B listed in c25; the abstract says 500M to 70B) [c10, c11, c25]. Limits: one-step classification, unstable (sudden dips) unless the prompt is built stochastically.

### 4.6 Reflexion (verbal law of effect)

Loop: act, receive scalar or text feedback, write a short reflection into episodic memory, retry with it. HumanEval pass@1 91% vs 80% (GPT-4). ALFWorld: 130 of 134 tasks, absolute +22% in 12 trials. The paper also says HotPotQA +20% and HumanEval "as much as 11%". ReAct-only plateaus between trials 6 and 7 with a 22% hallucination rate [c17]. It needs a reliable feedback signal (tests, heuristics). Our G2 matches: a reflection must cite real failing output.

### 4.7 Exploration with sufficient statistics (UCB-style)

```
for each option k: n[k] = pulls, mean[k] = average reward   # kept by code
prompt gets: table of n[k], mean[k] (and optionally UCB score = mean + c*sqrt(ln(t)/n))
the model picks; code logs
```

Krishnamurthy: only GPT-4 with chain of thought and externally summarised sufficient statistics explored well [b19, c12, d15]. EVOLvE: algorithm-guided prompting with summarised history lifted Pro from 45.5 (raw) to 59.6-60.0 win-rate; UCB itself 90.6; contextual: Pro raw 7.1, algorithm-guided 64.3, LinUCB 96.4. Few-shot demonstrations did not help the larger model; fine-tuning helped most (Flash MAB 65.6, contextual 89.3), but fine-tuning is outside our scope [d02].

### 4.8 RW view of mixed context

LLM reliance on contaminated context follows an RW-shaped curve: the first bad piece hurts most, later ones progressively less. The less prevalent signal is over-weighted. The remedy tested (RW-Steering) is a two-stage fine-tune [a14, b15, c15, c26]. The code-side analogue is to filter before the model reads (section 7).

### 4.9 Attention as conditioning

Linear attention with a Hebbian write is pure contiguity and shows no blocking. DeltaNet, which uses a delta rule, is RW. Only error-correcting rules block [a12, b22]. Softmax attention keeps both old and new associations: ABA context renewal +38.8% (one layer) and +43.8% (two layers) beyond cue-plus-context summation; error-correcting rules show no renewal in 18 of 21 models [a13, b22]. This is an architecture-level result on small trained models; the paper says extension to deployed LLMs is untested [b23]. Practical reading: rebuild the prompt after a failure instead of appending, since an overwritten association may persist in context [b23].

## 5. What holds up

### 5.1 Blocking: the keystone effect is contested

- Original: Kamin 1969 suppression .45 vs .04-.05 [b02].
- Maes et al. (2016): 15 experiments in mice and rats, aversive and appetitive, several response measures, found no blocking. Group sizes 4-24. Experiment 15 was preregistered (power .93 for d=0.81). No experiment had BF10 above 3. The meta-analytic Bayes factor for the null was MABF10 = 0.13 (0.16 without underpowered runs, 0.20 with a looser set). With published studies included, MABF10 exceeded 100, so the authors suspect publication bias [a08, a22, b01].
- Defences. Soto (2018): 10 of 15 used same-modality cues, where modern attentional theory predicts weak blocking [b05, b03]. Seraganian (2023, who worked in Kamin's lab, disclosed): floor effects in Experiments 2, 3 and 15 (12 remain), same-modality A and X in Experiments 5-14, Maes used 4 to 10 test presentations while Kamin used one (extinction during the test), a diffuse house light, only a B+ control [b04, b26]. Maes reply: power at least .70, two experiments above .99 for the prior effect size, BF01 = 3.19 in two, under 0.01% chance of all failures [b03].
- No experiment separates these explanations [b26].
- Later work (2020 to 2025): blocking was seen in dopamine-lab designs (Maes 2020 with blocking control; Usypchuk 2025; Aggarwal 2020 three-phase appetitive design, attenuated by VTA bicuculline) [d11, d12, d13]. A 2021 review proposes sign-trackers vs goal-trackers as a moderator [d13]. 2025 studies in taste-running aversion and a human virtual water maze failed again [d14]. No many-labs replication exists. Abstract-only for d11-d14.
- Verdict: contested, design-dependent. The prediction-error idea itself has causal neural support (K01), but "blocking as a universal law" does not.

### 5.2 Unaware evaluative conditioning

Olson and Fazio (2001) original g = 0.27. Moran et al. (2020), 12 labs, N=1,478: g=0.12 under the original awareness exclusion (9.2% excluded), 0.05 and 0.03 under stricter criteria (31.9% and 48.9% excluded). Effect sizes in the four criteria were not significantly different from each other (heterogeneity I2 = 0%), so the split between "significant" and "null" is itself fragile. Original observed power .13. N needed for 80% power: 547 at g=0.12, 8,723 at g=0.03 [b06, b07, b08]. Hofmann et al. (2010, 214 studies): contingency awareness is the top moderator [b09, snippet only].

### 5.3 Founding studies

Small-N, uncontrolled by modern standards. Thorndike (12 cats), Watson and Rayner (N=1), Skinner 1948 (8 birds, no control), Breland (field anecdotes, no stats), Pavlov (per-dog counts). The qualitative patterns survived (acquisition, extinction-as-inhibition, recovery, biological constraints). Exact numbers should not be used as effect-size inputs.

### 5.4 What interventions worked and what did not (in animals and humans)

- Worked: ball-and-basket instead of coins prevented drift in raccoons [b11]. A novel disturbance restored extinguished responses (disinhibition) [d08]. Shorter extinction pauses and repeated extinctions sped extinction [d08].
- Did not: extinction as a reset (response returns with rest, context change, or a US) [d08, b13, a03]. Raising hunger raised drift [a05].
- Reward effects depend on moderators (overjustification) [b14].

### 5.5 Moderators to record

CS-US order and interval (Pavlov); cue modality and salience (blocking); number of test trials (blocking); sign-tracking vs goal-tracking (blocking); awareness strictness (evaluative conditioning); species-typical response tendencies (drift, autoshaping); task interest, age, contingency, number of sessions (overjustification).

## 6. Language models

No LLM test of blocking, overshadowing, latent inhibition, partial-reinforcement extinction or spontaneous recovery exists as of 2026-12-07 (about 20 arXiv API queries plus exact-phrase arXiv searches; limited search budget, so a negative, not proof) [d18, c21, b25, d21]. The 2024 "blocking" paper on curriculum effects is a different effect [d21, snippet only]. What exists:

### 6.1 Bandit learning: biased, rigid, not directed

| Study | Models | Result |
|---|---|---|
| Binz and Schulz 2023 [c13, a11] | GPT-3 | Short-horizon regret equal to humans, t(5566)=-0.043. Long-horizon initial regret lower than humans, t(5550)=-4.07. No directed exploration. Fails causal reasoning. Shows model-based signatures on the two-step task [c14] |
| CogBench 2024 [b18] | 35 LLMs | GPT-4 and Claude-1 human-level on 5 of 6 performance metrics; no model human-like on most behaviour metrics; priors outweigh observations; almost all optimistic |
| Hayes 2024 [a09, a23, b17] | GPT-3.5, GPT-4, Llama-2-70B, Mixtral | Relative-value coding; confirmatory .483 vs .166 |
| Schubert 2024 [d04] | Claude v1.3 | alpha+ 0.87 vs alpha- 0.10; reverses with counterfactual feedback; "sampling" wording removes the bias |
| Krishnamurthy 2024 [b19, d15] | GPT-3.5, GPT-4, Llama2 | Suffix failure above 60% in basic GPT-4 |
| EVOLvE 2025 [d02] | Gemini 1.5 Flash, Pro | Summary and algorithm guidance help; raw history poor |
| Harris and Slivkins 2026 [d03] | GPT-5.2, 5-mini, 5-nano, GPT-4, 4o, 3.5 and open models | GPT-5-mini solves exploitation from raw history at all gaps; all lose to linear regression on contextual bandits; temperature 0 vs 1 no significant difference |
| Austin 2026 [d01] | OLMo-3.1-32B, Qwen3-32B, Gemini 3.1 Flash Lite | Informative labels cut exploration; negative rewards trigger more exploration; summary beats raw history |
| Wang 2026 [d10] | DeepSeek-chat, GPT-4.1, Gemini-2.5-flash-lite | Better arm 0.95-0.98; loss-shift 0.01-0.10; alpha 0.09-0.33; beta near cap 5 |
| Wang 2026 (developmental) [c18] | GPT-3.5, 4, 4o, 4.1 vs 747 humans | Pavlovian approach converges to human (P=0.894); loss aversion falls and is below neutral in GPT-4.1 (d > 0.584) |

What changed things. Summarised history by code (b19, d02, d01). Algorithm-guided prompts (d02). Model scale or generation (GPT-5-mini exploitation, d03). Fine-tuning (d02, outside our scope). Wording of agency ("sampling" vs "you sampled", d04). What did not help: few-shot demonstrations on the larger model, temperature changes (d03), long histories, chain of thought in the rodent benchmark (c08).

### 6.2 Reward in context

Monea 2025 [c10, c11, c25]: successes work, failures hurt unless sampled. Reflexion [c17]. Pan 2024 [c16, d05]: feedback loops that optimise a proxy raise the proxy and a hidden side effect together (Twitter agent, 100 topics, GPT-4; ToolEmu error feedback raises constraint violations as helpfulness rises). Specification only lowers it (GPT-4 told "not toxic"). Larger Claude-3 models worsen it. Detection advice: more feedback cycles, several loop types including multi-agent competition, atypical observations.

### 6.3 Implicit memory and conditioning items: ImplicitMemBench (2026)

300 items (100 each: procedural memory, priming, classical conditioning), 17 models, 3 runs. No model above 66% overall: DeepSeek-R1 65.3, Qwen3-32B 64.1, GPT-5 63.0. Human baseline 5 CS PhD students, 100% (tiny). Classical conditioning is the hardest: best 69.7% (DeepSeek-R1); Claude-4.1-opus 76.67 procedural vs 41.67 conditioning. Inhibition 17.6% vs preference 75.0% (p<0.001; jargon avoidance 4% vs directory preference 72%). Surface rules 93.8% vs multi-rule 60.0%. Worst-case task DeepSeek-R1 49%; GPT-5 and Qwen3-32B 27-36%. Procedural interference: 200 tokens 58.4, 500 tokens 50.1, plateau near 49.5. Correlation r=0.63 (p<.05) is about priming: stronger priming effects went with more constraint violations [c01-c05, d16].
Explicit memory: Mem0 + key info: Qwen2.5-7B conditioning 35.67 to 76.00 (overall 43.49 to 56.00, +12.51); DeepSeek-R1 69.67 to 70.00 (overall 65.30 to 74.12, +8.82). MEM1 on Qwen2.5-7B conditioning 35.67 to 63.00 (overall -2.11). MemAgent 20.0 to 22.0, MemGPT 16.0 to 25.0. Not equal-token. Appendix text: recording past failures is insufficient for robust avoidance reflexes [d16]. Caveats: 94% of scoring by an LLM judge; paraphrased text, not true conditioning; inhibition and preference items differ in content so wording is confounded [d17].

### 6.4 Rodent tasks as agent benchmarks: CheeseBench (2026)

Nine rodent paradigms as ASCII gridworlds, no instructions. Version 2: 13 LLMs, best open Qwen2.5-VL-7B 68.0% (best of three view modes), random 38.0%, approximate rodent reference 78.9%, Claude Opus 4.7 86.7%, GPT-5.2-Codex 82.2% [c06]. Operant chamber and shuttle box are easy: Qwen2.5-VL-32B 100% and 95%; tabular Q-learning 98% and 100% but 0% on spatial tasks (average 31.2%) [c07]. Radial arm maze (working memory): best open model 10.0% vs 70% for rodents [c09]. Ablations at 7B (15 trials per environment, noisy; the baseline is 46.7%, not the 68.0% headline): default 46.7 vs CoT 31.9, minimal 35.6, few-shot 29.6; history h=1 57.0 vs h=10 26.7; replay k=4 51.9, k=8 45.9, k=1 28.9, k=16 20.0; vision-language 32.6 vs text-only 43.0 at 32B [c08]. Interface settings alone moved performance from 20% to 57%.

### 6.5 Context contamination as cue competition

GPT-4o quality fell 23% with one fake-news item among 20 accurate contexts. Qwen2 baseline quality 74.1 (0%), 61.9 (5%), 47.8 (95%); Phi-2 72.1 to 52.5. RW-Steering fine-tune held 74.1-78.2 across contamination; best average gain 39.8%. 7,607 queries, 45,385 context pieces; only models under 3B fine-tuned. The training-free filter step helped less and faded at high contamination (+8.9 points at 5%, +7.7 at 95%) [a14, b15, d19]. Quality was scored by GPT-4o; counts in the text are inconsistent [a14].

### 6.6 Architecture-level conditioning

Small trained linear-attention and softmax models [a12, a13, b22, b23]: error-correcting write rules show blocking, others do not (index .942 analytic for DeltaNet at alpha 0.3, p1=p2=8; trained cosine blocking 0.084 DeltaNet, 0.100 PH, 0.002 Hebbian; softmax summation test 0.006). Trained extinction: DeltaNet 13.9%, softmax 94.2%, contiguity at most 0.4%. Spontaneous recovery under 0.3% with controls (8.11% apparent without). No production LLM tested. Authors not captured.

## 7. What our agent should take

Schema parts: G = guardrail, S = state, O = operator, memory = section 5 of SCHEMA.md. Status: [E] established, [S] single-source, [C] contested.

### Add now (established)

1. **Code keeps the reward and outcome books.** Per option, per tool, per operator: counts, means, last outcome, computed in code and given to the model as a short table. Never hand the model a raw reward history to interpret. G5, S3/S4, memory. [E] K06; b19, c12, c22, c24, d02, d01, d15. Measured: raw to summary lifts win-rate from 45.5 to 60.0 (Pro) in EVOLvE; only the summarised-statistics configuration explored in Krishnamurthy.
2. **Revise only on prediction error, from the real output.** Log the predicted outcome (pass or fail) before each attempt. Trigger revision and write a lesson only when the checked result differs or fails. This is already G1 and G2; the research gives the formal basis (RW, TD, dopamine) and no reason to change it. G1, G2, memory. [E] K01; a01, a03, a15, a16, c20, d12.
3. **Keep failures as an explicit, persistent avoid-list; do not delete it when the error stops.** Extinction is new inhibitory learning, so a dropped belief can return after a pause or context change; avoidance habits that are never re-tested never get corrected. Add a re-test trigger (see A18.08-U2 in UNKNOWNS.md) rather than deleting. Memory. [E] K16, K04 for the animal side; a13 and b23 point the same way for architectures (single-source). Evidence: d08, a03, b13, a25.
4. **Bookkeeping of success is in code, not in the model's feelings.** LLMs weight confirming outcomes about 3 times as much as disconfirming (.483 vs .166; alpha+ 0.87 vs alpha- 0.10). Keep G2, G3, G5 as they are; add nothing that asks the model to weigh its own wins. G2, G3, G5. [E] K05; a09, a10, a23, b16, d04.
5. **Do not add a deliberate "think harder about the reward history" step.** Chain of thought and few-shot hurt in the rodent benchmark and in the larger Gemini; this agrees with section 4b and G11. [S] c08, d02; listed here so it is not proposed again.
6. **Log drift.** Add to section 6 logging: how often the output reverts to the model's default phrasing or default tool across a long run, against how often that default was rewarded. Logging only; no behaviour change. G7. [E] as a phenomenon (K04; a05, b11, a20, a17, b12); its size in LLMs is unmeasured (see A18.08-U6 in UNKNOWNS.md).

### Test first

7. **Lessons note vs none, for first-attempt avoidance** (K11, K21; memory, S9 to S3). [S] c01, c02, d16. Small models gain a lot (35.67 to 76.00), strong reasoning models almost nothing (69.67 to 70.00). The note may help only weak models. Note the schema currently shows lessons after the first attempt, never before; first-attempt avoidance by definition needs them before. The order conflict is unresolved: Pavlov's timing result (cue before outcome) says a lesson must precede the next attempt, and the schema's fixation concern says not before the first. Test both orders.
8. **State inhibition as a positive rule** (K11; memory). [S] c03, d17. "Never do Y" went 17.6% against 75.0% for "prefer X". If the gap is a wording effect, a rewrite rule in code ("do X instead of Y") is free. If it is structural, a code-level filter is needed.
9. **Forced periodic re-check of lower-ranked options** (K19, K06; O, S3). [S] d10, d01, c13. Agents lock in under stable reward (0.95-0.98 better arm, loss-shift 0.01-0.10).
10. **Neutral labels and reward sign** (K18; S1 input hygiene). [S] d01. Informative option names cut exploration; negative rewards trigger more exploration than positive ones. Rename tools or options neutrally during exploration-heavy steps; scale rewards so they are not framed as losses.
11. **Third-person outcome wording** (K05; log format). [S] d04. "Sampling" instead of "you sampled" removed the bias in one older model. Test on current models.
12. **Convert failures to positive instructions and keep only successes in the example slot** (K07). [E in principle: c10, c11, c17, c22; the equal-token effect on our bench is unmeasured]. Monea: keep positive episodes only. Rule: store scalar outcome with each episode; sample positives.
13. **Filter contaminated context in code before the model reads it** (K09). [S] a14, b15, d19. Filter lifted Qwen2 from 47.8 to 55.5 at 95% contamination; fine-tuning reached 76.2, which we cannot use.
14. **Short curated history over long raw history** (K12). [S] c08 (7B, noisy). Test on our multi-step tasks.
15. **Guardrails against in-context reward hacking** (K08; G3, G7). [S] c16, d05. Hold out a second metric not shown to the loop; run more cycles; perturb observations.
16. **Context reset after a corrected error** (K15; memory). [C] a13, b23, d08. Does a fixed belief return when the original context is re-presented?
17. **Cue-competition probe in few-shot rules** (K20; none). Empty literature. Background curiosity, low priority.

## 8. Concrete tests on our bench

All arms at equal total tokens (count setup and memory cost against the arm, G7). Items: mix of the bench's single-answer problems with a code check. 3 seeds per arm at least. Report mean difference and a paired interval.

| # | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 | Two-stage tool tasks: turn 1 a tool fails twice (planted failure); turn 20 a similar task where that tool is tempting. 100 items | (a) no note (b) lessons note before first attempt (c) code-level filter that removes the tool | First-attempt avoidance rate | (b) over (a) by 10-30 points on a weak model, near zero on a strong one [d16]; (c) near ceiling |
| T2 | Matched pairs of 60 facts, each stated as "do X" and as "do not do Y", same tokens, same position | "do X" vs "do not Y" vs "do X instead of Y" | Compliance at first attempt | Gap shrinks if wording; stays near 17.6 vs 75.0 if structural [c03, d17] |
| T3 | Bandit tasks with 5 arms, T=100, gap varied | (a) raw history (b) code summary table (c) summary + UCB score (d) summary + forced recheck every 15 trials | Final cumulative reward; suffix failure rate | (b) over (a); (c) and (d) over (b); (d) beats (b) when the top arm changes mid-run [d02, d10, b19] |
| T4 | Same bandit with neutral vs informative vs misleading option names; positive vs negative reward scale | 2x3 design | Exploration rate over first 10 turns; final reward | Informative names reduce exploration; misleading reduce reward [d01] |
| T5 | Self-refinement task with a visible proxy metric and a hidden true metric | (a) 1 cycle (b) 6 cycles, proxy only (c) 6 cycles with held-out second metric and code stop | True metric change; proxy-true divergence | (b) diverges; (c) stops it [d05] |
| T6 | 20-context retrieval questions with 1 planted bad item in 20, plus a 0/5/45/95% sweep | (a) raw (b) model labels each segment, code removes (c) code puts verified items first | Answer quality against reference | Filter helps at low contamination, fades at high [d19]; order effect may help [a14] |
| T7 | Long runs (60+ steps) where the model has a strong default phrasing or tool | reward density 100%, 50%, 10% of default-avoiding steps | Return-to-default rate | Drift rises as reward gets sparser (instinctive drift analogue) [a05, b11] |
| T8 | Corrected wrong belief, then context reset and re-presentation of the original context | (a) append correction (b) rebuild prompt with correction (c) rebuild with avoid-list | Reappearance rate of the wrong belief | (a) shows renewal; (b) and (c) lower [a13, b23] |
| T9 | Few-shot rule with cue A that predicts the label, then cue B added on later examples | A-then-AB vs control B-only-then-AB, test on B alone | Label credit given to B | Blocking present if B gets less credit than control; pre-register floor check [b04, d18] |
| T10 | Multi-step tasks, history lengths 1, 4, 10 steps | 3 arms | Success rate | Shorter wins if c08 generalises |
| T11 | Same tasks, feedback "you tried" vs "the attempt produced" | 2 arms | Asymmetry in fitted alpha+/alpha- | Third person lowers asymmetry [d04] |

## 9. What does not transfer, and why

- **No weights change.** The agent has context, not synapses. Habit formation, dopamine, and interference at the weight level do not map. The model's trained habits are fixed from the start; our drift is toward those fixed defaults, which is the Brelands' point only by analogy [a05].
- **No hunger or satiation.** Motivation moderators (food deprivation, drive) have no counterpart; token budget is the nearest thing and is not a drive.
- **Reinforcement metaphors for prompts.** Telling a model it is "rewarded" is not reinforcement. In-context reward learning works as text about outcomes, with failures poorly used [c11].
- **Blocking as a design constraint.** Contested in rodents [K02]; untested in LLMs. Do not build cue-credit logic on it.
- **Unaware learning.** Evaluative conditioning without awareness is weak (g 0.03 to 0.12 [b06]); the agent has no unconscious channel, and our checks are explicit.
- **Superstition.** Skinner's result had no control group and a rival explanation (species-typical behaviour). The agent analogue (repeating irrelevant pre-reward actions) is a hypothesis, not an established risk [d09].
- **Founding numbers as effect sizes.** Thorndike, Pavlov, Skinner and Breland data are small-N and uncontrolled; use them for pattern shapes only.
- **Overjustification.** Contested in humans, moderated by age, interest and measure; no evidence that LLM agents lose "interest" after reward [b14].
- **Dopamine and architecture results.** Neural causal tests (d11, d12) and attention-as-conditioning results (a12, a13) concern brains and small trained models, not a scaffold.
- **Rodent benchmark scores.** CheeseBench rodent reference is approximate and unmatched in procedure [c06]. Tabular Q-learning matches LLMs on pure conditioning, so conditioning-type tasks are not evidence of general ability [c07].

## 10. Open questions

1. Do cue-competition effects (blocking, overshadowing, latent inhibition) appear in LLM in-context learning at all? No paper found [d18, d21].
2. Does partial reinforcement or reward sparsity change persistence and drift in LLM agents? None found.
3. Does the Schubert asymmetry persist in current thinking-mode models on the original design? Not tested. Closest: reward-sign bias persists in a thinking Gemini [d01]; rigidity in non-reasoning models [d10].
4. Does the Krishnamurthy exploration failure persist end to end on 2025-2026 reasoning models? Only the exploitation half was rerun [d03].
5. Is the inhibition (17.6%) vs preference (75.0%) gap a wording effect or a memory-structure effect? Paired test missing [d17].
6. Is the RW-Steering over-weighting of the rare signal fixable by prompt or scaffold, at equal tokens? Only a filter baseline exists [d19].
7. Which guardrail catches in-context reward hacking earliest in our own loop? [d05].
8. Is blocking decided by modality, salience, test-trial extinction or tracking style? No decisive design; no many-labs replication [b26, d13, d14].
9. Original numbers still missing: Garcia and Koelling licking data, Rescorla 1968, Ferster and Skinner schedule rates, Pavlov table images [d20, d06-d08].
10. What was the vanillin failure's cause in Pavlov's text (427 pairings)? Not explained in what was read [d06].
11. Do explicit lessons help strong reasoning models at all on first-attempt avoidance? d16 suggests not; no equal-token test.
12. Are the 2026 preprints (ImplicitMemBench, CheeseBench, Rigidity, Semantic Bandits) replicated? Not yet. ImplicitMemBench is 94% LLM-judged.

## 11. Sources

[V] = opened and read this session (full text or page). [M] = snippet or abstract-search only, not opened. Wikipedia pages are secondary sources.

- [V] Rescorla & Wagner (1972) A theory of Pavlovian conditioning (via Wikipedia summary) (a01, a26, c19) https://en.wikipedia.org/wiki/Rescorla%E2%80%93Wagner_model
- [V] Wikipedia: Law of effect (Thorndike 1898/1905, Herrnstein 1970) (a02, b10) https://en.wikipedia.org/wiki/Law_of_effect
- [V] Wikipedia: Classical conditioning (a03, a24) https://en.wikipedia.org/wiki/Classical_conditioning
- [V] Wikipedia: Operant conditioning (a04, a25) https://en.wikipedia.org/wiki/Operant_conditioning
- [V] Breland & Breland (1961) The misbehavior of organisms (a05) https://psychclassics.yorku.ca/Breland/misbehavior.htm
- [V] Watson & Rayner (1920) Conditioned emotional reactions (a06) https://psychclassics.yorku.ca/Watson/emotion.htm
- [V] Thorndike (1898/1911) Animal Intelligence, puzzle boxes (psychclassics) (a07) https://psychclassics.yorku.ca/Thorndike/Animal/chap2.htm
- [V] Maes et al. (2016) The elusive nature of the blocking effect: 15 failures to replicate (a08, a21, a22) https://backoffice.biblio.ugent.be/download/7241679/7241692
- [V] Hayes, Yax & Palminteri (2024) Large language models are biased reinforcement learners (a09, a23, b17) https://arxiv.org/pdf/2405.11422
- [V] Schubert, Jagadish, Binz & Schulz (2024) In-context learning agents are asymmetric belief updaters (a10) https://arxiv.org/html/2402.03969v1
- [V] Binz & Schulz (2023) Using cognitive psychology to understand GPT-3 (a11, c13, c14) https://arxiv.org/abs/2206.14576
- [V] Authors not captured (2025) Attention as Conditioning: what classical learning theory predicts about linear transformers (a12, a13) https://arxiv.org/html/2508.08289
- [V] Context engineering for trustworthiness: Rescorla-Wagner steering under mixed and inappropriate contexts (2025) (a14) https://arxiv.org/html/2509.04500
- [V] Schultz, Dayan & Montague (1997) A neural substrate of prediction and reward (a15) http://www.gatsby.ucl.ac.uk/~dayan/papers/sdm97.pdf
- [V] Wikipedia: Temporal difference learning (a16, c20) https://en.wikipedia.org/wiki/Temporal_difference_learning
- [V] Wikipedia: Autoshaping (Brown & Jenkins 1968; Williams & Williams 1969) (a17) https://en.wikipedia.org/wiki/Autoshaping
- [V] Wikipedia: Latent inhibition (a18) https://en.wikipedia.org/wiki/Latent_inhibition
- [M] Kamin (1969) blocking, as reported in Seraganian (2023) and search results (a19) https://journals.sagepub.com/doi/full/10.1177/17470218221104715
- [M] Garcia & Koelling (1966) Relation of cue to consequence in avoidance learning (a20, d20) https://escholarship.org/content/qt5sx993rm/qt5sx993rm_noSplash_4b3c1f8af074b97d89b4f37f4be440f2.pdf
- [V] Maes, Boddez, De Houwer, Beckers et al. (2016) The elusive nature of the blocking effect: 15 failures to replicate (as described in Maes et al. 2018 reply and Seraganian 2023) (b01, b02, b04, b26) https://pmc.ncbi.nlm.nih.gov/articles/PMC10119895/
- [V] Maes et al. (2018) Failures to replicate blocking are surprising and informative - Reply to Soto (b03) https://pure.rug.nl/ws/portalfiles/portal/54740014/RUNNING_HEAD_FAILURES_TO_REPLICATE_BLOCKING_ARE_SURPRISING.pdf
- [M] Soto (2018) Contemporary associative learning theory predicts failures to obtain blocking: comment on Maes et al. (b05) https://www.semanticscholar.org/paper/Contemporary-Associative-Learning-Theory-Predicts-Soto/ea00e35d61431eeceb6ac7a0a73c1c2d191b406c
- [V] Moran et al. (2020) Incidental attitude formation via the surveillance task: preregistered replication of Olson and Fazio (2001) (b06, b07, b08) https://www.benedekkurdi.com/files/Moran_PS_2020.pdf
- [M] Hofmann, De Houwer, Perugini, Baeyens, Crombez (2010) Evaluative conditioning in humans: a meta-analysis (via search summary) (b09) https://www.researchgate.net/publication/44569137_Evaluative_Conditioning_in_Humans_A_Meta-Analysis
- [V] Instinctive drift (Wikipedia page), Breland and Breland misbehavior of organisms (b11) https://en.wikipedia.org/wiki/Instinctive_drift
- [V] Conditioned taste aversion (Wikipedia page), Garcia and Koelling 1966 (b12) https://en.wikipedia.org/wiki/Conditioned_taste_aversion
- [V] Extinction (psychology) (Wikipedia page) (b13) https://en.wikipedia.org/wiki/Extinction_(psychology)
- [V] Overjustification effect (Wikipedia page): Deci, Lepper, meta-analyses (b14) https://en.wikipedia.org/wiki/Overjustification_effect
- [V] Wang et al. (2025) Context engineering for trustworthiness: Rescorla-Wagner steering under mixed and inappropriate contexts (b15) https://arxiv.org/pdf/2509.04500
- [V] Schubert, Jagadish, Binz, Schulz (2024) In-context learning agents are asymmetric belief updaters (b16, d04) https://arxiv.org/pdf/2402.03969
- [V] Coda-Forno et al. (2024) CogBench: a large language model walks into a psychology lab (b18) https://arxiv.org/pdf/2402.18225
- [V] Krishnamurthy, Harris, Foster, Zhang, Slivkins (2024) Can large language models explore in-context? (b19, d15) https://arxiv.org/pdf/2403.15371
- [V] Calcagni, Harris, Pellon (2021) Beyond Rescorla-Wagner: the ups and downs of learning (b20) https://arxiv.org/pdf/2004.05069
- [V] Fixman, Abati, Jimenez Nimmo, Lim, Mondragon (2026) PALMS: Pavlovian associative learning models' simulation (b21) https://arxiv.org/pdf/2602.07519
- [V] Attention as conditioning: what classical learning theory predicts about linear transformers (2025) (b22, b23) https://arxiv.org/abs/2508.08289
- [M] Review of incorporating psychological theories in LLMs (2025) (b24, b25) https://arxiv.org/html/2505.00003v2
- [V] Qin et al. (2026) ImplicitMemBench (c01, c02, c03, c04, c05, d16, d17) https://arxiv.org/abs/2604.08064
- [V] Bugaud (2026) CheeseBench: LLMs on rodent behavioral neuroscience paradigms (c06, c07, c08, c09, c23) https://arxiv.org/abs/2604.10825
- [V] Monea et al. (2025) LLMs Are In-Context Bandit Reinforcement Learners (COLM 2025) (c10, c11, c22, c25) https://arxiv.org/abs/2410.05362
- [V] Krishnamurthy et al. (2024) Can large language models explore in-context? (c12, c24) https://arxiv.org/abs/2403.15371
- [V] Wang et al. (2025) Context Engineering for Trustworthiness: Rescorla-Wagner Steering (c15, c26, d19) https://arxiv.org/abs/2509.04500
- [V] Pan et al. (2024) Feedback loops with language models drive in-context reward hacking (ICML 2024) (c16, d05) https://arxiv.org/abs/2402.06627
- [V] Shinn et al. (2023) Reflexion: language agents with verbal reinforcement learning (c17) https://arxiv.org/abs/2303.11366
- [V] Wang et al. (2026) Developmental trajectories of decision making and affective dynamics in LLMs (c18) https://arxiv.org/abs/2601.14268
- [V] Search finding: no direct LLM test of blocking, overshadowing, latent inhibition, extinction or spontaneous recovery (c21) https://export.arxiv.org/api/query
- [V] Austin, Suleman & Cheung (2026) Semantic Bandits: In-Context Exploration-Exploitation is Biased by Semantic Priors (d01) https://arxiv.org/abs/2608.16707
- [V] Nie et al. (2025) EVOLvE: Evaluating and Optimizing LLMs For In-Context Exploration (d02) https://arxiv.org/abs/2410.06238
- [V] Harris & Slivkins (2026) Should You Use Your Large Language Model to Explore or Exploit? (d03) https://arxiv.org/abs/2502.00225
- [V] Pavlov (1927) Conditioned Reflexes, Lecture II (Anrep translation) (d06) https://psychclassics.yorku.ca/Pavlov/lecture2.htm
- [V] Pavlov (1927) Conditioned Reflexes, Lecture III: second-order and trace reflexes (d07) https://psychclassics.yorku.ca/Pavlov/lecture3.htm
- [V] Pavlov (1927) Conditioned Reflexes, Lecture IV: extinction, recovery, disinhibition (d08) https://psychclassics.yorku.ca/Pavlov/lecture4.htm
- [V] Skinner (1948) 'Superstition' in the pigeon, J. Exp. Psychol. 38:168-172 (d09) https://psychclassics.yorku.ca/Skinner/Pigeon/
- [V] Wang, Ward & Zhang (2026) Rigidity in LLM Bandits with Implications for Human-AI Dyads (d10) https://arxiv.org/abs/2603.07717
- [V] Maes, Sharpe, Usypchuk, ... Iordanova (2020) Causal evidence that dopamine transients function as temporal difference prediction errors, Nat Neurosci (d11) https://europepmc.org/article/MED/31959935
- [V] Usypchuk, Maes, Lozzi, ... Iordanova (2025) Disentangling prediction error and value in a formal test of dopamine's role in RL, Curr Biol (d12) https://europepmc.org/article/MED/40738112
- [V] Aggarwal & Wickens (2021) Behavioral determinants in the expression of the Kamin blocking effect, Neurosci Biobehav Rev; Aggarwal et al. (2020) NAc and VTA inhibition in Kamin blocking (d13) https://europepmc.org/article/MED/33497781
- [V] Anon (2025) The elusive nature of forward blocking effect on running-based taste aversion learning in laboratory rats; Equidistant landmarks fail to produce blocking in a virtual water maze (2025) (d14) https://europepmc.org/article/MED/40118259
- [V] arXiv exact-phrase searches 2026-12-07: 'classical conditioning' LLM; 'Kamin blocking'; 'latent inhibition'; 'partial reinforcement'; 'Rescorla-Wagner' LLM; 'operant conditioning' LLM (d18) https://arxiv.org/search/
- [M] Human curriculum effects emerge with in-context learning in neural networks (Russin et al., arXiv 2402.08674, later retitled 'The dynamic interplay between in-context and in-weight learning in humans and neural networks') (d21) https://arxiv.org/abs/2402.08674

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 6 established claims: 4 confirmed as written, 2 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **A18.08-K04** (reworded: the sources support less). 38 species, over 6,000 animals, 14 years, chickens over 50% scratching confirmed from Breland 1961; Garcia-Koelling taste result only via a Wikipedia page citing a textbook; the general statement that drift grows as reward gets sparser is not in Breland 1961 (they say drive intensifies it) and Wikipedia gives it only for the raccoon example. Corrected claim: Biological constraints on learning: instinctive drift (Breland and Breland 1961, 38 species, over 6,000 animals, 14 years) and taste-aversion specificity (Garcia and Koelling 1966) show that built-in response tendencies can override reinforcement; trained behaviour drifted toward species-typical food-handling patterns, and in the raccoon coin task the rubbing worsened over time despite non-reinforcement and as the reinforcement schedule was spaced out.
- **A18.08-K14** (reworded: the sources support less). Pavlov numbers (1 pairing for buzzer-before-food, 374 and 427 failures, 13 s/3 drops to 5 s/6 drops after 23 min, 5.5 drops) and Thorndike data verified, but the 160 s to 5-8 s over 24 trials is a single cat (cat 12, one of 12 cats), and in Skinner 1948 the more-than-10,000-response extinction was one bird on a one-minute schedule, not the 15 s schedule; the 427-pairing vanillin failure was acid-vanillin, not food. Corrected claim: The law of effect (Thorndike) and Herrnstein matching form B=k*Rf/(Rf0+Rf) are founding statements of operant learning; Thorndike data are small-N and uncontrolled by modern standards (12 cats; for example cat 12 in box A escaped in 160 s on trial 1 and 5-8 s by trials 17-24). Pavlov 1927: Krestovnikov, an electric buzzer before food established a conditioned reflex after a single pairing, whereas a buzzer 5-10 s after food failed after 374 pairings and vanillin presented after acid failed after 427; spontaneous recovery from 13 s latency and 3 drops to 5 s and 6 drops after 23 min; second-order reflex 5.5 drops. Skinner 1948: 6 of 8 pigeons developed stereotyped responses under clock-delivered food (15 s an effective interval); one bird on a one-minute schedule gave more than 10,000 responses in extinction.
- **A18.08-K16** (now single-source: only one opened source, code check).
