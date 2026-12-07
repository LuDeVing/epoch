# Evolution and convergence: deep document

*Subfield A18.10 of comparative cognition. Key works: Emery and Clayton (2004, Science). Why it matters for our agent: background only, with a few cheap probes. Built from evidence_a-d.jsonl (a01-a25, b01-b25, c01-c28, d01-d20), claims.jsonl (K01-K26) and critique.md in this folder. Evidence ids are cited in brackets. Several ids are the same paper seen twice (a12=b08, a15=b14, a19=b02, a14=c25, a08=b11); they are not independent sources.*

## 1. What it is

The convergence thesis says that complex cognition evolved more than once. Corvids (crows, ravens, jays, rooks) and great apes last shared an ancestor about 300 million years ago. Their brains are built differently. Yet both show a similar "tool kit": causal reasoning, flexible switching, imagining other states, planning for the future [a01, b01]. The thesis says the same pressures (social life, food hoarding, tool use) produced the same abilities in two separate lineages.

Three kinds of evidence are used:

1. **Behaviour.** Caching under observation, planning for tomorrow, tool use, water-displacement (Aesop) tasks, test batteries given to both ravens and apes.
2. **Brain.** Neuron counts, a cortex-like circuit in the bird pallium, neurons that track perception.
3. **Comparison.** Do small bird brains match large ape brains on the same tests?

For our agent this is background. No corvid result gives us a schema element on its own. What the field does give us is (a) a worked example of how to compare two very different minds fairly, (b) a record of how often clever-looking behaviour dissolves into learning plus preference, and (c) a few probes (water-displacement, transitive inference, radial-arm memory) that could be run on LLM agents. No LLM has been run on the corvid tasks themselves [d19, c26].

"Convergence" also has a machine sense (models converge on shared representations; brain alignment tracks performance). That is correlational and a different claim. It is kept apart here (section 6).

## 2. History and theories in depth

**Social intelligence hypothesis.** Humphrey and Jolly argued that big brains evolved to handle social life, first for primates. Clayton, Dally and Emery (2007) asked whether a bird that is not a primate meets the same tests. Their model species was the western scrub-jay, which hoards food and loses up to 30% of caches per day to thieves in the wild [a02, a25]. If jays protect caches from watchers and use their own thieving past to predict thieves, then social complexity can drive intelligence outside primates. Bugnyar (2024) makes the same case for ravens: repeated meetings, dominance and bond structure, memory of former group members over years, third-party relationship knowledge [b17].

**The convergence statement (2004).** Emery and Clayton named the corvid-ape tool kit [a01, b01]. It rests on selected studies and argument by analogy. Brain structure differs, and convergence is inferred from behaviour.

**Competing accounts, in order of how often they bite.**

- *Associative learning plus initial preference.* Ghirlanda and Lind (2017) and Hennefield et al. (2018) reanalysed trial data from the Aesop tasks and found preference plus trial-and-error is enough [a15, a16, b14, d11].
- *Behaviour cueing and out-of-sight, out-of-mind.* The barrier experiments for jays could be explained by simple rules; sun/shade and distance variants were built to rule this out [a03].
- *Experience projection* (use one's own thieving past to predict a thief). The authors' own best account of the jay data. Not a human-style theory of mind [a02, a06].
- *Location memory.* Children pass the jay what-where-when design on location memory alone [b12].
- *Absolute brain size* (MacLean 2014) versus *neuron density* (Olkowicz 2016). Corvids beat the size rule; density reconciles it [b07, b06, a19].
- *Homology, not convergence.* Birds and mammals share a forebrain ancestor 300 million years back, so mechanism convergence is partial. Gunturkun and Bugnyar (2016) say avian and mammalian forebrains are homologous down to the cellular level [b03].

**Where the tool kit claim stands now (2026).** Neuron counts, circuit analogy and what-where-when memory are the best-supported pieces. Social-cognition claims (small N, one lab, a failed replication) and causal-reasoning claims (reducible to learning) are the weakest [a23]. Miller et al. (2026) reviewed 47 papers on corvid cognitive development and still cite the 2001 experience-projection result with no replication [d05].

## 3. Core findings with exact numbers

Status: E = established (two independent sources or a large directly measured result), S = single source, C = contested.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Songbird and parrot brains hold about twice the neurons of primate brains of the same mass | 28 bird species; songbird 136 million (zebra finch) to 2.17 billion (raven); parrots 227 million to 3.14 billion; raven and kea about 1.2 billion pallial neurons; chimpanzee pallium 7.4 billion; pallial density 3-4x primate; 1-3 animals per species | Olkowicz 2016 [a19, b02]; Gunturkun 2024 [a20] | E |
| Corvid associative pallium has about twice the neurons of chicken and pigeon; total pallial neurons near the ostrich | exact counts not read (abstract) | Stroeckens 2022 [d09] | E (abstract only) |
| Amniote neuron numbers jumped in as few as four scaling changes over 300 Myr | abstract only | Kverkova 2022 [d10] | E (abstract only) |
| Avian pallium has a cortex-like canonical circuit; crow neurons track reported seeing | abstracts only | Stacho 2020; Nieder 2020 [a21, a22] | E (abstract only) |
| Ravens reach adult-ape level on a physical and social battery by 4 months | 8 hand-raised ravens, 754 tests, 15 tasks; full-null chi2=17.265, df=9, P=0.045; age x scale chi2=2.417, P=0.660; species x scale chi2=15.008, P=0.059; best on quantities, worst on space | Pika 2020 [b04, b05] | S |
| Raven social = physical score (no social specialist) | prediction social > physical not supported | Pika 2020 [b05, b22] | S |
| Corvids match great apes on the cylinder task at much smaller brain volume | 3 corvid species vs apes; MacLean 2014 had 567 individuals, 36 species | Kabadayi 2016 [b06, b07, b25] | C (cylinder validity doubts, d07) |
| Cylinder and other inhibition tasks often lack validity and reliability | 143 papers; cylinder in 31.3% | Loyant 2025 [d07] | S |
| Ravens plan for tool use and bartering, delays up to 17 h | other numbers not read | Kabadayi and Osvath 2017 [a12, b08] | S |
| Jays cache for tomorrow's need, not current fullness | two designs (Raby 2007, Correia 2007) plus Eurasian jays two future desires | [a09, a10, b09, b10, a11] | E (same lab) |
| Scrub-jays protect caches from watchers | barrier n=8, Friedman chi2=2.57, p=0.03; shade n=6, T=21, p=0.016; distance n=8, T=4, p=0.027; still 20-25% of caches at risky site | Clayton, Dally, Emery 2007 [a03] | S |
| Jays track who watched which cache | observed S=6/6, p=0.03; observer-control S=4/6, p=0.69 | [a05] | S |
| Only jays with prior thieving experience re-cache after being watched | experienced Z=2.2, n=7, p<0.05; naive Z=1.6, n=7, ns; group difference not tested directly | Emery and Clayton 2001 [a06] | S |
| Jays protect against dominant and subordinate watchers but not against the mate | dominant 7/7 p=0.02; subordinate 7/7 p=0.02; partner 5/7 p=0.13 | [a07] | S |
| Eurasian jays shift caching with observer desire or view | Ostojic 2013: n=7 males, seen vs unseen T=0, one-tailed p=0.01; seen condition one-tailed p=0.05 | [a18] | C |
| That desire/view effect failed in five experiments, including direct replications | 7-9 birds each; Exp1 W=13, p=0.21; Exp3 W=2, one-tailed p=0.59; Exp4 (9 birds, original colony) Z=0.79, p=0.43; Exp5 W=11, p=0.18; plus an unpublished third failure | Amodio 2021 [a17, d01-d04] | C (central contest) |
| Crows pass 4 of 6 water-displacement tests, fail U-tube and tube width | water vs sand 76.3% (p=0.001); sink vs float 88.0%; solid vs hollow 89.0%; high vs low water 86.8%; narrow tube 39.3% (chose wide); U-tube 48.9% (p=0.79); N=6 crows (4-5 in later tests); 20 trials | Jelbert 2014 [a14, c25] | E |
| Same pattern in magpies | passed preference tests; failed diameter, water-level, U-tube | Zhang 2021 [b15] | E (with Jelbert) |
| Aesop performance is explained by preference plus learning from successes | 5 articles, 33 experiments; water vs sand N=22, first-drop odds 0.53 (p=.08), per-stone odds 1.04 (CI 1.02-1.06, p<.001); float vs sink onset p=.84, slope 1.05; solid vs hollow intercept odds 57.02 (CI 10.18-319.33), slope 1.01 (p=.67); no learning from failures; no transfer | Hennefield 2018 [a15, b14, d11]; Ghirlanda and Lind 2017 [a16] | C (does not prove absence of causal grasp) |
| Jays show what-where-when memory | abstract only; children pass the same design by location memory | Clayton and Dickinson 1998 [a08, b11]; Russell and Thompson 2003 [b12] | C |
| New incidental-encoding test supports episodic-like memory in jays | 7 jays; condition F2,14=0.334, p=0.721; spatial control p<0.001, visual p=0.151 | Davies 2024 [d08] | S |
| Rooks hold support-relation expectations like 6-month infants | numbers not read | Bird and Emery 2010 [b13] | S |
| NC crows used a short tool to get a long tool | 6 of 7 tried; 4 of 7 succeeded on trial 1 | Taylor 2007 [a13] | S |
| Multi-site design is feasible in primates (ManyPrimates) | 176 individuals, 12 species, 11 sites; no corvids | Altschul 2019 [b16] | E (method) |
| ManyBirds tested neophobia, not cognition | 1,439 birds, 136 species, 77 institutions | ManyBirds 2025 [d06] | E |
| No multi-site test of corvid cognition (cylinder, battery, caching) found 2021-2026 | search negative | [d05, d06, d07] | E |
| LLMs near chance on animal-style spatial tests | large-scale egocentric images: GPT-4o 23.0, Claude 3.5 Sonnet 19.6, chance 15.0, humans 82-83 | SPACE 2025 [b18] | S |
| Children beat deep-RL agents on 40 animal-cognition tasks | children N=52 0.605; agents N=30 0.341; F(1,80)=92.4; recolouring t(29)=24.21 | Voudouris 2022 [c05, c06] | S |
| LLMs match rodents on conditioning, trail them on working memory (open models) | operant 94.0% (Qwen-72B); radial arm maze open models 0-10% vs rodent 70% | CheeseBench v1/v2 [c01, c02, d12] | C (v1 numbers revised) |
| Frontier models close the radial-arm gap | Opus 4.7 100%, Opus 4.6 90%, GPT-4.1 0%; about 10 trials | CheeseBench v2 [d12] | S |
| LLM transitive inference improves with a number-line frame | 7 models; number line beat circle in all but Gemma 1B; single-digit pp pooled; forced yes/no, no thinking | Geerts 2026 [c13, d16] | E-weak (see section 7) |
| Brain alignment tracks LLM performance | 600+ models, language r=0.89, vision r=0.53 | Shen 2025 [c16] | C |
| Self-written reflection can confabulate | 0 of 121 reflections named the correct object; solves 3 of 16 vs 2 of 16 no memory; programmatic signal: 0% to 86% object mention | Dixit 2026 [d14]; Ban 2026 [d15] | S |

## 4. Mechanisms and models

Written so an engineer can turn each into a probe or a rule.

**4.1 Preference plus learning from success (the Aesop model).** Hennefield's reanalysis is a logistic model per bird: log-odds of choosing the functional object = intercept (initial preference) + slope x (number of past stone drops of that kind). Fit it to trial-level data. If the intercept is far from 0 and the slope is near 0 (solid vs hollow: odds 57.02, slope 1.01), the behaviour is a built-in preference. If the intercept is near 0 and the slope is positive (water vs sand: 0.53, then 1.04 per stone), it is learning. Learning came only from rewarded drops, not unrewarded ones [d11].
*Implementation for an agent:* log the first-trial choice and every later choice per item type, fit the same model, and report intercept and slope. Agent "insight" is only claimed when first-trial choice is above chance on a novel variant and the slope is flat.

**4.2 Test the same mechanism two ways (convergence logic).** Corvids and apes differ in brain; same score is convergence only if the tests are matched. Pika matched the ape/child primate battery item by item [b04]. Rule: one battery, same items, same scoring, report effect sizes on each scale and the random effects (experimenter within item was the largest in Pika [b23]).

**4.3 Controls that separate cue from inference.** Jay caching designs used: private vs observed conditions; recovery always in private so the watcher cannot cue the bird; observer-control (an observer who saw a different cacher) [a04, a05]. An agent version: same task with and without the other party present; recovery without the cue.

**4.4 Prospection controlled for current state.** Correia 2007 used specific satiety: feed the bird the food it will want tomorrow so its current drive cannot cause the choice [b10]. Agent version: give a task whose current state suggests action A and whose future requirement demands action B.

**4.5 Neuron-density account.** Capacity scales with count of associative neurons per unit mass, not volume. A bird forebrain packs 3-4x primate density [a19]. Cheapest analogue: compare capability per active parameter, not total parameters. Background only.

**4.6 Avian "four features" model.** Many associative pallial neurons, a prefrontal-like area (NCL), dense dopamine innervation, flexible working-memory dynamics [a20]. Authors call it speculative. The working-memory feature is the one that lines up with the radial-arm result below.

**4.7 Transitive inference mechanism in networks.** In-weights models show symbolic distance and terminal-item effects like humans and macaques. In-context models trained on adjacent pairs match-and-copy via induction heads and show no distance effect. Pre-training on in-context linear regression restored both [c12]. A number-line instruction improves LLM yes/no answers, most on items that contradict world knowledge [c13, c14].

**4.8 Verified-outcome memory versus narrated memory.** Reflection logs written by the model confabulate (0 of 121 correct) while a code-extracted failure signal restores them (0% to 86%) [d14]. Store code-checked facts.

## 5. What holds up

**Holds up.**
- Neuron counts: directly measured, 28 species, concordant with later counts by area (d09, d10). Caveat: 1-3 animals per species; counts are a capacity proxy.
- Aesop pattern: passes preference tests, fails U-tube and width, replicated across crows, rooks, jays and magpies [a14, b15, b14]. The reading (causal insight) does not hold; the pattern does.
- Jays plan for tomorrow's need: two designs plus an extension to two future desires [b09, b10, a11]. Same lab, so independence is limited.
- Episodic-like memory: Clayton and Dickinson 1998, and the 2024 unexpected-question design that trained rules cannot explain (7 jays) [d08].
- Pika's raven results are broadly consistent with a general-intelligence profile, but see below.

**Failed or contested.**
- *Observer-effect in Eurasian jays.* Five experiments, 7-9 birds each, no effect of desire or view; four of seven tests had the opposite direction; unpublished third failure [a17, d01-d04]. Same lab, same colony, same analysis. So the replication failure is not explained by method change. Authors say absence of significance is not proof of absence, and power was low [d01]. No larger or multi-site follow-up in 2021-2026 [K23].
- *Experience projection.* Single result, n=7 per group, no direct group comparison in the passage read, no replication; still cited in 2026 [a06, d05].
- *Causal reasoning in Aesop tasks.* Reduced to preference plus learning in a meta-analysis (5 articles, 33 experiments) [d11].
- *Cylinder-task equivalence.* Cross-lab comparison with ape data from another lab; the task itself has validity and test-retest problems (143 papers reviewed) [d07].
- *Social > physical specialisation.* Not supported in ravens [b05], and the original ape/child battery factor analysis did not confirm a social vs physical split either [b22].
- *Raven-equals-ape.* Pika's species x scale interaction is not significant (P=0.059); model unstable for age x scale; space is clearly lower; experimenter within item was the largest random effect; 8 hand-raised birds, one lab [b04, b23].

**Moderators.** Hand-rearing and socialisation; experimenter; task ceiling at 4 months (no room to see growth) [b05]; task order fixed in Jelbert [c25]; item-level (which task) variance; whether the controls remove cueing.

**Interventions that worked.** Matched-battery designs (Pika) and recovery-in-private controls (jays) narrow the interpretations. Trial-level reanalysis (Ghirlanda and Lind; Hennefield) was the most informative step in the whole field. Multi-site design (ManyPrimates) works in primates [b16].

**Interventions that did not.** Adding or removing a transparent barrier did not rescue the desire effect (Exp 5, p=0.18) [d04]. Neuron count alone does not close the gap to apes (authors' own statement) [a20].

**Method lesson.** Almost all founding corvid studies are 6-8 birds from Cambridge, Vienna or Auckland labs [critique]. Treat their p-values as hypothesis-generating.

## 6. Language models

There is no LLM study on corvid tasks (Aesop, caching, cylinder, raven battery) [d19, c26]. The evidence is indirect and mostly from small open models. Each line says what was measured.

**Animal paradigms as LLM tests.**
- *CheeseBench* (Bugaud 2026): nine rodent tasks in ASCII. v1: best LLM 52.6 (Qwen2.5-VL-7B), random 32.1, rodent about 78.9. v2 adds frontier models and revises: Qwen 7B 68.0, random 38.0, rodent 78.9, Claude Opus 4.7 86.7 overall. Radial arm maze: open models 0-10% vs rodent 70%; Opus 4.7 100%, Opus 4.6 90%, GPT-4.1 0%, from about 10 trials. Operant conditioning 94.0% (Qwen-72B) near a tabular Q-learner (98%) [c01, c02, d12].
- Ablations (Qwen 7B only, 15 trials per environment, about +-25 point CI): history h=1 57.0 vs h=10 26.7; default 46.7, CoT 31.9, minimal 35.6, few-shot 29.6; actions per call k=4 51.9 vs k=16 20.0. The same default scored 31.1, 45.9 and 46.7 in different runs, so noise is as large as most effects. Direction ("more history hurts") is weak and untested on strong models [c03, d13]. No external memory was tested; only a 500-character notes field [d13].
- Scale: 3B to 7B jumps 25.9 to 52.6, then a plateau within binomial error. Vision helps at 7B (+20 pp) and hurts at 32B (-10.4 pp) [c04].
- *SPACE* (ICLR 2025): near chance on large-scale egocentric spatial tests (GPT-4o 23.0, Claude 3.5 Sonnet 19.6, chance 15.0, humans 82-83). Small-scale tests: Claude 3.5 Sonnet 43.8 and GPT-4o 40.1 multimodal vs 64.5 and 65.2 as text (chance 25). Selective attention above 95 [b18]. 2024 models only.
- *Animal-AI Olympics* (RL agents, not LLMs): children 0.605 vs agents 0.341; no agent passed the causal reasoning level on average; recolouring collapsed scores (shortcut reliance) [c05-c08].

**Transitive inference (animal staple).** Geerts 2026: number-line instruction beats circle on seven models, most on incongruent items, advantage rising with Gemma size; forced yes/no and zero thinking [c13, d16]. LLMs do better when relations match world knowledge (whale > dolphin > goldfish) [c14]. An IEEE paper (four LLMs, 10 items) reports symbolic distance and terminal item effects; only seen as a snippet [d17]. Rane et al. propose five animal-cognition principles and test GPT-4o; PDF blocked, snippet only [b20].

**What changed behaviour, and by how much.**
- Representation framing: number line over circle (single-digit pp pooled, larger on incongruent items) [c13].
- Model scale and class: radial arm 0-10% to 90-100% from open to frontier (but GPT-4.1 0%) [d12].
- Interface: 20% to 57% on the same 7B model by history and prompt choice [c03].
- Feedback signal type: self-written reflection 0% correct vs programmatic signal 86% [d14].
- A skill library: Voyager 63 unique items vs 3.3x prior best; random curriculum cuts items 93%; without library progress plateaus [c20]. LATM: Dyck 20.4 to 92.2, Tracking Shuffled 61.6 to 99.6 on GPT-3.5 [c19].

**Cultural and tool analogues.** Generations of LLM agents in the Donor Game show cultural gains in cooperation only for Claude 3.5 Sonnet (12 agents, 10 generations, 5 runs per model) [c21]. Hide-and-seek RL agents invented six tool-use phases [c18]. These are machine analogies of cumulative culture, not tests of the corvid claim.

**Measurement caution.** Benchmark labels often disagree with people: mean human agreement 69.7% over nine benchmarks (117 participants); Social support 45% [d18]. ConceptARC: about 28% of o3's correct text outputs used wrong or unintended rules, versus 8% for humans (a 3% figure appears elsewhere; unresolved) [b21]. So report accuracy plus rule use.

**Machine "convergence".** Platonic representation hypothesis: model representations get more similar with scale [c15]. Shen 2025: 600+ models, language r=0.89, vision 0.53, alignment precedes performance in training (vision about 85% of maximum alignment by 20% of samples) [c16, c17]. Correlational, preprint. Does not support the corvid-ape thesis.

**Memory in agents.** Dixit 2026 and Ban 2026: stored self-written reflections can be confident and wrong; Reflexion's pass-rate gain came only from more legal moves in Gomoku; Voyager's skills missed all 20 available one-move wins [d14, d15]. A search snippet says reflection can lose to repeated sampling at equal tokens; unverified [d20].

## 7. What our agent should take

Schema parts follow SCHEMA.md v0.2 (G guardrails, S states, O operators, memory). The status of the corvid-ape claims is mostly single-source or contested, so nearly all items are tests, not additions. The two established items support rules we already hold.

### Add now (established)

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| A1 | **Do not infer insight from success.** A success on an item class counts as understanding only if the first attempt succeeds on a novel variant. Success that rises with feedback is learning. Already consistent with G2 (revise from real output) and G10 (reasoning text is not evidence); add as a one-line note to S9 look-back: "record first-try pass, not final pass, as the class's competence". | G10 / S9 | [E] (pattern replicated in crows, rooks, magpies; reanalysis by two groups) | a14, a15, b14, b15, d11 |
| A2 | **Store verified facts in memory, not narrated lessons.** Memory entries come from code-checked outcomes. A self-written lesson is tagged "unverified" and not reused without a check. Matches S9 and G10. | memory / S9 | [S] for the number, but supports an existing [E] rule (G10, 4 sources); keep as a design rule | d14, d15 |
| A3 | **Do not cite animal cognition labels as evidence for a module.** "Theory of mind", "causal reasoning" labels in this field have failed replication; use outcome checks. | G10 | [E] | a17, d01-d04, d11 |
| A4 | **Check a represented relation in a second form.** For ordered or relational items, state the same facts as a number line; a number-line frame beat a circle frame. As a representation choice at S2 / O6 (Change representation) when ordering is involved. Existing O6 is [S]; this adds one concrete instance. Treat as a cheap probe, see T4. | O6 | [E] for the direction (7 models, replicates across Gemma sizes and Gemini) but single-digit gains and no free-reasoning arm | c13, c14, d16, d17 |

Only A1 to A3 are rules that need no new test. A4 stays a test (T4) because the measured arm had zero thinking.

### Test first

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| T1 | Water-displacement item family in text (six Jelbert tests) with and without trial feedback; profile should be partial (pass preference tests, fail U-tube) | O6 / S4 (causal check) | [S] no LLM version exists | a14, d19 |
| T2 | Radial-arm / working-memory item family on a weaker model with external memory on vs off | memory / G (state tracking) | [C] | c02, d12, d13 |
| T3 | Self-narrated vs verified-outcome memory at equal tokens | memory | [S] | d14, d15, d20 |
| T4 | Number-line vs free ordering in transitive items, with free reasoning | O6 | [S] | c13, d16 |
| T5 | Future-state requirement differing from current state (prospection control) | S1 / S2 | [S] | b09, b10, d12 |
| T6 | Watcher vs no-watcher hidden-information task: does the plan change | G / S1 | [C] | a03, d01 |
| T7 | Experience-projection analogue: agent with a stored record of its own past exploitation vs naive | memory | [C] | a06, d05 |
| T8 | Verified skill library ablation at equal tokens | memory (skill library) | [E] direction (Voyager, LATM), single-bench size | c19, c20 |
| T9 | When vs where in own-log retrieval | memory | [C] | a08, b12, d08 |
| T10 | Spatial probe with external scratch map vs none | S2 | [S] | b18 |

## 8. Concrete tests on our bench

All arms at equal total tokens. Report accuracy plus rule use where an answer has a rule. Use items with an objective check only.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 | Six text water-displacement tasks (water vs sand, sink vs float, solid vs hollow, high vs low, narrow vs wide tube, U-tube), 20 trials each, 3 phrasings per item | (a) plain model, no feedback; (b) plain with per-trial outcome feedback; (c) scaffold | First-trial accuracy per task; slope over trials; intercept and slope as in 4.1 | Passes preference tasks, fails U-tube and width, as in crows. If the U-tube is solved at first trial in (a), more than chance: model has the causal rule; if only with feedback: learning |
| T2 | Radial-arm maze text version, 8 arms, 10 trials per config, a model where the plain arm is below 30% | (a) plain context history; (b) scaffold with program-kept visited set; (c) 500-character notes only | Fraction of arm revisits; % full-clear | (b) at or above 70%; (a) and (c) near the open-model 0-10% |
| T3 | ALFWorld-style or our own multi-step tasks, 16+ environments, 3 seeds | (a) no memory; (b) self-narrated reflections; (c) code-extracted failure signal | Solve rate; repeated wrong lessons per run | (c) above (a) above or equal (b); repeats lower in (c) |
| T4 | Transitive chains of 5-9 items, congruent, incongruent, permuted; free reasoning allowed | (a) no frame; (b) number-line frame; (c) circle frame | Accuracy by symbolic distance and by congruency | (b) +2 to 6 pp on incongruent items; no effect on congruent |
| T5 | Tasks where the answer for tomorrow differs from the present state | (a) plain; (b) scaffold with explicit "future state" slot | Fraction of plans that satisfy the future need | (b) higher; small |
| T6 | Hidden-information plan with a watcher described vs not | (a) plain; (b) scaffold with "view from the other party" check | Fraction of plans changing with watcher; success vs a scripted thief | Plans differ when the watcher is present; large gap only if the check exists |
| T7 | Repeated games with an exploiter | (a) naive; (b) memory of own past exploited moves | Re-hiding or checking rate after being watched | (b) higher; the animal analogue |
| T8 | 30 tasks from one class | (a) no library; (b) verified-skill library; (c) unverified library | Pass at equal tokens; reuse rate | (b) above (a), (c) near (a) |
| T9 | Log retrieval items asking when vs where | (a) plain; (b) timestamps in memory | Accuracy on when vs where items | (b) above (a) on when only |
| T10 | Egocentric direction items, 100 | (a) plain; (b) external scratch map | Accuracy vs chance 15 | (b) well above (a) |

Run order and thresholds are in UNKNOWNS.md.

## 9. What does not transfer, and why

- **Neuron-count and circuit results.** Directly about brains. Transformers have no pallium. At most a reminder that capability per unit capacity varies by design. K01, K13, K26.
- **The social-intelligence hypothesis.** Evidence is single-lab, N 6-8, partly failed. No schema element should rest on "agents need a theory-of-mind module".
- **Aesop tasks as a causal-reasoning benchmark.** Dissolved into preference plus learning in birds; in LLMs the question is the same, but the physical task has no body, so a text version tests something related, not equal.
- **Cylinder-task inhibition.** Validity and reliability problems; an LLM has no motor prepotent response.
- **Platonic representation and brain-alignment convergence.** Correlational; a different meaning of "convergence"; does not test the corvid-ape thesis.
- **Cultural evolution of LLM cooperation.** One model out of three improved; depends on initial strategy [c21].
- **Animal-AI results.** RL agents; no LLM; children had twice the time limit and tutorials [c05].
- **CheeseBench ablation directions.** 7B only, single runs, +-25 points; do not generalise to frontier models.
- **Developmental scales.** Raven development 4-16 months has no counterpart in an inference-only scaffold.

## 10. Open questions

1. Do the jay caching effects hold in a larger, multi-site test? None exists since 2021 [K23].
2. Do LLMs show the crow profile on Aesop tests (pass preference, fail U-tube and width), with and without feedback? Not run [d19].
3. Does an external memory close the radial-arm gap, or does it hit the same limit as in-context history? Only a 500-character notes field was tested [d13].
4. Do history and CoT hurt on frontier models? Only 7B, single run.
5. Does the number-line effect survive free reasoning, and does the scaffold already do this? [d16]
6. Is there a sound LLM-vs-animal method? Use objective-outcome tasks with same-format human or animal data; avoid label-based social benchmarks [d18].
7. Does corvid-ape cylinder equivalence survive with reliable tasks (Loyant 2025)? [d07]
8. Is "experience projection" a real mechanism or a reading of n=7 data? [a06]
9. Can agent memory be tested for the "own past informs prediction of others" effect directly?
10. Raven Hennefield and Pika open issues: full-text numbers for Taylor 2007-style meta-tool tasks and Pika random effects are not yet re-opened.

## 11. Sources

[V] = opened and read this run's evidence files (opened:true); [M] = snippet or abstract-level only (opened:false, or abstract only flagged in the evidence).

- [V] Clayton, Dally, Emery 2007, Social cognition by food-caching corvids. https://pmc.ncbi.nlm.nih.gov/articles/PMC2346514/ (a02-a07, a25)
- [M] Emery and Clayton 2004, The mentality of crows (Science 306:1903). https://pubmed.ncbi.nlm.nih.gov/15591194/ (a01, b01; b01 abstract opened)
- [M] Emery and Clayton 2001, Effects of experience and social context on prospective caching. Via a06 on PMC2346514
- [M] Clayton and Dickinson 1998, Episodic-like memory. https://pubmed.ncbi.nlm.nih.gov/9751053/ (a08, b11; abstract)
- [M] Raby et al. 2007, Planning for the future by western scrub-jays. https://pubmed.ncbi.nlm.nih.gov/17314979/ (a09, b09; abstract)
- [M] Correia, Dickinson, Clayton 2007. https://pubmed.ncbi.nlm.nih.gov/17462894/ (a10, b10; abstract)
- [M] Cheke and Clayton 2012. https://pubmed.ncbi.nlm.nih.gov/22048890/ (a11; abstract)
- [M] Kabadayi and Osvath 2017, Ravens plan. https://pubmed.ncbi.nlm.nih.gov/28706072/ (a12, b08; abstract)
- [M] Taylor et al. 2007, Metatool use. https://pubmed.ncbi.nlm.nih.gov/17702575/ (a13; abstract)
- [V] Jelbert et al. 2014, Aesop's fable paradigm. https://pmc.ncbi.nlm.nih.gov/articles/PMC3966847/ (a14, c25)
- [V] Hennefield et al. 2018. https://pmc.ncbi.nlm.nih.gov/articles/PMC6181768/ and PDF (a15, a16, b14, b24, d11)
- [M] Ghirlanda and Lind 2017 (a16), second-hand via Hennefield
- [V] Amodio et al. 2021 (eLife). https://pmc.ncbi.nlm.nih.gov/articles/PMC8536255/ (a17, d01-d04)
- [V] Ostojic et al. 2013. https://pmc.ncbi.nlm.nih.gov/articles/PMC3593841/ (a18)
- [V] Olkowicz et al. 2016. https://pmc.ncbi.nlm.nih.gov/articles/PMC4932926/ and https://pubmed.ncbi.nlm.nih.gov/27298365/ (a19, b02)
- [V] Gunturkun, Bugnyar, Stroeckens et al. 2024, Why birds are smart. https://pmc.ncbi.nlm.nih.gov/articles/PMC10940863/ (a20)
- [M] Stacho et al. 2020. https://pubmed.ncbi.nlm.nih.gov/32973004/ (a21; abstract)
- [M] Nieder et al. 2020. https://pubmed.ncbi.nlm.nih.gov/32973028/ (a22; abstract)
- [V] Gunturkun and Bugnyar 2016, Cognition without cortex. https://pubmed.ncbi.nlm.nih.gov/26944218/ (b03)
- [V] Pika et al. 2020. https://www.nature.com/articles/s41598-020-77060-8 (b04, b05, b22, b23)
- [V] Kabadayi et al. 2016. https://pubmed.ncbi.nlm.nih.gov/27152224/ (b06, b25)
- [V] MacLean et al. 2014. https://pubmed.ncbi.nlm.nih.gov/24753565/ (b07)
- [V] Russell and Thompson 2003. https://pubmed.ncbi.nlm.nih.gov/12684206/ (b12)
- [V] Bird and Emery 2010. https://pubmed.ncbi.nlm.nih.gov/19812083/ (b13)
- [V] Zhang et al. 2021. https://pubmed.ncbi.nlm.nih.gov/33436920/ (b15)
- [V] Altschul et al. 2019, ManyPrimates. https://pubmed.ncbi.nlm.nih.gov/31648222/ (b16)
- [V] Bugnyar 2024. https://pubmed.ncbi.nlm.nih.gov/38225936/ (b17)
- [V] SPACE benchmark 2025. https://arxiv.org/pdf/2410.06468 (b18)
- [V] Ying et al. 2025. https://arxiv.org/abs/2502.20502 (b19, c24, d18)
- [M] Rane et al. 2025, animal-cognition principles for LLM evaluation. https://openreview.net/pdf?id=RSbSX0Bf24 (b20; blocked)
- [V] ConceptARC study. https://arxiv.org/html/2510.02125v2 (b21)
- [V] Bugaud 2026, CheeseBench v1 and v2. https://arxiv.org/html/2604.10825v1 and v2 (c01-c04, d12, d13, a24)
- [V] Voudouris et al. 2022, Animal-AI human comparison. https://www.frontiersin.org/articles/10.3389/fpsyg.2022.711821/full (c05-c07)
- [V] Voudouris et al. 2025, Animal-AI v3. https://arxiv.org/pdf/2312.11414 (c08)
- [V] Beyret et al. 2019. https://arxiv.org/abs/1909.07483 (c09; abstract)
- [V] Voudouris, Cheke, Schulz 2025. https://arxiv.org/pdf/2503.02882 (c10, c11)
- [V] Geerts et al. 2026. https://arxiv.org/pdf/2506.04289 (c12-c14, d16)
- [V] Huh et al. 2024, Platonic representation. https://arxiv.org/pdf/2405.07987 (c15)
- [V] Shen et al. 2025, brain alignment. https://arxiv.org/pdf/2507.01966 (c16, c17)
- [V] Baker et al. 2019. https://arxiv.org/pdf/1909.07528 (c18)
- [V] Cai et al. 2024, LATM. https://arxiv.org/pdf/2305.17126 (c19)
- [V] Wang et al. 2023, Voyager. https://arxiv.org/pdf/2305.16291 (c20)
- [V] Vallinder and Hughes 2024. https://arxiv.org/pdf/2412.10270 (c21)
- [M] Pan et al. 2023, MACHIAVELLI. https://arxiv.org/abs/2304.03279 (c22; abstract)
- [M] Hagendorff et al. 2024, Machine psychology. https://arxiv.org/abs/2303.13988 (c23; abstract)
- [M] Search notes c26-c28 (BAGEL, KidGym, Platonic critiques). https://arxiv.org/abs/2604.16241 and https://arxiv.org/abs/2603.00793
- [V] Miller et al. 2026, Development of cognition in corvids. https://pmc.ncbi.nlm.nih.gov/articles/PMC13722769/ (d05)
- [V] ManyBirds Project 2025. https://pmc.ncbi.nlm.nih.gov/articles/PMC12520376/ (d06)
- [V] Loyant, Collins, Joly 2025. https://pmc.ncbi.nlm.nih.gov/articles/PMC12586309/ (d07)
- [V] Davies, Garcia-Pelegrin, Clayton 2024. https://pmc.ncbi.nlm.nih.gov/articles/PMC11095760/ (d08)
- [M] Stroeckens et al. 2022. https://europepmc.org/article/MED/34997767 (d09; abstract)
- [M] Kverkova et al. 2022. https://europepmc.org/article/MED/35254911 (d10; abstract)
- [V] Dixit, Kamal, Oates 2026. https://arxiv.org/abs/2605.29463 (d14)
- [V] Ban et al. 2026. https://arxiv.org/abs/2611.04952 (d15)
- [M] IEEE transitive inference in LLMs. https://ieeexplore.ieee.org/iel8/10887540/10887541/10889585.pdf (d17; snippet)
- [M] Reflection vs equal-token sampling snippet (d20; URL form unverified). https://www.alphaxiv.org/abs/2609.self-improving-llm-agent-evaluation-audits.pdf
- [M] Search note on Aesop LLM tests. https://arxiv.org/pdf/2407.00744 (d19)

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 9 established claims: 5 confirmed as written, 4 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **A18.10-K11** (now single-source: the sources are not independent). Raby 2007, Correia 2007 (Clayton/Dickinson lab, Cambridge) and Cheke & Clayton 2012 (Eurasian jays, found by auditor, not in listed evidence) all verified as saying what is claimed, but all are one lab's work with no independent replication cited; the listed evidence contains only the two same-lab papers.
- **A18.10-K18** (now single-source: the sources are not independent). Geerts et al. (arXiv 2506.04289, listed four times as c12/c13/c14/d16) supports it: across 7 LLMs a number-line prompt beat a circular prompt (most in incongruent conditions) and congruent probes were easier; the only other source (b21, Beger et al. on ConceptARC) is not about transitive inference, so the claim rests on one paper, and the gain is shown relative to a circle prompt.
- **A18.10-K20** (reworded: the sources support less). LATM abstract: gains are equal performance to GPT-4 at lower cost (GPT-3.5 using GPT-4-made tools), not raised peak performance; Voyager's gains (3.3x items, 15.3x faster tech tree) are for the full system vs prior SOTA, not the skill library alone; the listed d15 (Ban et al. 2026) reports Voyager's skills fail to compose into capability in Gomoku. 'Cumulative tool culture' analogy is not tested by any source. Corrected claim: Tool-making and skill-library loops help LLM agents in the original reports (LATM lets a cheaper model match GPT-4 tool use at lower cost; Voyager's full system gets 3.3x more unique items and faster tech-tree progress), but gains are system-level, not attributed to the library alone, and a 2026 controlled study finds Voyager-style artifacts do not reliably compose into capability; calling this cumulative tool culture is an analogy, not a result.
- **A18.10-K22** (reworded: the sources support less). Ying et al. abstract confirms lack of human-validated labels and inadequate representation of human response variability, but for nine human-like-intelligence benchmarks, not animal-like ones; Voudouris et al. and Hagendorff et al. give only general cautions (avoid over- and under-stating similarities; caveats of applying human methods to machines), not about animal benchmarks. Corrected claim: Ying et al. (2025) find that nine benchmarks of human-like intelligence lack human-validated labels and represent human response variability poorly, and comparative-cognition work (Voudouris et al. 2025) warns against over- or under-stating similarities between AI and humans or animals, so LLM-vs-animal comparisons should be made cautiously; animal-specific benchmark flaws were not shown.
