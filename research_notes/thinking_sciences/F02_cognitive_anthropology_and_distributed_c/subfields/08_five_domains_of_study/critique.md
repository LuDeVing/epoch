# Critique: F02.08 Five domains of study (Sutton 2006)

Note: the task said an earlier critique.md and claims.jsonl existed. They did not exist in this folder, and no evidence_d.jsonl existed. Both were written fresh this session from evidence_a/b/c (79 lines). Claims: F02.08-K01 to K14.

## Corrections made (re-opened sources, 8 arXiv PDFs and the Nature page)
Confirmed exactly: PAL GSM8K 72.0 / CoT 65.6 / direct 19.7 and GSM-HARD 61.5 / 20.1 / 5.0 (b06, b07); Nye polynomial 8.8/31.8 direct vs 20.1/50.7 scratchpad (a12, b01); Huang self-correction tables (b10) and debate vs self-consistency (b11); ReAct ALFWorld 71/45/37, worst ReAct 48, gain 33-90% avg 62% (a15); Voyager 3.3x, 2.3x, 15.3x, 6/11/21/102 iterations (a17, c10); Kosmyna 15/18 vs 2/18 failed quotation, 54 participants, 18 in session 4 (b15, c08); Sprague "as much as 95% of CoT gain on MMLU" from equals-sign questions (b04); Camerer 2018: 13 of 21 (62%), replication effect about 50% of original (b21).
Corrections / refinements:
- b12 said a single agent "matches the best" multi-agent framework. Table check: ChatGPT-3.5 single 76.09 vs CMD(6) 77.39 vs MAD 74.13. CMD is 1.3 points higher, so "close to" not "matches".
- b10 note: the Huang table's "round 1 / round 2" labels sit on call counts 3 and 5 (GPT-3.5 CommonSenseQA 75.8 -> 38.1 -> 41.8). Numbers right; the first number is the standard-prompting baseline, not a round.
- a14: HotpotQA ReAct 27.4 vs CoT 29.4 stays as read from text; the table was garbled, not re-verified.
- a02 and b18 duplicate each other for Sutton's five domains; the domain list comes from Wikipedia summary, not the paper text (a01 abstract only).
- Camerer's page lists Sparrow 2011 in references; the per-study failure of Sparrow was not read from the page text this session (kept as recalled, flagged contested).

## Contradictions between sources
- Self-correction: Huang (no gain without outside signal) vs Reflexion (HumanEval 91% vs 80%, with an external test signal). Reconciled: the signal matters. Not a true conflict.
- ReAct helps on ALFWorld but not on HotpotQA vs CoT; the "environment helps" claim holds only when the environment gives checkable feedback.
- Gerlich (b17) reports correlations -0.49 and -0.68/-0.75 in different sections; unresolved.
- Kosmyna (EEG, n=54) vs Bastani/ALEKS (large field data) agree in direction; Instructor-designed AI trial (c21, 7,200 students) shows benefit when the tool is designed. So harm depends on design.

## Weak spots
- Human-side offloading evidence (Sparrow, Ward, Mueller, Henkel, Risko) is unopened (snippets/knowledge). Treated as weak priors.
- a21-a24 (Dell'Acqua, Riedl, Stromberg, AgentDS) are read only through one 2026 framework paper's table; no primary opened.
- Cognitive Workspace (a25/c02/c03): Cohen d above 23 on 8 documents with GPT-3.5 is not credible as a real effect size; MemGPT 10-20% reuse is an estimate.
- c04 (cognitive virus model) is an unvalidated theoretical model.
- Kosmyna: small n, preprint, EEG interpretation contested.
- Almost no study tests Sutton's taxonomy itself; the five domains are an organising device. Social scaffold evidence for LLMs is thin (debate underperforms).
- Embodied skill (domain 4) has no LLM test found; only analogies.
- Search coverage was limited (c25: rate limits, search budget gone).

## GAPS
1. At equal tokens, does a code/tool executor (PAL-style) beat written CoT on our own benchmarks, and for which item types? (decision for S/O tool use)
2. Which external check signals (execution, retrieval, unit tests, a verifier) make second-pass revision help, and how much each adds over self-consistency at equal calls?
3. Does a persistent verified skill/memory store (Voyager-style) improve a text-only reasoning agent on held-out items, and does it need self-verification (-73% when removed)?
4. Does Cognitive Workspace-style active memory beat plain RAG and MemGPT on a public long-context benchmark, with honest statistics?
5. When should the agent call a tool vs compute internally? Is reliability-gated tool use (Risko-Gilbert logic) better than always-call?
6. What are the primary-study numbers for Dell'Acqua et al. 2026 jagged frontier, Riedl & Weidmann synergy, and AgentDS (currently secondhand)?
7. Does Sparrow 2011 Google-effects fail in the Camerer replication and in later multi-lab replications (open the per-study result)?
8. Is there any LLM study of "embodied skill" or epistemic action (probe-before-commit, as in Kirsh and Maglio Tetris timings) with measured gains?
9. Does the human offloading harm (Bastani, Kosmyna) have an agent analogue: does copying cached answers hurt transfer to novel variants?
10. Is there any empirical test of Sutton's five-domain taxonomy as a design checklist (e.g. ablating one domain's resources from an agent)?

## Gap search results (evidence_d.jsonl, d01-d18)
Opened this session: CRITIC, PoT, Voyager, Dynamic Cheatsheet, Cognitive Workspace, Xiong memory study, Dell'Acqua working paper, AgentDS report, Tool-Overuse Illusion, When2Tool, Tree of Thoughts, SWE-agent (PDF text via pdftotext). Hesselmann 2020 abstract only. Blocked: Nature (Camerer), PMC full text, SSRN, Semantic Scholar and OpenAlex (rate limit). WebSearch: 5 used; the sixth was refused by the shared budget.

1. Equal-token PAL/PoT vs CoT: PARTLY CLOSED. PoT beats CoT by 8% to 20% (zero-shot average +12%) but was never matched on tokens; AQuA-like algebra stays about 58%. Matched-token test must be run on our own items (d03).
2. External signals for revision: CLOSED in direction. Tool or interpreter feedback adds (ChatGPT AmbigNQ F1 74.9 vs 67.3 no-tool vs 65.4 SC; TabMWP +20 to +30), tool-free revision adds about nothing or hurts. Per-signal gain over SC at equal calls: still OPEN (CRITIC uses up to 3 rounds) (d01, d02).
3. Persistent verified store: PARTLY CLOSED. Voyager shows unseen-task gains (about 1.4 to 1.9x fewer iterations) and -73% without self-verification, but in Minecraft. Dynamic Cheatsheet is the text-only test: big when a reusable solver exists (GPT-4o Game of 24 10 to 99), but part of the AIME gain comes from the memory-free instruction control, n=30, no CIs, small/reasoning models gain little (d04 to d07).
4. Cognitive Workspace: CLOSED as unsupported. No accuracy measured, RAG reuse 0% by construction, MemGPT number estimated. Honest benchmark comparison: OPEN (d08).
5. Tool vs internal: PARTLY CLOSED. Models overuse tools; prompting gates fail; trained or probe gates cut 38% to 83% of calls with small loss. Not usable via closed API; reliability-gated rules for our scaffold untested (d14 to d16).
6. Primary numbers: Dell'Acqua CLOSED (d10, d11), AgentDS CLOSED (d12; note no human-only arm). Riedl and Weidmann OPEN (not found).
7. Sparrow in Camerer: PARTLY CLOSED. Experiment 1 (Google Stroop) failed to replicate and a closer replication was inconclusive; per-study Camerer numbers not read; memory experiments not re-tested (d13).
8. Embodied skill/epistemic action in LLMs: OPEN, only analogue is Tree of Thoughts (d17).
9. Offloading harm analogue: PARTLY CLOSED. Experience-following means stored wrong traces are copied and spread (d09); transfer to novel variants not directly tested.
10. Test of the five-domain taxonomy: OPEN. Closest is interface ablation in SWE-agent (d18).

Corrections: a search summary attributed the 25.1% figure only to speed; the paper uses 25.1% both for speed inside and for the quality gain over the control mean outside (+1.47 on a 1-10 scale). Claim K11 raised to established (as no evidence), K12 raised to established (primary opened), K04 and K10 set to contested.
