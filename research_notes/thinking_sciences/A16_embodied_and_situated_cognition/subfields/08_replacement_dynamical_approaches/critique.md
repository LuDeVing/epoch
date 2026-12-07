# A16.08 Replacement / dynamical approaches: cross-check critique

## Corrections and confirmations (sources re-opened this session)
1. Ko and Geiping 2026 (arXiv 2606.30571, appendix C.4): the 23.6% mean contraction is the topic-matched figure. Centroid-averaging gives 44.0% and the authors say it overstates consensus. Sign of dominance differs for 7 of 17 pairs. Use 23.6% only. (evidence d01)
2. Han et al. 2024 (arXiv 2409.15454): confirmed -83.3% (Qwen1.5-7b arithmetic, 36% to 6%, 25 shots), -44.0% (Llama3-8b), large -8.7% vs small -20.8% at 25 shots, 100 samples per cell. Note the noise: with 100 samples, small drops are not reliable. (d02)
3. Liss et al. 2026 (arXiv 2608.11207): numbers confirmed (78.1% vs 46.1%, CIs), but the users are simulated. The "+32 points" must not be read as a result on people. (d03)
4. Gurkan et al. 2026 (arXiv 2606.05408): confirmed 87% / 93% / 300 steps; added 120-chain variance test and the prompt spread (under 10 to over 250 unique programs). (d04)
5. Aguiar and Baillargeon 2003 (PMC4212222): Exp 1 numbers confirmed (40.5 vs 31.5 s, F(1,28)=4.46; 12 of 16). Groups of 16 are small. (d05)
6. Not re-verified: Marcovitch and Zelazo 1999 logistic coefficients (b05), seen in snippets only; Semantic Scholar and OpenAlex were rate-limited. Do not quote them as checked.
7. Not re-verified: Thelen 2001, Beer 2003, Munakata 1998 numbers (evidence files mark them opened; I did not re-open them). Spencer 2001 is listed in a12 as N = 92 and b01 as "about 92"; consistent.

## Contradictions between sources
- Thelen et al. 2001 vs Munakata 1998: both reproduce delay and A-trial effects, so the standard task cannot separate "no representation" from "graded representation". Spencer et al. say the error does not inform the object concept; Munakata says it can.
- Wellman et al. 1986 found no overall A-trial effect; Marcovitch and Zelazo 1999 found one. Thelen 2001 argues the conflict is due to differing designs. Resolution comes from the authors of the favoured model.
- Brooks claims no representation; Mueller 2007 argues the real break is with central control, and the machines carry as much representation as classical AI. Beer 2023/2026 says the bare dynamical hypothesis is too weak to be a theory.
- Aguiar and Baillargeon: perseveration without reaching or delay. This is awkward for a motor-field-only account.
- Han et al. report humans do not show the LLM effect (largest gap 2.0%). The A-not-B analogy to infants is therefore a label, not a shared mechanism.

## Weak spots
- Brooks 1991 and Elephants paper: no head-to-head numbers; argument from engineering and evolution. Learning never scaled; 3 hardware layers.
- The infant evidence is about motor planning in 8 to 12 month olds. It carries no direct claim about reasoning.
- Most LLM dynamical-systems papers (2026) are single-group, single-model or small-model (deepseek-r1:8b, 1.5B), with embedding-space metrics rather than task accuracy: Tacheny, Ko and Geiping, Vasilenko, Jaca, Kaplanski.
- Liss et al. use simulated users and an author-built control. Maruyama et al. (11 modules, 14 hours) and Zhang and Lu report no outcome numbers.
- Only Han et al. test a human-derived task directly on LLMs; no independent replication seen, no frontier models.
- Shaji et al.: memory gains small and inconsistent; models hallucinate success.

## Seen only in snippets (opened:false)
a13 (Clearfield 2006), a21, a22, a23 (HKB), b05, b19, b20, c23 to c26.

## Fit with the schema
Brooks-style reactive control conflicts with a fixed procedure (SCHEMA G and S/O structure). The usable parts are monitoring ideas: detect same-answer streaks, detect contraction in revision loops, and check claimed success against state. None argues for adding a new operator (section 4b).

## GAPS
1. Does the Han A-not-B streak effect appear on the agent's own base model (frontier size) at equal tokens, and does a streak-breaking step remove it?
2. Does an external selection or check step stop self-revision loops from collapsing into short cycles, and at what token cost?
3. Can contraction (falling embedding dispersion) in a revision loop be used as a reliable stop signal, and does it predict accuracy rather than just similarity?
4. Does Han et al. replicate with an independent group, with 1000+ samples per cell and closed frontier models?
5. Do multi-agent debates drift to model-specific attractors with frontier models, and does the drift lower answer accuracy versus a single agent at equal tokens?
6. Is there any measured task-accuracy benefit from reactive (no-plan) control over plan-then-act in LLM agents, beyond Deng et al. and the harness ablations?
7. Does vague versus targeted feedback in 12-turn loops (Javaji et al.) hold across models, with exact per-turn numbers?
8. Do the Marcovitch and Zelazo 1999 logistic coefficients and the Wellman 1986 meta-analysis agree with the effect sizes cited by Thelen 2001 when read in full?
9. Does Liss et al.'s feedback-controller lift survive real users or a second simulator?
10. Does labelling a strategy in the trace (analogue of Miller and Marcovitch 2011) reduce lock-in in LLM loops?

## Gap search results
Searches: WebSearch budget was exhausted, OpenAlex and Semantic Scholar rate-limited, so work used direct arXiv PDFs. New evidence d06 to d16.

1. Han streak effect on frontier base model, streak-breaker: OPEN. Han et al. state they ran no large-scale closed-model tests; better pretraining (Llama3 vs Llama2) lowers the effect (d09). No streak-breaking test found.
2. External selection stopping loops: PARTLY CLOSED. Without outside feedback, revision does not help (Huang: GPT-3.5 CommonSenseQA 75.8 to 38.1; GPT-4 GSM8K 95.5 to 89.0; d10). Bad feedback is the failure (61% wrong fix; d11). Gurkan et al. did not test selection (d15). Token cost per catch not measured; Olausson (d12) gives the resample-at-equal-cost frame.
3. Contraction as stop signal: OPEN. Ko and Geiping have no ground truth (d14); Self-Refine uses model-made stop signals (d11).
4. Independent Han replication, 1000+ samples: OPEN. None located.
5. Multi-agent drift versus accuracy: ACCURACY HALF CLOSED. Homogeneous debate does not beat CoT or self-consistency (Smit d06; Zhang et al. d07: wins in about 15% of 36 configurations). Drift-to-accuracy link with frontier models: OPEN.
6. Reactive versus plan-then-act: MOSTLY CLOSED for what was read. ReWOO 42.4 vs ReAct 40.8 at 1986 vs 9795 tokens (d13). Old model, one benchmark.
7. Javaji per-turn numbers: CLOSED with a caveat (d08). Effect depends on domain: code peaks turn 1; math gains to turn 12 under targeted prompts. Few models, 50 math problems.
8. Marcovitch and Zelazo coefficients, Wellman 1986: OPEN. Sources not reachable (d16); b05 remains snippet-only.
9. Liss et al. with real users: OPEN. No follow-up found.
10. Strategy labelling in LLM traces: OPEN. No study found.

Net effect on the schema: strengthens "check before revise" and "cap revision passes". Still no new operator (section 4b).
