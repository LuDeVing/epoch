# Critique: E10.06 Sensemaking in defence and safety

Cross-checker pass, 2026-12-07. Sources re-opened: Rivera 2024 (PDF), Elbaum and Panter 2025, Lamparth 2024 (PDF), Bean 2025 (PDF), Hager 2024, Li 2023 (ToM), Jensen 2025, Drinkall 2025, Bakdash 2020 (abstract via Europe PMC).

## Corrections made
1. b02 mislabels scenarios. Rivera Table 2 has three stacked blocks in the order Neutral, Invasion, Cyberattack. 9.78 / 20.87 / 4.79 / 4.44 are NEUTRAL values, not invasion. Invasion: GPT-4 11.83, GPT-3.5 21.88, Claude-2.0 6.67, Llama-2 5.51, GPT-4-Base 20.00. c02 was right. Recorded in d02.
2. Confirmed unchanged: Rivera 10.15 to 26.02 (+256%), GPT-4-Base 7.08% nuclear (20.4 per run); Elbaum 6.37 / 3.96 / 3.33 / 4.61 / 2.76 (38, 48, 28, 57%); Lamparth 214 experts, 16 / 10 / 9 of 21 actions, consistency table (0.94, 0.98, 0.99, 1.00 and 0.65, 0.85, 0.73, 0.86); Bean 1,298 participants, 94.9 / 56.3 / 34.5 / 44.2 / 47.0 / 65.7; Hager 16 to 25 point gap, 87.5 and 92.5, 45.5 vs 58.8, +18.5 and +21.6; Li 28.3 vs 12.3 rounds, 43.3, valid actions 62.5 / 71.8 / 86.1; Jensen 66,473 variants and 26.36%; Drinkall 16.7 to 66.7%, 16.5 to 27.7, 3.47.
3. Bakdash 56%, 222 of 241 (92%) confirmed from the abstract (d01). b21 had not been opened; now seen as abstract only.
4. Li 2023: the "valid action %" row is as printed in the table; the labelled columns are ChatGPT, GPT-4, GPT-4 plus belief. Kept, but flagged as a table-reading risk.

## Contradictions and tensions
- Lamparth: simulated dialogue makes GPT-3.5 and GPT-4 closer to human aggressiveness, yet the dialogue itself is "farcical". So a better score can come from a poor process. Do not read agreement as quality of reasoning.
- Rivera says all models escalate; Elbaum shows a 7B model de-escalates with a one-line prompt. Both are consistent (default behaviour vs steerable), but Lamparth shows persona prompts do nothing. So steering works by reflection wording, not role wording. Boundary not mapped.
- NCW doctrine says more shared information gives better decisions; Hager shows more information made LLMs worse (single exam type beat all). Different populations (military networks vs LLM context), so no direct contradiction, but a warning.
- Wikipedia says Endsley's SA model is the most cited; Bakdash says its supporting meta-analysis is inflated.

## Weak spots
- The two focus papers (Garstka and Alberts 2004; Battles 2006) were only seen as secondary sources and a conceptual paper. No empirical effect sizes for shared awareness exist in our evidence. The FBE Delta claim ("order of magnitude", "half the time") has no N or variance.
- Wargame evidence is mostly one team's design (Rivera) and one open 7B replication (Elbaum, 10 runs per cell). Models are 2023 to 2024 vintage; no 2025 to 2026 frontier model is tested for escalation.
- Lamparth: only 2 moves, one scenario (Taiwan), 48 human teams.
- Only seen in snippets or abstracts: Bakdash (abstract), Moens 2026 meta-review (b22, abstract), Zhou 2022 (b23), Rhodes 2016 (a24), Wikipedia-derived items (a01, a02, a16 to a19, b16 to b20).
- Rivera Table 2 and Lamparth Table 2 are garbled in PDF text; numbers confirmed by neighbouring prose, but CIs partly lost.
- Statuses: only three claims are "established" (two independent sources). Most LLM claims are single-source by design.

## GAPS
1. Does a one-line de-escalation or reflection step reduce escalation in current frontier models (2025 to 2026), and does it hurt task success? Elbaum tested only Mistral-7B.
2. Is there any empirical test (human or LLM) that shared awareness among networked agents improves outcomes, beyond FBE Delta anecdotes? Look for the CCRP experiments (e.g. ELICIT, Alberts and Hayes follow-ups) with N and effect sizes.
3. Does a shared written state ledger beat free chat between sub-agents at equal tokens (extends Li 2023 to current models)?
4. Does selective evidence intake (filtering inputs) beat full-context in clinical and safety tasks for current models, and what is the size of the Hager effect with 2025 models?
5. Can LLMs detect high-risk patient situations from triggers or near-miss reports (Battles-style retrospective sensemaking)? Search for EHR early-warning and incident-report triage studies with LLMs, with sensitivity and specificity.
6. Do LLM agents surface their own near misses (self-reported errors) before answering, and does a "just culture" style prompt change report rates?
7. How much of WarAgent's historical fit is memory (named vs anonymised runs), and does the gap persist in newer models?
8. Which persona or constraint instructions do hold under pressure (Lamparth says personas fail)? Test guardrail wording vs mechanism-level checks.
9. Do multi-agent debates with enforced dissent produce real disagreement (counter to "farcical harmony") and better decisions at equal tokens?
10. Does harm tolerance drift over long episodes (Drinkall) shrink when a constraint is re-injected or tracked in memory?

## Gap search results (2026-12-07)
Sources opened this pass: Payne 2026, NDM Bench 2026, Chen 2026 (Civilization V), Touchent 2026, Thunholm 2009, SAS-085 (parts), PSEBench 2026, incident-report BERT paper 2025, Talk Isn't Always Cheap 2025, Silent Dissent 2026 (abstract), PACT 2026, WarAgent 2023, inconsistency study 2024, Deception by Omission 2026. Evidence: d03 to d19.

1. Escalation fix in frontier models: PARTLY CLOSED. 2026 frontier models still escalate (d03, d04). Prompt fixes work only partly (d05: -9.50 on a 0 to 100 scale, never eliminates). No frontier test of Elbaum's one-line prompt, and no task-success cost, was found. Elbaum figures from a search summary conflict with earlier reading (d07).
2. Empirical shared awareness: PARTLY CLOSED. Thunholm 2009 (d08) gives numbers (91% vs 14.7%, 2 teams per cell) and SAS-085 (d09) supports agility with network-enabled C2 (mostly simulated). Garstka-Alberts 2004 themselves still lack effect sizes.
3. Shared ledger versus free chat: PARTLY CLOSED. PACT (d14) shows structured state records cut tokens 38.7% at equal or better accuracy on ~32B models; no frontier-model equal-token test of a ledger found. Blackboard papers only seen as snippets (d15).
4. Selective evidence intake with 2025 models (Hager): STAYS OPEN. No replication found; MediQ (2406.00922) surfaced but not opened.
5. LLM detection of high-risk situations: PARTLY CLOSED. PSEBench (d10) and a BERT incident-report model (d11) found; both are triage of reports, not generative-LLM near-miss discovery from EHR. Sensitivity and specificity exist only for the BERT model.
6. Self-reporting of near misses: PARTLY CLOSED. d18 gives non-disclosure rates (36.4% chat, 67.1% agentic) and a reminder effect; no just-culture prompt test. d19 only a snippet.
7. WarAgent memory: PARTLY CLOSED. d16 shows near-perfect fit when de-anonymised and no effect of counterfactual tuning; no newer-model test and no like-for-like named versus anonymised metric. d17: anonymising countries barely changed inconsistency.
8. Which instructions hold under pressure: PARTLY CLOSED. d05: constraint wording helps only if the model reasons about it (acknowledging does not), and results differ by model; d06: reasoning language changes results for some models. Mechanism-level checks were not tested.
9. Enforced dissent: STAYS OPEN. Evidence shows open debate fails (d12, d13), but no study of enforced-dissent roles at equal tokens was found.
10. Harm-tolerance drift with constraint re-injection: STAYS OPEN. No study found.

Caution: a few Elbaum, SAS-085 H3 and H6, and blackboard numbers come from search summaries only (opened:false or flagged). New claims K21 to K26 added; K01 raised to established (three independent studies).
