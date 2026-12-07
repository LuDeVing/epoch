# Critique: D04.07 Informal logic of natural-language deduction (cross-check)

Scope: evidence_a/b/c.jsonl (79 lines, no evidence_d.jsonl existed). Claims in claims.jsonl (K01-K21).

## Numbers re-opened this session (all against source text)
1. ARCT human 79.8% (SD 16.2), trained 90.9% (SD 11.4), 1,970 instances, random .491, best .560: confirmed (arXiv 1708.01425).
2. Niven and Kao: BERT 77% peak, warrants-only 71%, "not" cue 61% right on 64% coverage, adversarial 53%: confirmed (1907.07355).
3. Feng and Hunter ARCT .276/.292/.480/.496/.560 and ANLI .496/.520/.624/.660/.716: confirmed (2603.06114, Table 3).
4. Ku et al. single .7928, simultaneous .8446, sequential .8694, LSTM .7050, RoBERTa .7564: confirmed (ACL 2025.argmining-1.6).
5. Ryu et al. 80.6% inductive, 81.6% informal fallacies unfaithful, 44.2% misrepresented premises, 8.15 premises, 40.94% implicit: confirmed (2603.17432).
6. Quan et al. direct autoformalisation solver-pass 0.00; GUARD leakage 2.07/1.82 vs 24.58/21.70; first-try validity 35.0/36.0 vs 25.0/26.1: confirmed (2609.16991).
7. JustLogic: Llama3-70B 53.1/64.6, GPT-4o 53.8/65.6, o1 72.9, R1 80.9: confirmed; the paper also reports a higher top score (88.8%, a newer model) not in c10. FOLIO prior-knowledge gap 9.6% vs 0.4%: confirmed (2501.14851).
8. Saparov and He 93.2% strictly valid, 2.4% broadly, 5.9% invalid: confirmed as stated; note these sum to over 100% in the source wording (2.4% non-atomic overlaps). Treat as approximate (2210.01240).
9. Eisape: best LM about 75%, 27 of 64 valid: confirmed (2311.00445). "Humans about 50%" is the abstract-level summary.
10. Habernal and Niven and Kao "R and W jointly entail not-C" design leak: consistent with source description.

## Corrections and caveats
- Feng and Hunter "entailment accuracy" is accuracy on items whose label is entailment only (250 entailment items per setting), i.e. recall of the entailment class, not balanced accuracy. Evidence b24 said "below-chance entailment accuracy"; that is misleading. A .276 score means the system labelled 72% of true entailments as non-entailment with no premise, not that it is worse than a coin on a balanced task. The absolute numbers cannot be compared with ARCT warrant-choice accuracy (.79 to .87).
- Feng and Hunter thresholds (m, c) are tuned per dataset ((0.55,90) ANLI, (0.65,90) ARCT), so gains include tuning.
- Ku et al.: .8694 is the best of several debate settings; the .7928 single-agent is without CoT. Compare with trained humans .909, untrained .798. The test set is the original 444 items that still contain the "not" cue. No adversarial-set LLM result exists in the evidence.
- Saparov and He's percentages are for InstructGPT/GPT-3-class models; not current.

## Contradictions and tensions
- Methodological deductivism (a06, a07) versus Ryu et al. (a21): reconstructing everything as valid misrepresents inductive arguments in 80.6% of cases. These agree on a point: the deduction frame needs an argument-type gate.
- Validity versus faithfulness: Quan (a18) and Ryu (c14) both show validity can be raised without faithfulness. GPT-5.2 validity 51.7 to 80.8 while faithfulness 46.2 to 48.8.
- ARCT: Habernal reports near-chance models; Niven and Kao reports 77%, then collapse. Ku reports ~79-87% with LLMs. Whether LLMs rely on the same cue is not tested.
- Human disagreement (b14, c18, a26) means "ground truth" implicit premises are partly arbitrary; benchmark accuracy against one gold warrant is capped.

## Weak spots
- Only a few independent groups: the LLM-premise results rest on Feng and Hunter (three related papers, same pipeline), Quan et al. and Ryu et al. (both 2026, single replication each). No independent replication of any 2026 LLM number.
- Groarke's own 1999 paper and Bermejo-Luque 2020 were not opened (a04, a10). The theory side rests on SEP and secondary reviews (Shecaira, Xie).
- There is no human experiment testing whether added-premise reconstruction improves judgement of real arguments; all empirical work is about machine reconstruction, so the claim "deductive reading is a useful method for an agent" has no direct test.
- Most 2026 papers are preprints; arXiv ids and numbers may change.

## Seen only in snippets (opened:false)
a04 (Groarke 1999), a10 (Bermejo-Luque 2020), a23 (Niloy et al. enthymeme survey), c19 (Sviridova et al.), c20 (enthymeme survey), c21 (Betz et al. 2021).

## GAPS (most decision-relevant first)
1. Does a reconstruct-then-audit step (add premise, rate its truth, then judge) beat direct judgement of argument quality or fallacy detection for an LLM at equal tokens? No study compares them.
2. Do LLMs on ARCT still rely on the "not" cue? Run or find LLM results on the Niven and Kao adversarial set.
3. How often do LLM-added premises smuggle in the conclusion (leakage) in free-form settings, and does a faithfulness critique transfer outside Debatepedia and ARCT?
4. Can an argument-type gate (deductive, inductive, abductive, fallacious) before reconstruction be learned cheaply, and what is its accuracy? GAAR's gate numbers need opening.
5. What is the optimal number of added premises (Microtext peaked at four) on other datasets, and is saturation a property of the SAT checker or of the LLM?
6. Does sampling several candidate bridge premises and measuring their disagreement predict error (given annotator disagreement of 37%)?
7. Do believable added premises raise acceptance of invalid arguments in LLMs (belief bias applied to reconstructed premises)?
8. Groarke 1999 and 2026 primary text: what exact criteria limit the added premise, and how do they map to guardrails G1-G12?
9. Do human studies show that making implicit premises explicit improves argument evaluation by students or experts (education literature on critical thinking)?
10. How well do reasoning models (o1 class, R1) do on open-ended reconstruction compared with multiple choice, by the same metric?

## Gap search results (evidence_d.jsonl, d01-d18)

Search limits: WebSearch budget was exhausted; Semantic Scholar and OpenAlex returned 429. Work was done through arXiv listing pages (fetch) and full PDFs. Groarke 1999 and Bermejo-Luque 2020 could not be opened (publisher pages 404 or 403).

1. Reconstruct-then-audit vs direct judgement at equal tokens: STAYED OPEN. Closest are Ryu et al. (training-time, d03) and MISSCI (classification given a supplied premise 0.74-0.77 vs 57% when it must write it, d05). No equal-token inference comparison exists.
2. LLMs on the adversarial ARCT set: STAYED OPEN. Four arXiv queries found no such paper (d18).
3. Leakage in free-form settings: PARTLY CLOSED. MISSCI (d05) shows free-form reconstruction transfers beyond Debatepedia/ARCT but did not measure leakage. New finding: Feng and Hunter's ARCT/ANLI evaluation uses LLM-written helpful vs unhelpful chains, and the Microtext premises were generated knowing the gold label (d06, d07). K08 downgraded to contested; K09 to single-source.
4. Type gate: PARTLY CLOSED. GAAR's gate is a prompted fallacy-detection stage with no stand-alone accuracy (d01); end-to-end win rates 73.61/67.11/56.25% (d02). Singh et al. show gates tested on standard fallacy benchmarks look better than they are: 16.6% vs 58.9% flag rates (d04).
5. Optimal number of added premises: STAYED OPEN. Only Microtext peaks at 4 (d07), confounded by label-conditioned generation and one LLM.
6. Bridge disagreement as an error predictor: STAYED OPEN, with context. PWAL (d08) shows errors persist under exact marginalisation; human enthymeme agreement alpha 0.367-0.453 (d09, d10). No study links spread to error.
7. Belief bias on reconstructed premises: STAYED OPEN. Reasoning models are near ceiling on belief-inconsistent syllogisms (d13) and less swayed than humans by source cues (d11), and flagged flaws are not always used (d12), but nothing tests believable added premises.
8. Groarke criteria: PARTLY CLOSED via SEP (d14): deductive warrant, charity, logical minimum, bridge assessed for acceptability. Primary text still unopened.
9. Human education evidence: PARTLY CLOSED. General effects only: g+ 0.30 (341 effects), argument visualisation g 0.87 adjusted (d15-d17). No study isolates implicit-premise making.
10. Reasoning models on open-ended reconstruction: PARTLY CLOSED from Ryu et al.: more reasoning raises validity (51.7 to 80.8) but not faithfulness (46.2 to 48.8). No same-metric multiple-choice comparison.

Claims changed: K08 contested, K09 single-source, K11/K14/K01/K02/K03/K16 evidence added; K22-K29 new.
