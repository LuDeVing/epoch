# Critique: A12.09 Neuroscience and individual differences (cross-check)

## Corrections and confirmations
Re-opened this session: Jung-Beeman et al. 2004 (PLoS Biol, PDF) and d'Aliberti and Ribeiro 2026 (arXiv 2601.00514).
- CONFIRMED (Jung-Beeman): Exp 1 solved 59%; peak voxel 0.25% over 6 s, 0.30% at one TR; 96.8% of brainwide signal; 12 of 13 subjects 0.03-0.35% for insight, one 0.02% for non-insight; solution time 10.25 s (sd 3.58) vs 11.28 s (sd 4.13), t<1, p>0.3. Exp 2 solved 46% (sd 8.2); insight 56% (sd 8.4) vs 42% (sd 9.0), t[18]=3.47, p=0.003; RTs 9.94 vs 9.25 s. Alpha at PO7 t=2.32, PO8 t=2.42.
- CONFIRMED (d'Aliberti): 6.31% shift rate overall; +8.41 pp on MATH-500 (0.3221 to 0.4062; 50,574 vs 23,500); crosswords wins 5,380 vs 5,004; N=723,200 appears.
- NOT RE-FOUND by text grep: 2.57% vs 16.44% (probably in a table with different formatting); keep as "likely, unverified this pass".
- NOT RE-OPENED (time/budget): Santarnecchi 2019 (t values), Chi and Snyder 2011/2012, Webb 2016, NazoNazo. They were marked opened:true by earlier agents; trusted.

## Contradictions
1. Chi and Snyder: a21 says 14/33 (about 42%) vs 0 under sham (2012 study); b09 gives 2011 study with N=60 and 20% to 60% on hardest problem. These are two different papers; do not merge. Note the 2012 figure was taken from a snippet (opened:false).
2. Right-hemisphere claim: founding study found RH aSTG; Sprugnoli 2017 meta-analysis (11 clusters, both hemispheres), Tik 2018 (left aMTG at 7T) and Shen 2018 meta-analysis (unverified) point to a distributed, partly left network. The "right hemisphere" label is contested.
3. b12 says in the replication the whole network exceeded threshold; the original only had RH temporal above strict threshold. Original effect is small (0.25%).
4. Shift rate: 6.31% pooled but about 7.6% in some settings and 1.79% by the strict detector; detector choice changes the headline.
5. Sudden-insight rate: 56% (Jung-Beeman), 55.6% (Sandkuhler), 51.9% (Salvi via Webb): consistent.

## Weak spots
- Founding fMRI N=13; effect tiny; label is self-report.
- Kounios 2008 behavioural correlate depends on removing one outlier (all p .097-.255 before).
- Santarnecchi tACS: insight-style rise only a trend (p .066-.096); effect specific to CRA, not rebus.
- Many claims are single-source because the neuroscience sources are from one lab network.
- LLM item-level correlation r=-0.63 rests on 4 observations.
- No LLM study uses neural measures of insight; neuroscience-to-agent link is by analogy only.

## Seen only in snippets or abstracts
a06 Bowden and Jung-Beeman 2003, a07 Kounios 2006, a11/b15 Subramaniam 2009, a12 Salvi 2015, a13 Tik 2018, a14 Oh 2020, a15 Shen 2013, a19, b16, b22, c20, c23, a29.

## GAPS
1. Does the frequency or content of mid-trace "aha" or reconsideration events predict correctness in a general reasoning agent at equal tokens, using a detector validated by code-checked answers (d'Aliberti found 2.57% vs 16.44% for shifted traces in a 1.5B model)?
2. Does uncertainty-gated forced reconsideration (+8.41 pp on MATH-500) beat spending the same tokens on best-of-N or a longer chain, and does it hold for crosswords-like representation-change tasks (+0.45 pp only)?
3. What is the replication record of Jung-Beeman 2004 (Kounios 2006 replication N, Tik 2018, Shen 2018 meta-analysis) with exact N and effect sizes?
4. Is there a direct LLM test of right-versus-left style (broad versus narrow semantic activation) such as raising sampling temperature or widening associations on remote-associate tasks at equal tokens?
5. Do verification failures (5-39% of errors in NazoNazo) shrink with an explicit check stage, and does answer-only scoring overstate insight (10 of 22 right answers had wrong explanations)?
6. Do individual-difference findings (insight style, reward sensitivity, mood) map to agent configurations (strategy portfolios, prompts) that vary per problem type?
7. What are the exact numbers for Chi and Snyder 2012 (14/33 vs 0), Webb 2016 and Oh 2020, read in full text?
8. Do LLM item difficulties correlate with human difficulty on a larger item set than four (RAT r=0.39; insight r=-0.63)?
9. Is cross-model property reuse (1 in 5 concepts; 14x on blends) a limit on ensemble diversity for our agent?

## Gap search results
Evidence is in evidence_d.jsonl (d01-d19). Claims K03, K06, K08, K09, K10, K13, K14, K17, K20 updated; K21-K25 added.

1. CLOSED in part. 2.57% vs 16.44% is now verified in the full text (d01): N=723,200, shift rate 6.31% pooled, about 7.6% for Qwen2.5-1.5B. Still open: whether the shift rate predicts correctness at equal tokens in a general agent. The shift is confounded with item difficulty.
2. STAYS OPEN. The +8.41 pp (32.21 -> 40.62) is real in the paper's paired design, and the gain is larger for the high-entropy top 20% (+15.38 vs +5.82 pp on Math; overall +8.09 vs +3.07; d03). But Pass 2 is a second full generation and the paper has no best-of-N, majority-vote or longer-chain arm. Crosswords gain is +0.45 pp (5,380 vs 5,004 wins). Indirect support: s1 'Wait' budget forcing (AIME24 50.0 -> 53.3 at 2x; majority voting on the base model reportedly does not catch up; verifier-guided REBASE beats both; d04).
3. CLOSED in part. Tik 2018: N=29, 7 T, cortical peak LEFT aMTG, the 2004 aSTS/G region appears at cluster p<.05, plus NAcc/VTA (d05). Kounios 2006 is an extension (two experiments), N not read (d12). Shen 2018 ALE: no right dominance (abstract only; counts not read; d10). Chi/Snyder replication record: Salvi 2020 positive (N=36/36/37, d=-0.68 insight), Aihara 2017 negative (N=66; d08, d09).
4. STAYS OPEN. No direct equal-token test of temperature or association width on remote associates. Indirect: temperature gives weak novelty and moderate incoherence (d17, d18); RAT is a capability proxy (d16).
5. OPEN, size known. Verification failures are 5.23-39.34% of errors across four models (d14); no study tests an explicit check stage. The "10 of 22 right words, wrong explanation" figure comes from Speed 2023 (c01), one session only.
6. STAYS OPEN. No study maps individual-difference findings to agent configurations (d19). Webb 2016 shows Aha-accuracy links depend on task type and the non-insight link moves 0.02 -> 0.24 -> 0.19 (d13).
7. CLOSED in part. Chi/Snyder 2012: 0 before/sham, 14 of 33 (42.4%) active (abstract; d06). 2011: 60 analysed of 67, sham 20%, about 3x with active, p=.011 (full text; d07). Webb 2016 numbers read in full (d13). Oh 2020 abstract only: prefrontal gamma about 500 ms before the press, reward signal about 100 ms later; N not read (d11).
8. STAYS OPEN. NazoNazo gives distribution shapes (humans roughly Gaussian, LLMs piled at hard; 120 items, 38 models) but no item-level correlation (d15).
9. CLOSED in part. Property reuse already in b28/c16; new: instruction tuning shrinks distinct words 296 -> 97 across 40 responses (55 LLMs), and point and distributional creativity dissociate (d16). Ensemble diversity is a real limit; no direct test of a mixed-provider ensemble.

Additional cross-check notes: K06 corrected (non-insight correlation not stable across Webb experiments). Search budget: 0 WebSearch calls used; Semantic Scholar and OpenAlex rate-limited.
