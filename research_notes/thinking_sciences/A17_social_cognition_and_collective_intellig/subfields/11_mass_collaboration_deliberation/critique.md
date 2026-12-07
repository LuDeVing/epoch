# A17.11 Mass collaboration, deliberation: cross-check critique

Note: the earlier run's claims.jsonl and critique.md were not in the folder, so both were rebuilt. evidence_a/b/c kept unchanged (78 lines). No evidence_d.jsonl exists.

## Re-opened sources (full text, this session)
Confirmed against the arXiv PDFs unless noted:
1. Du et al. 2023 (a06, a07, c06): arithmetic 81.8 vs 67.0, GSM8K 85.0 vs 77.0, chess 122.9 vs 91.4, biographies 73.8, MMLU 71.1, validity 45.2. Confirmed.
2. Choi et al. 2025 (c04, c05): Qwen2.5-7B vote 0.7691, decentralised MAD T=2 0.7377, Conformist 0.7625, oracle 0.8236. Confirmed.
3. Wojcik et al. 2022 (a01, a03): 15,368 notes, 10,321 tweets, 2,558 users, 93,560 helpful ratings; 22% (any algorithm) and 41% (Wave 2 matrix factorisation) less likely to agree. Confirmed.
4. Schoenegger et al. 2024 (a22, c09): 0.20 vs 0.19, t(60)=0.19, p=0.850, t(30)=-2.35, p=0.026, equivalence bound 0.081. Confirmed.
5. Bakker et al. 2022 (b01, b02, b03): 3211 in 746 groups, 78% over mean opinion, 65.6% on divisive rounds, 0.47 gap. Confirmed.
6. Hackenburg et al. 2025 (b19): 720 messages, N=25,982, 5.77 and +1.26. Confirmed.
7. Fish et al. 2025 (a12, b12, c03): 84 of 100 excellent/exceptional (54 + 30), mean 5.31, single participant under "well", 86.7% pairwise. Confirmed. Added detail: baseline slate mean 5.15, 50 + 28 high ratings, 3 participants under "well".
8. Tessler et al. 2024 (b22, c01): N=5734 confirmed from the Science abstract (via Europe PMC); abstract says AI statements were preferred and rated more informative, clear and unbiased. The 56% vs 44% figure was NOT confirmed and stays unverified.

## Corrections and flags
- Tessler N: a13 says "over 5,000" and b22 said "about 5,734, unverified"; now confirmed 5,734. The 56% preference share remains second-hand (b22, c01).
- Fish baseline: a12 mentions only the main slate; the baseline had 3 people under "well", so the gap between slates is small (5.31 vs 5.15) and rests on 100 people.
- a22 and c09 are the same study described twice; they are one independent source, not two.
- a06 and c06 are the same paper; a07 is the same paper again.
- b25: source name has a corrupted character (Gronlund); a20, a21, b23, b24, b25, c01, c20, c21 were not opened and carry no verified numbers.
- c20 has year 2024 but the arXiv id is 2605, so the year is likely wrong (2026).
- c13 mixes a September 2026 comparison with a June 2026 window; operator self-report, not independent.
- c14 numbers (46%, 62%, 103%, 97%) are second-hand; c17-c18 and c16 effect sizes are partly figure-only.

## Contradictions between sources
- Debate: Du 2023 shows a clear debate gain; Choi 2025, Smit 2024 and Wang 2024 find the vote does as well or better at equal compute and that more rounds can hurt. Different models (ChatGPT-era vs 7-8B open models) and test sets; not settled for frontier models.
- Diversity: Page's diversity-over-ability result is attacked by Romaniega (mathematical critique, self-published); the reply side (Singer, Kuehn) was not opened.
- Wikipedia: polarized teams give higher quality (b07), but the data is observational with self-selected teams.
- Consensus tools: LLM statements are preferred (Bakker, Tessler), yet the original authors (c02) say minorities may be over-weighted after critiques and that the evidence base is thin.
- Notes: observational reductions in resharing (46% to 67%) vs a small lab experiment with no condition effect (b16).

## Weak spots
- Almost all LLM deliberation evidence is UK, one or two topics, short sessions, with agreement as the outcome. Agreement is not truth.
- Many LLM numbers are best-of-tuned or use small test sets (31 forecasting questions, 200 items).
- The subfield is marked "background only" for the agent; the main transferable result is "include a vote arm at equal tokens".
- No source tested a frontier-model deliberation scaffold at equal tokens against best-of-N with a separate judge.
- Wikipedia/Tapscott-Williams founding material (Giles 2005, Page 2007, Landemore) was only seen in snippets or not opened.

## GAPS
1. At equal tokens, does multi-agent debate with frontier models beat majority vote or best-of-N with a separate judge on open-ended (not closed-answer) tasks?
2. Does a consensus-synthesis step over divergent drafts raise correctness (not agreement) versus picking the best draft, and does it lose minority-correct drafts?
3. Is the Tessler 56% vs 44% preference figure and the replication on the representative citizens' assembly in the paper? Get the full text.
4. Does diversity of personas or prompts raise ensemble accuracy at equal tokens, and under what task conditions (Hong-Page boundary)?
5. How often does an LLM agent abandon a correct answer after a confident wrong peer message, and what check stops it (persuasion risk, Hackenburg)?
6. Do bridging-ranking selections (note intercept across viewpoints) beat simple majority-of-judges selection when judges are LLM personas?
7. Replications of the Wikipedia quality findings (Giles 2005, Shi 2019) with larger or newer samples.
8. Effect sizes in the deliberation meta-analyses (Caluwaerts, Theuwis 2024; Gronlund 2017 enclave effect of -0.16): verify.
9. Does LLM-written critique with required external citations beat uncited critique in correcting an agent's error?
10. Human-validated test of delegate-agent deliberation (Habermolt-style) vs direct voting on a task with ground truth.

## Gap search results
Sources are in evidence_d.jsonl (d01 to d18, all opened in full or as stated). Budget used: 2 WebSearch calls. arXiv, OpenAlex and Semantic Scholar APIs were rate-limited, so papers were opened by direct arXiv PDF.

1. Debate vs vote or best-of-N at equal tokens, frontier models, open-ended tasks: PARTLY CLOSED. Four independent studies (d01 Smit 2024, d02 Zhang 2025, d03 Wang 2024, plus Choi 2025 already held) show debate does not beat CoT plus self-consistency, and gains depend on tuning. Open-ended side: d04 USC matches voting and works on free text but sits below an oracle. Still open: no test with frontier reasoning models, and none with a separate judge at equal tokens. New claim K19.
2. Consensus synthesis vs picking the best draft, and loss of minority-correct drafts: PARTLY CLOSED. d05 shows synthesis from one strong model beats mixed-model synthesis (6.6 LC points; synthesis beats vote and best-of-N in principle) and d04 shows the pick-based selector is the bottleneck (90.2 vs oracle 96.2). Whether synthesis drops a correct minority draft was not measured by anyone found. K20.
3. Tessler 56% vs 44% and the assembly replication: STILL OPEN at primary level. Science full text is paywalled. d15 confirms N=5734 and the assembly replication in the abstract; d16 and search summaries repeat 56% ("more than 56%") but give no assembly numbers. Keep 56% as second-hand.
4. Persona or prompt diversity at equal tokens (Hong-Page boundary): PARTLY CLOSED. d10 method-level diversity beat SC at equal or lower cost, large where the baseline is weak (Blocksworld 4/5 +29.6). d05 shows quality beats diversity in mixing models. d07 shows persona effects are small within one model (1.9 points) and larger across models. d02 shows cross-model heterogeneity helps debate. No direct replication of Hong-Page with LLMs. K13 stays contested.
5. Abandoning a correct answer after a confident wrong peer: CLOSED enough for the agent. d06 (flip tables, up to 12.0 point drop), d07 (disagreement collapse 81% to 41% with a judge), d08 (self-revision flips). Not solved: a payoff prompt did not help (d06). K21.
6. Bridging selection vs majority of LLM-persona judges: OPEN. No direct test found; d18 and d14 are the nearest (selection rules, LLM judges), neither compares bridging to majority.
7. Wikipedia quality replications: PARTLY CLOSED. d17 lists replications (small, 4 to 80 entries, mixed, medicine mixed; PLOS ONE 2014 99.7% accurate and 83.8% complete) but is a secondary summary; Giles 2005 itself is paywalled. No large new random-sample replication found.
8. Deliberation meta-analyses: CLOSED with a correction. d11 is a systematic review of 80 studies (direction counts, no pooled effect size); "Caluwaerts and Theuwis 2024 meta-analysis" appears to be a mis-citation. The enclave effect of -0.16 was NOT found: d12 (Gronlund 2015 abstract) reports no effect size. Treat -0.16 as unverified. d13 adds large online deliberation data. K23.
9. Cited vs uncited critique: PARTLY CLOSED. d09 CRITIC (tool evidence) beats its no-tool ablation by about 5 to 7 F1 on QA; d08 shows model-only critique fails. No study varies citation alone on a peer critique. K22.
10. Human-validated delegate-agent test vs direct voting: OPEN. d14 Habermolt is a deployment report with LLM judges on 10 deliberations. K24.

Net: closed 5 and 8; partly closed 1, 2, 4, 7, 9; open 3 (primary), 6, 10. Claims added K19 to K24; statuses changed: K04 single-source to contested (replications by d01, d02, d03 weaken the founding result).
