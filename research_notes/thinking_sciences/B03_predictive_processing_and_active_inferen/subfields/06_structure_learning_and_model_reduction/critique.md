# B03.06 Structure learning and model reduction: cross-check critique

Cross-checker run 2026-12-07. Re-opened (full text via pdftotext, saved under D:/research_scratch/B03.06/, PDFs to be deleted) the sources behind 12 key numbers. Evidence files a, b, c read in full (77 lines). No evidence_d.jsonl existed; no lines added. Claims: claims.jsonl, B03.06-K01 to K20.

## Numbers re-checked

| Evidence | Number | Result |
|---|---|---|
| a03/b02 (arXiv 1805.07092) | model 256 = 84%, model 128 = 14.6%, parameter 7 at 85.2% | Confirmed. Detail: the final search kept 256 models over 8 candidate parameters (2^8), after the greedy search over all 20. |
| a14/b10 (2311.10300) | 2,336,768 params, 65,448 removed, 96.12 to 96.14% | Confirmed. Correction: the 5.53 nats is "per output modality (i.e., pixel)", an average, not a total. |
| a17/b12/c02 (2407.20292) | 95.1% all, 99.8% best half | Confirmed. Conflict resolved: b12 says 13 images per class for structure learning, c02 says first 10,000 images. Both are true at different stages (structure from 13 per class; learning over 10,000 training images). c02 should not say "trained on 10,000" alone. The 99.8% is a median split on test data by marginal likelihood, so it is a selective-subset figure. |
| b15/c06 (2406.01345) | MLP CIFAR10 76.36% comp, 43.59 vs 44.94; LeNet5 MNIST BMRS-N 86.90 / 95.59; L2 11.35; SNR 62.70 +/- 41.93 | Confirmed from Table 1. Omitted in the evidence: unpruned LeNet5 MNIST is 99.07, so BMRS-N loses 3.5 points there. "No accuracy cost" holds for the MLP rows, not LeNet5. |
| b17 (2402.15978) | 89.98 vs 37.52 at 95%; 66.28 vs 17.32 at 99%; magnitude 81.80 vs 32.88 | Confirmed, but the pdftotext table is scrambled; row-to-column assignment rests on pattern fit. Low residual risk. |
| a19 (SparseGPT) | OPT-175B 8.35 dense, 8.21, magnitude 4.3e4, 2:4 8.74, OPT-66B 9.32 | Confirmed. |
| a20 (Wanda) | LLaMA-7B 5.68 / 17.29 / 7.22 / 7.26; 65B 3.56 / 4.57; LLaMA-2-70B 3.12 / 3.98 | Confirmed. |
| b13/c01 (2512.21129) | 81 rules, 64 games x 32 trials, 16 nat threshold, commit on trial 18 | Confirmed. New: one of 64 simulations committed to the wrong model (text near the end of the results). |
| c04/c05 (AXIOM) | BMR every 500 frames, up to 2000 pairs, 30 min vs 2.5 h; BMR hurts Cross, crucial for Gold and Hunt | Confirmed. Caution below on the "every game" claim. |
| c11 (MemCon) | 400-task gap -1, +1, +4, +8; full 56.8% | 56.8 and the gap pattern confirmed. The "+2.6 to +4.2 over G-Memory" headline was not found in the text I opened (only 0.8, 2.6, 2.8 GAIA margins on Sonnet-4). 10.9/11.0/24.1% token cuts are confirmed but are descriptive averages over heterogeneous benchmarks. 53.8 and 46.0 not re-checked. A cross-task-credit variant reaches 57.3%, above the full controller. |
| c12 (FSFM) | 30.0% less storage, +29.2% SNR, +8.49% access efficiency | Confirmed in abstract and table. Note the other side: only about 70% of high-value content is retained, so 30% of it is lost. |
| b18 (Occam GD) | 1.4587 at 0.18 epochs; 20% size; 60% compute; MNIST 98.1 vs 98.5 | Confirmed. |
| c16 (Bogdan) | 7,875 responses, 17.3 points, CrI 7.7 to 25.5 | Confirmed. |

## Corrections made (to apply to evidence lines; originals left untouched)

1. c02: add "structure learned from first 13 images per class; 10,000 training images for subsequent learning".
2. b10/a14: 5.53 nats is per pixel average.
3. b15/c06: add LeNet5 MNIST unpruned 99.07 (BMRS-N loses 3.5); note b15 summary "no cost" is true only for MLP rows.
4. c11: the "+2.6 to +4.2" figure is unverified.
5. c04: the paper says AXIOM is "higher, or on par" in every game, but the garbled Table 1 shows Aviate -90 vs BBF -90 (tie) and Drive -49 vs DreamerV3 -27 (AXIOM looks worse, outside one std). Treat "beats in every game" as the authors' claim, not a verified table fact.
6. c05 says no-BMR is "the best agent" in Cross: the text only says BMR "hurts" there; the table row is truncated.

## Contradictions and tensions

- BMR pruning is almost free in evidence terms but tiny in size terms (2.8% on MNIST), while weight-pruning papers remove 50 to 99%. These are different methods and models; do not compare compression numbers across them.
- BMR is claimed to avoid over-pruning (Neacsu 2022), yet AXIOM shows early merging reducing exploration in Cross, and the 8-node DCM example lost one true edge. Over-pruning is possible when evidence is thin.
- Early-block cost versus late gain (MemCon -1 first block) conflicts with single-average reporting in most memory papers.
- Naive one-shot BMR is exact for the conjugate case (Friston) but gives approximation errors in deep Bayesian nets (Beckers 2023).
- FSFM keeps 70% of high-value content, so forgetting is lossy even when it passes its own tests.

## Weak spots

- Independence: almost all BMR evidence comes from the Friston network (Friston, Parr, Smith, Neacsu, Da Costa, Heins/Verses). Only Beckers/de Vries and Wright/Selvan are outside it. Claims about BMR itself are therefore mostly single-source.
- Toy tasks and standard benchmarks only; no real-world messy data and no replication of the 3-ball insight sim by an outside group.
- The "sleep = BMR" link is theory. Hobson & Friston 2012 and Tononi & Cirelli 2006 were not opened (b20, b21 unopened); the main 2017 curiosity-and-insight paper (a13, b19, c10) was never opened, so the original 3-ball numbers are secondhand.
- Unopened: b08 (tutorial), b22 to b25 (lottery ticket in b22 duplicates a21 which was opened), c09, c20, c21, b07 (snippet only).
- Zero BMR-on-LLM studies (b27, c22). Both are absence claims by the same team using arXiv keyword searches; Semantic Scholar and forward citations of the BMR papers were not run.
- MemCon and FSFM are not BMR and measure different things (task success vs storage). Their agreement on "pruning helps" is loose.
- Several 2026 arXiv ids (26xx) were opened by earlier agents; I re-opened 2607.13591, 2604.20300, 2606.15877 and they matched, but 2608.19202 and 2610.41604 were not re-checked.

## GAPS

1. Does evidence-ratio (BMR-style) pruning of an LLM agent's lesson or memory store beat LRU, importance-score forgetting (FSFM) and no pruning at equal tokens? No study exists; this is the decisive test.
2. When does pruning hurt? Quantify the early-block cost and the over-pruning rate (true-but-weak entries dropped) as a function of store size, evidence amount and threshold.
3. How should the drop threshold be set without tuning? BMRS-N says "free energy change <= 0"; does an equivalent with an LLM-computed or code-computed likelihood work, and what stands in for the likelihood of a lesson?
4. Is commit-on-evidence (16-nat threshold, aha step) better than fixed-count voting, and what is the wrong-commit rate (1 of 64 in the sim) for LLM hypothesis sets?
5. Does a growth rule (add an entry only when a failure is unexplained by existing entries) beat write-always in lesson stores? Test grow-then-prune against each alone.
6. Does an offline "sleep" prune pass between sessions beat online pruning? Is there any empirical evidence (outside Friston theory) that sleep implements model reduction rather than global down-scaling (Tononi and Cirelli)? Link B04.
7. Do outside groups replicate the three-ball insight sim, and does the information-gain-over-models term transfer to LLM hypothesis testing beyond BED-LLM on 20 Questions?
8. What did the original Friston et al. 2017 curiosity-and-insight paper actually report (numbers, N of simulations)?
9. Are there forward citations of the BMR papers that apply it to transformers, attention heads or KV cache (not found so far)?
10. Does the selective-confidence effect (99.8% on the top half by marginal likelihood) hold with LLM-derived or code-derived evidence scores for retry allocation?

## Gap search results

Gap searcher run 2026-12-07. Evidence in evidence_d.jsonl (d01 to d17); claims K13, K15, K16 amended, K21 to K27 added. Semantic Scholar and OpenAlex were rate-limited that day, so forward-citation lists could not be pulled; arXiv full-text search and Europe PMC were used.

1. Evidence-ratio pruning vs LRU, FSFM, no pruning at equal tokens: STILL OPEN as the exact test. Partial: bounded stores beat unbounded (STRATA 72.9 vs 70.7; Hippo 83 vs 270 and 665 entries, +14 to +16 over its append-only variant), and rewrite-style consolidation can fall below no memory (2605.12978). None uses an evidence ratio or LRU as arm.
2. When pruning hurts: PARTLY CLOSED. Over-pruning measured as regret 13.2% unprotected vs 4.8% protected (STRATA); 3 of 64 BMR agents (4.7%) locked into a wrong model for good (Friston 2017). Early-block cost and dependence on store size or threshold are not quantified.
3. Threshold without tuning: PARTLY CLOSED. Anchor's with/without-lesson action-shift (Jensen-Shannon) is an LLM-computed likelihood stand-in, but its thresholds (0.05, 0.12 bits) are hand-set and it needs token probabilities. The original rule is delta F <= -3 (Bayes factor 0.05). Model-dependence of optimal size (IBM paper) argues against one fixed threshold.
4. Commit-on-evidence vs voting: PARTLY CLOSED. Adaptive-Consistency (posterior over 0.95) cuts samples up to 7.9x at under 0.1% accuracy drop. The wrong-commit rate for LLM hypothesis sets is still unmeasured; the sim figure is 1 of 64 (2025) and 3 of 64 (2017, different task).
5. Growth rule vs write-always: PARTLY CLOSED. Hippo (compare against existing memory, merge or add) beats its append-only variant by 14 and 16 points; 2605.12978 finds agent-gated consolidation doubles forced consolidation. No test of grow-then-prune against each alone.
6. Offline sleep vs online pruning: STILL OPEN. The 2017 paper itself runs online reduction after every trial, so offline is not required. Physical sleep data (de Vivo 2017 about 18% ASI shrink, largest 20% spared; Diering 2017 conflicting) show heterogeneous down-scaling, not evidence-ranked pruning. Original Science papers were not opened.
7. Outside replication of the insight sim: STILL OPEN. None found. BED-LLM remains the only LLM transfer of the information-gain term.
8. What the 2017 paper reported: CLOSED. Opened full text. It is a colour-cue rule task, not three balls: 32 trials, BMR before trial 12 with delta F <= -3, 64 agents reach about 100% near trial 10 with reflection, 36 candidate models, 3 of 64 superstitious. Earlier notes that cite "original 3-ball numbers" from 2017 are wrong; the three-ball task belongs to the 2025 paper.
9. Forward citations to transformers, heads, KV cache: STILL OPEN (absence). arXiv search lists 11 BMR papers, none on language models; 2309.12095 covers vision transformers only; 2611.27794 is a name collision. Citation graph not retrieved.
10. Selective-confidence effect with LLM/code evidence: STILL OPEN. No direct test; Anchor's shift score is the nearest candidate signal.

New cautions from this pass: the abstract of 2605.12978 says GPT-5.4 "fails on 54%" while its body says it fails on 46% and falls to 54% accuracy (use the body); STRATA and Hippo are authors' own benchmarks with small margins; the IBM subset gain over all guidelines (about 4 points) is near its own noise level.
