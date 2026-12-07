# Critique and cross-check: A07.08 Divided and sustained attention

Cross-checker pass, 2026-12-07. Files: evidence_a/b/c.jsonl (86 lines, kept), evidence_d.jsonl (4 verification lines), claims.jsonl (27 claims). The earlier run's claims.jsonl and critique.md were not on disk, so both were rebuilt from the evidence files.

## 1. Corrections made (sources re-opened this session)

Re-opened full text or abstract for the ten most important numbers.

| # | Number | Source re-opened | Result |
|---|---|---|---|
| 1 | IFScale: best model 68% at 500 instructions; o3 62.8, grok-3 61.9, claude-3.7 52.7, opus-4 44.6, sonnet-4 42.9, r1 30.9, qwen3 26.9 (b23, c05) | arXiv 2507.11538 PDF text | Confirmed. |
| 2 | Mittal prospective memory: 2-21% drop, terminal constraints up to 50% (a18, c21) | arXiv 2603.23530 PDF text | Confirmed. New detail added (d01): o4-mini chained GSM8K accuracy fell 93% to 27% when a format rule was active (interference runs both ways). |
| 3 | Emura & Sugawara: only GPT-4o, o3-mini, o4-mini show the dual-task shift; human gap .064 vs .025 vs .035 (b25, c01) | arXiv 2604.26351 PDF text | Confirmed. Fills a gap: 33 humans recruited, 14 kept after screening (b25 said not seen). The abstract names 3 models, the body tests 7. |
| 4 | Chattaraj & Raj: 39 LLMs, PI worse than RI, d=1.73 (b26, c04) | arXiv abstract | Confirmed. |
| 5 | MTI Bench: up to 7.3% and 12.4% gain (b21, c07) | arXiv abstract | Confirmed, but the abstract says "%" while the evidence rows (8.7 to 16.0; 30.8 to 43.2) are percentage points. Read as points. |
| 6 | Du et al.: 13.9-85% drop with perfect retrieval (b27) | arXiv abstract | Confirmed. |
| 7 | Mittal "How fast do agents rot": 9 models, n=10,664, near zero within 16 steps (c10) | arXiv abstract | Confirmed. New: bounded context steepens decay (logit slope -0.69 vs -0.44, p=3e-6), so step count, not context length, drives decay (d02). |
| 8 | Gartenberg: F(1,55)=13.46, eta2=.24; F=20.90, eta2=.38; task x block F=0.00 (a09, b01, b02) | PMC6109784 | F and p confirmed as reported. But eta2 does not match F: recomputed partial eta2 is .20 (13.46) and .28 (20.90). Treat the eta2 values as unreliable (d04). |
| 9 | Han & Marois: raw AM cost 208 ms (t(11)=2.53), adjusted 380 ms, not different from 300 (a13) | PMC4150022 | Confirmed. |
| 10 | Esterman: d' slope -0.105 (no reward), -0.0033 (large loss, t(17)=-0.162, p=.873) (b03) | PMC4966925 | Confirmed. Label fix: -0.105 (SD .099) is the no-loss practice version; a separate group that did the large-loss task first has M=-0.105 (SD .112), so the same mean appears twice. |
| 11 | Martinez-Perez F(3,111)=5.45 (b05); Mishler F(3,342)=20.27, eta2p=.15 (a10); Doherty ES -1.65 / -2.89 (a16) | PMC10086236, PMC11044522, PMC6727883 | Confirmed (Mishler eta2p recomputes to .15; N=117 assigned, df imply 115 analysed). |
| 12 | TriggerBench, Mittal PM, Harada/ManyIFEval | abstracts / snippets | TriggerBench abstract confirms RM near-saturates to 100K tokens while PM decays. Harada figures (GPT-4o 15%, Claude 3.5 44%) stay unverified. |

## 2. Contradictions between sources

- Sensitivity loss versus bias shift. See et al. 1995 (0.71 pooled effect) and Gartenberg (A' drop) say sensitivity falls. Thomson 2016, Roman-Caballero 2022 and McCarley 2026 (N=366) say bias, lapses and guessing explain it. The measure chosen decides the verdict (K02).
- Demand. See 1995 says successive tasks decay more than simultaneous ones; Gartenberg (N=57) found no task-type difference. Different manipulations of "demand", so not a clean contradiction.
- Mind wandering. Martinez-Perez 2023 found a double dissociation; the 2024 JEP:HPP study (N=730) found they track together; EEG classifiers failed to separate them (K07).
- Practice and the bottleneck. Schumacher 2001 (4+-4 ms residual cost) versus the latent-bottleneck account (Ruthruff 2003; Van Selst 1999). Both fit the same data (K11).
- Cause of LLM long-run decay. Du 2025: length alone hurts. Mittal 2026: step count, not context, and bounded context made it worse (K24).
- Multi-task prompting. MTI Bench shows a gain from combining dependent sub-tasks; Son 2024 (multi-problem), the six-task degradation study and Mittal show losses. Likely depends on whether sub-tasks are dependent or independent, and on model size (K19).
- Independence: a09/b01/b02 are one paper; a18/a21/c21/c22/c23/d01 are one paper; b21/b22/c07 are one paper; b25/c01/c20/d03 are one paper. Claims count each paper once.

## 3. Weak spots

- No LLM study tests a true vigilance decrement (rare targets over a long watch with fixed demand). The nearest are long-horizon decay (Mittal), goal drift (Arike) and prospective memory (TriggerBench). All confound steps, context length and task difficulty.
- The strongest LLM dual-task evidence is a 2026 cluster from single groups, none replicated. Mittal PM per-type deltas rest on 6 items each.
- Kahneman (1973) was opened only through Hommel (2020); the original pupil and secondary-task data were not read. Mackworth (1948) numbers are second-hand (Jerison & Pickett figure). See 1995 is known via a review.
- Hommel (2020) calls capacity theories near-circular; there is no decisive test of Kahneman's resource idea in our data.
- Human samples are small (Han & Marois N=8-12; Schumacher N=7-8; Emura humans N=14).

## 4. Only seen in snippets or secondary text

a01, a22, a23, a27, b06 (authors not seen), b08 (2026 McCarley, abstract level), b09, b12, b16, b17, b18, b19, b20, c08, c12, c24, c25. Treat their numbers as unverified. Harada/ManyIFEval (GPT-4o 15%) came from a Medium post and a summary that did not fit its own formula.

## GAPS

1. Does an LLM show a real vigilance decrement at fixed difficulty: same easy item type, rare targets, many steps, with context length and step count varied independently? (Mittal and Du disagree on the cause.)
2. Splitting a multi-rule or multi-part job into separate calls versus one call: at equal total tokens, where is the break-even, and does the dependent versus independent sub-task rule from MTI Bench hold for modern models?
3. Can code-applied terminal and structural rules (end checker, JSON shape) replace model compliance, and does keeping format rules out of the reasoning call undo the 93% to 27% task-accuracy loss seen for o4-mini?
4. Does a code-appended reminder of the active rule every call beat a one-time trailing reminder once rules stack (reminder gain fell to +1.7 to +5.8 points)?
5. What per-step reliability do our own tasks have, and at what chain length should a code check or fresh-context restart be forced (geometric law from Mittal)?
6. Do the Emura dual-task shift (plausibility reading) and the 4-of-7 null models replicate with current models, and does it show up in reasoning steps rather than arithmetic-plus-reading?
7. Does a context reset with a short code-written summary act as a rest break for LLMs (human rest breaks give mixed results)?
8. Is the primacy effect (IFScale, proactive interference d=1.73) strong enough that rule order in the prompt changes joint compliance, and does restating key rules at the end beat placement at the start?
9. Do reasoning models handle instruction overload better or worse than plain ones at equal tokens (IFScale: o3 good, deepseek-r1 poor, latency 12 s to 436 s)?
10. The original Kahneman (1973) pupil data and Mackworth (1948) raw numbers: do they support a single effort pool, or only the weaker "demand raises arousal and capacity" claim?

## Gap search results

Gap search pass, 2026-12-07. Evidence in evidence_d.jsonl (d05 to d17, 13 new lines; d01 to d04 kept). Tool limits: the WebSearch budget ran out after one call; OpenAlex and Semantic Scholar returned 429 and the arXiv API returned empty, so papers were opened by arXiv PDF only. Claims K17, K18, K19, K22, K24, K25 updated; K28 to K34 added.

| Gap | Status | What was found |
|---|---|---|
| 1 Real vigilance decrement at fixed difficulty | Open (partly informed) | No study crosses rare targets, step count and context length (d13). Martin & Roger 2026: rare dangerous action recall 99.7% to 69% (obvious, 100K to 800K), 98.6% to 88% (subtle). Serval 2026: duplicate-recognition hazard 0.0019 to 0.011 per step over 400 steps (one 8B model). Length confounded with steps in the first; steps without rare targets in the second. |
| 2 Split calls versus one call, dependent versus independent | Partly closed | MTI Bench Table 5 shows the one-call gain for both dependent and independent sub-tasks (GPT-4 43.2/42.5 vs 25.8/35.7), so the proposed rule is not supported (K19). Only 2023 models; no equal-token control; break-even for modern models not found. |
| 3 Code-applied rules; undo the 93% to 27% loss | Partly closed | The 93% to 27% number is confounded (single-problem baseline vs three chained problems with rule). Clean estimate about 7 points (93.3 to 85.9, d07). No study tested moving rules out of the reasoning call. Code checkers were used only for scoring. |
| 4 Reminder every call vs one trailing reminder | Partly closed | Per-step external reminders worked for carried state (Serval, 0 of 20 seeds failed vs 15) and helped obvious needles at under 3% token cost (Martin & Roger), not subtle ones. One reminder after the error often lost. Stacked rules: generic reminder +1.7 to +5.8, range +25 to -20. No direct every-call vs once test on stacked rules. |
| 5 Per-step reliability and forced check length | Partly closed | Method confirmed (Mittal: r=0.61 gives 0.42 at 8 steps, 0.24 at 100; accelerating hazard 0.58 to 0.44). Our own r not measured here; a design to measure it on our tasks is still needed. Sinha: self-conditioning means one error raises later errors, so check early. |
| 6 Emura replication | Open | Citation list empty (d15); no replication found; no 2026 follow-up with reasoning-step tasks. |
| 7 Context reset as a rest break | Partly closed | Sinha: a window of 1 or 25 turns reduces self-conditioning on a Markov task; Mittal: bounded context made decay steeper (-0.69 vs -0.44). Reset helps when state is passed correctly and hurts when state is lost. Human-rest analogy still unsettled. Self-verification is not a rest (d17). |
| 8 Primacy and rule order | Partly closed | IFScale primacy ratio peaks at 150-200 instructions and fades toward 1.0-1.5 beyond 300 (d14). No arm restates rules at the end or permutes order, so restate-at-end versus start is untested. |
| 9 Reasoning versus plain under overload | Closed enough | Mixed: o3 62.8% and gemini-2.5-pro lead, grok-3 (non-reasoning) 61.9%, deepseek-r1 30.9%; latency up to 436 s. Reasoning is not a guarantee. Equal-token comparison not done. |
| 10 Kahneman 1973 and Mackworth 1948 originals | Open | Only a review (d16) was reached: pupil tracks demand and plateaus under overload; single-pool claim untested. Original texts and Mackworth raw numbers not obtained. |

New corrections: (a) the 93% to 27% claim in K17 was too strong, now contested; (b) MTI Bench could not be summed up as a dependent-versus-independent rule.
