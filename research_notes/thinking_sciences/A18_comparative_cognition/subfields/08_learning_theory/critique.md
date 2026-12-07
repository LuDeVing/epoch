# A18.08 Learning theory: cross-check and critique

Note: the task said critique.md, claims.jsonl and evidence_d.jsonl might already exist. None existed in the folder at run time (only evidence_a/b/c, 26 lines each), so both files were written fresh. Claims are K01-K15; the gap searcher continues at K16.

## Corrections made (sources re-opened this session)
1. CheeseBench (2604.10825): evidence c06 mixes versions. Abstract v1: 6 open-weight models, best Qwen2.5-VL-7B 52.6% ASCII, random 32.1%. v2 (latest): 13 LLMs, best open 68.0%, random 38.0%, Claude Opus 4.7 86.7%, GPT-5.2-Codex 82.2%. c06 matches v2. c08 ablations (default 46.7%, CoT 31.9%, h=1 57.0%, h=10 26.7%, k=4 51.9%) are in both versions but come from Qwen2.5-VL-7B at 15 trials per environment, which the paper calls noisy. The ablation baseline (46.7%) is not the headline 68.0% (best of three view modes). Do not mix them.
2. ImplicitMemBench c05: r=0.63 (p<.05) is about priming. Models with stronger priming effects (>50) made more constraint violations. It is not a general "constraint violations" correlation. Other numbers (c01-c04: 65.3/64.1/63.0, 17.6 vs 75.0, 93.8 vs 60.0, Claude-4.1-opus 76.67 vs 41.67, best classical 69.7) confirmed.
3. Kamin blocking (a19, b02): confirmed .45 vs control .04 (text) or .05 (table 1) in Seraganian 2023; the paper itself disagrees. Seraganian says 12 experiments remain after dropping floor-effect ones (2, 3, 15).
4. Moran 2020 (b06-b08): confirmed N=1,478, g=0.12 [0.05,0.20], 0.05, 0.03; earlier meta g=0.20 [0.13,0.28], bias-corrected 0.07 [-0.006,0.14].
5. Hayes 2024 (a09, a23): F(1,1160)=147.39, accuracy .815 vs .746, inverse temperature 20.243 vs 11.265 confirmed.
6. Krishnamurthy 2024 (b19, c12): one satisfying configuration out of 48 (GPT-3.5, Llama2) plus GPT-4 configurations; suffix failure in over 60% of replicates confirmed. The "72 for GPT-4" count was not re-verified.
7. Reflexion (c17): 91% vs 80% HumanEval, 130/134 ALFWorld, absolute 22%, plateau between trials 6 and 7, hallucination rate 22% confirmed. Note the 22% hallucination plateau belongs to ReAct-only. The paper text also says HumanEval gain "as much as 11%" and HotPotQA 20%.
8. RW-Steering (a14, b15, c15): 39.8% and 23% confirmed from abstract and text. Per-model contamination curves (74.1/61.9/47.8) not re-opened.
9. Monea 2025 (c10): abstract says 500M to 70B; evidence says 0.5B-72B. Minor; 72B may be in the body. 6.2% to 72.2% not re-verified.
10. Schubert 2024 (a10, b16): abstract confirms asymmetry and reversal under counterfactual feedback. The 0.93 posterior was not re-opened. The a10 line says "Claude v1.3 at temperature 0 as reference model".
Wang 2026 (c18): abstract confirms Pavlovian approach became more human-like and loss aversion fell below neutral; P values not re-checked.

## Contradictions between sources
- Kamin control value .04 vs .05 inside one paper (Seraganian).
- Maes 2016 / 2018 say blocking fails across 15 experiments; Seraganian 2023 and Soto 2018 say design problems (floor, same modality, one-trial test) explain it. Neither side has a clean decisive test. Seraganian worked in Kamin's lab (disclosed).
- Attention-as-conditioning (a12, a13, b22): extinction "97%" is an analytic delta-rule result; "13.9%" is a trained-model figure; they are different measures and look contradictory only on first read.
- Evidence b18 says GPT-4 and Claude-1 reached human-level on 5 of 6 performance metrics; c13 says GPT-3 was below human in directed exploration. Different models and tasks, not a true conflict.

## Weak spots
- Founding studies are covered only through Wikipedia and psychclassics (a01-a04, b10-b13). No Pavlov dog or trial counts, no Skinner rates, no original Rescorla-Wagner paper, no Garcia & Koelling numbers (a20 unopened).
- Several evidence lines are derived or duplicates (b22/b23 repeat a12/a13, c19-c26 are derived), so "independent_sources" counts were kept low.
- a12 authors not captured; the paper is a preprint with no replication.
- LLM-specific tests of blocking, extinction, partial reinforcement and schedules: zero found (b25, c21). The area is empty, so most "background only" claims have no direct agent test.
- ImplicitMemBench and CheeseBench are 2026 preprints with LLM-judged scoring (94% LLM-judged in ImplicitMemBench) and unreplicated.
- a11, a21, b05, b09, b24 were not opened (snippet only).

## GAPS
1. Does a first-attempt avoidance of a previously failed tool or phrasing (the ImplicitMemBench classical-conditioning item) improve when the scaffold keeps an explicit lessons note, at equal tokens? ImplicitMemBench gives only baseline numbers.
2. Why is inhibition (do not do X) at 17.6% vs preference (do X) at 75.0%? Is it prompt wording, or the structure of memory? A matched paired test is missing.
3. Is the Krishnamurthy result (only external summarised sufficient statistics worked) reproduced on 2025-2026 frontier models and reasoning models?
4. What are the exact figures in Schubert 2024 (learning rates, N of runs) and does asymmetry persist in current models with thinking enabled?
5. Do cue-competition effects (blocking, overshadowing, latent inhibition) appear in LLM in-context learning at all? No paper found; a small direct test could be designed.
6. Does partial reinforcement or reward sparsity change persistence and drift in LLM agents (analogue of instinctive drift and the partial-reinforcement extinction effect)? Zero studies found.
7. Is the Rescorla-Wagner "less prevalent signal over-weighted" pattern (RW-Steering) fixable by prompt or scaffold, not fine-tuning, at equal tokens?
8. What are the original numbers for Pavlov (salivation, trial counts), Skinner (rates, schedules), Garcia & Koelling licking data, and the Rescorla 1968 contingency study, from primary or textbook sources?
9. Does Maes 2016 have a decisive follow-up (2019-2025) that settles blocking replicability, or a many-labs replication?
10. Do reflection loops that use feedback (Reflexion, Pan 2024) show reward hacking in our own agent at equal tokens, and which guardrail catches it earliest?

## Gap search results (2026-12-07, evidence_d.jsonl d01-d21)

Method notes: the WebSearch budget was already used up, the OpenAlex and Semantic Scholar APIs were rate limited, and Pavlov (archive.org), Garcia & Koelling (escholarship) and Rescorla 1968 could not be read as PDF. Sources used: arXiv PDFs saved to D:/research_scratch/A18.08, psychclassics.yorku.ca, Europe PMC abstracts, arXiv search pages.

1. Lessons note and first-attempt avoidance (ImplicitMemBench): PARTLY CLOSED, no equal-token test. d16: oracle Mem0 + key info lifts Qwen2.5-7B conditioning 35.67 to 76.00 (overall +12.51) but DeepSeek-R1 only 69.67 to 70.00; MemAgent 20.0 to 22.0, MemGPT 16.0 to 25.0, MEM1 35.67 to 63.00. Recorded as K21.
2. Inhibition 17.6 vs preference 75.0: STAYS OPEN (d17). No paired wording control in the paper; items differ in topic, so wording is confounded. Matched pair test still needed.
3. Krishnamurthy on newer models: PARTLY CLOSED (d03, d02, d01, d15). GPT-5-class models solve raw-history exploitation puzzles (GPT-5-mini perfect), but nobody reran the end-to-end exploration test. Austin 2026 (Qwen3-32B, Gemini 3.1 Flash Lite thinking) confirms summarised history beats raw history. All LLMs still lose to plain linear regression on contextual bandits. Correction found in d15: only 10 of the 72 GPT-4 configurations were actually run (N=10), so K06 was reworded.
4. Schubert exact figures: CLOSED for the original (d04: alpha+ 0.87 vs alpha- 0.10, 50 runs, PP 0.93; full feedback 24 runs; t(23)=5.9 and 5.7). Thinking-mode persistence STAYS OPEN. Closest later evidence: d10 (GPT-4.1, Gemini-2.5, DeepSeek; N=200 runs; learning rates 0.09-0.33, near-ceiling inverse temperature) and d01 (reward-sign bias persists in a thinking Gemini).
5. Cue competition in LLM ICL: STAYS OPEN, now a documented empty literature (d18, d21). Exact-phrase arXiv searches for Kamin blocking, latent inhibition, classical conditioning + LLM found nothing besides ImplicitMemBench. The 2024 'blocking' paper on curriculum effects is a different effect.
6. Partial reinforcement and drift: STAYS OPEN (d18). Closest material: Wang 2026 rigidity (d10: lock-in under stable reward, loss-shift 0.01-0.10) and Skinner 1948 (d09) for noncontingent reward. No LLM partial-reinforcement study found.
7. RW-Steering fix by prompt or scaffold: STAYS OPEN (d19). Only a filtering baseline exists: at 95 percent contamination Qwen2 quality 47.8 baseline, 55.5 filter, 76.2 fine-tuned. No equal-token prompt-only test.
8. Original numbers: PARTLY CLOSED. Pavlov (d06-d08) and Skinner 1948 (d09) now have exact figures from the Classics site (table images unread). Still open: Garcia & Koelling licking data and Rescorla 1968 (d20 not opened), Ferster & Skinner schedule rates.
9. Decisive follow-up to Maes 2016: PARTLY CLOSED, answer is no (d11-d14). No many-labs replication. Blocking has been seen in rodent dopamine-lab designs (Maes 2020, Usypchuk 2025), a 2021 review proposes sign- vs goal-tracking as a moderator, and 2025 studies (taste-running aversion in rats, virtual water maze in humans) failed again. K02 stays contested.
10. Reward hacking in our own agent: PARTLY CLOSED from literature (d05), STAYS OPEN as an own-agent test. Pan 2024: better prompts only lower the effect, larger models worsen it; detection works by more feedback rounds, several loop types, and atypical observations. No ranking of which guardrail catches it earliest.

New claims K16-K21; changed: K02 (more evidence), K05, K06 (reworded counts), K08, K09, K11, K14. Not opened this session: d20, d21 (flagged opened:false).
