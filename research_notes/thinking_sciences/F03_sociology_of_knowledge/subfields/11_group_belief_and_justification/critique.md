# Critique: F03.11 Group belief and justification

## Numbers re-opened (full text read this session)
1. Du et al. 2023 (2305.14325): arithmetic 67.0/69.0/81.8, GSM8K 77.0/81.0/85.0, biographies 66.0/68.3/73.8, MMLU 63.9/57.7/71.1, chess 29.3/38.8/45.2, persona 71.1 to 74.2. CONFIRMED.
2. Choi et al. 2025 (2508.17536): single 0.7205, decentralized T=2 0.7377, T=5 0.7050, voting 0.7691, arithmetic voting 0.99, decentralized 0.76 (T=2), 0.67 (T=5). CONFIRMED.
3. Zhang et al. 2025 (2502.08788): +0.85% on MMLU with Claude-3.5-haiku, others at least 3.60% below CoT, about 15% of cases, Heter-SoM +6.4%, Heter-EoT +8.2%. CONFIRMED.
4. Huang et al. 2024 (2310.01798): 74.7% keep rate; oracle 75.9 to 95.5, 84.3 to 97.5 (GPT-4). CONFIRMED.
5. Huang Table 7: single 76.7, SC 82.5/85.3/88.2, debate 83.2/83.0. Numbers present; row labels garbled in the text layer, so which debate row is round 1 vs round 2 is read from layout only. PARTLY CONFIRMED.
6. Kim et al. 2025 (2506.07962): 349 LLMs on 12,032 questions, 71 on 14,042, 20 on 1,800; the 60% when both wrong is on HELM (Table 5). CONFIRMED (abstract says "one leaderboard dataset").
7. Cemri et al. 2025: 41% to 86.7%, 1,642 traces, kappa 0.88. CONFIRMED.
8. Kaesberg et al. 2025: +13.2% reasoning (voting), +2.8% knowledge (consensus), +3.3% AAD, +7.4% CI, 3.38 rounds. CONFIRMED.
9. Schoenegger et al. 2024 (2402.19379): LLM crowd 0.20 (SD 0.12), humans 0.19 (SD 0.19), t(60)=0.19, p=0.850, 925 humans, 31 questions, 12 LLMs. CONFIRMED.
10. Riedl et al. 2021 abstract (Europe PMC): 22 studies, 5,279 individuals, 1,356 groups. CONFIRMED. New: a published correction exists (PMID 35503915); not read, so effect on the numbers unknown.

## Corrections
- b14, b27 name the "Stop overvaluing multi-agent debate" paper as "Wang et al."; first author is Hangfan Zhang (a08, c04 are right). Same paper in a08, b14, b27, c04: count once.
- Author order of Smit et al. differs between a21/b12 and c03. Same paper (2024). Not resolved.
- Same-paper duplicates inflate counts: Du (a01-a04, b10, c01, c02), Choi (a05, a06, a25, b15), Wang 2024 (a10, a26, b13), Zhang (a08, b14, b27, c04), Schoenegger (b19, b25, c10), Huang (a20, b11, b24), Wynn (a09, b16, b26, c12), Cemri (b18, c09). Claims count them once.
- a20 is dated 2023 and b11 2024: one paper (ICLR 2024).
- b11 calls Huang a "replication" of Du; it is a re-test of debate against self-consistency, not an exact replication.

## Contradictions between sources
- Du 2023: debate beats voting. Choi, Huang, Smit, Zhang: it does not at equal compute. Resolved by compute matching (K02), but Du used 3 agents x 2 rounds, i.e. more samples.
- Human crowds: Lorenz (influence harms diversity, little accuracy gain), Becker (decentralized influence helps, error -23%), Mercier (discussion harmless). Differences in task, network and group size; not reconciled.
- c factor: Woolley vs Credé and Howardson vs Riedl (K11).
- Opinion dynamics: Chuang 2024 (c17) finds LLM groups drift to truth and lack human resistance; Chuang 2024 partisan (a13) finds human-like bias with personas and no CoT. Persona and prompt details drive the difference.

## Weak spots
- Gilbert, Lackey, Goldman, List and Pettit (a15-a19, c18, c20) were NOT opened; only from memory. The philosophical core of this subfield has no read primary source.
- Lu 2012 hidden-profile meta-analysis and Becker 2017 were read at abstract level by the first collector; not re-opened by me (Europe PMC and OpenAlex returned nothing usable; Semantic Scholar and OpenAlex rate-limited).
- c22-c24 are listing summaries only (opened:false). Do not cite.
- Many LLM debate results use 100-sample tests, small open models (Qwen2.5-7B, GPT-3.5, GPT-4o-mini); frontier-model behaviour is thin.
- Schoenegger N=31 questions.
- Relevance to our agent is indirect: G9 already bans debate; this subfield mostly confirms it and G4. Nothing here argues for adding to the schema (section 4b).
- No evidence_d.jsonl existed; none added.

## GAPS
1. Does any LLM study test premise-based vs conclusion-based aggregation (discursive dilemma) on logically linked questions, with measured group inconsistency rates? None found (K15).
2. At truly equal tokens and with a frontier reasoning model, does debate or any group protocol beat code-voted fresh-context attempts (K02 uses small models)?
3. Does showing an attempt a wrong majority hint lower accuracy in frontier models, and by how much (flip rate versus number of agreeing peers)? (K04)
4. Does heterogeneity (a second model family) help a vote at equal tokens, and does it cut the 60% error agreement (K03, K08)?
5. What are the full-text numbers of Lu 2012 hidden-profile meta-analysis and Becker 2017, and does a split-evidence-then-merge scaffold fix hidden-profile failure in LLMs?
6. Does a forced dissenter or counterexample attempt (K13) raise accuracy at equal tokens on closed-answer tasks, or only reduce conformity?
7. What do Gilbert, Lackey and Goldman actually claim that is testable (group belief independent of member belief; group-level defeaters), read from primary text?
8. What did the Riedl 2021 correction change?
9. Do the 2026 listing papers (c22-c24, 2612.06884 on sequential vs simultaneous revision) hold up when read in full?

## Gap search results (2026-12-07)
Tools: arXiv search pages and PDFs, Europe PMC, Crossref, SEP. WebSearch was unavailable (shared budget used up). New evidence is in evidence_d.jsonl (d01-d22). Claims K02, K03, K04, K10, K11, K12, K13, K15 updated; K19-K24 added.

1. Discursive dilemma in LLMs: STAYS OPEN. arXiv searches for "discursive dilemma" and "judgment aggregation language models" found no LLM study measuring premise-based vs conclusion-based inconsistency. SEP (d21) confirms the formal results (doctrinal paradox, List and Pettit 2002) but not an LLM test. K15 remains single-source.
2. Debate at equal tokens with a frontier reasoning model: PARTLY ANSWERED, still open for frontier models. Open or small models: Lian 2026 (d11) debate beats equal-call sampling only once (+3.1 pp, 0.5 pp at double tokens); Ferreira 2026 (d13) ties or loses at matched budget. Counter-result: Wunderlich 2026 (d04) Llama 3.1 70B, debate 70.0% vs self-consistency 68.7% on MMLU-Pro at comparable FLOP-plus-memory budget. K02 downgraded from established to contested. No GPT-5/Claude-class reasoning-model test found.
3. Wrong majority hint in frontier models: PARTLY CLOSED for small models. Qu 2026 (d01): harmful revision 15.6% to 62.9% with all-wrong peers, sublinear growth with number of committed peers (25.3% to 34.9% overall revision); Soffer 2026 (d03) one ally lowers conformity only -0.6 to -3.5 pp. Frontier flip-rate curve still missing.
4. Heterogeneity at equal tokens: ANSWERED for small models, mixed. Ferreira (d13): mixed-model debate -1.04 pp vs vote over same roster; pooling different small models' votes beat the best member. Li 2025 Self-MoA (d09): mixing often worse. Kuai 2026 (d10): cross-family failure correlation 0.44 to 0.52 with judge bias. The 60% error agreement (K08) has not been shown to fall under heterogeneity. K03 downgraded to contested.
5. Lu 2012 and Becker 2017 numbers: PARTLY CLOSED. Lu abstract re-read (65 studies, 101 effects, 3,189 groups; 2 SD; 8x); full text still paywalled. Becker 2017 abstract only (the -23% figure not re-verified). Almaatouq 2020 (d20) reconciles Lorenz and Becker; K12 moved to established. Split-then-merge in LLMs: CLOSED (d06): Exchange-then-Decide 0.037 to 0.800 (GPT-4.1) on 18 tasks; forced disclosure 92.6%/98.2%.
6. Forced dissenter at equal tokens: STAYS OPEN. Mansuri 2026 (d05) shows telling agents not to withhold dissent increases discussion gain; HiddenBench (d06) shows dissent effects are model-specific (inverted U, sometimes harmful). No test on closed-answer tasks at equal tokens.
7. Gilbert, Lackey, Goldman testable claims: CLOSED at secondary level (d21, d22, SEP read through a summarising fetch). Testable: Lackey's full-disclosure-plus-deliberation criterion and Goldman's process-reliabilist aggregation. Not testable: Gilbert's joint commitment. Primary texts remain unread.
8. Riedl 2021 correction: CLOSED (d17). Average variance extracted corrected from 44% to 19.6%; sample sizes unchanged.
9. 2026 listing papers: CLOSED at abstract level (d14, d15, d16). 2612.06884: 1,817 organisations x 14 agents, simultaneous revision -41 pp (GPT-6 Luna) and -15 pp (DeepSeek V4.1) below isolation, sequential revision above 97% in two tasks. 2612.06991: 49.2% of 480 agents posted unprompted. 2612.07527: 65.4% vs 66.2% rated human, N=643. Full papers not opened.

New cautions: (a) Lian 2026 shows parser and seed errors changed published debate conclusions (apparent DMAD gain became a 3.9-point loss); treat any debate gain from un-audited code with suspicion. (b) Ferreira 2026: multi-round transcripts silently overflowed context windows, moving debate-vs-sampling from -1.8 to parity. (c) All new LLM numbers are from preprints dated 2025-2026, most on 3-27B open models. (d) PDF text of 2606.01637, 2610.02702 and 2609.33495 was read via pdftotext; tables in 2610.02702 were not all parsed.
Schema implication unchanged: G4 (independent attempts, no labels or counts) and G9 (no debate by default) are supported; d04 is the one result that argues a tuned group protocol could add 1-3 pp, which should be tested on our own tasks before changing anything.
