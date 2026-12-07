# Critique: A16.07 Enactivism (cross-check)

## Corrections and confirmations (sources re-opened this session)
Re-opened the full PDFs and checked the numbers.
- ReAct (arXiv 2210.03629): +34% ALFWorld and +10% WebShop absolute success. Confirmed (b23, c09).
- Voyager (arXiv 2305.16291): 3.3x items, 2.3x distance, up to 15.3x faster milestones; random curriculum -93%, no self-verification -73%. Confirmed (b24, c07, c08).
- EmbodiedBench (arXiv 2502.09560): GPT-4o 28.9% manipulation, 57.7% navigation; Claude-3.5-Sonnet 64.0% ALFRED, 68.0% Habitat; navigation 57.7 to 17.4% without vision; Habitat 96 to 58% (Claude) and 86 to 64% (GPT-4o) long-horizon; removing environment feedback -10 (GPT-4o) and -8 (Claude); 0-shot about 40%. All confirmed (c01-c04).
- Embodied Agent Interface (arXiv 2410.07166): replanning 47.0 to 59.0% task success, 53.0 to 63.0% execution success, additional-step errors 0.0 to 3.0%; o1-preview 74.9% vs 64.2%. Confirmed (c05, c06).
- ENACT (arXiv 2511.20937): 8,972 QAs, Krippendorff alpha 0.83, human accuracy 92.05-97.74 across horizons, real-video forward task accuracy 73.33/50.00/33.33/13.33/8.33/3.33/0/0. Confirmed (b16, b17).
- Wording fix: b26 says young pedestrians "all noticed" in Exp 1. Correct reading: 7 of 15 pedestrians noticed, and all noticers were student age (b08 is right, b26 is loose). Exp 2 (construction-worker swap): 4 of 12.
- Wording fix: a22 says human ceiling "above r = 0.9"; c10 gives about 0.97 (exp 1) and 0.91 (exp 2). Consistent; use c10's figures.

NOT re-opened (could not verify): Morey 2022 ACE numbers (b05, taken as read in the first pass), Xu et al. 2025 statistics (a21, b14, b15), Chlapanis 2026 (a22, c10-c12), Held and Hein (a07, b13), Bompas/Richters (a08, a09), Philipona (b10), Winter 2022 meta-analysis (b06, abstract only).

## Contradictions between sources
- Embodiment support: SEP calls behavioural evidence "far from conclusive" and the ACE "not reproducible" (b03, b05), but a 212-experiment neuroimaging meta-analysis shows same-modality activation (b04) and a post-Morey study finds partial ACEs (b07). Both can hold: the brain-region result does not need the behavioural priming effect.
- Embodiment in LLMs: Xu et al. (b14, b15) and the Grounding Gap (c10) say text-only LLMs diverge from humans on sensorimotor content, but c11 shows named-dimension ratings reach r=0.76, and Lyre (b21) argues grounding is gradual. The gap may be about spontaneous use, not missing information.
- Enactive verdict on LLMs: position papers (a19, c16) say no autonomy; Froese (c22, unread) says LLMs may be a new kind of sense-maker. No data decides this.
- Vision: EmbodiedBench shows vision is essential for low-level control and irrelevant or harmful for high-level tasks (c02). This cuts against a blanket "situated input always helps" claim.

## Weak spots
- Independence is thin. Xu et al. appears as a21, b14, b15, c13, c14; Rafiee and Sutton as a19, a23, a25, b22, c18; ReAct as b23 and c09; Voyager as b24 and c07. These are counted as single sources in the claims.
- The three strands are theory; the sensorimotor strand's evidence is old, small-N and reinterpreted post hoc.
- All agent-side "enactive" results (ReAct, Voyager, EmbodiedBench) were not designed to test enactivism. Calling them enactive tests is our reading.
- ENACT's inverse-over-forward interpretation (b19) is the authors' guess; no ablation separates language retrospection from other causes.
- No direct prompt-versus-prompt test of an enactive prediction on an LLM was found (c26); search was limited by API rate limits.

## Only seen in snippets or abstracts
a08, a09 (403 pages), b06, b10, b11, b12, b13, b25, b27, b29, c20, c21, c22, c25.

## GAPS
1. At equal tokens, does an LLM that chooses its own probes (self-directed information gathering) beat one that reads the same observations passively? No study found; this is the only direct enactive test and it is decision-relevant for O2/O4.
2. How much of ReAct's and Voyager's gain is the act-observe loop itself versus extra tokens, in-context examples and memory? Need token-matched ablations.
3. Does a predict-then-act step (forward prediction before acting) close the ENACT forward/inverse gap or raise accuracy at long horizons?
4. Does a compact state summary or memory stop the long-horizon collapse (ENACT 73% to 0%, EB-Habitat 96 to 58%)?
5. What is the exact Morey 2022 and Winter 2022 evidence (k, g, per-lab spread), and does any embodied-priming effect survive that could matter for prompting?
6. Are the Xu et al. 2025 results replicated on newer models (2025-2026), and does the sensorimotor gap shrink with multimodal training?
7. Can "action-perception coupling" be measured operationally (Rafiee and Sutton open question), for example as the share of answer changes caused by self-chosen observations?
8. Is the extra replanning cost (additional-step errors 0 to 3%) outweighed by the gain across other benchmarks beyond BEHAVIOR?
9. Original numbers for Held and Hein 1963, Bompas/Richters, and Philipona 2006 were not read; do they matter for any agent claim? (Probably low priority.)
10. Does Froese's "novel sense-maker" argument or Barandiaran's agency criteria give any testable property of an LLM scaffold?

## Gap search results
Evidence is in evidence_d.jsonl (d01-d18); claims K08, K12, K16, K17, K19, K23 updated and K25-K32 added.

1. Self-directed probing vs passive at equal tokens: PARTLY CLOSED. Direct matched-budget tests now exist (d01, d02, d03) and disagree: LLMs choosing their own probes did worse than oracle examples in text function induction (GPT5.4 single-turn 0.82, passive 0.78, active lower), but vision-language agents gained from choosing views (GPT-5 View Hallucination 39.9 to 68.1%; 30 random views add noise). Both agree models stop early. No test on a pure reasoning task at strictly equal tokens.
2. ReAct and Voyager loop vs extras: CLOSED for ReAct (d05, d06). Act-only already includes the loop (ALFWorld 45 vs 71); a replication ties the gain to exemplar similarity. Voyager token-matched ablation NOT found: OPEN.
3. Predict-then-act vs ENACT gap: PARTLY CLOSED. Small gains elsewhere (d02, d04, d07, d08, d09), unreliable without confidence gating. Nobody tested it on ENACT: OPEN for that benchmark.
4. Long-horizon collapse and memory: PARTLY CLOSED. HiAgent and masking results (d10, d11) show compact context helps or is as good as summaries, but no ENACT or EB-Habitat test.
5. Morey and Winter: Morey CLOSED (d12; correction: d=0.0036 native, -0.019 non-native only). Winter k, g and per-lab spread OPEN (abstract only, d13). No embodied priming effect found that would matter for prompting.
6. Xu et al. on newer models: CLOSED in direction (d14): gap largely gone for frontier LLMs in a preprint using rating prompts; peer review pending. Multimodality not required.
7. Measuring coupling: CLOSED as a workable proposal (d16): flip rate, insufficient-to-sufficient evidence rate, early-stop rate; needs evidence labels.
8. Replanning cost vs gain beyond BEHAVIOR: PARTLY CLOSED (d07, d08, d09 show gains of 1 to 4 points across web, ALFWorld, ScienceWorld; added-step costs not measured there).
9. Held and Hein, Bompas/Richters, Philipona originals: OPEN (d18, low priority).
10. Froese and Barandiaran testable properties: OPEN (d18). Only the K22 criteria stand.

Caution: d02 and d04 come from one author team on one benchmark; d14 is a preprint.
