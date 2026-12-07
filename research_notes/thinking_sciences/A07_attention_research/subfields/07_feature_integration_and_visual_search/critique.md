# Critique: A07.07 Feature integration and visual search (cross-check)

## Re-checked numbers (sources re-opened this session)
Treisman and Gelade 1980 (PDF, pdftotext): conjunction slopes 28.7 (present) and 67.1 (absent) ms/item, ratio 0.43; feature slopes 3.1 and 25.1; scan rate about 60 ms (62 in a later passage); identity at 80% needs 414 ms for conjunctions. All confirmed.
Wick 2026 (arXiv 2606.25066v1): Sonnet 4.6 thinking 2.76 (CI 2.10-3.41); GPT-5.5 4.98 (3.91-6.06); Opus 4.8 0.90 (0.34-1.46); absent 2.94 and 0.07; r=0.73 for GPT-5.5; human 25.7 vs 9.2 (2.8x); GPT-4o 0.50 and o4-mini 0.54 at 32 items; T-vs-L slope 12.5 (10.0-15.0), 80 to 422 tokens; 75,910 human trials. All confirmed.
Campbell/Joshi 2024 (arXiv 2411.00238v2): pop-out perfect and invariant; conjunction 90% at 5 objects, falling with more; 1000 images per set; 4-50 distractors. Confirmed.

## Corrections
1. a02 calls 473 vs 500 ms "intercepts". In the paper these are the mean RTs at display size 1 (positive). The regression intercepts in the table are 398 (conjunction positive), 397 (negative), 448 (feature positive), 514 (feature negative). Use the table values for intercepts.
2. a01 limits says later work shows shallower conjunction slopes "see a09". The evidence is in b05 (Wolfe 1989: 7.5 present) and b08/b09 (Wolfe 2010: about 10). Pointer fixed here.
3. a25, b23, c09, c28 and a26/c11 are the same paper (Campbell, Joshi et al. 2024). They count as ONE independent source. Same for a20-a24, b17-b20, c01-c08, c27 (all Wick 2026). Claim source counts follow this.
4. b05 and b07 numbers (Wolfe 1989 and Ward and McClelland 1989) were not re-opened here; they were opened by the earlier agent.

## Contradictions between sources
- Serial vs graded: 1980 says 28.7/67.1 and serial self-terminating. Wolfe 1989 finds 5-12 ms/item on near-identical stimuli; Ward and McClelland reject the self-terminating model with a two-target test. Guided Search treats it as graded guidance.
- Memory: FIT assumes no revisits; Horowitz and Wolfe 1998 found no change when displays were re-drawn, so memory is probably weak.
- Humans spend more to confirm absence; models spend more on present trials (Wick). The token proxy may not be comparable to reaction time.
- Decomposition helps Claude Sonnet but not Gemini Ultra (Campbell). Not a general fix.
- CNN studies (Poder) say no pop-out; Gupta 2021 says guided CNNs reproduce asymmetry direction. Different architectures and tasks.
- VLM tests: reasoning tokens flat on feature search (Wick), accuracy flat (Campbell), but Burden finds GPT-4o small circles fall to 43%: pop-out is not guaranteed.

## Weak spots
- The whole LLM-as-human-search story rests on one 2026 preprint (Wick) with reasoning tokens as an RT proxy; adaptive models (Opus 4.8) decline to deliberate, so the proxy breaks.
- Nothing tests ARC grids directly. All stimuli are coloured sprites or scenes. Transfer to text grids is by analogy only.
- The Campbell 2024 numbers are accuracy with 4 older models; no 2025-26 replication beyond Wick and Budny.
- Wick's absent/present ratio comparison uses wide, overlapping CIs for some models.
- Original FIT used 6 subjects; effect sizes are large but sample is tiny.

## Only seen in snippets or abstracts
b14 (Hulleman and Olivers 2017), b15 (Palmer et al. 2000), b16 (Kristjansson and Egeth 2020), a28 (Jain 2025: abstract and intro only). Claims K23 and K21 rely on them lightly; K23 is marked contested.

## GAPS
1. Does an LLM agent on ARC-style text grids show a feature vs conjunction effort difference (tokens and accuracy per added cell), with the same models and equal budgets as Wick used?
2. Does forcing an explicit serial listing of cells or objects (O1 serialise) beat holistic answering on conjunction-type ARC items, and does it fail on overlapping or adjacent objects?
3. Does cropping or sub-grid zoom as text help ARC accuracy at equal tokens, and at what grid size does it start to pay?
4. Do frontier agents under-check before saying "no such object" (the prevalence and quitting rule in GS6), and does a minimum check budget fix it?
5. How do 2025-26 reasoning models do on the original T&G design with accuracy only, when thinking is disabled vs enabled (to separate effort from competence)?
6. Is decomposition into separate views model-dependent (Sonnet helps, Gemini does not)? Test on the current model family.
7. Do relational searches (ARC rules, slope about 85 ms in CASPER terms) cost much more than colour-shape conjunctions in agent tokens?
8. Does a stored library of rule templates (hybrid search) keep retrieval cost flat as it grows from 5 to 100 items?
9. Is there any independent replication of Wick 2026 or a human-vs-LLM study with matched stimuli outside the Wolfe 2010 benchmark?
10. Does distractor similarity (Duncan and Humphreys) modulate agent effort on near-identical colours in ARC grids?

## Gap search results (evidence_d.jsonl, d01-d15)
Search limits: 6 web searches used; arXiv API, Semantic Scholar and OpenAlex returned HTTP 429 at the time, so coverage is partial. A "no study found" is not proof of absence.

1. OPEN. No study gives an LLM text ARC grids with feature vs conjunction targets and measures tokens and accuracy per added cell (d15). Nearest: KAAR grid-size bins (d08), only confounded with rule difficulty. Needs our own harness.
2. PARTLY CLOSED. Object-list serialisation nearly doubled GPT-4 on simple ARC (13 to 23 of 50; 81 to 97 of 400) and removed the horizontal vs vertical gap (d06). The tool used a task-tuned abstraction, and touching or overlapping objects were not tested. Row-only vs column-only text biases are measured (d07). New claims K29, K30.
3. OPEN for ARC. Only natural-image crop data: +9 points with oracle crops (d12), large gains on single small objects, not general (d13). No ARC sub-grid test and no break-even grid size. K34.
4. PARTLY CLOSED. Failures are miss-dominated (d05) and light MLLMs show extreme, condition-dependent present/absent biases (d01, d02). No minimum-check-budget test found. K27 note.
5. CLOSED for one family. Sonnet 4.6 standard 0.90 vs thinking 0.98 on conjunction at 32 items, feature perfect everywhere (d04); cells are only 25 trials. K33.
6. OPEN. No newer decomposition test found (d14). K35 contested.
7. OPEN. No agent-token study of relational vs colour-shape conjunctions found (d15). K26 unchanged.
8. CLOSED (negative). In-prompt skill selection falls from above 90% at 20 skills to about 20% at 200; confusable skills worse (d09). The human hybrid-search flatness does not transfer to flat prompting (d10). K28 now contested.
9. CLOSED. An independent human plus MLLM study exists: Delft 2026, humans n=1,250, rho 0.91 and 0.82 (d01), plus Burden 2025 (d03). Both use older or light models. Wick still has no replication of the token-effort measure. K32.
10. PARTLY CLOSED. Heterogeneous distractors hurt MLLMs more than humans (d02); conflicting visual distractors lower accuracy without more reasoning tokens (d11). Not tested on near-identical colours in ARC grids.

Note on sources: d13 crop-vs-reference claim comes in part from a search summary; d10 and d14, d15 are not opened sources (marked opened:false).
