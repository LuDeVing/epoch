# Critique: E10.05 Reviews that map the field

Note: the task said critique.md and claims.jsonl already existed. Neither was in the folder, so both were written fresh in this run. evidence_a/b/c were kept unchanged. No evidence_d existed.

## Re-opened numbers (10 checked)
1. Maitlis and Christianson 2014: Crossref 2,327 citing works, 276 references. Confirmed.
2. Sandberg and Tsoukas 2015: Crossref 540 citations, 194 references. Confirmed. (b03 says 645 from Semantic Scholar; sources differ by database, not an error.)
3. Yuan et al. 2026: 72 responses, 9 (12.5%) kept uncertainty, 87.5% closed. Confirmed in abstract. 13/36 (36%) vs 7/36 (19%) first vs third person confirmed in full text.
4. Li, Naito, Shirado 2026 HiddenBench: 65 tasks, 15 LLMs, 30.1% vs 80.7%. Confirmed in abstract. Per-model protocol figures were not re-opened.
5. GLOSS: 87.93% / 66.19% vs RAG 29.31% / 52.85%. Confirmed in abstract.
6. Sensecape: 68.3 (SD 49.1) vs 22.8 (SD 7.7), t(11)=3.1, p=0.01. Confirmed in full text.
7. Selenite: 840.3 s (SD 102.7) vs 1319.3 s (SD 120.0); precision 98.8% vs 78.4%; recall 73.0% vs 30.4%. Confirmed in full text.
8. GigSense: time mean 264.08 s vs 862.5 s (evidence says 863; rounding). CORRECTION: time test is Mann-Whitney p = 0.002 (not previously recorded). Problems p=.01047, solutions p=.01379 confirmed. SUS 86.25 vs 20.41 confirmed.
9. Tang et al.: 34.4% documents only, 75.9% (E10), 84.2% (E11), best 89.4%. Confirmed in full text.
10. Mooney et al. (SciSense): 120K trajectories, +2.0% quality, 8 families, 8 stages from Pirolli and Card (2005). Confirmed in abstract. Alacam et al. (arXiv 2609.31046): 23 expert-labelled episodes, positive-bias finding confirmed in abstract (author list in a22 was "not verified"; c08 names Alacam et al.; use c08).

No number was found wrong. One recording gap (GigSense p-value) was filled.

## Contradictions and tensions
- Citation counts differ by source (Crossref 2,327; Semantic Scholar 2,143; Google Scholar 3,707 from a snippet). Use Crossref for comparability.
- Mooney et al. cite Pirolli and Card, not Maitlis and Christianson or Sandberg and Tsoukas. It is "sensemaking" by name only; it does not test either review.
- Structure helps in several studies (K07, K08, K11), but HiddenBench shows structure does not help when information is hidden unless the protocol forces sharing (K06). Structure is not a cure by itself.

## Weak spots
- Both target reviews have zero empirical content, so the whole LLM literature here is adjacent, not a test of them.
- Most human-facing LLM studies have N = 12 to 24, within-subject, with weak baselines (GigSense control SUS 20.41 looks like a handicapped control). No replications.
- Yuan et al. is 72 responses, qualitative coding, three vendors, no stated rater agreement in our notes.
- Alacam et al.: 23 episodes, kappa 0.22 to 0.51; very small.
- Mooney et al. is about training, not scaffolding; gain is 2.0%, judged by LLM plus 3 humans.
- Claims K03, K13 count one paper repeated across evidence lines as one source.

## Only seen in snippets or not opened
a02, a05, b01, b03, b04 (Brown, Colville and Pye 2015), b18, b20, b26, c13 (Klein et al. data-frame theory), c21, c22. The two target reviews themselves were read via Wikipedia, Warwick repository text and Crossref metadata, not the full Annals PDF.

## GAPS
1. Does a sensebreaking step (explicitly attack the current frame before answering) improve accuracy or calibration for an LLM at equal tokens? No study tests it (K04).
2. Does an explicit keep-two-readings guard reduce the 87.5% premature closure seen by Yuan et al., and does it cost accuracy on questions that do have an answer?
3. Do the 12 Maitlis and Christianson categories (triggers, cues, frames, emotion, identity, power, etc.) map to anything measurable in an LLM trace, or are they only labels?
4. Does staged sensemaking (foraging, then schema, then hypothesis, as in SciSense) help as a prompt-only scaffold, without the 120K-trajectory training?
5. Does a cluster-then-summarize workspace step (Tang et al.: 34.4% to 84.2%) transfer to non-summary tasks, and to other models than GPT-4?
6. Does the HiddenBench-style "ask what others may know" protocol work for a single agent simulating several roles inside one context?
7. Are the 2023 to 2024 tool studies (Sensecape, Selenite) replicable with larger N and a fair control?
8. Do reasoning modes reduce positive bias on self-assessment of partial work beyond the 23-episode study?
9. Which sensemaking review after 2015 (Brown, Colville and Pye 2015; Klein et al. 2007 data-frame theory) gives testable predictions rather than categories?

## Gap search results (gap searcher, 2026-12-07)
Evidence in evidence_d.jsonl (d01-d17; 11 opened, 6 snippet or absence checks). arXiv, Semantic Scholar and OpenAlex APIs were rate-limited, so 6 web searches plus direct PDF reads were used. No citation-graph queries were possible.

1. Sensebreaking step at equal tokens: PARTLY CLOSED by analogy, still open for frames. Adversarial find-the-bugs framing (d03) cut confident-wrong predictions on failing tasks 72% to 45% and made model agreement informative (13% to 38% of agreements correct). Not significant on AUROC (p=0.18, 0.09), 100 coding tasks, tokens not matched. In multi-agent Consilience (d06) the Challenge move had only a modest effect; evidence seeking and routing mattered more. Claim K16 added.
2. Keep-two-readings guard: OPEN, leaning negative. Prompted listing of interpretations gave full coverage 3.8 to 18.3 (thinking no better) and over-generates on unambiguous questions (d02). Consider-the-opposite as multiple choice helps on hard items but raised ECE for large models on easy ones (d01). Humans in the one empirical test also kept a single frame (d11). K15, K17 added.
3. Do the 12 categories map to anything measurable in a trace: OPEN. Only proxies found (Consilience state: uncertainty, disagreement, redundancy, premature consensus; d06). No study codes LLM traces by Maitlis and Christianson categories.
4. Prompt-only staged sensemaking: OPEN. SciSense gains come from training on 120K trajectories; baselines are zero/3-shot and No-Plan/Direct-Prompt, no stage ablation (d10). K07 annotated.
5. Cluster-then-summarize transfer: OPEN, weak support. DimInd (d09, N=23, within-subject vs ChatGPT) suggests structure-first helps literature review with humans steering. No second model or non-summary task for Tang et al. (d08).
6. Single agent simulating several roles with private facts: OPEN, untested (d17). Role-play in one context matches multi-agent when roles share facts (d07, e.g. GSM8K 92.9 vs 93.6; HotpotQA 68.4 vs 72.1). K18 added. HiddenBench claim K06 raised to established: HiddenBench v4 and Consilience (12 models, 0.83 vs 0.26) agree in direction (d05, d06).
7. Sensecape and Selenite replication: OPEN. None found (d15). K20 added.
8. Positive bias on self-assessment: PARTLY CLOSED beyond the 23-episode study. Agents predicted 61-77% success against true 22-35% (d03); self-verdict loop claimed improvement in 54 of 54 cycles, 56% had zero or negative delta; stronger judges did not close it, grounding did (d04). Thinking mode helps little on elicitation (d14, snippet only). K10 annotated, K21 added.
9. Post-2015 reviews with testable predictions: PARTLY CLOSED. Klein 2007 has one empirical test, human, 11 researchers, 44 tasks, all single-frame (d11); a 2025 design framework turns it into three functions with no evaluation (d12). No LLM test (d16). Brown, Colville and Pye 2015 still not opened. K19 added.

Corrections to earlier notes: none. In d-lines, author names were left as "not recorded" where the PDF was not read for them (2602.06948, 2505.02151).
