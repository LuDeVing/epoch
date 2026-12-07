# A18.07 Insight in animals: cross-check and critique

Checker run 2026-12-07. Read evidence_a (32 lines), evidence_b (26), evidence_c (30). No evidence_d.jsonl existed, so nothing to continue. claims.jsonl has 22 claims (A18.07-K01 to K22); the gap searcher should continue from K23.

## Numbers re-opened this session (full text, pdftotext or PMC HTML)

Confirmed unless noted.
1. Hanus et al. 2011 (a32): none of 19 chimpanzees and 5 gorillas retrieved the peanut in the first experiment; 5 of 24 chimpanzees solved later; water added 73.5% of trials; peanut obtained 65.5%; Fisher p=1.0 (wet vs dry). CORRECTION: the 232 s is a median ("mdn"), not an average. Also the "four of five solved in trial 1" belongs to the 24-chimp experiment, not the 19-chimp one.
2. Taylor et al. 2010 string pulling (b01-b03): pull-step ratio 96.5% falling to 55.7%; Mann-Whitney p=0.0286 experienced vs naive; mirror vs experienced U=10 p=0.6857; 188 pulls with no step; 90.8% of 240 trials. Confirmed.
3. Jelbert et al. 2014 (a28): 76.3%, 88.0%, 86.8%, 89.0%, U-tube 48.9% (p=0.79), narrow tube p=0.27, t(5)=6.21 (so 6 birds). Confirmed.
4. Taylor et al. 2011 (a27): 88% vs 46%, chi-square 6.13, p=0.019 first-trial binomial. Confirmed.
5. Hennefield et al. 2018 (b04, b05): water vs sand intercept OR 0.53 [0.27, 1.07] p=.08 (22 birds); slope OR 1.04; sink vs float 1.23 / 1.05 (18 birds); hollow vs solid OR 57.02 [10.18, 319.33], slope 1.01 p=.67 (11 birds). Confirmed. Subject counts were missing in the evidence file and are added here.
6. d'Aliberti and Ribeiro 2026 (c12, c13): 7.6% of samples, 6.31% pooled, 2.57% vs 16.44%, Math 0.3221 to 0.4062 (+8.41 pp), 50,574 vs 23,500 flips, Xwords +0.45, Rush Hour +0.01. Confirmed. CORRECTION: N=723,200 in c12 belongs to the entropy-shift regression, not the 2.57% vs 16.44% comparison. The N for that comparison was not found.
7. Naeini et al. 2023 (c20, c21): humans 285/494 walls, 1405/1976 groups; GPT-4 0-shot 6 walls, 239 groups; OCW-WordNet GPT-4 471 walls, 98.2 AMI. Confirmed. The 471 comes from the red-herring-free dataset, not a comparable one.
8. Mizumoto et al. 2025 (c10, c11): 7.6%, 17.6%, 52.9%, OR 2.29, 9.42% / 19.25% pooled, verification failures 5.23% to 39.34%. Confirmed.
9. CheeseBench 2026 (c01, c02): 86.7, 82.2, 81.1, 75.6, 68.0, random 38.0, rodent 78.9, default 46.7 vs CoT 31.9, minimal 35.6, few-shot 29.6. Confirmed. The paper itself notes the ablation baseline does not exactly match the 68.0% multi-model number.
10. Yiu et al. 2023 (c19): children 88.4 and 85.2, adults 84.9 and 95.7. Confirmed. The coffee lid choice is stated for LLMs generally (gpt-3.5-turbo, text-davinci-003, Claude, FLAN-T5); the version of Claude is old and not a current model.

Not re-opened: the Kohler and Thorndike book numbers (a01-a13, opened by agent A from digitised text), Shupe 2024, the 2023 preprint, Colin and Belpaeme (a23 and b11 are the same paper, counted once), Gruber 2019, AhaPro, MacGyver, Voudouris. These rest on the first agent's reading.

## Contradictions and tensions between sources

- Insight reading vs associative reading: Kohler (smooth, surveyed solution) vs Thorndike (gradual curves) vs Epstein 1984 / Cook and Fowler 2014 (pigeons recombine trained skills) vs Shupe 2024 (concept cannot be pinned). All can be true: the same smooth behaviour can come from prior repertoire. Kohler's criterion cannot separate them.
- Aesop crows: Jelbert 2014 and Logan 2014 report passes on four tasks; Hennefield 2018 and Neilands 2016 explain them with object bias and rewarded-drop learning. Hennefield found within-task learning only from successful insertions, which fits trial and error better than reasoning. Authors of the crow studies compare crows to 5-7 year olds; the meta-analysis says initial odds are not above chance in two tasks, so the sudden-understanding story is weak.
- Gruber 2019 (foresight, hardest evidence) has no failed replication in the files; one lab, 14 crows.
- Hanus 2011 shows the orangutan result (Mendes 2007) did not replicate in chimpanzees and gorillas at first, but 5 of 24 chimpanzees did solve later, so the result is species and training dependent.
- LLM side: d'Aliberti says spontaneous mid-trace "Aha" shifts hurt (2.57% vs 16.44%); the same paper says forced reconsideration helps on math. These do not conflict, but they are correlational in the first case and interventional in the second. AhaPro says generation is fine and adoption fails; Mizumoto says the same with different tasks.

## Weak spots

- Kohler data are single-observer, tiny N, no statistics. The "a hundred cases" and "one clear stupidity" are Kohler's own tallies.
- Epstein 1984 original counts are not verified (a22 abstract only). The pigeon claim (K04) leans on four secondary sources that all cite the same study.
- c01 CheeseBench uses ASCII gridworlds; it tests rodent paradigms, not insight. It is evidence about scaffold sensitivity only.
- Speed 2023 (c08, c09) has 5 insight problems and 4 observations in the correlation; r=-0.63 is not a reliable estimate.
- Naeini and Haq are fixation tests; Haq has 6 problems per condition, so the effect of prompt order is weak.
- The LLM results mostly use models from 2023 to 2026 without matched token budgets. No study compares an animal-style insight task at equal tokens across scaffold arms. Nothing yet tests Kohler-style visible-whole-field tasks on LLMs.
- No link yet between animal insight and any of our schema operators beyond analogy. Subfield is background only.

## Seen only in snippets or abstracts

- a22 Epstein 1984 (abstract), a26 Rodrigues 2026 (abstract via OpenAlex), c28 Voudouris 2025 competition ranks (snippet), c29 principles position paper (blocked page), c30 Hennefield 2016 (snippet). Claims that use these (K05, K22) are marked single-source.

## GAPS

1. What are the exact counts and times in Epstein et al. 1984 and in the Cook and Fowler 2014 replication (how many pigeons, how many with all trained skills, minutes to solve)? Everything about "insight from recombined repertoire" rests on this.
2. Does any study measure LLMs on a Kohler-style task where the whole layout is shown and a detour or tool is needed (Animal-AI with current frontier models, 2025-2026), at equal token budgets with and without a scaffold?
3. Does the Animal-AI testbed paper (Voudouris 2025) report per-task results for string-pulling, hook and detour categories for LLMs, and which models and what scores?
4. Is there a replication of Gruber et al. 2019 metatool foresight, or a competing associative account, from another lab?
5. Is there a pre-jump signal in LLM traces (entropy, logit margin, self-confidence) that precedes a correct restructure, like the critic rise in the simulated pigeon? d'Aliberti links entropy to benefit from forced reconsideration; is there a direct test of a trigger rule?
6. What do the Birch 1945 and Jackson 1942 data actually say (number of chimpanzees, effect of prior stick play)? Opened only through reviews so far.
7. Which of the "found but not adopted" results (Mizumoto 5.23-39.34%, AhaPro) are reduced by a candidate-ledger or restart-with-cleared-context scaffold, and by how much at equal tokens?
8. Do reasoning models avoid the "coffee lid" association error in Yiu-style tool innovation tasks when tested in 2025-2026, and how does that compare to children's 85.2%?
9. Are there failed replications or critiques of the Hennefield meta-analysis (Ghirlanda and Lind 2017 re-analysis details; later corvid or primate Aesop studies 2019-2025)?
10. Does any LLM study use Thorndike-style puzzle-box tasks (hidden mechanism, trial-and-error learning curve) to compare learning-curve shape with Kohler-style visible tasks?

## Gap search results

Gap searcher run 2026-12-07. New file evidence_d.jsonl has 19 lines (d01 to d19). claims.jsonl now has 26 claims (K23 to K26 added; K04, K05, K07, K09, K14, K17, K18, K21 extended). Search budgets (WebSearch, Semantic Scholar, arXiv API, OpenAlex) ran out or rate-limited early, so some gaps are closed from secondary text only.

1. CLOSED for counts, partly open for originals. Epstein 1984: 3 pigeons, solution in under 2 minutes (as described by Cook and Fowler, d03). Cook and Fowler 2014 (opened in full on PMC, d01, d02): 2 pigeons in Exp 1; 1A solved the first test at 166 s; 2B failed the first test (20 min cut-off), was retrained, then solved at 128 s; red box 470 s and 586 s. Exp 2 (two boxes): no means-end processing, the dummy box was pushed as often as the real one. Rodrigues 2026 (d04-d06): 3 of 8 pigeons reached tests after about 92 sessions; Luciano 1991 (2 pigeons) failed to show the effect. Epstein's own control groups remain unopened.
2. OPEN. No study found that tests current (2025-2026) frontier or reasoning LLMs on Kohler-style whole-layout detour or tool tasks at equal token budgets with and without a scaffold. Only Voudouris 2024 (2024 models, d08).
3. CLOSED as a negative. Voudouris 2025 (d09) reports no LLM results. Voudouris 2024 (d08) reports only per-level proportions (12 trials per level), not string, hook or detour categories; no model exceeded the top-10 competition agents.
4. OPEN. No independent replication or competing associative account of Gruber 2019 found. Same-network follow-up Boeckle 2020 (d15, 4 crows tested, 3 above chance) and a 2021 critique (d16). Citation scan of 67 records (d19) found none.
5. PARTLY CLOSED. d'Aliberti (d10, d11): entropy does not predict helpful spontaneous shifts, but an entropy gate on a forced second pass gives +8.09 pp overall (+15.38 pp in Math) for the top-20% entropy bucket versus +3.07 pp for the rest. No direct pre-jump logit-margin or confidence signal test found. Costs are not token-matched.
6. PARTLY CLOSED. Birch 1945 via reviews (d07): about three days of stick play, then all solved within about 20 s; two solved before. Group size 6 only from a search snippet. Jackson 1942 not found anywhere.
7. OPEN with new context. Mizumoto (d14) tests no scaffold. Wu 2025 (d12): majority vote beats self-verification in VLMs; Zhao 2026 (d13): many verification steps are decorative. No ledger or clear-context-restart result at equal tokens.
8. OPEN. No 2025-2026 reasoning-model rerun of Yiu-style tool innovation found; the arXiv searches I could run returned nothing. Children's 85.2% remains the only comparison.
9. PARTLY CLOSED. Azure-winged magpies 2021 (d17) and Ghirlanda and Lind 2017 (d18, abstract not opened) agree with Hennefield; a 2026 hornbill Aesop paper and the 2020 elephant floating-object paper were found by title but not read. No failed replication of the meta-analysis itself was found.
10. OPEN. No LLM study using Thorndike-style hidden-mechanism puzzle boxes with learning-curve shape was found.

Corrections to the earlier record found while searching: the N=723,200 in d'Aliberti belongs to the entropy-shift regression and also to Qwen2.5-1.5B all-domain Pass-2 comparison (3.95% vs 20.42%, -16.47 pp). Epstein-style pigeon work has N of 2 to 3 per study.
