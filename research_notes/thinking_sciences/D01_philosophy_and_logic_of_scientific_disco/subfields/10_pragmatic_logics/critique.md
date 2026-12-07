# Critique: D01.10 Pragmatic logics (early)

Cross-checker pass, 2026-12-07. Files cross-checked: evidence_a/b/c.jsonl (82 lines). Output: claims.jsonl (22 claims, D01.10-K01 to K22). No evidence_d.jsonl existed; the earlier critique.md and claims.jsonl named in the task were not on disk, so both were written fresh.

## Numbers re-opened (PDF text read this session)
1. Corr2Cause (arXiv 2306.05836): best F1 33.38 (BART MNLI), random uniform 20.38, positive rate 18.85%. CONFIRMED (c01).
2. text-davinci-003 F1 29.08 in Table 4. CONFIRMED (c01). CORRECTION: a later paper (arXiv 2505.18034) attributes 29.08 to GPT-4; in the original Table 4 it belongs to text-davinci-003. GPT-4 has its own row in the per-relation table with other values. Do not cite 29.08 as GPT-4.
3. ART (arXiv 1908.05739): human 91.4%. CONFIRMED (a16). The BERT 68.8 figure was not re-checked.
4. CLadder (arXiv 2312.04350): CausalCoT 70.40, "8.37 points" over vanilla GPT-4 (so GPT-4 = 62.03), random 49.27. CONFIRMED. The extracted table is column-garbled; c03's LLaMa/Alpaca values are rough.
5. Kiciman et al. (arXiv 2305.00050): pairwise 97% (13-point gain over 83% Mosaic), counterfactual 92% (+20). CONFIRMED (c05). Caveat: the 97% is a weighted accuracy with a tuned prompt; unweighted is lower (92.1% appears in the text).
6. Hypothesis Search (arXiv 2309.05660): ARC 30% vs 17% direct, 33% with human selection. CONFIRMED (c11). The text also gives an intermediate 23%.
7. HypoGeniC (arXiv 2404.04326): +31.7, +13.9, +3.3, +24.9 over few-shot. CONFIRMED (c09).
8. IBE-Eval (arXiv 2402.10767): Spearman 0.31 (GPT-3.5 judge, not significant) vs 0.64 (p<0.01); up to 77% accuracy, "27% above random". CONFIRMED (a17, b13). Note: 0.64 is correlation of IBE-Eval with human preference, from a small human sample.
9. Newton Opticks passages (a01-a03): read from Gutenberg by the evidence agents; not re-opened.
10. 2026 papers (Jhaveri et al. Failing to Falsify; AbductionBench; GEAR; CEDAR-GRPO; Salimi survey): arXiv API returned nothing for these titles from this session, so NOT re-verified. Treat their numbers (6%-78% success, 84.5 vs 38.2, 78.5% anchoring, 80%/42.5% medians) as single-source until reopened. Several use model names (GPT-5.6, Gemini-3.8, Qwen-3.5) and an arXiv id (2608.14791) that I cannot check.

## Contradictions and tensions
- Kiciman (97% cause direction, 92% counterfactual) vs Corr2Cause/CLadder (near chance on formal structure). Likely explanation: semantic variable names allow recall of causal facts; Causal Parrots (c06) found no significant gap between symbolic and natural names on one test, which partly cuts against this. Open.
- Confirmation bias: b01-b03 call LLM testing "failure to falsify", while b08/b09 (Klayman and Ha) say positive testing is often rational. The LLM result that I:C correlates with success favours falsification for the 2-4-6 setting only (rules that are narrower than the first guess).
- Pooled medians (abduction 42.5 vs deduction 80.0) mix models, prompts, datasets; the survey shares authors with AbductionBench so they are not independent.
- Selection vs generation gap (84.5 vs 38.2) is partly a task-format effect (chance rate differs), not purely a skill gap.

## Weak spots
- Founding human studies (Wason 1960, Tweney 1980, Gale and Ball 2003, Douven and Schupbach 2015) were seen only as snippets or restated by others (a15, b11, b12 opened:false).
- No study found that cites Whewell or Dewey and tests an LLM (c19). The historical authors are background only; the mapping to LLM work is our reading.
- Thinking-mode correlation figures (Spearman 0.75/0.54) read from figure text.
- Many c-file numbers (LAMBADA per-depth, RCAgent, DEER, Qi et al.) were not extracted.
- Dewey's five steps and Whewell's colligation have no experimental test of any kind; claim K01/K02 rest on texts, not data.

## GAPS
1. Does a forced falsification step (at least one test the hypothesis predicts to fail, Dual-Goal wording) raise a Claude-class agent's success at equal tokens on 2-4-6 style and real discovery tasks, or does thinking-mode search alone give the same gain? (Re-open Jhaveri et al. first.)
2. Do the 2026 AbductionBench numbers (selection 84.5 vs generation 38.2; 78.5% no-revision) hold when the PDF is reopened, and how do they change for frontier reasoning models?
3. Does listing at least 3 rival causes before testing (Dewey's suspend-judgment step) beat testing the first idea, measured on hypothesis anchoring at equal tokens?
4. Why do Kiciman-style semantic tasks succeed and Corr2Cause/CLadder fail: recitation or genuine inference? Test with scrambled variable names on current models.
5. How many refine-and-test rounds pay off (Hypothesis Search plateau at 2-3 rounds) when the verifier is the model itself rather than code execution?
6. Does the IBE signal (parsimony, hedged language over consistency) generalise beyond COPA and E-CARE to open-domain rival-explanation choice, with larger human samples?
7. Which original Wason 2-4-6 and Gale and Ball numbers (success about 20% vs over 60% with Dual Goal) can be confirmed from the primary papers?
8. Does consilience (Whewell: explains cases of a different kind than those it was built on) have any measurable LLM analogue, such as held-out-kind generalisation in GEAR, and does it select better hypotheses than fit alone?
9. Is there any LLM study that uses the "happy thought" or Dewey's five steps as a scaffold directly (search under reflective thinking, problem-solving stages), and what did it measure?

## Gap search results
Gap searcher pass, 2026-12-07. New evidence: evidence_d.jsonl (d01 to d22; PDFs opened for Jhaveri 2604.02485, AbductionBench 2611.10705, IBE-Eval, GEAR, Kiciman, CLadder, Roy and Parbhoo, Sun et al., Feng et al., Huang et al., Zhang, Ke et al., Kong et al.). WebSearch budget was exhausted (one blocked call); arXiv API, Semantic Scholar and OpenAlex were rate-limited, so arXiv search pages were used instead. Claims updated (K03, K05, K06, K07, K09, K10, K13, K15 to K17 edited; K23 to K28 added).

1. Forced falsification at equal tokens: STAYS OPEN. Jhaveri et al. re-opened (d01 to d04). Prompts lifted mean success 42% to 56% on 11 open and API models (no Claude), significant for thinking models only. But thinking models use about 950 to 2280 tokens per turn against 6 to 24 for non-thinking, interventions add more, and no equal-token arm exists. Thinking alone did not raise I:C, so the two are separate levers. Needs our own A/B.
2. AbductionBench numbers: CLOSED (numbers confirmed, scope narrowed). 84.5 vs 38.2 and 78.5% of 400 episodes and the 2.4x first-question ratio all appear in the PDF (d08 to d10). Scope: 84.5 and 38.2 are row averages over 8 LLMs including 2B models; the anchoring result is one dataset with reasoning disabled; only 7 episodes improved. Frontier reasoning models were not tested, so that half of the question stays open.
3. Three rivals before testing (Dewey): STAYS OPEN. Nearest is Ke et al. (d11): 0/80 to 71.3% top-1 with a devil's-advocate multi-agent setup, but cases were chosen to start wrong and there is no equal-token control. No anchoring-at-equal-tokens study found.
4. Recitation vs inference: MOSTLY CLOSED for formal tasks, OPEN for Kiciman's. CLadder vanilla GPT-4 is flat across commonsense, nonsense and anti-commonsense names (62.27, 63.09, 60.47; d15). 2026 models still get 30s F1 zero-shot on Corr2Cause (d16), and renaming variables does not remove the gain from explicit structure (d17). OLMo accuracy tracks corpus frequency, Pearson 0.80 (d18); GPT-4 recalls 61% of Tuebingen cells (d14). So: semantic pair tasks are partly recited, formal structure fails for a different reason (bookkeeping). No one has scrambled names on Kiciman's own task with current models.
5. Refine rounds with self-verifier: PARTLY CLOSED. Without an outside check, self-revision is unreliable (d12: GPT-4 GSM8K 95.5 to 89.0 over 5 calls; d13: harmful in 20/28 BoolQ, 10/28 GSM8K, 9/26 Corr2Cause settings). Plateau at 2 to 3 rounds is for code-checked loops. No Claude-class data.
6. IBE signal beyond COPA/E-CARE: STAYS OPEN. Human check is 100 pairs, two author raters (d19); no extension found.
7. Wason and Gale and Ball numbers: PARTLY CLOSED. Gale and Ball 2006 abstract confirms about 20% vs over 60% (d06). Wason 1960 figures (29 participants, 6 first-time correct, 21 eventual, I:C 1.79 vs 0.24) only via Jhaveri's restatement (d05, opened:false). Tweney 1980 and Gale and Ball 2009 not opened.
8. Consilience analogue: STAYS OPEN. GEAR generalizability uses held-out same-kind inputs and was not tested as a selector (d20). Another LLM paper called 'Consilience' is about confidence trajectories, unrelated to Whewell (d21).
9. LLM using Dewey or the happy thought as a scaffold: CLOSED as none found by arXiv title/abstract search (d22); cannot prove absence.

Open after this pass: 1, 3, 6, 8, and the Claude-class and frontier-reasoning parts of 2 and 5.
