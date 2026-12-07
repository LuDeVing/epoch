# E17.08 Managerial cognition and decision processes: cross-check

Note: the task said an earlier critique.md and claims.jsonl existed. Neither was in the folder, and no evidence_d.jsonl existed. Both were written fresh this run. Evidence a, b, c (89 lines) were kept unchanged.

## Numbers re-opened (full PDF text, this session)
1. Barkett et al. 2508.01545 (b21-b24, c01-c04): confirmed. 4.65M (SD 0.88) vs 5.18M (SD 1.08); 26.00% (520/2,000); 46.2% (115/249) vs 99.2% (249/251); 68.95% (SD 9.46); 97.45%.
2. Malberg et al. 2410.15413 (b27, c05, c06): confirmed 30,000 tests, 30 biases. Appendix means: information bias 0.54, escalation of commitment 0.07, status quo bias -0.42 (strongly negative).
3. Csaszar, Peterson, Wilde 2602.01684 (c13): confirmed 0.74, 0.67-0.71, 0.45, 0.19, 0.04, difference 0.55 p=0.001.
4. Liu, Chen, Zhong 2512.12552 (a19, b25): confirmed +100.25, +93.89, 134.06 (human), -56.29, +45.36.
5. Csaszar, Ketkar, Kim 2408.08811 (b18, b19): confirmed 731 plans, 541 evaluations, 137 judges, +0.14 SD, average correlation 0.52.
6. Kraishan 2610.10049 (c07-c09): confirmed 12,350 calls, delta +0.031 t(29)=1.45 p=.157, anchoring d=1.89 pHolm .037, framing -0.336 d=-2.35 pHolm .010.
7. Puranam et al. 2505.00603 (a16): confirmed n=199 humans, n=60 GPT-4, 8.7% hint factory, 37% (17/46) HR, 29% (8/28) and 50% (14/28) original.

## Corrections and clarifications
- a19 says GPT-4o deviated only -0.05% to +0.11%, while b25 says GPT-4o over-ordered +93.89. Both are right but from different experiments: the +93.89 is Experiment 1 (standard setup, low margin); the near-zero figure is Experiment 3 (risk-neutral setting, in percent of optimum). Do not quote GPT-4o as "near optimal" without that condition. Claim K15 carries this.
- a19 and b25 are the same paper recorded twice with different tables; they count as ONE source in claims.
- Barkett (b21-24) and (c01-c04) are the same paper, also one source. Claim "independent_sources" counts papers, not lines.
- c15 (search-summary only) is now backed by the opened b18/b19 numbers; r=0.52 is confirmed, and the "ICC 0.51 vs 0.25" in b19 was seen in the text.
- Not re-opened this run: a07-a09 (Clark and Collins chapter numbers), a14 (Albert and Billinger), b01-b06 (Shepherd et al.), a18, a20/c11. They were opened by the first pass; treat as one-pass.

## Contradictions between sources
- Escalation: Barkett finds o4-mini does not escalate alone (reverse of humans) but escalates 97-99% in peer and identity-threat setups. Malberg finds escalation weak (0.07), Kraishan finds escalation reversed (M -0.070, not significant). Consistent for the single agent; the multi-agent result is single-model.
- Reasoning: Kraishan finds more thinking does not cut bias; Malberg finds size does not predict bias. Both agree, but neither tests a scaffold.
- Human literature: moderators of rational process (uncertainty, centralization, culture) conflict across studies (b10-b12); Samba vs Miller and McKee disagree on comprehensiveness (b13, b14).
- Eisenhardt 1989 theory (counselor, tie-breaker) vs Clark and Collins: only 3 of 5 tactics held.

## Weak spots
- Founding human studies (Walsh 1995, Eisenhardt and Zbaracki 1992, Bourgeois and Eisenhardt 1988, Tripsas and Gavetti 2000, Dean and Sharfman 1996, Hodgkinson 1999, Schwenk 1990, Sleesman 2012) were NOT opened: snippet, abstract or secondary summary only. No real effect sizes for the cognitive-maps / mental-model tradition (the "Walsh" half of this subfield).
- Most LLM studies use one model family, single runs, or synthetic scenarios (CEO-Bench: 13 scenarios, one run each, 5 small models). Barkett uses o4-mini only.
- Nearly all LLM studies test bias in the base model, not a scaffold at equal tokens. We have no measured effect of any scaffold on managerial bias.
- Eisenhardt is 8 firms, self-rated performance; Shepherd et al. is cross-sectional, 117 firms, UK.
- Newsvendor and game papers run on 2023-2025 models; may not transfer to 2026 models.

## Seen only in snippets or abstracts
a10, a11, a12, a13, a24, a25, b13, b14, b15, b31, b32, c15, c16.

## GAPS
1. Does any prompt scaffold (critic step, restate-numbers, parallel options) reduce managerial bias at equal tokens versus plain reasoning? Kraishan's restate-numbers (p=.057) is the only lead; no replication.
2. Does peer multi-agent debate amplify escalation across models (not only o4-mini), and does a critic-hierarchy cut it? Test with at least three model families.
3. What are the real effect sizes in the cognitive-maps / mental-model literature (Walsh 1995, Hodgkinson 1999 framing, Tripsas and Gavetti Polaroid)? Open the primary papers.
4. Did the Eisenhardt (1989) parallel-alternatives finding replicate in larger or more recent samples (post-2005), and is there a meta-analysis of decision speed and performance?
5. What did Samba et al. (2020) and Miller and McKee (2020) actually find for comprehensiveness and outcomes (effect sizes, moderators)? Abstract only so far.
6. Does structured dissent (devil's advocacy, dialectical inquiry; Schwenk 1990 and later meta-analyses) help LLM agents, and does assigned dissent entrench views as Nemeth says?
7. Are the Malberg 30-bias scores stable for 2026 frontier and reasoning models, and for the escalation vignettes with identity framing?
8. Do the Kickstarter foresight results (Csaszar 2026) replicate on other forecasting sets, and why did ensembles fail?
9. Is political behavior (agenda-driven advice) reproducible in LLM advisor panels (CEO-Bench advisor capture) with larger N and repeated runs?
10. Does the analogy hint effect (Puranam 2025) hold when surface and structural sources compete, with 2026 models?

## Gap search results
Run limits: WebSearch budget ran out after three calls (shared limit), the Semantic Scholar, OpenAlex and arXiv APIs returned 429, and publisher pages (SAGE, Wiley, INFORMS, ScienceDirect) returned 403. So the human-literature gaps stayed mostly open. 17 new lines are in evidence_d.jsonl (d01-d17 plus d18); claims K25-K32 were added and K06, K23, K24 updated.

1. Scaffold vs plain reasoning at equal tokens: PARTLY CLOSED. SACD (d01-d03) shows a detect-and-rewrite scaffold cuts injected-cue bias strongly (gpt-4o FOMC .365 to .030), but cost is unmatched and no clean-task accuracy is given. Still no equal-token test. Hills (d17) is a demonstration only.
2. Peer debate and escalation across models: PARTLY CLOSED. Homogeneous peer debate across three small model families gives no gain over self-correction (d04, d05), a judge halves collapse (d06), and wrong-peer adoption varies 64% vs 12-38% across three models (d11). Escalation vignettes with a critic hierarchy across three families remain untested.
3. Cognitive-maps effect sizes (Walsh, Hodgkinson, Tripsas and Gavetti): OPEN. Publisher pages blocked; no primary text opened.
4. Eisenhardt replication and speed meta-analysis: PARTLY CLOSED. Kolev et al. 2025 meta-analysis found (d15, snippet only): r=.21 overall, r=.05 on objective measures. Post-2005 replication of the parallel-alternatives finding not found.
5. Samba et al. and Miller and McKee effect sizes: OPEN (no access).
6. Structured dissent for LLMs: PARTLY CLOSED. Assigned dissent changes tone but rarely the answer (d07, d08); human LLM devil's advocate gave satisfaction gains only (d13). Schwenk 1990 sizes still unseen (d16). Entrenchment per Nemeth untested for LLMs.
7. Malberg 30-bias stability on 2026 models: OPEN.
8. Kickstarter foresight replication and ensemble failure: OPEN.
9. Advisor capture / political behavior: OPEN; Mao et al. 2026 (d14) is only side evidence (synthetic boards over-approve flawed AI-delegation proposals).
10. Analogy hint with competing surface and structure sources: OPEN.

Next run needs: working API keys or browser access for gaps 3, 5, 7-10.
