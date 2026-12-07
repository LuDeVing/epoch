# Critique: A15.07 Cross-language domains

## Re-checks done (primary text re-opened this pass)
1. Babel paper (arXiv 2506.16151): confirmed 91.0 En vs 91.2 Zh (Qwen1.5-1.8B), Llama-3.2-3B 27.0 En vs 56.8 Zh, 400 samples (50 per condition). CORRECTION: reversed/paraphrased Chinese is 76.5% in the text but 76.8 in the appendix table. Evidence lines a32 and b19 disagree with each other on this; the 0.3 gap is in the paper itself. Cite as "about 76.5-76.8".
2. Abdou et al. 2021 (arXiv 2109.06129): confirmed 330 Munsell chips, 51 term annotations per chip, fastText baseline Kendall tau 0.23. Line a28 says "18 colour terms" and c01 adds tau 0.19-0.26; consistent.
3. Winawer 2007 and Roberts 2015 numbers (a04, a05, b05): re-open FAILED this pass (the pages I fetched were the wrong article or not machine readable). These stay as read in the earlier run; treat as not re-verified.
4. Not re-checked: Boroditsky 2001, Samuel 2019, Cibelli 2016, Fuhrman 2011, Gordon 2004, Mihaylov 2024, McCarthy 2019 (time and API limits). Only 2 of 10 targeted numbers were confirmed.

## Contradictions between sources
- Chen 2007 replication count: 3 vs 4 vs 6 attempts depending on source (b15, b17, a17, a18). January and Kako had six; Chen four. Not one pooled number.
- Samuel 2019: 32% support with the largest study, 38% without it (b08). Percentages are shares of samples, not effect sizes.
- Roberts 2015: effect size matches the original (0.453 vs 0.458) yet significance disappears under strict controls (p=0.066). Both statements are true; do not quote only one.
- a03/a02 rely on Wikipedia for Berlin-Kay (20 languages directly, 78 via translation).

## Weak spots
- Many human-study lines say "sample not in abstract" (a19, a20, a23, a24, a25). The 1954-2008 core has no effect sizes beyond Winawer and Boroditsky.
- a01, a02 are Wikipedia summaries; originals never opened.
- All LLM studies on colour are correlational probes; none tests whether the language effect changes agent answers.
- Babel result rests on 50 samples per cell and small models; non-monotonic at 32B.
- No study found on numeral classifiers, Piraha-style number or Guugu Yimithirr frames in LLMs (c25: 0 hits).
- c20-c26 were seen only in snippets or not opened.

## Seen only in snippets or unopened
a08, b15, b16, b17, b26, b27, c20-c26.

## Bottom line for the agent
Background only. The only claim worth a test is that prompt-language and explicit frame statements change accuracy at small scale (K12, K14). Most human effects are small, conditional, or failed replication.

## GAPS
1. Does answer accuracy differ by prompt language at equal tokens in frontier models (not 1.8B-3B), on reversed or paraphrased reasoning chains?
2. Do explicit frame-of-reference statements raise spatial accuracy in current VLMs/LLMs (COMFORT, SpatialText numbers per model)?
3. What are the exact sample sizes and effect sizes in Winawer 2007, Boroditsky 2001 and Samuel 2019 originals (re-open full text)?
4. Has anyone replicated Russian blues with N above 100 and preregistration?
5. Are there LLM studies on time-metaphor (vertical vs horizontal) or future-tense saving effects?
6. Do LLMs show Piraha-like approximate-number behaviour or numeral-classifier effects (c25 found none)?
7. Does verbal interference have an LLM analogue (forced verbalisation lowering perceptual-type task accuracy)?
8. How large is the Mandarin time-metaphor effect in the Fuhrman 2011 and Hendricks 2017 full texts, with N?
9. Do multilingual feature-sharing results (Brinkmann 2025) predict cross-language accuracy gaps?
10. Primary-source counts for Berlin-Kay 1969 and WCS (original, not Wikipedia).

## Gap search results
Evidence is in evidence_d.jsonl (d01-d19). Claims K03-K06, K10, K13-K15 updated; K17-K22 added.

1. Frontier prompt-language accuracy (reversed/paraphrased chains): PARTLY CLOSED. No frontier test of the Babel design was found. MMLU-ProX (d04) shows Qwen3-235B-Think at 80.7 English, 70.8 Swahili, 36.9 Wolof; the gap is a resource gap and shrinks with reasoning mode. Still open: reversed-chain accuracy at 14B+ beyond Babel.
2. Explicit frame statements: CLOSED, negative. COMFORT (d01) shows no gain: GPT-4o 53.4 intrinsic and 49.1 addressee when told the frame, versus 78.3 egocentric. K15 reworded; the S1 idea is unsupported. SpatialText per-model numbers were not found.
3. Originals (Winawer, Boroditsky, Samuel): PARTLY CLOSED. Winawer (d06, N=21 per group) and Boroditsky 2001 Exp 1-3 (d07, d08: N 26+20, 25, 70) re-read. Samuel 2019 could not be opened (d17); counts stay unverified. Winawer text has no visual-field test, so the "right visual field" statement in K03 is unsupported by that paper.
4. Preregistered Russian blues N>100: CLOSED, none found. Martinovic 2020 (d12) and the 2026 PNAS EEG work (d11, N 27/36/25, one preregistered) weaken the effect; Italian blues preprint is null. K04 now contested.
5. LLM time-metaphor or future-tense studies: HALF CLOSED. Goli et al. (d14) tests future-tense with 22 languages; no space-time metaphor LLM study found (d19 is only a year-similarity paper).
6. Piraha or numeral classifiers in LLMs: OPEN. Search-negative again (d16, snippets only).
7. Verbal interference analogue: CLOSED, yes. Liu et al. 2025 (d15): chain of thought drops GPT-4o from 87.5 to 64.4 (artificial grammar) and 64.0 to 51.2 (face recognition); no harm on logic or spatial tasks. New K17.
8. Fuhrman 2011: CLOSED. d09 (N 59 + 75; vertical interaction F(1,128)=4.01, p<.05) and d10 (377 in Exp 2). Hendricks 2017 not found; open.
9. Brinkmann feature sharing vs accuracy gaps: OPEN. Paper reports up to 50% overlap and ablation to 64% / 61% but no accuracy-gap link (d03).
10. Berlin-Kay 1969 / WCS primary counts: OPEN, not attempted this pass (time and tool limits).

Caveats: several fetches went through a summarising tool (Winawer, MMLU-ProX table, Martinovic 2026). Treat their numbers as read but not independently re-checked against the PDF.
