# Sleep and insight: deep document

*Subfield B04.06. Built from evidence_a-d.jsonl (a01-a27, b01-b30, c01-c28, d01-d16), claims.jsonl (K01-K23) and critique.md. Ids in brackets are evidence ids. [V] means the page or text was opened; [M] means snippet or listing only.*

## 1. What it is

The question: does a period of sleep make a person more likely to see a hidden rule or a new way to frame a problem, compared with the same time awake?

The founding result is Wagner et al. 2004 (Nature). In the Number Reduction Task (NRT), people transform digit strings by two rules. A hidden shortcut makes the second half of each trial trivial. After 8 h of night sleep, 13 of 22 people (59%) found the shortcut. After 8 h awake, 5 of 22 (23%) did, at night or by day [a03, b01].

Why we care. Our agent hits impasses. Humans may restructure a problem better after a pause that includes sleep. If so, an offline step between attempts might help an LLM agent. The honest state is this:

- The human effect is real on a few rule-discovery tasks. It is small to medium, comes mostly from one linked lab network, and has no preregistered replication with N above 100 per cell [d01, d02, d16].
- It fails on classical insight problems, magic tricks, riddles, anagrams and ill-defined problems [a08, a09, b13].
- No study has tested an LLM on a sleep-versus-wake insight paradigm [c28, d15]. What exists are engineering analogues named "sleep" (sleep-time compute and memory consolidation).

So for the agent this subfield gives one measured design (precompute offline over stored context), a set of boundary conditions to test, and a strong warning not to hard-code sleep stages. SCHEMA.md section 4b already bans "incubation by distraction"; this document supports that ban for riddle-type problems and leaves a narrower, testable door open for rule discovery.

## 2. History and theories in depth

**Roots.** Gestalt restructuring (Kohler 1947) and Durso 1994 describe insight as a sudden change in the problem representation. Walker et al. 2002 found anagram solving 32% better after REM awakenings than after NREM awakenings, with N=16 [a19]. The complementary learning systems view (McClelland et al. 1995) and hippocampal replay work (Wilson and McNaughton 1994) gave the mechanism frame [a02].

**Wagner 2004: active systems restructuring.** Theory: sleep reactivates new memories and at the same time changes their structure, so implicit knowledge becomes explicit [a02]. Three details matter.
- Training before sleep was required. With no prior training, sleep and day wake both gave 5/20 (25%); chi2=7.07, p=.029 against the trained sleep group [b02].
- Later solvers sped up little across sleep (29.4 +/- 27.2 ms) and non-solvers a lot (206.4 +/- 35.1 ms); F(1,20)=16.35 [b03]. Slowing was read as a sign of task analysis.
- The mechanism was inferred, not measured. No sleep-stage analysis is in the abstract [a02].

**The Born network follow-ups.**
- Yordanova 2008: half of subjects show implicit knowledge before sleep. Of those, about half became explicit after early-night (slow-wave rich) sleep, more than after late-night (REM rich) sleep [a06].
- Verleger 2013 review: early night 9/29 (31%) vs late night 5/26 (19%); not significantly above the 20-25% wake base rate [a05, d01, d16].
- Yordanova 2010: 8/25 (32%) vs 5/23 (21.7%), chi2(1)=0.6, p=.4. Solvers alone showed higher RT variability after sleep, F(1,44)=9.4, p=.005 [a07, a22].
- Kirov 2015: in a serial reaction time task, switching between NREM and REM and between light and slow-wave sleep predicted explicit awareness (N=53, correlational) [b14].

**Who finds the rule anyway.** About 20-25% find it spontaneously. In Lang 2006 (via Verleger 2013), 6 of 26 (23%) did, and their block-1 EEG already differed. An easier NRT variant gave about 50% with no initial differences [a04].

**Rival accounts.**
- Strengthening, not restructuring (Schonauer 2018, Landmann 2016) [a15, a23].
- Spreading activation, REM priming (Cai 2009) [a13].
- Quiet wake (Craig 2018) [a11].
- Interference reduction (Sio 2013 discussion) [b17].
- Task-number interference. Studies with 10 or more problems found nothing (Brodt 2018, Schonauer 2018). Positive studies used 1 to 6 problems [d10].

**Computational theory.**
- Lewis, Knoblich and Poe 2018: NREM replay abstracts rules, REM replay builds novel associations, and cycling the two restructures knowledge. A proposed model with no data [a18].
- Hoel 2020, overfitted brain: dreams act as noise injection against overfitting. A theory with no data [c18].
- Lowe et al. 2023/24: small networks trained by gradual descent show human-like abrupt insight, only in some runs. It needs regularised gating plus gradient noise, which builds "silent knowledge" before the switch. Sleep is not mentioned [c17].
- Haber and Tononi 2026: theory that finite-capacity learners must pay a plasticity cost, that sleep is that price, and that selection beats instruction-based consolidation as stores grow [c12, d13].

**Sleep onset (2021 onward).** Lacaux 2021 put people in a 20 min rest holding an object (Edison's method). The few who reached brief N1 found the NRT rule at a high rate [a12]. Horowitz 2023 (Dormio device) extended this to theme incubation and creativity [a21, b18]. Lowe 2025 then reversed the stage story with N2 [b04].

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Sleep raises NRT rule discovery | Sleep 13/22 (59%) vs 5/22 (23%) in each wake group; no-incubation controls 5/20 each; global chi2=10.2, df=4, p=.03 (3-group test reported as chi2=8.54, p=.014, unverified) | Wagner 2004 [a03, b01] | Single lab; confirmed via the authors' review |
| Needs prior training | Sleep 5/20 (25%) = wake 5/20 (25%) with no training; chi2=7.07, p=.029 vs trained sleepers | Wagner 2004 [b02] | Single source |
| Half-night sleep is partial | Early night 9/29 (31%) vs late 5/26 (19%); 8/25 vs 5/23, chi2=0.6, p=.4 | Yordanova 2008/2010 [a05, a07, d16] | Not significant; same lab |
| Related lab replication, game problem | Sleep 13/21 (61.9%) vs wake 5/21 (23.8%), chi2=6.22, p=.013, phi=.39; SWS minutes in solvers 96.9 vs 67.1, d=1.19 | Beijamini 2021 [d02] | Born-linked author; one problem |
| Cueing in that game adds nothing | SWS cue 10/18 (55.6%), REM cue 11/19 (57.9%), wake cue 12/21 (57.1%); p=.99 | Beijamini 2021 Exp 2 [d02] | Lacks a no-cue sleep control |
| Cueing unsolved puzzles | Cued 31.7% vs uncued 20.5%; t(56)=3.22, p=.002, dz=0.47, N=57; not preregistered | Sanders 2019 [d03, d04] | Single source; no direct replication |
| REM cueing in lucid dreamers | Overall null, N=20; dreamed puzzles solved 17% to 42% (post hoc) | Konkoly 2026 [b19, d05] | Contested |
| Sleep onset N1 effect | N1 20/24 (83.3%), wake 15/49 (30.6%), N2 2/14 (14.3%); N1 vs wake and N1 vs N2 p<.001; wake vs N2 p=.32; N1 mean 1.35 min; N=103, 16 early solvers excluded | Lacaux 2021 [a12, b06] | Self-selected groups; contradicted by Lowe |
| N2 nap effect, perceptual task | N2 24/28 (85.7%), N1 14/22 (63.6%), wake 10/18 (55.5%); N1 vs wake p=.75; no-delay baseline 49.5% (49/99) vs nap 70.6% (48/68), p=.007; 68 of 90 analysed; preregistered | Lowe 2025 [b04, b30] | Different task; heavy exclusions; not randomised to condition |
| Quiet wake helps NRT | 10 min rest more than doubled discovery vs a perceptual task | Craig 2018 [a11] | n not read; active-task control |
| REM nap helps primed RAT items | REM about +40% on primed items, p=.04 (0.047); repeated p=.67; new p=.261; N=77 (REM 28, NREM 12, rest 37) | Cai 2009 [a13, b09] | Groups sorted by physiology; borderline p |
| Difficulty gate | Sleep helped hard RAT items only; 61 people in three groups | Sio 2013 [a14, b17] | Abstract and snippet; not replicated by Landmann 2016 |
| Failure on classical insight and magic | N=77; magic tricks: sleep F=0.047, p=.829; incubation F=0.008, p=.930; solution rates 35.9-43.5% across the 4 cells; REM vs no REM 20.6% vs 19.8% | Schonauer 2018 [a09, b11, c02] | Established null; effect under 1% variance, N over 750 needed |
| Break helps riddles, sleep adds nothing | N=62; riddles, change detection, anagrams | Brodt 2018 [a08, b10] | Abstract only |
| Strengthening, not reorganising | CRA, N=60; sleep sped attempted items, not newly solved ones | Landmann 2016 [a15] | Single source |
| Older adults get no gain | Young benefit from pre-sleep implicit knowledge; old do not | Debarnot 2017 [a10] | Abstract only |
| Ill-defined problems, nap | Sleep N=19 vs wake N=20, all p>0.13 (originality 3.2 vs 2.4, p=.133) | PMC7161088 [b13] | Null, underpowered |
| Sleep loss does not hurt insight | 2 h time in bed: DAT interaction F(1,25)=1.50, p=.231, BF 0.197; N=27 men | PMC13366970 [b20] | Weak insight measure |
| Vote count over about 67 studies | Explicit effect: temporal tasks 14/30, stationary 0/9; overnight 33/53, nap 13/15; NRT 3/4; TMR 7/8; 9 of 14 explicit-effect studies linked to NREM, 0 to REM alone | Lerner and Gluck 2019 [b07, b08] | Vote count, no effect sizes |
| Wake reactivation fails | N=69; reactivation plus interference -6.02 +/- 2.84 points (p=.049) | Barsky 2025 [d11] | Weather prediction task |
| Sleep-onset theme incubation | N=49; theme in 70.3% of dream reports (vs 1.4%); interaction F=4.08, p=.049 | Horowitz 2023 [b18] | Creativity measures, not insight |
| LLM: sleep-time compute | About 5x less test-time compute at equal accuracy; up to +13% (Stateful GSM-Symbolic), +18% (Stateful AIME, 60 questions); 2.5x lower cost per query at 10 queries per context | Lin 2025 [a25, c05, c06] | Single source; opened |
| LLM: corrupted replay | 30 runs; 40% detail swaps: recall 76% to 60%; altered-detail questions 40% vs 75% correct; random text 0 +/- 2 | Zou 2026 [a26, b23] | Single author, Claude Opus 5.5 |
| LLM: aha shifts are rare | Pooled shift rate 6.31%; Qwen2.5-1.5B 2.57% vs 16.44% correct (N=723,200); forced reconsideration +8.41 pp on math, +0.45 pp crosswords | d'Aliberti and Ribeiro 2026 [c21, d09] | Opened; internal inconsistencies |

## 4. Mechanisms and models

Each item says what to build, in terms an engineer can implement. Human mechanisms are hypotheses; only the LLM items are measured.

**4.1 Two-stage consolidation (active systems).** New experience goes to a fast store. Offline, replay passes it to a slow store and changes its structure. Implementation: keep an episode log (fast). After a run, a separate pass reads the log and writes rules or lessons into a compact store (slow). The structure change is the pass's output form (a rule, not a transcript). Humans need prior training before sleep [b02]; the agent needs prior attempts in the log.

**4.2 Implicit-to-explicit transition.** Humans who sped up before sleep (implicit knowledge) were the ones who gained explicit rule knowledge [a06, a07]. Implementation: before any offline pass, probe cheaply for partial knowledge, for example whether late attempts got faster or shorter. Only run the pass when the probe is positive. Untested for LLMs.

**4.3 Replay then recombine (NREM then REM).** Lewis 2018 and Robinson 2022 give the loop [a18, c19]. Step A, replay: re-run stored cases, abstract a rule, down-weight details. Step B, recombine: pair elements from different cases and ask what pairing predicts. Cycle A-B a fixed number of times. The Robinson result: intermediate downscaling gave the highest accuracy in a continual-learning network; strong downscaling protected old tasks and slowed new ones [c19]. Stage-order claims are contested (section 5), so test A, B and A+B separately.

**4.4 Sleep-time compute (the measured LLM design).** Lin 2025: before any question, the model reasons over the context and rewrites it with a rethink tool [c05].
- Run offline on the context; store the rewritten context.
- At query time, answer from the rewritten context with a small budget.
- Reported: 5x less test-time compute at equal accuracy; gap widens as queries become more predictable (five predictability bins by Llama2-70B base log-probability); on SWE-Features sleep-time compute wins only at low budgets (about 3000-5000 tokens per question), and standard scaling wins at high budgets [d06].
- Caveat: predictability is confounded with simplicity. Nothing here tests restructuring.

**4.5 Targeted memory reactivation (TMR).** A cue linked to an item at learning is replayed in sleep [a17, d03]. The agent analogue is to tag unsolved problems and re-present only their key cue in the offline pass. Human cueing evidence is weak outside Sanders [d02, d05]. For agents, the control is plain retry.

**4.6 Noise and the overfitted brain.** Hoel's idea predicts that corrupted replay helps generalisation [c18]. The only agent test found that plausible corrupted details lower recall and obvious noise is filtered out; none of 30 runs helped [a26]. The authors note a pretrained model recognises corruption, so the test is not fair to the hypothesis.

**4.7 Dedup as consolidation.** The one consolidation operation with LLM measurements is merging and forgetting: store -58%, retention precision 97.2%, LongMemEval M-tier 70.1% vs 71.2% raw [d12]. Xie 2026 on a tiny 4-layer model: 99.5% at interference depth 5, 97.0% at depth 10, five cache baselines all below 18% [c07]. Kyrkewood 2026: compressing chat history beat truncation but dropped dates; a one-sentence prompt change raised kept temporal expressions from 3.05% to 62.39% [c11].

**4.8 Architecture-level offline passes (not scaffold-transferable).** Lee et al. 2026 run N offline recurrent passes into fast weights, then clear the KV cache. On GSM-Infinite with Ouro 1.4B: N=1 vs N=4 accuracy op2 0.678 vs 0.842, op4 0.768 vs 0.923, op6 0.281 vs 0.530, op8 0.124 vs 0.230; harder items gain more [d07, d08]. No matched online-compute control.

**4.9 Spectral slope marker.** In Lowe 2025, a steeper aperiodic EEG slope predicted insight beyond stage (exploratory) [b05]. Possible agent analogue: a measure of how compressed or regularised the stored representation is. Pure speculation.

## 5. What holds up

**Holds up (with caveats).**
- The original contrast, 59% vs 23%, is correctly reported in the authors' own review [a03].
- Sleep or nap beats wake on hidden-rule tasks in roughly half of studies; the effect needs prior training [b28, b07].
- A related-lab game replication gave 61.9% vs 23.8% [d02].
- A preregistered nap study found higher insight after N2 than the no-delay baseline [b04].
- Temporal-rule tasks benefit; stationary-rule tasks do not (14/30 vs 0/9, vote count) [b07].

**Fails or null.**
- Classical insight problems and magic tricks, N=77 [a09].
- Riddles, change detection and anagrams: break helps riddles only, sleep adds nothing [a08].
- Ill-defined problems after a nap [b13].
- Sleep deprivation does not clearly harm insight [b20].
- REM cueing overall, N=20 [b19]. SWS/REM/wake cueing in a game, p=.99 [d02].
- Strengthening, not reorganisation, in the CRA [a15].

**Moderators.**
- Number of problems: 10 or more problems erase the effect (interference); 1-6 show it [d10].
- Baseline room: wake groups range from 23% to 55.5%, and the gain depends on headroom [a12, b04, b30].
- Instruction: telling people rules may exist improves detection with or without sleep [b08, b29].
- Age: older adults show no NRT gain [a10].
- Difficulty: hard RAT items benefit, easy do not [a14].
- Prior implicit knowledge: needed for the sleep gain [a06, a10].

**Stage story: contradictory.**
- N1 helps, N2 hurts: Lacaux (N2 14.3%) [a12].
- N2 helps, N1 does not: Lowe (N2 85.7%, N1 63.6%) [b04].
- Early-night SWS: Yordanova, not significant alone [a05, a07].
- REM: Cai 2009 for primed items [a13]; Walker 2002 anagrams [a19].
- Vote count: 9 of 14 explicit-effect studies linked to NREM, none to REM alone [b07].
- Caveat: Lowe is a perceptual task, not an NRT, so the two are not strictly comparable [critique].
- Conclusion: no stable stage story, so do not hard-code a stage order.

**Quiet wake as a rival.** Craig 2018: 10 min of quiet wake doubled NRT insight against a perceptual task [a11]. In Lacaux, even wake solvers found the rule late (Eureka after about 94 trials, about 30 min) [a24]. In humans, a low-load pause may do part of the work.

**Replication status.**
- No preregistered replication of the NRT effect with N above 100 per cell [d01, d16].
- No pooled effect size. Lerner and Gluck is a vote count.
- Independent replications are mixed to null: Debarnot partial, Landmann null, Schonauer null.
- Open data inconsistency: the half-night counts 9/29 vs 5/26 [d16] and 8/25 vs 5/23 [a07] are from different papers or sub-samples, unreconciled.

**Interventions that worked.** Full night or nap after training on a hidden-rule task. N1 or N2 nap on some tasks. Cueing unsolved puzzles (one study). Dream-onset theme incubation (creativity measures).

**Interventions that did not work.** Sleep before any training. Sleep with many problems at once. Wake reactivation alone. Cueing in the game study. REM cueing overall. Sleep deprivation as a test.

## 6. Language models

**Direct tests of sleep-versus-wake insight: none.** About 12 arXiv queries plus a sweep of 161 listing hits found no LLM run on the NRT or on any sleep-versus-wake insight paradigm [c28, d15]. No study ran an offline pass on a hidden-rule task at matched tokens with an idle control. None tested a rules-may-exist instruction, partial prior knowledge as a prerequisite, or noise with a weak rewriter [d15].

**Best-measured analogue: sleep-time compute (Lin 2025).** Models: GPT-4o-mini and GPT-4o on Stateful GSM-Symbolic (P1 5,000, P2 2,500 examples); o1, o3-mini, Claude 3.7 Sonnet thinking and R1 on Stateful AIME (60 problems) [c05]. Results:
- About 5x less test-time compute at equal accuracy.
- Up to +13% (GSM-Symbolic) and +18% (AIME) with more offline compute.
- 2.5x lower cost per query at 10 queries per context.
- SWE case: 33 PRs, about 1.5x fewer tokens at low budget [c05, d06].
- Gain grows with query predictability; at high budgets standard test-time compute is better on SWE-Features.
- It is precomputation, not insight. Whether it helps when the task needs a new representation is untested.

**Replay corruption (Zou 2026).** Claude Opus 5.5, 10 simulated days of LongMemEval, 30 runs. Corruption of 5, 10, 20, 40% of turns. Detail swaps at 40% cut recall from 76% to 60%; random text had no effect (0 +/- 2) because the model dropped it. Multi-session recall with a clean rewrite was 71 +/- 7; detail corruption multi-session fell to 67, 61, 59, 45% [a26, critique]. Noise never helped.

**Spontaneous aha in reasoning (d'Aliberti and Ribeiro 2026).** Over 1M traces, shifts are rare (6.31% pooled; formal Aha 1.79%) and usually lower accuracy: Qwen2.5-1.5B 2.57% vs 16.44% (N=723,200). On math, shifted vs non-shifted: R1 0.204 vs 0.543, GPT-4o 0.338 vs 0.658, Qwen2.5-7B 0.282 vs 0.661, Llama3.1-8B 0.282 vs 0.457. Crosswords were the exception: shifted traces 0.201 vs 0.096 [c21, d09]. A forced "Wait, we need to reconsider" second pass gave +8.41 pp on math (0.3221 to 0.4062), +0.45 pp on crosswords, +0.01 pp on Rush Hour. Qwen-7B +5.97 pp; Llama-8B -4.19 pp [c21]. Note the correct authors (not Zhang) [d09]. This fits SCHEMA G1: revision on a signal, not by default.

**Process-level aha.** AhaPro (11 models, rebus puzzles): models often find a better state and fail to adopt it, or detect a conflict without fixing it; earlier context blocks revision [c22]. The Reasoning Theater listing says probes read the answer long before the chain of thought shows it; probe-guided early exit cuts tokens up to 80% (MMLU) and 30% (GPQA-Diamond) [c23, M].

**Creative and lateral benchmarks.** CresOWLve: 2,061 puzzles; models recall facts but fail to connect them; creative questions score up to 17% lower than factual ones [c24]. Puzzling-Bench listing: best 74.8% on a shared 255 set, oracle 91% [c25, M]. These show the gap an offline step would need to close; none adds a sleep step.

**Sleep-inspired memory systems (mostly engineering).**
- Dedup memory (Kerestecioglu 2026): see 4.7 [d12].
- KV-cache sleep micro-cycles (Xie 2026): 4-layer toy [c07].
- LatentEvolve: up to +13.33% over LatentSeek and TTRL across 8 benchmarks, 5 backbones [c10].
- Behrouz 2026 Sleep paradigm: reported to beat SFT and GRPO; training-based; one table about 80% [a27, c09].
- Discovery by Dreaming: Llama-8B cross-domain delta +5.64 +/- 2.31 only at LoRA rank 256 (r=128 +1.17 +/- 3.06); 70B/72B -0.72 and -0.92; Mistral -4.29; the authors retract part of the claim [b22].
- SCM 90.9% less noise, LightMem, Sleep-Time Training, ReMIND: listing only [c13-c16, b25, b26].
- Park 2023 generative agents: reflections matter in ablations [c20].
- Haber and Tononi 2026: theory only [c12].

**Net.** LLM evidence supports three things: precompute over stored context saves tokens when queries are predictable; dedup and compression are the safest consolidation operations; spontaneous or noisy revision does not help. It says nothing yet on whether an offline pass produces insight.

## 7. What our agent should take

Status marks: [E] established, [S] single-source, [C] contested.

### Add now (established)

1. **Do not add sleep-style incubation by delay or distraction to riddle-type problems.** Part: confirms SCHEMA 4b. [E] K06, K13. Evidence a08, a09, b13, b20.
2. **Revise on signal, not by default.** Spontaneous aha shifts in LLM traces hurt (6.31% rate, lower accuracy) except on crosswords. Part: G1, G2. [E] K17. Evidence c21, d09.
3. **No noise injection into replay or memory rewrite.** Part: memory (section 5 of SCHEMA). [S] K15 (one agent study, strong sign). Evidence a26, b23. Treat as "do not add" until another source appears.
4. **Condition any consolidation benefit on prior exposure and difficulty.** Run offline passes only on a problem class that has prior attempts logged, and weight them to hard or stuck items. Part: S0 gate, G12. [E] on the human side for the difficulty and age moderators (K09); [S] for prior training (K02). Evidence a14, b02, b08, b30.
5. **Dedup and merge is the safe consolidation operation for memory.** Part: memory (Lessons, Class record). [S] K22. Evidence d12, c07, c11. Include a "keep dates and exact values" rule, since compression dropped them (c11).

### Test first

1. **Sleep-time pass over stored context before the query.** Part: memory plus S2. [S] K14, K20. Evidence a25, c05, d06. Test U1.
2. **Offline pass on a hidden-rule task versus an idle control.** Part: S6 or a between-problem step. [S] K01, K23. Evidence a03, d15. Test U2.
3. **Replay-only vs recombine-only vs both.** Part: O6/O7 inside an offline pass. [C] K04, K18, K22. Evidence a18, c19, d11. Test U3.
4. **Cue-tagged unsolved problems vs plain retry.** Part: S6, memory. [C] K11. Evidence a17, d02, d03. Test U7.
5. **Rules-may-exist instruction removes the offline gain?** Part: S1. [E] in humans (K09), untested in LLMs. Evidence b08, b29. Test U5.
6. **Partial-knowledge probe gates the pass.** Part: S0/S6. [S] K03. Evidence a06, a10. Test U8.
7. **Quiet pause (low-load) versus structured rethink.** Part: S6. [S] K08. Evidence a11, a24. Test U6.
8. **Forced reconsideration versus no revision at impasse.** Part: S5/S6. [E] on math (K17); no insight test. Evidence c21, d09. Test U10.
9. **Predictability binning of tasks.** Part: S0. [E] K20. Evidence d06. Test U4.
10. **Theme seeding before an offline generation step.** Part: O. [S] K12. Evidence a21, b18. Test U12.

Do not adopt a sleep-stage order (NREM then REM). The stage story is contradictory [C] K04, K05.

## 8. Concrete tests on our bench

All arms get equal total tokens, counting the offline pass. Use at least 3 seeds. Set a plain baseline per class (G7). Ids match UNKNOWNS.md.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| U1 sleep-time pass | Multi-query items over one shared context; bin by predictability | (a) plain test-time reasoning; (b) offline pass then small query budget; (c) plain with the same total tokens spent on more samples | Accuracy at equal total tokens, per predictability bin | Gain for predictable bins, none for unpredictable ones; small or reversed at high budget |
| U2 hidden rule | NRT-like items: sequences with a hidden shortcut; tune so baseline is near 25% | (a) no pass; (b) idle pass (filler tokens of equal length); (c) offline rethink over the logged attempts | Share finding the shortcut; trials to discovery | Rethink above idle by 15 points or more if the analogy holds; most likely small |
| U3 operation split | Same hidden-rule items plus ARC-style items | (a) replay (abstract a rule) only; (b) recombine (cross-case mix) only; (c) both, cycled twice; (d) idle | Same as U2 | Replay helps rule items; recombine helps analogy items; unknown |
| U4 predictability | All items | Rank by base-model log-probability of question given context | Offline gain per bin | Gain increases with predictability |
| U5 instruction | Same as U2 | (a) neutral; (b) "a hidden rule may exist" in the prompt; each with and without the offline pass | Offline gain in each | Offline gain shrinks or vanishes under (b) |
| U6 pause | Impasse items | (a) structured rethink; (b) low-load pause (summary only); (c) none | Solve rate | Pause explains part of the gain, as in Craig 2018 |
| U7 cue-tagging | Items unsolved after the first attempt | (a) plain retry; (b) retry with a one-line cue retrieved from the earlier attempt; (c) cue plus offline pass | Next-attempt solve rate, tagged vs untagged items in one run | About 10 points if human 31.7% vs 20.5% transfers; doubtful |
| U8 partial-knowledge gate | Logged attempts with speed-up or shorter solutions | (a) always run pass; (b) pass only when probe shows partial knowledge; (c) never | Accuracy per token | (b) matches (a) at lower cost |
| U10 forced reconsideration | Math, crosswords, hidden-rule | (a) none; (b) forced "reconsider" pass; (c) spontaneous only | pp change per domain | +8 pp math; near 0 on search-like tasks |
| U12 theme seeding | Open generation | (a) none; (b) named theme seeded before offline generation | Semantic distance of outputs; execution-based novelty (G8) | Larger distance; no quality gain unless executed |

Run classical riddle items as a negative control: the offline pass should not help (K06).

## 9. What does not transfer, and why

- **Physiology.** Slow waves, spindles, N1/N2/REM, EEG slope and neurochemistry have no counterpart in a prompt scaffold. Only the abstract operation (replay, recombine, downscale) transfers.
- **Memory decay.** Humans forget overnight, so consolidation fights loss. An LLM context does not decay. The benefit must come from restructuring, not retention.
- **Interference.** Studies with 10 or more problems found no sleep gain [d10]. An agent can isolate problems in separate contexts, so this boundary may not bind it.
- **Natural base rate.** Humans find the NRT rule spontaneously 20-25% of the time. LLM base rates on analogous items are unknown.
- **Training-based sleep papers** (Behrouz, Sleep-Time Training, Discovery by Dreaming, Lee 2026 fast weights) change weights or architecture. Our agent is scaffold only. Lee's rise with pass count has no matched online-compute control [d07].
- **Noise as a regulariser (Hoel).** Needs a learner that can be overfitted by its training data. A pretrained model filters noise [a26].
- **Dream content and cueing.** Lucid dreaming and dream incorporation have no analogue.
- **Group results from one lab with N=22 per cell.** Treat as a prior, not an effect size.

## 10. Open questions

1. Does an offline rethink raise rule discovery in an LLM agent at equal tokens versus idle? (No study.) [K23]
2. Is sleep-time compute's gain just predictability, or does it also help tasks that need restructuring? [d06]
3. What is the pooled human effect size with a preregistered replication above 100 per cell? (None.) [K19]
4. Which operation carries the benefit: replay, recombination or the pause? [K22]
5. Does cueing add anything beyond retry? Sanders 2019 has no direct replication; Beijamini and Konkoly are null.
6. Do rules-may-exist instructions remove the LLM offline gain, as in humans? [b29]
7. Does difficulty gate the gain in LLMs (Sio 2013)? Trained-architecture evidence only [d07].
8. Is partial pre-pass knowledge a prerequisite? [a06]
9. Does an offline pass change the rare spontaneous aha shifts? [d09]
10. Does noise ever help when a weaker or fine-tuned rewriter cannot filter it? [a26, d13]
11. Why do stage results conflict (Lacaux vs Lowe)? Task type, baseline (30.6% vs 55.5%) and exclusions (30 excluded for low accuracy, 15 pre-nap solvers) are candidates.
12. Unread sources: Wagner 2004 full text, Sio 2013, Lerner and Gluck 2019 details, several 2026 sleep-memory papers (listing only).

## 11. Sources

[V] opened; [M] snippet or listing only.

- [V] Wagner et al. 2004 Sleep inspires insight. https://www.nature.com/articles/nature02223 ; PDF https://pages.ucsd.edu/~achiba/SleepInsightWagnerNature04.pdf ; https://pubmed.ncbi.nlm.nih.gov/14737168/
- [V] Verleger et al. 2013 review. https://pmc.ncbi.nlm.nih.gov/articles/PMC3902672/
- [V] Yordanova et al. 2008. https://pubmed.ncbi.nlm.nih.gov/18626095/
- [V] Yordanova et al. 2010. https://pmc.ncbi.nlm.nih.gov/articles/PMC2829083/
- [V] Brodt et al. 2018. https://pubmed.ncbi.nlm.nih.gov/30113673/ ; https://doi.org/10.1093/sleep/zsy155
- [V] Schonauer et al. 2018. https://pmc.ncbi.nlm.nih.gov/articles/PMC5834438/
- [V] Debarnot et al. 2017. https://pubmed.ncbi.nlm.nih.gov/28219752/
- [V] Craig, Ottaway, Dewar 2018. https://pubmed.ncbi.nlm.nih.gov/30388441/
- [V] Lacaux et al. 2021. https://pmc.ncbi.nlm.nih.gov/articles/PMC8654287/ ; [M] https://www.science.org/doi/10.1126/sciadv.abj5866
- [V] Cai et al. 2009. https://pmc.ncbi.nlm.nih.gov/articles/PMC2700890/
- [V] Sio, Monaghan, Ormerod 2013. https://pubmed.ncbi.nlm.nih.gov/23055117/ ; [M] https://link.springer.com/article/10.3758/s13421-012-0256-7
- [V] Landmann et al. 2016. https://pubmed.ncbi.nlm.nih.gov/26518596/
- [V] Beijamini et al. 2021. https://pubmed.ncbi.nlm.nih.gov/33746720/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7965947/
- [V] Sanders et al. 2019. https://pubmed.ncbi.nlm.nih.gov/31603738/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6843748/ ; corrigendum https://pmc.ncbi.nlm.nih.gov/articles/PMC7492721/ ; [M] https://doi.org/10.1177/0956797619873344
- [V] Lewis, Knoblich, Poe 2018. https://pubmed.ncbi.nlm.nih.gov/29776467/ ; [M] https://europepmc.org/
- [V] Walker et al. 2002. https://pubmed.ncbi.nlm.nih.gov/12421655/
- [V] Ritter et al. 2012. https://pubmed.ncbi.nlm.nih.gov/22404078/
- [V] Horowitz et al. 2023. https://pubmed.ncbi.nlm.nih.gov/37188795/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10185495/
- [V] Lowe, Petzka, Tzegka, Schuck 2025. https://pmc.ncbi.nlm.nih.gov/articles/PMC12200826/
- [V] Kirov et al. 2015. https://www.frontiersin.org/articles/10.3389/fpsyg.2015.01354/pdf
- [V] Lerner and Gluck 2019. https://pmc.ncbi.nlm.nih.gov/articles/PMC6779511/
- [V] Ill-defined problem solving and napping 2020. https://pmc.ncbi.nlm.nih.gov/articles/PMC7161088/
- [V] Konkoly et al. 2026 (dream cueing). https://pmc.ncbi.nlm.nih.gov/articles/PMC12875123/
- [V] Partial sleep deprivation 2026. https://pmc.ncbi.nlm.nih.gov/articles/PMC13366970/
- [V] Barsky, Morgan, Stickgold 2025. https://pmc.ncbi.nlm.nih.gov/articles/PMC12199604/
- [V] Lin et al. 2025 Sleep-time compute. https://arxiv.org/abs/2504.13171 ; https://arxiv.org/html/2504.13171
- [V] Zou 2026 Can an LLM dream? https://arxiv.org/abs/2611.21648
- [V] Lee et al. 2026 Do language models need sleep? https://arxiv.org/abs/2605.26099
- [V] Behrouz et al. 2026. https://arxiv.org/abs/2606.03979
- [V] Xie 2026. https://arxiv.org/abs/2603.14517
- [V] Zhang et al. 2025 LatentEvolve. https://arxiv.org/abs/2509.24771
- [V] Kyrkewood 2026. https://arxiv.org/abs/2608.11775
- [V] Haber and Tononi 2026. https://arxiv.org/abs/2611.02216
- [V] Kerestecioglu et al. 2026. https://arxiv.org/abs/2605.08538
- [V] Liu et al. 2026 Sleep-Time Training. https://arxiv.org/abs/2611.39784
- [V] Discovery by Dreaming 2026. https://arxiv.org/html/2607.16256v1
- [V] d'Aliberti and Ribeiro 2026. https://arxiv.org/abs/2601.00514
- [V] AhaPro 2026. https://arxiv.org/abs/2611.31268
- [V] CresOWLve 2026. https://arxiv.org/abs/2604.03374
- [V] Lowe et al. 2023 abrupt insight in networks. https://arxiv.org/abs/2302.11351
- [V] Hoel 2020. https://arxiv.org/abs/2007.09560
- [V] Robinson et al. 2022. https://arxiv.org/abs/2209.05245
- [V] Park et al. 2023. https://arxiv.org/abs/2304.03442
- [M] SCM Sleep-Consolidated Memory 2026. https://arxiv.org/abs/2604.20943
- [M] ReMIND 2026. https://arxiv.org/pdf/2601.07121
- [M] LightMem 2025. https://arxiv.org/abs/2510.18866
- [M] Reasoning Theater 2026. https://arxiv.org/abs/2603.05488
- [M] Puzzling-Bench, SPLAT, BRAINTEASER listings. https://arxiv.org/search/?query=lateral+thinking+puzzles+LLM
- [V] arXiv search sweeps. https://arxiv.org/search/?query=sleep-time+compute&searchtype=all

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 4 established claims: 2 confirmed as written, 2 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **B04.06-K09** (reworded: the sources support less). Lerner and Gluck say awareness that regularities may exist raises detection both with and without sleep (weakening sleep's special role); they do not say it removes the sleep advantage. Corrected claim: Sleep benefit depends on task difficulty and age: hard RAT items benefit, easy do not (Sio 2013); older adults show no sleep gain in insight (NRT) (Debarnot 2017); telling people that hidden rules may exist raises detection with or without sleep, which weakens sleep's special role (Lerner and Gluck 2019).
- **B04.06-K13** (reworded: the sources support less). BF 0.197 (moderate null evidence) holds only for the divergent-thinking (DAT) group x day interaction; tangram insight BFs were 0.406 and 0.382 (inconclusive), and the sample was 27 young men on one partially deprived night. Corrected claim: Loss of sleep does not clearly harm insight: in 27 young men, one night of about 2 h time in bed changed no divergent thinking (DAT group x day BF 0.197, moderate support for no interaction) or tangram insight measure (BF 0.38-0.41, inconclusive), though sleepiness and vigilance worsened; and a polysomnography-monitored nap gave null results on ill-defined problems (N=39).
- **B04.06-K20** (now single-source: only one opened source, code check).
