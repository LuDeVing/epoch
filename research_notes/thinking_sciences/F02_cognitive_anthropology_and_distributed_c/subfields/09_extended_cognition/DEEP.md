# Extended cognition: deep document

*Subfield F02.09. Files in this folder: evidence_a-d.jsonl (ids a01-a26, b01-b25, c01-c25, d01-d23), claims.jsonl (K01-K29), critique.md. Status tags: [E] established, [S] single-source, [C] contested. Schema parts refer to SCHEMA.md (G1-G12, S0-S9, O1-O8, section 4b, section 5 memory).*

## 1. What it is

Extended cognition is the claim that a mind is not always inside the head. When a tool or another person is coupled to a thinker in a reliable two-way loop, the whole coupled system can be one cognitive system. Clark and Chalmers (1998) put it as a thesis about belief: a notebook can hold a person's beliefs if it plays the same role that memory plays for someone else (a01, a03).

The subfield sits next to Hutchins' distributed cognition, but it is a philosophy thesis, not an empirical programme. It has almost no data of its own. The one empirical anchor in the founding paper is the Tetris rotation numbers, and those are second-hand from Kirsh and Maglio 1994 (a02).

Three things get lumped under the label, and this document keeps them apart.

1. **The thesis.** Does cognition literally extend into tools? Contested, and no experiment decides it (K01, K02, K29).
2. **Human offloading studies.** Does using a tool (search, GPS, a phone, an AI model) change what people remember and can do alone? These are often cited as tests of the thesis. They are not. They test offloading effects. Many famous results here are weak or failed replication (K14, K15, K28).
3. **LLM systems that use external state.** Scratchpads, tool calls, memory stores, reflection buffers, retrieval. These work by measured effect and need no philosophy (K03-K09, K20, K25, K26).

For our agent the useful reading is the weak one: the scaffold (files, tests, stores, code) is part of the thinking system, so it should be designed and audited as part of the cognition. The question is not "is it really mind?" but "does this loop, at equal tokens, beat the plain model?" That is G7.

Where this overlaps with other subfields in this series: offloading (03), external representations (06), epistemic action (07), transactive memory (11, not covered here), multi-agent roles (G9), activity theory (10). This document refers to them and does not repeat them.

## 2. History and theories in depth

### 2.1 Founding paper (a01-a05)

Clark and Chalmers 1998, "The Extended Mind". Verified by reading the full text (a01).

- **Active externalism.** If the world is coupled to a person in a two-way loop and plays an active causal role, the whole is a cognitive system. Remove the external part and competence drops, as if part of the brain were removed.
- **Three Tetris cases.** (1) Mental rotation in the head. (2) The player can choose a mental rotation or a button press on screen. (3) A neural implant does the rotation. The authors say these are the same kind of cognition. Numbers quoted from Kirsh and Maglio 1994: physical rotation about 100 ms plus about 200 ms to select the button (about 300 ms); mental rotation about 1000 ms. Roughly 3 times faster. The original Kirsh and Maglio paper was not opened (a02). Kirsh and Maglio's key point was that players rotate to find out whether a shape fits, not just to place it. That is an "epistemic action" (see subfield 07).
- **Otto and Inga (a03).** Inga remembers the museum is on 53rd Street. Otto has Alzheimer's and looks it up in a notebook. Both walk to the street. The notebook entry plays the same role as Inga's memory, so Otto believed the address before looking. The twin case (a wrong entry, 51st Street) changes his behaviour, so the entry drives action. This is the **parity principle**: if a process would count as cognitive were it in the head, it counts when outside.
- **Four conditions (a04).** The notebook counts because (1) it is a constant in Otto's life, he rarely acts without it; (2) it is directly available; (3) he automatically endorses what he reads; (4) the entry was consciously endorsed in the past. The authors say the fourth is arguable. Reliability need not be perfect: Inga fails when drunk or asleep. These are features of the central case, not necessary and sufficient conditions. A guidebook consulted once would not qualify.
- **Social and linguistic extension (a05).** Another person may hold part of one's beliefs if trust, reliance and accessibility are high. Language is the main carrier of this coupling. The authors also argue the self extends.

Backward lineage: Hutchins' distributed cognition (ship navigation, cockpits; see subfield 01 and 05), Kirsh and Maglio's epistemic action, Wilson's wide computationalism (a08).

### 2.2 The main critiques (a08-a10; all via the Stanford Encyclopedia, original papers not opened)

- **Adams and Aizawa (2001-2010): marks of the cognitive.** Two marks. (1) Cognitive states have intrinsic, non-derived content; notebook words have derived content (they mean something only because a reader gives them meaning). (2) Cognitive processes must be uniform enough to be one science; brain-plus-tool would be a "motley" (a09).
- **The coupling-constitution fallacy** (same authors). A causal link between X and a cognitive process does not make X part of the process. Their example: a bowling ball's spin is causally tied to pins falling, but the spin does not extend into the lane.
- **Rupert (2004, 2009): embedded, not extended.** The weaker hypothesis, that cognitive systems use tools, explains all the data and is "significantly less radical". Otto's and Inga's retrieval processes also differ too much to be one kind (a10).
- **Clark's replies.** Brains are "cognitively impartial" about where operations run (Clark 2008, quoted in a10). Brains also contain processes without non-derived content (Clark 2010).

Status: no decisive empirical test. In 2026 no operational version of Adams and Aizawa's non-derived-content test for agent memory was found; recent agent papers set the dispute aside and test outcomes (K29, d06, d23).

### 2.3 Later work (a06, a07, c19-c21, d23)

- **Clark 2025, "Extending Minds with Generative AI" (a06, a07, c19).** Opened in full. Clark applies the thesis to LLMs. Generative AI can extend minds, not replace them, depending on the shape of each human-AI loop. He urges metacognitive skill (what to trust, when to offload) and "extended cognitive hygiene". He cites a Go study (Shin et al. 2023, PNAS) where human move novelty rose after superhuman AI, FunSearch (an LLM plus a filter that rejects useless suggestions) as a good loop, and "Digital Andy", a retrieval-augmented GPT built over his recent writing. He accepts that GPS harms unaided navigation, that search inflates felt knowledge, and that people store search cues rather than facts. His reply: these are losses only if the external store is fragile, false or misleading. That reinterprets the data. It is not a test. His reference list has Sparrow et al. dated 2007 (a typo for 2011).
- **Smart 2025 (c20) and a Synthese 2025 paper (c21).** Seen only as search snippets. Claimed content: an LLM's own weights map to Inga, retrieval maps to Otto's notebook; and if the model already knows the author's work in its parameters, parity with Otto is weakened. Not opened, do not rely on them.
- **Margondai et al. 2026 (d23).** Position paper. A capable LLM may fail the "automatic endorsement" condition, so it is better framed as an "AI extender" needing calibrated trust. No measurements.
- **Cognitive architectures vocabulary (c09).** CoALA frames agents with working and long-term memory and a split between internal (memory) and external actions. It does not mention the extended mind. The link is made by later papers (c01, c07).

### 2.4 The AI-and-skill literature that borrows the frame

Most "extended mind and AI" empirical work is really about human offloading harm (Bastani, Shen and Tamkin, Kosmyna, Gerlich, Lee). Section 3 and 5 sort these by quality. They test whether a user keeps skill after using a tool, which is a question about the human, not about whether the tool is part of the mind.

## 3. Core findings with exact numbers

Status: [E] established, [S] single-source, [C] contested. Evidence ids refer to the jsonl files. "Opened" means read this pass.

### 3.1 Theory and human offloading

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Extended mind has no direct data; Tetris anchor is second-hand | physical rotation about 300 ms vs mental about 1000 ms | Clark and Chalmers 1998 via Kirsh and Maglio 1994 (a01, a02) | [S] K01 |
| Critiques unresolved; embedded reading explains same data | no experiment | Adams and Aizawa; Rupert via SEP (a08-a10) | [C] K02 |
| Google effect priming (Sparrow 2011 Exp 1) failed replication | SSRP failed; Hesselmann BF01=5.07 for null, N=89 (planned 117); RTs 825 vs 821 ms | d09, d11 | [E] that it failed; K28 |
| Original Sparrow sample unclear | reported F(1,66)=5.02, p<.03 on post hoc four-word subset; 46 vs 69 participants | d10 (second-hand, original unread) | [C] |
| Camerer replication project | 13 of 21 (62%) replicated; effect about 50% of original; samples about 5x | Camerer 2018 (a12, d11) | [E] base rate |
| Google-effect meta-analysis | 22 articles, 30,889 participants; cognitive load d=0.73 [0.22,1.24]; behaviour d=0.39 [0.16,0.61]; self-esteem d=0.91; cognitive measurement d=0.56 [-0.15,1.28] not significant | Gong and Yang 2024 (a13) | [C] heterogeneous outcomes, d up to 4.38 |
| Brain drain meta-analysis | 22 studies, 43 effects; g=-0.14 [-0.24,-0.03], I2=62%; memory -0.23; attention -0.07 (ns); Asia -0.39, N. America -0.03 | a14 | [C] |
| Brain drain direct replication | N=383; location F(2,377)=0.10, p=.91, partial eta2=.001 | Ruiz Pardo and Minda 2022 (d12) | [E] failed |
| GPS habit and unaided navigation | N=50; r=-0.22 [-0.41,-0.01]; two-probe average r=-0.20 [-0.41,0.01]; longitudinal n=13 | Dahmani and Bohbot 2020 (a16) | [S] weak, correlational K16 |
| LLM essay writing and recall | 54 (18 per arm); 83.3% (15/18) of LLM group could not quote own essay vs 11.1% (2/18); p<.001; session 4 n=18 | Kosmyna 2025 (a17, c15) | [C] preprint K13 |
| Survey correlations of AI use and critical thinking | N=666; r=-0.68 (AI use), r=-0.75 (offloading); mediation indirect b=-0.25 | Gerlich 2025 (a18, b18) | [C] self-report K12 |
| Worker survey | 319 workers, 936 examples; critical thinking enacted in 59.29%; less effort with AI 55-79% by level | Lee 2025 (c14) | [C] self-report |

### 3.2 AI use and later unaided skill

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Unguarded GPT harmed later exam, tutor did not | about 1,000 students, about 50 classes; practice +0.137 (+48%) base, +0.361 (+127%) tutor; exam -0.054 (-17%, significant) base, -0.004 tutor | Bastani 2025 PNAS (b13, c18) | [E] one school, one subject; correction only affiliation |
| Adult coding task | n=52 (26 per arm); quiz -15.4% (4.15 of 27), d=0.738, p=0.010; no speed gain | Shen and Tamkin 2026 (b15) | [S] small |
| Use pattern predicts learning | low (<40%): delegation n=4, progressive reliance n=4, iterative debugging n=4; high (>=65%): hybrid n=3, conceptual inquiry n=7 | b16 | [S] exploratory |
| Adult online replication | Exp 1 N=354 d=-0.45; Exp 2 N=585 d=-0.20; Exp 3 N=168 d=-0.42; answer-seekers 0.65 vs 0.77 control (d=-0.36); hint users 0.76 vs 0.77 | Liu 2026 (d19) | [C] crowd samples |
| No overall harm when AI gives solutions only on request | N=704; OR=0.80 [0.42,1.51]; metacognitive feedback: offloading OR=0.47, unaided OR=1.51 | Maier 2026 (d20) | [C] |
| Lab null; use type matters | Study 2 N=107 post-test 9.0 vs 7.9 (ns); Study 3 N=69; field 6,594 observations; 42% of solution requests came with no attempt first | Lehmann 2025 (d21) | [C] |
| Essay score rises, knowledge does not | N=117; essay F=4.549, p=0.005; knowledge F=0.913 p=0.438; transfer F=0.019 p=0.996 | Fan 2025 (c17) | [S] |
| Field productivity | N=5,179 agents; +14% overall, +34% novices, minimal for high skill; 2-month AI agents match 6-month untreated | Brynjolfsson 2023 (b19, b20) | [S] observational |
| Novices | 21 students; 9 with prior and 8 with new metacognitive difficulty | Prather 2024 (b17) | [S] qualitative |

### 3.3 Human trust and reliance in human-AI teams

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Forcing a step before the AI answer helps a little | N=199; correct on AI-wrong items 0.03 simple vs 0.09 forcing (d=0.37); carb source 0.08 vs 0.27 (d=0.66); overrelied 0.64 vs 0.48 (d=0.36, p=.003); humans+AI still below 75% AI alone | Bucinca 2021 (b01, b02) | [E] with K17 |
| Best designs rated worst | trust 3.91 vs 3.72 (ns); high need-for-cognition chi2(2)=13.12 p=.001; low NFC chi2(2)=2.01 ns | b03, b04, b21 | [S] K19 |
| Explanations help only if they cut checking cost | 5 studies, N=731; hard tasks effect 1.74 [0.89,2.76]; easy 0.16 [-0.31,2.17]; highlights beat written text | Vasconcelos 2023 (b05-b07, b22) | [E] |
| Explanations do not give complementary teams | prior studies: deceptive reviews human 51.1 / AI 87.0 / team 74.6; own studies n=100 per condition, no team gain | Bansal 2021 (b08, b25) | [E] |
| LLM prose inflates human confidence | N=301; human ECE 0.264 vs model 0.104 (GPT-3.5); AUC 0.589 vs 0.751; participants agreed with LLM in 82% of MC | Steyvers 2025 (b09, b10, b23) | [S] |
| Matching explanation wording to true confidence narrows gaps | BF>100, 6.48, >100 over experiments 2a-c; people who changed answer had accuracy 33% vs LLM 39% | b10 | [S] simulated selection K18 |
| Explanations raise agreement right or wrong | N=308; agreement 78.2% vs 67.2%; accuracy 67.2% when LLM correct vs 21.8% when wrong; inconsistency: 30.3% vs 16.7% accuracy; 189 of 308 never opened a source | Kim 2025 (b11, b12, b24) | [S] |

### 3.4 LLM systems with external state

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Scratchpad enables multi-step computation | trained 1-8 digit addition, tested on 9-10 digit: without scratchpad fails at all sizes; with scratchpad improves with size; polynomial eval 8.8% vs 20.1% (few-shot), 31.8% vs 50.7% (fine-tuned) | Nye 2021 (a21, c10) | [S] K03 |
| Part of chain-of-thought gain is plain compute | 34M model; 3SUM len 12 66% vs 100% with filler; 2SUM-Transform CoT 95.1, filler 93.6, none 78.7 (best of 5; majority 63) | Pfau 2024 (d01) | [S] synthetic |
| Tool-interleaved reasoning | HotpotQA EM/Fever: CoT 29.4/56.3, Act 25.7/58.9, ReAct 27.4/60.9, CoT-SC then ReAct 34.2/64.6; CoT hallucination 56% vs ReAct 0% in failure analysis | Yao 2023 (a22, c11) | [S] K04 |
| Tools substitute for scale | Toolformer 6.7B LAMA 33.8/11.5/53.5 vs GPT-3 175B 26.8/7.0/39.8; GPT-J 17.8/4.9/31.9 | Schick 2023 (a23) | [S] K05 |
| Managed memory beats fixed context on own task | DMR 38.7 to 66.9 (GPT-3.5), 32.1 to 92.5 (GPT-4), 35.3 to 93.4 (GPT-4 Turbo) | MemGPT (a20, c13) | [E] with caveat K06 |
| ...but not on a neutral benchmark | overall: GPT-4o-mini long context 42.3, MemGPT 28.3, Mem0 21.1, Zep 24.0, MIRIX 26.2, HippoRAG-v2 41.6; stale-fact overwrite at most 28% | MemoryAgentBench (d14) | [E] K26 |
| Memory components add believability | TrueSkill mu: full 29.89, no reflection 26.88, no reflection or planning 25.64, human crowd 22.95, none 21.21; d=8.16 worst vs full; 100 raters | Park 2023 (a19) | [S] K08 |
| Reflection buffer | HumanEval 91.0 vs 80.1; ALFWorld 130 of 134; Leetcode Hard 77.1 vs 80.1 (worse) | Reflexion (a25, c12) | [E] K09 |
| Skill library | 3.3x items, 2.3x distance, up to 15.3x faster milestones; ablation plateaus; 3 seeds | Voyager (a24) | [E] with K09 |
| Retrieval inside attention | perplexity 6.091 to 6.143 vs truncation 6.207 to 6.477; EM Llama2-70b+RAG 59.34% vs GPT-4 52.28% at 2k; 50.00 vs 43.29 at 16k | Extended Mind Transformers (a26, c05, c06) | [S] K20 |
| Store latency controls redundant work | redundant actions 0.0 of 12 (100 us) to 7.2 of 12 (110 ms), p=0.0079; guard precision and recall 1.0 | Memory in the Loop (c04, d06) | [S] K25 |
| Window failures predictable; notes beat ungated memory | window-only recall 0/5 on 4 models; notes 5.0; memory 3.6-4.8; with dedup gate 4.8-5.0; gate blocked 109 duplicates, 0 genuine facts lost; 47% of saves lost to a write race before an ID fix (c22) | c02, c03, c25 | [S] K07 |
| Learned memory skill | Crafter 25.0 to 47.27%, MiniHack 7.5 to 27.5%, NetHack 0.42 to 1.57%; writes-without-search NetHack 4.66 to 1.31 | AutoMem (c07, c08) | [S] |
| Voluntary memory reads do not happen | 0 memory operations in 114 turns; injected delivery 138/138 compact-resumes; conversation-only facts absent in 106 of 108 compactions; 39% of re-reads refetch paid content | Saha 2026 (d07) | [S] n=1-3 per arm |
| Add-all memory flattens | AgentDriver strict: none 85.40 (memory 904), periodic 80.80 (310), history-based 89.60 (788), combined 85.50 (188) | Xiong 2025 (d13) | [S] |
| Retrieval vs long context | LC beats RAG by 7.6% (Gemini-1.5-Pro), 13.1% (GPT-4O), 3.6% (GPT-3.5); Self-Route uses 61% (GPT-4O), 38.6% (Gemini) of tokens, accuracy -0.2 and -2.2 | Li 2024 (d22) | [S] |
| Cognitive Workspace | memory reuse 58.6% vs 0% for RAG by construction; 17-18% net efficiency | d08 | [S] author metrics |

### 3.5 Verification and role splitting

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Same-model review does not fix errors | GPT-3.5 CommonSenseQA 75.8 to 38.1; GPT-4 GSM8K 95.5 to 91.5 and 89.0; with oracle labels 95.5 (GPT-3.5) and 97.5 (GPT-4); debate 83.2 at 6 responses vs SC 85.3 | Huang 2024 (d15) | [E] |
| Tool checks help | AmbigNQ F1 CoT 44.2 to CRITIC 50.0, w/o tool 42.0; HotpotQA 33.7 to 38.7, w/o tool 34.9; hallucination 36% to 7%; wrong change of a correct answer 10%; refusals 2% to 12% | CRITIC (d16) | [E] K27 |
| Running tests beats critique | 15 tasks: single 73.3%; reasoning-only 86.7% (2,643 tokens); proposer-reviewer 93.3%; critique 13/15; critique+test execution 14/15 at 2,643 vs 7,100 tokens; VLM judge called 14 of 15 broken figures perfect | Li and Shi 2026 (d05) | [S] n=15 |
| Single agent matches or beats five multi-agent designs at equal thinking tokens | Qwen3, R1-Distill-70B, Gemini 2.5; budgets 100-10,000; gains flatten after 1,000-2,000 tokens | Tran and Kiela 2026 (d02) | [C] with d03 |
| Self-consistency vs debate | SC matches or beats debate in 93% of 980 matched settings; but debate leads one long chain at matched generated tokens | Nguyen 2026 (d03) | [C] |
| Multi-agent gains vanish with equal sampling | 72 baseline cells mean gap -0.036, negative in 64; 53 of 123 contrasts become nonpositive | PACE (d04) | [S] audit, single author |
| Debate loses to CoT and SC | 36 configs; SoM etc. beat CoT in about 15%; Heter-EoT +8.2% | Zhang 2025 (d17) | [E] with G9 |
| Gains shrink with stronger base | about 10% to about 3%; 4x-220x prefill tokens | Gao 2025 (d18) | [S] |

## 4. Mechanisms and models

Each mechanism is given in a form an engineer could build.

### 4.1 The Clark and Chalmers criteria as design variables

Treat the four conditions as four measurable properties of any external store in the loop. Only the first three have been varied in an agent study (d06).

| Criterion | Engineering variable | How to measure | Evidence |
|---|---|---|---|
| Constant | The loop consults the store on every action or turn (or every action of a defined class). | Read count per turn. | d07: voluntary reads were 0 in 114 turns; injected delivery worked every time. d06: store written 17 times, read once. |
| Directly available | Read latency and read size inside the time or token budget of one step. | Round trip in ms; tokens injected. | d06: redundant actions 0.0/12 at 100 us, 1.4-1.6 at +15 ms, 4.0-4.4 at +30 ms, 6.2 at +50 ms, 7.2 at +110 ms. |
| Automatically endorsed | Retrieved content is used without a re-check step, so it must have been vetted at write time. | Fraction of retrieved items acted on; fraction of acted items that were wrong. | Kim (b11): people accept explanation-bearing answers 78.2% even when wrong; no agent study measures it directly. |
| Previously endorsed | Write only after a check passed. | Fraction of stored items that passed a check at write time. | Never varied. Voyager stores verified code only (a24); Reflexion stores reflections tied to test failures (a25). |

Read-in-loop is the load-bearing piece. A store the loop does not read is decoration, even if it is cheap and correct.

### 4.2 Scratchpad as working memory (a21, c10, d01)

Mechanism: the model writes intermediate state as tokens, and later steps attend to it. Implementation: prompt or train the model to emit state per step; place the state in a fixed field the program can parse. Two separate effects are mixed together in published gains.
1. Content: the written steps carry information the model cannot hold in one pass (carries in addition, polynomial terms).
2. Compute: extra tokens are extra forward passes. Filler dots recovered about 90% of the chain-of-thought gain on 2SUM-Transform (d01), but only after dense training and on a 34M model.

So any scratchpad claim needs a same-length filler arm (GAP 1 is only partly closed; see section 8).

### 4.3 Tool loop (ReAct, CRITIC, Toolformer) (a22, a23, d16)

Loop: thought, action on an external source, observation, thought. The observation is new information. Implementation: a dispatcher that executes the action, returns the real output, and appends it. Grounding cut hallucination in the failure analysis (CoT 56% vs ReAct 0% of failures) but ReAct alone did not beat CoT on HotpotQA (27.4 vs 29.4). The hybrid (CoT-SC then ReAct as fallback, or the reverse) was best (34.2). CRITIC adds a verify step: query a tool on the claim, compare, revise only if the evidence conflicts. About 3 revision rounds were used. It caused 10% wrong changes of correct answers, so require cited evidence before any change (this is G2).

### 4.4 Memory store with write filter and wired reads

Design from c02-c04, d06, d07, d13, d14:
- **Write side.** Similarity gate before saving (0.70 in c03: 109 duplicates blocked, 0 genuine facts lost, store size 7-17 down to 4-12). Save only items that passed a check (Voyager). Score stored items by later outcome and delete low-utility ones (d13: history-based deletion 85.40 to 89.60). Do not use an unvetted LLM judge as the gate (d13).
- **Read side.** Inject by code at fixed points (d07), do not rely on the model choosing to read. Keep the read window above the store size or the gate will not prevent loss: all 18 misses in c02 came from stores of 11-17 items and k=8 reads.
- **Overwrite.** An explicit overwrite and provenance step for facts that change. Every method tested stays at 28% or below on multi-hop stale-fact overwrite (d14).
- **Compaction.** Facts held only in conversation vanish at summarisation (absent in 106 of 108 forced compactions). Keep state in a program-owned store (138/138 delivered).
- **Loop guard.** Before an action, compare normalised action lines to the store of past actions; skip repeats. Precision and recall 1.0 on 24 alerts if lookup fits the budget (c04).
- **Failure modes.** Write races with network embedding lost 47% of saves before an ID fix (c22). Error propagation: output similarity tracks input similarity near r=1, so wrong entries get copied (d13).

### 4.5 Verification: the external signal rule

Only a check that brings in new information changes accuracy reliably (K27).
- Works: tests run on code (14/15 at 2,643 tokens per task, versus critique at 7,100 tokens); search or calculator checks (CRITIC); oracle labels (d15).
- Fails: same-model self-review (d15); a screenshot judge from a model that missed 14 of 15 broken figures (d05).
- Cost control: pick checks that are cheap to verify. Human data says the same: verification cost decides reliance (Vasconcelos b05).

### 4.6 Human-facing reliance model

Reliance is a strategy: compare the cost of checking against the cost of doing the task, plus the payoff (b05, b06). Implications for any human-facing mode: make output checkable (highlights over prose), force a pre-commit step on high-stakes items (b01), show confidence matched to measured accuracy (b10), and hand hints or explanations rather than answers where the human must keep skill (b13, d19, d20).

### 4.7 Distributed cognition across agents

Hutchins' idea is that the unit of cognition is the team plus artefacts. For LLMs, the equal-token evidence says splitting work across role agents does not help unless the split brings new information (code execution in AgentVerse HumanEval) or model diversity (Heter-EoT +8.2%) (d17). Independent sampling with a vote is the stronger baseline than debate (d03, d04, d15).

## 5. What holds up

### 5.1 Holds up

- **External signals beat internal review.** Tool or test feedback improves answers; same-model critique does not (d15, d16, d05). [E]
- **External state has to be read by the loop.** Cheap reads and wired consultation matter more than having a store (d06, d07, c04). Single-source for the exact numbers, but several papers point the same way.
- **Window-only memory fails predictably.** When the span of needed facts exceeds the window, recall is 0/5 and notes or memory fix it (c02, c25). Deterministic task, still a safe mechanism claim.
- **Write-side hygiene helps.** Dedup gate, utility deletion, strict evaluators (c03, d13). Single-source each.
- **Managed memory gains are task-specific.** MemGPT shows 32.1 to 92.5 on its own task but 28.3 vs 42.3 for plain long context on a neutral benchmark (a20, d14). [E] that neither result alone is the answer.
- **Offloading to AI can harm unaided skill when the user takes answers.** Bastani (b13) is the largest randomised study, and adult online experiments point the same way (d19). Harm is concentrated in answer-seekers; hint users show no loss (d19: 0.76 vs 0.77).
- **Reliance follows verification cost** (b05-b07) and explanations raise acceptance regardless of correctness (b08, b11, b09). [E]

### 5.2 Failed or weak

- **Google effect.** Priming experiment failed two replications (BF01=5.07, N=89). The original was never read this pass and has sample-size and post hoc selection issues (d09-d11). Memory experiments 2-4 have no direct replication found. [E] that Exp 1 failed.
- **Brain drain.** Direct replication N=383, F(2,377)=0.10, p=.91 (d12); meta-analysis g=-0.14 with I2=62%, and the effect is concentrated in Asian samples (a14).
- **GPS.** Correlation r=-0.22, edge of significance, longitudinal n=13 (a16).
- **Survey claims.** Gerlich r=-0.68 to -0.75 are far bigger than experimental effects (d=-0.20 to -0.45 in d19, null in d20 and d21), consistent with self-report inflation (K12).
- **Kosmyna.** Preprint; 18 per arm; session 4 n=18; AI judge for scoring; EEG interpretation debated (a17). Treat as a hypothesis.
- **Explanations.** Did not give complementarity (b08); forcing designs were rated worst and helped only high need-for-cognition users (b03, b04).
- **Agent memory papers** are mostly arXiv, author-run, repeated 5 times per cell or fewer (c02, d07).

### 5.3 Moderators

| Moderator | Direction | Evidence |
|---|---|---|
| How the tool is used (answers vs hints or concepts) | Hints and conceptual inquiry keep skill; delegation loses it | b16, d19, d21 |
| Interface (solutions only on request, metacognitive feedback) | Removes most harm; feedback cut offloading OR=0.47 | d20 |
| Prior skill | Novices gain most (+34%); experts small or negative | b19, b20, b17 |
| Task difficulty | Explanations help on hard tasks only (1.74 vs 0.16) | b05 |
| Verification cost | Lower cost means less overreliance | b05, b07 |
| Store latency | 0.0 to 7.2 of 12 redundant actions | d06 |
| Store size and read window | All 18 misses came from stores of 11-17 items | c02 |
| Base model strength | Multi-agent gain falls from about 10% to about 3% | d18 |
| Region (human studies) | Brain drain g=-0.39 Asia, -0.03 North America | a14 |
| Need for cognition | High NFC benefits from forcing; low NFC does not | b04 |

### 5.4 Interventions

- **Worked:** guarded tutor (b13); hints over answers (d19); metacognitive feedback (d20); tool-grounded checks (d16, d05); dedup gate and injected reads (c03, d07); calibrated wording (b10); forced pre-commit before AI answer (b01, small).
- **Did not work:** explanations alone (b08, b11); sources as trust cue without opening (b12: 189 of 308 never clicked); same-model review (d15); adding more agents or rounds (d17); add-all memory (d13); voluntary memory tools (d07); incentives alone for reliance (d20: reward had no effect).

## 6. Language models

How LLMs behave on tasks that use external state, and what changed it.

- **Scratchpads.** On 9-10 digit addition (outside the 1-8 digit training range), models without a scratchpad fail at every size; with one, accuracy improves with size (a21). Polynomial evaluation: 8.8% direct to 20.1% scratchpad (few-shot), 31.8% to 50.7% (fine-tuned). Caveat: 2021-era models and synthetic tasks. Part of the gain is extra compute (d01: filler recovers about 90% of the chain-of-thought gain, tiny model).
- **Tool calls.** ReAct improves over CoT only in combination (HotpotQA 34.2 vs 29.4). ALFWorld +34% absolute, WebShop +10% over imitation and RL baselines (a22). A 6.7B model with tools beat a 175B model on LAMA (a23).
- **Self-checking.** Without an external signal, intrinsic self-correction does not help: GPT-3.5 CommonSenseQA 75.8 to 38.1; GPT-4 GSM8K 95.5 to 91.5 (d15). With a tool: CRITIC cut hallucination from 36% to 7% but wrongly changed 10% of correct answers (d16). Execution feedback beat critique at lower token cost (2,643 vs 7,100; d05, n=15).
- **Memory.**
  - Context-only: 0/5 recall across four GPT-5-class models once facts passed out of the window (d06).
  - Plain notes: 5.0/5 (c02).
  - Ungated vector memory: 3.6-4.8/5; with a 0.70 dedup gate: 4.8-5.0 (c02).
  - MemGPT on its own benchmark: 32.1 to 92.5 (GPT-4). On the neutral MemoryAgentBench: 28.3 overall vs 42.3 plain long context (d14).
  - Voluntary memory use: 0 operations in 114 turns when the store held the answer (d07).
- **Memory skill is trainable.** Scaffold-only optimisation of Qwen2.5-32B raised Crafter 25.0 to 47.27% and MiniHack 7.5 to 27.5% (c07). Consult-before-write emerged (NetHack writes-without-search 4.66 to 1.31).
- **Reflection and skills.** Reflexion HumanEval 91.0 vs 80.1 (GPT-4), but worse on Leetcode Hard (77.1 vs 80.1); Voyager skill library prevents plateau (a25, c12, a24). Park's ablation: believability falls from 29.89 to 21.21 TrueSkill mu as memory, reflection and planning are removed (a19).
- **Retrieval inside the model.** Extended Mind Transformers hold perplexity flat to 8,704 tokens (6.091 to 6.143 vs 6.207 to 6.477 truncation) and reach 59.34% vs GPT-4 52.28% at 2k tokens (c05, c06). Needs weight access.
- **Retrieval vs reading everything.** Long context beats RAG by 3.6-13.1% on average, but self-routing keeps accuracy within about 2 points at 38.6-61% of the tokens (d22).
- **Role splitting at equal tokens.** Single agents match or beat five multi-agent designs (d02); self-consistency beats debate in 93% of 980 matched settings (d03); about 10% to 3% advantage as base models improve (d18); only code execution or model diversity add value (d17). One dissent: debate leads one long chain at matched generated tokens on tasks where short chains saturate (d03).
- **Human trust in LLM prose.** People's calibration is worse than the model's own (ECE 0.264 vs 0.104 for GPT-3.5; AUC 0.589 vs 0.751), and agree with the LLM in 82% of MC answers (b09, b10). Matching wording to measured confidence narrows the gap.
- **LLMs and the philosophy.** Nothing tests the extended mind thesis on models. The criteria are used as framing (d08) or as manipulated variables once (d06).

## 7. What our agent should take

Each item lists schema part, status, evidence ids. "Add now" means established at the level of principle and consistent with existing guardrails. "Test first" means single-source, contested, or not yet shown at equal tokens (G7).

### Add now (established)

1. **Verification must bring in an external signal.** Schema part: G2/G3/S4/S8. [E]. K27, K17; d15, d16, d05. Already largely in G2, G3 and 4b. New: state it as a rule for S8: a verify step that is "the same model reads its answer again" is not a verify step; it must run a test, a tool, or a held-out check, and the answer changes only on evidence. Record the over-correction rate (10% in d16).
2. **Memory writes only after a check passed.** Schema part: section 5 memory (lessons). [E] by K09 plus K26: Voyager stores verified code only, Reflexion's gains rely on a reliable feedback signal and it loses on Leetcode Hard. Evidence a24, a25, c12. This already matches "trusted only after it helps on two problems"; add "never write an unchecked claim as a fact".
3. **State that must persist lives in code, not the transcript.** Schema part: memory/S9. [E] K26, K06. Facts held only in conversation vanished at compaction (106 of 108), window-only recall was 0/5 on four models (d07, d06, c25). Keep the class record and lessons in program-owned state and inject them.
4. **Reads are wired into the loop, not left to the model.** Schema part: S0 (reads class record), S3 (lessons shown after first attempt), memory. [E] on the principle, [S] on the numbers. d07 (0 voluntary reads in 114 turns), d06, c04. Fits "the program decides" in SCHEMA section 1.
5. **Stale and wrong entries are a known failure.** Schema part: memory write filter. [E] K26. Add an overwrite step with provenance and utility-based deletion at S9. d13, d14.
6. **Do not split into roles for accuracy.** Schema part: none (4b, G9). [C] K23 but already established as G9. Add the equal-token self-consistency parity rule to G7's wording. d02-d04, d17, d18.
7. **Do not use the Google effect or brain drain as design rationale.** None. [E] K28 and K15 (replication failures). d09, d12.
8. **Prose shown to a downstream reader should carry code-measured confidence, not model prose.** Schema part: G10/G5 (already). [S] K18 for the human side; b09, b10. Cheap to add as a rule for any human-facing output mode.
9. **Hand-offs to a human give hints or explanations, not bare answers, when skill must be kept.** Schema part: none (user-facing). [E] K11 (Bastani, d19, d20, d21 agree on direction). Only applies if the agent ever tutors.

### Test first

| Item | Schema part | Status | Evidence | Why not yet |
|---|---|---|---|---|
| Scratchpad state vs same-length filler vs longer thinking | S2/S3/G11 | [S] K03, K22 | a21, d01 | No natural-task ablation exists |
| Notes store vs restate-every-reply vs plain context at equal tokens | memory | [S] K22 | d06 | Accuracy equal, cost differs; small task |
| Code-owned reads injected at set states vs model-chosen reads | memory/S0/S3 | [S] K07 | d07, c04 | n=1-3 per arm |
| Similarity dedup gate at write | memory | [S] K07 | c03 | One task, 5 items |
| Outcome-scored deletion of lessons | memory/S9 | [S] K26 | d13 | Episodic demos, not notes |
| Explicit overwrite step for contradicted facts | memory | [S] | d14 | No method exceeds 28% |
| Loop guard for repeated actions | G1/S5/S6 | [S] K25 | c04 | Extracted action lines only |
| Pre-commit own answer before reading a tool or sibling output | G3/S4 | [S] K19 | b01, c16 | Human data, small effect |
| Tool-verified over self-verified step with cost count | S8 | [E] principle, [S] numbers | d05, d16 | n=15 tasks |
| Cheap-to-verify outputs favoured over fluent prose | G10/S7 | [S] | b05, b07 | Human data |
| Routing between retrieval and full context | memory | [S] | d22 | 2024 models |
| Stakes cue in prompt changes how much the agent checks | G12 | none yet | b06 | Untested on models |

## 8. Concrete tests on our bench

All arms at equal total tokens (inputs plus outputs). Report accuracy, tokens, and per-item flips right-to-wrong and wrong-to-right (SCHEMA section 6). Three seeds minimum. A and B names are per row.

| # | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 | Multi-step arithmetic or program-tracing items, 8 to 12 steps | A: plain answer with extended thinking budget X. B: scratchpad written to a program-parsed field, same X. C: same-length filler tokens, same X | Exact accuracy; tokens | B over C by 5+ points means content matters. If C matches B, the gain is compute (d01). |
| T2 | Long task (20+ turns) with 5 to 10 planted facts that leave the window | A: transcript only. B: notes list written by model, read by model. C: notes written by model, injected by code at set turns. D: restate-all-facts each reply | Recall (exact), tokens per turn | A about 0/5; B partial (d07 predicts low voluntary reads); C and D near full; C cheaper than D after about 25 turns (d06). |
| T3 | Same as T2 with 11-17 stored items and duplicates | A: ungated store. B: store with 0.70 similarity gate. C: store with outcome-scored deletion | Recall; store size; false rejects | B recovers 0.5 to 1.2 of 5 over A (c02, c03); C over B on long runs (d13). |
| T4 | Items with a planted outdated fact later corrected | A: append only. B: explicit overwrite with provenance. C: overwrite plus recheck against newest source | Accuracy on post-update questions | All baselines at most 28% on multi-hop (d14). Expect B/C to beat A by 10+ points on single-hop; multi-hop stays hard. |
| T5 | Code and ARC-style items with an available check | A: same-model critique then revise. B: test or held-out-check feedback then revise. C: extra independent samples with vote at equal tokens | Pass rate; tokens; wrong-change rate | B over A by 10+ points (d05 +6.7 to 13); B vs C is the real test of G7. |
| T6 | Same items as T5 | A: answer revised on any model doubt. B: revise only with failing output shown (current S5). C: B plus evidence requirement before changing a correct-looking answer | Right-to-wrong flips (target at most 10%, d16) | C reduces flips versus A; B and C near equal. |
| T7 | Retrieval-heavy QA (HotpotQA-style) | A: CoT. B: ReAct. C: hybrid, CoT-SC with ReAct fallback | EM; tokens | C over A by about 5 EM (a22: 34.2 vs 29.4). B near A. |
| T8 | Same-token role split: schema roles (e.g. propose, critique, select) vs single trace vs self-consistency | A: one agent, long trace. B: role split. C: self-consistency vote | Accuracy | B not above C (d02-d04). Expect nothing from B. |
| T9 | Items where a first guess is cheap and a tool answer may be wrong (planted wrong tool output in 25%) | A: accept tool output. B: write own answer first then read tool output. C: verify tool output with a second tool | Accuracy on wrong-tool items; accepted-wrong rate | B small gain (b01, d=0.37); C larger (d16). |
| T10 | Long documents, 30+ pages | A: full context. B: retrieval. C: self-route (retrieval first, full context if confidence low) | Accuracy; tokens | C within 2 points of A at 40-60% tokens (d22). |
| T11 | Multi-session tasks across class records | A: class record and lessons shown before first attempt. B: shown after (SCHEMA section 5). C: not shown | Accuracy; fixation errors | Already designed; add the "lesson written only after a check passed" variant (D) and check whether D beats B. |
| T12 | Any store with latency | A: read at 1 ms. B: read at 100 ms injected delay (simulated). | Redundant actions; wall time | Replicates d06 on our harness; only worth running if our stores could be slow. |

## 9. What does not transfer, and why

- **The philosophical thesis.** Whether notes are "really" beliefs makes no difference to how the agent should be built. The weak embedded reading explains all the behavioural data (a10, K02). Do not add any metaphysics to the schema.
- **Human offloading harms.** Bastani, Shen and Tamkin, Kosmyna, Gerlich and Lee are about people losing skill. Our agent's weights do not change between runs, so there is no "skill erosion" in the model. The result transfers only if a human reads the agent's output or if the agent hands work to a human.
- **Google effect, brain drain, GPS.** Either failed replication or weak and correlational (K14, K15, K16). Nothing here transfers.
- **Clutter by mere presence.** The idea that a phone nearby drains capacity has no direct support (d12). The agent analogue (irrelevant context hurts) may still hold, but must be measured separately.
- **Trust and calibration data from people.** Human overreliance on explanations does not tell us how a model treats its own tool output; models may have different failure modes (rubber-stamping vs over-correction). Test, do not assume.
- **Self-reported memory benchmarks.** MemGPT's 92.5% is on its own benchmark; neutral results are far lower (d14). Author-reported memory papers (c01-c08, d06, d07) are mostly preprints with small n.
- **Extended Mind Transformers.** Needs access to model internals (c05). Not usable in a prompt-only scaffold.
- **Multi-agent distributed cognition.** The Hutchins picture (team plus artefacts as the unit) relies on specialised people with different knowledge and different physical positions. One model playing several roles shares one set of weights and errors (G4), so division of labour adds nothing at equal tokens (d02-d04). It may transfer if agents differ in model or tools (d17).
- **Scale caveat.** Most scratchpad evidence is 2021-era small models (a21); the gain may be smaller for current reasoning models that already write internal chains.

## 10. Open questions

1. Is the gain from an external store real after equal-token controls? No natural-task ablation exists; we have only synthetic filler results (d01), one 15-task comparison (d05) and a restate baseline (d06). GAP 1 is partly closed.
2. What did Sparrow 2011 Experiments 2-4 (memory) show, and do they replicate? The paper was never opened. Only Exp 1 (priming) was replicated and it failed.
3. Does any LLM study vary past endorsement (criterion 4)? None found. Only d06 varied criteria 1-3.
4. Which write filters beyond dedup win at equal tokens? d13 used episodic demos, not notes, and not equal-token.
5. Can stale-fact overwrite exceed 28% with any method? No method tested does (d14).
6. Do harm results replicate with professionals? Not found; adult online samples agree in direction (d19) while labs and a solutions-on-request design do not (d20, d21).
7. Does a conceptual-question prompting design fully remove offloading harm? Some evidence (b16, d19, d20); no controlled test of the design alone.
8. Are Gerlich's correlations reproduced with objective critical-thinking tests? No randomised study found. The paper itself was not re-opened this pass (MDPI blocked).
9. Is there an operational non-derived-content test for agent memory? Nothing found (K29).
10. Do distributed-cognition gains appear with heterogeneous models or truly isolated information, at equal tokens? d17's Heter-EoT +8.2% was relative to the same method, not to self-consistency.
11. Forward citation tracing was thin: OpenAlex and Semantic Scholar were rate-limited. Who has replicated Park's ablation, Voyager's skill-library ablation, or Nye's out-of-distribution result with modern models is unknown.

## 11. Sources

[V] = opened and read this session or an earlier pass of this task (per evidence files). [M] = snippet, title or second-hand only.

**Theory**
- [V] Clark and Chalmers (1998) The Extended Mind. https://www.alice.id.tue.nl/references/clark-chalmers-1998.pdf (a01-a05)
- [M] Kirsh and Maglio (1994) On distinguishing epistemic from pragmatic action, Cognitive Science (Tetris numbers quoted via a01; paywalled)
- [V] Clark (2025) Extending Minds with Generative AI, Nature Communications. https://www.nature.com/articles/s41467-025-59906-9 (a06, a07, c19)
- [V] Stanford Encyclopedia of Philosophy, Embodied Cognition. https://plato.stanford.edu/entries/embodied-cognition/ (a08-a10)
- [M] Adams and Aizawa 2001-2010 (via SEP only)
- [M] Rupert 2004, 2009 (via SEP only)
- [M] Smart (2025) The Gift of Language. https://philarchive.org/archive/SMATGO (c20; 403)
- [M] Synthese 2025 ChatGPT, extended. https://link.springer.com/article/10.1007/s11229-025-05046-y (c21; paywall)
- [V] Margondai et al. (2026) Faster AI, Uneven Frontier. https://arxiv.org/abs/2607.12125 (d23)
- [V] Sumers et al. (2024) CoALA. https://arxiv.org/abs/2309.02427 (c09)

**Human offloading and replication**
- [M] Sparrow, Liu and Wegner (2011) Google effects on memory. https://doi.org/10.1126/science.1207745 (a11, d10; paywalled)
- [V] Hesselmann (2020) Google Stroop replication, PeerJ. https://pmc.ncbi.nlm.nih.gov/articles/PMC7651475/ (d09, d10 numbers)
- [V] Camerer et al. (2018) Nature Human Behaviour. https://www.nature.com/articles/s41562-018-0399-z (a12, d11; abstract and references only)
- [V] Gong and Yang (2024) Frontiers in Public Health. https://doi.org/10.3389/fpubh.2024.1332030 (a13)
- [V] Brain drain meta-analysis (2023) Behavioral Sciences. https://doi.org/10.3390/bs13090751 (a14)
- [M] Reexamining the brain drain effect, Acta Psychologica 2022. https://doi.org/10.1016/j.actpsy.2022.103717 (a15; title only)
- [V] Ruiz Pardo and Minda (2022) preprint of the Ward replication. https://doi.org/10.31234/osf.io/5y34g (d12)
- [V] Dahmani and Bohbot (2020) Scientific Reports. https://www.nature.com/articles/s41598-020-62877-0 (a16)
- [V] Kosmyna et al. (2025) arXiv 2506.08872. https://arxiv.org/abs/2506.08872 (a17, c15, c16, c23)
- [V] Gerlich (2025) Societies 15:6. https://doi.org/10.3390/soc15010006 (a18, b18; not re-opened in the cross-check)
- [V] Lee et al. (2025) CHI. https://www.microsoft.com/en-us/research/wp-content/uploads/2025/01/lee_2025_ai_critical_thinking_survey.pdf (c14, c24)
- [V] Fan et al. (2025) Metacognitive laziness. https://arxiv.org/abs/2412.09315 (c17)

**AI and skill**
- [V] Bastani et al. (2025) PNAS. https://www.pnas.org/doi/10.1073/pnas.2422633122 and https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/ (b13, b14, c18)
- [V] Shen and Tamkin (2026) arXiv 2601.20245. https://arxiv.org/abs/2601.20245 (b15, b16)
- [V] Prather et al. (2024) The Widening Gap. https://arxiv.org/abs/2405.17739 (b17)
- [V] Brynjolfsson, Li and Raymond (2023) NBER 31161. https://www.nber.org/papers/w31161 (b19, b20)
- [V] Liu et al. (2026) AI assistance reduces persistence. https://arxiv.org/abs/2604.04721 (d19)
- [V] Maier et al. (2026) Designing against deskilling. https://arxiv.org/abs/2609.20143 (d20)
- [V] Lehmann, Cornelius and Sting (2025) AI meets the classroom. https://arxiv.org/abs/2409.09047 (d21)

**Human-AI reliance**
- [V] Bucinca, Malaya and Gajos (2021) cognitive forcing. https://arxiv.org/abs/2102.09692 (b01-b04, b21)
- [V] Vasconcelos et al. (2023) https://arxiv.org/abs/2212.06823 (b05-b07, b22)
- [V] Bansal et al. (2021) https://arxiv.org/abs/2006.14779 (b08, b25)
- [V] Steyvers et al. (2025) https://arxiv.org/abs/2401.13835 (b09, b10, b23)
- [V] Kim et al. (2025) https://arxiv.org/abs/2502.08554 (b11, b12, b24)

**LLM systems**
- [V] Nye et al. (2021) Scratchpads. https://arxiv.org/abs/2112.00114 and https://arxiv.org/pdf/2112.00114 (a21, c10)
- [V] Pfau, Merrill, Bowman (2024) Dot by dot. https://arxiv.org/abs/2404.15758 (d01)
- [V] Yao et al. (2023) ReAct. https://arxiv.org/abs/2210.03629 (a22, c11)
- [V] Schick et al. (2023) Toolformer. https://arxiv.org/abs/2302.04761 (a23)
- [V] Wang et al. (2023) Voyager. https://arxiv.org/abs/2305.16291 (a24)
- [V] Shinn et al. (2023) Reflexion. https://arxiv.org/abs/2303.11366 (a25, c12)
- [V] Park et al. (2023) Generative Agents. https://arxiv.org/abs/2304.03442 (a19)
- [V] Packer et al. (2023) MemGPT. https://arxiv.org/abs/2310.08560 (a20, c13)
- [V] Klett and Ahle (2024) Extended Mind Transformers. https://arxiv.org/abs/2406.02332 (a26, c05, c06)
- [V] Khan and Lipizzi (2026) Memory in the Loop. https://arxiv.org/abs/2607.05690 (c01-c04, c22, c25, d06)
- [V] Wu et al. (2026) AutoMem. https://arxiv.org/pdf/2607.01224 (c07, c08)
- [V] Saha (2026) Delivery, Not Storage. https://arxiv.org/abs/2607.20972 (d07)
- [V] Cognitive Workspace (2025). https://arxiv.org/abs/2508.13171 (d08)
- [V] Xiong et al. (2025) How memory management impacts LLM agents. https://arxiv.org/abs/2505.16067 (d13)
- [V] Hu, Wang, McAuley (2026) MemoryAgentBench. https://arxiv.org/abs/2507.05257 (d14)
- [V] Li et al. (2024) RAG or long context. https://arxiv.org/abs/2407.16833 (d22)

**Verification and multi-agent**
- [V] Huang et al. (2024) LLMs cannot self-correct reasoning yet. https://arxiv.org/abs/2310.01798 (d15)
- [V] Gou et al. (2024) CRITIC. https://arxiv.org/abs/2305.11738 (d16)
- [V] Li and Shi (2026) Interaction Scaling. https://arxiv.org/abs/2607.11598 (d05)
- [V] Tran and Kiela (2026) https://arxiv.org/abs/2604.02460 (d02)
- [V] Nguyen, Gupta, Le (2026) https://arxiv.org/abs/2610.23246 (d03)
- [V] Sajjadi Mohammadabadi (2026) PACE. https://arxiv.org/abs/2611.17610 (d04)
- [V] Zhang et al. (2025) Stop overvaluing multi-agent debate. https://arxiv.org/abs/2502.08788 (d17)
- [V] Gao et al. (2025) Single-agent or multi-agent? https://arxiv.org/abs/2505.18286 (d18)

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 7 established claims: 3 confirmed as written, 4 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **F02.09-K11** (reworded: the sources support less). Prather et al. report that GenAI helps students who are already capable and compounds metacognitive problems in struggling novices, the opposite of novices gaining most, so citing it beside Brynjolfsson's novice gain is misleading; Liu's d=-0.36 is answer-seekers vs control (vs hint users it is -0.30) and is cross-sectional self-report; Maier and Liu numbers otherwise match. Corrected claim: How the tool is used predicts learning: conceptual questioning keeps skill and delegation loses it (Shen and Tamkin); in a customer-support firm AI raised productivity +14% on average and +34% for novices with minimal gain for high-skilled workers (Brynjolfsson), whereas in novice programming Prather et al. found AI helped already-capable students and compounded metacognitive difficulties in struggling ones (a widening gap); Liu 2026 (Exp 2, fractions, self-reported use, correlational) found hint users 0.76 vs control 0.77 and answer-seekers 0.65 (d=-0.36 vs control); Lehmann 2025: explanation-seeking raises understanding; Maier 2026: metacognitive feedback cut answer offloading (OR 0.47) and raised unaided performance (OR 1.51).
- **F02.09-K17** (reworded: the sources support less). Bansal et al.'s abstract reports that with a human-level AI their own participants did achieve complementary performance (team beat both alone) and that explanations did not add to it while raising acceptance regardless of correctness, so 'teams rarely beat the better of human or AI' misstates it (the rarity is from prior studies in their Table 1); other numbers (Bucinca overall overreliance difference not significant, Vasconcelos, Kim 78.2 vs 67.2, CRITIC 36% to 7%, Huang 75.8 to 38.1) check out. Corrected claim: Explanations alone do not produce appropriate reliance: Bucinca forcing functions cut overreliance significantly vs simple explainable AI but the overall-decision difference was not significant (only on the carb-source sub-decision); Vasconcelos shows reliance follows verification cost; Bansal found explanations did not raise team accuracy and made people accept the AI more regardless of correctness (earlier studies showing team gains mostly involved an AI better than the human and the team); LLM explanations raise confidence and agreement (Steyvers; Kim: with a correct answer, agreement 78.2% with an explanation vs 67.2% without); external-tool checks help (CRITIC +5 F1 HotpotQA; hallucination 36% to 7% but not all) while same-model review hurts (Huang, GPT-3.5 CommonSenseQA 75.8 to 38.1).
- **F02.09-K26** (reworded: the sources support less). Xiong et al. report r about 1 only for RegAgent (other agents described qualitatively); the 28% multi-hop ceiling (Hu et al.) and 106 of 108 compactions (Saha) verified. Corrected claim: Agent memory degrades by imitation of wrong entries and stale facts: output similarity rises with input similarity (near-perfect correlation, r about 1, reported for RegAgent; similar patterns in other agents), errors propagate, no tested memory method exceeds 28% on multi-hop overwrite of outdated facts, and facts held only in conversation vanished at the first compaction and stayed absent in 106 of 108 compactions.
- **F02.09-K27** (reworded: the sources support less). Li and Shi's body says the VLM judge rated 14 of 15 renders perfect while only 3 of 15 were clean (12 defective, so 11 defective ones missed), not that it missed 14 of 15 broken figures; execution feedback 14/15 vs critique 13/15 is a single-seed result the authors read cautiously (cost gap ~2.5x is the clear part); CRITIC 36% to 7% and Huang 75.8 to 38.1 verified. Corrected claim: Same-model self-review does not help or hurts (GPT-3.5 CommonSenseQA 75.8 to 38.1), while external checks help: CRITIC cut hallucination from 36% to 7% in 100 HotpotQA cases (with some wrongly altered correct answers, about 10%), and on 15 hard code tasks critique plus test execution passed 14/15 vs 13/15 for ungrounded critique at about 2.5x fewer tokens (single seed, read cautiously); a screenshot judge rated 14 of 15 figures perfect when only 3 were geometrically clean (11 defective ones missed).
