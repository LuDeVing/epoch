# B03.02 Free energy principle: cross-check and critique

## Numbers re-opened this session (full text, pdftotext or journal PDF)
1. Dutta et al. 2026 (a19/b21/c09): 0.375 at ~219 tokens vs 0.0417 at ~112 tokens. CONFIRMED (arXiv 2608.19202 text).
2. Cooper and Velasquez 2026 (c13-c15): 97.1 vs 89.2 percent (Diagnosis), 87.3 vs 69.6 (Bandit), 66.5 vs 2.5 (RockSample 8x8), 98.4/73.7/72.8 inspection, 50.1/25.1 epistemic-only. CONFIRMED. CORRECTION: Diagnosis reward is reported three ways in the same paper (-1.50 vs -2.37 in text, -1.58 vs -2.72 bootstrap means, -2.56 vs -3.12 in an appendix table at another setting). Treat reward numbers as approximate. Also note a tuned information bonus (w=100) gets 99.3 percent on Diagnosis.
3. Beckenbauer et al. 2025 (b19): "average factor 3.03" (printed "3,03"), baseline 11 percent, 100 percent over 25 runs medium, 76.67 percent hard 25x25. CONFIRMED as stated by the authors. CORRECTION: Table 1 in the PDF text is garbled (rows misaligned); per-condition runs are 10 to 36, so CIs are wide (half-width about 15 pp by design). The "free energy" part is a benchmark signal; no ablation isolates it from the orchestration node beyond a "FE benchmark only" arm, which scored lower on hard mazes (0.0 in one row).
4. Bouchaffra 2026 (c19): perplexity 28.4 to 33.4 at 20 percent head pruning, FLOPs -18, throughput +22. CONFIRMED. The 33.4 is a 17.6 percent rise, not "modest" in all readings; evidence line says GSM8K, text says perplexity, which is odd for GSM8K (unresolved).
5. Reflection-Bench (b23): 68.78 CoT and 68.23 free output (Claude-3.5-Sonnet), o1-preview 66.57 direct, DeepSeek-Reasoner 64.56 direct. CONFIRMED. CORRECTION: 66.57 and 64.56 are "direct generation" scores, not necessarily the models' best settings.
6. Tschantz et al. 2019 (b14): under 100 epochs, an order of magnitude over DDPG (plotted to 1500). CONFIRMED. The claim is the authors' own, with the exploitation term only for control.
7. Isomura et al. 2023 (b08): n = 127, 514, 129 electrodes from 7, 30, 6 experiments; APV n = 965 vs 296 electrodes from 9 experiments. CONFIRMED (Nature Comms PDF). Note: electrodes are the unit, not independent cultures; experiments are the true N (6 to 30).
8. Aguilera et al. 2022 (a16): noise 1e-3 with Cyb = 0 still diverges (Fig 5B). CONFIRMED in text (line "even very small noise").
9. Dutta c10 base model: a20 says prompt selection stopped at 400 questions and ~50,000 tokens; not re-checked.
10. Wen 2025 and Prakki 2024 are position or qualitative; no numbers to check.

## Contradictions and weak spots
- Falsifiability: proponents (a03, a10, b06) and critics (c20, c25) agree the principle is unfalsifiable. The dispute is whether that is a virtue. Colombo and Wright, Sanchez-Canizares, Andrews seen only as snippets.
- Aguilera 2022 vs Ramstead and Sakthivadivel 2022 (c23): both agree the algebra; disagree on consequence. Not resolved by data.
- Every LLM study uses EFE or active inference as a decision rule. None tests the FEP. All LLM gains are on author-built tasks with small n; Dutta's clarification result confounds extra tokens with questions (107 more tokens per task).
- Cooper and Velasquez compare EFE to planning without an epistemic term, the weakest baseline; against tuned information gain, EFE wins on cost, not success.
- Prakki (a21, b18, c01-c03) is one paper counted three times in the evidence files; independence is 1.
- Dutta appears as a18, a19, a20, b20-b22, c07-c11: one paper, independence 1.
- Isomura culture result: one group; replications cited (Lamberti 2023) not opened. Alternative explanations (generic Hebbian plasticity fits) not checked.

## Only seen in snippets (not opened)
a12, a13, a23, c24-c26, c30, b24-b26, c29 (numbers), c18 (table), a14 and a15 (not read this session).

## GAPS
1. Does an EFE-style probe choice beat a tuned plain information-gain probe for an LLM at equal tokens on a public benchmark (not author-built tasks)?
2. Is the Dutta clarification gain (0.0417 to 0.375) still present when the no-question baseline spends the same extra tokens on self-elaboration?
3. What do Colombo and Palacios (2021) and Colombo and Wright (2018) actually argue and cite? Open the full texts.
4. Has anyone independently replicated Isomura 2023 or Lamberti 2023 culture results, and do non-FEP learning rules reproduce them?
5. What is the effect of the Orchestrator "free energy benchmark" alone versus a plain progress score (true ablation, larger n)?
6. Do LLM agents with the tight action-perception loop (Kulveit et al. prediction) differ measurably from open-loop ones in calibration?
7. Which published tests of process theories (predictive coding, precision weighting) show effect sizes in humans, and do any transfer to LLM prompting?
8. Is Cooper and Velasquez's Diagnosis reward reported consistently in the released code or appendix?
9. How do Aguilera-type parameter-range results extend to nonlinear systems (newer 2023-2026 work)?
10. Does sophisticated inference (b10) beat standard EFE planning in any LLM-sized planning test?

## Gap search results (2026-12-07)

Gap 1 (EFE probe vs tuned plain information-gain probe at equal tokens, public benchmark): STAYS OPEN. No EFE study on a public LLM benchmark found. Closest: BED-LLM (ICLR 2026) uses expected information gain on 20 Questions; Animals success 88 vs 44 prompting vs 55 CoT vs 78 for a plain Split probe (GPT-4o-mini), tokens not matched. Deng 2026 (tau-bench) raises Pass@1 16.5 to 18.3 (retail) and 13.3 to 17.3 (airline). Cooper and Velasquez show a tuned bonus gets higher success (99.3 vs 97.1) at a reward cost, on author-built toy tasks. [d13, d14, d09]

Gap 2 (Dutta gain vs self-elaboration): STAYS OPEN empirically, resolved analytically. Gain is 1/24 to 9/24; the style is hidden and answers simulated, so elaboration could not recover it. No matched-token arm exists. [d11, d12]

Gap 3 (Colombo and Palacios, Colombo and Wright): CLOSED. Opened both full texts. Colombo and Palacios 2021 is about ergodicity, NESS and attractors, not unfalsifiability; Colombo and Wright 2018 treats the unfalsifiable and tautology labels and says FEP is not a plain tautology if probabilities are propensities. The title "Good science and questionable philosophy" belongs to Sanchez-Canizares 2021 (Entropy 23:238); evidence b24 misattributed it (and its DOI). [d01-d04]

Gap 4 (Isomura/Lamberti replication, non-FEP rules): STAYS OPEN. Citation list (34 works, titles only) shows no replication or critique; Lamberti 2023 is a focal-stimulation memory study, not a test of Isomura. A review notes earlier mismatch effects may be stimulus-specific adaptation. [d20, d21]

Gap 5 (Orchestrator ablation vs plain progress score): STAYS OPEN. Full text has no progress-score arm; arms are solo, FE benchmark only, FE plus orchestration; cells have 10 to 36 runs. Note the abstract's "11 percent baseline" does not match the solo rates in the results (32 percent easy, about 30 percent medium for GPT-4.1-nano). [d05, d06]

Gap 6 (tight loop vs open loop calibration, Kulveit prediction): STAYS OPEN. Nothing found; searches returned only generic calibration surveys.

Gap 7 (effect sizes of process-theory tests in humans, transfer to prompting): PARTLY. Only secondary summaries (Tang 2018 EEG null interaction, 2025 pain study); no meta-analysis found; the primary pages were blocked, so opened is false. [d22]

Gap 8 (Diagnosis reward consistency): CLOSED. Code link is in the paper (github.com/PatrickAllenCooper/rho_aif); I did not run it. Reward is inconsistent inside the paper (-1.50 table, -1.58 bootstrap CI, -1.80 and -2.56 in other runs); success figures are consistent. [d07]

Gap 9 (Aguilera results in nonlinear systems): MOSTLY CLOSED. Aguilera 2022b (Lorenz, asymmetric Ising) and Pearson 2026 preprint (Gray-Scott) both fail the blanket condition; Sakthivadivel 2022 gives a weak-blanket reply (only abstract read). [d15-d17, d19]

Gap 10 (sophisticated inference vs standard EFE in LLM-sized planning): STAYS OPEN. Only exact-search toy POMDPs (horizon 2 to 3) and MCTS-EFE vs POMCP (97.2 vs 89.7 percent, Tiger H=10); no one-step EFE arm, no LLM. [d10]

New caution from the discount result: the EFE success edge fell from +7.8 to +1.0 points at gamma 0.95. [d08]
