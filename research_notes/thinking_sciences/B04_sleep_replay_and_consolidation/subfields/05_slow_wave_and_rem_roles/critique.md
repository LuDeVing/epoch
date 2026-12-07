# B04.05 Slow-wave and REM roles: cross-check critique

Note: the task said critique.md and claims.jsonl already existed. They did not (only evidence_a/b/c.jsonl). Both were written in this pass. No evidence_d.jsonl existed.

## Numbers re-opened this session (from PDFs/text in D:/research_scratch/B04.05)
Confirmed: Ng 2025 BF10=58.35 and 111.04; Papalambros 2017 9.2 words and 26.8%; Payne 2012 r(27)=0.57 (minutes) and 0.58 (REM%); Klinzing 2017 63.65% and 54.91%; Morgenthaler 2014 REM 11.9% and F=6.52; Ngo & Staresina t=2.28; Lipinska 2019 d=0.52 and 1.79; WSCL ablation 4.70/25.68/27.61/35.68; Sleep-time compute up to +13%/+18% and 2.5x cost; Zou 2026 76 to 60 percent.

## Corrections and caveats to add
1. Zahn 2026 (c09/c10): the +5.64 pp headline is Qwen-judged, Llama-3.1-8B, rank 256, 5/5 seeds (SD 2.31). The r=128 run was a null (per-seed deltas -2 to +6). A Sonnet re-judge gives +3.54 pp (p=.0086); judge agreement was weak (kappa 0.229). A shuffled-pair control gave +1.74 pp. Treat the effect as about 2-4 pp, judge-dependent. The c09 "p=0.0055" figure was not re-checked.
2. Sleep-time compute (b20): the "5x" figure was not found by plain text search in the extracted PDF (binary-matching text). The 13%, 18% and 2.5x figures are confirmed; 5x remains from the abstract-level read.
3. a15/a16/b10/b11 (Marshall 2006, Ngo 2013) are abstract-only. Their effect sizes are not verified; use b13 pooled numbers instead.
4. a06/a07/a08/b09 (Plihal & Born 1997, Wagner 2001, Payne 2008) were not opened; numbers there are from secondary sources.
5. a11 and b08 disagree in framing but not in direction: Lipinska finds emotional memory better after both sleep and wake; Schafer 2020 finds no sleep advantage in recognition. The two are not independent in the underlying study pool.
6. a19 and b14 are the same paper (Ng 2025); count as one source.
7. a21 and b24 are the same paper (Tadros 2022); a13 and b12 are the same paper (Papalambros 2017).

## Contradictions
- Emotional memory and REM: Wagner 2001 and Payne 2012 positive vs Morgenthaler 2014, Lipinska 2019, Schafer 2020 null or sex/task-dependent (male-only d=1.08 vs mixed 0.50).
- REM value in machines: WSCL and Robinson 2022 give REM-like replay large gains on top of NREM; Shinde SCM shows no REM effect; Zou finds corruption never helps; Phasor says REM-only wins for reversal learning. Machine "REM" is not one thing (noise, generative replay, cross-domain mixing, high temperature).
- SWS vs N2: the Born account says SWS; Ng 2025 stage moderators are inconclusive (BF 0.7 to 2).

## Weak spots
- Almost all machine "sleep" papers are 2026 preprints by single groups, small models, 3 to 10 seeds, no replication.
- None tests at equal tokens against a simple best-of-N or longer-thinking baseline. Sleep-time compute is the closest.
- Human effects are small (g 0.25 to 0.44); expect small gains from any analogue.
- Biological evidence is in humans with word lists; transfer to agent memory is by analogy only.
- Seen only in snippets/search summaries: SleepGate full text was opened (b21) but c20 was a search summary; Liu 2025 (c25) not opened; Golden 2022 numbers not extracted (a23).

## GAPS (most decision-relevant first)
1. At equal total tokens, does a faithful offline rewrite of agent notes (NREM-like) beat the same tokens spent on longer test-time thinking, on multi-session tasks?
2. Does adding a recombination step (REM-like, cross-domain pairing) give transfer gains over faithful replay alone in prompt-only or memory-only agents, with two independent judges?
3. How does replay timing or selection (tagged-important vs uniform vs mismatched context) change retention in LLM memory, as the up-state vs down-state result predicts?
4. What fraction of the agent gains from sleep-style steps comes from forgetting and de-duplication (interference reduction) versus replay itself (the interference vs active-consolidation split)?
5. Do emotion/importance tags cause preferential retention that helps or harms (Payne trade-off: gist kept, background lost) in agents, and is that good for task success?
6. What are the exact effect sizes in Marshall 2006, Ngo 2013 and Plihal & Born 1997 (not opened here)?
7. Is the REM-dreaming-as-noise (Hoel) benefit real for LLMs: does injected noise at replay ever beat clean replay for generalisation, beyond Zou's single-model test?
8. Do the 2026 sleep-for-LLM results (SleepGate, SCM, Language Models Need Sleep, Discovery by Dreaming) replicate outside their authors, with larger models and per-task numbers?
9. What is the minimum number of offline cycles and the best ordering (replay then recombine vs reverse) in an agent, given REM-after-SWS ordering is unproven?
10. Does the Ng 2025 age/moderator pattern have any machine analogue (a weaker base model benefiting more or less from consolidation)?

## Gap search results

Evidence is in evidence_d.jsonl (d01 to d23). Network note: arXiv and OpenAlex search APIs were rate limited, so papers were found with 2 WebSearch calls plus PubMed, Europe PMC and arXiv PDFs. A third search was refused (budget used up).

Closed or mostly closed:
- Gap 6 (Marshall, Ngo, Plihal and Born numbers): PARTLY. Plihal and Born abstract opened (N=20, SWS 5x, REM 2x, p<.005). Marshall and Ngo full texts are paywalled (Nature auth redirect, Cell 403), so their own effect sizes and N were not recovered. Their replications were found instead: Sahlem 2015 (N=12, active +3.1 vs sham +3.8 words, null); Henin 2019 (N=12 and N=19, BF10 0.302, 0.299, 0.249, null with 95% power); Baldassarri 2026 (N=34 home CLAS, null). K02 and K03 changed to contested. Pooled g=0.25 from b13 stays the best number.
- Gap 8 (replication outside authors): PARTLY. Sleep-time compute 5x confirmed in abstract text (fixes critique caveat 2). Discovery by Dreaming newer text shows nulls at r=128 on three base models and at 70B; K14 changed to contested. SleepGate and SCM still have no independent replication. Behrouz was not re-opened. DreamBench-SWE is an independent preregistered test of the memory-hygiene idea (d13).
- Gap 10 (age or weaker-model analogue): PARTLY. Machine effect depends on base model (Qwen +2.56, Mistral -4.29, 70B null). Human side: CLAS in early AD dz=0.42 (d07). No direct weak-vs-strong test inside one family.
- Gap 9 (cycles and ordering): PARTLY on number of cycles. Lee 2026 gives dose-response (N=1/2/4: op8 0.124/0.168/0.230). Ordering (replay then recombine vs reverse) remains untested in any LLM study found.

Narrowed but still open:
- Gap 1 (equal total tokens vs longer thinking): OPEN. Best evidence is sleep-time compute (Pareto shift, but test-time-only wins slightly at the highest budgets) and DreamBench-SWE (verbatim memory matches typed consolidation). No study compares a faithful offline rewrite with the same tokens spent on longer test-time thinking on multi-session tasks. SHARP and Lee show offline passes help only when the online window is too short.
- Gap 2 (recombination over faithful replay, two judges): OPEN, leaning negative. In-context cross-domain pasting gave -9.2 pp on a 671B model and a null on another vendor; shuffled control +1.74 vs +5.64. No prompt-only or memory-only agent shows a recombination gain with two judges.
- Gap 3 (timing and selection): OPEN. SWC idle-window vs token-threshold timing was near-identical in early runs (no table). REALM use-based reconsolidation +2.01 and +2.13. No LLM test of up-state vs down-state analogues.
- Gap 4 (forgetting vs replay): OPEN. Dedup shrinks the store with no accuracy gain (76.8 vs 78.4 raw); aggressive merge 48.4. SleepGate's only ablation is decay-only (12.5%). Bazhenov 2026 reads sleep replay as interference reduction in networks. Nobody isolated forgetting from replay in an LLM agent.
- Gap 5 (emotion or importance tags): OPEN. SWC shows the Payne-style trade-off in a machine (gist kept, dates lost, 3.05% preserved, fixed to 62.39%). PsychoAgent salience re-ranking changes retrieval but human ratings were not significant. No task-success evidence.
- Gap 7 (noise at replay): OPEN. Only Zou 2026 (corruption never helped) plus the shuffled-pair control (structured pairing beat random). No other test of Hoel's noise idea.

New caveat: Discovery by Dreaming's p=0.0055 and CI figures match the paper, but the headline effect now sits next to powered nulls at larger scale, so use the 2 to 4 pp judge-dependent range only for 8B-class LoRA, not for agents.
