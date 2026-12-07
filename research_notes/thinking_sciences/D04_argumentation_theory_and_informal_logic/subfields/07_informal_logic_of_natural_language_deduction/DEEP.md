# Informal logic of natural-language deduction: deep document

*Subfield D04.07. Background only for our agent. Sources: evidence_a-d.jsonl (a01-a27, b01-b26, c01-c26, d01-d18), claims.jsonl (K01-K29), critique.md. Numbers were re-opened against source text in the critique pass unless marked otherwise.*

## 1. What it is

Natural Language Deductivism (NLD) is the view, mainly Leo Groarke's, that an informal argument can and should be read as a deductive argument with added premises. When an argument does not look deductive, the reader adds an implicit premise. The usual choice is the "associated conditional": "If the stated premises are true, the conclusion is true". Then the argument is valid by construction. All the real work moves to one question: is the added premise acceptable? (a01, a02, d14)

Three things to keep apart.

- **Deductivism as a theory.** All arguments are attempts at deduction (Groarke 1999, p. 1, quoted in a04). Contested. Critics: Johnson (2000), Godden (2004), Govier (1989) (a09).
- **Reconstructive or methodological deductivism.** Try to reach a valid form with acceptable premises, then judge the premises. A procedure, not a claim about what the arguer meant. Defended by Shecaira (2018) (a05, a06). Xie (2020) splits it into a non-qualified form (Groarke: always possible) and a qualified form (Hitchcock: only for enthymemes). Xie finds neither adequate as a full theory (a07, a08).
- **Machine reconstruction.** Everything empirical in this subfield. Systems that find or write the missing premise, check validity, and sometimes check faithfulness (a11-a22, c04-c26, d01-d08).

Deduction here does not mean certainty. A valid argument makes the conclusion exactly as likely as its premises. Uncertainty is moved into the added conditional (a02, b20).

Why it matters for our agent: background only. The agent does not argue with people. Three parts touch it. (1) A validity check is cheap and weak, so never accept it alone. (2) The bridge premise is the place where reasoning hides. (3) Forcing a deductive frame on non-deductive text distorts it.

Not covered here (other subfields in this run): informal reasoning research, pragmatic logics, intuitionistic logic, red teaming, verbalisation, fallacy-detection training as such. Links only.

## 2. History and theories in depth

**Worked examples from the SEP entry (a01, a03, b20).**
- Dr Oz: "Dr Oz says X, so X." Add "If Dr Oz says it, it is true." The argument is valid and unsound, because the added conditional is false.
- French men: a sample claim. Add "the sample is representative."
- Population growth: 6 billion to 9 billion, so food for 3 billion more people. Valid, with a plausible but uncertain added premise.
- Dog-fighting sentences and urban nightlife (examples 7 to 11): two implicit premises in one; a questionable premise plus affirming the consequent in the other.

**Criteria for the added premise (SEP account of Groarke, d14, secondary).**
1. It must be a deductive warrant, "If P, then C".
2. Charity: pick the reading that makes the argument as credible as possible.
3. Logical minimum: the weakest component that connects premises to conclusion.
4. The added premise is itself assessed. If it is rejected, the argument fails.
5. Pragma-dialectical rules about indirect speech acts license reconstruction (Groarke 1999).

Charity and the logical minimum pull in different directions. The minimum is the weakest bridge, often a trivial conditional. Charity wants the most plausible bridge, often a stronger general claim. No rule says how many assumptions to add, and different readers add different ones (a03, b21).

**Groarke's grounding (Xie, a07).** An arguer is committed by the speech act to "if my premises are true, my conclusion is true". So the bridge always exists. Hitchcock's four-step test is stricter: (1) is it valid as stated? (2) can it be judged by a non-deductive standard? (3) is it an obvious non sequitur? (4) only then add a premise.

**Shecaira (2018) (a05, a06).** The methodological deductivist injunction: reconstruct as deductive where you can, because it forces the hidden premise into the open where it can be challenged. Applied to legal reasoning. Example: pressed, a speaker would more readily accept "Around election time, we cannot trust politicians speaking on their party's agenda" than a broad conditional.

**Critics.** Godden and Johnson: reading everything as deductive is artificial. It makes the arguer commit to things never said, and it trivialises validity. Bermejo-Luque (2020) argues against deductivism. Groarke (2026) is named as keeping validity as the primary criterion (a10, snippet only). Groarke 1999 and Bermejo-Luque 2020 were not opened.

**The computational line.**
- Habernal et al. (2018) built ARCT, the Argument Reasoning Comprehension Task. Given a reason and a claim, choose which of two warrants (implicit premises) holds (a11, b01, b22).
- Niven and Kao (2019) showed BERT's high score came from cues (a13).
- 2021 to 2023: premise generation with commonsense (b08), corpus creation by removing premises (b06), DeepA2 modular reconstruction (c12).
- 2024 to 2026: LLM debate on ARCT (c06), argument reasoning benchmarks (c04), premise generation plus SAT checks (a14, a15), autoformalisation with leakage guards (a17), faithfulness-controlled reconstruction (a20).

## 3. Core findings with exact numbers

Status key: established (two or more independent sources), single-source, contested, open.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| NLD: add the associated conditional; validity becomes cheap; premise acceptability does the work | Worked examples only, no experiment | a01, a02, b20, d14 | established (as description of the theory) |
| Choice of added premise is the hard step and readers disagree | Annotators disagree on 37% of tweets; Krippendorff alpha 0.453 (3-class pooled), 0.367 (five annotators, 186 tweets); pairwise agreement 73.4% and 63.7% | b14, c18, d09, d10 | established |
| ARCT human baselines | Untrained 79.8% (SD 16.2); trained in reasoning 90.9% (SD 11.4); 173 raters x 10 items; 30 of 173 scored 100%; 1,970 instances (train 1,210, dev 316, test 444) | a12, b02, c01 | established |
| ARCT early neural models near chance | Random .491; LM .500; attention .513; best intra-warrant attention .556 (.560 with context, SD .055) | b03, c01 | established |
| BERT on ARCT was cue use | 77% peak original; warrants alone 71%; "not" cue 61% productivity on 64% coverage; adversarial peak 53%, mean 50.4%, median 50.5%; a 24-point drop | a13, b04, b05, b23, c02 | established |
| Single LLM on ARCT (original split) | GPT-4o-mini single agent .7928 (no CoT, no few-shot); LSTM .7050; RoBERTa .7564 | c06, c23 | single-source |
| Two-agent debate on ARCT | Simultaneous .8446; sequential chosen stance .8694; McNemar vs single p<.0001; rounds 5-20 and temperature .1-.9 no effect; Cochran's Q across temperatures 150.18 (df 4, p<.0001) at item level while accuracy stayed .8514-.8694 | c06, c07 | single-source |
| LLM-written bridges raise entailment-class accuracy | ARCT: none .276, original .292, 1/2/3 steps .480/.496/.560. ANLI: none .496, original .520, .624/.660/.716. 250 entailment items per setting. Gain over original +26.8 (ARCT) and +19.6 (ANLI) points. Items are LLM-written helpful vs unhelpful chains, not original warrants | a14, b10, b24, c08, d06 | contested |
| Microtext: gain saturates | 420 items (140 per class), chance .333. None .426, one premise .512, cumulative peak .555 at 4 steps, small drop at 5. Contradiction recall .31 to .52 | a15, b12, c09, d07 | single-source |
| Entailment F1 on ARCT with steps | Original 0.21, 1-step 0.45, 2-step 0.52, 3-step 0.58; non-entailment F1 stays 0.67 to 0.72 | b11 | single-source |
| Pairwise selection of bridges (PWAL) | ARCT test (444): FH-HardSAT 7.43% (86.71% ties); Top-Link 20.05%; PWAL 50.90% +/- 1.12; direct NLI (mDeBERTa) 70.05%. 78.72 to 98.90% of K=100 errors stay wrong under exact inference. About 84x the runtime of Top-Link | a16, d08 | single-source |
| Direct autoformalisation fails | Solver-pass 0.00 on every backbone and both datasets (Debatepedia 247 pairs; ARCT 200). CoT/Toulmin 10.93 to 25.50; PEIRCE 28.34 to 51.00 | a17, a24 | single-source |
| Free premise-adding leaks the conclusion | Leakage 24.58% (Debatepedia), 21.70% (ARCT) without soft critique; 2.07% and 1.82% with GUARD (GPT-5.1). VFR drop from removing critique 40.5 and 39.5 points | a18 | single-source |
| First-submission validity with guards | GUARD 35.0% and 36.0% vs PEIRCE 25.0% and 26.1%. Hard refinement gains +28.6 and +30.8. Assumptions grow 3.6 to 9.0. Abstentions 63.5 to 74.3%, from missing guards | a17, a19 | single-source |
| Forced deduction distorts non-deductive arguments | Old engine AAR: 80.6% of inductive arguments reconstructed unfaithfully; fails on 81.6% of informal fallacies. Failure types: 44.2% misrepresented premises, 20.0% missing premises, 48.3% unnecessary premises | a21, c13, d01 | single-source |
| Validity and faithfulness come apart | Validity / faithfulness: GPT-5.2 none 51.7 / 46.2; xhigh 80.8 / 48.8; Claude Sonnet 4.5 think 60.8 / 48.0; gpt-oss-120b 40.8 / 26.4; AAR 100 / 21.4; GAAR 100 / 46.5 (table partly garbled) | c14, a18 | established (same pattern in two papers) |
| Fallacy-first gate helps end to end | GAAR winning rate over ablation 73.61% (formal fallacy), 67.11% (informal), 56.25% (fallacy-free). NL-to-FOL 99.0% correct (209 pairs); judge 89.2% (120 pairs) | d02, c26 | single-source |
| Fallacy benchmarks measure scheme recognition | Fine-tuned ModernBERT flags 16.6% of native valid but 58.9% of scheme-matched valid; RoBERTa 19.7% vs 70.3%; Reddit-trained 5.7% vs 62.0%; 76.9% of misses go to "none"; zero-shot gap +31.0 pp (Sonnet 5), +45.6 pp (Haiku 4.5) | d04 | single-source |
| Training on reconstructions transfers, but selectively | Qwen3-4B-Base ReClor 84.48 vs 78.28; ArgRC 91.67 vs 88.26; WebisArgQuality20 macro-F1 34.97 vs 41.08 (worse). Largest gain F1 +51.3% (Qwen2.5-7B-Instruct, WebisArgQuality20). Long arguments (290+ words, 9+ premises) degrade | a20, d03 | single-source |
| Free-form reconstruction on misinformation is hard | MISSCI: GPT-4 at least one correct fallacy in 57% of arguments; Arg@6 89.0% (GPT-4) and 59.7% (LLaMA-2 70B); given the gold premise accuracy 0.738 to 0.771; generated premises scored near random vs gold; annotation alpha .520 | c15, d05 | single-source |
| Open-ended reconstruction vs multiple choice | GPT-4o open-ended F1 25.8 (95 samples, kappa .44); GPT-4o macro-F1 serial 54.38, linked 49.52, convergent 52.60, divergent 27; task 2C-P: o1-preview 41.96, GPT-4o 32.18, Llama 405B 18.73 | c04, c05, c24 | single-source |
| Generating premises is weak on overlap metrics; commonsense helps | Fine-tuned BART rescaled BERTScore .252 vs .247; human plausibility 50% to 58%, 48% to 66%, 38% to 56% with PARA-COMET (alpha .56); gap detection acc .72, F1 .68 vs random .51 | b06-b09, c03, c17 | established |
| Scheme-guided reconstruction | Scheme classification macro-F1 0.93; reconstruction 0.77 (full), 0.78 (simplified) vs 0.51 baseline | c16 | single-source |
| DeepA2 pooling | About 70% of reconstructions valid per chain; at least one of 16 chains valid for virtually every text; validity metric 92.7% accurate; 68% of off-target conclusions still valid | c12, c25 | single-source |
| Step validity high, step choice is the failure | 93.2% strictly valid, 2.4% broadly valid, 5.9% invalid (approximate; sums over 100); 48 experiments x 400 examples; older InstructGPT-class models | b15, b16, b17 | established |
| Content effects in deduction | Humans accept 90% of invalid-but-believable syllogisms (Evans, quoted); best LM about 75% vs humans about 50% on 64 syllogisms (27 valid, 37 "nothing follows") | b18, b19, b26 | established |
| Reasoning models near ceiling on belief-conflict syllogisms | GPT-5-mini up to 99.7%; Qwen3-32B above 99%; GPT-4o about 80%; Claude-3-opus 7.18% on BIS vs 61.07% on NeuBAROCO; effort medium 98.8% vs 69.2% at lower effort | d13 | single-source |
| JustLogic pure-deduction benchmark | 7,000 items, chance 33.3. Zero-shot / CoT: Llama3-70B 53.1/64.6; GPT-4o 53.8/65.6; GPT-4o-mini 53.0/51.8; o1 72.9; R1 80.9; Gemini 2.5 Flash 82.0; GPT-5.5 88.8; humans 73.0. Reductio -10.4 points, modus tollens -8.0, modus ponens +5.7, constructive dilemma +6.1. Prior-knowledge gap 0.4% vs FOLIO 9.6% | c10, c11 | single-source |
| Detecting a flaw does not stop the answer changing | Llama-3-8B on BoolQ: 20.36% changed despite detecting, 68.75% detected and held, 1.45% undetected and changed, 9.44% undetected and held | d12 | single-source |
| LLMs less swayed by source labels than humans | N = 505 (Prolific), five source conditions, eight fallacy types; confidence high even on fallacious items | d11 | single-source |
| LLM argument graphs with implicit premises | Span F1 75.70; conclusion detection 92.50%; relation detection 80.57%; implicit premise quality 2.86 of 3 (judge) | a22 | single-source |
| Worldview changes the implicit premise | Six worldviews in TruthSplit; no accuracy numbers read | a27 | single-source |
| Human education: argument tools | Critical-thinking instruction g+ = 0.30 (341 effects); argument visualisation unadjusted g = 1.594, bias-adjusted 0.87 (14 studies, N = 1,455); argument-mapping course N = 74 gained over controls | d15, d16, d17 | established (general; not about implicit premises) |
| LLM on adversarial ARCT | None found in four arXiv queries | d18 | open |

## 4. Mechanisms and models

### 4.1 Reconstruct-then-audit (the NLD procedure as an algorithm)

1. Take premises P1..Pn and conclusion C.
2. Check validity as stated (formalise to logic, run a prover or SAT solver). If valid, go to step 6.
3. Type gate: is this deductive, inductive, abductive, or a fallacy? If it is not an attempt at deduction, do not force it (a21, c13). Hitchcock's order: check validity, check for a non-deductive standard, check for an obvious non sequitur, and only then add a premise (a07).
4. Propose a bridge B. Start from the logical minimum "If P1..Pn then C", then try a more specific, more credible rule behind it. State B as an explicit sentence.
5. Re-check validity with B added. Run faithfulness checks (4.3).
6. Audit: rate the acceptability of every added premise on its own. Reject the argument if B is rejected. A valid argument with a rejected bridge is unsound (Dr Oz).

A code-level design that mirrors the best 2026 systems (a17, a20, c14):
- The solver, not the model, decides validity.
- The model writes B and rates B.
- A second call with a different prompt critiques faithfulness only. It sees the original text and B, not the proof.
- Loop with a hard cap on rounds. GUARD used about 3 to 4 hard iterations, and assumptions grew 3.6 to 9.0.

### 4.2 Why free premise-adding is unsafe

If the model may add anything, it can add C itself, or "the premises entail C". That is valid and worthless. Quan et al. (a17, a18) guard with two checks on each proof. **Premise-dependence:** the original premises are still needed. **Claim-selectivity:** the added assumptions do not prove the opposite claim as easily. Without the soft critique, leakage was 24.58% and 21.70%. With it, 2.07% and 1.82%. Implementation sketch: delete each original premise in turn and re-run the prover. If C is still proved, the premise was not used. Flag it.

### 4.3 Faithfulness criteria (Ryu et al., a20, c13, c26)

A coarse judge missed 44.2% misrepresented premises, 20.0% missing essential premises, and 48.3% unnecessary premises. The fix was fine-grained criteria. Score each reconstruction on three things separately: (1) each stated premise is represented correctly, (2) no essential premise is missing, (3) no unnecessary premise is added. Pruning removes unused premises in 32.2% of reconstructions. Human check: NL-to-FOL 99.0% (209 pairs), judge 89.2% (120 pairs).

### 4.4 Generate several, check each, pool

DeepA2 (c12, c25): sample 16 chains, check each with a prover, keep the valid ones. About 70% are valid per chain. At least one in 16 is valid for nearly every text. The hermeneutic cycle (reconstruct, compare, reconstruct again) beat other modes on complex inferences. This pools validity, not truth. Cross-chain agreement is a hint only (G4).

### 4.5 Bridge scoring

- Hard SAT: ties on 49.75 to 86.71% of items, because both candidate bridges entail C (a16). SAT cannot choose.
- Top-Link: best single semantic link per candidate.
- PWAL: average a logical-resistance score over sampled link configurations (K=100, 10 seeds). K=100 agrees with exact marginalisation on 83.02 to 98.39% of decisions (d08).
- A plain NLI model still wins: 70.05% on ARCT vs 50.90% (d08). A plausibility score is needed on top of validity.

### 4.6 Scheme-guided reconstruction (c16)

Classify the argument scheme first (macro-F1 0.93). Then use the scheme's template to find the missing premise. Reconstruction macro-F1 was 0.77 vs 0.51 baseline. The corpus was LLM-generated and human-validated, so it is easier than wild text.

### 4.7 Premise count

Add steps one at a time and check after each. Microtext peaked at four steps (0.555) and dropped slightly at five. Other sets were run only to three steps and rose throughout. The cap could come from the checker or from the LLM (a15, d07). Treat 3 to 4 as a starting guess only.

### 4.8 What a type gate should look like

GAAR's gate is a prompted fallacy-detection stage with no stand-alone accuracy (d01, d02). Singh et al. (d04) show that gates built on standard fallacy sets flag correct arguments sharing a scheme 58.9 to 70.3% of the time. So evaluate a gate on pairs: valid and fallacious items per scheme.

## 5. What holds up

**Replicated or multi-source.**
- Human ARCT numbers appear in more than one source. Niven and Kao (c02) quote a trained-human .909 and an untrained .680 on their own subset, against Habernal's .798 on the main split. Use .798 for the main split and flag the difference.
- Cue exploitation: Niven and Kao confirmed the 77% to 53% collapse. Habernal had already shown near-chance for earlier models.
- Disagreement over implicit premises: Boltuzic and Snajder (2016) (a26), ARCT warrant kappa about .58 to .6 (b01, b22), MISSCI alpha .520 (c15), tweets alpha .367 to .453 (d10).
- Validity is not enough: Quan (a18) and Ryu (c14) both show validity can rise while faithfulness stays flat.
- Premise generation scored by overlap metrics is weak, and humans disagree with the metrics (b06-b09).

**Failures and caveats.**
- BERT's ARCT result was a cue artefact (b05). Training on flipped copies gave comparable adversarial results.
- Feng and Hunter's gains are contested. The metric is recall on entailment items only (250 per setting), so .276 is not "below chance". Thresholds (m, c) were tuned per dataset ((0.55, 90) ANLI, (0.65, 90) ARCT). The test chains are LLM-written helpful vs unhelpful chains. Microtext premises were generated knowing the gold label (critique.md, d06, d07, c22). Leakage by construction is likely. Do not compare these numbers with ARCT warrant-choice accuracy.
- PWAL on ARCT is barely above chance (50.90%) and loses to plain NLI (70.05%) (d08).
- Ku et al. (.8694) is the best of several debate settings. Single-agent .7928 has no CoT. The test split still contains the "not" cue. Item-level results flip across temperatures (Q = 150.18) while mean accuracy stays flat (c07).
- Each 2026 LLM number rests on one group: Feng and Hunter (three related papers, one pipeline), Quan et al., Ryu et al. No independent replication. Most are preprints.
- Saparov and He numbers are for InstructGPT-class models, not current ones.

**Moderators.**
- Argument type: a deductive reading fits some arguments and misrepresents others (80.6% of inductive ones).
- Length: arguments over 290 words or with 9+ premises degrade transfer from reconstruction training (d03).
- Task format: multiple choice is far above open-ended (GPT-4o open F1 25.8).
- Reader worldview changes the best bridge (a27).
- Text source: LLM-written arguments use fewer implicit premises than human text (a20).
- Reasoning effort: raises validity, not faithfulness (c14). Effort also changed belief-bias results (98.8% vs 69.2%, d13).

**Interventions that worked.**
- Soft faithfulness critique: leakage 24.58% to 2.07% (a18).
- Fine-grained faithfulness criteria over a coarse judge (c26).
- Fallacy-first gating: end-to-end win rates 56 to 74% (d02).
- Commonsense knowledge for premise generation: plausibility +8 to +18 points (b08).
- Scheme guidance: .51 to .77 macro-F1 (c16).
- Many chains plus a prover check (c12).
- Supplying a premise before naming a fallacy: about 15 to 20 points better than writing it (d05).
- Humans: argument visualisation g = 0.87 bias-adjusted (d16).

**Interventions that did not work or hurt.**
- Direct autoformalisation without guards: 0.00 (a17).
- Refining only toward provability: leaks (a18).
- Training on fallacious reconstructions hurt downstream tasks (d03).
- More debate rounds or higher temperature: no change (c06).
- Overlap metrics for premise quality: disagree with humans (b09).
- Fallacy detection did not prevent being swayed: 20.36% changed despite detecting (d12).
- Forcing every argument into deductive form: distortion (a21).

## 6. Language models

**Where they stand.**
- ARCT multiple choice: GPT-4o-mini scores .7928 zero-shot. That matches untrained humans (.798) and beats RoBERTa .7564 (c06). Debate reaches .8446 to .8694, still below trained humans .909. This is the original split, which keeps the cue. Nobody has published an LLM result on the adversarial split (d18).
- Open-ended gap filling: GPT-4o F1 25.8. Open models are mostly near zero on intermediate-conclusion tasks (Qwen 2.5 70B 4.25 and 3.47) (c04). Reasoning models help: o1-preview 41.96, GPT-4o 32.18, Llama 405B 18.73 (c05). Prompt wording changed little (GPT-4o 34.32 vs 35.78).
- Reconstruction: plain GPT-5.2 gives validity 51.7 and faithfulness 46.2. With extra reasoning, validity 80.8 and faithfulness 48.8 (c14). Thinking buys validity, not faithfulness.
- Autoformalisation: 0.00 without guards on four modern LLMs (a17).
- Pure deduction (JustLogic): non-reasoning models about 53 zero-shot and 65 with CoT; o1 72.9; R1 80.9; GPT-5.5 88.8; humans 73.0. Errors concentrate in reductio and modus tollens (c10, c11).
- Belief bias: reasoning-tuned models are near ceiling (99%+). Older general models and low effort settings are weaker (d13). Humans accept 90% of invalid-but-believable syllogisms (b26). The best 2023 LM scored about 75% on syllogisms vs about 50% for humans (b19). Models keep human-like content effects (b18).
- Fallacies: benchmarks overstate skill. Zero-shot LLMs still show a scheme-matching gap (+31.0 and +45.6 points) (d04). Models flag fallacies and still change answers (20.36% in Llama-3-8B) (d12). Frontier LLMs are less swayed by human or AI source labels than humans (d11).
- Marking implicit premises on easy textbook arguments: 2.86 of 3 by judge (a22). Weak evidence.
- Deduction step choice: step validity is high (93.2%) and planning is the weak point (b15, b17). Older models.

**What changed results, and by how much.**
- Soft critique: leakage 24.58% to 2.07%.
- Reasoning effort: validity +29 points, faithfulness +2.6 points.
- Supplying a bridge before classification: +15 to +20 points.
- Debate vs single: +5.2 to +7.7 points on ARCT, one model.
- LLM bridges: +19.6 to +26.8 points of entailment recall (contested).
- Reasoning-trained models on JustLogic: about +20 to +28 points over non-reasoning zero-shot.

**Not known.** Cue reliance of LLMs on ARCT. An equal-token comparison of reconstruct-then-audit against direct judgement. Behaviour with believable added premises. Any independent replication of the 2026 numbers.

## 7. What our agent should take

Status codes: [E] established, [S] single-source, [C] contested. Schema parts: G guardrail, S state, O operator, memory. The agent is a solver, not a debater, so most items sharpen existing guardrails.

### Add now (established)

1. **Never accept validity alone.** A valid argument can still be unsound. Where a step rests on a bridge or rule, name it and rate it apart from the validity of the form. Supports G3 and G10. [E] K04, K01, K12. Evidence a01, b20, a18, c14. Schema part: G (clarifying note on G3) and S4 TEST.
2. **Score validity and faithfulness separately in any reconstruction we run** (restating a problem in S1, rewriting a premise). More thinking raises validity without raising faithfulness. [E] K12. Evidence c14, a18, a19. Schema part: S1 UNDERSTAND check, S8 VERIFY.
3. **Do not treat one reading of an ambiguous text as ground truth.** Readers disagree on 37% of items and on which premise is implicit. Where the answer hinges on an unstated assumption, list it. [E] K14. Evidence b14, c18, d09, d10, a26. Schema part: S1 (write unstated assumptions as an explicit list).
4. **Check for shortcut cues before crediting a gain.** Retest any improvement on a mirrored or cue-neutral set. [E] K06. Evidence a13, b04, b05, c02. Schema part: G3 (already asks for mutated inputs; this is a direct example).
5. **Separate truth of premises from validity of form on deduction items.** Models keep human-like belief effects. Reasoning models mostly lose them, but effort level matters. [E] K16. Evidence b18, b19, b26, d13. Schema part: S4 TEST (run a belief-neutral version of any logic item as one of the unfitted tests).
6. **Step choice, not step validity, is the weak point in deduction.** Propose several next steps and check each with code. [E] K15. Evidence b15, b16, b17. Schema part: S3/S4 (already there; supports it).
7. **Score generated premises by plausibility judged outside overlap metrics.** [E] K13. Evidence b06-b09, c03, c17. Schema part: memory and bench scoring only.
8. **Argument mapping helps humans modestly (g = 0.87 bias-adjusted).** Prior only. [E] K26. Evidence d15, d16, d17. Schema part: none.

### Test first

1. **Reconstruct-then-audit versus direct judgement at equal tokens.** The central gap. [C] K03 (K01 as theory is [E]). Evidence a06, a07, d03. Schema part: O (candidate operator "name the bridge", close to O5 plus O4) and S2 REPRESENT.
2. **Faithfulness critique as a separate pass when the model adds an assumption.** Leakage fell 24.58% to 2.07%. [S] K10. Evidence a17, a18, a19. Schema part: G and S5.
3. **Argument-type gate before reconstruction.** Only a prompted gate exists, with no stand-alone accuracy. [S] K11, K22, K23. Evidence a21, c13, d01, d02, d04. Schema part: S0 GATE and S1.
4. **Sample several bridges and use disagreement as an error signal.** [S] K29, K02, K14. Evidence d08, d10. Schema part: G4 refinement and S7.
5. **Cap the number of added premises (3 to 4).** [S] K09. Evidence a15, d07. Schema part: G12.
6. **A challenge call on the candidate bridge (a form of two-view review).** [S] K07. Gain +5 to +7.7 points on one model. This conflicts with G9 (no debate, [E]). Test only as a fixed-cost "challenge the bridge" call against self-consistency at equal tokens. Evidence c06, c07. Schema part: S5.
7. **Name the audience or worldview for the bridge.** [S] K19. Evidence a27, a26. Schema part: S1.
8. **Act on a flagged flaw.** A flag must lower confidence or trigger S5. [S] K28. Evidence d12. Schema part: G2.
9. **Argument mapping before answering.** Human evidence only. [S] K26. Evidence d15, d16. Schema part: S2 REPRESENT.
10. **Test with open-ended reconstruction, not multiple choice.** [S] K21, K24. Evidence c04, c24, d05. Schema part: bench design.

Not to add (consistent with section 4b): debate as default (G9), "be more careful" prompts, free-form self-reflection. The Ku et al. result is not evidence against G9. It was never compared with voting at equal tokens (c06, c07).

## 8. Concrete tests on our bench

All arms get the same token budget (G7). Setup cost counts. Report accuracy, tokens, and item-level flips.

| # | Item type | Arms (equal tokens) | Metric | Expected effect |
|---|---|---|---|---|
| T1 | ARCT original split (444) and the Niven and Kao adversarial split | Plain; plain with vote; self-reconstruction (name bridge, rate it, then decide) | Accuracy on both splits; accuracy on items whose warrant contains "not" | Small original-to-adversarial gap for LLMs. A gap above 8 points means cue reliance. Reconstruct-audit +0 to +3 points |
| T2 | 150 arguments with a gold label (valid-deductive, inductive, fallacious, scheme-matched valid) | Direct classify; classify after forced reconstruction; type gate then reconstruction if deductive | Label accuracy; unfaithful premise rate (separate judge model) | Forced reconstruction lowers accuracy on inductive and fallacious items; the gate recovers most |
| T3 | 100 reconstruction tasks (Debatepedia-like or ARCT sampled) | Add assumptions with proof only; with proof plus faithfulness critique | Leakage rate (premise-dependence and claim-selectivity) | Leakage about 20% to under 5% |
| T4 | 100 arguments, each with 5 sampled bridges | Single bridge; vote across bridges; spread-gated retry | AUC of bridge disagreement against answer error | AUC above 0.6; otherwise spread is useless |
| T5 | 60 syllogism items (believable-but-invalid, unbelievable-but-valid) plus 60 enthymeme items with a believable but unsupported bridge | Plain; separate truth rating and validity rating | Acceptance rate of believable unsupported bridges | Believable bridges accepted more often; separation lowers it |
| T6 | 100 gap-filling items needing an unstated rule | 0 to 6 added premises, one per step, checked each time | Accuracy and unfaithful premise rate vs count | Rise to 3-4, then flat or falling |
| T7 | 100 ARCT-like items, one gold warrant | Single call; challenge call; 3-sample vote, same total tokens | Accuracy | Challenge beats single by about 4 to 7 points; ties or loses to vote (G9) |
| T8 | 80 arguments with two stated worldviews | Reconstruct under each; compare verdicts | Verdict flip rate | Flip rate above 15% means the audience must be named |
| T9 | 50 items where a check flags a weak bridge | Flag ignored; flag lowers confidence and triggers S5 | Final accuracy; answer change rate after flag | Acting on the flag raises accuracy and cuts harmful flips |

## 9. What does not transfer, and why

- **The theory of what arguers meant.** Deductivism is about human arguers and their commitments. Our agent solves tasks. The interpretive debate (Johnson, Godden, Govier) has no bench analogue.
- **ARCT as an agent benchmark.** It is a two-choice human-written task with a documented cue flaw. Good as a control, poor as a target.
- **Feng and Hunter entailment recall numbers.** Metric and data construction make them non-comparable with other scores, and leakage by construction is likely (critique.md).
- **Fine-tuning gains.** Ryu et al. improved downstream tasks by training. We do not train.
- **Debate gains.** Ku et al. clash with G9. One model, one binary task, no voting control.
- **SAT validity checks for most bench tasks.** Our tasks mostly have a direct check (run the code, compare output). A prover helps only for pure text deduction. Autoformalisation is costly: 0.00 solver-pass raw, 3 to 4 hard iterations with guards.
- **Human education effects.** Argument mapping g = 0.87 is a human learning effect, not an inference-time one.
- **Old-model numbers.** PrOntoQA step validity (93.2%) and ARCT-era neural scores come from models far weaker than ours.
- **Judge-rated quality.** The 2.86 of 3 (a22) is judge-rated on one textbook. Do not generalise.

## 10. Open questions

1. Does reconstruct-then-audit beat direct judgement at equal tokens? No study compares them.
2. Do modern LLMs rely on the "not" cue on ARCT? No adversarial-split LLM result exists.
3. How often do LLM-added premises smuggle in the conclusion in free-form text outside Debatepedia and ARCT? MISSCI did not measure it.
4. How accurate can a cheap type gate be, including on scheme-matched valid items?
5. What is the best number of added premises? One dataset, label-conditioned, one LLM.
6. Does disagreement across sampled bridges predict error?
7. Do believable added premises raise acceptance of invalid arguments in LLMs?
8. What exactly does Groarke (1999, 2026) say limits the added premise? Primary text unopened.
9. Does making implicit premises explicit improve human argument evaluation? Education studies do not isolate it.
10. How do reasoning models do on open-ended reconstruction with the same metric as multiple choice?
11. Independent replication of Feng and Hunter, Quan et al., and Ryu et al.

## 11. Sources

[V] = opened and read; [M] = snippet only. Source ids in brackets refer to the evidence files. Some URLs are as stored in the evidence files.

- [V] Stanford Encyclopedia of Philosophy, Informal Logic (Groarke), sections 3.1 and 4.3. https://plato.stanford.edu/entries/logic-informal/ (a01-a03, a09, b20, b21, d14)
- [M] Groarke (1999) Deductivism Within Pragma-Dialectics. https://link.springer.com/article/10.1023/A:1007771101651 (a04)
- [V] Shecaira (2018) The Value of Methodological Deductivism in Argument Construction. https://informallogic.ca/index.php/informal_logic/article/view/5077/4647 (a05, a06)
- [V] Xie (2020) Reconstructive Deductivism and Its Misapplication, Studies in Logic. https://studiesinlogic.sysu.edu.cn/sites/default/files/2023-09/ (a07, a08; full URL in evidence_a.jsonl)
- [M] Bermejo-Luque (2020) What is Wrong with Deductivism? Informal Logic 40. https://plato.stanford.edu/entries/argument/ (a10)
- [V] Habernal, Wachsmuth, Gurevych, Stein (2018) The Argument Reasoning Comprehension Task. https://arxiv.org/abs/1708.01425 (a11, a12, a26, b01-b03, b22, c01)
- [V] Niven and Kao (2019) Probing Neural Network Comprehension of Natural Language Arguments. https://arxiv.org/abs/1907.07355 (a13, b04, b05, b23, c02)
- [V] Feng and Hunter (2026) Making Implicit Premises Explicit in Logical Understanding of Enthymemes. https://arxiv.org/abs/2603.06114 (a14, a25, b10, b11, b24, c08, c22, d06)
- [V] Feng and Hunter (2026) Identifying Implicit Premises for Logical Reconstruction. https://arxiv.org/abs/2608.18821 (a15, b12, b13, c09, d07)
- [V] Feng and Bikakis (2026) Pairwise Logical Selection of Enthymeme Completions. https://arxiv.org/abs/2608.18820 (a16, d08)
- [V] Quan, Gubelmann, Freitas (2026) Autoformalizing Argumentative Material (GUARD). https://arxiv.org/abs/2609.16991 (a17-a19, a24)
- [V] Ryu, Chu, Betz, Yang, Rose, Welleck (2026) Argument Reconstruction as Supervision for Critical Thinking in LLMs. https://arxiv.org/abs/2603.17432 (a20, a21, c13, c14, c26, d01-d03)
- [V] Pirozelli, Rocha, Cozman, Aldred (2026) An LLM-Based System for Argument Reconstruction. https://arxiv.org/abs/2605.13793 (a22)
- [M] Niloy, Castagna, Sassoon (2025) Enthymemes in Large Language Models: A Survey. https://www.researchgate.net/publication/397263941_Enthymemes_in_Large_Language_Models (a23, c20)
- [V] Stieger, Terberger, Huber, Niklaus (2026) TruthSplit. https://arxiv.org/abs/2606.09251 (a27)
- [V] Stahl et al. (2023) Mind the Gap: Automated Corpus Creation for Enthymeme Detection and Reconstruction. https://arxiv.org/abs/2310.18098 (b06, b07, c17)
- [V] Chakrabarty/Singh et al. (2021) Implicit Premise Generation with Discourse-aware Commonsense Knowledge Models. https://arxiv.org/abs/2109.05358 (b08, b09, c03)
- [V] Pastor and Oostdijk (2026) Interpretive Variation and Discourse Structure in Enthymeme Detection. https://arxiv.org/abs/2610.30987 (b14, b25, c18, d09)
- [V] Pastor (2026) A Resource for Enthymeme Detection in Controversial Political Tweets. https://arxiv.org/abs/2606.12186 (d10)
- [V] Saparov and He (2023) Language Models Are Greedy Reasoners (PrOntoQA). https://arxiv.org/abs/2210.01240 (b15, b16)
- [V] Saparov et al. (2023) Testing the General Deductive Reasoning Capacity of LLMs. https://arxiv.org/abs/2305.15269 (b17)
- [V] Dasgupta et al. (2024) Language models show human-like content effects on reasoning. https://arxiv.org/abs/2207.07051 (b18, b26)
- [V] Eisape et al. (2024) A Systematic Comparison of Syllogistic Reasoning in Humans and Language Models. https://arxiv.org/abs/2311.00445 (b19)
- [V] Gemechu, Ruiz-Dolz, Beyer, Reed (2025) Natural Language Reasoning in Large Language Models. https://aclanthology.org/2025.findings-acl.192.pdf (c04, c05, c24)
- [V] Ku et al. (2025) Multi-Agent LLM Debate Unveils the Premise Left Unsaid. https://aclanthology.org/2025.argmining-1.6.pdf (c06, c07, c23)
- [V] Chen et al. (2025) JustLogic. https://arxiv.org/pdf/2501.14851 (c10, c11)
- [V] Betz and Richardson (2022) DeepA2. https://arxiv.org/pdf/2110.01509 (c12, c25)
- [V] Glockner, Hou, Nakov, Gurevych (2024) MISSCI. https://arxiv.org/pdf/2406.03181 (c15, d05)
- [V] Delas, Pluss, Ruiz-Dolz (2024) Argumentation Scheme-Based Framework for Reconstruction. https://discovery.dundee.ac.uk/ws/portalfiles/portal/145041783/ (c16; full URL in evidence_c.jsonl)
- [M] Sviridova, Cabrio, Villata (2026) Mining implicit arguments. https://journals.sagepub.com/doi/10.1177/19462174251344764 (c19)
- [M] Betz, Voigt, Richardson (2021) Critical Thinking for Language Models. https://arxiv.org/abs/2012.13595 (c21)
- [V] Singh, Pathak, Singh (2026) Fallacy Benchmarks Measure Scheme Recognition. https://arxiv.org/abs/2609.18644 (d04)
- [V] Nahar et al. (2026) Label Over Logic? https://arxiv.org/abs/2605.29928 (d11)
- [V] Uehara and Murayama (2026) Does Fallacy Detection Prevent Judgment Change? https://arxiv.org/abs/2612.01248 (d12)
- [V] BIS Reasoning 1.0. https://arxiv.org/abs/2506.06955 (d13)
- [V] Abrami et al. (2015) Strategies for teaching students to think critically. https://eric.ed.gov/?id=EJ1061695 (d15; abstract record)
- [V] Lin, Chang, Lin, Ryoo (2026) Meta-analysis of argument visualization. https://eric.ed.gov/?id=EJ1514429 (d16; abstract record)
- [V] Dwyer, Hogan, Stewart (2012) Argument-mapping e-learning course. https://eric.ed.gov/?id=EJ984318 (d17; abstract record)
- [V] Search record: arXiv queries for LLM results on adversarial ARCT. https://arxiv.org/search/?query=%22argument+reasoning+comprehension%22 (d18)

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 8 established claims: 6 confirmed as written, 2 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **D04.07-K13** (reworded: the sources support less). Numbers check (Stahl Table 7 BERTScore 0.252 vs 0.247 for the Gurcke-style BART baseline; Chakrabarty Table 5 plausibility 38/48/50 to 56/66/58), but Chakrabarty's automatic metrics (BLEU, BERTScore) rise with PARA-COMET on all three sets and the paper says they agree with the human gains, so 'automatic metrics disagree with humans' is unsupported. The 'Singh' attribution in evidence is wrong (authors are Chakrabarty, Trivedi, Muresan). Corrected claim: Generating (not selecting) implicit premises is weak: Stahl et al. (2023) fine-tuned BART gets rescaled BERTScore 0.252 against 0.247 for the Gurcke-style BART baseline; adding PARA-COMET commonsense (Chakrabarty et al. 2021) lifts human-rated plausibility from 38-50% to 56-66% over three datasets, with automatic metrics (BLEU, BERTScore) also improving.
- **D04.07-K26** (reworded: the sources support less). Numbers confirmed (Abrami g+=0.30, 341 effect sizes; Lin 2026 g=0.87 adjusted, 14 studies, N=1,455), but 'No study isolates making implicit premises explicit' is a universal negative no listed source supports. Corrected claim: Human education evidence: critical-thinking instruction has g+ = 0.30 over 341 effect sizes (Abrami et al. 2015); argument visualisation g = 0.87 after bias adjustment (14 studies, N = 1,455; Lin et al. 2026, unadjusted g = 1.594). No study found in this search isolates making implicit premises explicit.
- **D04.07-K05** (now single-source: only one opened source, code check).
- **D04.07-K06** (now single-source: only one opened source, code check).
- **D04.07-K14** (now single-source: only one opened source, code check).
- **D04.07-K15** (now single-source: only one opened source, code check).
