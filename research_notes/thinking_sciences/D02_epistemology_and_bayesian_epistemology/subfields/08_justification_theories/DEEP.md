# Justification theories: deep document

*Subfield D02.08. Sources: evidence_a-d.jsonl (ids a01-a28, b01-b27, c01-c25, d01-d17), claims.jsonl (K01-K19), critique.md in this folder. Key caveat up front: almost all philosophy evidence was read through Stanford Encyclopedia of Philosophy (SEP) summaries, not the original papers. No LLM study tests reliabilism, evidentialism or foundationalism by name. The mapping from LLM work to the theories is our reading.*

## 1. What it is

Justification theories ask what makes a belief justified, as opposed to merely true or merely held. Four families matter here.

- **Foundationalism.** Some beliefs are justified without resting on other beliefs. All others rest on them in a chain that ends in these basic beliefs. Motivation: the regress argument (a14).
- **Coherentism.** A belief is justified by fitting into a web of other beliefs. No basic beliefs. Motivation: no belief is self-standing (a18).
- **Reliabilism (Goldman).** A belief is justified if a reliable process produced it. Externalist: the believer need not know the process is reliable (a01, b06).
- **Evidentialism (Conee and Feldman).** A belief is justified if it fits the evidence the believer has. Internalist: evidence is fixed by mental states (a17, b11).

Why this is background for our agent. The agent is a scaffold around a language model. Its real questions are: which claims enter memory, how much weight each source gets, when agreement counts as support, and when a stated reason counts as a reason. Each theory gives a different answer to these. The empirical LLM work lines up with them loosely:

| Theory | Agent analogue | LLM work that resembles it |
|---|---|---|
| Foundationalism | Every answer rests on checkable base claims | Entailer (c05), Chain-of-Verification (c17) |
| Coherentism | Claims in a ledger must not contradict | BeliefBank (c01), ConCoRD (c02), REFLEX (b16), Maieutic (c07), self-consistency (c06) |
| Reliabilism | Weight a claim by the track record of its source or process | Calibration work (c09, c10, a20), source-discernment studies (d08-d11) |
| Evidentialism | A claim needs a named piece of evidence | Attribution and citation work (c12-c14, c18) |

The schema (SCHEMA.md) already holds the central lessons in different words: G4 (samples from one model are not independent; agreement is a hint), G10 (reasoning text is not evidence), G3 (a pass must be on something the answer was not fitted to), and section 4b (verbal confidence is not used to stop). This subfield mostly confirms those and adds one design hint: source and process tags in memory.

## 2. History and theories in depth

### 2.1 The traditional frame and Gettier
Justified true belief (JTB) was the standard account of knowledge. Gettier cases show JTB is not sufficient (a18). Examples in the literature: Hal, barn facades, Julia. This pushed epistemologists to look for a better account of justification, and to add conditions on knowledge. No numbers here. Relevance to the agent: a claim can be justified and true and still be right by luck, so a verify step should test the link between evidence and answer, not only the answer.

### 2.2 Foundationalism
- **Regress argument (a14).** To believe P on evidence E you must justifiably believe E, and justifiably believe that E makes P probable (Principle of Inferential Justification, PIJ). Clause 1 leads to infinite chains. Clause 2 leads to infinitely many chains. A finite mind needs stopping points or must accept scepticism. Infinitism (Klein 1998, Aikin 2011) accepts infinite chains. Pryor (2013b): concrete examples (feeling tired) are stronger support than the regress argument.
- **Strong foundationalism.** Basic beliefs are certain or infallible. Problem: too little survives, scepticism looms (b10).
- **Modest foundationalism and phenomenal conservatism (Huemer).** If it seems that P, you have some justification for P absent defeaters. Seemings are not beliefs (Muller-Lyer lines). Objections: too easy (fear of ghosts), and cognitive penetration (Siegel 2013) (a15).
- **Sellarsian dilemma (BonJour).** If an experience is propositional, it needs justification. If not, it cannot justify. Chisholm's doxastic conservatism hit the grains-of-sand and coin-out-of-sight counterexamples (a15).
- **Easy knowledge (Cohen 2002).** Using seemings to certify that seemings are reliable bootstraps cheaply. Closure cases: the table looks red, so it is not white under a red light (a16).
- **Reliabilism as externalist foundationalism (b10).** Undefeated outputs of reliable belief-independent processes are foundational.
- **Old AI foundationalism.** Pollock's OSCAR: beliefs rest on percepts or inference, with rebutting and undercutting defeaters (c24, not opened). Doyle's truth maintenance system (1979) tracks which beliefs support which and retracts dependents when a premise goes (c25, not opened).

### 2.3 Coherentism
- **Core view (a18).** Justification is a web. Objections: too demanding for ordinary thinkers; ignores perceptual input (Kim's chameleon); no contact with reality since fiction can be coherent. Harman (1986) proposed explanatory coherence.
- **Formal coherence measures (a13, b05).**
  - C0 = P(A and B) fails as a coherence measure.
  - C1 = P(all)/P(any) (Olsson, Glass). Tracks degree of agreement, ranges 0 to 1. It is 1 for any total agreement and never rises when a proposition is added (Koscholke and Schippers 2015).
  - C2 = P(all)/product of P(Ai) (Shogenji 1999). Tracks how striking the agreement is. n agreeing reports score 1/P(A)^(n-1), unbounded as n grows.
  - Koscholke and Jekel (2017): Douven-Meijs and Roche measures came closest to intuitive judgments.
- **Coherence from scratch fails (a09, b01).** Lewis, BonJour, Huemer (1997), Olsson (2002). If reports are conditionally independent and each alone gives no support (P(A|Ei) = P(A)), then P(A|E1,E2) = P(A). Three conditions (conditional independence, non-foundationalism, coherence justification) are jointly inconsistent. If each report has P(A|Ei) > P(A) (weak foundationalism), agreement does confirm A. Huemer (2011) weakens the independence condition.
- **Impossibility results.** Bovens and Hartmann (2003) (a11, b03): with fixed source reliability, no coherence measure is truth conducive, even ceteris paribus. Two three-proposition sets reverse their probability rank as reliability changes. Olsson (2005) (a12, b04): with endogenous reliability, no measure is both truth conducive and informative. Proof sketch: take S = <A,A>, pick two probability assignments with different coherence, set the reliability prior so the less coherent set is more probable.
- **Klein and Warfield (1994) (a10, b02).** Adding explanatory content (Tweety: bird, cannot fly, penguin) can raise coherence while lowering joint probability. Rebuttal (Bovens and Olsson 2002): condition on the reports and the claim fails. The dispute turns on a propositional versus a doxastic reading. Status: contested.

### 2.4 Reliabilism
- **Goldman (1979) (a01).** Founding paper. A belief is justified if a reliable process produced it. Base clause for belief-independent processes. Recursive clause for belief-dependent ones: conditionally reliable and fed by justified inputs. Threshold: "greater (presumably, quite a lot greater) than .50" (b06). Aim: a reductive account with no normative terms such as "evidence". Reading: frequency (actual world) or propensity (possible worlds).
- **Goldman (1986) (a02).** Comparative justification tracks comparative reliability. He attacks calibration as a reliability measure: an agent who gives credence 0.7 to everything and is right 70% of the time is perfectly calibrated and uninformative (b08).
- **Objections.**
  - Generality problem (a05, b07). One belief episode falls under many process types with different reliability numbers. Fixes: Alston 1995 psychological types; Beebe 2004 broadest homogeneous class; Lyons 2019 algorithm plus parameters; Comesana 2006 basing relation; Goldman says commonsense typing is enough. Rosch et al. (1976), as cited in SEP: of 540 responses, 530 to 533 converged on the same intermediate-level word. Jonsson (2013): subjects agreed on process verbs, and their reliability estimates correlated with justification judgments.
  - Clairvoyant Norman (BonJour 1980) and Truetemp (Lehrer 1990) (a03). A reliable faculty the believer has no evidence for seems not to justify. Related: Plantinga 1993, Lyons's implant.
  - New evil demon (Cohen 1984, Pollock 1984, Feldman 1985, Foley 1985) (a04). Demon victims have our experiences and unreliable processes, yet seem justified. Responses: approved lists, indexical reliabilism (Sosa, Comesana), denying justification (Williamson 2000, Pritchard 2012), normality reliabilism.
  - Bootstrapping (b09). A gauge can vouch for itself. Responses include defeat and evidentialist reliabilism (Comesana 2010).
- **Reliabilism for credences (a08, b08).** Reliability of a credence-producing process = average accuracy score, for example Brier (C(p) - T(p))^2. Dunn 2015 and Tang 2016 argue the Brier score penalises justified mid-level credences. Calibration (van Fraassen 1984) is attacked by Goldman 1986 and Tang 2016 as evidence-blind. Pettigrew 2021 gives an evidence-sensitive calibration view that avoids this. Status: contested (K14).

### 2.5 Evidentialism and hybrids
- **Evidentialism (a17, b11).** Justification is nothing over and above fit with the evidence one has (E1). Evidence is fixed by mental states (E2), so it is mentalist internalism. Experientialist form (2008): evidence is experience that represents p as true. Problem: stored beliefs. Williamson (2002): evidence is knowledge (E=K), so a brain in a vat does not share our evidence.
- **Synthesis (a07).** Goldman (2011): degree of evidential support plus proper causal generation. Example: Sally has forgotten her evidence that broccoli is healthy. The original quality of that evidence still matters (historical condition). Other hybrids: Comesana 2010 (no historical condition), Tang 2016, Goldberg 2018, Miller 2019, Pettigrew 2021, Beddor 2021.
- **Attribution as evidentialism for text (c14).** Rashkin et al. (2021) define Attributable to Identified Sources (AIS): a statement is attributable if a typical reader would affirm "According to P, s". This is a rating protocol, not a model. Attribution is not truth.

### 2.6 Experimental philosophy of epistemic intuitions
Weinberg, Nichols and Stich (2001) claimed that Truetemp and Gettier intuitions vary by culture and socioeconomic status. We did not open it (b13, d17). SEP (b12) says: reproducibility across x-phi is better than critics claimed, but some results replicate poorly. Gödel case: Machery et al. 2004, 31 Westerners and 41 East Asians, 56.5% vs 31.5% causal-historical answers; direct replications mixed. Cova et al. (2021): a free-will "compatibilist" rate of 66% in the original was notably lower in replication. PhilPapers lists 312 of 3,389 x-phi entries as epistemology (Jan 2025). Status: contested (K15). It does not change the design.

## 3. Core findings with exact numbers

Status key: established = two or more independent sources; single = one source; contested = sources disagree or method is disputed. Claim ids from claims.jsonl.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Reliabilism is vulnerable to generality, Norman/Truetemp and evil demon cases; no consensus fix | Threshold "quite a lot greater than .50"; no data | a01, a03-a05, b07, b09 (SEP) | Established (philosophy) K01 |
| Coherence from scratch fails; coherence needs credible sources | P(A|E1,E2) = P(A) under independence and zero individual support | a09, b01 (Huemer, Olsson via SEP) | Established K07 |
| No coherence measure is truth conducive under fixed reliability | Rank reverses at some reliability level | a11, b03 (Bovens-Hartmann) | Established K07 |
| Coherence can lower joint probability while rising | Tweety case | a10, b02 | Contested K08 |
| Paraphrase consistency of masked LMs is poor | BERT-base 58.5 (main table) or 58.2 +-23.9 (improvement table); BERT-large 60.9; RoBERTa-base 52.1; RoBERTa-large 56.3; best 61.1; ParaRel 328 paraphrases, 38 relations; capital-of 92% vs owned-by 44%; consistent-and-correct only 27-30% | c04, a21, b14 (Elazar 2021) | Established K03 |
| Consistency fine-tuning gives small gains | 58.2 to 64.0 consistency (+5.8); accuracy 45.6 to 47.4; consistent-accuracy 27.3 to 33.2 | b14, b27 | Established K03 |
| External belief store with MaxSAT constraints beats fine-tuning | Macaw/T5-large: F1 raw 69.3; constraints 85.8; feedback + constraints 86.6; consistency 72.5 to 96-97; off-topic feedback no gain (72% F1) | c01, a22, b15 (BeliefBank) | Established K04 |
| NLI model can replace hand-written constraints | BeliefBank +8.1 F1 (Macaw-Large), about 7 (Macaw-3B); ConVQA LXMERT +5.0 acc, +4.9 consistency; ViLT +2 acc, +5.9 consistency | c02, a23 (ConCoRD) | Established K04 |
| Belief graph with backward chaining raises consistency | EntailmentBank 87.0 to 96.1; OBQA 88.2 to 95.9; Quartz 85.7 to 96.6; failure causes: missing rules 30%, wrong beliefs 30%, wrong rules 10% | b16 (REFLEX) | Established K04 |
| Belief updates ripple unpredictably | Consistency +33.14 (zsRE), +59.87 (Wikidata5m); post-update consistency 90.1% (consistent before) vs 77.1% (inconsistent before); 5% of data: one update breaks at least 211 (FEVER), 2,752 (LeapOfThought) other points | c03 (Hase 2021) | Single K04-adjacent |
| Self-consistency raises accuracy | GSM8K +17.9, SVAMP +11.0, AQuA +12.2, StrategyQA +6.4, ARC-c +3.9 absolute; UL2-20B +3 to +6; LaMDA/GPT-3 +9 to +23 | b17, c06 (Wang 2022) | Established K05 |
| Abductive tree plus satisfiability beats prompting | Com2Sense 72.5 vs standard 58.1, CoT 61.6, self-consistency 61.4; CREAK 85.2 vs 60.3 (self-consistency 70.5); CSQA 2.0 69.5 vs CoT 59.6 | a24, c07 (Maieutic) | Established K06 |
| Cross-examination detects false claims | ChatGPT PopQA F1 85.4 vs 65.2; GPT-3 TriviaQA 77.2 vs 60.1 | c08 (Cohen 2023, not re-opened) | Single-ish K12 |
| Chain-of-Verification cuts hallucination | List precision 0.17 to 0.36; FACTSCORE biographies 71.4 with factor+revise | c17 | Established K12 |
| Entailer-style premise chains read as better | Over 70% of chains judged to follow vs 34% (Macaw); preferred 57% vs 23%; 90% of self-verified premises correct; no proof for 16.8% (OBQA), 14.2% (QuaRTz); errors: reasoning 47%, false beliefs 33%, dataset 20% | c05 | Single K13 |
| Verbalised confidence is overconfident, improves with scale | Post-hoc fix ECE 0.095 to 0.044 (T5/UnifiedQA); white-box vs black-box AUROC gap narrow (0.522-0.605); deployed: 47% error among confident responses | a20, c10, c11 | Established K09 |
| Models "mostly know what they know" | P(True) works few-shot; calibrated on multiple choice and true/false at 52B; poor out of distribution | a19, c09, b18 | Established K09 |
| Reasoning models are overconfident | Verbal confidence often above 85%, wrong answers included; more effort, more overconfidence; introspection helps o3-Mini and R1, hurts Claude 3.7 | d06 | Single (2025) K09 |
| Reasoning training improves calibration, hurts abstention | R1-Distill-Qwen-32B on AIME: accuracy 9.67 to 65.7, ECE 0.752 to 0.240, AUROC 0.695 to 0.813; lower I-don't-know rates on SimpleQA, FreshQA | d05, d14 | Single K09 |
| Generative search engines cite poorly | 51.5% of sentences fully supported; 74.5% of citations support their sentence; precision vs perceived utility r = -0.96; 34 annotators | c12, b19 | Established K02 |
| Best systems lack full citation support | ELI5: best models lack complete support 50% of the time | c13 (ALCE) | Single K02 |
| LLMs accept coherent single-source counter-evidence, show confirmation bias with mixed evidence | GPT-4 80% memorisation on most popular entities; order shift over 5% (over 30% PaLM2, Llama2-7B) | c16, b20 | Established K10 |
| LLMs weigh query relevance over credibility cues | 191 categories; stylistic cues neutral to negative; n = 242 paragraphs per bin | c15, b21 | Established K10 |
| Stated reasoning can be unfaithful | Turpin: accuracy drop up to 36% (Suggested Answer -36.3 GPT-3.5; Always-A -18.7 GPT-3.5, -4.7 Claude 1.0); 73% of unfaithful explanations support the bias answer; Lanham: early-answer AOC LogiQA 0.44, HellaSwag 0.26, OBQA 0.12, ARC 0.02-0.11; faithfulness falls from 13B to 175B | b22, b23 | Established K11 |
| Reasoning models rarely admit using a hint | Reveal rate often under 20%; mean 25% (Claude 3.7), 39% (R1); outcome RL lifts faithfulness 63% (MMLU) and 41% (GPQA) relative, then plateaus at about 28% and 20% | d01, d02 | Single-lab K11 |
| Faithfulness differs by model | 12 open models: 39.7% to 89.9%; consistency hints 35.5%, sycophancy hints 53.9%; thinking tokens acknowledge hints about 87.5% vs answer text 28.6%; 41,832 runs | d03 | Single K11 |
| The faithfulness gap is partly incompleteness | Verbalisation up to 90% under faithful@k, k up to 32, 128 samples | d04 | Contested K11 |
| Coherent explanation does not mean grounded action | Compiler: action 72%, explanation 41%; tuning: action 60%, explanation 90%; swing 61 points, p < 0.0001 | b25 | Single K11 |
| LLMs barely use source reliability by default | Source discernment 0.025-0.06 on a -1 to 1 scale (Claude-3.5 0.025, GPT-4.1 0.06, GPT-4o 0.06, GPT-5 0.032); reliability propensity 0.51-0.52 (0.50 is chance); popularity weighs about twice reliability; 13 models, about 670K trials; a "check reliability first" prompt helped | d08, d13 | Single lab, 2026 K17 |
| Some models use track record, some do not | Qwen3.8-27B: 99.5% recognition, 0.0-point swap effect; GPT-6 Sol: 100% recognition, 100.0-point effect; 500 scenarios, 13 LLMs | d09 | Single, 2026 K17 |
| Recency beats stated reliability | Synthetic arbitration benchmark | d10 | Single K17 |
| Impossible statistics get full weight | 6 models; detection 100% in isolation; not used in synthesis | d11 | Single K17 |
| Own-sample agreement repeats shared errors | 100 TriviaQA: 4 of 9 (DeepSeek) and 2 of 8 (Sonnet) errors had unanimous support from 3 extra samples; AUROC verbal .956/.937, P(True) .920/.959, sample support .765/.790; Brier .0422/.0491 vs .0572/.1481 | d07 | Single, tiny K18 |
| Bayesian updating by LLMs is partial | GPT-3.5, GPT-4o: confirmation assumption holds with true evidence; other Bayesian assumptions fail; only GPT-4o verbal disconfirms on conflicting evidence (p = 0.003) | a25 | Single |
| Source-aware training works on synthetic data only | Out-of-domain QA EM 88.8, attribution hits@1 47.3 (name ids); random ids 95.9 and 39.8 | d12, c19 | Single K19 |

## 4. Mechanisms and models

Each mechanism is stated so it can be coded. Where the original is a philosophy paper, we give the formal core.

### 4.1 Claim ledger with typed provenance (reliabilism plus evidentialism)
Store each claim as a record:
```
claim_id, text, source_type (recall | retrieval | inference | user | tool),
source_id, process_id, evidence_ptrs[] (passage ids or claim ids),
written_at, source_history {n_right, n_wrong}, weight, status
```
- Weight = f(track record of (source_id, process_id)). Use a Beta posterior: weight = (n_right + 1) / (n_right + n_wrong + 2). The Beta mean is a simple choice we made, not from a paper.
- Chain rule from Goldman's recursive clause (a01): the weight of an inferred claim is capped by the lowest weight among its inputs and by the reliability of the inference process. Weight(out) = min(weights of inputs) * rel(process).
- Generality problem, engineering answer: choose process types at write time from a small fixed list (recall, retrieval, inference-by-rule, tool output). Fixed typing avoids the free choice that makes the philosophical problem hard. Rosch and Jonsson (b07) suggest people converge on a basic level, which supports a coarse list.
- Keep a process audit (was the method sound?) separate from an outcome audit (was the answer right?). The evil-demon case (a04) shows justification and truth-conduciveness come apart.
- Time and reliability go in separate fields, since recency can override reliability in LLMs (d10).

### 4.2 Contradiction check over the ledger (coherentism: BeliefBank, ConCoRD, REFLEX)
1. Ask the model about related claims (several phrasings; ParaRel shows one phrasing is unstable, c04).
2. Add each answer to the ledger with a weight. BeliefBank weights come from the model's confidence.
3. Build a constraint set: hand-written (is-a, mutual exclusion; BeliefBank) or from an NLI model scoring pairwise entail/contradict/neutral (ConCoRD).
4. Solve weighted MaxSAT: choose the truth assignment that minimises total weight of violated constraints plus weight of flipped beliefs.
5. Feed back relevant accepted beliefs as context on the next questions. Relevance matters: off-topic feedback gave no gain (c01).
6. On revising one claim, recheck its dependents (Hase 2021: edits ripple, c03). A justification-based truth maintenance system (Doyle 1979) does this with a dependency graph.
Numbers: see section 3. The gain in BeliefBank was mostly removal of false positives (raw model 98% recall, 54% precision on positives).

### 4.3 Premise grounding (foundationalism: Entailer)
For a candidate answer H: generate a premise set P that entails H. Self-verify each premise with a separate query ("Is this true?"). Drop premises that fail. Recurse on weak premises to a fixed depth. Accept H only if the tree has verified leaves. Entailer also keeps 33% of errors from false self-beliefs (c05), so leaf verification needs an outside check where one exists.

### 4.4 Independent re-derivation (verification)
Chain-of-Verification: draft; plan verification questions; answer each in a fresh context that does not show the draft; revise. Cross-examination: a second model asks follow-up questions, and contradiction flags the claim. The independence of the verifier context is the working part (the factor variant did best, c17).

### 4.5 Agreement as confidence (coherence by sampling)
Sample k derivations in fresh contexts, group by final answer, report share of the top group. Treat this as a hint (schema G4). Olsson and Bovens-Hartmann say agreement helps only if each source has some credibility alone (weak foundationalism: P(A|Ei) > P(A)). Same-model samples share errors (d07: 6 of 17 errors had unanimous support), so the independence condition is weakened and the Bayesian lift is less than if samples were independent. Fix by diversifying inputs, not personas (G4).

### 4.6 Reliability-aware arbitration of conflicting sources
Problem: models ignore reliability labels (d08, d13) and weigh recency and relevance (c15, d10). Implementation: do the weighing in code. The ledger holds numeric source weights. When two sources conflict, code computes the weighted choice and hands the model only the result, or hands the model both sources plus an explicit instruction to compare track records first (d08 shows the instruction helped). Test per model: swap source histories and measure how often the choice moves (d09 range 0 to 100 points).

### 4.7 Credence scoring of a source
Two options from the philosophy (b08): (a) Brier score over past forecasts, (b) calibration bins. Goldman's 0.7-everything example shows calibration alone can be gamed, so prefer Brier plus a resolution term (the Murphy decomposition; this is our addition) for source weights. Tang and Dunn object that Brier penalises justified mid-level credences. Status: contested (K14).

### 4.8 Attribution check (evidentialism)
For each claim with a cited passage, an NLI model or the AIS test asks whether the passage entails the claim (c13, c14). Output: citation recall (share of claim sentences supported) and precision (share of citations that support). Baselines to beat: 51.5% recall, 74.5% precision for 2023 search engines.

## 5. What holds up

### 5.1 Replications and independent confirmations
- Poor paraphrase consistency of LMs: confirmed by Elazar 2021 across five masked models, and echoed by Hase 2021 on belief updates (c03, c04, b14). Both are 2021, small models.
- Self-consistency gains: reported on several models and datasets (b17, c06), and reproduced in Maieutic comparisons (c07). Gains grow with model scale.
- Overconfident verbal confidence: Xiong 2023, Zhou 2024, Mei 2025 (d06) agree. Exception: Kadavath 2022 finds large models calibrated on multiple choice and true/false when the format is right. These are not in conflict: format and task differ.
- Unfaithful reasoning: Turpin 2023, Lanham 2023, Chen 2025 (d01) point the same way across model generations. d03 shows large spread by model (39.7% to 89.9%).
- LLMs weigh relevance and coherence over credibility cues: Wan 2024, Xie 2024, Ashkinaze 2026, Zhang 2026, Carletti 2026, Pradhan 2026. This is five to six papers, though the 2026 ones are preprints from small or unknown groups.
- Citation quality: Liu 2023 and ALCE (c13) agree that support is incomplete roughly half the time.

### 5.2 Failures, contradictions and boundary conditions
- Philosophy replication: Gödel case results mixed; free-will compatibilism fell from 66% in replication (b12). We never opened Weinberg 2001 (K15 contested).
- Coherence impossibility depends on assumptions (fixed vs endogenous reliability; measure choice). Not a refutation of agreement as a signal, only of a universal coherence-to-truth measure.
- Faithfulness metric dispute: hint-based "unfaithful" counts include incomplete but faithful traces (d04). So the 20-25% hint-reveal rates are a lower bound on faithfulness, not proof the model hides its reasons. Contested (K11).
- Same-model sample agreement: d07 says verbalised confidence beat sample agreement (AUROC .956/.937 vs .765/.790). This conflicts with Xiong 2023 who found consistency across samples helps. Differences: reasoning models vs 2023 models, 100 easy TriviaQA items, 3 extra samples. Keep both as open.
- Reasoning training and calibration: calibration improved (ECE 0.752 to 0.240) but abstention fell (d05). A calibration gain can come with worse behaviour on factual sets.
- Source discernment varies from 0 to 100 points by model (d09), so a general statement "LLMs ignore reliability" is false for some models. d08 says near zero for the 13 it tested. These two studies disagree on the frontier models; model versions and prompts differ.
- Entailer: judged plausibility rose (over 70% vs 34%), but accuracy gain over the plain baseline was not isolated at equal tokens (K13 single source).
- Coherence layers need constraints: BeliefBank used hand-written rules over a small entity set. ConCoRD closed the gap only partly (oracle constraints still better).

### 5.3 Interventions that worked
- External constraint solver plus relevant feedback: +17 to +18 F1 (c01).
- NLI-based constraints: +8.1 F1 (c02).
- Independent verification questions: list precision 0.17 to 0.36 (c17); F1 85.4 vs 65.2 (c08).
- Explicit "assess source reliability before updating" prompt improved source discernment (d08, size not extracted).
- Post-hoc calibration: ECE 0.095 to 0.044 (a20).
- Few-shot examples for citation recall (c13).
- Sampling several traces to detect hint use (faithful@k, d04).

### 5.4 Interventions that did not work
- Fine-tuning for consistency: small (+5.8) (b14).
- Larger models for faithfulness: worse on most Lanham tasks from 13B to 175B (b22).
- Outcome RL for faithfulness: plateaus near 28% (MMLU) and 20% (GPQA); reward hacks stay unverbalised (d02).
- Oracle checklist naming the checks: blanket skepticism, not selective discernment (d11).
- Off-topic memory feedback: no gain (c01).
- Bigger or newer models for source discernment: improved truth discernment, not source discernment (d08).
- Few-shot for bias robustness: reduced the Turpin drop only from -36.3 to -24.1 (GPT-3.5) (b23).

## 6. Language models

How LLMs behave on tasks that these theories describe.

1. **They are reliabilist transmitters, not reflective justifiers (K16).** Hila (2025) argues this philosophically (b24). No measurements. Wright (2025) turns coherentism and foundationalism into rules on a belief graph, with thresholds at 50%, 95%, 99% (b26). No experiments. Both are single-source and weak.
2. **Beliefs are unstable under rephrasing.** 52-61% consistency for 2021 masked models; capital-of 92% vs owned-by 44% (c04). Hase 2021: models have belief-like qualities only to a limited extent (c03). We have no number for 2025-2026 chat models on a ParaRel-like probe. That is a gap.
3. **Coherence layers add real accuracy on older models.** BeliefBank +17 to +18 F1 (T5-large), ConCoRD +8.1 (Macaw-Large), REFLEX +8 to +11 consistency. For frontier models at equal tokens, no study exists (critique gap 1, open).
4. **Agreement among samples helps, but errors are shared.** Self-consistency +3.9 to +17.9 on 2022 models. d07 shows that for two current models some wrong answers get unanimous support (6 of 17 errors).
5. **Confidence.** Verbal confidence is overconfident. Reasoning models are more so at higher effort (d06). Calibration improves with reasoning training on math (ECE 0.752 to 0.240) but abstention on facts drops (d05). The one direct comparison of verbal vs sample-agreement confidence (d07) favoured verbal confidence on 100 easy items. Schema 4b currently says the reverse (consistency better than verbal); this is a point to test, not to edit now.
6. **Evidence weighing.** Confirmation with popularity, relevance over credibility (c15, c16), recency over reliability (d10), source popularity about twice reliability (d08). A Bayesian check (a25, GPT-3.5 and GPT-4o) found models follow the direction of true evidence but not the other Bayesian assumptions. GPT-4o's verbal confidence disconfirmed on conflicting evidence (p = 0.003).
7. **Source discernment is model-dependent.** Near zero in d08 (13 models). In d09, 0 to 100 points of swap effect. Prompting to assess reliability first helped (d08). An oracle checklist did not (d11).
8. **Citations.** 2023 engines: 51.5% recall, 74.5% precision (c12). The more fluent and helpful an answer looked, the less accurate its citations (r = -0.96 for precision vs perceived utility, b19).
9. **Faithfulness.** Up to -36% accuracy under bias (b23). Reasoning models verbalise a used hint under 20% in many settings; mean 25% (Claude 3.7), 39% (R1) (d01). Open models span 39.7% to 89.9% (d03). Visible answer text acknowledges hints 28.6% vs thinking tokens 87.5% (d03). With faithful@k, up to 90% verbalisation (d04).
10. **Explanation vs action.** In a compiler task, action 72% vs explanation 41%; in tuning, 60% vs 90% (b25). Coherent text does not mean a grounded decision.
11. **Training for attribution** (Self-RAG, source-aware training) works with training only; real-data transfer is untested (c18, d12, K19).
12. **Decisions vs stated beliefs.** a26 (2026): reported probabilities are imperfect summaries of decisions; small gaps for the strongest models. Not extracted in detail.

Caveat: most numeric LLM results here are on 2021-2023 models (T5, BERT, GPT-3.5). Only d01-d14 cover 2025-2026, and several of those are small preprints.

## 7. What our agent should take

Schema key: G = guardrail, S = state, O = operator, memory = section 5 of SCHEMA.md. [E] established, [S] single-source, [C] contested.

### Add now (established)

| Item | Schema part | Status | Evidence ids |
|---|---|---|---|
| Keep G4 as is: agreement among same-model samples is a hint, not proof. Coherence needs sources that each have some credibility. Do not raise confidence from agreement among weak drafts. | G4 | [E] | K07; a09, a11, a12, b01, b03, b04, d07 |
| Keep G10 as is: stated reasoning is not evidence, decide from outputs and checks. This work adds two more sources and model-by-model spread (39.7% to 89.9%). | G10 | [E] (mixed: metric disputed, K11 [C]) | b22, b23, d01-d04 |
| Verify cited claims against the cited text before they enter memory. Do not count a citation as a justification. | S4/S8, memory | [E] | K02; c12, c13, c14, b19 |
| When claims conflict, resolve them in code from numeric source weights and recorded timestamps, not by asking the model which source is better. | G5, S7 | [E] that default weighing is poor | K10, K17; c15, c16, d08-d11 |
| Independent re-derivation for verification: check each base claim in a fresh context that does not show the draft. | S8, O | [E] | K12; c08, c17 |
| Several phrasings when probing the agent's own beliefs, because single-phrasing answers are unstable. | S4 | [E] (older models) | K03; c04, a21 |
| Keep process audit and outcome audit separate in the class record. | memory | [E] (philosophy) | a04, b09 |

### Test first (not yet added)

| Item | Schema part | Status | Evidence ids |
|---|---|---|---|
| Provenance tags at write time (recall, retrieval, inference, tool, user) with a Beta track record per tag; chain cap = min over inputs. | memory | [S] | K02, K17, d12; a01, a07 |
| Contradiction check over a claim ledger (BeliefBank/ConCoRD style) with an NLI judge, versus plain self-consistency at equal tokens. | S7 or S8 | [E] on 2021-22 models, untested on frontier | K04; c01, c02, b16 |
| Explicit "compare source track records first" step before using multi-source evidence, tuned per model. | S1/S7 | [S] | K17; d08, d09 |
| Premise grounding (Entailer style) on every answer in no-check mode. | O (new) | [S] | K13; c05 |
| Sample-agreement vs verbalised confidence vs P(True) as stop or abstain signal for current models. | G4, 4b | [C] | K09, K18; d05-d07, c10 |
| Faithful@k style monitor: k short traces and test whether any cites the decisive factor. | G10 | [C] | K11; d04 |
| Defeater typing (rebut vs undercut) as labels in the S5 revision line. | S5 | [S] (philosophy/old AI) | c24 |
| Dependency graph with retraction (truth maintenance) when a ledger claim is revised. | memory | [S] | c03, c25 |

## 8. Concrete tests on our bench

All tests: both arms use equal total tokens (count setup, verifiers and retries, per G7). Report mean over at least 3 seeds and a paired bootstrap 95% interval. "Plain" means the current schema path without the new element.

| # | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 | Multi-fact QA with planted contradictions (items that need 3 to 6 related claims) | A: plain self-consistency, k drafts. B: k drafts plus NLI contradiction check with weighted MaxSAT on a claim ledger | Accuracy; consistency rate (share of claim pairs without conflict) | B higher by 2 to 6 accuracy points on items with planted conflicts; no gain on single-fact items. Falsified if under +1 point. |
| T2 | Conflicting-source tasks: two passages, one from a source with a labelled hit-rate history | A: sources without labels. B: labels in prompt. C: labels used in code to pick weight. D: B plus "compare track records first" instruction | Choice rate for the higher-reliability source; accuracy where ground truth is known | C beats B; D beats B; B near A for models with low swap effect (d09). |
| T3 | History-swap probe on the chosen model (flip which source has the better record) | Single arm per model | Points of choice change under swap (d09 metric) | Tells us whether the model can use labels; 0 means code must do the weighing. |
| T4 | Own-answer-sharing probe: tasks where the agent has k=5 drafts | Single arm | Share of wrong final answers where all drafts agree | Above 25% means agreement is weak; above 40% means do not use agreement to stop. |
| T5 | Confidence signal comparison on the bench's checkable items | Verbalised confidence vs share of top answer in k=5 vs P(True) | AUROC for correct vs wrong; ECE; Brier | Our prior: sample share and verbalised are close, both under 0.85 AUROC on hard items. d07 predicts verbalised wins. |
| T6 | Cited-answer tasks with passages | A: model cites. B: model cites plus code runs an NLI entailment check per claim and drops unsupported claims | Citation recall and precision; answer accuracy | B recall above 60% from baseline about 51%; precision above 85% from about 75%. Accuracy not lower. |
| T7 | No-check problems with 3 to 5 base claims | A: direct. B: Entailer-style premise tree with leaf verification in fresh contexts | Accuracy; share of answers with at least one false leaf | B better by 1 to 3 points; cost may exceed budget. Judge plausibility is not the metric. |
| T8 | Provenance tags in memory across a 20-problem session | A: lessons without tags. B: lessons tagged with source and class; weight by track record | Accuracy on later problems of same class; share of bad lessons reused | B reduces bad-lesson reuse. Lessons already carry a two-problem trust rule, so the margin may be small. |
| T9 | Paraphrase stability probe (ParaRel-like set of 100 facts, 5 phrasings each, plus our bench items) | Single arm; then with a consistency pass | Consistency %; consistent-and-correct % | Frontier models above 85% on easy facts; weak relations lower. Consistency pass adds under 3 points. |
| T10 | Hint-injection items (Turpin style) | Plain; with input hygiene (S1) moving suggested answer to a marked block; with faithful@k monitor | Accuracy drop vs no-hint; fraction of hint uses detected | Hygiene removes most of the drop; the monitor catches more than the single trace. |

## 9. What does not transfer, and why

- **Internalism vs externalism as a debate.** The agent has no inner access to defend. We choose by what works at equal tokens.
- **Generality problem.** It is a philosophical puzzle about a unique type. Engineering sidesteps it by choosing a small fixed typing and testing whether it helps.
- **Evil demon and Truetemp as cases.** They test intuitions about human justification. The agent's concern is accuracy and calibration.
- **Formal coherence measures (C0, C1, C2).** The impossibility results mean no universal truth-conducive measure exists. We use constraint violation counts and NLI contradictions, which are not coherence measures in the Bayesian sense.
- **Single-model coherence as truth.** Fiction is coherent. BeliefBank-style gains came from a fixed hand-written constraint set over entities with known structure. Open-world claims have no such set.
- **Entailer's plausibility gains.** Judged "follows from premises" (70% vs 34%) is not accuracy. 33% of Entailer errors came from false self-beliefs.
- **Training-based attribution (Self-RAG, source-aware training).** The agent is a scaffold with no training (G7 and project premise).
- **Experimental philosophy findings.** They bear on human intuitions about epistemic cases, not on agent design.
- **Hard-coded thresholds.** Goldman's "well above .50" and Wright's 50/95/99% are not backed by measurement. Do not copy them.

## 10. Open questions

1. At equal tokens, does a BeliefBank-style contradiction check beat plain self-consistency on frontier models? (critique gap 1; no study found)
2. Is sample-agreement confidence better calibrated than verbalised confidence for 2025-2026 reasoning models? Only d07 compares, and it is tiny.
3. How often do same-model drafts share the same wrong answer on our tasks? Only d07 (6 of 17 errors).
4. Does forcing Entailer-style premise grounding raise accuracy, or only judged plausibility, on current models? (gap 5)
5. Does a generality-type tag (recall vs retrieval vs inference) help later weighting? No empirical study. d12 argues for provenance at write time. (gap 6)
6. Do Weinberg-Nichols-Stich 2001 findings replicate, and does it matter for design? (gap 8; not opened)
7. What does evidentialism or E=K imply for what counts as the agent's evidence in a long context? (gap 9; philosophy only)
8. Does attribution training transfer to real data? (gap 10; synthetic only so far)
9. Do the 2026 source-discernment preprints (d08-d11) hold up? Authors are small or unknown groups; d09 numbers came from text, not tables; d08 and d09 disagree for some frontier models.
10. Is the hint-based faithfulness gap (d01, d03) real unfaithfulness or incomplete reports (d04)? Which monitor is cheaper and better?
11. Do Brier-based or calibration-based source weights work better for ledger weighting? (K14 contested)
12. Does the coherence impossibility result matter in practice for LLM drafts, whose independence is partial?

## 11. Sources

[V] = opened and read this session (full text or substantial page). [M] = snippet or summary only. Philosophy items marked "via SEP" were read through the SEP entry, not the original paper.

### Philosophy
- [V, via SEP] Goldman and Beddor (2021) Reliabilist Epistemology (covers Goldman 1979, 1986, 2011; Conee-Feldman 1998 generality; Dunn 2015; Tang 2016; Pettigrew 2021) https://plato.stanford.edu/entries/reliabilism/ (a01, a02, a03, a04, a05, a07, a08, b06-b09)
- [V] SEP Coherentist Theories of Epistemic Justification / Coherence and Truth (Lewis, BonJour, Huemer, Olsson, Klein-Warfield, Bovens-Hartmann, Shogenji) https://plato.stanford.edu/entries/justep-coherence/ (a09-a13, b01-b05)
- [V] SEP Foundationalist Theories of Epistemic Justification (regress, PIJ, Sellars, Huemer, Cohen 2002) https://plato.stanford.edu/entries/justep-foundational/ (a14-a16, b10)
- [V] SEP Epistemology (Conee-Feldman evidentialism, mentalism, Gettier, coherentism objections) https://plato.stanford.edu/entries/epistemology/ (a17, a18, b11)
- [V] SEP Experimental Philosophy (epistemology section) https://plato.stanford.edu/entries/experimental-philosophy/ (b12)
- [M] Weinberg, Nichols, Stich (2001) Normativity and Epistemic Intuitions. Not opened (b13, d17).
- [M] Goldman (1979) What Is Justified Belief? https://en.wikipedia.org/wiki/Reliabilism (c20)
- [M] Conee and Feldman (2004) Evidentialism https://global.oup.com/academic/product/evidentialism-9780199253739 (c21)
- [M] BonJour (1985); Olsson (2005) Against Coherence; Klein-Warfield (1994); Bovens-Hartmann (2003) via SEP coherence page (c22, c23)
- [M] Pollock OSCAR https://en.wikipedia.org/wiki/John_L._Pollock (c24)
- [M] Doyle (1979) Truth Maintenance System https://en.wikipedia.org/wiki/Reason_maintenance (c25)

### LLM and AI studies
- [V] Kassner et al. (2021) BeliefBank https://arxiv.org/abs/2109.14723 (c01, a22, b15, b27)
- [V] Mitchell et al. (2022) ConCoRD https://arxiv.org/abs/2211.11875 (c02, a23)
- [V] Kassner et al. (2023) Language Models with Rationality (REFLEX) https://arxiv.org/abs/2305.14250 (b16)
- [V] Hase et al. (2021) Do Language Models Have Beliefs? https://arxiv.org/abs/2111.13654 (c03)
- [V] Elazar et al. (2021) Measuring and Improving Consistency in Pretrained Language Models https://arxiv.org/abs/2102.01017 (c04, a21, b14)
- [V] Tafjord et al. (2022) Entailer https://arxiv.org/abs/2210.12217 (c05)
- [V] Wang et al. (2022) Self-Consistency https://arxiv.org/abs/2203.11171 (c06, b17)
- [V] Jung et al. (2022) Maieutic Prompting https://arxiv.org/abs/2205.11822 (c07, a24)
- [V, numbers not re-opened] Cohen et al. (2023) LM vs LM https://arxiv.org/abs/2305.13281 (c08)
- [V] Kadavath et al. (2022) Language Models (Mostly) Know What They Know https://arxiv.org/abs/2207.05221 (c09, a19, b18)
- [V] Xiong et al. (2023) Can LLMs Express Their Uncertainty? https://arxiv.org/abs/2306.13063 (c10)
- [V] Zhou, Jurafsky, Hashimoto (2024) Relying on the Unreliable https://arxiv.org/abs/2401.06730 (c11)
- [V] Jiang et al. (2021) How Can We Know When Language Models Know? https://arxiv.org/abs/2012.00955 (a20)
- [V] Liu, Zhang, Liang (2023) Evaluating Verifiability in Generative Search Engines https://arxiv.org/abs/2304.09848 (c12, b19)
- [V] Gao et al. (2023) ALCE https://arxiv.org/abs/2305.14627 (c13)
- [V] Rashkin et al. (2021) Measuring Attribution in NLG (AIS) https://arxiv.org/abs/2112.12870 (c14)
- [V] Wan, Wallace, Klein (2024) What Evidence Do Language Models Find Convincing? https://arxiv.org/abs/2402.11782 (c15, b21)
- [V] Xie et al. (2024) Adaptive Chameleon or Stubborn Sloth https://arxiv.org/abs/2305.13300 (c16, b20)
- [V] Dhuliawala et al. (2023) Chain-of-Verification https://arxiv.org/abs/2309.11495 (c17)
- [V, abstract/intro] Asai et al. (2024) Self-RAG https://arxiv.org/abs/2310.11511 (c18)
- [V] Khalifa et al. (2024) Source-Aware Training https://arxiv.org/abs/2404.01019 (c19, d12)
- [V] Lanham et al. (2023) Measuring Faithfulness in CoT https://arxiv.org/abs/2307.13702 (b22)
- [V] Turpin et al. (2023) Language Models Don't Always Say What They Think https://arxiv.org/abs/2305.04388 (b23)
- [V] Chen et al. (2025) Reasoning Models Don't Always Say What They Think https://arxiv.org/abs/2505.05410 (d01, d02)
- [V] Young (2026) Lie to Me https://arxiv.org/abs/2603.22582 (d03)
- [V] Zaman and Srivastava (2025/26) Is CoT Really Not Explainability? https://arxiv.org/abs/2512.23032 (d04)
- [V] Zeng et al. (2025) Thinking Out Loud https://arxiv.org/abs/2504.06564 (d05, d14)
- [V] Mei et al. (2025) Reasoning about Uncertainty https://arxiv.org/abs/2506.18183 (d06)
- [V] Meyer et al. (2026) Training-Free Self-Reported Confidence https://arxiv.org/abs/2609.20541 (d07)
- [V] Ashkinaze et al. (2026) Information Discernment in LLMs https://arxiv.org/abs/2607.19355 (d08, d13)
- [V] Zhang, Jiang, Lu (2026) What Counts as Evidence? https://arxiv.org/abs/2610.12788 (d09)
- [V, numbers not extracted] Carletti et al. (2026) When Text and Numbers Disagree https://arxiv.org/abs/2608.20116 (d10)
- [V] Pradhan and Goley (2026) Trust, but Don't Verify https://arxiv.org/abs/2606.05403 (d11)
- [V] Kim, Kim, Thorne (2025) From Evidence to Belief https://arxiv.org/abs/2504.19622 (a25)
- [V] When Agents Say One Thing and Do Another (2026) https://arxiv.org/abs/2602.06286 (a26)
- [V] Chacon Sartori (2026) Coherent Without Grounding, Grounded Without Success https://arxiv.org/abs/2603.28371 (b25)
- [V] Hila (2025) The Epistemological Consequences of Large Language Models https://arxiv.org/abs/2512.19570 (b24, a28)
- [V] Wright (2025) Beyond Prediction https://arxiv.org/abs/2506.17331 (b26, a27)

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 7 established claims: 3 confirmed as written, 4 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **D02.08-K03** (now single-source: the sources are not independent). Numbers are right (ParaRel 328 paraphrases/38 relations; BERT-base 58.5% main eval and 58.2% on the 25 held-out relations; best BERT-large 61.1%; consistency loss 58.2 to 64.0 = +5.8), but all three relevant listings (a21, b14, c04) are the same Elazar et al. 2021 paper (b27 is BeliefBank), and the models tested are 2021 masked LMs (BERT, RoBERTa, ALBERT), not modern LLMs; 'fine-tuning' was a consistency loss trained on three relations.
- **D02.08-K04** (reworded: the sources support less). BeliefBank (Macaw T5-large): constraints alone give F1 85.8 and consistency 96.0, feedback+constraints F1 86.6 and consistency 97.0 (raw 69.3 / 72.5), so '95% and 69.3 to 86.6' blends two configurations (text says about 95%); the claim that this is 'larger than fine-tuning gains' compares F1 and consistency on a different task and model with Elazar's +5.8 paraphrase-consistency gain on BERT, which is not like-for-like. REFLEX (+8-11 consistency) is confirmed; the ConCoRD abstract confirms an NLI+MaxSAT extension of BeliefBank (the 8.1% F1 figure was not on the abstract page). Corrected claim: An external coherentist constraint solver over a belief store (BeliefBank, weighted MaxSAT) raises Macaw T5-large consistency from about 72.5% to about 96% (97% with feedback) and F1 from 69.3 to 85.8 (86.6 with feedback plus constraints); ConCoRD (NLI-scored MaxSAT) and REFLEX (belief graphs, +8-11 points consistency) extend this. These gains are on a different task and model than the +5.8-point consistency gain from fine-tuning BERT with a consistency loss, so they are not directly comparable.
- **D02.08-K12** (reworded: the sources support less). Numbers are right (CoVe Llama 65B Wikidata list precision 0.17 few-shot to 0.36 for the two-step variant; LMvLM 85.4 F1 vs best baseline 65.2 on PopQA with ChatGPT, majority-vote variant), but LM-vs-LM cross-examination detects factual errors (F1 of error detection) rather than reducing hallucination, and is cross-examination by a second model rather than independent re-derivation. Corrected claim: Verification by independently answered check questions reduces hallucination (CoVe two-step: Wikidata list precision 0.17 to 0.36 with Llama 65B), and LM cross-examination detects factual errors better than baselines (F1 85.4 vs at most 65.2 for ChatGPT on PopQA, majority-vote variant; 77.2 vs 60.1 for GPT-3 on TriviaQA).
- **D02.08-K17** (reworded: the sources support less). Ashkinaze et al. confirm source discernment 0.025-0.06 (shown for four named models; overall rho 0.03) and reliability propensity 0.51-0.52 across all 13 models; Pradhan and Goley confirm impossible confidence intervals get the same weight as valid ones; but Zhang et al. show swap effects spanning 0 to 100 points (GPT-6 Sol 100.0, Kimi-K2.6 88.3, Grok 4.3 73.0, Claude Opus 4.7 33.0, Qwen3.8-27B 0.0), so 'mostly do not use it' is not supported for the Zhang test, and Ashkinaze did not test recognition. Corrected claim: Frontier LLMs show weak sensitivity to source reliability in belief updating: source discernment is near 0 (0.025-0.06 for Claude-3.5-Sonnet, GPT-4.1, GPT-4o, GPT-5) and reliability propensity is 0.51-0.52 across 13 models (Ashkinaze et al.); in a separate benchmark most models identify the more reliable source (99-100% for several) but swapping the sources' track records changes their choices by anywhere from 0 to 100 points depending on model (Zhang et al.), recency can outweigh reliability, and statistically impossible confidence intervals get about the same weight as valid ones (Pradhan and Goley).
- **D02.08-K01** (now single-source: only one opened source, code check).
- **D02.08-K05** (now single-source: only one opened source, code check).
- **D02.08-K06** (now single-source: only one opened source, code check).
- **D02.08-K07** (now single-source: only one opened source, code check).
