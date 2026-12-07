# Critique: E15.05 Mentorship and success (cross-check)

## Corrections and re-opened numbers (this session)
Re-opened full text (Europe PMC XML for Ma 2020 and Li 2019; arXiv PDFs for Xing 2024 and GUIDE). Confirmed:
- Ma 2020: 37,157 mentors/proteges, 1,167,518 papers; 5.2/4.4/1.8x (sample I); 5.7/4.3/2.0x (sample II); regression 2.1x prize, 1.4x NAS, 1.5x superstar; first-job split 5.1/64.5/30.4 vs 5.3/64.8/29.9, P=0.889; lab size P=0.286; Mensa P=0.449; early yearly citations 37 vs 28 until about 10 years; coauthor share coef -3.087/-3.097/-6.953; topic dissimilarity 1.900/3.020/2.810.
- Li 2019: 22,601 researchers, 24.8% baseline, matched pairs 468/1,443/1,602/1,362.
- Xing 2024: 60/61/56% beat mentor in neither topic type; 37% secondary only (chemistry); 2/2/5% both; 500,000+ pairs.
- GUIDE: 72.0/51.3/48.3 vs DeepSeek-R1 69.3/50.2/47.2; human NeurIPS 73.4% acc, F1 48.4.
No numeric corrections were needed. Note: a03 gave the superstar regression figure truncated; paper says 1.5x.

## Contradictions and tensions
- Raw ratios (5.2x) vs regression (2.1x): a 2.5x gap. Cite 2.1x.
- Ma 2020 says prizewinner mentors help; Xing 2022 finds mentees of big groups and productive mentors survive less. Different outcomes (retention vs prize), not a direct conflict; both consistent with attention dilution.
- b20 reports Mentigo p=0.051 for goal clarity (not significant) while c01 reports d=0.944 for knowledge. Use c01 with n=12 caveat.
- Xing 2024 shares an author with Ma 2020, so it is not an independent replication. Only Rosenfeld 2022 (computer science) is semi-independent, and it uses a different independence measure.

## Weak spots
- Core effect is one observational design; selection by unmeasured traits (mentor choosing proteges, proteges choosing mentors) cannot be excluded. No randomized evidence exists.
- Mentor prize is a noisy, concentrated outcome (Ma and Uzzi 2018 show elite clustering), so prizewinner status may proxy for network access, not teaching.
- All agent-analogue results (advisor models, METIS, MentorCollab) are 2025-2026 preprints; I did not audit them beyond GUIDE. METIS and many advisor results are LLM-judged or on specific benchmarks.
- LLM studies measure advice from a stronger model, not the independence mechanism. The link to the human finding is by analogy.
- The AlShebli 2020 paper is retracted; keep only as a warning about the coauthorship proxy.

## Seen only in snippets or not opened
- Zuckerman 1977 (book) via secondary quote only (a08).
- c13 (LLM technological-impact paper): only title and abstract start; c14, c15 from search summaries.
- Ma 2020 SI robustness checks not opened. I could not re-open Malmgren 2010, Lienard 2018, Sekara 2018, AlShebli, METIS, Mentigo this session (API rate limits); their numbers rest on earlier-session reading.

## GAPS
1. Is there any causal or quasi-experimental test of mentor effects (random assignment, advisor death or move, lottery allocation) that separates selection from teaching?
2. Does the independence-predicts-success pattern survive for outcomes beyond citations and prizes (novelty, disruption, replication) and in non-STEM fields?
3. At equal tokens, does an LLM that diverges from a stronger model's hint outperform one that copies it, and what is the best divergence level (inverted-U as in Xing 2024)?
4. Do trained advisor models (Asawa 2026, AdviSD, hindsight advisors) beat the same compute spent on self-critique or best-of-N, and do the gains replicate outside the authors' benchmarks?
5. What was the audited effect of METIS and Mentigo against human-rated or outcome-based measures rather than LLM judges or n=12?
6. Does a coach help weaker models more than strong ones (Li 2019 prestige pattern), measured across model size at fixed tokens?
7. How much of the mentor effect is attention per student (Ma coef -0.298, Xing 2022 survival) and does the agent analogue hold when one advisor serves many items?
8. Can LLMs predict which research ideas will succeed better than chance without fine-tuning (Wen 2025 says prompting is near chance), and does a retrieval-based version work?
9. Are there independent (non-Uzzi, non-Ma) replications of Ma 2020 in other databases such as Math Genealogy or OpenAlex pairs?
10. Do bias findings (identity words in LLM mentor advice, Luo 2024) change advice quality or only wording?

## Gap search results
Sources opened this session are in evidence_d.jsonl (d01-d21). Several APIs (Semantic Scholar, OpenAlex, arXiv export) were rate-limited and WebSearch was out of budget, so discovery used arXiv web search and Crossref; Waldinger, Azoulay, Waldinger 2012 and Chang and Fu were read on abstract pages only.

1. Causal test of mentor effects: PARTLY CLOSED. Quasi-experiments exist for advisor quality (Waldinger 2010: +13 points top-journal dissertation, +10 full professor, +16 positive citations per SD; Azoulay 2010: 5-8% decline after 112 star deaths; Waldinger 2012 finds no peer effect). None tests prize-winner mentors or independence. See K22, K23, K21.
2. Independence beyond citations and prizes / non-STEM: STILL OPEN. Hong 2026 adds a disruption outcome for advisor career stage (not independence). Xing 2024 states STEM-only, citation-only limits. No humanities or social-science test found.
3. Diverge vs copy at equal tokens: PARTLY CLOSED. Chen 2025 shows hint copying is the default; MentorCollab shows sparse verified adoption beats heavy intervention. No direct equal-token inverted-U measurement. K25, K26.
4. Trained advisor vs self-critique or best-of-N: PARTLY CLOSED. Trained advisor beats GEPA (76.8 vs 58.4) and untrained advisors can hurt (64.8 to 52.0); Huang 2024 gives the self-critique baseline. No equal-token best-of-N arm and no outside-author replication. K12, K27.
5. METIS and Mentigo audits: STILL OPEN. METIS human data is a 50-person survey without control; Mentigo n=12. K29.
6. Weaker vs stronger models: LARGELY CLOSED in direction. MentorCollab shows gain inverse to generator ability; Asawa shows GPT-5 gain 46.2 to 47.8 vs GPT-4o mini 33.1 to 45.8. Not a controlled size sweep at fixed tokens. K26.
7. Attention per student and one advisor serving many items: PARTLY CLOSED by analogy. ARIA and Drift Monitor show consulting less, but on trigger, matches or beats consulting always. No test of an advisor shared across many items under load. K28.
8. Predicting idea success without fine-tuning: CLOSED (no). Wen 2025: prompting and retrieval stay near 51.9%; fine-tuning 77%. K16.
9. Independent replications of Ma 2020: STILL OPEN. Hong 2026 and Zeng 2026 use other databases but test other variables. Nothing found in Math Genealogy that replicates the prize-mentor effect. K05.
10. Bias in advice quality: STILL OPEN. Luo 2024 is 3 profiles and 2 raters; wording only. K29.

New claims K22-K29 added; K05, K12, K14, K16, K18, K20, K21 updated.
