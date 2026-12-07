# C07.06 Competence-based motivation: cross-check and critique

Note: the task said an earlier critique.md and claims.jsonl existed. Neither was in the folder, so both were written fresh this run. evidence_a/b/c.jsonl were kept untouched. No evidence_d.jsonl existed.

## 1. Corrections and confirmations (sources re-opened this run)

Confirmed against the paper text:
- OMNI (arXiv 2306.01711): uniform 0.103 on interesting tasks (CI .087-), LP 55 tasks, OMNI 82 tasks (CI 80-87), 14 interesting, 0.78 (CI .76-.80). Matches a21/a22/b16/c11. Note: the paper also has a second configuration (appendix) with different numbers (e.g. 0.097, 20 interesting tasks, CI 77-82); the main-text values are the ones in the evidence.
- DAPO (2503.14476) ablation table: 30, 36, 38, 41, 42, 50. Matches c17. Dynamic sampling adds +8 as stated.
- Voyager (2305.16291): 3.3x unique items, 15.3x / 8.5x / 6.4x tech-tree speed-ups, 2.3x distance, random curriculum -93%. Matches a26/c15. Correction to c15: the paper says a manual curriculum needs Minecraft expertise and ignores agent state; the evidence line's claim that the hand-made curriculum "did worse" was not seen in the text I read. Treat it as unverified. Voyager's tech-tree numbers come from 3 runs each.
- AZR (2505.03335): +5.7 / +10.2 / +13.2 for 3B / 7B / 14B coders; math +10.9 and +15.2 versus +0.65 for expert code RLVR. Matches c18.
- Bae et al. (2504.03380): abstract says "up to +12% gains in less than half the training steps"; intro says +10% on AIME, +4.2% average for 3B, +12% on AMC. Correction to b17: the "+12" is on AMC (not AIME), and AIME gain is +10. Plain GRPO 26.3 average confirmed in the table.
- Harris et al. flow-performance meta-analysis: r=0.31, 95% CI [0.24, 0.38], 22 studies from 20 articles (confirmed from the abstract via OpenAlex). b06 is now confirmed; its "secondary summary" caveat can be dropped. The abstract is cut off before the direction-of-cause text, so b06's causal wording remains from earlier reading.
- CHI PLAY 2023 (b08): preregistered, n=309, Go-like game against an AI that plays to win, draw or lose, five matches; draw was perceived as most balanced; no behaviour effect; no uniform inverted-U. Confirmed from the abstract.

Not confirmed:
- Fong, Zaleski, Leach (2015) numbers (z=0.52, N=9,620, 34 samples) remain from a secondary blog. An OpenAlex search returned a different paper ("Antecedents and outcomes of work-related flow"), so the exact record was not found. Do not cite r=.48 as verified.
- Deci, Koestner, Ryan (1999) d values (-0.34, -0.40, -0.36, -0.28, +0.33): the PDF download failed this run. They were opened in the earlier run (b01-b03, opened:true), so they stand, but they were not re-checked.
- Stajkovic and Luthans r=.38 and the r=.52/.20 task-complexity split (b12) are still unverified.
- MAGELLAN, RND, ICM, GLAM numbers not re-opened. A background download of the MAGELLAN PDF was still running.

## 2. Contradictions between sources
- Flow causes performance (popular claim) versus flow follows performance (Engeser 2008, via a08; Sitzmann and Yeo, b13). The pooled r=.31 cannot separate these.
- Deci 1999 (d=-0.34 tangible) versus Cameron 2001 (harm only in narrow cases). Both agree on praise and unexpected rewards. Pooling rules for task interest are the actual dispute.
- Flow theory predicts an inverted-U of balance and experience; b08 found none, b09 (n=89, reasoning task) found support. Different tasks, different power.
- ML side: Steels' balance rule is a two-sided band; Oudeyer and Kaplan (a12) call this fragile and prefer progress; Colas survey (a17) uses a band near 50 percent feasibility. In LLM RL the p~0.5 band works (b17, b19, c16) and thresholds are tuned per setting.

## 3. Weak spots
- Steels (2004) has zero data. Steels and Wellens 2007 (c02) and Cornudella 2015 (c03) give no extracted numbers; the founding idea is supported only by small language-game simulations.
- Most LLM evidence is training-side (weight updates). Only Voyager is a training-free scaffold, with 3 runs per arm.
- The "difficulty about 50 percent" result in LLM RL comes from math RLVR on small Qwen models. Not shown for prompted agents at inference time.
- MAGELLAN's goal space is a synthetic text game; the math test (b15/a25) uses a simulated learner.
- Nahum et al. (b20/b21) measure self-reports and a performance proxy; reported motivation moving with a prefix is not evidence that a flow-like state exists.
- AdaRFT's 2x ignores scoring cost (b18); LILO and Bae use different models and sets, so gains are not comparable.

## 4. Seen only in snippets or secondary summaries
b05 (Lepper et al.), b06 earlier values, b07 numbers, b08 earlier (now abstract-confirmed), b09 (n=89), b12, b13 (38 studies, rho values), b25, c01, c02, c22. Ten of the 81 evidence lines have opened:false.

## GAPS

1. Does a prompted (weight-free) challenge-skill controller, which lowers or raises subtask difficulty from a running success estimate, beat a fixed decomposition at equal tokens on hard reasoning items? No opened study tests this.
2. How cheap can the competence signal be? Does agreement among 2-3 samples predict intermediate difficulty well enough to replace full rollouts (the 1.28M-rollout cost in AdaRFT versus the value-model approach in Gao et al.)?
3. Does an LLM's self-estimated confidence per problem type track real competence well enough to drive learning-progress selection (the MAGELLAN idea) with no training?
4. Is there a boredom failure for LLM agents, i.e. does a scaffold waste tokens verifying trivial sub-steps, and does an "interestingness" or "worth it" filter (OMNI) cut that waste at equal accuracy?
5. Band versus slope: for subtask selection, does a fixed success band (about 0.5) or a learning-progress slope work better when the agent has only a handful of attempts per problem type?
6. What are the exact Fong et al. (2015) and Stajkovic and Luthans (1998) numbers, and is the balance-flow effect smaller for in-the-moment measures, as a secondary source claims?
7. Do motivational prefixes (futility, meaninglessness, purpose) change accuracy on benchmark items at equal tokens, or only self-reports (Nahum et al. found larger demotivation than enhancement effects)?
8. Voyager's curriculum ablation: does the effect survive other task families and more than 3 runs, and does the manual-versus-automatic curriculum comparison hold?
9. Safety side: AZR reported unsafe chains of thought in a self-proposed task loop. Does a learnability-rewarded self-task generator in a scaffold drift into harmful or degenerate tasks?
10. Did Steels' later work (autotelic principle in grounded language and robotics, after 2007) report any quantitative speed-up that could serve as a baseline?

## Gap search results (evidence_d.jsonl, d01-d20)

Search limits: the shared WebSearch budget ran out after 3 calls; arXiv, OpenAlex and Semantic Scholar APIs were rate-limited, so papers were opened as PDFs from arxiv.org and by WebFetch. Publisher pages for Fong and Stajkovic were blocked (403).

1. Prompted challenge-skill controller vs fixed decomposition at equal tokens: STAYS OPEN. Nearest evidence: DiffAdapt (d01) and Sonata (d03) route effort per question with a trained probe and save up to 22.4% and 17-52% tokens at similar accuracy; DiffAdapt's oracle gives +7.2% accuracy. None works per subtask or by prompt only (d20).
2. Cheap competence signal: CLOSED (positive). Adaptive-Consistency (d04) uses sample agreement to cut samples up to 7.9x at under 0.1% accuracy loss, training-free. Sonata (d03, secondary page) labels difficulty by 32-sample agreement and needs only 100 problems to calibrate.
3. Self-estimated confidence driving learning progress: PARTLY CLOSED. Verbalised confidence is better calibrated than token probability on factual QA (d05), but P(IK) calibration fails on new tasks (d06) and MAGELLAN's transfer estimate uses a learned head (d16). A prompt-only learning-progress loop is untested.
4. Boredom failure and interestingness filter: PARTLY CLOSED. The waste exists (d02: wrong answers over 6,000 tokens vs under 3,000 for right; d01: high entropy and 198 to 4,675 token spread). No study tests an OMNI-style filter in a scaffold at equal accuracy.
5. Band vs slope with few attempts: STAYS OPEN. No opened source compares them (d20).
6. Fong and Stajkovic numbers: STAYS OPEN. Snippets say 28 studies, N=9,620 (conflicts with the earlier 34 samples); exact r not obtained; "weaker for in-the-moment measures" appears only in snippets (d17-d19). Do not cite r values.
7. Motivational prefixes: CLOSED (negative-leaning). Nahum et al. (d07): demotivating prompts hurt, motivating prompts mixed and model-dependent; performance is an LLM-judge score, not accuracy. Zhou and Ackerman (d08) and the Trust Over Fear study (d09) show shifts in quality and depth, with more tokens and no equal-token accuracy test. Fear framing gave no gain.
8. Voyager ablation: PARTLY CLOSED. Correction to the earlier note: the paper does say the manual curriculum falls short of the automatic one (d10), but gives no number; still 3 runs per arm, one environment, no replication found.
9. Safety drift of self-proposed tasks: STAYS OPEN. AZR gives one unsafe-sounding trace, no rate (d12); OMNI only discusses risk (d13); Voyager shows impossible-task proposals (d11).
10. Steels' later quantitative results: CLOSED (none found). Cornudella and Poibeau 2015 (d14) has no control arm and no speed-up figure; Steels 2004 reports none (d15).

Claims file: K10, K12, K15, K16, K17 updated (K16 now contested); K19-K25 added.
