# Critique: A08.09 Collective working memory and evolutionary educational psychology

## Corrections made (re-opened sources)
Re-checked via arXiv abstracts and full text of Kim et al. (2512.08296):
- Kim 2025/26: +80.8% and -70.0%, 260 configs, 6 benchmarks, 5 architectures, 3 families, R2=0.373, 87% held-out: confirmed. PlanCraft -39% to -70%, web +9.2%: confirmed. SWE-bench Verified: Hybrid -2.1% to Independent -14.9%: confirmed. Terminal-Bench independent +1.7%, centralised -19.2%: confirmed. The 45% threshold is stated in text as an approximate capability-saturation threshold. The coefficient beta=-0.236 appears in a regression table, but I could not tie it to the exact term (likely the baseline-by-coordination term). Treat "beta=-0.236, p=.004" as unverified in its label. Compute is matched by giving the single agent more rounds, so the comparison is roughly equal-compute (good for us).
- Cemri 2025 (MAST): 1600+ traces, 7 frameworks, 150 traces for the taxonomy, kappa 0.88, 14 modes, 3 groups: confirmed from abstract. The 41%-86.7% range is not in the abstract; kept from the earlier full-text read.
- Chain of Agents: "up to 10% over RAG, full-context, multi-agent baselines": confirmed. Evidence a18 says eight datasets, c15 says nine; unresolved (abstract says "wide range"). Claude 3 "about 100% gain at 400k tokens" not re-verified.
- Du 2023 debate: qualitative claim confirmed; numbers not re-checked (appear identically in a21, b20, c08, so they are one source, not three).
- Smit 2024: abstract confirms "do not reliably outperform" and that tuning agreement helps. Confirmed.
- Wang 2024: abstract confirms single agent with strong prompt about equals best discussion, and discussion wins only without demonstration. Confirmed.
- Gong 2024: abstract confirms human-like limit; d'~1 at n=3 not re-checked.
- Li, Naito, Shirado (HiddenBench): abstract confirms 30.1% collective accuracy; the 80.7% figure was cut off in my fetch but the earlier read gives it. Accepted.
- Not re-opened (paywalled or time): Kirschner 2011 (N=83), Zambrano 2019 numbers, Du/Chen/Lin 2022, Chen 2018 meta-analysis, CoThinker, CogniLoad, ICE.

## Contradictions between sources
- Smit 2024 GPQA: b21 says 0.27 for both Medprompt and Society of Mind; c10 says single 0.33 (median 0.28) above all debate. Probably best-config vs median or different agent sets. Unresolved.
- Smit 2024 author order differs between a22, b21 and c10 (cosmetic).
- Du 2023 and Smit are cited as three separate lines each (a21/b20/c08; a22/b21/c10; a25/b14; a20/b24/c12). These are duplicates, not independent sources. I counted them once. Several "established" statuses rest on distinct papers only.
- Mixture-of-Agents: c18 reports mixing wins (65.1 vs GPT-4 Omni 57.5), b19 reports self-mixing beats mixing. Different questions (vs a single GPT-4 model; vs same-model ensembles), so contested rather than refuted.
- Adapala (c07): abstract says 85% control but text gives 0.82. Single author; low weight.
- Zambrano 2019 N: 240 total, but the test cells give n=102 vs 76 and F df around 173-176; some students excluded or missing. Not a contradiction, but the usable N is smaller.

## Weak spots
- The core human effect (Kirschner 2011, N=83) was never opened; numbers come from a review and an abstract. No independent replication found. Efficiency is a composite of test score and a single self-rated effort item.
- CLT's own admission (Sweller 2023) that the worked-example effect failed on geometry and kinematics and the theory was revised. Critics call this post hoc.
- The Geary split has no direct LLM test. All our "agent relevance" for it is by analogy. The brief itself says it does not apply to one agent; the evidence agrees. The only useful transfers are about when to split work and how to hand off.
- Most positive agent results come from authors' own systems (CoThinker, Chain of Agents) or older models. Strong baselines erase debate gains.
- Kim et al. conclusions are regressions (R2=0.373), modest.
- Only snippets: b18 (critiques of the Geary split), a24/c22 (absence of LLM tests; APIs returned 429).
- Equal-token control is rare. Most studies compare more calls against fewer.

## GAPS
1. At equal total tokens, does splitting a high-element-interactivity task across sub-agents beat one agent on our own model, and does it lose on low-interactivity tasks (the collective working memory interaction)?
2. What single-agent baseline accuracy is the break-even where a delegation gate should refuse to split (Kim's roughly 45%), on our benchmarks and model?
3. How much of a multi-agent run's tokens are transaction cost (messages, restating context), and does a fixed handoff template cut it without hurting accuracy?
4. Does forced disclosure of known facts at handoff (HiddenBench) fix information loss for one agent that decomposes its own context into sub-calls?
5. Do independent replications of CoThinker or Chain of Agents hold with strong 2026 models and long-context windows of 1M tokens, where the window bottleneck is gone?
6. Is there any asymmetry in an LLM between evolutionarily primary and secondary content (word-pair recall, logic with primary vs secondary content, Lespiau and Tricot design)? If none, drop Geary from the schema rationale.
7. Is there an independent replication of Kirschner 2011 or of the group expertise reversal (Zhang 2016)? Open the originals and extract F values and cell means.
8. Does team heterogeneity matter for agents (strong plus weak model), mirroring Du/Chen/Lin where high-capacity members lose in weak groups?
9. Which MAST failure modes (specification, misalignment, verification) dominate in our own single-agent multi-step runs, so a verification step targets the right one?
10. Is the apparent U-shaped response to distractors (CogniLoad) reproducible, and does it change what the context-hygiene state should filter?

## Gap search results

Evidence in evidence_d.jsonl (d01-d18). Claims K01-K04, K07, K08, K10, K13, K22 updated; K24-K30 added.

Gap 1 (equal-token split, interactivity): PARTLY CLOSED. Tran and Kiela (d01-d03) show a single agent matches or beats five multi-agent designs at equal thinking tokens on multi-hop QA. Liu (d07) shows no net gain on a low-interactivity checklist. Dylan (d06) is a null on ALFWorld. Kim (d04) gives equal-token results on high-decomposable finance (+80.8%) vs sequential planning (-70.0%). Still open: no clean equal-token test of a high-interactivity task on our own model; run it.
Gap 2 (break-even baseline): PARTLY CLOSED. Kim's about 45% stands. Gao (d05) shows gains shrink with model strength and offers a cascade (single first, escalate on low confidence, up to -20% cost, +1.1 to 12% accuracy). Tran's degradation test (d02) gives a second gate signal: split only when the single read is corrupted. No number for our model; measure it.
Gap 3 (transaction cost, template): PARTLY CLOSED. Kim Table 5 (d04): overhead 58% to 515% at matched tokens; success per 1K tokens 67.7 to 13.6; messages beyond about 0.4 per turn add nothing. Handoff Debt (d10): notes cut tokens 42-63%. OPEN: no controlled test of fixed template vs free-form on accuracy.
Gap 4 (forced disclosure at self-handoff): OPEN, with leads. d08-d09 show summaries drop constraints and restoring full blocker text repairs it (6.2% to 99.2%). No test of one agent decomposing its own context.
Gap 5 (CoThinker / Chain of Agents with 2026 models, 1M windows): OPEN. Search found no replication (d18, snippet only, not opened).
Gap 6 (primary/secondary asymmetry in LLMs): CLOSED NEGATIVE for now. Only content-familiarity effects exist (d17), which follow text frequency. Recommendation stands: drop Geary from the schema rationale. The cheap word-pair probe was not run.
Gap 7 (Kirschner 2011 and Zhang 2016): PARTLY CLOSED. Original opened (d14). Important correction: the interaction is small (f 0.11 to 0.18), and test PERFORMANCE had no interaction, F(1,77)=1.43. Only effort and efficiency crossed at test. Zambrano (d15): 65 groups, not 240 independent. Independent 2026 study (d16, N=134) partly supports with a prior-knowledge boundary. Zhang 2016 original NOT found or opened.
Gap 8 (heterogeneity): PARTLY CLOSED. d12 and d13 show diverse agents beat identical ones (2 diverse match 16 same). No test of a weak model dragging down a strong one (Du/Chen/Lin pattern).
Gap 9 (MAST modes in our own single-agent runs): OPEN. Needs our own traces. Kim classifies errors by MAST category but the share table was not extracted.
Gap 10 (CogniLoad U-shape): OPEN. No replication found; not re-checked this pass.

Net for the schema: three weak supports for a gate: single agent by default, escalate on low confidence or corrupted context, and carry constraints verbatim at any handoff. Nothing here supports a Geary-based component.
