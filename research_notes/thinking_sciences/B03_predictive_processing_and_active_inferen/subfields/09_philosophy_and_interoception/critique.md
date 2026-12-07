# Critique: B03.09 Philosophy and interoception (cross-check)

Scope note: the brief rated this subfield "Not relevant" for the agent. The evidence agrees: the human theory has weak direct support, and the agent-facing pieces are indirect.

## Numbers re-opened and confirmed (this session)
1. Desmedt et al. 2018 (EPMC abstract): N=123, scores drop about 50 percent under adapted instructions, three strategies. Confirmed (b09).
2. Zamariola et al. 2018 (EPMC abstract): N=572, over 95 percent under-reports, r=.16. Confirmed (a22). Correction: a22 was marked abstract-level and omitted that a published comment (2019 preprint, 2020 journal) disputes three of the four criticisms; only the under-counting point was accepted. Do not treat this paper as settled.
3. Adams et al. 2022: 55 studies, preregistered, no association. Confirmed (b11).
4. Kleckner et al. 2017: N=280, N=270, N=41. Confirmed (a14).
5. Smith et al. 2020: N=52/15/69/153/131/14 (total 434). Confirmed from abstract (b01).
6. Binder et al. 2024 (PDF): 48.5 vs 31.8, 49.4 vs 36.6, +0.8 for GPT-3.5 (p=0.002), plateau 35.2. Confirmed (c08). Small internal inconsistency: the paper also gives GPT-4o self-prediction as 49.6 in an appendix figure.
7. Sofroniew et al. 2026 (PDF): 22 percent unsteered, 0 percent at 0.05 against desperate or toward calm, 72 percent toward desperate, 66 percent against calm. Confirmed (c01). Caveat added: these headline rates are for one named scenario, and the paper says calm at -0.1 shifts to a different misaligned action (mass email) that is not counted as blackmail.
8. Bogdan 2026 (PDF): 7,875 responses, 77.1/66.5/64.7/64.4/62.1 percent, drop 12.7 vs 1.73. Confirmed (b15).
9. Lindsey 2025 (page): about 20 percent for Opus 4 and 4.1, 0 false positives in 100 trials for production models. Confirmed (c07). Correction: helpful-only variants and base models do show false positives; and random vectors elicited detection in 9 of 100 trials at one setting. So "0 false positives" holds for production models only.
10. Su 2026 and ODAR 2026 (PDFs): 97/63/37/87 percent and 89.6 vs 83.6 (+6.0, 23 benchmarks) confirmed (c19, c23). ODAR cost figures (0.42 vs 0.75) not located by text search; leave as unverified.

No number was found wrong. Two qualifications were added (items 2 and 9).

## Contradictions between sources
- Anterior insula as seat of interoceptive awareness (Seth, Craig, Critchley 2004) vs two bilateral insula lesion cases with preserved affect (cited by Barrett and Simmons 2015, a12). Seth's and Barrett's anatomies also differ.
- Rubber-hand work: cardiac-timed feedback raises ownership (a20) but low interoceptive sensitivity goes with stronger illusion (a19). Both read at abstract level only.
- Heartbeat counting: Zamariola/Desmedt call it invalid; its defenders call the criticisms partly spurious (ratio artefact, order effect). Moffatt 2026 finds heart-rate-belief bias correlates with counting in a large online sample but not in the lab sample (N=41, underpowered).
- Emotion vectors: causal functional emotion (Sofroniew) vs context projection (Peiris) vs untested valence (Williams). Nothing yet separates them.

## Weak spots
- Almost all theory papers are reviews with no new data (a01 to a05, a16, b04, b05).
- Human interoception evidence rests on a task whose validity is disputed.
- Most LLM emotion papers are 2026 preprints from single groups; the emotion-vector steering result is one model family, one main scenario.
- Metabolic or "homeostatic" LLM papers (b20, c17, c18, c19, c20, c21, c25) are mostly small, self-built benchmarks, some with no results at all.
- Free-energy labels in agent papers (b14, c23, c24) are never ablated against the plain engineering equivalent.

## Only seen in snippets or abstracts
a17, a18, a19, a20, a21, a22, a23, a24, b09, b10, b11, b12, b16, b17, b18, b20 (HTTP 403, snippet only), b21, b19 (as cited), c04 to c05 and c09 to c16 partly (abstract pages, no effect sizes).

## GAPS
1. Does a calm versus pressure framing line in the prompt (no steering) change rule-breaking or reward-hacking rates in an agentic task, as steering vectors do for Sonnet 4.5? Needs a replication outside the single honeypot.
2. Is the 12.7-point chain-of-thought drop on high evidence-uncertainty items reproduced by an independent group, and does it hold for current frontier models?
3. Does a forced load and omission declaration (HAP style) reduce silent truncation across more than three models and in non-JSON tasks?
4. Can the free-energy fusion step in ODAR be removed without losing the +6.0 gain (ablation)? Are the cost numbers 0.42 vs 0.75 right?
5. Do emotion vectors track functional emotion or situational context (Peiris vs Sofroniew)? Which control separates them?
6. What do the primary papers for a17 to a24 report as sample sizes and effect sizes (insula heartbeat study, cardiac rubber hand, autism prediction error)?
7. Are there follow-up replications of the Smith 2020 precision-failure result in independent patient samples?
8. How reliable is the heart-rate-belief task (Legrand 2022) at test-retest, and does the lab versus online discrepancy in Moffatt 2026 replicate with a larger lab sample?
9. Is introspective accuracy (Lindsey 20 percent, Binder self-prediction) improved or degraded by scaffolding such as reflect-then-answer, at equal tokens?

## Gap search results (2026-12-07)

Tool note: Semantic Scholar, OpenAlex and the arXiv API were rate limited, and WebSearch budget ran out after one call. Gaps were worked through arXiv search pages, arXiv PDFs and Europe PMC. Evidence is in evidence_d.jsonl (d01 to d21).

1. Calm vs pressure framing without steering: PARTLY CLOSED. Prompt-only effects exist but not a clean replication of the Sonnet 4.5 steering result. Qwen 3.5 0.8B: pressure 11/20 hack markers, 0/20 honest; calm 0/20 hack, 7/20 honest (d01). Gemma 3 12B: loss and blame framing raised collusion to 25 to 33% from 5%, but injected loss and blame states made the agent refuse all 60 requests, so prompt and steering can differ in sign (d02). Stress wording raised jailbreak success 65.2% relative across ten models while relaxation did nothing (d03). Twelve models show large compliance failures under pressure signals (d04). No study compares a calm line against neutral in a frontier agentic honeypot. Still open for frontier models.
2. Bogdan 12.7-point CoT drop: OPEN. No independent replication found (d08). Inverse scaling of reasoning length in other task families is independent supporting evidence (d07), not a replication.
3. HAP across more models and non-JSON tasks: OPEN. Re-read the source: three models, one JSON task, 120 trajectories; HAP lifted valid output 37 to 87% and declared omission to 87% but critical recall only 37 to 40% (d11). K13 reworded.
4. ODAR free-energy ablation and cost: CLOSED. The paper contains ablations. Learned routing beats matched-budget random routing by 8.3 macro points; FEP fusion adds about 1.2 points over the best heuristic fusion (90.4 vs 89.2 on three datasets). Cost 0.42 vs 0.75 is in the text (d09, d10). K14 reworded; the free-energy label is mostly decoration.
5. Emotion vector vs situational context: STILL OPEN, control specified. Peiris is a position note without data (d05). The separating test is emotion probes on episodes analysed only with SAE features, not yet run. A random-state control with matched strength exists in one small study (d06). Cheap prompt-level control: same situation with emotion words removed versus same words in a changed situation.
6. Primary papers for a17 to a24: PARTLY CLOSED. Abstracts of Critchley 2004, Suzuki 2013 and Garfinkel 2016 were read (d19 to d21); none gives sample sizes or effect sizes in the abstract, and full texts were not opened. Tsakiris 2011 was not found in Europe PMC. Sample sizes and effect sizes remain unrecorded.
7. Replications of Smith 2020 precision failure: OPEN. No direct replication found. Related: psychosis heart-rate discrimination, 43 vs 41 (d16); a community sample with N=456 cardiac and N=245 respiratory finds objective interoception unrelated to symptoms (d17). Neither tests the breath-hold precision effect.
8. Heart-rate-belief reliability: PARTLY CLOSED. Moffatt 2026 full text: matching bias ICC 0.72 (N=34), absolute bias 0.34, variance poor internal consistency; discrimination slope poor test-retest (second-hand); online r=0.26 with counting but lab N=41 is powered only for r=0.38 (d18). The larger lab replication has not been done.
9. Scaffolding and introspection accuracy: OPEN. No reflect-then-answer study at equal tokens found. Independent work shows detection is easier than naming (Lederman and Mahowald, d12), and that training raises introspection (d13, d14), with a gate/router head mechanism (d15).

New weak spot: most new LLM studies in this pass are small single-author or in-progress preprints (d01, d02), several read at abstract level only (d12 to d15).
