# Verbalisation (rubber duck): deep document

*Subfield E09.10 of software debugging cognition. Built from evidence_a-d.jsonl (99 lines, about 45 distinct papers), claims.jsonl (K01 to K28) and critique.md in this folder. Evidence ids (a01, b12, d07 ...) point to those files. Claim ids K01 to K28 are written without the E09.10- prefix. Status tags: [E] established, [S] single-source, [C] contested.*

## 1. What it is

Rubber-duck debugging means explaining your code, line by line, to a listener who cannot answer. The idea comes from programmer folklore (Hunt and Thomas, The Pragmatic Programmer, 1999; a25, cited second-hand). The claim: putting the problem into words exposes the bug. Developers say the gain comes from preparing an explanation for someone with no context, which forces you to organise your thoughts (27 interviews, six named it effective, b11).

The folklore has one big gap. No study tests the duck claim with a control arm (duck against no duck, same person, same bug). The only controlled duck study compared listener types, not duck against silence, and found a null (Parreira 2023, N=90, a23). Everything else is interviews, tool papers without controls, or indirect evidence from four neighbouring literatures:

1. **Human verbalisation research.** Does talking while solving change performance? (think-aloud meta-analysis, verbal overshadowing, insight problems)
2. **Self-explanation research.** Does explaining material to yourself help learning? (Chi 1994 and the constraints reviews)
3. **LLM self-debugging.** The model explains its own code line by line, then repairs it (Self-Debug "rubber duck" prompt, LDB, print debugging, Reflexion).
4. **LLM chain of thought.** Does writing reasoning down help or hurt, and is the text honest?

For our agent the duck maps to one thing: a step where the model narrates or explains code or reasoning before it revises. The schema already has a one-line "name what is wrong, then fix" in S5, a "restate the task" in S1, and a ban on unstructured self-reflection in section 4b. The question is whether any explanation step earns its tokens (G7) beyond what 4b already allows.

Short answer from the evidence: **explanation without a real execution signal adds little or hurts; explanation anchored to a concrete failing output or runtime value adds a few points at most; explanation framed as "what does this code do" is harmful; human verbalisation harms vary by task type and shrink on replication.** The duck is mostly a human attention aid. For a model that writes its reasoning anyway, the transferable part is how and where the text is anchored.

## 2. History and theories in depth

**Folklore (1999).** Hunt and Thomas describe a programmer explaining code to a rubber duck on the desk. No data (a25).

**Think-aloud and verbal reports (Ericsson and Simon line).** Protocol analysis assumed that saying thoughts aloud does not change them. Fox, Ericsson and Best (2011, b01, b02) pooled 94 studies (about 3,500 people). Plain think-aloud had r = -0.03, null, and still null after controlling for visual against non-visual tasks. Instructions to describe or explain did change performance, and upward. All verbal reporting slowed work.

**Verbal overshadowing (Schooler).** Schooler and Engstler-Schooler (1990) found that describing a face in words hurt later recognition by about 25 points. Wilson and Schooler (1991, b07) found that analysing reasons for preferences lowered agreement with experts. Schooler, Ohlsson and Brooks (1993, a20) found talking aloud hurt insight problems but not logic problems. Lane and Schooler (2004, b06) found thinking aloud pushed people to surface matches in analogy retrieval. Schooler's account: language can crowd out non-verbal processing (faces, configural memory, spatial reasoning, insight strategies) (a19, b03). He also reports a decline effect: the harder he tries to replicate, the harder the harm is to find (a19, a16).

**Competing views.**
- *Fox et al.*: plain think-aloud is harmless; the excluded studies (two analogy experiments for "inadequate instructions", affective judgements) are the disputed ones (b03, b06).
- *Fleck and Weisberg (2004, a21)*: no think-aloud effect on the candle problem; N=52, low power.
- *Gilhooly et al. (2010, b05)*: verbalising hurts spatial more than verbal problems, but not insight more than non-insight. This splits the Schooler account into "spatial" (supported) and "insight" (not supported).
- *Diagnostic-feature account (Wilson et al. 2018, via b10)*: description harms only when it has few diagnostic features and many shared with distractors.
- *Criterion shift (Holdstock 2022, b09)*: describing makes people more cautious in choosing, so fewer picks, not worse memory.

**Self-explanation research (Chi 1994 onward).** Chi et al. (a13): 8th graders prompted to explain each line of a text gained about 32% against 22% (n=14 vs 10). The benefit sits mainly with students who produce many explanations. Rittle-Johnson and Loehr (2017, a12) review mixed and negative results: explanation steers attention to general rules, which helps transfer but hurts recall of details and exceptions (Williams and Lombrozo 2010, 2013; a26, a27); explaining your own wrong ideas can lower learning (Kuhn and Katz 2009; Siegler 1995).

**LLM era (2022 on).**
- Zero-shot CoT ("let's think step by step") lifted MultiArith 17.7 to 78.7 (Kojima 2022, a09).
- Self-Debug (Chen 2023) added a "rubber duck" prompt: the model explains its code line by line, then fixes it (a01 to a04).
- Faithfulness work (Turpin 2023, Lanham 2023, Chen 2025) showed the written reasoning often omits what drove the answer (a10, a11, b25).
- Self-correction critiques (Huang 2024, Kamoi 2024, Tyen 2024) showed models fail at finding errors, not at fixing them (b18, c14, c04).
- Liu et al. 2025 (a05 to a07) directly mapped the human verbalisation harms onto LLMs.
- 2026 papers test explanation against resampling and placebos (d10 to d13, d15) and against bug-aware framing (d14).

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Plain think-aloud does not change accuracy (humans) | r = -0.03, 94 studies, about 3,500 people | Fox 2011 (b01) | Established, abstract only |
| Instructions to explain or describe raised performance; all reporting slowed work | upward effect, size not in abstract | Fox 2011 (b02) | Established, abstract only |
| Candle problem: no think-aloud effect | 8/34 (23.5%) vs 5/18 (27.7%), chi2 = 0.113, p = .736; N=52 | Fleck and Weisberg 2004 (a21) | Null, low power |
| Verbal overshadowing, original | about -25% (Study 1), -22% (Study 4) | Schooler 1990 via a14 | Shrunk on replication |
| VO registered replication, describe right after event | -4.01% [-7.15, -0.87], 31 labs, I2 = 0% | Alogna 2014 (a14, b08) | Established |
| VO registered replication, 20 min delay before describing | -16.31% [-20.47, -12.14], 22 labs | Alogna 2014 (a14) | Established |
| VO 2,000-person replication | young 0.604 vs 0.44 correct ID; older 0.368 vs 0.20 | Holdstock 2022 (b09) | Established |
| VO earlier meta-analysis | about -12%, 29 comparisons, N=2018, signs of publication bias | Meissner and Brigham 2001 via a17 | Second-hand |
| Insight impairment from talking aloud, 2025 | 57% silent vs 13% verbal (insight); 30% vs 80% (non-insight); N=120 | J. Intelligence 2025 (a22) | Contested; one problem per type |
| Verbalising hurts spatial more than verbal tasks | significant interaction, N=40 vs 40, 8 items per cell | Gilhooly 2010 (b05) | Established; no insight interaction |
| Prompted self-explanation, text learning | gain 32% vs 22% (n=14, 10); hard Qs +22.6% vs +12.5%, t(22)=2.64 | Chi 1994 (a13) | Conditional |
| Zero-shot CoT | MultiArith 17.7 to 78.7 | Kojima 2022 (a09) | Established |
| CoT gains by class | symbolic +14.2, math +12.3, logic +6.9; other 56.8 vs 56.1 | Sprague 2025 (a08, b22) | Established |
| CoT harm: artificial grammar | GPT-4o 87.5 to 64.4 (-23.1); Claude 3 Opus 70.7 to 62.7; Claude 3.5 Sonnet 65.9 to 67.7 (no drop) | Liu 2025 (a05) | Single-source |
| CoT harm: face description (VLMs) | GPT-4o 64.0 to 51.2; Gemini 1.5 Pro 66.0 to 54.6; Claude 3 Opus 44.0 to 29.6; Claude 3.5 Sonnet 97.8 to 94.8 | Liu 2025 (a06) | Single-source |
| CoT harm: rule plus exceptions | GPT-4o 2.9 rounds direct vs 12.5 CoT (+331%); Claude 3.5 Sonnet 2.3 vs 6.4 | Liu 2025 (a06) | Single-source |
| CoT lowers instruction following | 13 of 14 models; Llama3-8B 75.2 to 59.0 | Li 2025 (b27) | Established |
| Longer reasoning plus distractors | R1 70% to 30% with five distractors | Gema 2025 (b26) | Established (built-to-fail tasks) |
| Self-Debug Spider, no tests: explanation vs simple feedback | Codex 81.3 / 81.3 / 84.1 (none / simple / +Expl); GPT-3.5, GPT-4, StarCoder 0 to +0.2 | Chen 2023 (a02, b12) | Established, model-dependent |
| Self-Debug MBPP without tests | Codex 61.4 / 57.6 / 64.4 / 66.2 (none / simple / +Expl / +Trace); GPT-3.5, GPT-4 +0 | Chen 2023 (a03, b13) | Established |
| Self-Debug with unit tests, explanation on top | TransCoder GPT-4 88.8 to 90.4; MBPP Codex 69.4 to 69.8 (UT+Trace 70.8); MBPP GPT-4 80.6 to 80.4 | Chen 2023 (a02, b14) | Established null |
| Self-Debug sample efficiency | 8 samples + one debug turn beat 32 plain samples (Spider, Codex) | Chen 2023 (a04) | Contested |
| Self-Debug difficulty split | easy 90.7 to 92.3; extra hard 63.9 to 72.9 | Chen 2023 (b15) | Contested |
| LDB trace vs explanation, GPT-3.5 HumanEval | 73.8 plain; SD+Expl 81.1; SD+Trace 80.5; LDB 82.9. StarCoder 39.0 / 38.4 / 39.0 / 39.6 | Zhong 2024 (b16, c07) | Established |
| Self-repair, GPT-4 own vs human feedback | overall 33.30% vs 52.60%; competition 3.67% vs 14.67%; interview 19.33% vs 45.67% | Olausson 2024 (b17, c05) | Established |
| Self-repair at equal sample budget | normalised repair gain about 0.92 to 1.06 | Olausson 2024 (c26) | Contested |
| Mistake finding vs mistake fixing | GPT-4 mistake finding 52.87 best; with oracle location gains up to +43.92 | Tyen 2024 (c04) | Established |
| Self-correction with no outside signal | GPT-3.5 CommonSenseQA 75.8 to 38.1; GPT-4 GSM8K 95.5 to 89.0 after 3 rounds | Huang 2024 (b18, c03) | Established |
| Print debugging (GPT-4, Leetcode) easy/medium/hard | none 76.5/15.3/5.0; test feedback 85.6/25.6/5.0; duck 90.2/23.1/5.0; print 91.7/41.0/5.0 (medium N=39) | Hu 2024 (d01) | Single-source |
| Print debugging ablation (medium) | test-case explanation only 35.9; log explanation only 35.9; both 41.0 | Hu 2024 (d02) | Single-source |
| SQLFixAgent duck reviewer removed (BIRD dev) | all 58.67 to 58.15; challenging 38.89 to 39.58 | Cen 2024 (d03) | Single-source, cumulative ablation |
| Generic explain-first vs bug-aware, 8 models, no tests | direct 52.4; neutral summary 37.8 (-14.6); error-aware 57.4 (+5.0) | Twist and Zhang (d14) | Established with d06 |
| CoT before repair lowers repair | -7.8 points average on HumanEvalFix-Plus; DeepSeek Coder 57.3 to 30.5 | Ni 2024 (d06) | Single-source |
| Explanation + tests on 2025 models, gain R0 to R2 | Llama 3.3 70B: CoT +12.2, explain-then-fix +11.0, minimal +6.7; Llama 3.1 8B +11.6 / +10.4 / +9.8 | Arimbur 2026 (d12) | Single-source, no CIs |
| Resampling vs self-repair, 1.5B, MBPP+ | resample 0.749 (63k tokens); placebo 0.688; feedback 0.688 (129k); reflect 0.688 (345k) | Verma 2026 (d10) | Single-source |
| Same, 3B / 7B | 3B resample 0.778, reflect 0.743 (284k); 7B resample 0.820, reflect 0.828 (122k) | Verma 2026 (d10) | Single-source |
| Runtime trace vs content-free placebo, 0.5B-1.5B | code+facts and blind resampling both +18 net unlocks; trace tied placebo | Can 2026 (d11) | Single-source |
| Self-repair vs resampling, 8B to 70B | Llama 3.3 70B 93.3 (112K tokens) vs 90.9 (231K); Qwen3 32B 92.7 (102K) vs 92.7 (223K); 8B 76.8 vs 79.9 | Arimbur 2026 (d13) | Single-source |
| Model's own bug explanation quality, 104 MBPP repairs | PaLM 2-L: 27 correct / 24 partial / 53 incorrect; with NExT 48 / 24 / 32 | Ni 2024 (d07) | Single-source |
| Fluent explanation is not a fix | N=103; LLM error messages rated clearer; fix rate and time not significant | Moraru 2026 (d17) | Established with d15 |
| Robot code repair: failure-specific content no benefit | feedback 85.3% vs resampling 68.3% (+17.1, CI 9.9 to 24.2); matching the failure label no detected benefit | Aphale 2026 (d15) | Single-source |
| Forbidding test runs in SWE-bench agents | gap 1.25 points (not significant), 3,000 attempts; saves 56 to 62% tokens | Lin 2026 (c19) | Contested vs Self-Debug |
| CoT faithfulness, reasoning models | hint revealed 25% (Claude 3.7 Sonnet), 39% (R1); RL plateaus 28% MMLU, 20% GPQA | Chen 2025 (b25) | Established |
| Biasing features cut accuracy without being cited | up to 36% | Turpin 2023 (a10) | Established |
| Robot listener vs plain duck | F(2,84) = 0.21, p = .81 on correct answers; N=90 | Parreira 2023 (a23) | Single-source null |
| Teach-to-learn novice tool (LLM plays student) | N=19, +11.7% pre-post (p=.033), no control | Ma 2024 (c15) | Single-source, no control |
| Humans asking AI for explanations kept more knowledge | AI group quiz 15.4% lower (d=0.738); conceptual inquiry 65%, delegation 39% | Shen and Tamkin 2026 (d16) | Single-source, adjacent |
| SemCoder monologue (fine-tuned 6.7B) | CRUXEval-I 61.8 vs few-shot CoT 39.5 | Ding 2024 (d04) | Single-source, training not prompting |

## 4. Mechanisms and models

Each mechanism is written so it can be coded as a step or a switch.

**M1. Anchoring beats free narration.** An explanation helps only when it is tied to an observable: a failing test line, a printed value, a stated expected-versus-actual. Print debugging asked the model to explain the failed test case and the printed log, then state the inconsistency. Dropping either explanation lowered medium accuracy from 41.0 to 35.9 (d02). Free "what does this code do" summaries lowered repair by about 15 points (d14). How to code: the revise prompt receives `failing_input, expected, actual, trace_lines` from code; the model must output `inconsistency: <one line citing a shown value>` before the patch. Reject the explanation if it cites a value not in the shown output (see M5).

**M2. Framing decides sign.** Same explanation budget, different frame: neutral summary 37.8 vs direct 52.4 vs error-aware 57.4 (d14). A summary that assumes the code is correct anchors the model on the code's intent and hides the bug. Anchoring on one's own failed code cost 6.1 points at 1.5B (p=0.006, d10). How to code: the only allowed explain prompt is "list the 1 to 3 places where this code could be wrong for the failing input", never "what does this code do".

**M3. Execution signal carries the gain; text carries a little.** Order of gains in Self-Debug and LDB: tests > trace > explanation > simple feedback (a02, a03, b16). With tests present, extra explanation adds under 2 points (b14). In agents, forbidding test runs cost only 1.25 points (c19), so the claim holds mainly for single-function tasks. How to code: if any check exists, run it first; use explanation only on the residue.

**M4. Executor strength moderates.** Small models (0.5B to 3B): blind resampling beats self-repair and verbal reflection, which cost 2.5 to 5.5 times the tokens (d10, d11). 8B to 70B instruct: self-repair matches or beats resampling at 11 to 54% fewer tokens (d13). How to code: the S0 gate includes the model's own measured repair rate, not a fixed rule.

**M5. Fluency is not accuracy.** Model bug explanations were right about a quarter to a half of the time at the 2023 PaLM 2 level (27 / 24 / 53 of 104, d07). Reasoning models name a planted hint 25 to 39% of the time (b25). LLM-rewritten error messages looked clearer but did not speed fixes (d17). This is guardrail G10. How to code: never branch on whether the explanation sounds right; branch on what the code run shows.

**M6. Location is the bottleneck, not the fix.** Models fix well once given the location (oracle location up to +43.92 on arithmetic; GPT-4 repair 33.3% own vs 52.6% human feedback). The duck's value, if any, is a locating step. This is why a code-located failing line (G2) beats a model-written story. How to code: code produces the location (diff of expected vs actual, failing assertion line, coverage of the failing run), passes it in, and the model only writes the fix.

**M7. Attention steering (human).** Explaining makes people look for general, easy-to-state patterns. Gain: transfer in rule-governed tasks. Cost: worse recall of exceptions and surface detail (a12, a26, a27, b07). For a model: a "state the rule" step may help S2 on rule-finding tasks and hurt on rule-plus-exception tasks (GPT-4o 2.9 to 12.5 rounds, a06). How to code: after the rule step, add a separate check that runs the rule on every example and lists mismatches.

**M8. Non-verbal process crowd-out.** For humans, verbalising hurts when the skill is non-verbal (faces, spatial, configural). The LLM version is partial: three of six human archetypes carried over (artificial grammar, faces, exceptions), three did not (logic, motor, preference aggregation) (a05 to a07). Reasoning models cannot switch CoT off, so the comparison is made on non-reasoning models. How to code: the S0 class table has a column "narration hurts", filled from our own data, default "unknown".

**M9. Decline effect.** First reports of a verbalisation harm are 1.5 to 6 times the replicated size (25% down to 4 to 16%). A step adopted on one study is likely adopted at an inflated effect. This is a rule for our process (G7), not a model mechanism.

**M10. Listener role.** A silent duck, and a robot with attentive behaviour, gave the same results on correct answers, questions, time and cognitive load (a23). Whether the listener must be context-free (the interview claim, b11) is untested in humans and models. If it ever passes, how to code: the explainer sees only the task text and the code, with no history of earlier attempts (G4 isolation already does this).

## 5. What holds up

**Replicated and robust**
- Verbal overshadowing exists but is smaller than first reported: -25% original, about -12% meta-analysis, -4% to -16% in the registered replications, 0.604 to 0.44 correct IDs in the 2,000-person replication (a14, a17, b09). Timing of the description explains most of the spread.
- Plain think-aloud does not change accuracy (r = -0.03, 94 studies, b01).
- Self-correction with no external signal does not help and often hurts; reported gains used oracle labels (b18, c14, d09).
- Execution feedback is the main driver of code repair for strong enough executors (a02, a03, b16).
- Written reasoning often omits the real cause of an answer (a10, a11, b25).
- Verbalising hurts spatial more than verbal problems (b05).

**Failed or weak**
- Insight-specific harm: Fleck and Weisberg 2004 (a21) and Gilhooly 2010 (b05) found none; the 2025 Italian study (a22) found a large crossover but with one problem per type (confounded).
- "Explain on top of tests" adds at most 2 points in Self-Debug (b14). A trained small model: no extra pass rate (c06).
- Listener type: robot vs duck no difference (a23).
- Duck agent in SQLFixAgent: removing it cost 0.5 points overall and gained 0.7 on the challenging band (d03).
- LLM-rewritten error messages: clearer but no faster fixes (d17).
- Reflexion's 91% HumanEval relied on self-generated tests; false positives were the main failure (c08).

**Moderators that matter**
- Timing (human VO): a 20 minute delay before describing gives about 4 times the harm of immediate description (-16.31 vs -4.01).
- Task type: spatial and non-verbal tasks are harmed; verbal tasks are not (b05, b03).
- Model strength: Codex (2022) gained +2.8 to +6.8 from explanation without tests; GPT-3.5, GPT-4 and StarCoder gained 0 to +0.2 (a02, a03). An independent run gave +7.3 for GPT-3.5 but -0.6 for StarCoder on HumanEval (b16).
- Explanation framing: neutral -14.6, error-aware +5.0 (d14).
- Difficulty: Self-Debug says gains concentrate in the hardest band (63.9 to 72.9); print debugging says no help on hard (all 5.0%), gains in medium only; SQLFixAgent says no. Contested.
- Executor size: small models do better with blind resampling (d10, d11).

**Interventions that worked**
- Execution trace plus explanation of the mismatch (d01, d02).
- Error-aware summary before repair (d14).
- Training on trace-grounded rationales (NExT +26.1 fix rate, d08; SemCoder monologue, d04). This is training, not prompting.
- Real human feedback in place of model feedback (b17).

**Interventions that did not work**
- Generic summary before repair (d14), free CoT before repair (d06), a self-review with no signal (b18), reflection text on small models (d10, d11).

**Duplicates warning (from critique):** Self-Debug appears in about 11 lines and Liu in 7, but each is one paper. Independent counts in claims.jsonl count papers.

## 6. Language models

**Where explanation helped**
- Codex (2022), no tests: Spider +2.8, MBPP +6.8 (64.4 vs 57.6, where simple feedback itself hurt) (a02, a03).
- GPT-3.5 HumanEval no tests: SD+Expl 81.1 vs 73.8 base (b16, independent of the Self-Debug authors).
- GPT-4 medium Leetcode problems: duck 23.1 vs test feedback 25.6 (so no gain over tests); print trace 41.0 (d01).
- 2025 Llama and Qwen3 with tests: prose diagnosis +4 to +5 over minimal repair at 70B (d12), noisy.

**Where it did nothing**
- GPT-3.5, GPT-4, StarCoder on Spider without tests: 0 to +0.2.
- GPT-4, MBPP without tests: 0.
- Any model with tests shown: at most +2 (b14).

**Where it hurt**
- Neutral summary before repair: -14.6 on average over eight models (d14).
- CoT before repair: -7.8 (d06).
- Artificial grammar -23.1 for GPT-4o; faces -12.8 for GPT-4o; exceptions +331% rounds (a05, a06).
- Instruction following -16 for Llama3-8B (b27).
- Self-review without signal: CommonSenseQA 75.8 to 38.1 (b18).

**What changed it**
- A real signal in the loop (tests, traces).
- Framing as fault search rather than description.
- Model size and training (SemCoder monologue 61.8 vs 39.5 few-shot CoT on CRUXEval-I after fine-tuning, d04).
- A stronger feedback-giver (human or bigger model) lifts repair a lot (b17).

**What we do not know**
- 2025 to 2026 frontier reasoning models (long hidden CoT) were not tested for duck against no duck at equal tokens, no tests. This is gap 1 in the critique and the top test.
- Token cost is not equated in almost all studies. Explanation arms use more tokens (d10 reflect 345k vs 63k for resampling at 1.5B).
- Almost all positive evidence is from 2022 to 2024 models.
- Reasoning models write explanation by default, so a "no explanation" arm needs a short-answer mode, and the model may still reason in hidden tokens.

**Faithfulness numbers.** Reasoning models reveal a used hint 25% (Claude 3.7 Sonnet) and 39% (R1) of the time; outcome-based RL plateaus at 28% (MMLU) and 20% (GPQA) (b25). Biasing features cut accuracy up to 36% without being named (a10). A self-explanation in code is a hypothesis to check, not a finding (K17, K26).

## 7. What our agent should take

Parts: G guardrail, S state, O operator, M memory.

### Add now (established)

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| Any explanation step inside S5 must be bug-framed ("where could this fail for the failing input"), never a neutral "what does this code do" summary. Neutral summaries cost about 15 points. | S5 | [E] | K23; d14, d06, d17 |
| In S5, anchor the one-line "what is wrong" to a code-supplied failing output and a located line. Keep what the schema already says (one line, then fix). | S5, G2 | [E] | K03, K05; a02, b16, b17, c04 |
| Treat the model's explanation as an untested hypothesis. Add the explicit rule: an explanation that cites a value not in the shown output is discarded. | G10 | [E] | K17, K26, K27; a10, b25, d07, d17 |
| Do not add a free-form self-review or "explain your code aloud" pass without a check. Already in 4b; the duck literature confirms it. | 4b | [E] | K04; b18, c03, c14, d09 |
| Do not add an extra explanation step on top of test output by default. The measured gain is under 2 points; it fails G7 unless it wins at equal tokens. | G7, S5 | [E] | K02; b14, c02, c06 |
| Any step adopted from a verbalisation study must be re-run on our own fresh items before it stays. First large effects shrink. | G7 | [E] | K08; a14, a16, b04 |
| Keep the reasoning cap and brief default. CoT hurts instruction following and tasks with distractors. | G11 | [E] | K15; b26, b27 |
| In S0, record per-class "CoT or narration helps / hurts / neutral" from our own data, default "neutral". CoT gains sit in math and symbolic classes (+14.2, +12.3, +6.9); other classes about 0. | S0 | [E] | K16; a08, b22 |
| Prefer runtime values (trace) to prose when the executor is strong enough, and anchor any prose to the trace. | S4, S5 | [E] for strong executors | K03; b16, d01, d02 |

### Test first (single-source or contested)

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| Bug-framed explain-before-fix vs fix-only on no-test code bugs at equal tokens, current frontier model | S5 | [C] | K01, K23, K24; d12, d14 |
| Duck step vs one more independent sample plus code selection | G5, G7, S3 | [C] | K06; d10, d11, d13 |
| Print-trace plus explain-the-mismatch vs explanation only vs trace only | S4, S5 | [C] | K25; d01, d02, d11 |
| Gate the explain step by S0 difficulty band (medium only) | S0, G12 | [C] | K22; d01, d03, b15 |
| Rule-then-exception-check on rule-plus-exception items | S2, S4 | [S] | K12, K14; a06, a26 |
| Direct vs CoT by task class at equal tokens (spatial grids, insight-like items) | S0, G11 | [S]/[C] | K10, K11, K14; a05, a22, b05 |
| Explanation to a context-free reader vs self-addressed | S1, S5 | untested | K18, K19; a23, b11 |
| Lesson line after failure (Reflexion style) with and without | S9, M | [S] | K20; c08 |
| Tests-forbidden agent ablation | G2, S4 | [C] | K21; c19 |

## 8. Concrete tests on our bench

All arms get the same token cap. Report tokens used, not allowed. Per-model results, not pooled. Bootstrapped 95% CIs. Use a frozen first-attempt set so baseline drift (d12) cannot masquerade as effect.

| # | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 | Single-function bugs with no tests visible (HumanEvalPack style, fresh injected bugs), 150 or more items, one current model | A fix-only; B neutral explain-then-fix; C bug-hypothesis explain-then-fix | fix@1 | B at least 10 points below A; C within +/-5 of A, or +3 to +5 above (d14) |
| T2 | Same bugs, equal total tokens | A: k samples with code selection; B: one bug-hypothesis duck pass plus (k-1) samples | pass@1 after selection | Null or small gain for A |
| T3 | Bugs with failing test output shown | A test output only; B plus one-line bug-framed diagnosis; C plus long explanation | fix@1, tokens | B +0 to +3 over A at lower cost than C; C no better than B |
| T4 | Bugs that run to completion (value errors) | A none; B explain only; C trace only; D trace plus explain-the-mismatch; E shape placebo (same length, no content) | fix@1 by difficulty band | D at or above C; C above B; E near A for weaker models |
| T5 | Rule plus exceptions items (corner-case bugs, off-by-one) | A direct; B state-the-rule then fix; C rule plus exception check | accuracy on exception items | B lowers exception score vs A; C recovers it |
| T6 | Spatial grid items and symbolic arithmetic | A short answer; B step-by-step at equal tokens | accuracy | B at or below A on spatial; B above A on symbolic |
| T7 | Planted-bug code items (cause known from injection) | measure whether the explanation names the injected line | name rate vs answer-change rate | name rate 25 to 50%; confirms G10 |
| T8 | Medium vs hard bands (S0 pass-rate bands) | A always-on duck; B duck on medium only; C never | fix@1 per band, total tokens | gain concentrated in medium (d01); B equals A at fewer tokens |
| T9 | Mismatched-feedback control | A correct located failure; B failure from a different item; C static generic hint | recovery rate | B and C near A means content does not matter (d15); this kills the claim for that step |
| T10 | Insight-style items (ARC-like, riddles) | A terse; B narrated, equal tokens | accuracy | no difference or B lower; the 2025 crossover is not expected to replicate |

## 9. What does not transfer, and why

- **Face and recognition memory harm (verbal overshadowing).** Needs a visual memory trace overwritten by a verbal encoding. Our agent holds the input in context; nothing decays. Liu et al. had to remove the delay for models because they retrieve the image in context (a06). The 4 to 25% sizes are human numbers.
- **Listener effects and social presence.** The duck's alleged benefit (preparing to be understood) has no clear model analogue. The one listener test was null (a23).
- **Slow-down effect.** For humans verbalising slows work (b02), which can itself add care. For a model, longer text is only tokens (G7).
- **Chi 1994 self-explanation gains.** Reading comprehension in 8th graders, carried by students who produced many explanations. A model reading code already writes reasoning; the effect is not additive.
- **Think-aloud meta-analysis null.** Applies to humans reporting thoughts. An LLM's chain of thought is the computation, not a report, so "reactivity" is not a meaningful null for a model.
- **Developer interview claims.** "Explaining to someone with no context" is self-report, with no outcome measure (b11).
- **Fine-tuned monologue and trace results (NExT, SemCoder).** Training gains on 6.7B to PaLM 2 models, not prompting gains (d04, d08). We do not train.
- **Hardware and robot duck systems (CODMAS, robot code repair).** Role-split agents on RTL and a fixed template lookup; the duck is not isolated (d15, d18).
- **Human skill-formation result (Shen and Tamkin).** About humans learning with AI help, not agent accuracy (d16).

## 10. Open questions

1. Does bug-framed explanation before fix beat fix-only at equal tokens on 2025 to 2026 frontier models with hidden reasoning, with no tests? No study found.
2. Does an explanation step beat one more sample plus code selection for strong executors? Nothing tested above 70B.
3. Does an explanation addressed to a context-free reader help beyond self-addressed? No controlled test in humans or models.
4. Do trace and explanation add at equal tokens on current models? d01 says trace wins; d11 says trace tied placebo on tiny models.
5. Does explanation help or hurt rule-plus-exception bugs (off-by-one, corner cases)? Indirect evidence only.
6. How often does a current model's bug explanation name the test-located cause? Only a 2023 human-rated proxy exists (d07).
7. Is difficulty the right gate? Self-Debug, print debugging and SQLFixAgent disagree.
8. Is there a controlled human duck against silent debugging study? None found; the Hannay 2009 pair programming meta-analysis could not be opened.
9. Does the insight-problem harm replicate in LLMs at equal tokens?
10. Why do Lin 2026 (no test runs, -1.25 points) and Self-Debug (execution is the driver) disagree: benchmark, agent scaffolding, or model strength?
11. Are the 2026 small-model preprints (d10 to d13, d15) replicable? All are single-lab or single-author and not peer reviewed.

## 11. Sources

[V] means opened and text read this series; [M] means snippet, abstract or second-hand only. Caveats on abstract-only reads are in the evidence lines (for example b01, b02, b05 were read via abstracts). Evidence ids in brackets.

- [V] Chen, Lin, Scharli, Zhou (2023/2024) Teaching Large Language Models to Self-Debug (2023). https://arxiv.org/abs/2304.05128 (a01, a02, a03, a04, b12, b13, b14, b15, c01, c02, c25)
- [V] Liu, Geng, Wu, Sucholutsky, Lombrozo, Griffiths (2025) Mind Your Step (by Step): CoT can reduce performance on tasks whe (2025). https://arxiv.org/abs/2410.21333 (a05, a06, a07, b19, b20, b21, c09)
- [V] Sprague, Yin, et al. (2025) To CoT or not to CoT? CoT helps mainly on math and symbolic reasoning (2025). https://arxiv.org/abs/2409.12183 (a08, b22, c10)
- [V] Kojima, Gu, Reid, Matsuo, Iwasawa (2022) Large language models are zero-shot reasoners (2022). https://arxiv.org/abs/2205.11916 (a09)
- [V] Turpin, Michael, Perez, Bowman (2023) Language models don't always say what they think (2023). https://arxiv.org/abs/2305.04388 (a10, b23, c11)
- [V] Lanham et al. (2023) Measuring faithfulness in chain-of-thought reasoning (2023). https://arxiv.org/abs/2307.13702 (a11, b24, c12)
- [V] Rittle-Johnson and Loehr (2017) Eliciting explanations: constraints on when self-explanation aids learning (2017). https://doi.org/10.3758/s13423-016-1079-5 (a12, a26, a27)
- [V] Chi, de Leeuw, Chiu, LaVancher (1994) Eliciting self-explanations improves understanding (1994). https://onlinelibrary.wiley.com/doi/10.1207/s15516709cog1803_3 (a13)
- [V] Alogna et al. (2014) Registered Replication Report: Schooler and Engstler-Schooler (1990) (2014). https://static1.squarespace.com/static/5d8c8bd71a675f210c9996e6/t/5e027bad10bed97c413d61a0/1753337061433/Alogna+POPS+2014.pdf (a14, a15, a17)
- [V] Schooler (2014) Turning the lens of science on itself: verbal overshadowing, replication, and metascience (2014). https://metalab.psych.ucsb.edu/sites/default/files/publications/2014/2014-Turning-the-Lens-of-Science-on-Itself-Verbal-Overshadowing-Replication-and-Metascience.pdf (a16)
- [V] Fox, Ericsson, Best (2011) Do procedures for verbal reporting of thinking have to be reactive? (2011). https://doi.org/10.1037/a0021663 (a18, b01, b02)
- [V] Schooler (2011) Introspecting in the spirit of William James: comment on Fox, Ericsson, and Best (2011). https://metalab.psych.ucsb.edu/sites/default/files/publications/2011/2011-Introspecting-in-the-spirit-of-William-James-comment-on-Fox-Ericsson-and-Best-2010.pdf (a19, b03, b04)
- [M] Schooler, Ohlsson, Brooks (1993) Thoughts beyond words: when language overshadows insight (1993). https://doi.org/10.1037/0096-3445.122.2.166 (a20)
- [V] Fleck and Weisberg (2004) The use of verbal protocols as data: an analysis of insight in the candle problem (2004). https://doi.org/10.3758/BF03196876 (a21)
- [V] Dissociable effects of verbalization on solving insight and non-insight problems (J. Intelligence 2025) (2025). https://doi.org/10.3390/jintelligence13030036 (a22)
- [V] Parreira, Gillet, Leite (2023) Robot Duck Debugging: can attentive listening improve problem solving? (2023). https://arxiv.org/abs/2301.06511 (a23, a25)
- [V] Lampinen et al. (2022) Tell me why! Explanations support learning relational and causal structure (2022). https://proceedings.mlr.press/v162/lampinen22a/lampinen22a.pdf (a24)
- [M] Gilhooly, Fioratou, Henretty (2010) verbalisation of spatial vs verbal insight problems, via Schooler (2011) and Fox et  (2010). https://pmc.ncbi.nlm.nih.gov/articles/PMC11942870/ (a28)
- [V] Gilhooly, Fioratou, Henretty (2010) Verbalization and problem solving: insight and spatial factors (2010). https://doi.org/10.1348/000712609x422656 (b05)
- [V] Lane and Schooler (2004) Skimming the surface: verbal overshadowing of analogical retrieval (2004). https://doi.org/10.1111/j.0956-7976.2004.00747.x (b06)
- [V] Wilson and Schooler (1991) Thinking too much: introspection can reduce the quality of preferences and decisions (1991). https://doi.org/10.1037/0022-3514.60.2.181 (b07)
- [V] Alogna et al. (2014) Registered Replication Report: Schooler and Engstler-Schooler (1990) (2014). https://doi.org/10.1177/1745691614545653 (b08)
- [V] Holdstock, Dalton, May, Boogert, Mickes (2022) Lineup identification in young and older witnesses: does describing the c (2022). https://doi.org/10.1186/s41235-022-00399-1 (b09, b10)
- [V] Starr and Storey (2026) Theory of Troubleshooting: the developer's cognitive experience of overcoming confusion (2026). https://arxiv.org/abs/2602.10540 (b11)
- [V] Zhong, Wang, Shang (2024) Debug like a Human: LDB, comparison with Self-Debug explanation (2024). https://arxiv.org/abs/2402.16906 (b16, c07)
- [V] Olausson et al. (2024) Is Self-Repair a Silver Bullet for Code Generation? (2024). https://arxiv.org/abs/2306.09896 (b17, c05, c26)
- [V] Huang et al. (2024) Large Language Models Cannot Self-Correct Reasoning Yet, (2024). https://arxiv.org/abs/2310.01798 (b18, c03)
- [V] Chen et al. (2025) Reasoning Models Don't Always Say What They Think (2025). https://arxiv.org/abs/2505.05410 (b25, c13)
- [V] Gema et al. (2025) Inverse Scaling in Test-Time Compute (2025). https://arxiv.org/abs/2507.14417 (b26)
- [V] Li et al. (2025) When Thinking Fails: pitfalls of reasoning for instruction following (2025). https://arxiv.org/abs/2505.11423 (b27)
- [V] Tyen, Mansoor, Carbune, Chen, Mak (2024) LLMs cannot find reasoning errors, but can correct them given the error locatio (2024). https://arxiv.org/abs/2311.08516 (c04)
- [V] Jiang et al. (2025) LEDEX: Training LLMs to Better Self-Debug and Explain Code (2025). https://arxiv.org/abs/2405.18649 (c06)
- [V] Shinn, Cassano, Berman, Gopinath, Narasimhan, Yao (2023) Reflexion: Language Agents with Verbal Reinforcement Learning (2023). https://arxiv.org/abs/2303.11366 (c08)
- [V] Kamoi, Zhang, Zhang, Han, Zhang (2024) When Can LLMs Actually Correct Their Own Mistakes? A Critical Survey of Self-Corr (2024). https://arxiv.org/abs/2406.01297 (c14, d09)
- [V] Ma, Shen, Koedinger, Wu (2024) HypoCompass: How to Teach Programming in the AI Era? Using LLMs as a Teachable Agent for  (2024). https://arxiv.org/abs/2310.05292 (c15)
- [V] Gonzalez, Chan, Weintrop (2025) Quack! Configuring Large Language Models to Serve as Rubber Duck Coding Assistants (SIGC (2025). https://doi.org/10.1145/3641555.3705235 (c16)
- [V] Thonge, Thakkar (2026) A Good Rubber Duck Does Not Quack: Designing Socratic Scaffolding in AI Tutors (ITiCSE 2026) (2026). https://doi.org/10.1145/3803400.3809368 (c17)
- [M] CS50 Duck: Liu et al. / Debugging with an AI Tutor: Investigating Novice Help-seeking (ICER 2024) (2024). https://dl.acm.org/doi/pdf/10.1145/3632620.3671092 (c18)
- [V] Lin, Zhu, Zhou et al. (2026) To Run or Not to Run: Analyzing the Cost-Effectiveness of Code Execution in LLM-Based Progr (2026). https://arxiv.org/abs/2606.26978 (c19)
- [V] Wu et al. (2026) DebugRepair: Enhancing LLM-Based Automated Program Repair via Self-Directed Debugging (2026). https://arxiv.org/abs/2604.19305 (c20)
- [V] Widyasari, Ang, Nguyen, Sharma, Lo (2024) Demystifying Faulty Code with LLM: Step-by-Step Reasoning for Explainable Faul (2024). https://arxiv.org/abs/2403.10507 (c21)
- [V] Fu et al. (2025) DebugTA: An LLM-Based Agent for Simplifying Debugging and Teaching in Programming Education (2025). https://arxiv.org/abs/2510.11076 (c22)
- [V] Yuan et al., Microsoft Research (2025) debug-gym: A Text-Based Environment for Interactive Debugging (2025). https://arxiv.org/abs/2503.21557 (c23)
- [M] EHRAgent (2024), found via search snippet only (2024). https://arxiv.org/abs/2401.07128 (c24)
- [V] Hu et al. (2024) Leveraging Print Debugging to Improve Code Generation in Large Language Models (2024). https://arxiv.org/abs/2401.05319 (d01, d02)
- [V] Cen et al. (2024) SQLFixAgent (rubber duck reviewer agent) (2024). https://arxiv.org/abs/2406.13408 (d03)
- [V] Ding et al. (2024) SemCoder: monologue reasoning, (2024). https://arxiv.org/abs/2406.01006 (d04, d05)
- [V] Ni et al. (2024) NExT: Teaching LLMs to Reason about Code Execution, preliminary study (2024). https://arxiv.org/abs/2404.14662 (d06, d07, d08)
- [V] Verma (2026) Try Again, Don't Look Back: Blind Resampling Outperforms Self-Repair in Small Code Models (2026). https://arxiv.org/abs/2607.26117 (d10)
- [V] Can (2026) Falsification, Not Exposure: Placebo-Controlled Decomposition of Self-Repair Feedback in Frozen Small Code Mo (2026). https://arxiv.org/abs/2606.31511 (d11)
- [V] Arimbur (2026) How Many Tries Does It Take? Iterative Self-Repair across seven modern models, prompt ablation (2026). https://arxiv.org/abs/2604.10508 (d12, d13)
- [V] Twist and Zhang (2026) Code Summaries as Diagnostic Context for LLM-Based Program Repair (2025). https://arxiv.org/abs/2511.18782 (d14)
- [V] Aphale and Singh (2026) Rethinking Self-Repair in Code-as-Policy Agents: What Drives Retry Success? (2026). https://arxiv.org/abs/2611.06863 (d15)
- [V] Shen and Tamkin (2026) How AI Impacts Skill Formation (randomised experiment, developers learning an async library) (2026). https://arxiv.org/abs/2601.20245 (d16)
- [V] Moraru, Biswas, Gadiraju (2026) Beyond the Traceback: LLM-rewritten error explanations (crowdsourced study) (2026). https://arxiv.org/abs/2608.20896 (d17)
- [V] CODMAS authors (2026) CODMAS: dialectic Articulator agent for RTL optimisation (2026). https://arxiv.org/abs/2603.17204 (d18)

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 16 established claims: 12 confirmed as written, 4 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **E09.10-K01** (reworded: the sources support less). Self-Debug numbers match Table 2a/3, but the independent LDB re-run figures (+7.3 GPT-3.5, -0.6 StarCoder) are gains of +Expl. over no debugging (visible tests available), not over plain 'is it right?' feedback, so they are not comparable to the earlier deltas. Corrected claim: Model-written line-by-line code explanation (the rubber-duck step) adds little over plain 'is it right?' feedback when no code is run, and the gain depends on the model: Spider +2.8 for Codex and 0 to +0.2 for GPT-3.5, GPT-4 and StarCoder; MBPP without tests +6.8 for Codex (64.4 vs 57.6, where simple feedback itself hurt) and 0 for GPT-3.5 and GPT-4. In an independent re-run (LDB, with visible tests, measured against no debugging rather than simple feedback), explanation prompting gave +7.3 for GPT-3.5 and -0.6 for StarCoder on HumanEval.
- **E09.10-K04** (number corrected). GPT-4 GSM8K 95.5 to 89.0 occurs after round 2 (5 calls), not 3 rounds; other numbers match Huang Table 3 and oracle-label finding matches Huang and Kamoi. Corrected claim: Asking a model to review its own answer with no outside signal does not help and often lowers accuracy (GPT-3.5 CommonSenseQA 75.8 to 38.1 after round 1; GPT-4 GSM8K 95.5 to 89.0 after 2 rounds). Reported gains used oracle labels to decide when to stop.
- **E09.10-K08** (reworded: the sources support less). Numbers and Schooler's own report match, but the general 'published effects shrink' is the original author's anecdotal observation (Schooler 2011/2014, same author), and he notes small-N regression to the mean and procedural differences as explanations; only the faces case is independently measured. Corrected claim: The original author (Schooler) reports that in each new domain verbalisation first showed large harm and then smaller effects in later replications (his account of a decline effect, which he notes could also reflect regression to the mean after small original samples); for faces the drop was about 25% in the original to 4% (immediate-description replication) and 16% (delayed) in the registered replication.
- **E09.10-K12** (reworded: the sources support less). Individual findings check out (R-J&L review; Lane & Schooler: thinking aloud raised surface matches; Wilson & Schooler jam study), but they are three different tasks, two are by the same lab, the Williams/Lombrozo items are only seen through the review, and the analogy result is about surface features, not 'general patterns', so a single attention-shift mechanism is not shown. Corrected claim: Prompts to explain or verbalise change what gets learned: self-explanation can favour general, easy-to-state patterns and transfer while reducing learning of other details such as exceptions (Rittle-Johnson and Loehr review, citing Williams and Lombrozo); separately, from one lab (Schooler), analysing reasons lowered agreement with expert ratings and thinking aloud raised surface-match retrieval over true analogies. These are suggestive, not a shown common mechanism.
