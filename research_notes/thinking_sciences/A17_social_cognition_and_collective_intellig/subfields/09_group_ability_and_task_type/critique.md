# A17.09 Group ability and task type: cross-check critique

## Numbers re-opened this session (11 checks)
Confirmed from full text: Self-MoA +6.6 AlpacaEval and +3.8 average (2502.00674; table has 53.1 and 65.7); Kaesberg voting +13.2% reasoning, consensus +2.8% knowledge, 3.38 vs 1.42 rounds, AAD +3.3, CI +7.4 (2502.19130); HiddenBench 30.1% vs 80.7%, +0.348 at N=3, +0.064 at N=5, Reveal-All 0.926, structured 0.800 (2505.11556); Choi et al. voting 0.7691, single/MAD 0.7377, conformist 0.7625, follower 0.7629, oracle 0.8236, vanilla 0.7332 (2508.17536); selection paper 0.810, 0.512, 0.496, 0.179, 0.929 (2603.20324); guided collaboration 79.0/52.0/45.0 and GPT-4o+Qwen 46.0 vs 74.0 (2602.13639); Almaatouq 1,200 people, 197 groups (196 valid), 200% time rise (PMC8433503); Rowe 2021 r=.26 (CI .10-.40, 857 groups).

## Corrections
1. a10 (via a secondary page) says Rowe's r=.06 is "c with criteria, member IQ controlled". The Rowe abstract says r=.06 (CI -.08, .20) is average member IQ vs group performance, in the 5 samples (366 groups) that controlled for IQ. Also the abstract says 8 independent samples, 857 groups, ~80% underpowered; a10's "19 samples, 7 independent" and "21.1% adequately powered" were not confirmed. Use the abstract.
2. Wynn et al. table (2509.05396): model symbols were lost in text extraction, so row labels in c02 and c03 are NOT verified. The label "3xMistral MMLU 33.6 to 24.4" sits on a mixed-type row (9.2 drop), and "largest drop -12.0 (1 LLaMA + 2 Mistral)" is the 1,1,1 row (MMLU 40.0 to 28.0). The numbers are right; the configuration names are doubtful. The robust, confirmed facts: debate lowered CommonSenseQA accuracy in all 10 rows; the largest drop was 12.0; single-agent baselines 74.8/82.6/93.2 (GPT-4o-mini). The claim "2 strong + 1 weak fell below lone strong on all three tasks" is NOT confirmed (one row shows MMLU 81.4 to 82.2). K03 is down-weighted to this.
3. Spelling: the journal credits "Philips"; the task text says Phillips.
4. Wikipedia cites Yip and Cote 2013 for the selection-task half, but that paper is about emotion understanding and risk taking. The "selection tasks follow the most able member" half has no verified human source here.
5. Woolley 2010: a07 gives average/max IQ vs checkers r=.18/.13, while b03/b09 give r=.15/.19 with c (Wikipedia). Different outcomes, not a conflict.

## Contradictions
- Mixed vs same-model teams: Wang 2024 MoA, Heter-MAD (+6.4%, +8.2%), ReConcile say mixing helps; Self-MoA says quality beats diversity (quality coefficient above diversity on MMLU, CRUX, MATH). The split follows aggregation format and whether members are of similar quality.
- Weak member: harmful in debate (Wynn, guided collaboration), helpful under judge selection (0.929). This is the human least-able vs most-able rule showing up in LLMs, but no single paper tests it with matched tasks.
- c factor: Woolley, Engel, Riedl support; Bates and Gupta, Cred and Howardson, Rowe doubt.

## Weak spots
- The core claim (task-type split) has no read human source with numbers. Devine and Philips full text (k, N, task moderators) was never opened; O'Brien and Owens 1969 and Tziner and Eden 1985 were seen as titles only.
- Almost all LLM results are single-source, small N (100 questions x 5 seeds; 42 tasks; 50 problems), small open models, not pre-registered.
- Seen only in snippets or abstracts: a04, a05, a21, b10, b22, b23, c22, c25, c26; Smit 2024, Sycophancy, Diversity collapse, Personality composition have no numbers.
- b12 weakest-link paper title is a placeholder.
- Equal-token control is missing in most debate papers except Zhang 2025 and Choi 2025.

## GAPS
1. Does Devine and Philips (2001) full text split effects by task type (min vs max by interdependence), and what are k and N?
2. In LLM teams, does the weakest member's accuracy predict team accuracy under debate, and the strongest under judge selection, when the same questions and tokens are used?
3. At equal tokens, does strong-alone with k-sample vote beat strong+weak debate across GSM8K, MMLU and code?
4. Which aggregation (vote, judge, consensus, synthesis) wins by task type (reasoning, knowledge, code, open-ended) with verifiers of varying quality?
5. How good must the selector or judge be before a weak, diverse member helps (the crossover s* about 0.567, one pilot)? Replicate.
6. Do frontier models (2026) still show correct-to-wrong flips and sycophancy in debate, or is this a small-model artifact?
7. Does self-MoA (same model, varied prompts) match mixed-model diversity at equal tokens on tasks where members have complementary skills?
8. Can an uncertainty-scaled guidance rule (2602.13639) be applied to a single agent consulting its own weaker passes?
9. What do O'Brien and Owens 1969 and Tziner and Eden 1985 actually report (numbers)?
10. Does the information-pooling failure (HiddenBench) appear when sub-agents are copies of one model with separate context windows?

## Gap search results (agent A17.09 gap searcher, 2026-12-07)
Evidence in evidence_d.jsonl (d01-d20). Claims K02, K03, K05, K06, K08, K09, K11, K12 updated; K18-K24 added. Web search budget used: 6. arXiv and OpenAlex APIs were rate-limited (HTTP 429), so papers were found by search and read from arxiv.org PDFs.

1. Devine and Philips full text: STAYED OPEN. Paywalled (OpenAlex closed, ResearchGate 403, PMC page blocked). A readable review (d17) lists the four operationalizations but no task-type moderator, k or N. The mixed-up claim "min for communication, max for selection" still has no primary human source.
2. Weakest member vs strongest member in LLM teams on matched questions: PARTLY CLOSED. Ferreira 2026 (d02): team accuracy rises with member capability (all-strong 93.7, all-weak 75.6); debate loses 1.04 pp to a roster vote; weak-duplicated pairs lose. SLMJury (d15): debate never beats its strongest member. No single paper runs min-under-debate vs max-under-selection on the same questions.
3. Strong alone with k-sample vote vs strong+weak debate at equal tokens: PARTLY CLOSED. Equal-token controls exist (d01, d05, d04) and show vote at least as good as debate; no study pairs one strong model alone against strong+weak debate on GSM8K, MMLU and code together.
4. Aggregation by task type: PARTLY CLOSED. Benchmark ledger (d07) shows large shortfalls on GSM8K and CSQA and small on AGIEval; trace-level synthesis beat vote on reasoning and code at equal calls (d13), which contradicts "vote for reasoning". Verifier quality was not varied.
5. Crossover s* for a weak diverse member: STAYED OPEN. Only the same group's pilot (N=136) and rerun (N=210) exist (d16); judge accuracy varies up to 38 points by domain (d15).
6. Frontier models and flips: PARTLY CLOSED, leaning no. GPT-4o shows flips in both directions and no net debate gain (d09); other 2026 studies are 7-9B models (d10, d11, d12). Authors say GPT-5-class is untested. No evidence that the problem disappears at the frontier, and none that it persists.
7. Self-MoA vs mixed-model at equal tokens with complementary skills: PARTLY CLOSED. Single model plus trace synthesis beat heterogeneous MoA on five benchmarks at equal calls (d13); roster vote beats debate (d02). No task was designed with complementary skills.
8. Uncertainty-scaled guidance for one agent: STAYED OPEN (d20, no paper found).
9. O'Brien and Owens 1969, Tziner and Eden 1985: PARTLY CLOSED from secondary summaries only (d18, d19; opened false): near-zero correlation in collaborative structures, r=.52 summed ability on coordination tasks; 208 tank crews with non-additive ability effect. Primary text not read; numbers unverified.
10. Information pooling with copies of one model: CLOSED, yes (d06): five copies, split evidence, 0.182 vs 0.925 on full evidence.

New cautions: Ferreira Table 12 and PACE/Zhang table labels were scrambled by text extraction; only figures stated in prose were used. Wunderlich (d08) is a positive counter-result (+1.3 debate, +2.7 MoA vs self-consistency at equal compute on Pareto fronts) that PACE re-reads as +0.020.
