# Critique: D03.10 Computability and complexity (cross-check)

## Corrections made (sources re-opened this session, arXiv PDFs via pdftotext)
Confirmed exactly: NPHardEval 0.24 / 0.25 / 0.02 (2312.14890); Dziri ChatGPT 55% and GPT-4 59% on 3x3-digit multiplication and 82.3% right-answer-with-wrong-graph (2305.18654); Deletang Transformer parity 52.0 and modular arithmetic 24.2 (2207.02098); ZebraLogic o1-full 81.0 overall, 97.2 small, 78.0 large, 42.5 X-large, R1 78.7 (2502.01100); PlanBench GPT-4 206/600 (34.3%) vs Instruct-GPT3 41/600 (6.8%) (2206.10498); Tree of Thoughts Game of 24 CoT 4% vs ToT b=5 74% (2305.10601); Lawsen p=0.9999 over T=10,000 gives under 37%, 12-13 disks at 64,000 tokens, Hanoi N=15 under 5,000 tokens (2506.09250); Li et al. S5 without CoT about 20% most of the time (2402.12875).
Corrections:
- a22 and a23 name the authors "Hong et al." for NPHardEval. The real authors are Fan, Hua, Li, Ling, Zhang (Michigan/Rutgers). b21, c09 are right. Use Fan et al. 2024.
- a14 lists "Opus and Lawsen". The arXiv listing credits Claude Opus as a co-author; treat it as a single-author-plus-model comment, not an independent lab.
- a17/a25 and others show mojibake "Del?tang" (Deletang). Cosmetic.
- Deletang score is max over 10 seeds, averaged over test lengths (not a 90% threshold as b19 wording implies in one place; the 90% bar is only for the "success" count in the paper's table). Cite as "best of 10 seeds".
- Duplicates: a12/a13/a21 and b16-b18 and c06/c26 are the same Dziri paper; a09/a20/b10/b11/c01 the same Merrill-Sabharwal paper. Counted as one source in claims.
- c17-c21 were not opened; claims rely on a-lines for the same works, not on those.

## Contradictions between sources
- Illusion of Thinking (Shojaee) vs Lawsen: collapse as real limit vs artefact of token cap and impossible River Crossing instances. Shojaee's own appendix says Hanoi failures occur within the first 10-15% of moves, well under limits (b05), which Lawsen does not address. Lawsen's code-output test has no sample counts. Verdict: contested.
- Turing completeness results (Perez, Schuurmans) vs TC0 limits (Merrill, Hahn): not in conflict once precision, uniformity and unbounded CoT are stated (a19, a29).
- Fine-tuning: NPHardEval says it helps P and hurts harder classes; Dziri says it does not transfer to larger sizes. Consistent direction, but different tasks.

## Weak spots
- Almost all LLM numbers are 2022-2023 models (GPT-3.5, GPT-4, Claude 2). Little 2025-2026 evidence on frontier reasoning models beyond Shojaee/ZebraLogic.
- NP-hard "0.02" mixes many models and tasks; the main figure gives per-task values, not a clean class effect.
- No source tests budget awareness directly (a model estimating its own needed tokens). That is the stated reason this subfield matters to the agent.
- Theory results are asymptotic; small N behaviour is not predicted.
- Cook/Levin (a05) comes from a Wikipedia page, not the original paper. Church 1936 and Turing journal versions (c17, c18) were not read; Turing text came from a mirrored PDF.

## Snippet-only items
None of a/b lines are snippet-only; c17-c21 and c20 (Kambhampati) were not opened.

## GAPS
1. Can an LLM predict, before solving, whether a task is beyond its serial-depth or token budget (calibrated abstain or switch to tool)? No study measures this directly.
2. Do 2025-2026 reasoning models (o3, R1, Claude thinking) still collapse at the same complexity once output limits and impossible instances are fixed (replication of Shojaee with Lawsen's fixes)?
3. At equal tokens, does writing code (Lawsen) beat listing steps across tasks of varying serial depth, and where does it fail?
4. What is the per-step error rate of current models on mechanical execution, and does step-level verification restore reliability (Dziri's exponential decay model)?
5. Does routing by complexity class (easy: no thinking; medium: thinking; hard: decompose or tool) beat always-think at equal tokens?
6. Does best-of-N or majority vote help more than one long chain on NP-complete instances (ZebraLogic suggests modest gains)? Replication needed.
7. Which formal results hold for real finite-precision models at practical context lengths, not only asymptotically?
8. Is there evidence that external memory (tape, scratchpad file) improves long-procedure execution in deployed agents, as Schuurmans predicts?
9. How do solver-in-the-loop approaches (LLM plus SAT/Z3 or planner) compare with pure LLM on NPHardEval-type tasks at equal tokens?

## Gap search results (evidence_d.jsonl, d01-d18; searched Dec 2026)
Method note: WebSearch budget was exhausted, so papers were found through arXiv search pages and opened as PDFs. Gaps 8 and 9 got no direct study.

1. Self-prediction of being beyond budget: PARTLY CLOSED. Hidden-state predictors estimate needed reasoning length before solving (d14: +7.9 points GSM8K at equal tokens, layers 12-17). Agents recognise blockers (84.4 percent) but act on them only 40.6 percent of the time (d15). Still open: the model itself predicting serial-depth or token need and abstaining, on serial tasks. New claims K18, K19.
2. Shojaee replication with fixes: CLOSED, answer mixed. Impossible River Crossing cases were an artefact (d01). Hanoi failure at about 8 disks survives staged output for Gemini 2.5 Pro (d01). 2026 open models solve classic Hanoi near-perfectly (24-25 of 25) but flat-to-flat Hanoi still breaks them (about half solved at n=3-5, 2/33 at n=7) (d03). K08 stays contested but narrowed; K09 strengthened as partial artefact.
3. Code vs listing steps: PARTLY CLOSED. Tool transcripts say tools move the cliff (d02, anecdotal); a tool-call environment on Hanoi did not (d05, Claude 3.7 and V3.1, loops). No equal-token sweep exists. Stays open, now as "tools help only if the model picks a good algorithm".
4. Per-step error and verification: CLOSED. Measured per-step error rates and voting that gave zero errors over 2^20-1 steps (d06, d07); self-conditioning and thinking effect (d08, d09); state loss during generation and steering fix (d04). K10 raised to established. New claims K15, K16.
5. Routing by class beats always-think: PARTLY CLOSED. Difficulty routing cuts 41 percent of tokens at -1.4 points on MATH500 (d13). Not tested on complexity classes or serial-depth tasks. Open.
6. Best-of-N vs one long chain: CLOSED with a split answer. Serial-depth tasks need one long chain (d10); math/science QA favours parallel coverage over self-revision (d11); logic grids give only +6 points from majority vote and none from a reward model, oracle pick gives 69.1 (d12). New claim K17. Replication on NP-complete instances at equal tokens is still missing.
7. Finite precision at practical lengths: OPEN. Only a tighter asymptotic hierarchy found (d16, K20).
8. External memory improving deployed agents: OPEN, indirect support only (state-restoring steering d04; clean history d08; MAKER's stateless microagents d06). No study of a persistent scratchpad file in a deployed agent was found.
9. Solver-in-the-loop vs pure LLM at equal tokens: OPEN. Searches returned one SMT-supervised training paper (2609.34660, not opened) and nothing on NPHardEval-type tasks with solver tools.

Caveats: d18 is listing-only (opened:false). d02 is transcript evidence. d03/d04 numbers are per-cell counts of about 33. Most 2026 papers are single-lab preprints not yet replicated.
