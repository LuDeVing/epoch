# Critique: E02.08 Probability language (cross-check)

Note: the earlier run's critique.md and claims.jsonl were not on disk; both were rebuilt here from evidence_a/b/c (85 lines). No evidence_d.jsonl existed.

## Numbers re-opened against the saved source text (10 checks)
1. Kent 1964: 65:35 odds; board range 20:80 to 80:20; 93% give or take 6 table. Confirmed.
2. Heuer 1999: 23 NATO officers, consensus only on "better than even". Confirmed.
3. Wintle 2019: 924 of 4,122 (22%); cells 236/225/231/232; best estimate in range 59/65/64/82%; table 47% and tooltip 46% opened; numeracy r=.25, age r=-.12. Confirmed.
4. Mandel & Irwin 2021: N=1,202 after dropping 34; best estimates in range 39.88/69.02/69.18%; 50-50 zero-spread 11.0% vs 0.3% (36.7 times). Confirmed.
5. Belem 2024: PA human mode 27.6, individual 17.6 (63.8%), MAE 8.91; 7.0-point true/false gap. Confirmed.
6. Tang 2024: 11 and 12 of 17 words diverge; almost certain p=.83, highly likely p=.29; probable AMD 5 and 10. Confirmed.
7. Zhou 2024: 5% of answers hedged; 20% vs 14% strengtheners vs weakeners; 53% correct when certain; 47% error among confident; about 20 rounds to learn. Confirmed.
8. Steyvers 2025: human AUC .589/.602/.592 vs model .751/.746/.781. Confirmed.
9. Kim 2024: agree 80.9 / 74.8 / 77.6 / 58.4. Confirmed.
10. Duan 2026: 115 markers, avg 336 ratings; SciQ +4.7 and +5.6 AUROC; GSM8K 0.41 to about 0.6. Confirmed.

## Corrections
- c08 says variance fell for 13 of 19 models; Petridis also reports that the polarity (negative-minus-positive) asymmetry narrowed under explanation for 13 of 19 (Wilcoxon p=.006). b23 has the polarity version right; c08 conflates it with variance. Use b23 for the polarity claim.
- Petridis inflation of 2.1 points: paired t about .05, Wilcoxon p=.067 on the median 0.9, and not significant under the explanation prompt. Authors call it "marginal, non-robust". a24/b23 should be read as weak, not established.
- b05 reports bracket overlap 66% vs control 32% (Wintle's measure) while b09 gives 81.7% vs 51.1% (Mandel re-analysis, different measure). Not a contradiction; always quote the measure.
- Sileo and Moens appear in a15, a16, b19, c01, c02 with garbled table rows. Per-task human and zero-shot numbers should not be quoted until re-read from the PDF.

## Contradictions and tensions
- Intelligence-community advice (Kent; ICD 203; Dhami & Mandel) is "words plus numbers". Mandel & Irwin show numbers alone equal words+numbers. Wintle shows brackets help. These agree on direction (numbers carry the work) but disagree on whether the word is needed.
- GPT-3.5 beat GPT-4 on human-likeness (Tang), while Belem finds GPT-4 and Llama3-70B closest to the crowd mode. Different tasks (own estimate vs speaker's hedge), different benchmarks (Fagen survey vs 14 expressions), so not directly comparable.
- Hedge words in model output: Tian 2023 finds verbal phrases calibrated (ECE .054-.068) while Tao/Yona/Zhou find default hedges nearly uninformative (AUROC about 0.5). Likely reason: Tian elicited confidence explicitly with a phrase scale; the others look at naturally produced hedges.
- Human lookup tables work for SciQ (Duan) and fail on GSM8K (AUROC 0.41, below chance).

## Weak spots
- Most LLM-vs-human comparisons use one 123-person web survey (Fagen-Ulmschneider, a single social-media post) as truth. Selection bias unquantified.
- Almost all human experiments are online panels, not analysts; Heuer's N=23 is from a figure. Little direct test of trained analysts since Wark 1964 and Ho et al. 2015 (not opened).
- LLM claims are mostly single-source (K10-K13, K19-K21); none have an independent replication.
- Duan 2026, Petridis 2026, Gani 2026, Tabach 2026 are preprints (arXiv ids dated 2026); no peer review seen.
- Nobody tests whether using ICD-style words changes the agent's own downstream reasoning or accuracy. Only readers were measured.

## Seen only in snippets or cited secondhand (opened:false)
a28 (Mandel, Wallsten, Budescu 2021), a29/b13 (Budescu 2009), a30 (Wark 1964), b14 (Bruine de Bruin 2000), b15 (Wallsten 1986), b25/c25 (Maloney 2024), b26 (Yona, via Belem), b27 (Lenhardt 2020), c26 (Vogel 2022), c27. Treat their numbers as reported by the citing paper.

## GAPS
1. Does a numbers-first output format (number plus range, word optional) improve the agent's final accuracy or a simulated reader's decisions at equal tokens, versus word-only or ICD word+bracket?
2. Do verbalised probabilities from our own model have a stable word-to-accuracy map across tasks, so a fitted table can replace the human table (Duan found it is model-specific)?
3. Does reasoning (chain-of-thought) before the probability reduce or worsen word-number mismatch for current frontier models (Petridis: mixed; Tang: little gain)?
4. What do trained intelligence analysts (not panels) do today with ICD 203 words; any 2020-2026 field study with analysts or LLM-analyst pairs?
5. Do LLMs follow a prompt-supplied lexicon (e.g. ICD 203 table in the system prompt) when writing hedges, and does that restore calibration (Zhou 2024, Tao 2025 LC+ suggest partly)?
6. How large is the prior-knowledge bias when the agent reads other agents' hedged claims (multi-agent or tool-report settings)?
7. Does binning or word-converting probabilities inside the agent's reasoning chain (compute step) lose accuracy as it does for human forecasts (Friedman 2018), and does converting WEPs to numbers first fix the QUITE-type failures?
8. Do Kent-style prohibitions (never modify "possible") or Mandel's "avoid verbal probability" advice have any agent-side evidence, e.g. does banning 'possible' reduce variance?
9. Are the framing and severity effects (success vs failure, base rate) reproduced in LLM mappings (Belem tested context only for statement truth)?
10. Is the 50-50 blip present in LLM numeric answers under word-only prompts?

## Gap search results (evidence_d.jsonl, d01-d19)
Search note: WebSearch budget ran out after three calls; arXiv, Semantic Scholar and OpenAlex APIs were rate-limited. Sources came from the three searches plus direct PDF reads.

1. Numbers-first format vs word-only at equal tokens: PARTLY CLOSED for humans (d13, d14: lower prices with words, N=200, working paper); still OPEN for an LLM reader or the agent's own accuracy.
2. Stable word-to-accuracy map across tasks: CLOSED as "no". Order transfers, absolute values do not (d08); calibration varies by context and subject (d16); fitted mapper beats generic maps (d10). Fit per model and per task.
3. Reasoning before the probability: PARTLY CLOSED. Reasoning models concentrate confidence on high values (d06); reasoned word answers can default to 50% or flip the scale (d15). No evidence that reasoning fixes mismatch.
4. Trained analysts and LLM-analyst pairs: OPEN. Only a snippet of a 2026 review (d19, not opened).
5. Prompt-supplied lexicon: OPEN for a fixed lexicon. Generic "express uncertainty" prompts give small gains (d12); few-shot hedge examples help some models (d11).
6. Prior-knowledge bias when reading other agents' hedges: OPEN. Only indirect: stated vs reported framing moves probabilities 2.0-8.9 points (d04); the multi-agent paper (d17) does not test hedges.
7. Binning or word-conversion inside the chain: PARTLY CLOSED. Number to word loses information, uncertainty worst (d01); word to matched number does not preserve decisions (d09). QUITE-type fix by converting first is not proven lossless.
8. Banning words (Kent, Mandel advice) with agent-side evidence: OPEN. No study found.
9. Framing and severity in LLM mappings: PARTLY CLOSED. Domain context changes word choice (d02) and context changes word calibration (d16); the severity claim (d18) is secondhand. A human-style framing test of word meaning is still missing.
10. 50-50 blip in LLM numeric answers: OPEN, with hints: words collapse to a middle band (d03), numbers cluster on round values and endpoints (d05), 50% default appears in some reasoned traces (d15).

New claims K24-K29 added; K14, K17, K22, K04, K12 extended. All new LLM results are preprints from 2024-2026 with single sources.
