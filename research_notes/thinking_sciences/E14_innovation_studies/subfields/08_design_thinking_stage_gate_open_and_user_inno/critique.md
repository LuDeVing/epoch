# E14.08 critique (cross-check of evidence_a, evidence_b, evidence_c)

## Re-opened sources (10 key numbers)
Opened full text this session: Laursen & Salter 2006 PDF, Urban & von Hippel 1988 PDF, Holzner et al. 2025 (arXiv 2505.17241), Si et al. 2024 (2409.04109), Si et al. 2025 ideation-execution gap (2506.20803), Yeverechyahu et al. (2409.08379), plus arXiv abstracts for Maier et al. (2510.08338).

Confirmed:
1. Urban & von Hippel: 78.6% first choice, constant-sum 2.60 (39% above own system, over twice best commercial), purchase probability 51.7%, first-choice t=12, non-response t=.15, 23% of user firms built own PC-CAD, one user over 25 man-years.
2. Laursen & Salter: 2707 firms, survey to 13,315 units, response 41.7%, breadth tipping point 11 sources, depth parameters not significant for INNIMP, firms draw deeply on about one source.
3. Holzner et al.: g=-0.048, CI [-0.257, 0.161], p=.653, I2=98.9%; Egger z=-3.363, p=.001; trim-and-fill adds 24 studies, g=0.364 CI [0.131, 0.596].
4. Si et al. 2024: novelty 4.84 / 5.64 / 5.81, N=298 reviews, 79 reviewers, 109 reviews per AI arm, about 5% non-duplicate of 4000 seeds.
5. Ideation-execution gap: 43 experts; AI ideas drop 1.049, 1.760, 1.879 on a 1-10 scale.
6. Yeverechyahu et al.: 1,187 pairs, +6.816 commits per quarter (39.55%) TWFE; 4.894 (28.40%) synthetic DiD.
7. Maier et al.: 57 surveys, 9,300 responses, 90% of test-retest reliability, KS above 0.85.

Corrections:
- a03: the mean 2.81 belongs to INNIMP (imitative innovation turnover share) in Table 3, not to new-to-world turnover (INNWORLD). Do not quote 2.81% as the new-to-world mean.
- a03: the 41.7% response rate refers to the main mailing; a second top-up mailing of 6,287 also went out. The 2707 is the usable analysis sample, so "41.7% of 13,315" is not exactly the final count.
- a02: significance differs by measure. First-choice share t=12 (1% level), but the constant-sum preference was significant against the user's own system only at the 10% level (t=2.1). Evidence line should not imply uniform p<.01.
- a16 vs c01: both quote the same Wharton study at different versions. Working-paper version: GPT-4 plain 46.8%, seeded 49.3%, 35 of top 40 from GPT-4. Published version: zero-shot 46.4%, few-shot 49.3%, top 40 = 5 human, 15 zero-shot, 20 few-shot. These agree (15+20=35); treat as one source, not two.
- c14 and c26 repeat b01-b05 (same meta-analysis). They are not independent evidence.

## Contradictions between sources
- Quality vs diversity: LLM ideas rated equal or better on purchase intent (a16, c01) and novelty (a18), yet Terwiesch Study 1c found human ideas more novel (40.6% vs 36.7% and 36.1%, b08). Rater type and rubric change the sign.
- Meta-analysis (g=-0.05, null) sits against single studies with large positive LLM effects. Publication bias is likely (Egger p=.001); the adjusted g=+0.36 is a model assumption, not an observation.
- Ideation judged better (Si 2024) but execution worse (Si 2025): the same group reverses its own earlier headline.
- Liu et al. (c15) report LLM agents beating IDEO concepts on all five 7-point measures; Miao et al. (a19) report human designers ahead on innovation (p=.017). Rater panels differ and are small.
- Agent Ideate (c17) win rates swing from 86% to 12% by domain: tool use helps in computer science and hurts in NLP.

## Weak spots
- Almost all LLM evidence uses GPT-4 class models (2023-24). Only Terwiesch Study 3 and Holzner's model moderators touch newer models; o3-mini diversity 0.495 was lower still.
- Founding-era studies (Urban & von Hippel, Laursen & Salter) are single-sample; the Spaeth replication (a26) was never read. No failed replication of lead-user or open-search curves was verified.
- Design thinking evidence is mostly self-report survey (a10, Study 2 N about 126) or education meta-analyses; no firm-outcome RCT seen. STEM-education effects (d 0.81-0.88) are not evidence for agent reasoning.
- Stage-Gate: only descriptive adoption surveys, no controlled test; adoption figures (54-88%) vary by survey and come partly from search summaries.
- Small human-AI studies (a24 N=35 with 44.5% attrition; a25 N=39) cannot carry weight.
- Maier et al. purchase-intent simulation is from a single company's personal-care surveys.

## Seen only in snippets or not opened (opened:false)
a07, a08, a11, a12, a26, a27, b23-b25, b27-b35 (several meta-analysis numbers come from abstracts only: Oduro r=0.20, Yu r=0.436, Evanschitzky 233 studies), c12, c13, c20-c23. Claims K12 and K13 rest partly on these and are flagged accordingly.

## GAPS
1. Does a staged diverge-then-converge scaffold (double diamond) beat flat chain-of-thought at equal tokens on a current model (not GPT-4), with blind rating and execution-based scoring? Only Miao et al. tested this, with 6 raters.
2. Does the ideation-execution drop (about 1-2 points) generalise beyond NLP research ideas to code, math or planning, and can a pre-execution check (simulated run, critic with rubric) shrink it?
3. Which cheap diversity levers (random persona, random constraint, negative examples of earlier ideas, dedup-resample) give the most unique ideas per token on 2025-26 models? Terwiesch tested up to GPT-4o and o3-mini only.
4. Are there failed or null replications of lead-user and open-search results (Laursen & Salter inverted U, Franke et al. lead-user marketplace link)? Spaeth et al. 2012 not read.
5. Is there any controlled evidence that hard gates with kill rules (Stage-Gate) improve outcomes versus soft review, in firms or in LLM agent pipelines?
6. Do LLM judges agree with human experts when ranking ideas at current model sizes? Si et al. found near-chance (45-53%) balanced accuracy; Kireyev et al. (153 contests) and Lane et al. field studies suggest otherwise and were not opened.
7. Does simulated-user elicitation (Elicitron, semantic similarity rating) predict real user choices on tasks outside personal care and requirements engineering?
8. Why does tool/retrieval use help in some domains and hurt in others (Agent Ideate 86% vs 12% win rate)? Which task features predict the sign?
9. Does the human-AI diversity loss (g=-0.86) apply when an LLM agent consults a second LLM or a retrieval pool, or only when humans are anchored by AI output?
10. What do the open-sourced "user innovation" ideas (von Hippel, communities) imply for agents: can a pool of user-contributed examples serve as few-shot seeds without collapsing diversity?

## Gap search results
Note: WebSearch budget ran out after 3 calls; arXiv, OpenAlex and Semantic Scholar APIs were rate-limited (429), so Crossref and direct paper fetches were used. Evidence in evidence_d.jsonl (d01-d16). Claims updated: K02, K05 (now established, rewritten), K06, K10, K11, K14 (now contested); new K19-K22.

1. Staged diverge-converge vs flat CoT on a current model: OPEN. No new test found.
2. Ideation-execution gap beyond NLP, pre-execution critic: OPEN. Only proxy-score work found (Zhang 2026 never runs ideas; Combinatorial Creativity is synthetic). d05, d06, d07.
3. Cheap diversity levers on 2025-26 models: PARTLY CLOSED. MMR select-then-refine gives +1.90 strong ideas on a 3B model (d06, weak). Thinking mode widens the human gap (d14). Random persona, constraint and negative-example levers on 2025-26 models not found.
4. Failed replications of lead-user and open-search: PARTLY CLOSED. Franke et al. 2006 read: supports ahead-of-trend, not expected benefit (d08, d09). No null replication found. Laursen-Salter replication draft (Spaeth et al.) unreachable (d10). Still open for the inverted U.
5. Controlled evidence for hard gates: PARTLY CLOSED. Sethi & Iqbal 2008 survey (120 projects, abstract only) finds hard gate criteria harm novel products (d11). Nothing controlled; nothing for LLM pipelines.
6. LLM judges vs experts at current sizes: CLOSED for research ideas. Best judge 72.6% overall, 68.5% novelty, about 55% expert-expert; novelty judges unstable (d01-d03). Kireyev and Lane seen as abstracts only (d04, d16).
7. Simulated-user elicitation outside personal care: OPEN. No new source found.
8. Why tools help or hurt (Agent Ideate): OPEN. Full text re-read; no tested cause, single run (d15).
9. Does diversity loss apply to LLM-consults-LLM: CLOSED in direction. Cross-model similarity is 71-82% and 0.83 cosine, so a second LLM is not an independent source (d13, d14). Not tested for retrieval pools.
10. User-contributed examples as few-shot seeds: OPEN. No direct test; d13 and d14 suggest model-written seeds will not add diversity.
