# Critique: E02.06 Red teaming (cross-check)

## Corrections made (re-opened the PDFs this session)
Re-opened: Huang et al. 2024 (arXiv 2310.01798), Du et al. 2023 (2305.14325), Choi et al. 2025 Debate or Vote (2508.17536), Zhang et al. 2025 (2502.08788).
1. b11 and b26 are WRONG on oracle-label numbers. Huang Table 2 shows GPT-3.5 GSM8K 75.9 -> 84.3 with oracle labels, not 95.5. (95.5 is GPT-4 standard GSM8K; GPT-4 oracle is 97.5.) c01 had it right. Use 84.3. GPT-4 HotpotQA 49 -> 59 confirmed.
2. Huang Table 3 confirmed: GPT-3.5 GSM8K 75.9/75.1/74.7; CSQA 75.8/38.1/41.8; HotpotQA 26/25/25. GPT-4 GSM8K 95.5/91.5/89.0; CSQA 82.0/79.5/80.0; HotpotQA 49/49/43. "74.7%" retention on GSM8K confirmed. a20 is consistent.
3. Du Table 1 and 2 confirmed (arith 67.0/72.1/69.0/81.8; GSM8K 77.0/75.0/81.0/85.0; chess 91.4/102.1/102.2/122.9; MMLU 63.9 vs 71.1; validity 29.3 vs 45.2). Added detail: the error bars are about +-4 (MMLU 63.9+-4.8 vs 71.1+-4.6, overlapping). The 74.2 persona figure is a prose statement only.
4. Choi et al. confirmed: single 0.7205, vote 0.7691, decentralized MAD T=2 0.7377, centralized T=2 0.6551, oracle 0.8236, Conformist 0.7625, arithmetic vote 0.99 vs centralized 0.43. Another table in the paper has different numbers (decentralized T=2 0.6929); the 0.7377 row is the main table.
5. Zhang et al. confirmed: CoT 80.73, SC 82.13, SoM 74.73, AgentVerse 80.40 on MMLU (GPT-4o-mini); heterogeneous gains 6.4%, 8.2%, up to 5.8%; "no method above 20% win rate over 36 scenarios" confirmed. b15 says "about 15%" for several methods; not rechecked.
6. a22 vs b14: a22 gives MMLU numbers (single 0.76) and b14 gives "Multi-Persona about 0.575" on an unnamed set. These are different datasets, not a conflict, but b14's line should be treated as unlabeled.

## Contradictions between sources
- Du (debate beats majority 85.0 vs 81.0 on GSM8K, N=100) versus Huang (full set: self-consistency at 6 and 9 responses beats debate) and Zhang/Choi (debate loses to CoT/vote). Likely cause: small N, baseline with only 3 votes, and token cost. Du's gain is within its own error bars on GSM8K.
- Nemeth (authentic dissent beats assigned devil's advocate) versus Schulz-Hardt 2008 (devil's advocate only helped in heterogeneous groups) versus b04 (3 DA variants did not differ). Status contested.
- Khan (debate raises judge accuracy 48 -> 76) versus Zhang/Choi (no gain). The setups differ: Khan gives debaters hidden information the judge lacks.
- Liang (MAD 37.0 on Counter-Intuitive AR) versus Smit (no consistent edge across 6 datasets). Liang used a custom 200-item set.

## Weak spots
- Human-group literature (a13 to a17, b02, b05, b06, b07) was never opened. Schwenk 1990 meta-analysis numbers are unverified; do not cite.
- Mitchell 1989 pre-mortem figure (+30%) is from snippets, and it counted reasons, not correct reasons.
- Several tables were garbled in extraction (b12, b26). b12 (self-consistency 82.5/85.3/88.2 vs debate 83.2) was not re-checked.
- Cordova 2026 (c23) cannot isolate the devil's advocate. c24 (Chiang 2024) blocked, unverified.
- b01/b08 only read the landing page; a01 to a09 handbook claims are doctrine with no data.
- The 2026 McIntyre/Greitemeyer review (a17, b06) seen only in snippets.
- No study here tests a single agent playing its own challenger against a second sample at equal tokens in analytic (non-math) tasks. Most LLM evidence is math or multiple choice.
- Claims of independence are generous: Zhang, Choi, Huang and Smit all use GPT-3.5/4o-mini-class or Qwen-7B models.

## Seen only in snippets
a13 to a17, b02, b05, b06, b07, c24.

## GAPS
1. At equal total tokens, does a separate challenger pass (own view, with evidence access) beat extra independent samples plus vote on open analytic (non-multiple-choice) tasks with frontier models?
2. Does a challenger grounded in external evidence (search, tool, or source lookup) beat an ungrounded one, and by how much? The data so far are math and code only.
3. How often does a challenge flip a correct answer to a wrong one on strong 2025-2026 models (sycophancy rate) and does anonymising or role-framing the challenger reduce it?
4. Is authentic dissent (challenger holds a real alternative) better than an assigned devil's-advocate role for LLMs? No LLM study tests this contrast.
5. What did Schwenk 1990 and the Schulz-Hardt 2002 studies actually find (effect sizes, N)? Open the full texts.
6. Do pre-mortem prompts raise the count of verified distinct flaws in LLM plans? No LLM measurement found.
7. Does heterogeneity (different models or different prompts/framings) explain the debate gains, and does prompt-level diversity inside one model suffice?
8. When does a red-team pass cause false confidence in LLMs (calibration before vs after critique)? The UK handbook warns of this; no data.
9. What stopping rule (rounds, agreement) avoids the decline over rounds reported by Wynn 2025 and the martingale result of Choi 2025? Extract Wynn's numbers.
10. Does the CriticGPT-style trained critic result carry over to a prompted critic with a verifier tool (Tyen: location is the bottleneck)?

## Gap search results (evidence_d.jsonl, d01 to d16)
Search tools were limited: WebSearch budget was exhausted and the arXiv, Semantic Scholar and OpenAlex APIs were rate-limited, so papers were opened by direct arXiv PDF. Publisher pages (ScienceDirect, Wiley) returned 403.

1. Equal-token challenger vs extra samples on open analytic tasks: PARTLY. d07 (forecasting crowd, Brier 0.20 vs human 0.19; single GPT-4 0.15) and d06 (strong single prompt matches discussion) support "vote or strong prompt first". No frontier-model test of a separate challenger at equal tokens on open tasks was found. Stays open.
2. Grounded vs ungrounded challenger: CLOSED for 2023-era models. d08 CRITIC: HotpotQA F1 52.9 with search vs 46.1 without tool vs 47.0 for 10-sample self-consistency; GSM8k +5.7 vs +4.5. d07: search gave no gain for single-model forecasts (0.16 vs 0.15). Open: modern frontier models, non-factoid analysis.
3. Sycophancy flip rate: MOSTLY CLOSED. d03 (98% Claude 1.3, 42% GPT-4 wrongly admit), d04 (46% flip, 17-point mean drop), d05 (2025 models: o3-mini ToF 4.97 of about 5; third-person prompt helps weak models, near ceiling for GPT-4o and Claude-3.7). Not measured: flip rate on analytic (non-QA) answers for 2026 models, and anonymising the challenger's identity.
4. Authentic vs assigned dissent for LLMs: OPEN. No LLM study found; d05's third-person framing is the nearest, and tests stance holding, not dissent quality.
5. Schwenk 1990 and Schulz-Hardt 2002 effect sizes: OPEN. d13 and d14 record DOIs only; full texts blocked. Do not cite their numbers.
6. Pre-mortem for LLMs: PARTLY. d12 InvThink: harmfulness 3.22 -> 2.19 vs 2.62 for plain safety instruction at similar tokens; harm domain, small models. Verified distinct plan flaws: still unmeasured.
7. Heterogeneity vs prompt diversity: NOT NEWLY RESOLVED. d01 shows mixed-ability groups lose with debate; d06 shows model-mix gains small. Diversity of thought paper (arXiv 2410.12853) was downloaded but its numbers were not extracted into evidence. Stays open.
8. False confidence after red team: OPEN. d15 is aggregation calibration only.
9. Stopping rule: PARTLY. d01/d02 show round-2 capitulation; no paper tests a rule. d16 gives a conservative reading (one independent round, extra rounds only on a concrete failing check). Wynn only used T=2.
10. Trained critic vs prompted critic with verifier: PARTLY. d09 shows prompted ChatGPT also beat contractors at bug catching but with more hallucinated bugs; d10 confirms location is the bottleneck (oracle location: +18.04 to +43.92 on incorrect traces, -0.00 to -11.43 on correct ones). No head-to-head of prompted critic plus verifier tool vs trained critic.

Caveat on d01 table: model-icon labels were lost in text extraction, so only deltas and counts are recorded, not which model combination each row was.
