# Critique: E09.10 Verbalisation (rubber duck), cross-check

Checked 2026-12-07. Evidence files a (28 lines), b (27), c (26). No evidence_d.jsonl existed; no earlier claims.jsonl or critique.md was found on disk, so both were written fresh (22 claims, K01 to K22).

## Corrections made (sources re-opened, text extracted with pdftotext)

Confirmed unchanged: Self-Debug Tables 2 and 3 (Codex Spider 81.3 / 81.3 / 84.1; MBPP Codex no-test 61.4 / 57.6 / 64.4 / 66.2; TransCoder GPT-4 UT 88.8, UT+Expl 90.4; Codex TransCoder UT+Trace 87.9 below UT 91.6); LDB table (GPT-3.5 HumanEval 73.8, SD+Expl 81.1, SD+Trace 80.5, LDB 82.9; StarCoder 39.0, 38.4, 39.0, 39.6); Olausson human vs GPT-4 feedback (33.30 vs 52.60 overall; 3.67 vs 14.67 competition); Alogna RRR (-4.01 [-7.15, -0.87]; -16.31 [-20.47, -12.14]); Fleck and Weisberg (8/34 vs 5/18, chi2 = 0.113, p = .736); Holdstock (0.604 vs 0.44; 0.368 vs 0.20); Chen 2025 faithfulness (25%, 39%, plateau 28% and 20%); Liu et al. artificial grammar and face tables; Sprague (symbolic 14.2, math 12.3, logic 6.9; 56.9 vs 45.5; other 56.8 vs 56.1).

Errors found:
1. c02 gives MBPP Codex UT+Expl as 70.8. Wrong. Table 2c: UT 69.4, UT+Expl 69.8, UT+Trace 70.8. a02 and b14 are right.
2. a08 lists the Sprague gains as "(math, symbolic, logical)" with 14.2, 12.3, 6.9. Wrong order. Symbolic 14.2, math 12.3, logic 6.9 (b22 and the paper are right).
3. a05 and c09 present o1-preview 57.7% vs GPT-4o 94.0% as a -36.3 point CoT drop. It compares two different models on a subset (o1-preview with its built-in reasoning vs GPT-4o zero-shot), not one model with and without CoT. The same-model drop is GPT-4o 87.5 to 64.4 (-23.1 full set). Do not quote -36.3 as a CoT effect.
4. a23 gives engagement utterance count as F(2,83)=0.33, p=.71. The paper has number of utterances F(2,83)=0.21, p=.81 (and LogicQ correct answers F(2,84)=0.21, p=.81, which a23 gives correctly). Minor.
5. a14 text for the RRR2 interval was cut off; the full interval is [-20.47, -12.14].
6. Liu et al. face task: a06 and b20 say "all six models drop" which holds, but two of the six (InternVL2 26B and 76B) start near floor (9.2% and 15.8%), so their drops (-3.2, -2.0) are weak evidence. The strong drops are GPT-4o, Claude 3 Opus, Gemini 1.5 Pro; Claude 3.5 Sonnet moves only 97.8 to 94.8.

## Duplicates that look like independent sources

Same paper entered more than once: Chen 2023 Self-Debug (a01 to a04, b12 to b15, c01, c02, c25); Fox et al. (a18, b01, b02); Schooler 2011 (a19, b03, b04); Alogna (a14, a15, b08); Liu et al. (a05 to a07, b19 to b21, c09); Sprague (a08, b22, c10); Turpin (a10, b23, c11); Lanham (a11, b24, c12); Chen 2025 (b25, c13); Olausson (b17, c05, c26); Huang (b18, c03); Zhong (b16, c07). Independent source counts in claims.jsonl count papers, not lines.

## Contradictions between sources

- Self-Debug says 8 samples plus one debug turn beats 32 plain samples; Olausson finds repair about equal to resampling at equal budget (K06, contested). Difference: Self-Debug used Spider with execution-style feedback; Olausson used APPS with a hard cost accounting.
- Execution is the main driver in Self-Debug and LDB, but Lin et al. 2026 (c19) report forbidding test runs in SWE-bench agents changes resolve rate by only 1.25 points (K21, contested). Agent traces may be dominated by reading and reasoning.
- Insight and verbalisation: Schooler 1993 and the 2025 Italian study (57% vs 13%) show harm; Fleck and Weisberg 2004 and Gilhooly 2010 show none specific to insight (K10, contested). Schooler himself reports a decline effect.
- Fox et al. find that explaining and describing instructions raise performance, while Williams, Lombrozo and Rehder and Schooler show explaining can hurt exceptions, faces and spatial tasks. Reconcile by task type: the Fox gain is on tasks where general rules help.
- Verbal overshadowing size: 25% original, 12% meta-analysis, 4% to 16% RRR, about 16 to 17 points in Holdstock (0.604 to 0.44). Timing of the description explains most of the spread.

## Weak spots

- No study tests the actual rubber-duck claim (explaining to an inanimate object improves finding bugs) with a control arm. The only controlled duck study (Parreira 2023) compares listener types, not duck vs no duck, and found a null. Everything else is folklore, interviews (b11) or tool papers without control.
- The LLM duck is the model explaining its own code to itself. Gains are small without execution and model-dependent; the strongest effects appear for Codex, a weak 2023 model. No test on 2025 to 2026 frontier models with explanation vs no explanation at equal tokens.
- Token cost is not equated in most of these studies. Explanation adds tokens; none of the code papers report an equal-token comparison against more samples, except partly Olausson.
- Liu et al. use mostly 2024 models; one paper supplies the whole human-to-LLM mapping (K14 single-source).

## Seen only in snippets or not opened

a18 (Fox, opened false; the numbers are confirmed via b01, which was opened), a20 (Schooler 1993, abstract only, no solution rates), a25 (Hunt and Thomas, no data), a28 (Gilhooly abstract; numbers in b05), c18 (CS50 Duck, snippet only, the 16 of 20 and 211,000 figures are unverified), c24 (EHRAgent, snippet only). a17 (Meissner and Brigham) has Zr and N from a search summary, not the paper. c19 (Lin 2026) and c20 to c22 were not re-opened in this check; treat their figures as read once.

## GAPS (most decision-relevant first)

1. Does explaining one's own code before fixing it beat fix-only at equal tokens on 2025 to 2026 frontier models, on bugs with no tests? (All current numbers are 2023 models.)
2. Does a duck-style explanation step beat spending the same tokens on one more independent sample plus code selection (G4, G5, G7)?
3. Does an explanation addressed to a context-free reader (the "no shared context" claim from the interviews) beat self-addressed explanation or a model critic? No controlled test found in humans or models.
4. Does a runtime value trace replace explanation fully, or do the two add? LDB suggests trace wins; no test combines them at equal tokens on current models.
5. Does explanation help or hurt on rule-plus-exceptions code bugs (the Williams and Lombrozo exception effect applied to off-by-one and corner-case bugs)?
6. Is the planted-hint faithfulness test (Chen 2025) applicable to code: how often does a model's explanation of a bug name the actual cause code located by tests?
7. When explanation is useful, is it the difficulty band (hardest Spider problems) that matters, so S0 could gate it by pass rate?
8. Do human-programmer studies (think-aloud debugging, pair programming, Ko and Myers) give measured gains for talking with a passive listener vs silent debugging? Not found in this batch.
9. Does the insight-problem harm replicate in LLMs (narrated vs terse reasoning on ARC-style tasks at equal tokens)?
10. Do Lin et al. 2026 (no-run agents) and Self-Debug disagree because of benchmark (SWE-bench vs single-function) or because of model strength?

## Gap search results (2026-12-07, evidence_d.jsonl d01 to d18)

Search tools were limited (WebSearch budget spent, arXiv export API and OpenAlex rate-limited), so papers were found through arXiv web search pages and opened as PDFs.

Closed or mostly closed:
- Gap 2 (duck versus one more sample): answered, and the answer depends on executor strength. For 1.5B and 3B models blind resampling beat self-repair and verbal reflection, which cost 2.5 to 5.5 times the tokens (d10, d11). For 8B to 70B instruct models self-repair matched or beat resampling at 11 to 54% fewer tokens (d13). New claim K23 to K25 and K06 updated.
- Gap 4 (trace versus explanation): partly closed. GPT-4 medium problems: trace 41.0 vs duck 23.1 (d01); small models: trace tied a placebo (d11); structured monologue matched traces after fine-tuning (d05). K25 contested.
- Gap 5 (rule plus exceptions bugs): no direct test. Indirect: generic explanation lowered repair by about 15 points while a bug-aware explanation raised it 5 points (d14, K23). Stays open for exception-type bugs.
- Gap 6 (explanation names the real cause): partly closed. NExT raters found about half of base-model bug explanations incorrect (53 of 104) (d07, K26). Not measured against test-located cause lines, and not on current models.
- Gap 7 (difficulty gating): answered negatively. No benefit on hard problems; benefit sits in medium problems (d01); SQLFixAgent challenging band rose without the duck (d03). K22 downgraded to contested.
- Gap 10 (Lin 2026 versus Self-Debug): partly closed. Source of feedback is the main variable (d09); model strength modulates (d10, d13). Benchmark type itself not tested.

Still open:
- Gap 1 (2025-26 frontier models, fix-only versus explain-then-fix at equal tokens, no tests): only indirect (d12 with tests, d14 with eight 2024-25 production models). No equal-token, no-test, frontier-reasoning-model study found.
- Gap 3 (explanation to a context-free reader): nothing found.
- Gap 8 (human passive-listener studies, Ko and Myers, pair programming meta-analysis): Hannay 2009 abstract and numbers could not be opened (publisher blocked); no controlled duck-versus-silent study found. d16 is only adjacent.
- Gap 9 (insight harm in LLMs at equal tokens): nothing new found.

Caveats on the new sources: d10, d11, d12 are 2026 preprints from single labs or independent authors, small or quantised models, not peer-reviewed. d18 table values were unreadable, direction only. Authorship of d03 and d18 not verified from the PDFs.
