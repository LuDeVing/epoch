# Creative process models: deep document

*Subfield A10.09. Wallas stages, Csikszentmihalyi five phases, incubation. Evidence ids (a01 to d21) point to evidence_a-d.jsonl; claim ids (K01 to K26) point to claims.jsonl in this folder. Written 2026-12-07. Schema references are to SCHEMA.md v0.2 (G1-G12, S0-S9, O1-O8, section 4b).*

## 1. What it is

Creative process models say that creative work moves through named phases. The two famous lists are:

- **Wallas (1926):** Preparation, Incubation, Illumination, Verification. Read closely, Wallas has five, because he also describes Intimation, the fringe-conscious feeling that an idea is near (a05, b10).
- **Csikszentmihalyi (1996):** Preparation, Incubation, Insight, Evaluation, Elaboration. This is Wallas plus one build-out phase (d01). He calls it "traditional" and says it is recursive, not linear (d02, secondary).

Incubation is the part that has been tested. It is the claim that a break from a problem, after real work on it, helps solve it. This has a large experimental literature and a mixed record.

What it is not: a tested mechanism. Wallas built his list from one Helmholtz speech, two Poincare anecdotes and a few other cases. There was no sample and no experiment (a01, a02, K01). The model is descriptive. It says what people report. It does not say what produces the idea.

Why it matters for our agent: the label set is useful for logging. The only testable, transferable content is narrow:
1. A break helps mainly after a person has been fixated on a wrong lead (b02, K06).
2. Divergent steps and convergent steps should be separate slots (c10, c08, K12).
3. Real creative work is loops of trial and revision, not one flash (b12, b14, K03).

The subfield row says "descriptive only". The evidence confirms that. Almost nothing here goes into the schema as a state. Several items become tests (see UNKNOWNS.md).

## 2. History and theories in depth

### 2.1 Wallas (1926), The Art of Thought (a01 to a04)

- One chapter, "Stages of Control", names four stages. The goal was practical: an improved art of thought, so a thinker knows where to apply conscious effort.
- Source 1: Helmholtz's 1891 birthday speech. Helmholtz described investigating a problem in all directions, a period of not consciously thinking, then a happy idea. He said good ideas never came when he was fatigued or at the work table. Wallas added Verification himself (a02).
- Source 2: Poincare's two discoveries. The idea arrived complete and certain after a change of activity. Poincare still verified afterwards (a04).
- Two forms of incubation (a03, a06). Conscious work on other problems (suits easier tasks). Total relaxation from mental work (needed, Wallas said, for the severer kinds of production, which interruption hurts). Wallas advised posing the problem early so incubation has more time.
- Intimation (a04, a05, b10): the fringe-conscious events before the flash. About 12 pages in the book (pp. 95-107). Sadler-Smith (2015) argues this is a fifth stage and that the four-stage textbook version is a simplification. He adds three levels of consciousness: full, fringe, non-conscious.
- Status: introspection plus anecdote. No data. Felt certainty before checking can mislead, which is why every Wallas example ends in Verification.

### 2.2 Csikszentmihalyi (1996), Creativity: flow and the psychology of discovery and invention (d01 to d04)

- Five phases: preparation, incubation, insight, evaluation, elaboration. Names are confirmed from a CHI 2025 paper's table (d01), not from the book. The book full text was lending-only and could not be opened (a19, d02).
- Evidence base per secondary summaries: 91 interviews with people who made major contributions to a domain, 1990 to 1995, mostly aged 60 or older, including 14 Nobel laureates (d02). These two figures are unverified against the book.
- Sampling bias, quoted in a read paper (d03): over half of natural scientists agreed to be interviewed, fewer than a third of artists, writers and musicians.
- The book stresses recursion and ties phases to place: familiar ordered places for preparation and elaboration, novel stimulating places for incubation and insight (d02, secondary). Elaboration is the "99 percent perspiration" (d04, a teaching handout).
- Glaveanu et al. report that Csikszentmihalyi argued for continuous generate-and-revise work in writing, not one moment of illumination (b15, secondary).
- Status: interview narrative from self-selected famous people. No test of phase order. Treat as a label set.

### 2.3 Rival and later process models

- Stage counts disagree: Wallas 4 (or 5), Osborn 7, Cropley and Cropley 7, Sadler-Smith 5, Botella et al. 6 for artists (b13). Stage number is a modelling choice, not a finding. Incubation is the stage most often kept.
- **Allen and Thomas (2011), dual process (b16):** type 1 (fast, automatic) and type 2 (slow, deliberate) thinking act in every stage with different weight. Stages: problem finding, incubation, illumination, verification, dissemination. A testable split: sampling for generation, checks for verification.
- **Helie and Sun (2010), Explicit-Implicit Interaction (c05, a21):** the one formal computational model of Wallas. Explicit rule search fails at an impasse. Implicit associative processing continues. An insight arises when an implicit result reaches awareness. Built in CLARION, fitted to four classic experiments (Yaniv and Meyer 1987; Smith and Vela 1991; Durso et al. 1994; Schooler et al. 1993). Parameters were hand tuned and the authors call fits coarse.
- **Glaveanu et al. (2013), Creativity as action (b14, b15):** 60 interviews of French creators across five domains show domain-specific sequences with many loops.
- **Eindhoven and Vinacke (1952) (a18, d07, d08):** painters (artists and non-artists) observed over sessions while painting a picture to illustrate a poem. Per secondary summaries, no support for four discrete stages; one process with parts acting together and in loops. N and statistics not obtained. Treat as weak.

### 2.4 Incubation mechanisms proposed (a12, a13, a14, b17)

| Account | Claim | Status |
|---|---|---|
| Unconscious work | Hidden processing continues during the break | Residual explanation, not measured (a12) |
| Intermittent conscious work | People think about the task during the break | Gilhooly says ruled out by Baird (a12) |
| Beneficial forgetting | The wrong lead fades during the break | Supported by Vul and Pashler (b02); not by Sio and Rudowicz 2007 (b17) |
| Spreading activation | Remote associates get activated | Supported by Sio and Rudowicz 2007 (b17) |
| Fatigue recovery | Rest restores resources | Not supported (Penney et al. 2004, b17; Sio and Ormerod, a09) |
| Opportunistic assimilation | A new cue seen during the break helps | Listed in b17, not tested here |

Yuan and Shen (2016) add that insight (convergent) problems depend on conscious control: working memory, inhibition, updating, switching. Gilhooly's mechanism evidence is for divergent tasks (a13).

## 3. Core findings with exact numbers

Status key: established = two or more independent sources; single-source; contested; human-only means no LLM test.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Wallas stages rest on anecdote, no sample | 4 stages (5 with Intimation); Helmholtz plus 2 Poincare cases | a01, a02, a05 | established (K01) |
| Incubation helps on average | d=0.29, CI 0.21 to 0.39; 117 effects, 3,606 people, median 25 per study; 85 of 117 positive; unweighted mean 0.41 (SD 0.71), median 0.26; no funnel-plot bias (beta .08, p .41) | Sio and Ormerod 2009 (a07) | single-source, 2009, no modern bias re-test (K04, K21) |
| Qualitative vote count | 29 of 39 experiments significant (74 percent) | Dodds et al. 2003 via a14, d06 | vote count only, second-hand |
| Divergent tasks gain more than insight tasks | Linguistic 65 studies, visual 35, creative 14; visual vs linguistic not different (z=1.25) | a08 | single-source (K05) |
| Longer preparation, bigger effect | visual r(35)=.40, p=.02; creative r(14)=.60, p=.03; linguistic r(65)=.04, p=.75 | a09 | single-source, correlational |
| Undemanding filler beats rest for linguistic problems | beta .54, p<.05; fillers: 76 high-load, 22 low-load, 16 rest | a09 | single-source |
| Undemanding task beats demanding task, rest, no break (UUT, repeated problems) | N=145; F(1,144)=4.99 as printed, p<.01 (does not match; p about .03); new problems F(1,144)=1.01, p=.39 | Baird 2012 (a10) | single-source; printed stats unreliable (critique) |
| Break helps RAT only after misdirection | Gain 60 s to 120 s: fixation+break .17 (.49 to .67) vs fixation+no break .09; no fixation .08 vs .09; other contrasts p>.9; 300 analysed | Vul and Pashler 2007 Exp 2 (b02) | established with Morrison 2017 (d09, abstract only) (K06) |
| Failure to replicate Peterson (1974) anagram incubation | 233 analysed of 263; power above .99 for effect .7; 120 s continuous solved about 1.4 s faster than interrupted | b01 | single replication |
| Upper bound on hidden progress | pooled 533 people; "only a rather minor amount" possible without misdirection | b03 | single-source |
| Repeating wrong answers hardens fixation | Exp 1 about 133 people: about 4 points lower, F(1,132)=5.17, p=.025, partial eta2=.038 | Beda and Smith 2018 (b04) | single-source |
| Reinstating failure context hurts | N=89; .539 unprimed, .506 new context, .456 reinstated; F(2,176)=8.13, p<.001; d=.425 vs unprimed | b05 | single-source |
| Unconscious thought advantage fails | N=399; 55.17 vs 55.61 percent; Bayes factor 7.83 for null; meta g=.15 to .018 after trim-and-fill (61 effects) | Nieuwenstein 2015 (a16, a17) | single-source, decision tasks |
| Creativity enhancement works with huge spread | g=0.53, CI [0.44,0.61], 332 effects, 84 papers, I2=82%, prediction interval [-0.84,1.90]; training .61 vs manipulation .45, p=.29; drugs .10; earlier metas .68 and .77 | Haase 2025 (b06 to b09) | single-source |
| Convergent training beats divergent training | g=1.23 (k=11, CI [0.14,2.32]) vs .37 (k=130) | b08 | single-source, small k |
| Art students do not report Wallas order | N=28; approaching 100%, research 96.4%, trials 92.9%, inspiration 57.1%, illumination 35.7%; 16 stages | Botella 2018 (b12) | established with b14 (K03) |
| Creators show looping, domain-specific work | 60 interviews, 5 domains | Glaveanu 2013 (b14) | established with b12 |
| Process eye-tracking | N=100; fixation count with score r=.44, CI [.27,.59] | b26 | single-source |
| LLM fixation on red herrings | GPT-4 10-shot: 6 walls solved with red herrings vs 59 randomised vs 471 WordNet; humans 80% connections | Alavi Naeini 2023 (c15) | established with c14, d11 (K13) |
| Same-model outputs are alike | pairwise similarity usually above 0.8 (26K queries, 70+ models); cross-model 71 to 82% | Jiang 2026 (c14) | single large source |
| LLM fixation slope equals humans | 1.023 vs 1.020 (N=99 each); format fix: LLM 1.023 to 1.354, humans 1.020 vs 1.035 (p=.697); reasoning model 0.895 to 1.204 | Deng 2026 (d11, d12) | single-source (K22) |
| Explore-then-constrain prompt | about 13 distinct tasks (12 high-utility) vs about 8 at K=50; interestingness 0.81 vs 0.50; novelty win 96.67%; 3 experts | CreativeDC (a24, b23, c08, d14) | single-source (K11) |
| Triggered divergence in agents | GPT-5.4 27/56 to 38/56; Claude Sonnet 4.6 30/56 to 41/56 (53.6 to 73.2%); human 79.9%; Self-Refine Sonnet 44.6% | Park 2026 (c10, d15) | established across tasks (K12) |
| Ablation | Base 48.2%, Reflect-only 58.9%, full 67.9% (GPT-5.4) | d15 | single-source |
| Always-on divergence on AUT | originality 2.91 to 3.77; elaboration 4.36 to 4.97 | d16 | single-source |
| Divergent-convergent prompt on MacGyver (GPT-4) | efficient solutions +6.5% (self-reflect +2.2%); self-reflect cut infeasible 9.7% (div-conv 4.3%) | Tian 2025 (c09) | older models |
| Handing ideation to an LLM shrinks novelty | N=20, 80 solutions; creative moments F(1,57)=37.59, p=4.39e-7, partial eta2 .40; distance down 44.9% (0.361 to 0.231; 0.223 to 0.112), p=.005; system design +15.0%, p=.324 | Saghi 2026 (a25, b20) | established with Kumar (c21) (K14), human participants |
| Offline precompute (sleep-time) | about 5x less test-time compute at equal accuracy; up to +13% GSM-Symbolic, +18% AIME; 2.5x cheaper per query multi-query | Lin 2025 (c06, c07, d17) | single-source (K15) |
| Diversity per token | stand-out instruction about 1.1x tokens, Dpair lift 0.0392 (GPT-5.4) to 0.0622 (Claude); stratified plan 1.61x vs 3.71x for best peer method | Ibrahim 2026 (d13) | single-source (K23) |
| Prompt methods all beat control but none wins everywhere | 25 variants, 5 LLMs; brainstorm and AI-specific top on novelty; SCAMPER and C-K not reliably | IDEAFix (c12) | single-source |
| LLM judges moderate with humans | r=0.50 aggregate (N=1,103); per model 0.41 to 0.52; context changed human ratings (N=1,195) not LLM; pairwise Spearman 0.80 (30 items) | d18, d19 | established (K26) |
| Agent loops drift from explore to exploit | P-creativity falls in all agent types; creativity vs score correlation near zero (-0.021 to 0.056) | Bhushan 2026 (c19) | single-source |
| Multi-agent teams more creative | d=1.50, 4,541 vs 341 ideas | Hu 2026 (c17) | single-source; conflicts with G9 and G4 |
| Scale does not lift divergent thinking | frontier lead about 0.10 (15%) on writing and reasoning, none significant on divergent | CreativityPrism (c20) | single-source |

## 4. Mechanisms and models

Explained so an engineer can implement them. None of this is a state to add by default.

### 4.1 Fixation-reset model of incubation (the only mechanism with solid support)

How it works in people (b02, b04, b05, a12):
1. The solver retrieves a wrong lead. Each retrieval strengthens it (b04: two retrievals cut solving about 4 points).
2. Cues that reload the failure context make it worse (b05: .456 vs .539).
3. A break lets the lead fade. If no wrong lead formed, the break does nothing (b02: .08 vs .09).

Implementation for an LLM agent:
- Detect fixation in code: the same wrong candidate appears in two or more attempts, or the check fails with the same error twice (this is already the S6 trigger).
- Reset: start a fresh context that contains the restated problem (S1 output), the check result, and no transcript of the failed attempts. Optionally pass a list of "ruled out" answers as a marked block, but note b04 and b05 warn that echoing failures can re-prime them. Test both variants.
- Retry. Compare on the same check.
- Cost: one extra attempt. Fire it only on the trigger (G1).

Why the "break" is just a context reset: an LLM has no time between tokens. A delay of wall-clock time changes nothing. Only a change of context can act.

### 4.2 Divergent then convergent slots

Two variants are measured.

**Always-on staged prompt (CreativeDC, a24, c08):**
- Stage 1: explore the theme with no constraint (list many directions).
- Stage 2: pick one direction and make it satisfy the requirements.
- Run per sample, K=50 samples at temperature 1.0.
- Measure with Vendi score and expert clusters.

**Triggered (ReDNA, c10, c11, d15):**
- Failure memory (Reflect) stores object-level failures.
- A counter on repeated failure with the same target fires an unconstrained divergent module that temporarily replaces the policy.
- A convergent module then selects under constraints.
- Ablation: 48.2 to 58.9 (Reflect) to 67.9 percent. The trigger itself is not ablated.

**Stratified divergence (d13):**
- One planning call writes N semantic directions.
- Each direction gets its own isolated generation call.
- Code selects. Best diversity per token among tested methods.

**Defixation format (d11):**
- Step 1: write short titles for all ideas.
- Step 2: revise the titles so each differs from the earlier ones.
- Step 3: expand each. Slope of unique categories rose 1.023 to 1.354 (GPT-4o).

### 4.3 Sleep-time compute (c06, c07, d17)

- Before the question arrives, the model reads the context and writes notes: derived facts, likely sub-results.
- The question arrives. The model answers using the notes plus the context.
- Works because queries are predictable from context. Predictability measured by log-prob under a model.
- On hard-to-predict queries, ordinary test-time scaling wins; at higher test-time budgets standard scaling beat it in the code case study (c07).

### 4.4 Helie and Sun implicit-explicit loop (c05)

- Explicit module: rule-based search. Implicit module: associative network, runs in parallel.
- At impasse, explicit stalls; implicit continues; a result crossing a threshold is passed to the explicit module for checking.
- Agent analogue: a low-constraint associative pass (loose retrieval, analogues) whose output goes only to a code check. This is what O7 (map an analogue) already does at an impasse.

### 4.5 Intimation as a code signal (a05, b10)

- Intimation is a felt "warmth". The measurable equivalent is a code signal: partial check pass, falling error, rising agreement between attempts.
- Use it for allocation (spend more on this branch), never as a pass (G3, G5).

### 4.6 Stage coding of traces (Saghi, a25, c28)

Saghi coded behaviour by Preparation, Idea Generation, Illumination (as discrete moments), Implementation, Verification. An agent harness could do the same on its own logs: tag each token span by state, then test whether the share spent in generation predicts diversity. Cheap and passive.

## 5. What holds up

### 5.1 Holds up

- **Wallas is descriptive.** Four sources agree: Wallas's own evidence (a01), Sadler-Smith (a05), Botella and Glaveanu (b12, b14), Gabora (a18). K01 established.
- **Real process is looping and domain-specific** (b12, b14, b15, d07 and d08 as weak). K03 established.
- **A break after preparation helps a little on average.** d=0.29 (a07). Treat as an uncertain prior, see 5.2.
- **The break helps when fixation exists.** Vul and Pashler (b02), Morrison et al. at abstract level (d09), Kohn and Smith at snippet level (b18). K06 established.
- **LLMs fixate.** Red herrings (c15), same-model similarity (c14), fixation slope (d11). K13 established.
- **Handing early stages to an LLM narrows output** (a25, c21). K14 established. Human participants, not models.
- **Separate divergent and convergent slots help agents, generic self-check does not.** ReDNA (c10) and MacGyver (c09) agree. K12 established.
- **LLM creativity judges are only moderately reliable** (d18, d19, c18, c19). K18, K26 established.

### 5.2 Failures, doubts and moderators

- **Unconscious thought advantage failed** (a16, a17). Large replication N=399: 55.17 vs 55.61 percent. Meta g .15 to .018. This is decision tasks, but it is the same research group and the same "think later" idea (a15 is the creativity version, unopened).
- **Peterson (1974) anagram incubation failed** (b01).
- **Sio and Ormerod has no modern bias test** (d10). Its funnel regression said no bias (a07), but the conventional tests of 2009 are weak. Nieuwenstein shows how much trim-and-fill can change a literature (g .15 to .018). Treat 0.29 as an upper-leaning prior.
- **Dodds 29 of 39** is a vote count and the review itself said findings were too divergent (d05, d06).
- **Baird 2012 printed statistics do not add up.** F=4.99 with 1 and 144 df gives p about .03, not <.01, and eta squared .10 is implausible (critique). Effect holds only on previously seen problems; new problems F=1.01, p=.39 (a10).
- **Moderators:** preparation length (a09), problem type (a08), filler load (a09), initial fixation (b02), prior exposure to the same problem (a10).
- **Mechanism is contested** (K08): intermittent work vs forgetting vs unconscious work. Not settled, and for an LLM it does not need to be.
- **Haase 2025:** g=0.53 but prediction interval [-0.84, 1.90]. Any creativity trick can reverse in a new setting (b06).
- **Human interview bases are self-selected** (d03).

### 5.3 Interventions that worked and that did not (for LLMs)

| Worked | Measured | Evidence |
|---|---|---|
| Explore-then-constrain prompt | about 1.5 to 1.6 times distinct tasks vs chain of thought, one model | a24, d14 |
| Triggered divergent-convergent agent | +20 points path discovery on two models | c10 |
| Title-first, revise-to-differ format | slope 1.023 to 1.354; held on a reasoning model 0.895 to 1.204 | d11, d12 |
| One-line "stand out" instruction | lift 0.039 to 0.062 at about 1.1x tokens | d13 |
| One-call stratified plan | gain 0.1717 at 1.61x tokens vs 0.1706 at 3.71x | d13 |
| Sleep-time notes on predictable queries | up to +13 to +18%; about 5x less test compute | c06 |
| Cross-level retrieval plus combine | similarity to later papers +7 to 10% (similarity is a weak metric) | a23, c03 |

| Did not work or unclear | Measured | Evidence |
|---|---|---|
| Self-Refine on fixation tasks | Sonnet 4.6 fell to 44.6% | c10 |
| Generic feasibility check | hurt Sonnet path discovery | c10 |
| Self-reflection on weaker models | no help for Claude 2 and Llama 2 | c09 |
| More few-shot examples against red herrings | no help | c15 |
| Persona prompts | ordinary persona raised fixation, slope 0.875 | d11 |
| Complex method prompts (SCAMPER, C-K) | no reliable novelty gain | c12 |
| Scale | no significant lead on divergent thinking | c20 |
| Delay or distractor in an LLM | never tested | d21, c23 |

## 6. Language models

### 6.1 How LLMs use these models in the literature

Almost all LLM work uses Wallas as framing or a coding scheme. No study tests incubation in an LLM (K16, a27, c23, d21). No study builds a full-Wallas agent against a stage-free baseline (c24).

| Study | How Wallas is used | Result |
|---|---|---|
| Saghi et al. 2026 (a25) | coding scheme for 20 programmers with Copilot (GPT 4.1) | fewer aha moments, shorter idea generation, solutions 44.9% more alike |
| Wan et al. 2024 (a26) | derived 3 stages (Ideation, Illumination, Implementation) from interviews, N=15, GPT-3 | descriptive only |
| Nguyen et al. 2026 (a24) | inspiration for a 2-stage prompt | about 12 vs 8 distinct high-utility tasks (K=50, Qwen3-235B) |
| Gu et al. 2025 (a23) | related work only; method is Boden-style combination | similarity +7 to 10% (similarity to later real papers) |
| Chen and Zhang 2026 (b24) | motivation only; no ablation of an incubation step | novelty by LLM judge; no numbers extracted |
| Nair et al. 2024 (a22, c04) | position paper mapping stages to CLARION | no experiments |
| Park et al. 2026 (c10) | divergence module resembles incubation after impasse (our reading, not a claim in the paper) | +20 points path discovery |
| Lin et al. 2025 (c06) | not framed as incubation | up to +13%, +18% |

### 6.2 How LLMs behave on the tasks

- **Fixation is real.** GPT-4 solved 6 walls with red herrings vs 59 with them randomised (c15). Same-model responses are above 0.8 similar (c14). Default GPT-4o accumulates categories at the human rate (1.023 vs 1.020); a reasoning model is more fixated than humans (0.895 vs 1.020) (d11, d12).
- **Resampling does not diverge.** Different models still overlap 71 to 82 percent (c14). A diverse pool needs structure, not more samples.
- **Models differ in failure style** (c29): broad-ideation models (Sonnet 4.6, Qwen3-235B) rotate within one mechanism; narrow models (GPT-5.4, Llama 4) produce few candidates. Path Discovery base: Llama 4 Maverick 13/56, Qwen3-235B 22/56.
- **Agent loops drift from exploring to exploiting** and creativity then correlates near zero with score (c19).
- **Scale does not fix divergence** (c20, d19).

### 6.3 What changed behaviour, by how much

- Triggered diverge/converge split: +10 to +11 of 56 on two models (about +20 points) (c10). Reflect alone gives about half of that (d15).
- Explore-then-constrain: about 1.5 to 1.6 times distinct tasks (a24). One model, no token matching.
- Title-first format: slope +0.33 on GPT-4o (d11).
- Stand-out instruction: cheapest (1.1x tokens), smaller gain (d13).
- Stratified plan: best diversity per token (d13).
- Sleep-time: up to +18% on predictable math (c06). Untested on creative tasks.

### 6.4 Caveats on all LLM numbers

- Mostly LLM-judged or embedding-judged. Judge-human agreement is r=0.41 to 0.52 (d18), and judges ignore context that changes human ratings.
- Most are one benchmark, one model, no token matching.
- Several 2026 items were read at abstract level only (b24, b25, c17 partly).
- No head-to-head of staged prompts against best-of-N or stratified plans at equal tokens (gap 8 is only half closed, d13).

## 7. What our agent should take

### Add now (established)

Nothing in this subfield is new to the schema. The established findings confirm existing parts. These are confirmations, not additions.

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| Use Wallas and Csikszentmihalyi names only as trace labels in logs, not as states or a fixed order | S9 / section 6 logging | [E] | K01, K03, K19; a01, a05, b12, b14 |
| Keep doubt and reframing tied to a failure signal, not a schedule. Incubation only helps after fixation | G1 (confirmed) | [E] | K06; b02, d09 |
| Do not add an incubation state or a "sleep on it" delay | section 4b (already listed; add the new evidence: Vul and Pashler, Nieuwenstein) | [E] | K09; b01, a16, a17 |
| Verification always follows a felt "aha" (a flash of certainty is not a pass) | G3 (confirmed) | [E] | a04, c16 |
| Do not use an aha phrase in the trace as evidence of insight | G10 (confirmed) | [E] | c16 |
| Separate generation from selection; generator never picks the winner | G8, S3, S7 (confirmed) | [E] | K12, K14, K18; c10, c21 |
| Samples from one model are alike; build diversity by structure | G4, S3 (confirmed) | [E] | K13; c14, d11 |
| Use multiple judges, pairwise comparison, a diversity metric and human spot checks when judging creativity in our own tests | section 6 logging / bench protocol | [E] | K18, K26; d18, d19, c18 |
| Hand early stages (problem restatement, idea generation) to program-controlled slots; let the model do implementation and verification | S1, S3 (confirmed) | [E] | K14; a25, b21, c02, c21 |
| Treat published creativity-technique effects as upper bounds | G7 (confirmed) | [E] | b06, b09 |

Suggested section 4b addition (needs a changelog line under section 8 rule 1): "Timed or distractor-based incubation: after misdirection only (Vul and Pashler), no effect otherwise; unconscious thought advantage failed to replicate (N=399)." The 4b row "Incubation by distraction" already exists and cites F03, F04; these are two further independent sources.

### Test first

Each item enters only if its test passes (see UNKNOWNS.md).

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| Fresh-context reset after a failed attempt (the LLM form of beneficial forgetting) | S6 / new operator or S5 variant | [S] | K07, K06; b02, b04, b05 |
| Triggered divergence vs always-on divergence | S6, O4, O6, O8, S3 open mode | [S] | K24, K12; c10, d15, d16 |
| Explore-then-constrain staging in open mode | S3 open mode | [S] | K11; a24, d14 |
| Title-first, revise-to-differ defixation format | S3 open mode | [S] | K22; d11, d12 |
| Population-referential "stand out" line and one-call stratified plan | S3 open mode | [S] | K23; d13 |
| Sleep-time notes before the question on predictable problem classes | memory, S0 | [S] | K15, K25; c06, d17 |
| Partial-progress ("intimation") signal from code to steer allocation | S0, G12 | [S] | a05, b10 |
| Trace coding by stage to check that loops, not order, predict quality | section 6 logging | [S] | K03; a25 |
| Conditional rule: no break or reset when no fixation is detected | G1 | [C] | K06, K21, K08 |

## 8. Concrete tests on our bench

All arms at equal total tokens (setup, reset and extra calls counted, G7). At least 100 items per arm where possible, because creativity effects have a wide prediction interval (b06). Use paired items and report effect with a bootstrap CI.

| # | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 | RAT items (compound and standard), plus Only Connect style walls with red herrings (c15). Items on which the plain model fails a first attempt | A: continue same context for a second attempt. B: fresh context with restated problem only. C: fresh context plus "ruled out" list. D: best-of-2 independent attempts | pass rate on the second attempt among first-attempt failures | B and D beat A. C may lose to B (b04, b05). Guess +5 to +10 points on fixated items, about 0 on non-fixated |
| T2 | Same items split into fixated (first attempt landed on a known red herring) and non-fixated | Reset step fired vs not fired, within each stratum | pass-rate difference per stratum | reset helps fixated, null on non-fixated (matches b02: .17 vs .08) |
| T3 | ARC-style or Brainteaser items with a check, and an open-ended ideation set (AUT, NoveltyBench) | Triggered divergence (after repeated same error) vs always-on divergence vs plain resample | pass rate (checked set); Vendi score plus pairwise human or two-judge originality (open set) | triggered at least equal on checked tasks at lower tokens; always-on wins on pure AUT (d16). A real trade-off may show |
| T4 | Open-ended tasks (NoveltyBench prompts, AUT, educational task generation) | A: plain sampling. B: CreativeDC explore-then-constrain. C: stand-out line. D: one-call stratified plan. E: title-first revise-to-differ. F: best-of-N with code selector | distinct clusters at K=50 (Vendi), quality floor from code or checker, tokens per distinct high-quality item | D and C best per token (d13). B about 1.5x over plain (a24). Whether B beats F at equal tokens is the open question |
| T5 | Math or code problems where the question is predictable from a context (stateful GSM-Symbolic style), then an open-ended question on a story or design brief | A: direct answer. B: sleep-time notes then answer. C: same total tokens spent as longer thinking | accuracy (math); pairwise quality and diversity (open set) | B beats C on math (c06). On open set expect null or loss (d17) |
| T6 | Mixed bench of 200 items across classes | Two-phase prompt (generate, then verify) vs four-phase (prepare, generate, pause, verify) vs Wallas five-stage prompt vs plain; equal tokens | accuracy and diversity | stage count adds nothing (K02). The pause stage costs tokens and loses |
| T7 | Existing traces | Passive stage coding of agent traces by state | rank correlation of generation share and loop count with final quality | loops and revisions predict quality; order does not (K03) |
| T8 | Our judge protocol | Two judge models, pairwise, plus Vendi plus 10 percent human sample | judge-human Spearman | pairwise at or above 0.6 and above absolute scoring (d18 r=.50, d19 0.80 on 30 items) |

## 9. What does not transfer, and why

- **Wall-clock delay and rest.** An LLM has no idle time between tokens. A pause adds nothing unless the context changes (K08, a11).
- **Unconscious work and mind wandering.** No evidence for it in models. The Baird gain came without more task thoughts (a11); the model analogue does not exist.
- **Fatigue recovery.** Models do not tire. Also unsupported in people (a09, b17).
- **Illumination as a mental event.** An "aha" in a model trace is a learned text pattern (c16). It is not a signal of progress.
- **Wallas order as a pipeline.** People loop (b12, b14, d08). An agent with the fixed order Prepare, Wait, Flash, Check would lose tokens.
- **Csikszentmihalyi's place effects** (ordered spaces vs novel spaces). No analogue; and evidence is interview narrative (d02).
- **Unconscious thought advantage.** Failed to replicate (a16, a17). Do not add a hidden or silent thinking step (K09).
- **Human training courses and meditation** (g=0.66 each, b07). Humans learn skills. A prompt does not train a model.
- **Multi-agent creativity gains** (Hu 2026, d=1.50, c17). Our G9 and G4 forbid debate and persona voters. Treat as sampling gain until shown otherwise at equal tokens.
- **Human-side findings on handing ideation to an LLM** (a25, c21). They concern people. For a single agent the transferable lesson is only the reminder that model-written ideas collapse in variety.
- **Self-selected eminent samples** (d03). Do not generalise to routine problem classes.

## 10. Open questions

1. Does a fresh-context reset after a failed attempt beat continuing, at equal tokens, only on fixated items? (No study; our test T1/T2.)
2. Is triggered divergence better than always-on divergence at equal tokens? (K24, no one has compared.)
3. Does CreativeDC replicate on other models and beat best-of-N at equal tokens? (d14.)
4. Does sleep-time compute help any creative or open task? (d17, authors say it needs predictable queries.)
5. Has the Sio and Ormerod meta-analysis survived modern bias tests? Is there a large preregistered incubation replication? (d10; limited search; rate limits hit.)
6. What exactly did Csikszentmihalyi's 91 interviews show for each phase? (Book not obtained.) What were N and statistics in Eindhoven and Vinacke (1952)? What is the content of Dodds et al. (2003)?
7. Do LLM judges and humans agree across stages of an idea's life (early vs late)? (Nobody tested.)
8. Are broad-ideation models and narrow-ideation models best served by different divergence operators? (c29 suggests so; no test.)
9. Does the "intimation" signal (partial pass, agreement rate) predict that an extra attempt will succeed? Our logs can answer.
10. Do the Baird printed statistics and the Dijksterhuis and Meurs creativity effects survive? (a10 stats questionable; a15 unopened.)

## 11. Sources

[V] opened and read this session. [M] snippet, secondary description or abstract only.

Founding and human-side:
- [V] Wallas (1926) The Art of Thought. https://archive.org/details/dli.ernet.507402 (a01 to a04)
- [V] Sadler-Smith (2015) Wallas' four-stage model of the creative process: more than meets the eye? Creativity Research Journal 27, 342-352. https://openresearch.surrey.ac.uk/view/pdfCoverPage?instCode=44SUR_INST&filePid=13140358330002346&download=true (a05, a06, b10, b11)
- [M] Csikszentmihalyi (1996) Creativity: flow and the psychology of discovery and invention. https://archive.org/details/creativityflowps00csik (a19, d02; book not opened)
- [V] CHI '25 paper "Making the Write Connections" (arXiv 2502.13320), five-phase table. https://arxiv.org/pdf/2502.13320 (d01)
- [V] Illuminating artistic processes toward transdisciplinary discourse (PMC5681488). https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5681488/ (d03)
- [V] Creativity unpacked, school handout. https://www.sas.edu.sg/uploaded/SAS/Learning_at_SAS/HS/Library/docs/Conference/creativity_unpacked.pdf (d04)
- [M] SuperSummary / Goodreads summaries of Csikszentmihalyi (1996). https://www.supersummary.com/creativity-mihaly-csikszentmihalyi/summary/ (d02)
- [V] Sio and Ormerod (2009) Does incubation enhance problem solving? Psychological Bulletin 135, 94-120. https://gwern.net/doc/psychology/writing/2009-sio.pdf (a07 to a09, d05)
- [V] Baird et al. (2012) Inspired by distraction. Psychological Science 23, 1117-1122. https://www.cmhp.ucsb.edu/sites/default/files/2018-12/Baird%20et%20al.%20(2012)%20Inspired%20by%20distraction.pdf (a10, a11)
- [V] Gilhooly (2016) Incubation and intuition in creative problem solving. https://pmc.ncbi.nlm.nih.gov/articles/PMC4956660/ (a12)
- [V] Yuan and Shen (2016) Commentary. https://pmc.ncbi.nlm.nih.gov/articles/PMC5110525/ (a13)
- [V] Ritter and Dijksterhuis (2014) Creativity, the unconscious foundations of the incubation period. https://pmc.ncbi.nlm.nih.gov/articles/PMC3990058/ (a14, d06)
- [M] Dijksterhuis and Meurs (2006) Where creativity resides. Consciousness and Cognition 15. via https://pmc.ncbi.nlm.nih.gov/articles/PMC3990058/ (a15)
- [V] Nieuwenstein et al. (2015) Unconscious thought advantage meta-analysis and replication. JDM 10, 1-17. https://www.cambridge.org/core/services/aop-cambridge-core/content/view/A31405A97BC221C10153E9CF78A94DB6/S1930297500003144a.pdf/on-making-the-right-choice-a-meta-analysis-and-large-scale-replication-attempt-of-the-unconscious-thought-advantage.pdf (a16, a17)
- [V] Gabora (2018) The role of engagement, honing, and mindfulness in creativity. https://arxiv.org/pdf/1812.02870 (a18, d07)
- [M] Eindhoven and Vinacke (1952) Creative processes in painting. J. General Psychology 47:139-164. https://doi.org/10.1080/00221309.1952.9710660 (d08)
- [V] Vul and Pashler (2007) Incubation benefits only after people have been misdirected. Memory and Cognition 35(4). http://www.evullab.org/pdf/VulPashler-MC-2007.pdf (b01 to b03)
- [V] Beda and Smith (2018) Chasing red herrings. Memory and Cognition 46. https://link.springer.com/content/pdf/10.3758/s13421-018-0799-3.pdf (b04, b05)
- [M] Kohn and Smith (2009) Partly versus completely out of your mind. J. Creative Behavior 43. https://onlinelibrary.wiley.com/doi/abs/10.1002/j.2162-6057.2009.tb01309.x (b18)
- [M] Morrison et al. (2017) The experience of insight follows incubation in the compound remote associates task. https://onlinelibrary.wiley.com/doi/abs/10.1002/jocb.96 (d09)
- [V] Haase, Hoff, Hanel and Innes-Ker (2025) Creativity enhancement methods for adults. https://edoc.hu-berlin.de/bitstreams/957e5d97-99fb-4c1d-91ac-48b7ccf9032a/download (b06 to b09; numbers from first pass, not re-opened in the critique)
- [V] Botella, Zenasni and Lubart (2018) What are the stages of the creative process? https://www.frontiersin.org/articles/10.3389/fpsyg.2018.02266/pdf (b12, b13)
- [V] Glaveanu et al. (2013) Creativity as action. https://www.frontiersin.org/articles/10.3389/fpsyg.2013.00176/pdf (b14, b15)
- [V] Allen and Thomas (2011) A dual process account of creative thinking. http://eprints.bournemouth.ac.uk/21341/4/A_Dual_Process_Account_of_Creativity_(Allen__Thomas).pdf (b16, b17)
- [V] Exploring the creative process: psychometric and eye-tracking approaches. https://www.frontiersin.org/articles/10.3389/fpsyg.2018.01931/pdf (b26)
- [V] Helie and Sun (2010) Incubation, insight, and creative problem solving. https://ccn.psych.purdue.edu/papers/Helie-Sun-EII.pdf (c05, a21)
- [M] Gizzi et al. (2022) Creative problem solving in AI agents, survey. https://doi.org/10.1613/jair.1.13864 (c26)
- [M] Sio and Ormerod DOI record. https://doi.org/10.1037/a0014212 (c25)
- [M] Search results for post-2015 incubation re-tests. https://api.openalex.org/works?search=incubation+meta-analysis+replication (d10)

LLM and AI:
- [V] Saghi, Huang and Chattopadhyay (2026) Like taking the path of least resistance. https://arxiv.org/pdf/2605.13776 (a25, b19 to b21, c01, c02, c28)
- [V] Wan et al. (2024) It felt like having a second mind. https://arxiv.org/pdf/2307.10811 (a26, b22, c22)
- [V] Nguyen, Tschiatschek and Singla (2026) CreativeDC. https://arxiv.org/pdf/2512.23601 (a24, b23, c08, d14)
- [V] Gu et al. (2025) LLMs can realize combinatorial creativity. https://arxiv.org/pdf/2412.14141 (a23, c03)
- [V] Nair, Gizzi and Sinapov (2024) Creative problem solving in LLMs and vision models. https://arxiv.org/pdf/2405.01453 (a22, c04)
- [V] Chen and Zhang (2026) research idea generation, combinatorial innovation. https://arxiv.org/pdf/2604.20548 (b24; no extracted numbers)
- [M] Lin et al. (2026) From LLM hallucinations to inspiration. https://arxiv.org/pdf/2611.12337 (b25; abstract and first page)
- [V] Lin et al. (2025) Sleep-time compute. https://arxiv.org/pdf/2504.13171 (c06, c07, d17)
- [V] Tian et al. (2025) MacGyver. https://arxiv.org/abs/2311.09682 (c09)
- [V] Park, Baek, Park and Lee (2026) Beyond one path (MUTATE, ReDNA). https://arxiv.org/pdf/2605.28465 (c10, c11, c29, d15, d16)
- [M] Park et al. judge validation numbers via search summary. https://arxiv.org/abs/2605.28465 (d20)
- [V] Carichon et al. (2026) IDEAFix. https://arxiv.org/abs/2606.00875 (c12)
- [V] Ibrahim, Azad and Baten (2026) Anchorless diversification. https://arxiv.org/pdf/2605.30150 (c13, d13)
- [V] Jiang et al. (2026) Artificial Hivemind. https://arxiv.org/abs/2510.22954 (c14)
- [V] Alavi Naeini et al. (2023) LLMs are fixated by red herrings. https://arxiv.org/abs/2306.11167 (c15, d21)
- [V] DeepSeek-AI (2025) DeepSeek-R1. https://arxiv.org/abs/2501.12948 (c16)
- [V] Hu et al. (2026) Multi-agent AI systems outperform human teams in creativity. https://arxiv.org/abs/2605.17885 (c17)
- [V] Tutone, Franceschelli and Musolesi (2026) Limits of automatic evaluation of creativity. https://arxiv.org/abs/2608.23705 (c18)
- [V] Bhushan, Zhang and Wang (2026) Can LLM agents discover? https://arxiv.org/abs/2608.30047 (c19)
- [V] Hou et al. (2026) CreativityPrism. https://arxiv.org/abs/2510.20091 (c20)
- [V] Kumar et al. (2025) Human creativity in the age of LLMs. https://arxiv.org/abs/2410.03703 (c21)
- [V] Deng, Brucks and Toubia (2026) A cognitive framework for idea diversity in LLMs. https://arxiv.org/pdf/2602.20408v2 (d11, d12)
- [V] Lyu, Kim, Xiao and Luan (2026) Why LLMs and humans converge and diverge in evaluating creativity. https://arxiv.org/pdf/2607.22218 (d18)
- [V] Tan et al. (2026) Automated creativity evaluation of language models. https://arxiv.org/pdf/2606.11762 (d19)
- [M] Language models need sleep (arXiv 2606.03979), snippet only. https://arxiv.org/abs/2606.03979 (c27)
- [M] Searches finding no LLM incubation test (a27, c23, c24, d21); no source URL beyond https://export.arxiv.org/api/query

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 8 established claims: 6 confirmed as written, 2 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **A10.09-K03** (now single-source: the sources are not independent). Numbers verified (100/96.4/92.9/57.1 percent, N=28; 60 interviews), but both substantive sources are from the same Lubart/Botella Paris group, and the Gabora source contains no supporting numbers.
- **A10.09-K26** (reworded: the sources support less). Numbers match (r=0.50, 0.41-0.52, N=1,103 ideas; N=1,195 participants; Spearman 0.80 on 30 items), but 'pairwise judging fared better' compares a different study, task and statistic on only 30 items, the judged models are small variants (e.g. Claude Haiku 4.5, Gemini 2.5 Flash-Lite), and the Use-several-judges advice is not in the sources. Corrected claim: LLM creativity judges (six small commercial models) correlate only moderately with human raters (aggregate Pearson r=0.50 on 1,103 ideas; per model 0.41 to 0.52) and largely ignore contextual information that significantly changes human ratings (N=1,195 participants); a separate study found an LLM pairwise novelty judge matched human rankings on 30 MacGyver solutions (Spearman 0.80), which is not directly comparable. The advice to use several judges, pairwise comparison, a diversity metric and human spot checks is a design recommendation, not a finding.
- **A10.09-K06** (now single-source: only one opened source, code check).
