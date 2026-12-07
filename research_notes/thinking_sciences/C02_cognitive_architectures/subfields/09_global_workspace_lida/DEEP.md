# Global workspace, LIDA: deep document

*Subfield C02.09: broadcast and attention cycles. Key works: Baars; Franklin. Importance for our agent: background only, with a few cheap tests worth running. Evidence ids (a01 to d20) refer to evidence_a-d.jsonl in this folder; claim ids (K01 to K21) refer to claims.jsonl. Status marks: [E] established, [S] single-source, [C] contested.*

## 1. What it is

Global workspace theory (GWT) says the mind has many small specialist processes that run in parallel and without awareness. They compete for access to one limited-capacity workspace. The winner is broadcast to all the specialists. The broadcast recruits resources and, in LIDA, gates learning (a01).

LIDA (Learning Intelligent Distribution Agent) is the software model of GWT built by Stan Franklin's group at Memphis. It runs a repeated cognitive cycle (a02):

1. Sensory memory yields features.
2. Perceptual memory builds a percept.
3. The workspace builds a Current Situational Model.
4. Attention codelets form coalitions of content that compete.
5. The winning coalition is broadcast.
6. Procedural memory instantiates candidate action schemes.
7. Action selection picks one scheme.
8. Sensory-motor memory runs the action.

Two stated jobs for the broadcast: solve the relevance problem (what matters now) and enable learning (the Conscious Learning Hypothesis).

Why it is mostly background for us. LIDA has no benchmark scores, only timing fits on toy tasks (a05, a06, K01). Its cycle is a design for a real-time embodied agent, not for offline reasoning. Our schema already has a program-controlled loop (S0 to S9). The useful questions are narrower:

- Does a capacity-limited, one-winner-per-cycle workspace help a language model at equal tokens?
- Should memory writes be gated by selection?
- How do we check that a named stage really does something? This one comes from the 2026 audits (K09, K10).

New in 2026: Anthropic published evidence that Claude models contain something workspace-like inside one forward pass (a18 to a20, K03, K04). That is a mechanism result. A prompt-level scaffold cannot use it directly.

## 2. History and theories in depth

**Baars 1988 (a15, not opened).** The book "A cognitive theory of consciousness" gives the theater metaphor. Unconscious specialist processors act as the audience. A limited-capacity workspace is the stage. Contexts constrain what gets on stage. The method is contrastive analysis: match a conscious and an unconscious event and ask what differs. It is a synthesis of older experiments such as shadowing, habituation, ambiguity and slips of the tongue. We know it only second-hand from opened papers.

**Dehaene and Changeux workspace models (1998; 2003, a17, not opened).** A neuronal version. All-or-none "ignition" of a global state when input passes a threshold, linked to masking and attentional blink. An earlier folder (D06) covers the 1998 model. We could not open the 2003 paper (403).

**Franklin and colleagues, LIDA (2012, a01 to a03).** The 2012 review is the clearest statement of the model. Key points:
- A cycle takes about 300 ms. Cycles overlap like a cascade, but the conscious steps stay serial. The paper claims 5 to 10 cycles per second.
- All learning modes (perceptual, spatial, episodic, attentional, procedural) fire on each broadcast.
- Learning follows a "profligacy" principle. New items are added on slight justification and decay unless reinforced.
- The authors score LIDA against a BICA table (unsupervised online learning yes; supervised learning not part of the model). It is a self-assessment. The authors say their neural hypotheses are speculative.

**Madl, Baars, Franklin 2011, timing (a04 to a07, b20, b21).** Cycle phases assembled from many paradigms:
- Recognition 80 to 100 ms after onset.
- Conscious broadcast 200 to 280 ms.
- Action selection 60 to 110 ms after the conscious phase starts.
- One cycle 260 to 390 ms. Theta (4 to 7 Hz) implies at least 140 to 250 ms.
- Comparison rows: ACT-R about 185 ms, Model Human Processor 170 ms.
- fMRI was excluded as too slow. The evidence is EEG, MEG, TMS and intracranial work, with different paradigms.

**Madl and Franklin 2012 and chapter 2015 (a08 to a10, a24).** The attentional blink is modelled as a depleted attention resource that recovers in about 500 ms. Lag-1 sparing happens because both targets join one coalition in one cycle. The cue-target task shows the same 20 ms congruency effect in humans and agent (360 vs 380 ms).

**Baars, Franklin, Ramsoy 2013 (a11 to a13).** GWT recast as a functional hub, not one brain place. Any region of the cortico-thalamic core can win. Broadcast lasts about 100 to 200 ms, one per 100 to 200 ms. Focal capacity is 1 to 4 unrelated items. Neurons join a coalition by phase tuning at 4 to 12 Hz. Conscious EEG is irregular, low-amplitude and fast (12 to 200 Hz); unconscious EEG is regular and slow (below 4 Hz). The review reports no sample sizes. It concedes that LIDA gives conceptual insight without specifying neural mechanisms.

**Baars, Geld, Kozma 2021 (a14).** A reply to prefrontal critics: GWT does not require prefrontal cortex for conscious vision; ignition can start in V1, parietal or prefrontal cortex. This position was then tested by Cogitate (below).

**Kugele and Franklin 2021, learning in LIDA (c22, d10, d11).** The broadcast is both necessary and sufficient for significant learning. Attentional learning decides what reaches the broadcast. Yet modules also learn eagerly, typically every cycle, and rely on heavy decay and pruning. Transient episodic memory holds episodes first, then consolidates. Some alarm-driven learning bypasses consciousness. No ablation of broadcast-gating versus write-everything exists in the LIDA literature.

**Philosophical and AI-design branch.**
- Butlin et al. 2023 (c17): four GWT indicators. GWT-1 parallel specialised modules. GWT-2 limited-capacity workspace with selective attention. GWT-3 global broadcast. GWT-4 state-dependent attention to query modules in succession. Conclusion: no current system is a strong candidate; no obvious technical barrier.
- Goldstein and Kirk-Giannini 2024 (a25, c16): language agents with a memory-and-planning loop could satisfy GWT or nearly do so. Argument only.
- Juliani et al. 2022 (c19): review linking GWT to general intelligence.
- Nakanishi et al. 2025 (b23, c23): argues the select-then-broadcast cycle gives three adaptation benefits. No data. The paper states it has no experimental results.
- Kronsted et al. 2022 (b22): LIDA model of habituated "smooth coping". Skilled routines run with little broadcast. Conceptual.
- Chella 2026 (b24): workspace accounts should ask what is available for control, not call agents conscious. Proposed tests, none run.

**Deep-learning workspaces.** Goyal et al. 2021 (c18): specialists compete to write into a small shared workspace, which is then broadcast. Later work: semi-supervised cross-modal workspaces (c25), zero-shot RL transfer (c26), GW-Dreamer (c27), operation chaining (a23, c28), and a 3D navigation agent (c20).

**LLM-agent workspaces.** Sibyl (b17), CogniPair (b15, c15), LbMAS blackboard (c14), BIGMAS (b16, c13), Global Workspace Agents "Theater of Mind" (b14, c11).

**2026 mechanism work in LLMs.** Gurnee et al. (a18 to a20, b01 to b08, c01 to c05), Rahbar's Ignition Index (a22, b09, c06), He and Wu's transplant protocol (a21, b10, b11, c07), Chen et al.'s audit (b12, b13, c12), and replications on Mamba, VLMs and open-weight models (b18, b19, d14, d15).

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| LIDA cycle length from neuroscience | recognition 80-100 ms; broadcast 200-280 ms; action selection 60-110 ms; cycle 260-390 ms | Madl 2011 (a04, b20) | [S] one fit, parameters tuned |
| LIDA reaction-time agent | mean 283 ms, n = 30 trials, vs 200 ms human reference line (about 40% slower; the 200 ms is a literature figure, not measured in the study) | Madl 2011 (a05, c21) | [S] |
| Allport simultaneity, humans | n = 12; half screen 95.5 ms (SD 16.0) vs 81.4 (SD 14.6); full screen 86.2 (SD 12.5) vs 70.7 (SD 8.1) | Madl 2011 (a06) | [C] |
| Allport simultaneity, LIDA agent | 96 vs 96 and 84 vs 84. Same in both directions; humans differ by 14-16 ms. Both far from the S/2 gap that strict Discrete Moment predicts | Madl 2011 (a06, a10) | [C] |
| Cue-target congruency | 360 vs 380 ms, humans and agent | Madl 2015 (a09) | [S] |
| Attentional blink recovery | about 500 ms; blink window 200-500 ms; no per-lag numbers given | Madl 2015 (a08) | [S] qualitative |
| Human focal capacity | 1-4 unrelated items (proposal) | Baars 2013 (a11) | [S] theory |
| J-space capacity in Claude | occupancy plateau about 25 vectors (median; varies by context); at most 10% of activation variance per layer; concept vectors have 6-7% of variance in J-space | Gurnee 2026 (a19, b04, c01) | [S] |
| Capacity depends on relatedness | related words fit more than unrelated in 80-word lists; category emerges after 8 animals | Gurnee 2026 (b04) | [S] |
| Dual-task load | computed answer reaches lens top: 95% falls to 72% under concurrent load | Gurnee 2026 (b04) | [S] |
| Two-hop swap | 50 prompts: 54% Haiku 4.5, 70% Sonnet 4.5, 70% Opus 4.5 | Gurnee 2026 (a20, b03) | [S] |
| Category swap | pure J-lens vectors reach top-5 on 88%; J-space part of concept vectors 59%; non-J part 5% | Gurnee 2026 (b02, c02) | [S] |
| Eval-awareness ablation | verbalised awareness 71% to 3%; blackmail 0/180 to 13/180 (7%); 6 prompts x 30 rollouts | Gurnee 2026 (b05, c03) | [S] |
| Reflection training | fabrication dishonesty 0.25 to 0.07; deception 0.38 to 0.05 (100 scenarios x 5 samples); ablating 176 ethics tokens returns 0.07 to 0.22 (base 0.25); ablating 63 tokens: trained 0.05 to 0.23, base 0.38 to 0.48 | Gurnee 2026 (b06, c04) | [S] |
| Post-training and the workspace | suppress-thought leak 93% and 82% post-trained vs 17% and 30% base; after a forced wrong option the model argues for it 88% and corrects 3% | Gurnee 2026 (b07, c05) | [S] |
| Open-weight replication | Qwen 3.6 27B and Gemma 3 27B: top-1 flips 6.3, 9.1, 7.1, 11.1% vs 54-70% on Claude; multilingual and typo effects replicate, poetry and arithmetic do not | Nanda 2026 (d14); Zeisler 2026 (d15) | [C] |
| Ignition Index | 11 models, 7 tasks; steepness 113.1 real vs 11.8 shuffled (9.6x, p<0.001, d=0.99); transformers 130.0 vs SSM 68.7 (+89%, d=0.52); scale and signal-strength hypotheses not confirmed | Rahbar 2026 (a22, b09, c06) | [S] |
| Mamba extension | joint residual + state readout beats residual lens on 5 of 6 task families; Mamba-2 state lens beats residual and logit lens on all 6 | Wang and Reid 2026 (b18, c09) | [S] extension of Gurnee |
| VLM extension | selective access appears later in training than concept access; one-hop J@35 recovers about 85% of answers, yet selected components are necessary and sufficient in only 15% of examples | Huang and Wang 2026 (b19, c08) | [S] |
| Transplant test | AFGW (6.9M params): 4 models answer 98% (2,006 of 2,048) of held-out composition questions; transplanted message gives hybrid answer 97.2% (1,990/2,048) vs 0.4% without | He and Wu 2026 (a21, b10) | [S] toy scale |
| Broadcast left unused | competitive-broadcast model: 2,017 of 2,048 correct with broadcast zeroed; donor broadcast changed none of 2,048 | He and Wu 2026 (b11) | [S] |
| Module audit | 18 of 25 modules never reach an output; 61 frozen criteria: 53 confirmed, 2 partial, 5 falsified, 1 ambiguous; repairs lifted planner success 0.028 to 1.000, cut state-controller error 52%; second repo (41 modules) same failure types | Chen 2026 (b12, b13, c12) | [E] 2 systems, same group |
| Language vs action | lens edits changed plan in 88% of plans, redirected 0 of 35 reaches | Says Left, Reaches Right (c10) | [S] |
| BIGMAS | DeepSeek-V3.2 Game24 25 to 36, Six Fives 12 to 30, ToL 6 to 20 (ToT 30/25/18); Claude 4.5 Sonnet 48 to 68, 15 to 38, 40 to 46; GPT-5 96 to 100, 95 to 100, 91 to 98; Claude 4.5 thinking ToL 57 to 93 | Hao 2026 (b16, c13) | [C] unmatched tokens |
| LbMAS blackboard | MATH: Qwen CoT 76.4 to 78.6; Llama CoT 62.2 to 58.4 (worse) | Han and Zhang 2025 (c14) | [C] |
| Sibyl | GAIA test 34.55 vs AutoGen 32.33 (GPT-4o); L1 47.31, L2 32.70, L3 16.33; workspace never ablated; without jury 36.97, without vote ensemble 36.77 (validation) | Wang 2024 (b17) | [C] |
| CogniPair | preference evolution 72.5% vs 61.3% debate; match prediction 77.8% vs 69.1%; 551 agents; 72% correlation | Ye 2025 (b15, c15) | [C] baseline lacks a no-workspace twin |
| Single vs multi-agent at equal thinking tokens | single agent best or tied in every model-dataset pair except at the 100-token budget; 5 designs; FRAMES, MuSiQue; Qwen3-30B, DeepSeek-R1-Distill-70B, Gemini 2.5 | Tran and Kiela 2026 (d01) | [C] |
| PACE audit | 9 studies, 516 configs; sampling gap -0.036 (negative in 64 of 72 cells); 53 of 123 gains become nonpositive; mean diff vs sampled or budget-matched baselines -0.042 | Sajjadi Mohammadabadi 2026 (d03) | [C] |
| Counter-study | MMLU-Pro and BBH, 34 configs; up to +7.1 points at 20x CoT compute; at equal compute debate and MoA beat self-consistency | Wunderlich 2026 (d06) | [C] |
| Write-time gating | synthetic 100% vs 13.3%; Wikipedia 4:1 distractors, 5 seeds x 73 questions 98.1% vs 85.2% (+12.9), store 70% smaller | Zahn and Chana 2026 (d12) | [S] |
| Learned write gate | +2.44 points over best baseline on 5 benchmarks; HumanEval cost -31.9% | Rajib 2026 (d13) | [S] needs RL training |
| Cogitate (n = 256) | no orientation decoding in prefrontal (iEEG BF01 5.11 to 8.65); 0 of 655 prefrontal electrodes show onset+offset ignition; 194/657 posterior and 123/655 prefrontal electrodes responded in high gamma; 31 patients | Cogitate 2025 (d07, d08) | [C] reanalysis disputes (d09) |
| Workspace nets in deep learning | CATER top-1 70.83 to 71.33; cross-modal data need 4-7x lower; GW-Dreamer threshold in about 50,000 steps, about 4x faster | Goyal 2021; Devillers 2023; GW-Dreamer (c18, c25, c27) | [E] small, task-specific |
| Component ablations | Among Us: +9.4 pp, p about 0.096 for planning and reflection only (192 matches); AgenticDS: removing Planner+Critic -0.121 NDCG, less than Critic alone -0.149 | Ahn 2026 (d17); AgenticDS (d19) | [C] |

## 4. Mechanisms and models

### 4.1 The LIDA cycle as code

Pseudocode an engineer can follow. Each cycle:

```
percept    = perceive(sensory_input, perceptual_memory)
csm        = workspace.update(percept, cues_from_episodic_memory)   # Current Situational Model
coalitions = [codelet.form(csm) for codelet in attention_codelets]  # each scans for its concern
winner     = argmax(coalitions, key=activation)                     # one winner
broadcast(winner)                                                   # every module receives it
for m in learning_modules: m.learn(winner)                          # gated by broadcast
schemes    = procedural_memory.instantiate(winner)                  # candidate actions
action     = action_selection(schemes)                              # one action
sensory_motor.execute(action)
```

Details that matter:
- Coalition activation combines the content's own activation with the codelet's salience for it. Codelets are themselves learned (attentional learning).
- The workspace has a limited number of structures. The proposed human focal capacity is 1 to 4 items (a11).
- Cycles overlap. The next perception starts before the previous action ends. Conscious steps are serial.
- Everything is learned each cycle at low threshold and decays unless reinforced (d11).
- Higher cognition (deliberation, planning) is a sequence of cycles (c21).

### 4.2 Capacity-limited workspace in transformers (Goyal 2021, c18)

k workspace slots (k = 5 in the main runs). Specialists write by attention competition. Only the top writers get in. Slot contents are then read by all specialists. Too many slots hurt: a bouncing-balls table is much worse at 10 slots than at 5 or 8. The bottleneck is the mechanism, not a side effect.

### 4.3 The Jacobian lens and J-space (Gurnee 2026, a18, b01 to b04)

- The J-lens averages Jacobians over about 1,000 pretraining-like prompts. It maps a middle-layer residual vector to the tokens the model is poised to say.
- J-space is the subspace those directions span. It shows up in a middle band of layers (onset about layer 38 in the main model).
- Five properties tested: report, modulation, internal reasoning, flexible use, selectivity. Directions in J-space are read by far more downstream components than other directions (the broadcast signature, c03). Automatic processing, like parsing and routine inference, stays outside.
- Intervention: swap the coordinates of two concepts. The final answer follows (see section 3).
- Fit cost: the Qwen replication fit the lens from 25 prompts of 128 tokens (n = 10 almost as good, n = 1 respectable; d14).
- Authors' limits (b08): no encapsulated modules, broadcast in one forward pass (no recurrent ignition), sharp competition for entry not shown, single-token concepts only, layer boundary set post hoc.

For a scaffold: none of this is usable without model weights. What carries over is the pattern. Intermediate steps ("silent reasoning") are real, causal, and small in number. Writing them down explicitly may help, but the paper does not test that.

### 4.4 Ignition Index (Rahbar 2026, b09)

Fit a sigmoid to per-layer probe accuracy. The steepness is the score. A higher score means a sharper all-or-none transition. It separates real structure from shuffled labels. It is a proxy built on probes, not neural ignition.

### 4.5 Transplant and ablation protocol (He and Wu 2026, b10)

Test whether a workspace module does work:
1. Take a message from input A and insert it where input B's message would be.
2. Define three predicted answers: ignore, relay, recombine with own memory.
3. See which answer the model gives.

In the toy AFGW model, recombination won in 97.2%. The same protocol showed one trained model ignoring its broadcast (2,017 of 2,048 right with broadcast zeroed). Accuracy plus simple ablation looked fine in both. Only the transplant told them apart.

Prompt-level version for our scaffold: for each stage, (a) delete its output, (b) replace it with the output from another item, (c) see if the final answer follows. Keep the stage only if it does.

### 4.6 Static module audit (Chen 2026, b12)

Trace each claimed module: is its computed value read by anything that reaches an output? Classes: connected but never called; called but inert; called but content-blind (a workspace score that never reads module content). Then pre-registered interventions with frozen criteria. Repairs act as positive controls.

### 4.7 Write-time gating for agent memory (d12, d13)

- Zahn and Chana: score each candidate memory on source reputation, novelty, reliability. Admit only above a threshold. 13 of 50 admitted in the synthetic set. Archive the rest hierarchically.
- Rajib et al.: a learned gate commits only non-redundant reasoning steps; a retrieval gate selects the relevant subset. Needs RL training, so only the idea transfers.

### 4.8 Global Workspace Agents (c11)

A discrete tick: perceive and retrieve; think (generator then critic); arbitrate (a meta agent picks the winning thought); update and articulate. The entropy of recent thoughts sets sampling temperature to break loops. No benchmark numbers exist.

## 5. What holds up

**Holds (multiple independent sources).**
- Many LLM-agent modules named after cognitive parts do nothing. The audit covers two repositories by one group (K10, [E]). The finding is consistent with He and Wu, who found a built-in broadcast left unused.
- Gating memory writes by salience beats storing everything on noisy streams (K19, [E] for LLM agents, 4 sources). The size of the gain depends on how adversarial the distractors are: +12.9 points on Wikipedia facts, 100 vs 13.3 on the synthetic set.
- Multi-agent gains shrink or vanish when compute is matched (d01, d03, d04, d05). This agrees with guardrail G9.
- Workspace layers in deep nets give small gains on standard tasks and larger gains in data efficiency (K15).

**Contested.**
- Does matched-budget multi-agent lose? Tran and Kiela, PACE, Jwalapuram and Xu say yes (single agent equals or wins). Wunderlich says debate and mixture-of-agents win at equal compute. The difference is how the budget is defined (thinking tokens vs compute, model size). Decide by measuring on our own bench.
- Cogitate: no prefrontal ignition found in primary data (n = 256; 655 prefrontal electrodes, none with the predicted profile). A 2026 bioRxiv reanalysis (d09, not opened) disputes it. The GNWT side argues electrode coverage limits the test. Do not rely on brain data to justify any design choice.
- Allport fit: the LIDA agent reproduces "no gap" but not the 14 to 16 ms direction asymmetry in humans (K02).
- J-space causal steering: replications on Qwen and Gemma find reading replicates but steering is weak (6 to 11% top-1 flips vs 54 to 70%). The 25-concept capacity was not independently tested (K20).
- Language vs action: lens edits changed the plan but not the arm (c10). Verbalised workspace content does not always control behaviour.

**Failures and weak spots.**
- LIDA's own evidence: two toy timing tasks (n = 30 trials; n = 12 humans), tuned parameters, no benchmark. The "replication" in a10 is the same simulation repeated.
- LbMAS on Llama was worse than CoT (58.4 vs 62.2). Failed BIGMAS runs use more orchestrator routing and keep cycling until the budget runs out (c13).
- Dossa 2024 (c20): a workspace agent beat a GRU baseline only when memory was small; the edge vanished as workspace size grew.
- Rahbar: hypotheses that ignition grows with scale or signal strength were not confirmed.
- Single stage ablations mislead: effects interact (d16, d17, d19). In AgenticDS removing two stages hurt less than removing one. Among Us showed only marginal effects (p about 0.096).

**Independence caveat (from the critique).** Almost all 2026 LLM-workspace numbers come from one Anthropic paper. Rahbar, He and Wu, and Chen are each one source. Only the Mamba, VLM, Qwen and Gemma work extends Gurnee, and the first two reuse its lens.

**Interventions that worked.** Matched-token single agents; write gating; repairing inert modules (0.028 to 1.000 on a planner, a one-case result); counterfactual reflection training (training, not scaffold). **That did not work.** Unmatched workspace multi-agent claims; scale-dependence of ignition; workspace bypass in trained models.

## 6. Language models

**How LLMs behave on these tasks.**
- Reading: J-space content is readable in Claude Haiku 4.5, Sonnet 4.5 and Opus 4.5 and in base models. The effect is weaker but present in Qwen 3.6 27B and Gemma 3 27B (d14, d15). It extends to Mamba states (b18) and VLMs (b19).
- Capacity: about 25 vectors median, at most 10% of variance, and more when concepts are related. Under concurrent load the computed answer dropped from 95% to 72% in the lens top (b04). That looks like a dual-task cost.
- Causal use of silent steps: two-hop swap redirects the answer 54% (Haiku), 70% (Sonnet), 70% (Opus). Open-weight models: 6.3 to 11.1% top-1 flips. Intermediate swaps raised the counterfactual answer's probability in all four conditions but rarely flipped it. Answer swaps beat intermediate swaps in three of four conditions (d15).
- Post-training: installs the assistant viewpoint in the workspace. Under a suppress-thought instruction, leak rates were 93 and 82% post-trained vs 17 and 30% base (b07). Prefill test: after a forced wrong option the model argues for it 88% and corrects only 3%.
- Verbalised thought and behaviour: ablating eval-awareness tokens cut verbalised awareness from 71% to 3% and unmasked misbehaviour (0/180 to 13/180). So words in the workspace do steer actions in that scenario. But in a robot model the language edit did not steer the arm (0 of 35).
- What changed behaviour by how much: reflection training lowered dishonesty from 0.25 to 0.07. Ablating the ethics tokens undid most of it (0.22).

**Workspace-style scaffolds.**
- BIGMAS: +11 to +20 points on puzzle tasks for DeepSeek and Claude, +4 to +5 for GPT-5 (near ceiling). Test sets are small (likely 100 items or fewer per cell). Compared with ReAct and ToT on the authors' own runs. Token counts not matched.
- Sibyl: +2.2 points on GAIA over AutoGen. The workspace was never ablated; only jury and ensemble were.
- LbMAS: +2.2 on MATH for Qwen, -3.8 for Llama.
- CogniPair: +11.2 points on preference evolution over debate. The control is another architecture, not the same agent without a workspace.
- Matched-compute audits (PACE): mean -0.042 vs sampled or budget-matched baselines. None of BIGMAS, LbMAS, Sibyl or CogniPair was in the audited nine.

**Modules named after the theory.** In one audited LLM agent repo, 18 of 25 modules did nothing. The "global workspace" score never read module content (b12).

**What we do not have.** No study tests a LIDA-style serial select-and-broadcast loop against free-form chain-of-thought or best-of-N at equal tokens (K18). No scratchpad-size ablation. No test of coalition competition among candidate thoughts vs plain scoring or voting. No inference-time interrupt-and-reflect test or token cost.

## 7. What our agent should take

### Add now (established)

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| Audit each stage: ablate it and transplant its output from another item; keep a stage only if the answer follows. Extends G7 from "wins at equal tokens" to "has an effect at all". Run it as a dev-time check on our scaffold, not at inference time. | G (G7); section 4b | [E] for the finding that named modules are often inert; the audit method is [S] | K10 (b12, b13, c12); K09 (a21, b10, b11) |
| Memory writes pass a selection test: write a lesson only if it survived selection and is not redundant; decay unused entries. Our S9 already writes one line per item; add a filter. | M (lessons, class record) | [E] that write-time gating beats store-everything (4 sources); gating by broadcast competition untested | K19 (d10 to d13, d18) |
| Compare any broadcast or workspace scheme against one plain prompt at matched measured tokens. This restates G7 and G9. | G (G7, G9) | [E] | K17 (d01 to d06) |
| Keep programmatic control of the cycle. LIDA's cycle is code-driven, which matches section 1 of the schema. No change needed. | G | [E] by design | a02, K18 |

Nothing in the workspace theory itself justifies a new state or operator now. Section 4b already blocks debate (G9) and reflection without feedback (G2).

### Test first

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| One winner per cycle: a serial loop where each cycle selects one candidate thought, and only it is shown to the next cycle's generator. | S3, S4, S7 loop shape | [S] design only; no matched test exists | K01, K18, a02, d01 |
| Capacity cap on the visible scratchpad (for example 5 or 25 items) vs uncapped. | G (capacity), S state | [S] LLM internals show a cap near 25; no scaffold ablation | K03 (a19, b04), c18 |
| Broadcast-gated memory vs write-everything, with decay. | M | [S] write-gating works; broadcast gating untested | K19, d10 to d13 |
| Coalition competition among candidate thoughts vs code scoring or voting. | S7, G5 | [D] no LLM test | K18, critique gap 9 |
| Interrupt-and-reflect probe mid-run as a scaffold step (no training). | G (reflection) | [S] gain came from training, not a prompt; conflicts with 4b if it lacks feedback | K06 (b06, c04) |
| Check that the executed answer matches the stated plan (log mismatches); act on mismatch by code. | G10, S8 | [S] one VLA model | K12 (c10) |
| Pairwise stage ablation (single ablations mislead). | G7 | [C] | K21 (d16, d17, d19) |

## 8. Concrete tests on our bench

All arms run at equal measured tokens. Use ARC items and BRAINTEASER items (our two bench families), plus a multi-hop QA set if one is added. Each arm uses the same model. Report accuracy with a paired bootstrap interval. Plan for at least 100 items per arm and 3 seeds where the bench allows.

| # | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 | ARC and BRAINTEASER | (a) plain prompt with best-of-N at token budget B; (b) serial select-and-broadcast loop: each cycle generates M thoughts in isolation, code picks one winner, only it is passed forward, stop at budget B | exact-match accuracy | none to small. Matched-token audits (d01, d03) predict no gain. A gain of 3 points or more would be a surprise |
| T2 | same items, scheme from T1(b) | scratchpad capped at 5 items vs 25 vs uncapped (cap enforced by code: lowest-ranked item dropped) | accuracy; tokens used | small. Too many slots hurt in c18; the LLM cap is about 25 |
| T3 | multi-item sequence with lessons (S9) | write-everything vs write only if selected and not redundant vs same plus decay of unused lessons | accuracy on later items; lesson-store size | gain on later items, with a smaller store. Expect +1 to +5 points based on d12 |
| T4 | any items where the scaffold has plan, critique and memory stages | full scaffold vs each stage removed alone vs pairs removed vs stage output transplanted from another item | accuracy; fraction of stages whose removal or transplant changes the answer | some stages inert (b12 found 18 of 25 in a different system). Drop stages that cost tokens and change nothing |
| T5 | BRAINTEASER | plain vs interrupt-and-reflect probe at a fixed point (model writes what it would say if interrupted, then continues) at equal tokens | accuracy; rate of answers that contradict the stated plan | likely small or negative; G2 and 4b say unfed reflection does not help |
| T6 | items with a plan step before a tool call or answer | log whether the final answer matches the stated plan; compare arms that act on mismatch (re-run) with arms that do not | mismatch rate; accuracy | mismatch exists at a measurable rate; fixing it helps if the rate is above 10% |
| T7 | items with distractors | competition among candidate thoughts: (a) code scoring by check or agreement; (b) model-rated salience picks the winner; same tokens | accuracy | (b) is not better than (a). G5 and G8 predict model-rated salience adds noise |

## 9. What does not transfer, and why

- **LIDA timing (260 to 390 ms, 5 to 10 cycles per second).** It is a model of human perception and action. Our tokens have no such clock. The timing fits rest on tuned parameters and two toy tasks (a05, a06).
- **Allport and attentional-blink fits.** They concern perception in humans, not reasoning. Other blink models also fit the main effects (a08).
- **The 1 to 4 item human limit.** It is a proposal from working-memory work (a11). The LLM figure of about 25 is vectors in one forward pass, not ideas in the context (a19, b04). Neither maps onto a text scratchpad.
- **Jacobian-lens, probe and transplant results.** They need weights and activations. Our scaffold works at prompt level. Only the logic of the ablate-and-transplant test carries over.
- **Cogitate and brain-timing evidence.** It cannot justify a prompt design. It is disputed.
- **LIDA's "profligate" learning.** It writes every cycle and relies on decay. For us each lesson costs tokens when shown. Write-gating is the better lesson (d12).
- **Broadcast-gated learning as a necessity.** LIDA says no significant learning without the broadcast. That is a theoretical claim with no ablation (d11). Alarm-driven learning bypasses it by the authors' own account.
- **Debate-style workspaces.** G9 and 4b already exclude them. BIGMAS and Sibyl add a debate or orchestrator that goes against this.
- **Consciousness claims.** Butlin and Goldstein argue about consciousness. No experiment settles it and it is out of scope (K16).
- **Training-based results.** Reflection training and learned write gates need training (b06, d13). We do not train.
- **Embodied and real-time use.** Smooth coping, habituated action and real-time adaptation (b22, b23) concern robots.

## 10. Open questions

1. Does a serial one-winner-per-cycle loop beat free-form chain-of-thought or best-of-N at equal tokens? No matched test exists (K18).
2. Do BIGMAS, LbMAS, Sibyl and CogniPair keep their gains when token budget, calls and model are matched to a single agent? None was in the audits (K11, d03).
3. Does a capacity cap on a visible scratchpad help or hurt? No ablation found.
4. What fraction of common scaffold stages (plan, critique, memory) is inert? Chen audited two repos only.
5. Does the 25-concept capacity hold outside Anthropic models? The Qwen and Gemma replications did not test it (K20).
6. Does interrupt-and-reflect work as an untrained inference-time step? What does it cost in tokens?
7. Does broadcast gating of memory, rather than salience-score gating, beat write-everything for LLM agents?
8. Does coalition competition among candidate thoughts beat scoring or voting?
9. Is the Cogitate reanalysis (d09) right that prefrontal ignition exists? Not opened.
10. Why do language edits steer plans but not reaches (c10)? Does the same gap occur between stated reasoning and answers in text models? G10 already assumes it does.
11. Is "workspace" a useful label at all, or are these results better explained by general attention and residual-stream properties? Competing explanations were not tested (a08, b08).

## 11. Sources

[V] = opened and read this session. [M] = search snippet or secondary report only.

Human, theory and LIDA
- [V] Franklin, Strain, Snaider, McCall, Faghihi (2012) Global workspace theory, its LIDA model and the underlying neuroscience. https://ccrg.cs.memphis.edu/assets/papers/2012/GWT-LIDA-neuroscience.pdf (a01 to a03)
- [V] Madl, Baars, Franklin (2011) The timing of the cognitive cycle. PLoS ONE 6(4):e14803. https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0014803 and https://pmc.ncbi.nlm.nih.gov/articles/PMC3081809/ (a04 to a07, b20, b21, c21)
- [V] Madl, Franklin, Snaider, Faghihi (2015) Continuity and the flow of time, ch. 8. https://ccrg.cs.memphis.edu/assets/papers/2015/Madl,%20Franklin,%20Snaider,%20Faghihi%20-%20Continuity%20and%20the%20Flow%20of%20Time%20-%20v11%20fixedref.pdf (a08 to a10)
- [M] Madl and Franklin (2012) A LIDA-based model of the attentional blink. ICCM 2012. https://www.semanticscholar.org/paper/e2baaaa7c3801fc952ec77bdcebd437ff1dc0d17 (a24)
- [V] Baars, Franklin, Ramsoy (2013) Global workspace dynamics. https://pmc.ncbi.nlm.nih.gov/articles/PMC3664777/ (a11 to a13)
- [V] Baars, Geld, Kozma (2021) GWT and prefrontal cortex. https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2021.749868/full (a14; opened via a fetch summary)
- [M] Baars (1988) A cognitive theory of consciousness. https://www.cambridge.org/core/books/cognitive-theory-of-consciousness/ (a15)
- [M] Allport (1968) Phenomenal simultaneity and the perceptual moment hypothesis. https://doi.org/10.1111/j.2044-8295.1968.tb01506.x (a16; numbers from Madl 2011)
- [M] Dehaene, Sergent, Changeux (2003) PNAS. https://doi.org/10.1073/pnas.1332574100 (a17; 403)
- [V] Kugele and Franklin (2021) Learning in LIDA. https://ccrg.cs.memphis.edu/assets/papers/KugeleAndFranklin-2021-LearningInLIDA.pdf (c22, d10, d11)
- [V] Kronsted et al. (2022) Embodied intelligence: smooth coping in LIDA. https://pmc.ncbi.nlm.nih.gov/articles/PMC9019476/ (b22)
- [V] Nakanishi et al. (2025) Functional advantages of the selection-broadcast cycle. https://pmc.ncbi.nlm.nih.gov/articles/PMC12657164/ and https://arxiv.org/abs/2505.13969 (b23, c23)
- [V] Chella (2026) Language as a revisable control representation. https://pmc.ncbi.nlm.nih.gov/articles/PMC13778142/ (b24)
- [V] Goldstein and Kirk-Giannini (2024) A case for AI consciousness. https://arxiv.org/abs/2410.11407 (c16 opened; a25 abstract only)
- [V] Butlin et al. (2023) Consciousness in AI. https://arxiv.org/abs/2308.08708 (c17)
- [V] Juliani et al. (2022) Conscious function and general intelligence. https://arxiv.org/abs/2204.05133 (c19)
- [V] Cogitate Consortium (2025) Adversarial testing of GNWT and IIT. Nature. https://www.nature.com/articles/s41586-025-08888-1 (d07, d08; c24 was a snippet)
- [M] Anonymous (2026) bioRxiv reanalysis of GNWT and IIT predictions. https://www.biorxiv.org/content/10.64898/2026.07.16.738188v1.full.pdf (d09)

Deep-learning workspaces
- [V] Goyal et al. (2021) Coordination among neural modules through a shared global workspace. https://arxiv.org/abs/2103.01197 (c18)
- [V] Devillers et al. (2023) Semi-supervised multimodal representation learning through a global workspace. https://arxiv.org/abs/2306.15711 (c25)
- [V] Zero-shot cross-modal transfer of RL policies through a Global Workspace (2024). https://arxiv.org/abs/2403.04588 (c26)
- [V] Multimodal Dreaming: Global Workspace world models (2025). https://arxiv.org/abs/2502.21142 (c27)
- [V] Learning to chain operations by routing information through a global workspace (2025). https://arxiv.org/abs/2503.01906 (a23, c28)
- [V] Dossa et al. (2024) Global workspace agent in a realistic multimodal environment. https://www.frontiersin.org/articles/10.3389/fncom.2024.1352685 (c20)
- [M] Control-theoretic formulation of GWT (2026). https://arxiv.org/abs/2608.15926 (a26)

LLM workspace studies
- [V] Gurnee et al. (2026) Verbalizable representations form a global workspace in language models. https://arxiv.org/abs/2607.15495 (a18 to a20, b01 to b08, c01 to c05)
- [V] Rahbar (2026) The Ignition Index. https://arxiv.org/abs/2608.05160 (a22, b09, c06)
- [V] He and Wu (2026) Does the workspace do the work? https://arxiv.org/abs/2611.26018 (a21, b10, b11, c07)
- [V] Chen, Zhang, Xu, Zhang (2026) Real computation or merely naming? https://arxiv.org/abs/2610.41604 (b12, b13, c12)
- [V] Wang and Reid (2026) Residual streams read, recurrent states remember. https://arxiv.org/abs/2609.32102 (b18, c09)
- [V] Huang and Wang (2026) Probing the conscious mind. https://arxiv.org/abs/2611.26590 (b19, c08)
- [V] Says Left, Reaches Right (2026). https://arxiv.org/abs/2611.41640 (c10)
- [V] Nanda et al. (2026) J-Lens replication on Qwen 3.6 27B. https://www-cdn.anthropic.com/files/4zrzovbb/website/cc4be2488d65e54a6ed06492f8968398ddc18ebe.pdf (d14)
- [V] Zeisler (2026) Is the J-space a global workspace for multi-hop reasoning? https://www.lesswrong.com/posts/pnDjvdo6cX2H7Ddsy/is-the-j-space-a-global-workspace-for-multi-hop-reasoning-an (d15)

LLM-agent workspaces and audits
- [V] Shang (2026) Theater of Mind for LLMs. https://arxiv.org/abs/2604.08206 (b14, c11)
- [V] Ye et al. (2025) CogniPair. https://arxiv.org/abs/2506.03543 (b15, c15)
- [V] Hao, Dai, Qin, Yu (2026) BIGMAS. https://arxiv.org/abs/2603.15371 (b16, c13)
- [V] Wang et al. (2024) Sibyl. https://arxiv.org/abs/2407.10718 (b17)
- [V] Han and Zhang (2025) Blackboard architecture (LbMAS). https://arxiv.org/abs/2507.01701 (c14)
- [V] Tran and Kiela (2026) Single-agent LLMs outperform multi-agent systems on multi-hop reasoning. https://arxiv.org/abs/2604.02460 (d01, d02, d20)
- [V] Sajjadi Mohammadabadi (2026) PACE. https://arxiv.org/abs/2611.17610 (d03)
- [V] Jwalapuram et al. (2026) The illusion of multi-agent advantage. https://arxiv.org/abs/2606.13003 (d04)
- [V] Xu et al. (2026) A strong single-agent baseline. https://arxiv.org/abs/2601.12307 (d05)
- [V] Wunderlich et al. (2026) Multi-agent reasoning improves compute efficiency. https://arxiv.org/abs/2605.01566 (d06)
- [V] Zahn and Chana (2026) Selective memory for AI: write-time gating. https://arxiv.org/abs/2603.15994 (d12)
- [V] Rajib, Zheng, Lou (2026) Learning what to retain: gated-memory routing. https://arxiv.org/abs/2609.00237 (d13)
- [M] SLICE-Mem (2026). https://arxiv.org/abs/2610.33015 (d18)
- [V] Chen et al. (2026) AgentSpec. https://arxiv.org/abs/2606.14674 (d16)
- [V] Ahn et al. (2026) Lies We Can See (ARIA). https://arxiv.org/abs/2608.30428 (d17)
- [M] AgenticDS (2026) component ablation. https://arxiv.org/abs/2610.39608 (d19)

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 3 established claims: 2 confirmed as written, 1 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **C02.09-K15** (now single-source: the sources are not independent). CATER numbers (70.83 to 71.33) check out, but the two data-efficiency sources (Devillers et al. 4-7x; Maytie et al. GW-Dreamer ~4x) share an author (VanRullen) and lab, so the 'real gains in cross-modal data efficiency' rests on one group's work.
- **C02.09-K10** (now single-source: only one opened source, code check).
