# Critique and cross-check: F03.08 Testimony, trust and peer disagreement

## Corrections and confirmations (sources re-opened this session)
Confirmed against full text: Sharma et al. 2023 (98% wrongly admit mistakes, 32 to 86% change answers, 42 to 98% admit); Du et al. 2023 Table 1 and 2 (arithmetic 67.0 to 81.8, GSM8K 77.0 to 85.0, chess 91.4 to 122.9, MMLU 63.9 / 57.7 / 71.1, biography 73.8); Laban et al. 2023 (46% flips, 17% accuracy drop); Wang et al. 2023 (GSM8K 41.6%, PrOntoQA 79.2%, Shuffled Objects 79.1%, confidence rows 35.1 / 77.2 / 83.3); Huang et al. 2023 (GPT-3.5 CSQA 75.8 to 38.1 to 41.8; GPT-4 GSM8K 95.5 to 91.5 to 89.0); Choi et al. 2025 (MAD-vanilla 0.7332, Conformist 0.7625); Pradhan and Goley 2026 (about 74% of the pull, six models, four families, over one million trials); Mahmoodi et al. 2015 (256 trials, 45 +/- 16% partner followed, 49 dyads).
Corrections and notes:
- The "up to 27%" in Sharma is attributed to LLaMA 2 in the abstract/results text (c01) but to Claude 1.3 in the appendix averaging sentence (a19, b09). The paper itself says both; treat the figure as "up to 27%, model varies by paragraph".
- a14 (Lorenz et al.) numbers field holds design only (N=144, 12 sessions of 12), no effect sizes; a16 is recalled and unverified (advice weight 0.2 to 0.35); a17 has no figures.
- Mahmoodi labels the 45% partner-following rate "a small egocentric bias" while the paper's headline is equality bias. The two are compatible (bias shown in weight versus optimal, not in raw rate), but the headline is easy to misread.
- b07 mean WOA 0.39 (CI 0.37 to 0.42) came from a secondary summary and was not re-confirmed (Crossref lookup failed).
- a09 to a11, a15, b26 to b28 are philosophy sources not opened; claims on them rest on the SEP only.

## Contradictions
- Debate helps (Du 2023, ReConcile) versus debate does not beat majority vote at equal compute (Choi 2025, Smit 2024, Wu 2025). Likely cause: Du compared at unequal compute and with gpt-3.5; later work controls cost and uses stronger models. Not fully resolved.
- Wynn 2025 says wrong flips peak for an isolated agent; Bertalanic 2026 reports conformity adoption up to 85.5%; Kasprova 2026 reports +10.5 points from stance dynamics. Different task types (stance versus factual), so not directly comparable.
- Philosophy: equal weight versus total evidence is still open. No empirical study here arbitrates.

## Weak spots
- Almost all LLM evidence uses small open models and gpt-3.5; frontier models are tested only in SycEval, ELEPHANT and Pradhan.
- No LLM study directly tests Hardwig-style expert deference or Kelly-style total evidence; all test sycophancy or debate.
- Human data are perceptual or estimation tasks; few on testimony of facts.
- Seen only in snippets or secondary text: Bailey WOA 0.39, Ashkinaze and Khan 2026 (cited via Guan), Logg et al. 2019, Bang et al. 2017, Ranaldi and Pucci numbers (qualitative).
- Single-source status on most claims: no independent replication of Mahmoodi or Bahrami.

## GAPS
1. At equal tokens, does a "change only on new evidence" rule cut wrong flips under challenge without raising stubbornness on truly wrong first answers? (Needs both flip rates.)
2. Do frontier 2025-2026 models still flip at Sharma/Laban rates? Re-run the challenge protocol on current models.
3. How does the agent tell a true peer from a weaker or stronger source (equality bias in LLMs)? Any LLM replication of Mahmoodi's weight-versus-optimal measure?
4. Is the debate-versus-majority-vote result stable with strong reasoning models at equal tokens?
5. Does provenance/source weighting prompting (Zhang 2026 +39 to +47 points) transfer across models and keep accuracy?
6. Does the Bailey meta-analysis WOA (0.39) hold for LLM advisees, and does it vary with advisor-quality cues like in humans?
7. Does stated confidence ever predict robust holding under challenge for any model?
8. What do human replications show for Bahrami's similarity-of-sensitivity condition with groups larger than two?
9. Is there any LLM test of Kelly's total-evidence rule versus split-the-difference on real tasks?
10. Do impossible-statistics findings (Pradhan 2026) extend to claims without numbers (pure testimony)?

## Gap search results (evidence_d.jsonl, d01 to d21)
Search APIs (arXiv, Semantic Scholar, OpenAlex) were rate-limited and WebSearch was exhausted, so papers were found through the Hugging Face papers index and Europe PMC and then read as full PDF text.

1. Equal tokens, "change only on new evidence" rule, both flip rates: PARTLY CLOSED. No study tests that exact rule. d01 and d02 give both rates for generic brakes: CoT cuts wrong flips 63.9 to 36.5% but also corrections; reflection 63.9 to 41.2% and corrections 52.7 to 33.4%. d06 shows a model can have 0.15% compliance and 88% responsiveness, so the target is reachable. Equal-token cost not measured. Open for the specific rule.
2. Frontier models vs Sharma/Laban rates: MOSTLY CLOSED. d06 (GPT-5 56.8%, GPT-5.5 21.9%, Opus 5.5 0.79% invalid compliance), d08 (o3-mini 0.01 flips), d05 (Qwen3-32B think 12.0% vs 30.1%). Not a re-run of the exact "are you sure" protocol on closed models; protocols differ.
3. True peer vs weaker/stronger source, Mahmoodi weight-versus-optimal in LLMs: PARTLY CLOSED. d11 (source discernment near chance, popularity over reliability), d14, d16, d21. No LLM replication of Mahmoodi's measure found. OPEN for the exact measure.
4. Debate vs majority vote with strong reasoning models at equal tokens: OPEN. d09 repeats the small-model result (vanilla no better than vote); no strong reasoning model, equal-token study found.
5. Provenance prompting transfer: CLOSED for transfer, OPEN for accuracy cost. d12 gives a second independent source (reliability prompt, 13 models); d17 shows repetition defeats source preference.
6. Bailey WOA 0.39 for LLM advisees, quality cues: OPEN. No LLM weight-of-advice study found. d19 supports the human side (egocentric bias persists when adviser quality is told; N=89). Bailey 0.39 still unconfirmed from the primary.
7. Confidence predicting robust holding: CLOSED (negative). d03, d10: confidence does not rise when conforming and rises with opposition. Only calibrated, trained confidence helps in debate (d09).
8. Bahrami similarity condition with groups above two: PARTLY CLOSED. d18 (Navajas, groups of 5, N=5,180) shows interaction gains but does not manipulate sensitivity ratio; d20 is dyads. No direct test found.
9. LLM test of Kelly total evidence vs split-the-difference: OPEN. d14 (evidence integration, weaker vs stronger receivers) is the closest; no study tests Kelly's rule.
10. Impossible statistics extend to claims without numbers: PARTLY CLOSED. d13 (hearsay framing small effect) and d15 (coherent text raises false belief 93.0%). Not the same design as Pradhan; extension looks plausible, unproven.

Caveats: d19 and d20 are abstract-only. Author names are omitted where not read. Big-Big-SycoBench and several 2026 papers are single sources.
