# B04.07 Neurochemistry of sleep and memory: critique (cross-check)

Note: the earlier run's critique.md and claims.jsonl were not on disk, and no evidence_d.jsonl existed, so both were written fresh. Evidence a, b, c kept untouched (77 lines).

## Numbers re-opened and checked (this session)
1. Gais 2008 (a03): caroverine -18.4 +/- 6.3 vs -4.8 +/- 6.7 ms; ketamine -14.7 +/- 6.6 vs +1.5 +/- 4.3 ms; placebo t(10)=2.9 p=.02, t(14)=2.2 p=.04. CONFIRMED in full text.
2. Gais and Born 2004 (a08): gain 5.2 +/- 0.8 vs 2.1 +/- 0.6 words, P<.001; initial learning 26.6 vs 28.2 words, P>.25. CONFIRMED.
3. Klinzing 2018 (a10, b03): odor main effect p=.026, eta2=.17; placebo 63.65 vs 48.97; physostigmine 63.71 vs 54.91; interaction p=.56. CONFIRMED. NEW detail: post hoc odor effect was p=.013, d=.77 in placebo but p=.31, d=.27 in the physostigmine group. The "cueing works regardless of ACh" reading rests on a null interaction with N=29; weaker than the evidence lines imply.
4. Feld 2013 tiagabine (a06, b11): finger-tap gain 2.50 vs 5.03 sequences, F(1,11)=5.58 CONFIRMED (tiagabine 2.50, placebo 5.03; a06 wording is order-ambiguous). NEW: tiagabine also DECREASED fast and slow spindle activity, which a06/b11 do not say. This confound weakens "SWS up, memory not up" as a clean test of SWS.
5. Lin 2025 sleep-time compute (c01): "5x" less test-time compute, up to 13% (GSM) and 18% (AIME). CONFIRMED in abstract text of arXiv 2504.13171.
6. Xie 2026 SleepGate (b23, c04): 99.5% at depth 5, 97.0% at depth 10, 793K parameters, 4 layers. CONFIRMED. Caution: abstract says all baselines stay below 18% at all depths, and SleepGate's own depth-30 score (16.5%) is no better than baselines. The advantage vanishes at depth 30.
7. Behrouz 2026 (c07, c22): Qwen3-8B AIME-24 Sleep 79.2 (GRPO 76.4); knowledge incorporation 48.1 vs 46.7 SEAL; no-dreaming 35.7. CONFIRMED from table text. Gain over SEAL is 1.4 points, with no variance shown.
8. Lee 2026 (b26, c08, c21): N=1 vs N=4: op2 0.678 to 0.842, op4 0.768 to 0.923, op6 0.281 to 0.530, op8 0.124 to 0.230. CONFIRMED. Table also shows large SD at N=1 (0.149, 0.101, 0.074, 0.026).
Not re-opened (carried as is): a05, a07, a20/c17, c12, c13, c16, c10/c11.

## Corrections and merges
- a10 and b03 are the SAME study; a08 and b02 are the same study; a06 and b11 are the same study; a03 and b07 partly overlap with a04; c04 and b23 are the same paper; c06 and b24; c07/c22 and b25; c08/c21 and b26. Counts of "independent sources" in claims.jsonl treat each paper once.
- b07 and a04 describe one Feld-lab 2013 abstract; the glutamate-block null for declarative memory has no numbers (a04, b07 unopened).
- c20 states Phasor Agents effect sizes are small (replay saves 8% of trials) while c16 lists headline gains (+67%, +45.5 points); use c20 for sizing.

## Contradictions between sources
- Glutamate: AMPA/NMDA block kills procedural visual gain (a03) but not declarative retention (a04/b07); D-cycloserine helps declarative (a05, b07) yet DCS in wake does not. Mechanism differs by memory type, not by chemical alone.
- Dopamine: pramipexole abolishes reward tagging (a11) but sulpiride does not (a12, b19). Pramipexole also suppressed SWS and REM, so a sleep-disruption explanation is open.
- ACh: physostigmine blocks consolidation (a08) but not odor-cued reactivation (a10). Mice: physostigmine impairs skill (b04) but via sleep disruption.
- SWS: more SWS (tiagabine, oxybate) does not help; yet SWS suppression of 50% does not hurt (b20). Both challenge simple "SWS time = consolidation".

## Weak spots
- Almost all human drug evidence is from the Born lab; N = 11-29, healthy young men, one night. No meta-analysis with pooled effect.
- Many a- and b-lines were opened only at abstract or review level (opened:false for a04, a09, a11, a12, a14, a15, a21, a22; b01-b02, b04, b07-b15, b19, b20). Numbers there come from the Feld and Born review or abstracts.
- Cortisol evidence (a14, a15, b08-b10) is 1999-2009, single lab, no replication found.
- LLM literature: all is analogy. No paper manipulates a neurochemical analog. Sleep-time compute (c01) is the only study with strong, multi-model numbers; the rest are small-scale (793K parameters), self-built benchmarks (SCM), or training methods that do not apply to a scaffold-only agent. Several are 2026 preprints not peer reviewed.
- Relevance to our scaffold is indirect: the useful transfer is design principles (offline review phase, low external input, tagged priority, forgetting gate), not chemistry.
- Seen only in snippets or abstracts: c05 (PI-LLM via Xie), b04, b13, b14.

## GAPS
1. Does sleep-time compute (offline precomputation of a context) beat extra test-time tokens for OUR agent at equal total tokens, and where is the budget crossover (c03 suggests it reverses at high budget)?
2. Does a reward or importance tag set at first read improve later recall or review priority in an LLM agent, mirroring the sulpiride result that the tag is set at encoding and not during sleep?
3. Is there a replication of the tiagabine/oxybate "more SWS, no memory gain" result with spindle activity controlled (tiagabine lowered spindles)?
4. Does blocking new input during an offline review phase (the low-ACh analog) improve consolidation versus interleaving new input, in an LLM agent?
5. Does an LLM-side "stress" analog (Ben-Zion anxiety prompts, STAI-s 30.8 to 67.8) degrade a later offline consolidation step, as raised cortisol impairs declarative consolidation in humans?
6. Did the Klinzing odor-cueing null survive replication or a larger N, and does cued reactivation (TMR) work through a separate chemical route from spontaneous replay?
7. Are there independent replications of SleepGate-style conflict-aware forgetting on real LLMs with realistic proactive-interference benchmarks (PI-LLM), beyond 793K-parameter toy models?
8. What does a pooled meta-analysis of pharmacological sleep-memory studies (zolpidem, tiagabine, physostigmine, D-cycloserine) show, and how much is publication bias from one lab?
9. Do dopamine-like gated plasticity networks (Backpropamine, neuromodulated fast weights) give gains that survive at LLM scale, or only on small benchmarks (PTB 104.26 to 102.5)?

## Gap search results
Evidence is in evidence_d.jsonl (d01-d17). Web search budget was used up after 3 calls (shared pool); the rest came from direct fetches of papers, Europe PMC and arXiv. Semantic Scholar, OpenAlex and arXiv search returned rate-limit errors for most calls, so negative claims ("no replication found") are weak.

1. Sleep-time compute crossover: PARTLY CLOSED. Re-reading Lin 2025 (d01, d02, d16): the only crossover is on SWE-Features (1.5x fewer tokens at low budget; test-time-only better at high budget). The "maximum sequential setting" sentence is about pass@k, not a crossover. No equal-total-token comparison exists; nothing for OUR agent. Open.
2. Reward/importance tag at first read: PARTLY CLOSED, contested. LRE (d05) shows a write-time scorer beats recency (AUC 0.829 vs 0.527); MEMOIR (d04) shows revising importance after use gives +1.50 Rec@5; Yuan (d03) shows write-time processing gives only 3-8 points vs 20 for retrieval. No clean ablation of a first-read tag alone. Open.
3. Tiagabine/oxybate replication with spindles controlled: STAYED OPEN. No new study found; the 2026 systematic review (d08) pools only zolpidem.
4. Blocking new input during offline review (low-ACh analog): STAYED OPEN. No LLM test found.
5. Stress analog degrading consolidation: STAYED OPEN. Ben-Zion (d09) measures only the questionnaire; no downstream memory test.
6. Klinzing odor-cueing replication: STAYED OPEN. Meta-analysis (d06, d07) includes Klinzing as two effect sizes but shows no replication. TMR itself is small: g=0.29, bias-adjusted 0.05-0.21. Separate chemical route for cueing is unresolved.
7. Independent SleepGate replication: STAYED OPEN. None found; PI-LLM (d10) confirms the problem is real across about 35 models; SleepGate's own table shows 82.5% at n=1 and 16.5% at n=30 (d11).
8. Pooled pharmacology meta-analysis: MOSTLY CLOSED as "does not exist". A 2026 systematic review of 65 studies (d08) pooled only zolpidem (0.57 [0.04,1.10]); TMR meta-analysis (d06) shows publication bias for cueing. Publication-bias for Born-lab drug studies remains untested. Abstract-only for d08.
9. Gated plasticity at LLM scale: STAYED OPEN. Chaudhary (d12) is small-scale, three seeds, with a stated boundary (short linear tasks need no plasticity). No LLM-scale result found.

New side findings: dopamine in flies can act through sleep fragmentation (d14), supporting the sleep-disruption explanation for pramipexole; PANINI (d13) gives independent write-time structuring gains on multi-hop QA but conflicts in spirit with d03.
