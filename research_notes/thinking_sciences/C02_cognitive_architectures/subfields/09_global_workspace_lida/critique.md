# Critique: C02.09 Global workspace, LIDA (cross-check)

Note: the task said an earlier critique.md and claims.jsonl existed. Neither was in the folder, so both were written fresh this run. evidence_a/b/c.jsonl were kept unchanged. No evidence_d.jsonl exists.

## Numbers re-opened against the saved source text (D:/research_scratch/C02.09)
Confirmed with no change:
1. Madl 2011: LIDA reaction-time agent mean 283 ms, n = 30 trials (a05, b20, c21).
2. Madl 2011 Table 1: humans n = 12; 95.5 (SD 16.0) / 81.4 (SD 14.6) half screen; 86.2 (12.5) / 70.7 (8.1) full screen (a06).
3. Gurnee 2026: eval-awareness 71% to 3%; blackmail 0/180 to 13/180 (7%) (b05, c03).
4. Gurnee 2026: dishonesty 0.25 to 0.07; ablation returns trained model to 0.22, base stays 0.25 (b06).
5. Gurnee 2026: two-hop swap 54% / 70% / 70%; coordinate swap 59% vs 88% top-5 (a20, c02).
6. Gurnee 2026: J-space occupancy plateau about 25 in the median case.
7. Rahbar 2026: steepness 113.1 vs 11.8 (9.6x), transformers 130.0 vs SSM 68.7, +89%, d = 0.52.
8. Chen 2026 audit: 18 of 25 modules inert; 61 frozen criteria; 0.028 to 1.000.
9. He and Wu 2026: 1,990 of 2,048 = 97.2% hybrid; 2,017 of 2,048 correct with broadcast zeroed; 4,096 cases.
10. Mamba/VLM: the "about 85% recovered by one-hop J@35" figure appears in 2611.26590.

Corrections and clarifications (no number was wrong):
- The "200 ms human" in a05/b20/c21 is a literature reference line (from the paper's ref. 92), not a measurement in that study. The "about 40 percent slower" is a derived figure (283/200 = 1.415).
- a19: the 25-concept plateau is the median; the paper says it varies across contexts. Do not quote 25 as a fixed capacity.
- The agent's Allport values (96/96, 84/84) are identical in both directions; humans differ by about 14 to 16 ms. Madl calls this a match; the paper's own table shows the agent does not reproduce the direction asymmetry. Claim K02 is marked contested for that reason.
- Not re-opened this session: Sibyl GAIA 34.55 (b17), CogniPair (b15), BIGMAS (b16/c13), LbMAS (c14), Goyal CATER (c18), Dossa (c20), Cogitate 256 participants (c24, secondary reports only), Dehaene 2003 (a17, 403).

## Independence problems
- Most 2026 LLM evidence (a18-a20, b01-b07, c01-c05) is ONE paper (Gurnee et al., Anthropic). Only the Mamba (Wang and Reid) and VLM (Huang and Wang) papers extend it, and they reuse its lens. So "single-source" is the honest label for the headline numbers.
- Rahbar (a22/b09/c06), He and Wu (a21/b10/c07), Chen (b12/c12) are each one source repeated across agents. The same holds for Madl 2011 (a04-a07, b20, c21).
- Chen 2026 plus its second-repo replication (b13) are by the same group: counted as 2, but not fully independent.

## Contradictions between sources
- Workspace multi-agent gains are not consistent: BIGMAS and Sibyl and CogniPair report gains; LbMAS on Llama was worse than CoT (58.4 vs 62.2); the audit found most "workspace" modules inert; He and Wu found a workspace model that ignored its broadcast. None controls for tokens.
- Gurnee shows verbalised content steers behaviour, but "Says Left, Reaches Right" (c10) shows lens edits changed plans in 88% and redirected 0 of 35 reaches.
- Gurnee itself says no encapsulated modules and no recurrent ignition (b08), which is at odds with LIDA's multi-cycle broadcast; Rahbar's "ignition" is a probe-accuracy slope, not a neural ignition.
- Cogitate (c24) challenges prefrontal broadcast claims in GNWT; LIDA/Baars cite brain timing from small older studies.

## Weak spots
- LIDA itself has no benchmark scores in this evidence: timing fits on two toy tasks (n = 30, n = 12 human), blink and cue tasks reproduced qualitatively without per-lag numbers (a08).
- No study here tests a broadcast-cycle scaffold against a plain prompt at equal tokens.
- Baars 1988 and Allport 1968 were not opened (a15, a16 false).
- Probe-based and lens-based results need model internals, which our scaffold cannot use.
- Gurnee's workspace layer boundary was set post hoc (b08).

## Seen only in snippets or secondary reports
a15, a16, a17, a24, a25, a26, c24 (opened:false).

## GAPS (most decision-relevant first)
1. Does a serial select-and-broadcast loop (one winning item per cycle, as in LIDA) beat free-form chain-of-thought or best-of-N at equal tokens on reasoning benchmarks? No such matched test was found.
2. Which published workspace multi-agent systems (BIGMAS, LbMAS, Sibyl, CogniPair) keep their gains when token budget, calls and model are matched to a single-agent baseline?
3. Does a capacity cap on a visible scratchpad (tens of items, 1-4 focal items) help or hurt LLM accuracy? Any ablation of scratchpad size?
4. Is the ablate-and-transplant audit (He and Wu; Chen) applicable to prompt-level scaffolds, and what fraction of common scaffold stages (plan, critique, memory) turn out inert?
5. Do Gurnee J-space results replicate outside Anthropic models and by independent groups on open-weight models (Llama, Qwen), and does the 25-concept capacity hold?
6. Does the interrupt-and-reflect probe (b06) work at inference time as a scaffold step without training, and what is its token cost?
7. What does the LIDA learning literature (Kugele and Franklin 2021) say about gating memory writes by broadcast, and has any LLM agent tested broadcast-gated memory against write-everything?
8. What are the actual results of the Cogitate adversarial test for GNWT (primary text, not secondary reports), and does anything replicate prefrontal ignition?
9. Are there LLM tests of attention-codelet style coalition competition (salience-based selection among candidate thoughts) versus simple scoring or voting?

## Gap search results (evidence_d.jsonl, d01-d20)
Search note: the arXiv, Semantic Scholar and OpenAlex APIs returned 429 (rate limit), so 6 WebSearch calls plus PDF downloads from arxiv.org were used. Opened: d01-d08, d10-d17. Snippet only: d09, d18, d19.

1. CLOSED in the general case, OPEN for LIDA specifically. At equal thinking tokens a single agent matches or beats five multi-agent designs on multi-hop QA (Tran and Kiela, d01). The PACE audit of 9 studies agrees (d03). A counter-study finds debate and mixture-of-agents win at equal compute (d06). No test of a LIDA-style one-winner-per-cycle loop exists (claim K18).
2. PARTLY CLOSED. Audits show most multi-agent gains vanish at matched compute (d03, d04, d05), but none of BIGMAS, LbMAS, Sibyl, CogniPair was re-tested. Still open for those four.
3. OPEN. No scratchpad-size ablation found in the searches made; no search was left to dig further.
4. PARTLY CLOSED. Ablation studies (d16, d17, d19) show small or interacting effects, but no paper reports a fraction of inert prompt-level stages. Use pairwise ablation.
5. PARTLY CLOSED. Independent replication on Qwen 3.6 27B (d14) and Qwen/Gemma (d15): reading content replicates, causal steering is weak, capacity of 25 untested. Llama and Qwen GitHub repos exist (seen only in a search summary, not opened).
6. OPEN. Nothing new on inference-time interrupt-and-reflect without training or its token cost.
7. CLOSED for theory (d10, d11: broadcast gates all LIDA learning, with profligate learning and decay). PARTLY CLOSED for LLM tests: write-time salience gating beats store-everything (d12, d13), but none gates by broadcast competition.
8. CLOSED. Primary Nature text read (d07, d08): no prefrontal onset-plus-offset ignition in 655 electrodes; orientation not decoded in PFC. A 2026 reanalysis disputes this (d09, not opened).
9. OPEN. Only write-gating and routing papers found; no test of coalition competition among candidate thoughts against scoring or voting.
