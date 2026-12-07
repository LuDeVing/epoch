# Informal logic of natural-language deduction: what we don't know and should test

*Candidates for the schema that are not established. Nothing here goes into SCHEMA.md until its test passes. Source: DEEP.md, claims.jsonl, critique.md in this folder.*

## Test before adding

| ID | What we don't know | If it works, we add | Schema part | Evidence so far | Test (arms at equal tokens; items; metric) | Add if | Priority |
|---|---|---|---|---|---|---|---|
| D04.07-U1 | Does reconstruct-then-audit (name bridge, rate it, then decide) beat direct judgement? | A "name and rate the bridge" step on logic and argument items | S2 / O | K03 contested; a06, a07, d03; no equal-token study | Plain vs vote vs reconstruct-audit; 150 enthymeme and argument-quality items; accuracy | Gain of 3+ points over the best of plain and vote, on 2 item sets, same tokens | High |
| D04.07-U2 | Do LLMs still use the "not" cue on ARCT? | A mirrored-set check for every logic gain | G3 note | K06 established for BERT; K25 open for LLMs; d18 | ARCT original vs adversarial (444 each); plain arm; accuracy and accuracy on "not" warrants | Adversarial drop of 8+ points means cue use; adopt the mirrored-set check always | High |
| D04.07-U3 | Does a separate faithfulness critique cut premise leakage in our reconstructions? | A critique pass whenever the model adds an assumption | G / S5 | K10 single-source (24.58% to 2.07%); a17-a19 | With vs without critique; 100 reconstruction items; leakage rate and accuracy | Leakage falls 10+ points without losing 2+ points accuracy at equal tokens | High |
| D04.07-U4 | Can a cheap argument-type gate separate deductive, inductive and fallacious text? | A type gate in S0 before any reconstruction | S0 / S1 | K11, K22 single-source (d01, d02); K23 warning (d04) | Gate vs no gate; 150 labelled arguments incl. scheme-matched valid; gate accuracy and final accuracy | Gate accuracy 80%+ on scheme-matched pairs and +3 points final accuracy | Med |
| D04.07-U5 | Does disagreement across sampled bridges predict error? | Spread as a trigger for S5 or a low-confidence flag | G4 / S7 | K29 single-source (d08); K14 human-only (d10) | 5 bridges per item, 100 items; AUC of spread vs error | AUC 0.65+ and a spread-triggered retry beats a flat retry at same tokens | Med |
| D04.07-U6 | Is there an optimal number of added premises? | A cap of N added assumptions per item | G12 | K09 single-source (a15, d07; Microtext peak at 4, one LLM) | 0 to 6 added premises, 100 items; accuracy and unfaithful rate | Clear peak or plateau on 2 item sets; cap set at the plateau | Low |
| D04.07-U7 | Do believable added premises raise acceptance of invalid arguments in LLMs? | Rate bridge truth separately from validity; hide believability | G / S4 | K16 established for syllogisms (older models); d13 near ceiling; untested on added premises | Believable unsupported vs unbelievable supported bridges; 120 items; acceptance rate | Acceptance gap 10+ points, and separation closes half of it | Med |
| D04.07-U8 | Does a one-call challenge to the bridge beat voting at equal tokens? | A "challenge the bridge" call in S5, outside debate (G9) | S5 (G9 check) | K07 single-source; c06, c07 (+5 to +7.7 points, one model, no vote control) | Single vs 3-vote vs challenge call; 100 ARCT-like items; accuracy | Challenge beats vote by 3+ points; otherwise G9 stands | Low |
| D04.07-U9 | Does naming the audience or worldview change the best bridge and the verdict? | An audience field in S1 | S1 | K19 single-source; a27, a26 | Reconstruct under 2 stated worldviews; 80 items; verdict flip rate | Flip rate above 15% and the named-audience arm improves accuracy | Low |
| D04.07-U10 | Does an act-on-the-flag rule help (weak bridge flagged, confidence lowered, revision triggered)? | A code rule: a flagged weak bridge triggers S5 | G2 / S5 | K28 single-source; d12 (20.36% changed despite detecting; small open models) | Flag ignored vs flag acted on; 50 flagged items; final accuracy and flip rate | +3 points accuracy and fewer harmful flips | Med |
| D04.07-U11 | Does writing the bridge first help naming the flaw? | A write-the-bridge step before fault-finding | O | K24 single-source; d05 (+15 to +20 only with the gold premise, old models) | Self-written bridge vs none; 100 fallacy items; accuracy at equal tokens | +4 points with a self-written bridge (gold-bridge gain does not count) | Med |
| D04.07-U12 | Is the LLM-premise gain real once leakage is removed? | Premise generation plus check as an operator | O | K08 contested; a14, d06, d07 (entailment recall only, label-conditioned generation) | Balanced set; LLM bridges vs no bridge vs equal-token extra sampling; balanced accuracy | Gain of 3+ points over extra sampling on balanced items | Med |
| D04.07-U13 | Does a premise-dependence check (delete each premise, rerun) catch unfitted proofs? | A deletion test in S4 for text proofs | G3 / S4 | K10 single-source; a17, a18 | Deletion test on 100 LLM proofs with known leaks; detection rate vs false alarm | Detection 80%+ with false alarms under 10% | Med |

## Open questions we cannot test on our bench yet

- Groarke 1999 and 2026 primary text. Unblock: library access or an author preprint. Then map each criterion to G1-G12.
- Independent replication of Feng and Hunter, Quan et al., and Ryu et al. Unblock: released code and data, and their datasets on our bench.
- Whether making implicit premises explicit improves human judgement. Unblock: a human study; out of scope.
- Reasoning-model results on open-ended reconstruction with the same metric as multiple choice. Unblock: a shared metric and a judge model with known error.
- Faithfulness judge reliability. Unblock: a human-checked sample (Ryu used 120 pairs, judge 89.2% accurate).
- Gold bridges are partly arbitrary: human agreement caps accuracy (alpha 0.367 to 0.453). Unblock: multi-gold sets.

## Order to run

1. D04.07-U2 (adversarial ARCT): cheapest, and it decides whether any ARCT-style number can be trusted.
2. D04.07-U1 (reconstruct-then-audit vs direct): the central gap with no study at all; its answer decides how much else is worth testing.
3. D04.07-U3 (faithfulness critique vs none): the strongest measured effect (leakage 24.58% to 2.07%) and cheap to run in our existing loop.
