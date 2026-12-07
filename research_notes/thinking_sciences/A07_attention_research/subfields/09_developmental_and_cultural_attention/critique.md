# Critique: A07.09 Developmental and cultural attention (neuroconstructivist accounts)

## Re-opened numbers (arXiv full text, this session)
Confirmed unchanged: c03 (overall p=0.1501, d=0.045; Exp4 p=0.917, d=-0.004; 3/8 models language-sensitive), c01 (AHS 5.35 and 5.01 vs 4.87, N=10 runs, 702 norm, Table shows p=0.000 so "p<.001" is fine), c07 (0.852 vs 0.567, t=13.981; 0.634 vs 0.297), c06 (17.5% to 59.2%, 2.5% to 20.8%), c09 (.926/.555 vs .976/.925; .376 vs .042; 37 constant wagers), c17 (beta=-3.6, p=0.055), b17 CLIMB (vanilla 75.48/65.34/70.47/68.30; combined 75.92/63.68/69.98/71.30), c25 Voyager (63 items in 160 iterations, 3.3x, 93% drop with random curriculum).

Corrections and clarifications:
1. c15/a20 Sabir: the "26.10%" in a20 is GPT4o-JP (balanced prompt) on COCO validation; the 1K-COCO GPT-4o English figure is 26.20 (c15). The +47 points (73.37 vs about 26) compares different image sets (Japanese 1K set vs COCO), so image set and language are confounded. The paper itself says the dataset also contributes.
2. c09: "37 always choose same wager" is the formal run; in the counterbalanced rerun 30 of 51 choose the same letter, and 21 of 36 constant wagerers are explained by label. So constant wagering mostly tracks response labels. Treat the wager claim as weak.
3. c09: the 27B+ Stroop gap (.043, CI -.031 to .142) has a wide interval, so "gap vanishes" is overstated; it is "not reliably nonzero" with n=9. The n-back excess stays (.351).
4. c25 Voyager: "15.3x" is the wooden-tool milestone speedup (stated "up to 15.3x"), not an average.
5. c03: Exp1 overall p is 0.1501 (not just 0.15); d=0.045 is small but positive.
6. c17: not significant at 0.05; do not state "curriculum hurts", state "no evidence it helps".

## Contradictions between sources
- c01 (LLMs holistic) versus c03 (no stable prompt-language effect): they test different things (baseline score vs language manipulation), but together they show the "culture" label is mostly model and task specific.
- c15 (language changes holistic share) versus c03 (language effect near zero): different modality and metric; the VLM result is confounded by image set.
- b21 (Rohde and Plaut: starting small failed) versus Elman 1993 (c27): original not opened.
- c09 (large gap vs humans) versus c07 (larger models resolve conflict better): consistent direction, but humans are near ceiling and models are not.

## Weak spots
- The core neuroconstructivist human studies (a07, a09, a10) are small samples (13, 18 to 99, 18 of 24 kept) and syndrome groups are heterogeneous; a10 dropped 6 of 24 FXS children.
- a07 and a10 could not be linked to an LLM mechanism; transfer to our agent is by analogy only (diagnose by component, trajectories not matched points).
- Several single-source claims (K03, K04, K11, K16, K17, K18).
- Many LLM results are single-prompt-format, temperature 0, one or two runs.

## Seen only in snippets (opened:false)
a01, a02, a03, a04 (Karmiloff-Smith and Scerif reviews), a14 and a15 (Rueda 2004, Fan 2002 ANT), a16 and a17 (Masuda-Nisbett 2001, Chua 2005), a22 (BabyLM 1 abstract), a23 (rationalist counter chapter), b21 (Rohde and Plaut), c27 (Elman 1993), c28. Their numbers were not verified.

## GAPS
1. Does an explicit component-diagnosis step (orient, filter, sustain, inhibit) before repairing an agent failure beat a generic "pay attention" prompt at equal tokens? (Decision-relevant: only transferable neuroconstructivist idea.)
2. Does instructing "name the target attribute first" close the Stroop word-capture gap in LLMs, and does it hold across model sizes (gap shrinks at 27B+)?
3. Does a retro-cue style re-focus step (re-read the question after the context) improve long-context accuracy at equal tokens, as Astle et al. found in children?
4. Does time-on-task decline (per-segment accuracy slope) predict agent failure better than mean accuracy, as in Shalev 2019?
5. Do exemplar curricula (simple-to-complex) in few-shot prompts help at all, given curricula fail in pretraining (BabyLM)?
6. Is the Western-focal versus East Asian-context gap in VLMs real once image set is held fixed?
7. Do the human FXS error patterns (repeat visits, distractor touches) have a counterpart in agent search loops, and does a visited-set guard fix them?
8. Are the unopened founding papers (Elman 1993, Rueda 2004, Masuda and Nisbett 2001) consistent with the numbers quoted second-hand?
9. Do automatic-curriculum gains (Voyager) survive when the baseline gets the same total tokens and an equally good task proposer?

## Gap search results
Evidence file: evidence_d.jsonl (d01 to d16). All arXiv papers were opened as full PDF text; PMC, PNAS and ScienceDirect were blocked, so founding human papers are abstract-only.

1. Component diagnosis vs generic "pay attention" at equal tokens: STAYED OPEN (partial). No study tests named components against a generic prompt. Related evidence (d10, d11): diagnosis quality is the bottleneck (GPT-4 own feedback 33.30% vs human 52.60%), and generic self-review without an oracle hurts (d11). New claim K19. Needs our own experiment.
2. "Name the target attribute first" for Stroop: OPEN. No paper found or opened; search budget exhausted. Needs own experiment.
3. Retro-cue / re-focus step: MOSTLY CLOSED. Prompt repetition wins 47 of 70 tests with 0 losses and no extra output tokens, but only when the model does not reason (5 wins, 1 loss, 22 neutral with reasoning) (d03). Re-reading gives about +1 to +5 points (d02). Position effects (d01). Note the cost is prompt tokens, not generated tokens. New claim K21.
4. Time-on-task slope as failure predictor: OPEN. Closest is d04 (unreliability, not slope across segments). Needs own experiment.
5. Exemplar curricula in few-shot prompts: CLOSED as mixed, leaning no effect. Three sources find no gain from easy-to-hard order (d06, d07, d09 shows no transferable order rule); ICCL (d08) finds +9% for instruction-tuned and -7.16% for base models. Training-time curricula also fail (d05). K07 updated.
6. VLM Western-focal gap with image set fixed: OPEN. Not re-examined; the confound noted above stands.
7. FXS-style repeat visits in agent loops and a visited-set guard: OPEN. No source found.
8. Founding papers vs second-hand numbers: PARTLY CLOSED. Masuda and Nisbett 2001 and Rueda 2005 abstracts match the earlier descriptions (direction only, no numbers). Elman 1993, Rueda 2004 and Rohde and Plaut stay unopened. K08 stays contested.
9. Voyager token-matched baseline: PARTLY CLOSED. Re-opened ablations (d12): -93% random curriculum, -73% without self-verification, but no equal-token baseline. OMNI (d13) is a second source, training-time. K11 raised to established with the caveat.

Still open for a new run with experiments: gaps 1, 2, 4, 7 (and 6).
