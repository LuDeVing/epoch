# Insight in animals: deep document

*Subfield A18.07. Status: background only for the agent. Source files in this folder: evidence_a-d.jsonl (a01-d19), claims.jsonl (K01-K26), critique.md. Evidence ids below refer to those files. Corrections found by the checker are already applied (Hanus 232 s is a median; N=723,200 belongs to the entropy regression).*

## 1. What it is

Animal insight is the claim that an animal can solve a new problem by grasping how the parts of the situation relate, not by blind trial and error. The test cases are: reaching food with a stick or a stack of boxes (Kohler), pulling a string to get food, dropping stones in water to raise a floating reward (Aesop's fable), and building or combining tools.

Working definition used in the literature: Thorpe (1956), "the sudden production of a new adaptive response not arrived at by trial behaviour" (a14). Emery (2013) reads it as spontaneous, novel, functional, and built from earlier similar experience. Four paradigms dominate: string pulling, using objects to reach a reward (box stacking), Aesop water displacement, and tool construction (a14).

The central dispute has two sides.
- Insight side (Kohler 1925): the animal surveys the whole field, then runs one smooth, complete path to the goal (a02, a03).
- Associative side (Thorndike 1898, Epstein 1984, Hennefield 2018): the same behaviour comes from trial-and-error learning plus a repertoire of earlier skills (a11-a13, a15, d01-d03, b04-b06).

Current state (Shupe 2024, a14-a16, b13-b14, b24): "insight" cannot be defined in one consistent way. The associative account explains most paradigms. The proposed way out is to study means-end reasoning with testable criteria instead of using the word "insight". This is claim K15, status [C] contested.

Why it matters for our agent: only as background. The LLM side of the literature (section 6) is where the usable results are. The animal work gives (a) a vocabulary for separating understanding from learned habit, (b) a warning that smooth, sudden-looking success proves little, and (c) several concrete experimental designs (feedback removal, structure-versus-surface variants, decoy objects) that we can copy for our bench.

Links to other subfields in this run (not covered here): Insight in humans, incubation and sleep (A12), Hippocampal sweeps and vicarious trial and error (planning-like behaviour in rats), Core knowledge, Prototype theory. Earlier documents in this series cover human insight (A12_psychology_of_insight) and problem solving; they are not repeated here.

## 2. History and theories in depth

### 2.1 Thorndike's puzzle boxes (1898)

Method (a11): hungry kittens, dogs and chicks were put in boxes where a pull, claw or bite on a latch opens a door to food outside. Escape time was recorded each trial and plotted. Axis scale: 1 mm per trial, 1 mm of height per 10 s. No animal had met the devices before.

Example curve, cat 12 in box A, 24 trials, seconds: 160, 30, 90, 60, 15, 28, 20, 30, 22, 11, 15, 20, 12, 10, 14, 10, 8, 8, 5, 10, 8, 6, 6, 7 (a11).

Argument (a12): if an animal had worked out the solution, it should do it at once next time, giving a sudden vertical drop in the time curve. Scores of curves showed only gradual slopes. So no reasoning. Thorndike made one concession: for very simple, obvious acts a single trial can fix the response with no inference, so a sudden drop alone proves nothing. Cats 1 and 6 failed to get out even after succeeding several times.

Mechanism (a13): the animal bursts out in many instinctive acts. The one impulse that happens to bring pleasure is "stamped in" and tied to the look of the box. Futile impulses are stamped out. This is the law of effect. Anecdotes of animal cleverness are explained by selection of reports: if 3 cats of 8 press a thumb piece by chance in a small box, 3 cats of 1000 will do so in a large room, so stories lose value.

Limits: small groups, mixed boxes, and the mechanism was hidden from the animal. Primates were not tested here (a13).

### 2.2 Kohler's Tenerife work (1913-1917, book 1925)

Setting (a01): seven chimpanzees at the Prussian Academy station on Tenerife (the station ran 1912 to 1920). Named animals include Sultan, Grande, Chica, Koko, Nueva, Tschego. A few hens, a dog and human children were run for comparison. Every test puts a goal in view, blocks the direct path and leaves a roundabout way or a usable tool open. The whole field can be surveyed.

Criterion (a02, a03): a real solution is one smooth, unbroken run to the goal after a survey of the whole layout. A chance solution is separate pieces that start, stop and restart. The moment of solution is marked by a jerk: the dog stops and turns 180 degrees; the child's face lights up. Hens in the detour test show zigzag confusion, then one unbroken run once a zigzag reaches a favourable place. Chimpanzees show their survey by looking around before acting.

Key episodes with numbers:
- Nueva and the stick (a04): tested 3 days after arrival (11 March 1914). About 7 minutes of grasping, whimpering and lying down, then she looked at a stick and raked in the fruit. Repeat after 1 hour: stick used sooner and with more skill. Third repeat: used at once, and on all later tests. She had used the same stick 10 minutes earlier to scrape banana skins, so prior play was a live source.
- Koko (a05): two days after arrival (10 July 1914). A thin stick was placed secretly; he gnawed it for a minute. After an hour a banana was put out of reach. Several useless attempts with hand and foot, then a clumsy rake with the stick from the wrong side and with a stalk that was too short. Kohler uses this to show that seeing the path can coexist with poor motor skill.
- Sultan and the double stick (a06): joining two bamboo tubes. He first only pushed one stick toward the other, and gave up after more than an hour. About 5 minutes later, in play, he fitted one into the other, ran to the fruit and pulled it in. He then rejoined slipping tubes, pulled in all the fruit, and rebuilt the stick when Kohler took it apart. Kohler admits the key joining happened in play, first seen by a keeper.
- Sultan and box stacking (a07): he carried one box under the fruit but not the second, then stalled in clear perplexity, looking up at the goal. Then suddenly he put the second on the first. In about 100 cases of box building Kohler records one clear stupidity (building at the old spot). Next day the observer had to build the stack twice before a sudden placement. Stacks were never stable; Kohler says chimpanzees have practically no sense of statics.
- Error classes (a08): a "good error" still makes sense for the problem (Chica pressed a short stick flat against a long one and fished with both, 26 Jan 1914). "Blind stupid impulses" appear only when animals are confused or exhausted.

On accident (a10): Kohler accepts that some solutions start from a lucky act. The point, he says, is what follows: the animal then proceeds as if it had found the solution genuinely (he compares it to Oersted finding the current-magnet link). This blurs the line between insight and trial and error.

Reply to Thorndike (a09): Thorndike's tests were built from animal stories, were too hard, and hid essential parts of the mechanism from the animal. Thorndike himself reported that some animals worked out a problem by sight and could not explain the difference between the two kinds of test. This is Kohler's argument, not a measured test.

Weaknesses (critique.md): single observer, tiny N, no statistics, no inter-rater check on "smooth". "A hundred cases" and "one clear stupidity" are Kohler's own tallies.

### 2.3 Gestalt, Maier, and the learning-curve view

Historic background (a17, secondary, claims not checked against the originals):
- Yerkes (1916) described insight as a sudden drop in the learning curve; Buhler (1907) had the "aha" idea earlier.
- Maier (1929) used rats in 16 elevated-maze arrays and showed that segments of earlier learning combine into a new route. He read Kohler's results as reasoning, defined as combination of earlier experience.
- Grether and Maslow: 10 male and 1 female subjects (a17).

Formal models before 2019 (a19, a25): Hull (1934) habit-family hierarchy (new motor responses arise from earlier experience with similar effects); Deutsch (1953-56) machine model of maze problems predicting sudden curve changes; Spence discrimination theory (excitatory strength for rewarded, conditioned inhibition for unrewarded stimulus; their combination gives transposition). Later: Helie and Sun (2010), Friston et al. (2017, Bayesian), Schilling (2005, graph theory), Stephen et al. (2009, dynamical systems), MacLellan (2011, heuristic change on the nine-dot problem). Ohlsson (2011) lists traits of insight: search, impasse, restructuring, verification. Metcalfe and Wiebe (1987): sudden and surprising.

### 2.4 The experience objection: Birch, Jackson, Schiller

Prior experience matters (a18, d07). Per reviews: Jackson (1942) found age matters. Birch (1945) found that chimpanzees with little earlier stick experience mostly failed a raking problem; after about 3 days of stick play every subject solved within about 20 s. Two individuals had raked in the first condition. Group size 6 (2 spontaneous users) comes from a search snippet only. Schiller (1952) needed sessions of free handling before sudden solutions. The message: Kohler's apes had played with sticks, so the solution was not made from scratch. Birch's paper itself and Jackson's were never opened (claim K23, [S]).

### 2.5 Epstein's pigeons and the behaviourist reply (1984-)

Epstein, Kirshnit, Lanza and Rubin (1984; Nature 308:61; a22, d03): pigeons were shaped to peck a facsimile banana, to push a box to a green spot, and to jump on a nailed-down box under the banana. In the test a banana hangs out of reach with a loose box. Pigeons with all component skills solved within minutes "in a remarkably chimpanzee-like fashion". Per Cook and Fowler, 3 pigeons solved in under 2 minutes. Epstein's later summary (a21): interconnection of three trained repertoires solved box-and-banana in just under 1 minute; four repertoires solved a more complex problem in under 4 minutes. He calls his simulations "plausibility proofs" and says they do not prove that chimpanzees or children share the same history. Only the abstract of the 1984 paper was read; control groups are unverified.

Cook and Fowler (2014; d01, d02): replication with 2 pigeons, plus a decoy test. See table in section 3.

Rodrigues, Kirkman, Garcia-Mijares and Blaisdell (2026; a26, d04-d06): touchscreen version (virtual "Pacman", portals). See section 3.

### 2.6 Aesop's fable birds (2009-2016)

Bird and Emery's rook study (2009) opened the line; it found spontaneous solution in rooks. New Caledonian crow work followed:
- Taylor et al. (2011; a27): 5 wild-caught crows. Not spontaneous: shaping was needed. Large stone chosen on 88% of the first 20 drops in the fable task, but 46% when the large-stone link was arbitrary (chi-square 6.13, first-trial binomial p=0.019).
- Jelbert et al. (2014; a28, b07, b19): 6 crows, 6 tasks, 20 trials each.
- Logan et al. (2014; a29, b08, b20): 8 crows (2 adults, 6 juveniles), modified methods. First claimed U-tube pass by a non-human animal.
- Neilands et al. (2016; a30, b09, b22): signature test of information-processing error.
- Hennefield et al. (2018; b04-b06, b18): meta-analysis. See section 5.

### 2.7 Tool and string tasks in crows (2010-2019)

- String pulling: Taylor et al. (2010; b01-b03) and Taylor, Knaebe and Gray (2012, "An end to insight?"; a31).
- Gruber et al. (2019; b10, b21): multi-stage metatool problems, the strongest evidence for planning-like behaviour.
- Boeckle et al. (2020; d15) foresight follow-up; de Mahy et al. (2021; d16) critique.

### 2.8 The ape water-tool replication

Mendes et al. (2007) reported orangutans spitting water into a tube to float a peanut. Hanus et al. (2011; a32) tested chimpanzees, gorillas, orangutans and children. See section 3.

### 2.9 Modern definitional work

Shupe (2024; a14-a16, b13-b14, b24): definitions split between Thorpe (sudden new response not found by trial and error), Kohler (functional relations of the whole situation), and later "mental trial and error". Human insight (nine dots, sudden aha, change of representation) and animal insight (Thorpe criteria) may not be the same capacity. Three necessary conditions for a comparative programme: identify insight in humans, identify it in animals, show both are one capacity by non-arbitrary criteria. Thorpe's criteria are called both too permissive and too narrow. The author is a philosopher; the paper has no new data.

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Thorndike: cats escape boxes with gradual curves, not sudden drops | Cat 12, box A: 160 s first trial, about 20 s mid, 7 s on trial 24; scale 10 s per mm | Thorndike 1898 (a11, a12) | Established as a historical result; interpretation contested |
| Kohler: Nueva uses stick after failed grasping | About 7 min of failed attempts on trial 1; faster at 1 h; immediate on third repeat; had used the stick 10 min earlier | Kohler 1925 (a04) | Single observer, N=1 per episode |
| Kohler: Sultan joins two sticks | Over 1 h of failure, then a join in play within about 5 min of stopping | Kohler 1925 (a06) | Single-source; accident admitted |
| Kohler: box building rarely goes wrong | About 100 building cases, 1 clear stupidity; stacks always unstable | Kohler 1925 (a07) | Kohler's own tally |
| Birch: stick familiarity drives raking | Few raked before; after about 3 days of play all solved within about 20 s; 2 raked in condition 1; group of 6 (snippet) | Birch 1945 via reviews (d07) | Single-source (original not opened) |
| Pigeons combine trained skills into box-and-banana solution | Epstein 1984: 3 pigeons, under 2 min (per Cook and Fowler); later summary: 3 repertoires under 1 min, 4 repertoires under 4 min | Epstein 1984 (a22, d03), Epstein and Koerner 1986 (a21) | Replicated at N=2; original unverified |
| Cook and Fowler replication, one box | 2 pigeons. 1A solved first test at 166 s (box moved 136 cm; 86% of pushes toward target). 2B failed first test (20-min cutoff), got 6 modified sessions, then solved at 128 s. Red box about 10 days later: 470 s and 586 s | Cook and Fowler 2014 (d01) | Replicated; N=2; 1 of 2 failed first test |
| Cook and Fowler, two boxes (decoy) | Warm-up time 1A: 31.5 +/- 4.9 s (functional) vs 31.3 +/- 18.5 s (non-functional); 3L: 32.5 +/- 12.5 vs 46.2 +/- 21.8 s. 1A did not solve either test (53/73% and 48/69% of moves toward target). 3L solved at 214 s and 262 s, learned to discriminate boxes | Cook and Fowler 2014 (d02) | Established: no means-end processing, N=2 |
| Touchscreen pigeons | 8 started, 3 reached tests (about 92.3 sessions, 20+ session types). First-trial solved: Puzzles I-III 3/3 each; latency 34.41, 49.56, 52.59 s; Puzzle IV (portals useless): 2 of 3 avoided portals; one bird looped about 4.5 min. Test session 75 trials or 100 min cap; birds finished 57, 71, 19 trials | Rodrigues et al. 2026 (d04, d05) | Single-source, N=3; authors see no evidence of mental simulation |
| Luciano 1991 (2 pigeons) did not show the effect | Only mentioned in Rodrigues context | d04-d06 | Single-source |
| Crows: Aesop water vs sand | 76.3% of drops (6 crows, 20 trials each) | Jelbert 2014 (a28) | Pass, but explained by learning (see meta-analysis) |
| Crows: sinking vs floating | 88.0% | Jelbert 2014 (a28) | Same |
| Crows: solid vs hollow | 89.0% | Jelbert 2014 (a28) | Same |
| Crows: high vs low water | 86.8% | Jelbert 2014 (a28) | Same |
| Crows: narrow vs wide tube | 56%, p=0.27 | Jelbert 2014 (a28) | Fail |
| Crows: U-tube | 48.9%, p=0.79 | Jelbert 2014 (a28) | Fail (Logan 2014 reports a pass with modified method; a29) |
| Crows (modified methods) | 8 crows. Water vs sand: 3 passed, 2 failed, 3 did not complete. Sink vs float: 6 of 6 passed (85% choices) | Logan et al. 2014 (a29) | Pass depends on apparatus (distance, colour cue) |
| Crows: large stone is a learned cue | 88% large stone in fable task vs 46% when link arbitrary; chi-square 6.13; 5 crows | Taylor et al. 2011 (a27) | Established (replicated in structure by Neilands) |
| Crows: stone-drop signature test | 12 crows, only 2 innovated dropping; pre-test heavy block 128 of 240 (p=0.167); spontaneous dropper D4R heavy 12 vs light 22 (p=0.062); after training heavy 125 of 140 (p<0.001) | Neilands et al. 2016 (a30, b09) | Established: no mechanism signature |
| Aesop meta-analysis: water vs sand | Initial odds 0.53 (CI 0.27-1.07, p=.08, 22 birds); slope 1.04 per insertion (CI 1.02-1.06, p<.001) | Hennefield et al. 2018 (b04) | Established (re-analysis); one lab group |
| Aesop meta-analysis: sink vs float | Initial odds 1.23 (CI 0.17-9.18); slope 1.05 (CI 1.03-1.07, p<.001); 18 birds | Hennefield 2018 (b04) | Established |
| Aesop meta-analysis: solid vs hollow | Initial odds 57.02 (CI 10.18-319.33, p<.001); slope 1.01 (p=.67); 11 birds | Hennefield 2018 (b05) | Established; very wide CI |
| Aesop meta-analysis: learning source | Learned from successful insertions, not unsuccessful; no transfer across tasks; 5 articles, over 32 experiments | Hennefield 2018 (b06, b18) | Established |
| Magpies in Aesop tasks | 7 birds, 6 tested; passed 3 of 6 tasks only after within-task learning (water vs sand: trial 1 P=0.61 vs trial 20 P=0.04; similar for heavy/light and solid/hollow) | Azure-winged magpies 2021 (d17) | Replication in another species |
| Ghirlanda and Lind 2017 | Same conclusion as Hennefield; 25 citations; abstract and numbers not opened | d18 | Reported by title only |
| Crow string pulling, restricted view | 12 crows in 3 groups of 4. Experienced: solved in 1-6 trials (mean 3.0); pull-step ratio fell 96.5% to 55.7%; about 10 times more errors after first pull-step. Naive: 1 of 4 solved (trial 5; R2=0.903, p=0.013 on 5 points); 3 never; one pulled 188 times without a step. Experienced vs naive pull-step ratio: U=16, p=0.0286 | Taylor et al. 2010 (b01, b02) | Established; small groups; Wilcoxon p=0.0625 minimum for n=4 |
| Mirror restores feedback | Mirror group n=4: 2 solved (trials 3 and 5), each 6 of 10 trials; ratio vs experienced U=10, p=0.6857. All 12 crows chose meat string in 90.8% of 240 trials | Taylor et al. 2010 (b03) | Established, N=4 |
| Crows do not attend to which string is connected | 8 of 11 first-trial correct (p=0.11); one crow 13 of 20 (p=0.13); pooled 16 of 25 (p=0.037 when all pooled; authors say could be a fluke). Humans: 49 of 50 and 42 of 50 | Taylor, Knaebe and Gray 2012 (a31) | Single-source; low power |
| Jays and mirror | 4 jays learned direct view; 0 used mirror | Baciadonna et al. 2022 (b15) | Single-source |
| Magpies and strings | Pass by proximity rule; fail crossed layouts | Azure-winged magpies 2019 (b16) | Single-source |
| Metatool foresight | 14 crows; 11 got stick problem first; 4 reached criterion 16/20. No-inspection trials: Aretha 12/14 (p=0.013), Freddie 14/18 (p=0.031) | Gruber et al. 2019 (b10) | Single-source (no independent-lab replication) |
| Future-tool follow-up | 9 crows entered, 4 tested (3 in follow-up). Chance 20%. Test: Neptune 9/10, Triton 7/10, Uranus 7/10, Saturn 3/10 | Boeckle et al. 2020 (d15) | Same network; N=4; contested by de Mahy 2021 (d16) |
| Water-tool replication in apes | First experiment: 0 of 19 chimpanzees and 0 of 5 gorillas solved. Second: 5 of 24 chimpanzees solved (4 in trial 1, 1 in trial 2), 0 of 10 orangutans. Water added in 73.5% of trials; peanut obtained in 65.5%; median first spit 232 s; wet vs dry Fisher p=1.0 | Hanus et al. 2011 (a32) | Failed replication, partly recovered |
| Birds and apes cannot report an "aha" | n/a | Shupe 2024 (a14) | Established conceptual limit |
| Simulated pigeon (deep RL) | 3 cohorts of 20 agents. Shaped to 90% in 50 steps then test; vs 150,000 extra training steps; vs no shaping. Shaped agents transferred far better than naive; over-trained agents had worse mean and larger variance | Colin and Belpaeme 2019 (a23, a24) | Single-source (one model) |
| Children vs RL on Animal-AI | 52 children (6-10 y) mean accuracy 0.605 vs 30 AIs 0.341; ironbar 0.490, Trrrrr 0.488; agent effect F(1,80)=92.4; no AI passed levels 3, 6, 8, 9, 10 on average | Voudouris et al. 2022 (c06, c07) | Established; children had twice the time |
| LLMs on Animal-AI | Claude 3.5 Sonnet, GPT-4o, Gemini 1.5 Pro; 40 tasks, 10 levels, 12 trials per level; never above top 10 competition entrants; children beat all on every level | Voudouris et al. 2024 (c04, d08) | Established for 2024 models; no per-task data |
| Animal-AI testbed ranks | Of 64: ironbar 1st, Trrrrr 2nd, Dreamer-v3 25th, heuristic 27th, random 60th, PPO 61st; children 47 times chance, ironbar 19, Dreamer 6 | Voudouris et al. 2025 (d09, c28) | Single-source; no LLMs |

## 4. Mechanisms and models

Each mechanism below is written so an engineer could build it.

### 4.1 Habit-family recombination (Hull, Epstein, Maier)

State: a library of separately learned skills, each a policy with a trigger (a stimulus or goal pattern) and an effect.
Rule: when a goal is present and no skill fires, let the strongest partial matches compete. A skill's output state becomes the input of another. A chain forms. Chains are tried in order of strength; reward strengthens the whole chain.
Why it looks like insight: if each skill is already strong and the chain is short, the first test trial can look smooth. Epstein (a21): 3 repertoires solved in under 1 minute.
What is needed: (1) skills trained separately, (2) the dead-end responses extinguished (Epstein extinguished pushing when no dot was present), (3) a goal stimulus that evokes skills in turn.
Falsified by: the decoy test (Cook and Fowler, d02). Pigeons pushed a non-functional box as much as the real box: they had no model of what a box does, only a push response.

Implementation sketch for an agent:
```
library = {skill_name: (precondition, action, expected_effect)}
solve(goal):
  chains = enumerate chains of length<=3 whose last effect matches goal
  rank by product of past success rates
  try best chain in the environment
  update success rates from the real outcome
```
Our agent already has this shape in memory (lessons) and in operator O3 (decompose).

### 4.2 Learning from success only (Hennefield meta-analysis)

Model (b04-b06): choice is a logistic function of (initial object bias + per-trial slope x number of successful insertions). Only rewarded actions raise the slope; unsuccessful ones do not. No transfer between tasks. Estimates: water vs sand initial odds 0.53, slope 1.04 per insertion; sink vs float 1.23, 1.05; solid vs hollow 57.02, 1.01.
Reading: a 4-5% increase in odds per success, accumulated over 20 trials, produces about a 2x change in odds. That is enough to look like "understanding" in a 20-trial test.
Test: split the first trials from late trials. If first-trial success is at chance but late success is high, learning, not understanding, is the explanation.
Implementation: score an agent on the first presentation versus the nth presentation of a task family. A flat first-trial score with a rising slope means the agent learned in context.

### 4.3 Perceptual-motor feedback loop (string pulling)

Model (b01-b03, a31): the bird alternates a pull and a step; the visible meat gets closer after each pull, which reinforces the next pull. No plan is needed. Remove the feedback and performance drops (experienced crows keep a ratio drop from 96.5% to 55.7% and make about 10 times more errors). Restore the feedback with a mirror and performance recovers in 2 of 4 naive birds.
Implementation: a closed loop "act, read the result, act" with a distance-to-goal signal beats a plan-first approach whenever the signal is available. When it is not (hidden state), the loop breaks.

### 4.4 Deep RL pigeon (Colin and Belpaeme)

Setup (a23): actor-critic with two convolutional networks, discount 0.9, learning rates 0.003 (critic) and 0.0003 (actor), entropy regularisation, 16 parallel agents. Reward 10 on success. Three shaping tasks. 3 cohorts of 20 agents; measure: success within 50 steps in test.
Result (a24): shaped agents transferred; naive did not. Over-trained agents often showed an impasse then a rapid rise, with the critic value and policy confidence rising before behaviour improved. This is a measurable pre-jump signal in a model, an analogue of a "feeling of warmth". But over-training raised variance and lowered mean transfer. The authors conclude out-of-the-box RL is not enough; they suggest model-based planning, temporal abstraction, off-policy reuse of past experience.
Caveat: simplified gridworld; not tested on LLMs.

### 4.5 Feature of a "forced second pass" gated by entropy (LLM side)

Not an animal model but the only direct trigger test (d10, d11). Rule: run pass 1; compute sequence entropy; if in the top 20%, force a second pass with a reconsideration cue. Gains in section 6.

### 4.6 Candidate harvest and adoption (LLM side)

Mizumoto (c11) and AhaPro (c14, c15): the right candidate often appears in the trace and is not chosen. Mechanism needed: extract all candidates from a trace, test each by an external check, adopt by check not by the model's last word. This matches our S4 "harvest" step. Evidence for the effect of wiping context: section 6.

### 4.7 Attractor competition for fixation

Naeini (c20, c21) and Yiu (c19) show a strong superficial-association attractor (red herrings; coffee lid). Remove the cue and the model solves (471 walls). Implementation: strip or mask surface features and re-ask; compare answers (G3-style test on something the answer was not fitted to).

## 5. What holds up

### 5.1 Replications that held

- Pigeons combine trained skills: Cook and Fowler 2014 reproduced the Epstein effect with 2 pigeons (one needed retraining). Rodrigues 2026 reproduced a touchscreen version (3 of 8 birds). Established, but N is tiny and the claim is narrow (recombination of strong skills), K04.
- Aesop learning explanation: Hennefield 2018, magpies 2021 (d17), and Ghirlanda and Lind 2017 (d18, title-level) all point to within-task learning. Established, K09.
- Crow string pulling is perceptual-motor loop based: Taylor 2010 and 2012 (b01-b03, a31), plus jays (b15) and magpies (b16, b26). Established, K11-K12.
- Crow stone-dropping preference is learned: Taylor 2011 and Neilands 2016 (a27, a30). Established, K10.
- LLM side: fixation (Naeini 2023, Haq 2025), verification failure (Mizumoto 2025, AhaPro 2026), decorative reasoning (Zhao 2026, Wu 2025). Established, K17, K19, K25.

### 5.2 Failed replications and failures

- Orangutan floating-peanut result (Mendes 2007) did not replicate at first: 0 of 19 chimpanzees and 0 of 5 gorillas; 5 of 24 chimpanzees later (a32). Species and population dependent. Functional fixedness suspected.
- Luciano 1991 failed to show the pigeon effect (d04-d06, secondary).
- Cook and Fowler decoy test: no means-end processing (d02).
- Aesop tasks: crows failed narrow-vs-wide (56%, p=0.27) and U-tube (48.9%, p=0.79) in the first study (a28). A later modified-method study reports a U-tube pass (a29), which is evidence that pass/fail depends on apparatus.
- Crows' heavy-block choice not above chance before training (128 of 240, p=0.167; a30).
- Eurasian jays did not use a mirror (0 of 4; b15).
- Boeckle 2020 foresight: 3 of 4 tested crows above chance, 3 of 10 for Saturn; a published commentary says the design cannot separate foresight from first-order representation plus goal persistence (d15, d16).
- Gruber 2019 has no independent replication in a scan of 67 citing records (d19), by title only.

### 5.3 Moderators

- Prior experience: Birch (3 days of stick play; d07), Schiller (free handling; a18), Epstein (training history; a22), Colin and Belpaeme (shaping; a24). The same smooth behaviour is produced with or without insight.
- Visible feedback: mirror restores crow string pulling (b03) but jays do not use mirrors (b15).
- Apparatus layout: distance between tubes, colour cue changed Aesop pass/fail (a29).
- Population and training: orangutan, chimpanzee, gorilla differences; sanctuary and dispenser differences (a32).
- Over-training: raised variance and lowered mean transfer in simulation (a24).

### 5.4 What interventions worked and did not (in animals)

- Worked: separate shaping of components plus extinction of competing responses (pigeons, Epstein, Cook and Fowler); free stick play (Birch, Schiller); mirror feedback (2 of 4 naive crows).
- Did not: decoy test showed no understanding; long over-training; wet vs dry water-tool had no effect (p=1.0).

### 5.5 Competing explanations (summary)

| Observation | Insight reading | Associative reading | Which survives |
|---|---|---|---|
| Smooth, sudden solution | Survey, then restructure | Strong prior skills chained | Both fit; criterion cannot separate (K01) |
| Crows pass water tasks | Understanding of volume | Object bias plus rewarded-drop slope | Associative (K09) |
| Crows pull strings in sight | Plan | Feedback loop | Associative (K11) |
| Crows solve multi-stage tool tasks out of sight | Foresight | First-order representation | Open (K14) |

## 6. Language models

### 6.1 What the animal setups give us for LLMs

Because "insight" cannot be measured from outcome alone, the LLM studies use three things: (a) human insight problems and riddles, (b) animal-lab tasks translated to simulators, (c) mid-trace "aha" events in reasoning models.

### 6.2 Animal-cognition testbeds

- CheeseBench (Bugaud 2026; c01-c03): 9 rodent paradigms as ASCII gridworlds with scalar reward and no instructions; 13 LLMs. Opus 4.7 86.7%, GPT-5.2-Codex 82.2%, Opus 4.6 82.2%, Sonnet 4.6 81.1%, GPT-5.2 75.6%, Haiku 4.5 70.0%, GPT-4.1 55.6%; best open model Qwen2.5-VL-7B 68.0%; random 38.0%; approximate rodent baseline 78.9%. These are trial-and-error learning tasks, not insight; the paper itself notes its ablation baseline does not exactly match 68.0%.
 - Ablation on the 7B model: default prompt 46.7% vs chain of thought 31.9%, minimal 35.6%, few-shot 29.6%. The same model moved between 20% and 57% by interface parameters alone. Radial arm maze (working memory): open models near 0% vs rodents 70%; frontier models close the gap. Actions per call k=4 best; shorter history better (c03).
- Animal-AI (Voudouris 2022, 2024, 2025; c04-c07, c28, d08, d09): deep RL 0.341 vs children 0.605 (see table). Top RL agents kept hitting a transparent barrier instead of detouring, as animals without inhibition do; tool and string tasks were hard for both children and AIs; top agents matched the average child on string-pull/hook tasks and did worse on block pushing. LLMs (2024 models) passed some Level 1-2 tasks, sporadic Levels 5, 6 and 8, never exceeded the top 10 competition agents. One expert example trajectory did not reliably help (Claude slightly worse on Level 1, better on Level 2; Gemini worse on L2 and L3; GPT-4o better on L2 and L3). Per-task (string, hook, detour) numbers for LLMs are not reported. No 2025-2026 rerun was found.
- Colin and Belpaeme and Bhat and Mohan (c26): a robot with episodic-semantic memory reconstructs the crow-and-pitcher task; predictions converge to Archimedes' principle across exploration orders; prediction error falls fast. Workshop paper, one robot.

### 6.3 Human insight problems

- Speed 2023 (c08, c09): 5 insight problems; GPT-3.5 1.5 to 3.5 correct over 4 sessions; GPT-4 4.5 of 5 in one session; humans 44% to 61% per problem. Two analytic problems: neither model solved either. Item-level agreement with humans r=-0.63 on 4 items (GPT-3.5), RAT r=0.39 (GPT-3.5 9-45%, GPT-4 50% and 59%, humans 9-85% per triplet; 10 of 22 triplets had wrong explanations in one session). The author gives little weight to r=-0.63.
- Mizumoto 2025 (c10, c11): 201 Japanese riddles needing representation change; 38 LLMs; zero-shot. Humans 52.9% (n=126). Non-reasoning models 7.6%; reasoning models 17.6%. GPT-5 inside the human CI. Odds ratio 2.29; pooled means 9.42% and 19.25%. Language effect: Grok-4 Japanese 29.5% vs English 48.8% (p=0.0071). Verification failures (correct candidate in the log, wrong answer given): 5.23% (Gemini 2.5) to 39.34% (Grok-4) of wrong answers (d14). No scaffold arm was tested.
- CresOWLve (Ismayilzada 2026; c23): 2,061 puzzles, 5 levels. Non-thinking models under 30% (GPT-4.1 best). GPT-5.4 nearly doubles from no thinking to medium effort. Drop from factual to creative questions 6.08% (Gemini-3.1-Pro high) to 17.21% (Mistral-Large-3). Strongest models lose over 20% from very simple to very hard. LLM-judge scoring; some contamination evidence.
- AhaPro (Guo 2026; c14-c16): 400 rebus puzzles, 11 models. Final accuracy 14.2% to 57.2%. Two models at 19.5% differ in substantive yield (67.2% vs 26.0%). Two others with similar better-state discovery (69.0%, 68.1%) have adoption rates of 39.8% and lower. Human check: the new A/E/V criteria F1 80.3% vs 65.3% for simple reflection cues (110 traces, 62 confirmed events).
 - Interventions: wiping prior reasoning cut wrong-candidate retention by 31.7 pp (Qwen 3.7 Plus) and 38.6 pp (Qwen 3.8 Max), Holm p<.001; reset also raised errors on correct controls. Sampling 3 branches doubled correct discovery in Q3.7 but only 10 of 16 correct answers were selected. Observation facts +14, +10, +16 pp (two Qwen models and Opus); mechanism cue +5, +1, -2 pp. 100 puzzles per model per condition; 60 and 44 incorrect checkpoints.

### 6.4 Mid-trace "Aha" moments

- d'Aliberti and Ribeiro 2026 (c12, c13, d10, d11): over 1M traces; Qwen2.5-1.5B GRPO checkpoints, plus Llama 3.1, GPT-4o, DeepSeek-R1. Spontaneous mid-trace shifts are in 7.6% of samples (6.31% pooled over models); accuracy with shift 2.57% vs 16.44% without. Formal "Aha" events (stable failure then stable success) are extremely rare. Entropy does not predict shifts: pooled OR 0.77, 95% CI [0.58, 1.02], p=0.070, N=723,200; by domain Xwords OR 2.05, Rush Hour 1.19, Math 0.58. Top-20% entropy stratum: Math shift effect -7.40 pp.
 - Forced reconsideration (append cue, regenerate): Math 0.322 to 0.406 (+8.41 pp, N=320,000; 50,574 wrong-to-right vs 23,500 right-to-wrong); crosswords +0.45 pp (N=83,200); Rush Hour +0.01 pp. Gated by pass-1 entropy: Math all 32.70 to 40.43 (+7.74, N=464,000); Math high-entropy 19.70 to 35.09 (+15.38, N=92,800); Math low-entropy +5.82; overall (N=894,960) all +4.07, high-entropy +8.09 vs low +3.07. Not token-matched; no comparison against a second independent sample. Detector uses wording cues, so it may miss shifts.
- Wu 2025 (d12): in RL-tuned vision-language models (Qwen2-VL-2B and others), aha responses are 8.3% of outputs and do not raise accuracy; majority vote gives steady gains of 4.5% over greedy on GeoQA; best-of-N with self-verification gives limited gains and for two VLAA models falls by up to 16.7%. Example row: CoT 49.5 vs majority vote 65.5.
- Zhao 2026 (d13): 11 models, 1.5B to 1.1T parameters. True Thinking Score (TTS) of decorative steps <=0.005; over 30% of steps in Kimi-K2.6 on MATH; nearly 30% in Nemotron3-Super-120B. On AIME for R1-Distill-Qwen-7B mean TTS about 0.03; only 6.4% of steps exceed 0.3 and 2.3% exceed 0.7. Pruning the 50% lowest-TTS steps largely keeps accuracy.
- Marjanovic 2025 (c24) and Yang 2025 (c25): qualitative description of rumination and "rebloom" cycles; no headline number.

### 6.5 Fixation and tool innovation

- Naeini 2023 (c20, c21): Only Connect walls, red herrings. Humans 285 of 494 walls and 1405 of 1976 groups (fan-site records, not a controlled study). GPT-4 0-shot 6 walls, 239 groups; 3-shot 5 walls, 272 groups; 10-shot 3 walls, 249 groups. GPT-3.5 best 2 walls, 149 groups. Red herrings removed (OCW-WordNet): 471 walls and 98.2 AMI (different dataset, not directly comparable). Diluted set (OCW-Randomized): GPT-4 about 55 to 68 walls vs 3 to 7 on original.
- Haq 2025 (c22): math-equivalence set, 6 problems per condition. GPT-4o few-shot exact match: shortcut-only 0.33, shortcut then complex 0.66, complex-only 0.66, complex then shortcut 0.83. With CoT: 0.66, 0.66, 0.83, 0.83; steps rose from 1 to 3. No statistics.
- Yiu, Kosoy and Gopnik 2023 (c19): children n=42 (3-7 y), adults n=30. Imitation: children 88.4%, adults 84.9%. Innovation: children 85.2%, adults 95.7%. LLMs (gpt-3.5-turbo, text-davinci-003, Claude, FLAN-T5, Bloomz) near human on imitation but picked the coffee lid over the plant pot. Models are old (2023); exact LLM scores are in figures.
- MacGyver (Tian 2024; c17, c18): 1,600+ everyday problems. GPT-4 efficient solution 18.9%, infeasible 37.5% of answers; majority-vote correct humans 79.3% vs GPT-4 73.3%; over 82% of solvable problems need unconventional tool use. Self-reflect cut infeasible by 9.7 pp (GPT-4); divergent-convergent prompt raised efficient solutions by 6.5 pp (self-reflect +2.2 pp) and cut infeasible by 4.3 pp. Self-reflect did not help Claude 2 or Llama 2 13B; divergent-convergent helped all three. 180 solvable problems; zero-shot.

### 6.6 What changed performance, by how much (summary)

| Change | Effect | Source |
|---|---|---|
| Reasoning vs non-reasoning model on riddles | 7.6% to 17.6% | Mizumoto (c10) |
| Wipe prior reasoning before re-solve | -31.7 and -38.6 pp wrong-candidate retention | AhaPro (c15) |
| Add observation facts | +10 to +16 pp | AhaPro (c16) |
| Add mechanism hint | -2 to +5 pp | AhaPro (c16) |
| Sample 3 branches | doubled discovery; selection still weak | AhaPro (c15) |
| Forced second pass, math | +8.41 pp (all); +15.38 pp (high entropy) | d'Aliberti (c13, d11) |
| Forced second pass, crosswords / Rush Hour | +0.45 / +0.01 pp | d'Aliberti (c13) |
| Chain of thought in a gridworld 7B agent | 46.7% to 31.9% | CheeseBench (c02) |
| Interface settings alone | 20% to 57% | CheeseBench (c02) |
| More few-shot on red-herring puzzles | no gain (6 to 5 to 3 walls) | Naeini (c20) |
| Remove red herrings | 6 to 471 walls (different dataset) | Naeini (c21) |
| Self-reflection on GPT-4 tool tasks | -9.7 pp infeasible | MacGyver (c18) |
| One expert trajectory in context | no reliable gain | Voudouris (c05) |
| Majority vote vs self-verification (VLMs) | +4.5% vs up to -16.7% | Wu (d12) |

### 6.7 What is not known for LLMs

No study tests Kohler-style whole-layout detour or tool tasks on 2025-2026 frontier or reasoning models at equal token budgets with and without a scaffold (K26). No LLM study uses Thorndike-style hidden-mechanism puzzle boxes with learning-curve shape. No 2025-2026 rerun of Yiu's tool innovation task was found. All LLM results mix model generations and none match tokens across arms.

## 7. What our agent should take

Subfield status is "background only". Most items are therefore small. Status tags: [E] established, [S] single-source, [C] contested. Evidence ids refer to evidence files; claim ids in brackets.

### Add now (established)

1. **Judge a solution by checking it, not by how smooth the trace looks.** Schema part: G10 (reasoning text is not evidence), G3. Status [E]. Evidence: a02, a03, b01-b03, c14, d12, d13 (K01, K11, K25). Reason: Kohler's smooth-and-sudden criterion cannot tell understanding from learned habit; pigeons and crows reproduce the form; in LLMs over 30% of steps are decorative and aha text carries no accuracy gain. This is already in the schema (G10). Keep it; add these as additional sources.
2. **Verification and adoption fail more than generation: the right candidate is often in the trace and dropped.** Schema part: S4 harvest, S7 select (code selects, G5). Status [E]. Evidence: c11, c14, c15, d14 (K17). Rates: 5.23% to 39.34% of wrong riddle answers; two models with 69.0% and 68.1% discovery differ in adoption. The schema's harvest step already addresses this. Add it as a second source and as the target metric for a bench item (see section 8).
3. **Do not trust a model's own "wait" or "aha" text as a trigger.** Schema part: G1 (doubt only on a signal) and S6. Status [E]. Evidence: c12, d10, d12, d13 (K18, K24, K25). Spontaneous shifts: 2.57% vs 16.44% accuracy; entropy does not predict helpful shifts (OR 0.77). Only a forced second pass at high entropy helped in math.
4. **Record scaffold sensitivity: interface and prompt settings can swing a small agent by 20 to 57%.** Schema part: G7 (the schema must pay for itself) and G11 (think briefly). Status [E] for the size of variance; chain-of-thought hurting is shown only for a 7B gridworld agent. Evidence: c01-c03 (K21).
5. **Fixation: surface cues can block structure; removing them helps.** Schema part: S1 (input hygiene), O6, O8. Status [E]. Evidence: c20-c22, c19 (K19, K20). The schema's input hygiene already moves suggestive material into a marked block; this is more evidence for it.
6. **Distinguish first-try success from within-task learning.** Schema part: S9 look-back, class record (memory). Status [E]. Evidence: b04-b06, d17 (K09). When reporting a gain on a task family, report first-item score and slope separately; an in-context learning curve is not understanding.

### Test first

1. **Entropy-gated second pass.** Schema part: S6 trigger (G1). Status [S]. Evidence: d10, d11 (K24). Do not add until it wins at equal tokens against a second independent sample (G4, G7).
2. **Clear-context restart for adoption failures.** Schema part: O (restart). Status [S]. Evidence: c15 (K17). Wiping prior reasoning cut wrong-candidate retention by 31.7 to 38.6 pp but raised errors on correct controls, and only two Qwen models were tested.
3. **Free-play or exploration phase before a tool task.** Schema part: memory, S1. Status [S]. Evidence: d07, a18 (K23). Birch: 3 days of play then all solved in about 20 s. Contradicts the schema's rule that lessons are shown after the first attempt, so it needs a test.
4. **Reusable sub-skill library for recombination.** Schema part: memory + O3. Status [E] in pigeons (K04) but narrow, N=2 to 3. Test as "separately solved sub-steps help novel combination tasks".
5. **Function-first reframe for unusual-use items.** Schema part: O6/O8. Status [E] that LLMs fail (K20), but the fix is [S]: only self-reflect and divergent-convergent prompts were tested on GPT-4 in 2023.
6. **Foresight (plan-first) on multi-stage tasks with hidden middle steps.** Schema part: S1-S3. Status [S]/[C] (K14).
7. **Visible versus hidden structure: does showing the whole task raise first-try solve?** Schema part: S2. Status [S] (K03).
8. **Structure-versus-surface variants as a diagnostic for understanding.** Schema part: G3. Status [E] in animals (K09, K10); not yet used on LLMs in our bench.

## 8. Concrete tests on our bench

All arms get equal total tokens. Items are small, checkable, and held out. Report per-item flips in both directions.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 Entropy-gated reconsideration | Math word problems plus riddles with a check; also a no-check set | A: single pass. B: forced second pass on all. C: forced second pass only for top-20% entropy (or top-20% disagreement of 3 short samples). D: a second independent sample, majority vote | Accuracy; wrong-to-right and right-to-wrong flips; tokens | C beats D by at least 2 pp on math; no effect on crosswords-like tasks |
| T2 Candidate ledger | Riddles and rebus puzzles where the answer must be inferred | A: plain. B: plain plus code harvest of every candidate named in the trace, then check or vote. C: B plus clear-context restart | Fraction of found-but-dropped answers; accuracy | B halves the dropped-answer rate; C cuts retention but harms correct controls (watch both) |
| T3 Clear-context restart | Same set; items where the first answer was wrong | A: continue in context. B: restart with only the task and the candidate list | Wrong-candidate retention; accuracy on already-correct controls | Retention falls 20+ pp; controls lose less than 5 pp |
| T4 Visible versus hidden structure | Tool or route puzzles in text (a gridworld with full layout vs the same with hidden mechanism) | A: plain. B: scaffold with S2 survey (list layout, goal, blockers) | First-try solve rate | Survey helps visible more than hidden |
| T5 Surface-cue removal | Red-herring grouping puzzles and unusual-use items (coffee lid versus pot) | A: plain. B: strip surface cues then ask. C: "state what property of the object matters, then choose" | Accuracy; share choosing the superficially associated object | B and C each recover 10+ pp |
| T6 First-try versus slope | Any task family with 20 sequential items | Report first-item vs late-item accuracy for plain and scaffold arms | Slope and first-item score | Scaffold gains show as first-item gains if real; slope gains mean in-context learning |
| T7 Free-play phase | Raking-type (tool to reach) text puzzles | A: no play. B: 2-3 exploration turns with tool primitives before the task | Solve time (steps) and rate | B shortens steps; may anchor |
| T8 Recombination library | Combo tasks needing three separately solved sub-steps | A: no library. B: library of the sub-steps solved earlier in the same session | Success on novel combinations | B gives a jump; test it also with a distracting sub-step (decoy) |
| T9 Decoy test | Same tasks with a non-functional decoy object (Cook and Fowler design) | A: plain. B: scaffold | Share using the decoy | A tracks association; B should avoid the decoy; if both use it equally, no means-end understanding |
| T10 Animal-AI subset | The 40-task Animal-AI set in text or image form | A: plain agent. B: scaffolded agent | Pass rate per level; per-category (string, hook, detour) | Gap to children persists on Levels 3, 6, 8, 9, 10 |

Token matching rule: for gated or second-pass arms, count the extra pass; compare to a sampling arm with the same total tokens.

## 9. What does not transfer, and why

- **Hidden-mechanism learning curves (Thorndike).** An LLM does not learn from reward across trials within a deployment unless context carries it. A curve over trials in context mixes memory and reasoning. Use first-item and slope separately (T6).
- **Kohler's "smooth run" criterion.** In text, smoothness is cheap: a model can write a fluent plan with no tie to the result. Check by running (G2, G10).
- **Species-specific motor and perceptual tasks (string pulling, stacking, water spitting).** Their findings concern perception-action loops. Text agents have no direct analogue; the loop analogue is tool feedback (4.3).
- **The "aha" feeling.** Cannot be asked of animals and is not a validated signal in LLMs (c12, d12, d13).
- **Very small samples.** N=2 to 14 per paper in animal studies; results show a mechanism is possible, not how common it is.
- **Chimpanzee-like or pigeon-like training histories.** Our agent has a fixed model; "shaping" has no equal except memory and prompts.
- **Animal-AI results.** The LLM controlled the agent through screenshots and coarse actions, so the shortfall may be perception and control, not reasoning (c04).
- **RL-pigeon simulations.** Small gridworld, RL, no language; transfer of the "critic rises before the jump" idea to LLMs was not found (d10).

## 10. Open questions

1. Original counts and control groups in Epstein 1984 (paywalled; only secondary text read).
2. Do current (2025-2026) frontier or reasoning LLMs solve Kohler-style whole-layout detour and tool tasks at equal tokens, with and without a scaffold? (K26)
3. Per-task LLM results for string pulling, hook and detour in Animal-AI (not reported in the papers read).
4. Independent replication of Gruber 2019 or a competing associative account.
5. A pre-jump signal in LLM traces (logit margin, self-consistency) before a correct restructure. Only the gated entropy test exists, and it is on forced passes.
6. Whether a candidate ledger or a clear-context restart reduces Mizumoto's found-but-dropped rate (5.23% to 39.34%) at equal tokens.
7. Whether reasoning models avoid the coffee-lid error in 2025-2026 versions of Yiu's task, compared with children's 85.2%.
8. Critiques of the Hennefield meta-analysis (not found); later corvid and primate Aesop studies (a 2026 hornbill paper and a 2020 elephant paper were seen by title only).
9. LLM behaviour on Thorndike-style hidden-mechanism boxes: is the learning curve gradual or sudden?
10. Birch 1945 and Jackson 1942 originals (not opened).

## 11. Sources

[V] opened (read text this session or in the earlier session); [M] snippet or abstract only.

- [V] Kohler (1925/1927) The Mentality of Apes. https://archive.org/details/kohler-1927-the-mentality-of-apes (a01-a10)
- [V] Thorndike (1898) Animal Intelligence: experimental studies. https://archive.org/details/animalintelligen00thor (a11-a13)
- [V] Shupe (2024) The irreconcilability of insight, Animal Cognition 27:16. https://link.springer.com/content/pdf/10.1007/s10071-024-01844-y.pdf and https://pmc.ncbi.nlm.nih.gov/articles/PMC10907412/ (a14-a16, b13, b14, b24)
- [V] Anonymous preprint (2023) Insight and Learning: moving toward an associative theory. https://psyarxiv.com/ar9e7/download (a17-a19)
- [V] Colin and Belpaeme (2019) Reinforcement Learning and Insight in the Artificial Pigeon. https://biblio.ugent.be/publication/8667685/file/8667689 (a20, a23-a25, b11, b12, b25)
- [V] Epstein and Koerner (1986) The self-concept and other daemons. https://drrobertepstein.com/downloads/Epstein-Self_Concept_and_Other_Daemons-Psychological_Perspectives_on_the_Self-1986.pdf (a21)
- [M] Epstein, Kirshnit, Lanza and Rubin (1984) Insight in the pigeon, Nature 308:61. https://www.nature.com/articles/308061a0 (a22); counts via d03
- [M] Rodrigues et al. (2026) abstract via OpenAlex. https://doi.org/10.1002/jeab.70083 (a26)
- [V] Rodrigues et al. (2026) Pigeons, portals, and Pacman. https://pmc.ncbi.nlm.nih.gov/articles/PMC12862048/ (d04-d06; partly read)
- [V] Cook and Fowler (2014) "Insight" in pigeons. https://pmc.ncbi.nlm.nih.gov/articles/PMC3894253/ (d01-d03)
- [V] Taylor et al. (2011) crows learn the functional properties of tools. https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0026887&type=printable (a27)
- [V] Jelbert et al. (2014) Aesop's Fable paradigm. https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0092895&type=printable (a28, b07, b19)
- [V] Logan et al. (2014) Modifications to the Aesop's Fable paradigm. https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0103049&type=printable (a29, b08, b20)
- [V] Neilands et al. (2016) How insightful is insight? https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0167419&type=printable (a30, b09, b22)
- [V] Taylor, Knaebe and Gray (2012) An end to insight? https://pmc.ncbi.nlm.nih.gov/articles/PMC3497243/ (a31)
- [V] Hanus et al. (2011) apes and children in water-tool task. https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0019555&type=printable (a32)
- [V] Taylor et al. (2010) string pulling in crows. https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0009345&type=printable (b01-b03, b17)
- [V] Hennefield et al. (2018) meta-analysis of Aesop's fable. https://pmc.ncbi.nlm.nih.gov/articles/PMC6181768/ (b04-b06, b18)
- [V] Gruber et al. (2019) crows use mental representations. https://pmc.ncbi.nlm.nih.gov/articles/PMC6384166/ (b10, b21)
- [V] Baciadonna et al. (2022) mirror string pulling in jays. https://pmc.ncbi.nlm.nih.gov/articles/PMC9107426/ (b15, b23)
- [V] Azure-winged magpies string pulling (2019). https://pmc.ncbi.nlm.nih.gov/articles/PMC6688569/ (b16, b26)
- [V] Boeckle et al. (2020) crows plan for specific future tool use. https://pmc.ncbi.nlm.nih.gov/articles/PMC7735258/ (d15)
- [V] de Mahy et al. (2021) comment on Boeckle. https://pmc.ncbi.nlm.nih.gov/articles/PMC8437223/ (d16)
- [V] Azure-winged magpies Aesop (2021). https://www.nature.com/articles/s41598-020-80452-5 (d17)
- [M] Ghirlanda and Lind (2017) Aesop's fable experiments demonstrate trial-and-error learning. https://doi.org/10.1016/j.anbehav.2016.10.029 (d18)
- [V] Citation scan of Gruber 2019 via Semantic Scholar (titles only). https://api.semanticscholar.org/graph/v1/paper/PMCID:6384166/citations (d19)
- [V] Birch (1945) via reviews. https://pmc.ncbi.nlm.nih.gov/articles/PMC7521350/ (d07; secondary only)
- [V] Bugaud (2026) CheeseBench. https://arxiv.org/pdf/2604.10825 (c01-c03)
- [V] Voudouris et al. (2024) LLMs in Animal-AI. https://arxiv.org/pdf/2410.23242 (c04, c05, d08)
- [V] Voudouris et al. (2022) Direct Human-AI comparison. https://pmc.ncbi.nlm.nih.gov/articles/PMC9172850/ (c06, c07)
- [V] Voudouris et al. (2025) Animal-AI Environment. https://arxiv.org/pdf/2312.11414 (d09); [M] Springer version https://link.springer.com/article/10.3758/s13428-025-02616-3 (c28)
- [V] Speed (2023) caution against anthropocentrism. https://arxiv.org/pdf/2309.07683 (c08, c09)
- [V] Mizumoto et al. (2025) Metacognitive bottleneck. https://arxiv.org/pdf/2509.14704 (c10, c11, d14)
- [V] d'Aliberti and Ribeiro (2026) Illusion of insight. https://arxiv.org/pdf/2601.00514 (c12, c13, d10, d11)
- [V] Guo et al. (2026) AhaPro. https://arxiv.org/html/2611.31268 (c14-c16)
- [V] Tian et al. (2024) MacGyver. https://arxiv.org/pdf/2311.09682 (c17, c18)
- [V] Yiu, Kosoy and Gopnik (2023) Imitation versus innovation. https://arxiv.org/pdf/2305.07666 (c19)
- [V] Naeini et al. (2023) LLMs fixated by red herrings. https://arxiv.org/pdf/2306.11167 (c20, c21)
- [V] Haq et al. (2025) Mental set. https://arxiv.org/pdf/2501.11833 (c22)
- [V] Ismayilzada et al. (2026) CresOWLve. https://arxiv.org/pdf/2604.03374 (c23)
- [V] Marjanovic et al. (2025) DeepSeek-R1 Thoughtology. https://arxiv.org/pdf/2504.07128 (c24; keyword scan)
- [V] Yang et al. (2025) Understanding Aha Moments. https://arxiv.org/pdf/2504.02956 (c25; abstract and method)
- [V] Bhat and Mohan (2020) robot Aesop. https://arxiv.org/pdf/2003.00274 (c26)
- [V] Nair, Gizzi and Sinapov (2024) Creative problem solving in LLMs and VLMs. https://arxiv.org/pdf/2405.01453 (c27)
- [V] Wu et al. (2025/2026) Aha Moment Revisited. https://arxiv.org/pdf/2506.17417 (d12)
- [V] Zhao et al. (2026) Can Aha moments be fake? https://arxiv.org/pdf/2510.24941 (d13)
- [M] Position: Principles of Animal Cognition to Improve LLM Evaluations. https://openreview.net/pdf?id=gCPJFcHskT (c29; blocked)
- [M] Hennefield et al. (2016) Aesop's fable experiments demonstrate trial-and-error learning. https://www.researchgate.net/publication/311448823 (c30)

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 11 established claims: 7 confirmed as written, 4 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **A18.07-K09** (reworded: the sources support less). Hennefield numbers verified (22/18/11 birds, 1.04/1.05/57.02), but the magpie paper says tasks were only 'partially' completed by trial-and-error, reports training transfer and says object bias had little effect, so 'only by within-task learning' is stronger than the source; Ghirlanda and Lind not opened. Corrected claim: A meta-analysis of 5 articles and over 32 corvid Aesop experiments finds learning slopes only from rewarded insertions (water vs sand OR 1.04 per insertion, n=22 birds; sink vs float 1.05, n=18), a strong initial solid-object bias (OR 57.02, n=11) and no between-task transfer, so the paradigm cannot separate causal reasoning from trial-and-error. Azure-winged magpies passed some Aesop tasks (water vs sand, heavy vs light, solid vs hollow) and failed others, which the authors attribute partly to trial-and-error learning.
- **A18.07-K10** (reworded: the sources support less). Numbers verified (12 crows, 240 trials, heavy 112/240, p=0.167, one bird 15/20; 88% vs 46%, chi2 6.13), but Taylor et al. 2011 conclude the performance was 'not based on associative learning alone', so reading the 88%/46% contrast as a learned object-water association reverses their interpretation; the listed Baciadonna 2022 source is a jay mirror paper, not this finding. Corrected claim: Crows' stone dropping fails a signature test: across 12 crows and 240 pre-test trials the heavy block was chosen 112 times (not above chance, p=0.167; one bird 15/20), and only 2 of 12 innovated dropping, without preferring heavy blocks (Neilands et al. 2016). Separately, five crows chose large stones on 88% of the first 20 drops but only 46% when the large-stone link was arbitrary (chi-square 6.13); Taylor et al. read this as not based on associative learning alone.
- **A18.07-K12** (reworded: the sources support less). Magpie paper (proximity rule, no crossed-string solution) and jay counts (4 learned direct view, 0 used mirror) check out, but the jay authors say it cannot be concluded whether the failure reflects lack of understanding or missing feedback in the setup, so calling it a boundary on the insight reading is stronger than the source; the Shupe 2024 entry does not mention jays. Corrected claim: Azure-winged magpies solve string tasks largely by proximity and fail crossed layouts (partial understanding); four Eurasian jays learned the direct-view string task but none used a mirror, which is inconclusive about understanding because the setup gave little visual-motor feedback.
- **A18.07-K18** (number corrected). The +8.41 pp (0.322 to 0.406, N=320,000) is the all-Math triggered-reconsideration result in Table 5, not a high-entropy result (the abstract blurs this); high-entropy Math is 19.70 to 35.09 (+15.38, N=92,800). All figures come from one paper (d'Aliberti and Ribeiro); the other listed papers (DeepSeek-R1 Thoughtology, Yang et al.) do not support the numbers. Corrected claim: Spontaneous 'Aha' mid-trace shifts in RL-trained models are rare and hurt accuracy (about 6-8% of traces; 2.57% correct with shift vs 16.44% without); forced reconsideration helps math (0.322 to 0.406, +8.41 pp, N=320,000) and not on crosswords (+0.45 pp) or Rush Hour (+0.01 pp). By pass-1 entropy, forced pass 2 gains +8.09 pp overall on high-entropy items (Math +15.38) vs +3.07 pp on low-entropy items; not token-matched. Single-paper evidence.
- **A18.07-K11** (now single-source: only one opened source, code check).
