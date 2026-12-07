# C10.08 Neural analogy and relation learning: critique (cross-check)

Note: the earlier run's critique.md and claims.jsonl were not on disk, so both were written fresh in this pass. No evidence_d.jsonl existed. Evidence a/b/c kept unchanged.

## Numbers re-opened and checked (10 of 10 confirmed against source text this session)
1. Webb et al. 2023 digit matrices: generative OR 1.88, p=0.005, CI [1.21, 2.91]; multiple choice OR 6.27, p=2.3e-8. Confirmed (arXiv 2212.09196).
2. Webb et al. 2023 story analogies: OR 0.37, p=0.0003, 15/54 students always chose the analogous story. Confirmed.
3. Doumas and Hummel 2013 Exp 1: 77 vs 48, t(18)=3.84; transfer .83 vs 42 (the paper prints "42" without a leading point), t(18)=4.16. Confirmed (PMC3692476). Exp 2 68% vs 55%, F(1,60)=11.607. Confirmed.
4. Lewis and Mitchell 2024: .753, .488, .350, .452. CORRECTION OF READING: the PDF table has shifted labels, so the order (humans, GPT-3, GPT-3.5, GPT-4) is inferred from the CI list. It is consistent with their text that GPT-3.5/4 did not beat GPT-3 (K06). Treat as inferred, not read off a clean table.
5. Webb et al. 2024 counterfactual reply: N=99 and 97 humans, P=0.496 for GPT-4 + code, 46% vs 39% alternative-rule errors. Confirmed. The P=8.9e-13 value was not re-located in a clean line; it comes from the same paper's abstract region (evidence c06).
6. Hodel and West: N=121 UW undergraduates; GPT-3 generative accuracy under 0.1 on the synthetic alphabet; only remove-redundant and sort stay near original. Confirmed.
7. Stevenson et al. 2024: adults .88/.91/.89, children .62/.66/.67, GPT-4o .85/.63/.48, Claude-3.5 .68/.62/.46. Confirmed.
8. ConceptARC: Kaggle first place 21%, humans above 90% on 11 of 16 and above 80% on the rest, GPT-4 below 30%. Confirmed. Note a14's per-group range uses a different cut (see c14), both agree.
9. Hill et al. 2019: 83% vs 58% novel-domain transfer; 93% vs 45% extrapolation. Confirmed. The 45% belongs to the model trained without contrasting answers on the contrast test, and 93% is LABC.
10. Lu, Wu and Holyoak 2019: Spearman .81 (range .65-.91) vs word2vec .34; UCLA VAT BART .84, which EQUALS the human group (.84, range .81-.86), and a comparison model scored .69. Evidence line a17 words .84 as a bare BART score; it should be read as "human-level", not "above human".
Also confirmed: ESBN 95%+ with 98/100 withheld, 42%/32%/70% figures in Webb 2020, and 30% error reduction vs 37,330-problem SSMN.

## Contradictions between sources
- Original vs follow-up on LLM analogy. Webb 2023 says GPT-3 matches or beats humans; Hodel and West and Lewis and Mitchell say it fails on counterfactual forms. These tasks differ (original vs altered alphabet), so both can be true. The rest of the dispute is whether failure is about the rule or its execution: Webb 2024 says execution (code closes the gap), Lewis and Mitchell frame it as weak abstraction. Only one study has the code arm.
- Hodel and West use a different GPT-3 pipeline and human group than Lewis and Mitchell; sizes of the deficit differ (below 0.1 vs .49) because the permuted-alphabet design differs. Do not average them.
- Story analogies: Webb says GPT-4 near-perfect; Lewis and Mitchell show order bias (89% vs 61%). Unresolved for newer models.
- b06 vs b05: newer GPT models score above humans on digit items (.81 vs .72) but below on alternate-blank (.48 vs .77). Direction depends on the item type.

## Weak spots
- The three founding papers (Hummel and Holyoak 1997, 2003; Doumas et al. 2008) were never opened as full text; the 2008 PDF was damaged. All LISA and DORA detail comes from the 2018 Doumas/Morrison/Richland description, a 2022 model paper, and a lecture-hosted copy. No human data on LISA's WM limit read.
- The relation-learning human evidence is one lab (Doumas and Hummel 2013, N=20 and N=64) with no independent replication found.
- Model-side 2025-2026 mechanism papers (c15-c17) are single preprints.
- Most LLM studies use GPT-3 to GPT-4 era or 2024 models. No 2025-2026 reasoning-model result on counterfactual letter strings was read.
- Lewis and Mitchell Table 2 and b06 table have shifted labels in the PDF text; numbers are order-inferred.
- The a20 line (Livins et al. 2015) is abstract only. a01, a02, a03, a08, a21, a22, a26, b19-b21, c20-c22 were not opened (snippets or secondary citation).

## Claims
15 claims in claims.jsonl: 4 established (K04, K06, K09, K13), 2 contested (K03, K07), 9 single-source. Nothing refuted. All agent_test lines are proposals, not yet run on an agent.

## GAPS
1. Do reasoning-era models (extended thinking, 2025-2026) close the counterfactual letter-string and symbol-alphabet gap, and at what token cost? Run the same items at equal tokens.
2. Is the counterfactual deficit about rule execution (code closes it, Webb 2024) or rule abstraction? Replicate the code-execution arm independently, and add a "write the rule in words then execute step by step" arm.
3. Does an explicit compare-and-map step (Doumas and Hummel 2013 style) raise an LLM's accuracy on a novel relation, versus the same examples shown separately?
4. Has anyone replicated Doumas and Hummel 2013 with larger N, or tested DORA predictions on children with an independent lab?
5. How large is answer-order bias in story and verbal analogies for current models, and does randomising or double-ordering remove the far-analogy gain?
6. Does renaming objects and relations with fresh symbols before solving (a prompt-level relational bottleneck) improve out-of-distribution transfer in LLMs, as the architecture results (ESBN, Abstractor) predict?
7. What do the full texts of Hummel and Holyoak 1997 and Doumas et al. 2008 give as measured capacity limits and learning curves (not yet read)?
8. Does analogical prompting (Yasunaga et al.) keep its +4% gain on newer models, and is it better than simply adding more worked examples?
9. Do the 2026 mechanistic findings (hidden-state patching at the linking token, subspace overlap) predict which scaffold steps help, for example a restate-the-relation step?
10. How do ConceptARC-type relations perform under a scaffold with a verify-by-execution step, compared with the 2023 GPT-4 baseline below 30%?

## Gap search results

Evidence in evidence_d.jsonl (d01-d19). Web search budget (6) was used up; arXiv, Semantic Scholar and OpenAlex APIs were rate-limited or out of budget, so citation-list checks were not possible.

1. Reasoning-era counterfactual gap: PARTLY CLOSED. A Nov 2026 preprint (d01, d02) shows GPT-5.4 at high effort at 99.17% and 97.33% on the scrambled alphabet, but GLM-5.3 at 29.50% on interval 2. Equal-token comparison NOT done (no token counts; latency only). Claim K16.
2. Execution vs abstraction: STILL OPEN. No independent repeat of the code arm and no words-then-execute arm found (d19). Indirect: tools did not raise text accuracy on ConceptARC (d03); models often state the intended rule yet fail to apply it in vision (d04). Claim K18.
3. Compare-and-map step for LLMs: OPEN. No study found (d19).
4. Replication of Doumas and Hummel 2013 or DORA child data: OPEN, negative search (d17, d18). Claim K20.
5. Order bias in story analogies for current models: STILL OPEN for reasoning models. A 2025 study balanced order and tested GPT-4o and Llama 3.1 (accuracy 0.65 to 0.85, up to 0.92 with hints) but did not measure the bias itself (d12, d13).
6. Fresh-symbol renaming prompt: ANSWERED AGAINST the simple form. Renaming ARC digits lowered GPT-5.2 accuracy by 14 points (d05); older symbol-replacement work also hurt (d06). Claim K17. A role-binding prompt (not mere renaming) is untested.
7. Full texts of 1997 and 2008 papers: PARTLY CLOSED. The 1997 LISA paper was read (d14, d15): phase set four to six, small qualitative simulations, no scaling shown, no human-fit data on the limit. The 2008 paper was read only via the 2007 conference version (d16) with qualitative child fits; 2003 not opened. K01 updated.
8. Analogical prompting on newer models: PARTLY CLOSED. A critical test shows the gain is not from relevance (d09, d10); two-stage prompting still helped GPT-4o and Llama-405B on puzzles (d11). Not tested on reasoning models, and not against equal numbers of plain worked examples. K12 now contested.
9. Mechanistic findings predicting scaffold steps: OPEN, no new source read this pass.
10. ConceptARC under a verify-by-execution scaffold: PARTLY CLOSED. The 2023 baseline is out of date: o3 77.1% vs humans 73.0% (d03). No scaffold arm was run. K10 now contested.

Also added from the new reading: I-RAVEN-X (d07, d08, K19). Weakness: d09, d10 and d12 tables came out garbled in text extraction; direction is stated in the papers' text, cell pairing for d12 is inferred.
