# Intuitionistic and constructive logic: deep document

*Subfield D03.07. Focus: proof means construction. Key works: Brouwer; Dummett. Role for our agent: background only (construction as a witness idea). Built from evidence_a-d.jsonl (a01-a26, b01-b29, c01-c25, d01-d18), claims.jsonl (K01-K26) and critique.md in this folder. Evidence ids are cited in brackets. Status marks follow SCHEMA.md: [E] established, [S] single-source, [C] contested.*

## 1. What it is

Intuitionistic logic is classical logic with two things taken away: the law of excluded middle (P or not P) and double-negation elimination (not-not-P implies P). [a01, b24]

The reason is a view of meaning. A statement is true when we hold a construction that proves it. A proof of "A or B" must say which one holds. A proof of "there exists x" must name an x. This is the Brouwer-Heyting-Kolmogorov (BHK) reading. [a07, c18]

Three formal facts carry the idea:
- Disjunction property: if "A or B" is a theorem, then A is a theorem or B is. [a02, b25]
- Existence property: a closed theorem "exists x A(x)" has a provable instance. [a02, b25]
- Curry-Howard: a proof is a typed program, and checking the proof is type checking. [a12, a13, b29]

For our agent this is background, not a method. The useful carry-over is a habit: a claim is accepted when it comes with a witness that code can check. The evidence for that habit comes mostly from proof assistants and verifier-based benchmarks, not from intuitionistic logic itself. Most of the LLM work in this folder uses Lean, Coq/Rocq or Isabelle, which allow classical axioms by default. They test "checkable construction", not "intuitionistic reasoning". [c20, critique]

The honest summary: the philosophy is old and disputed. The engineering idea (checker-gated, witness-carrying steps) has some measured support. Direct evidence about LLMs and intuitionistic versus classical validity does not exist yet. [d16]

## 2. History and theories in depth

**Brouwer (1881-1966).** PhD Amsterdam 1907, professor 1912, founded modern topology 1909-1913 (fixed point theorem, invariance of dimension). From 1908 he rejected excluded middle. His argument: the law was abstracted from finite cases and extended to infinite collections without warrant. He read it as the assumption that every problem has a solution. [a01, a11] Later he held that his own fixed point theorem fails in its classical form. His relationship with Hilbert turned sour about twenty years after their 1909 meeting. [a11]

**Two acts of intuitionism.** (1) Mathematics is a free, languageless mental construction. (2) Choice sequences and species build the continuum. [a07] Choice sequences are infinite sequences not fixed in advance. The "creating subject" idealises a mathematician who picks terms one at a time. Kripke's Schema and lawless-sequence theories (Kreisel 1968, Troelstra 1977, Axiom of Open Data) formalise this. [a08]

**Weak counterexamples.** A statement such as "for all x, A(x) or not A(x)" for an open problem (twin primes) cannot be asserted, because no method decides it. These are time-indexed: some (Fermat) were later solved. [a01]

**Bar and fan theorems.** Brouwer's bar theorem is classically valid, but his proof is seen by many as relying on an unsupported assumption about proofs. The fan theorem follows: if every branch of a fan meets property A, there is a uniform bound on depth. The continuity axioms never got a fully satisfactory justification. Intuitionism contradicts some classical theorems and never displaced classical mathematics. [a09, b28] (K04)

**Heyting and Kolmogorov (1930s).** BHK gives the informal reading: a proof of A->B is a method turning proofs of A into proofs of B. It stays informal because "construction" is undefined. Truth is temporal: a statement lacks a truth value before it is proved. [a07, c18]

**Formal results.**
- Godel 1932 showed the disjunction property for propositional logic (IPC). Gentzen 1935 did closed predicate formulas. Kleene 1945/1952 proved existence properties for arithmetic. [a02]
- IPC is decidable (Gentzen 1935). Full predicate logic is not. IPC has no finite truth table. [b25, a01]
- Glivenko 1929: a propositional formula is classically provable iff its double negation is intuitionistically provable. It fails for predicate logic without double-negation shift. [a03, b26]
- Godel-Gentzen negative translation: g(P) = not-not P for prime P; g(A or B) = not(not g(A) and not g(B)); g(exists x A) = not forall x not g(A). Every classical theorem becomes an intuitionistic one, so the two logics are equiconsistent. The difference is what a proof delivers (a witness), not what is provable. The translation keeps provability and loses computational content. [a03] (K02)
- Kripke semantics (1965) and Beth (1956): IPC is complete for finite-tree Kripke models. A formula is provable iff forced at the root of every such model. Countermodel for P or not-P: nodes k < k' and k < k'', P true only at k'. The same model refutes "not-P or not-not-P". [a04] The formula not-not(A or not-A) is provable. [b24]
- Kleene realizability (1945): a number e realizes A->B if applying the e-th partial recursive function to any realizer of A returns a realizer of B. Realizers for "exists" are pairs (n, g). Not both A and not-A are realizable. Markov's Principle is realizable but not intuitionistic. [a05] Nelson 1947: anything derivable intuitionistically is realizable. [a05]
- Godel's Dialectica (1958) maps Heyting arithmetic theorems to terms of system T. It needs choice at finite types, Markov's Principle and independence of premise, so it is not strictly constructive. Intermediate logics exist (Rieger-Nishimura lattice for one variable). [a06]

**Dummett (1975).** Meaning is use, so understanding a mathematical statement is the ability to recognise a proof of it. The central notion is proof, not truth. Built on Wittgenstein's meaning-as-use and the manifestation of knowledge. Dummett says his view is far from Brouwer's languageless mental activity. [a10, b27] (K04)

**Curry-Howard and type theory.** Curry (1958) saw the match for propositional logic. Howard (1980) and de Bruijn (1970) extended it. Martin-Lof type theory makes a proposition the type of its proofs. Analytic judgments (a:A, a=b:A) are decidable via strong normalisation and decidable type checking. Synthetic judgments are incomplete by Godel. [a12] Wadler: Gentzen's natural deduction and Church's typed lambda calculus are essentially identical; the idea reaches Agda, Coq, Haskell, ML, NuPRL. [a13] Nuprl, Coq and Agda extract programs from existence proofs. [c22] Proof-Carrying Plans use Agda so a type-checked plan meets its specification. [c17]

**Bridge to AI.** Two lines. First, automated proving in intuitionistic propositional logic (Kusumoto 2018, Sekiyama 2017, TrialMaster 2024). Second, proof assistants as checkers for LLM output (Coq/Rocq, Lean, Isabelle) and verifier-based benchmarks (MathConstruct). Section 6 covers both.

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Classical logic embeds in intuitionistic logic (Glivenko, Godel-Gentzen) | Propositional A classically provable iff not-not-A intuitionistically provable | a03, b26 | [E] (a mathematical theorem) |
| Constructive proofs carry witnesses (DP, EP) | Godel 1932 (IPC), Gentzen 1935 (closed predicate), Kleene 1945/52 (arithmetic) | a02, b25 | [E] |
| Proofs are typed programs, so checking is exact | Curry 1958, Howard 1980; decidable analytic judgments | a12, a13, b29 | [E] |
| Fine-tuning on failed search paths helps out-of-distribution | OOD 88.7% vs 59.3% correct-only (N=1000); 75.6% backtracking without loss on failures | b03, a20 (TrialMaster, Llama-2-7B) | [S] |
| Same direction in a second domain | Countdown held-out 51.27% vs 25.73% (SoS vs optimal path) | d07, d08 | [S] for prompting; trained models only |
| Learned backtracking saves checker calls | Best DFS 88.4% used 31,101 Lean calls, 72% more than TrialMaster (88.7%); no-loss variant 13,600 calls | b04, c02 | [S] |
| In-distribution intuitionistic propositional logic is solved | TrialMaster 100%; DFS 99.5-99.9%; weakest DFS cell 75.9% | b02, a25 | [S] |
| Short trial-and-error traces beat long | OOD 88.7% vs 72.4% | b05 | [S] |
| Data order matters; answer-only fails | Best vs worst order +11 pct; answer-only 0/1000; 17.3% of textbook theorems in two chapters have step-before-reason order | b06, b07, b08 | [S] |
| Neural prover beats Coq tauto on intuitionistic propositional logic | 60/78/84% at 1/3/10 s vs tauto 30/35/40%, greedy DFS 35/43/52% | b09, c03 (Kusumoto 2018) | [S] |
| Augmentation was essential | Training theorems proved: 41,64,85,86,86% with vs 41,24,25,24,14% without | b10, c03 | [S] |
| Seq2seq proof terms parse but are often wrong | 983-991 of 1000 parsed; 430-515 correct (43-51.5%); tree edit distance 0.18-0.20 per node | b11, b12 (Sekiyama 2017) | [S] |
| Certified-run voting lifts GSM8K | answer-only k=3 19.6 [14.7,25.7]; relaxed 69.8 [63.1,75.8]; strict 54.3; n=199 aligned subset, GPT-5 | b13, c07, d06 | [S], [C] baseline weak |
| Certified runs are more accurate | 87.2% (511/586) accepted vs 40.9% (251/614) rejected; strict 91.6% (471/514) vs 42.4% | b14 | [S] |
| Ablation: selection carries the gain | Full 69.8; no type check 41.2; no path requirement 52.3; no certified-run selection 35.7 (-34.1); hard grammar 48.9 | b15 | [S] |
| Only part of CoT maps to typed proofs | Alignment: full 43%, partial 38%, low 19%; 70.4% of questions had at least one certified run | b16, b14 | [S] |
| Plain self-consistency baseline | PaLM-540B GSM8K greedy 56.5, majority vote 74.4 (+17.9) | d04 | [E] |
| Step-level verifier vs majority vote | MATH best-of-1860: PRM 78.2, ORM 72.4, majority 69.6 (PRM +8.6 over majority) | d05 | [E] |
| MathConstruct: verifier-checked constructions are hard | o3-mini 60.54 avg / 41.32 robust; o1 44.90 / 24.79; Flash-Thinking 28.79 / 12.40; o1-mini 26.93 / 11.57; 121 problems, 14 models | a21, c05, d01 | [S] |
| Code execution roughly doubles accuracy at about 5x cost | Up to 4 executions; Claude 3.5 Sonnet 5% to 17%; Flash best at 20% | c06 | [S] |
| Oracle verifier feedback adds little over parser feedback | o3-mini 66.94 vs 60.54 (+6.4). The "+15" figure is unverified | d02, d01 | [S], corrected |
| Cost per accuracy point | o3-mini about 1.14 USD (68.92 / 60.54); o1 about 9.25 USD (415.33 / 44.90); o1-mini about 1.86 | d03 | derived from table |
| Context beats model size for provers | Baldur 8B 40.7 -> 47.5 with context; 62B with context 47.9; repair +1.5 over generation | a17, c11, c25 | [S] |
| Whole-proof beats search in Isabelle | 47.9% vs 39.0% (Thor/search), Sledgehammer 25.6%; 6,336 theorems | a17, c11 | [S] |
| Coq context dependence | hs-to-coq (187 thms) GPT-4o: 49.2 informed, 39.0 no in-file, 44.4 no deps, 25.7 neither. Verdi (579): 30.6, 20.2, 29.4, 6.6 | b18 | [E] with Rango, Baldur (K14) |
| Success falls with proof length | hs-to-coq length bins: 0-4 tactics 56%, 5-9 21%, 10-14 12%, 15-19 7%, 20+ 5% of theorems (distribution of theorems, not success); RAIN per-trial 95.7% to 51.8% above 30 steps | b20, d11 | [E] (K14, K25) |
| Rango and successors | Rango 32.0% of CoqStoq (196,929 thms), 29% more than Tactician; reruns 28.0-30.1%; Cobblestone 30.64/37.15; PALM 30.35/35.44 | a18, c12, d09, d18 | [E] |
| 2026 agents on Rocq | AutoRocq GPT-4.1: 48.0% (824/1717) maths lemmas, 30.9% verification lemmas; RAIN about 90-95% on a 100-theorem CoqStoq sample | d10, d11 | [E] modest; baselines not like-for-like |
| CoqPilot | 300 theorems: GPT-4o 34%, GPT-3.5 20%, Claude 13%, LLaMA-2 13B 0.5%, all LLMs 39%; Tactician 29%; CoqHammer 11%; all together 51% | b17 | [S] |
| Hard formal benchmarks unsaturated | PutnamBench best 49/658 (about 7.4%) while miniF2F-test 88.9%; 6/15 AIME in ProverBench | a19, a23, b21 | [E] |
| 2024 PutnamBench | GPT-4 1/640 Lean, 1/640 Isabelle, 1/412 Coq | b21 | [E] |
| Old ATP results | CoqGym ASTactic 12.2% (71K proofs, 123 projects); LeanDojo 51.2% random vs 26.3% novel premises (47.6/23.2 without retrieval) | a14, a16 | [E] |
| LLM misjudges an intuitionistic claim | One worked example: LLM called (P->Q)->(not P->not Q) intuitionistically valid and refused to prove it | c14 | [S] anecdote, no rate |
| Lean Copilot | Search-proof automates 74.2% of steps vs Aesop 40.1%; humans enter 2.08 vs 3.86 steps | b23 | [S] |
| Strat2Rocq | CoqHammer 880 to 998 proved of 2,394 (+13.41%); tactics automated +26.27% | c13 | [S] |
| Formal statements compile but are wrong | T2: best (Claude-Sonnet-4.5) 38.9% testing vs 80.3% compilation; 2,206 problems, 5 Lean repos | c09 | [S] |
| Failure location in verified code | 48 failed runs: proof elaboration 31.3%, plan inadequate 8.3%, program elaboration 6.3%, other 54.2%; plans kept in 92.9% of runs; P3 +4.6 to +11.2 points | c24, c08 | [S] |
| Hilbert-style proof learning falls with depth | Llama-3.1 8B: 0.98 at depth 7, 0.66 at 10, 0.32 at 13 | c04 | [S] |
| Bilateral (paracomplete) reasoning | Macro-F1 GPQA 0.699 vs 0.633; coverage 0.589 vs 1.0; SimpleQA 0.736 vs 0.657 | c10 | [S] |
| Witness-required answers on tables | TableBench n=120 (Sonnet 4.6): 120/120 vs 114/120 tools-curated, 113/120 tools-open, 107/120 table-only; counterfactual 100% vs 80-90% | d14 | [S] |
| Human proof reading | Instruction to validate vs understand changed eye-tracking behaviour negligibly; mathematicians disagree on validity of short proofs | d12, d13 | [S], abstract level |

## 4. Mechanisms and models

Each mechanism is written so an engineer can build it. All are background candidates, not schema changes.

**4.1 Witness-or-abstain verdicts (BHK as a protocol).**
1. For a claim of type "exists x with property P", the model must output x.
2. Code runs P(x). Pass: accept. Fail: reject or revise.
3. For "A or B", the model must say which side and give that side's check.
4. If no witness exists, the verdict is `unknown`, not `true` or `false`. This is the constructive reading: "not provable yet" is different from "refuted".
Use where a cheap checker exists (code, arithmetic, tables, parsers). MathConstruct and EG-VAR are the evidence. [a21, d14]

**4.2 Checker-gated voting (Typed CoT / PC-CoT).**
1. Sample k chains. Ask each to emit steps as typed program fragments with declared types.
2. A type checker certifies each chain: strict gate (all steps) or relaxed (path requirement plus types).
3. Vote only among certified chains. Fall back to an ungated vote if none certify (70.4% of questions had at least one certified run).
4. Log gate acceptance rate. In the paper certified chains were 87.2% right vs 40.9% uncertified. [b13-b16]
Caveat: the 19.6% baseline is implausibly low for GPT-5 on GSM8K. Expect a gain much smaller than 50 points over a proper CoT plus majority baseline. [critique, d06]

**4.3 Trial-and-error trace with backtracking (TrialMaster).**
1. Run depth-first proof search. Record every tactic, every checker failure, every backtrack in order.
2. Linearise the full tree walk (not just the winning path) into the training or context string.
3. Compute loss on the failed branches too. Dropping that loss gave 75.6% OOD vs 88.7%. [c02]
4. Keep traces short: short 88.7% vs long 72.4%. [b05]
This is a training method. For a prompted agent the analogue is "keep failed attempts and their checker output visible", which is untested. [d07]

**4.4 Check-then-repair loop (Baldur, MathConstruct parser feedback).**
1. Generate a whole proof or answer.
2. Run the checker; capture its error message.
3. Feed the real error back for one to two rounds. Baldur repair adds 1.5 points; MathConstruct's two parser rounds are built into the headline; oracle verifier feedback adds 6.4. [a17, d02]
Matches guardrail G2 (revise only from real output).

**4.5 Context retrieval for provers.** Give the prover local lemmas, in-file context, similar proofs. Rango retrieval of similar proofs adds 47% more proved theorems; removing both in-file context and dependencies cut GPT-4o from 49.2 to 25.7 on hs-to-coq. [c12, b18]

**4.6 Kripke countermodel certificate.** To show a formula is not intuitionistically valid, produce a finite rooted Kripke model with a node where it fails. Code checks forcing in time polynomial in model size and formula size. To show validity, produce an LJT sequent proof; IPC is decidable, so ground truth is computable. Example: P or not-P fails at the root of a 3-node model with P true at one leaf only. [a04] This is the design for the missing benchmark (section 8).

**4.7 Lemma testing by use (T2).** Test a generated lemma by checking that downstream theorems that use it still compile. Compilation alone gave 80.3% but testing accuracy 38.9%. [c09]

**4.8 Realizability as a design picture.** A realizer for A->B is a program from realizers of A to realizers of B. Realizers of "exists" and "or" are pairs (witness or flag, evidence). This is what a typed step output is: value plus tag. [a05]

## 5. What holds up

**Holds up (two or more sources, or a mathematical fact).**
- The mathematics of intuitionistic logic: DP, EP, Glivenko, Godel-Gentzen, Kripke completeness, decidability of IPC, Curry-Howard. [a01-a06, a12, a13]
- Context raises prover success a lot; success falls with proof length. Bayazit (hs-to-coq, Verdi), Baldur, Rango, RAIN agree. [b18, b20, c11, c12, d11]
- Formal benchmarks stay hard: PutnamBench 49/658 vs miniF2F 88.9%. [a19, b21]
- Plain self-consistency is a strong baseline (+17.9 on GSM8K for PaLM-540B), and step-level verification beats majority vote by a smaller margin (+8.6 on MATH). [d04, d05]
- Learning from failed attempts (two domains, trained models): TrialMaster logic 88.7 vs 59.3; SoS Countdown 51.27 vs 25.73. Two independent sources, but both fine-tune small models. [b03, d07]

**Does not hold, or is weaker than first reported.**
- "+15 points from parser feedback" on MathConstruct: the paper gives no such measure. Headline 60.54 already includes two parser rounds. Oracle verifier feedback gives +6.4. [d01, d02]
- Typed CoT 50-point gain: single preprint, n=199 aligned subset, no CoT plus self-consistency baseline, no replication. Its own ablation without certified-run selection scores 35.7, so the baseline may be an artefact of format or k=3. [d06, critique]
- PutnamBench count: 47 in an earlier read, 49 in the current abstract. Use 49/658. The Lean problem count 640 vs 658 reflects benchmark growth. [critique]
- Rango's 32.0% falls to 28.0-30.1% when rerun by others; 2026 papers use baselines that are not like-for-like. [d09, d18]
- The 99.99% Kripke countermodel CNN score is on its own synthetic set and is not an LLM test. [d15]
- A pointer to arXiv 1805.07563 for Kusumoto is the wrong paper (rlCoP). The correct id is 1811.00796. [critique]

**Moderators.**
- Domain saturation: in-distribution intuitionistic propositional logic is near 100%, so any signal is OOD. [b02]
- Temperature and samples: DFS at temperature 2.0 with 2 samples drops to 75.9%; high temperature raises Lean calls (32,171 at t=2, 20 samples). [a25]
- Proof length: per-trial success halves above 30 steps. [d11]
- Project-level shift: models rank similarly but vary by project; reasoning models are not clearly better (hs-to-coq informed: o4-mini 51.9, GPT-4o 49.2, DeepSeek Prover V2 45.5, R1-0528 43.9, GPT-4o-mini 22.5). [b19]
- Formalisation coverage: only 43% of CoT fully maps to typed proofs. [b16]
- Syntax drift: GPT-4 kept writing Lean 3 when asked for Lean 4. [b22]

**Interventions that worked.** Failed-trace training; data ordering with reason before step; augmentation (Kusumoto); in-file context; retrieval of similar proofs; code execution on constructive problems; certified-run selection (single source); witness-required answers on tables (single source).

**Interventions that did not, or were marginal.** Repair from the checker message (+1.5 in Baldur); oracle verifier on top of parser feedback (+6.4); validate-vs-understand instruction for human readers (negligible change). [a17, d02, d12]

**Human evidence.** Experts read proofs back and forth between lines; mathematicians disagree on short proofs; students attend to surface symbols. Only abstracts were read; no sample sizes were confirmed; no study links reading style to error rates or tests witness-seeking. [d12, d13]

## 6. Language models

**On intuitionistic logic itself.** One fine-tuning study targets it directly (TrialMaster on PropL: 109,887 train, 1,000 ID, 1,000 OOD; Llama-2-7B, one epoch). ID 100%, OOD 88.7% with failed paths, 59.3% correct-only, 75.6% with backtracking but no loss on failures. Best DFS reaches 88.4% at 72% more Lean calls (31,101). [b01-b04, c02] Older networks: Kusumoto's GNN prover 84% at 10 s vs tauto 40%; Sekiyama's seq2seq proofs were parseable but only 43-51.5% correct. [b09, b11]

**Classical versus intuitionistic validity.** No benchmark found in repeated searches. One anecdote: Strat2Rocq's LLM called a false implication intuitionistically valid and refused to prove it. [c14, d16, K17] The honest reading: we do not know the rate. A reasonable prior is that models default to classical reasoning, since training data and Lean/Mathlib are classical. [c20]

**Constructive answers with verifiers.** MathConstruct (121 problems, 14 models): o3-mini 60.54 average / 41.32 robust at USD 68.92; o1 44.90 / 24.79 at USD 415.33. Errors: unparseable, no solution, reject-premise, format, incorrect. o3-mini often produced unparseable output and recovered when told. QwQ rejected the premise in 13% of its errors. Python execution roughly doubles accuracy at about 5x cost. o1 reaches about 35% near 40k output tokens. [a21, c05, c06, c23, d01-d03]

**Typed reasoning.** Typed CoT on GSM8K: 19.6 to 69.8 (relaxed), 54.3 (strict). Gate acceptance precision 87.2%. Ablation: no certified-run selection 35.7. [b13-b15] Treat as a hypothesis (section 5).

**Witness-required answers.** EG-VAR: a Lean type whose inhabitant (a Sigma witness) is kernel-checked against tool evidence. 120/120 vs 114/120 and counterfactual 100% vs 80-90%. Formaliser error 1.7-3.3% on tables. [d14] Structured data only.

**Proof assistants and agents.**
- 2023: Baldur 47.9% vs 39.0%; LeanDojo 51.2/26.3. [a16, a17]
- 2024-25: Rango 32.0%; CoqPilot GPT-4o 34% of 300; Bayazit GPT-4o 49.2% informed; DeepSeek-Prover-V2 88.9% miniF2F-test, 49/658 PutnamBench. [a18, b17, b18, a19]
- 2026: AutoRocq 48.0/30.9; RAIN 90-95% on a 100-theorem sample (GPT-5.4: RAIN 95.0 pass@10, 92.7 per trial; Codex 96.0/94.7); coding agents (Claude Code 93.0/85.7, OpenCode 91.0/86.3) are close to the dedicated agent. [d10, d11] Long proofs remain the failure mode. A held-out recent project did not collapse RAIN. [d18]
- Verified code: P3 joint planning +4.6 to +11.2 points; most failures are proof elaboration (31.3%), not planning (8.3%). [c08, c24]
- Statement checking: compile 80.3% vs test 38.9%. [c09]
- Lean Copilot: 74.2% of steps automated vs 40.1%. [b23]

**Calibration and abstention.** Bilateral reasoning: macro-F1 0.699 vs 0.633 on GPQA at coverage 0.589 vs 1.0. Self-consistency agreement tracks correctness as a signal (d04). The abstention survey gives no headline number. [c10, d17]

**What changed results, by size.** Context 25.7 to 49.2 (+23.5); failed traces +29.4 (trained models); certified-run selection +34.1 (single source); code execution about 2x; oracle feedback +6.4; repair +1.5; self-consistency +17.9; step verifier +8.6 over vote.

## 7. What our agent should take

Overall: this subfield is background. Nothing here changes the schema by itself. The established items reinforce existing guardrails G2, G3, G5, G10. New ideas enter marked [S] only after a test.

### Add now (established)

| Item | Schema part | Status | Evidence |
|---|---|---|---|
| Treat a checkable witness as the strongest kind of evidence: where a cheap checker exists (code run, parser, table lookup), the answer must pass it. Already covered by G3 and S4/S8; cite this field as extra support. | G3, S4, S8 | [E] (mathematical fact plus proof-assistant practice) | K03; a12, a13, b29, c07 |
| Feed the checker's real error to the revision step; keep the repair budget small (1-2 rounds). Gains from repair are modest (+1.5 Baldur, +6.4 oracle on MathConstruct), so do not expect repair to carry a run. | S5, G2 | [E] | K13, K16; a17, c11, d02 |
| Supply local context (files, lemmas, similar solved items) before the first attempt for proof-like tasks. Context moved GPT-4o from 25.7 to 49.2. Memory lessons stay post-first-attempt (existing rule); task-local context is not a lesson. | S1, S3 | [E] | K14; b18, c12, c25 |
| Budget long constructions separately; success halves above about 30 steps, so split into subgoals (O3) with a check per subgoal. | O3, G12 | [E] | K25; d11, b20 |
| Use plain majority vote at equal samples as the baseline for any gate. | G7 | [E] | K23; d04, d05 |

### Test first

| Item | Schema part | Status | Evidence ids |
|---|---|---|---|
| Typed or checkable step certificates plus voting only among certified runs | S4, S7, G5 | [S], [C] | K11; b13-b16, d06 |
| Keep failed attempts with checker output visible in the trace instead of pruning | memory, S5, G2 | [S] | K05, K06, K07, K22; b03, b04, b05, d07 |
| Cap length of the failure trace | S5 | [S] | K07; b05 |
| Witness-required existence claims; flag claims without a witness | S8 | [S] | K24; d14 |
| Three-valued verdict (true, false, unknown), only after the first full attempt so G6 holds | S8 | [S] | K20; c10, d17 |
| Reason-before-step ordering in prompts | S2, S3 | [S] | K08; b06, b07 |
| Measure what fraction of agent steps are machine-checkable | S0 gate | [S] | K12; b16 |
| Classical vs intuitionistic validity as a calibration probe | memory/class record | [S], no data | K17; c14, d16 |
| Code execution as verifier on constructive items | S4 | [S] | K16; c06 |
| Test generated lemmas by dependants | S8, G3 | [S] | K19; c09 |

Note on G6: a witness gate must never produce an empty answer. If no witness passes, submit the best attempt flagged as unverified.

## 8. Concrete tests on our bench

All arms at equal tokens (setup cost counted, G7). Report plain pass rate, gate precision, abstention rate, and tokens per solved item.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 Gated vote vs plain vote | GSM8K-style and harder arithmetic word problems with exact answers (n >= 200) | A: CoT + majority vote over k. B: typed/checkable steps, vote among certified runs, fall back to A. C: answer-only k | Accuracy; precision of certified runs | B beats A by 0 to 8 points (not 50). If B <= A, drop. |
| T2 Failed attempts visible | Held-out logic puzzles with a checker (propositional, grid, ARC-style program checks) | A: failed attempts and checker output kept. B: only best-so-far kept. C: failures kept but truncated | Pass rate; tokens | A > B by a few points; C >= A (short beats long) |
| T3 Classical vs intuitionistic validity | 200 formulas: LEM, DNE, Peirce, Glivenko pairs, plus true intuitionistic theorems; ground truth from an IPC decision procedure | A: plain answer. B: proof or Kripke countermodel certificate, code verifies. C: CoT only | Accuracy; certificate validity; false-valid rate | Plain error high on non-theorems (models lean classical); B lowers false-valid rate |
| T4 Witness-required existence | "Find x such that P(x)" tasks with cheap checker (MathConstruct-style subset) | A: free answer. B: answer includes x, code checks, one repair round. C: B plus code execution | Accuracy; wrong-answer rate; cost per solved item | B > A; C roughly doubles A at higher cost |
| T5 Three-valued verdict | Mixed answerable/unanswerable fact and logic items | A: forced true/false. B: true/false/unknown after the first full attempt | Macro-F1; coverage; calibration | Higher F1 at lower coverage (as in c10). Adopt only if net score rises at fixed cost per item |
| T6 Step checkability census | 300 agent traces over several task types | Parse each step to a checkable form | Fraction checkable by task type | About 43% fully checkable (b16 value); sets where T1 and T4 apply |
| T7 Context before attempt | Proof-like or code-spec tasks | A: local lemmas and similar solved items. B: none | Pass rate | Large effect (b18 saw +23 points) |
| T8 Lemma test by use | Generated helper lemmas or functions | A: compile-only. B: run dependants | False-accept rate | B cuts false accepts (c09 gap 80.3 vs 38.9) |

## 9. What does not transfer, and why

- **Brouwer's philosophy.** Mental construction and choice sequences have no analogue for a model. They are disputed even among mathematicians; the bar theorem proof is held by many to be no proof. [a09, b28]
- **Dummett's meaning theory.** "Understanding is recognising a proof" is a claim about human understanding. It gives no operational rule for a model, and G10 says reasoning text is not evidence of understanding. [a10]
- **Lean/Coq results as intuitionistic evidence.** Lean/Mathlib is classical by default. The gains are about checkable proofs, not about dropping excluded middle. [c20]
- **TrialMaster numbers.** A 7B fine-tuned Llama-2 on a synthetic propositional fragment, ID 100%. Our agent does no training, so only the idea of retaining failed attempts can be tested. [b02]
- **Typed CoT numbers.** One preprint, subset n=199, weak baseline, only 43% of chains fully typed. GSM8K arithmetic is easy to check; open-ended tasks are not. [b16, d06]
- **Witness requirement.** EG-VAR works on tables where a formaliser is 1.7-3.3% wrong; free text lacks such a checker. [d14]
- **Abstention.** Bilateral reasoning trades coverage (0.589) for F1. G6 forbids abstaining on the first pass, so only a final-stage "unknown" flag fits. [c10]
- **Human proof-reading studies.** Abstract-level; no link to error rates. [d12, d13]
- **Old neural provers.** Kusumoto 2018 and Sekiyama 2017 used small networks; modern LLM provers are a different regime. [b09, b11]
- **Weak counterexamples.** Time-indexed on open problems, no use for an agent. [a01]

## 10. Open questions

1. Can LLMs tell classically valid from intuitionistically valid formulas, and does a countermodel requirement help? No benchmark exists. [d16]
2. Does certified-run voting beat CoT plus self-consistency at equal samples? [d06]
3. Do failed attempts kept in a prompted trace help general agents, and at what trace length? [d07]
4. What fraction of agent steps can become checkable witnesses, by task type? [b16, d14]
5. Does a witness requirement reduce hallucination in free text? [d14]
6. How do MathConstruct-style gains scale with 2026 models, and what is cost per solved problem? No new scores found. [d03]
7. Does three-valued output improve calibration in our agent? [c10]
8. How do mathematicians check proofs, and does witness-seeking predict fewer errors? Full texts of Inglis and Alcock 2012 and Panse 2018 were not readable. [d12, d13]
9. Do the 2026 Rocq agents hold under project-level shift beyond one held-out project? [d18]
10. Is the compile versus test gap in T2 general across proof assistants? [c09]
11. The exact TrialMaster Lean call count was not recorded; only "72% more" than 31,101-call DFS is known, and a no-loss variant used 13,600. [c02]
12. The exact model-to-number mapping in the DeepSeek-Prover-V2 comparison figure was not verified. [a23]

## 11. Sources

[V] opened, [M] snippet only.

Philosophy and logic
- [V] Moschovakis, SEP Intuitionistic Logic (rev. 2022). https://plato.stanford.edu/entries/logic-intuitionistic/ (a01-a06, b24-b26)
- [V] Iemhoff, SEP Intuitionism in the Philosophy of Mathematics (rev. 2019/2023). https://plato.stanford.edu/entries/intuitionism/ (a07-a10, b27-b29)
- [V] van Atten, SEP Brouwer. https://plato.stanford.edu/entries/brouwer/ (a11)
- [V] SEP Intuitionistic Type Theory (Martin-Lof, 2024). https://plato.stanford.edu/entries/type-theory-intuitionistic/ (a12)
- [V] Wadler (2015) Propositions as Types. https://homepages.inf.ed.ac.uk/wadler/papers/propositions-as-types/propositions-as-types.pdf (a13)
- [M] SEP development of intuitionistic logic. https://plato.stanford.edu/entries/intuitionistic-logic-development/ (c18)
- [M] Lean 4 / Mathlib background. https://lean-lang.org/ (c20)
- [M] Nuprl. https://nuprl-web.cs.cornell.edu/ (c22)
- [M] Proof-Carrying Plans. https://www.macs.hw.ac.uk/~ek19/pddl-verification.pdf (c17)

Theorem proving and LLM provers
- [V] An et al. (2024) Learn from Failure (TrialMaster, PropL). https://arxiv.org/abs/2404.07382 (a20, a25, b01-b05, c01, c02)
- [V] Next-Token Prediction Task Assumes Optimal Data Ordering (2024). https://arxiv.org/abs/2411.00863 (b06-b08)
- [V] Kusumoto, Yahata, Sakai (2018) Automated Theorem Proving in Intuitionistic Propositional Logic by Deep RL. https://arxiv.org/abs/1811.00796 (b09, b10, c03)
- [V] Sekiyama, Imanishi, Suenaga (2017) Proof Synthesis Guided by Neural Networks. https://arxiv.org/abs/1706.06462 (b11, b12)
- [V] Yang and Deng (2019) CoqGym. https://arxiv.org/abs/1905.09381 (a14); [M] c16
- [V] Zheng, Han, Polu (2021) miniF2F. https://arxiv.org/abs/2109.00110 (a15)
- [V] Yang et al. (2023) LeanDojo. https://arxiv.org/abs/2306.15626 (a16)
- [V] First et al. (2023) Baldur. https://arxiv.org/abs/2303.04910 (a17, a24, c11, c25)
- [V] Rango. https://arxiv.org/abs/2412.14063 (a18, c12, d18)
- [V] Ren et al. (2025) DeepSeek-Prover-V2. https://arxiv.org/abs/2504.21801 (a19, a23)
- [V] Tsoukalas et al. (2024) PutnamBench. https://arxiv.org/abs/2407.11214 (b21, b22)
- [V] Song et al. Lean Copilot. https://arxiv.org/abs/2404.12534 (b23)
- [V] CoqPilot. https://arxiv.org/abs/2410.19605 (b17)
- [V] Bayazit, Li, Si (2025) Case study on LLM Rocq proving. https://arxiv.org/abs/2508.18587 (b18-b20)
- [V] Xia et al. (2025) Can LLMs Learn Formal Logic. https://arxiv.org/abs/2504.20213 (c04)
- [V] Strat2Rocq (2025). https://arxiv.org/html/2510.10131v1 (c13, c14)
- [V] Lu et al. (2026) Adaptive Proof Refinement (Cobblestone). https://arxiv.org/abs/2510.25103 (d09)
- [V] Tu et al. (2026) AutoRocq. https://arxiv.org/abs/2511.17330 (d10)
- [V] RAIN (2026). https://arxiv.org/html/2610.30759 (d11)
- [V] P3 joint program-and-proof planning (2026). https://arxiv.org/abs/2608.09277 (c08, c24)
- [V] T2 testing in automated theorem proving (2026). https://arxiv.org/abs/2604.23698 (c09)
- [M] Aria code agents. https://arxiv.org/pdf/2607.06341 (c15)

Constructive tasks and typed reasoning
- [V] Balunovic et al. (2025) MathConstruct. https://arxiv.org/abs/2502.10197 (a21, a26, c05, c06, c23, d01-d03)
- [V] Perrier (2025) Typed Chain-of-Thought. https://arxiv.org/abs/2510.01069 (b13-b16, c07, d06)
- [V] Arkoudas and Batzoglou (2026) ProofGrid. https://arxiv.org/abs/2605.12524 (a22; abstract and task description only)
- [V] EG-VAR (2026). https://arxiv.org/abs/2607.12650 (d14)
- [V] Allen et al. (2026) Sound and complete neurosymbolic reasoning (bilateral). https://arxiv.org/abs/2507.09751 (c10)
- [V] Neural-guided Kripke countermodel synthesis, AITP 2026. http://aitp-conference.org/2026/abstract/AITP_2026_paper_33.pdf (d15)
- [M] Wei et al. (2022) Chain-of-thought prompting. https://arxiv.org/abs/2201.11903 (c21)

Baselines, abstention and humans
- [V] Wang et al. (2023) Self-Consistency. https://arxiv.org/abs/2203.11171 (d04)
- [V] Lightman et al. (2023) Let's Verify Step by Step. https://arxiv.org/abs/2305.20050 (d05)
- [V] Gandhi et al. (2024) Stream of Search. https://arxiv.org/abs/2404.03683 (d07, d08)
- [V] Wen et al. (2025) Know Your Limits (abstention survey). https://arxiv.org/abs/2407.18418 (d17)
- [V] Panse, Alcock, Inglis (2018). https://eric.ed.gov/?id=EJ1189822 (d12; abstract only)
- [V] Inglis and Alcock (2012) via OUP blog. https://blog.oup.com/2016/01/reading-mathematics-proofs/ (d13; abstract level)
- [M] d16 search note: no LLM benchmark on intuitionistic vs classical validity found.

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 5 established claims: 2 confirmed as written, 3 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **D03.07-K03** (reworded: the sources support less). Curry-Howard (Wadler, SEP) supports proofs-as-programs and decidable type-checking of formal proof terms, but checking an LLM reasoning trace exactly needs it translated into a formal term; the one empirical test (Perrier, single author, a GSM8K subset of 199 questions) finds type-certified runs only 87.2% correct (91.6% strict). Corrected claim: Under Curry-Howard a formal proof is a typed program, so a type checker can validate a formal proof term exactly; applying this to LLM reasoning traces requires translating them into formal terms, and a first test found type-certified GSM8K traces were correct only 87.2% of the time (91.6% under the strict gate).
- **D03.07-K15** (number corrected). DeepSeek-Prover-V2 reports 47/658 on PutnamBench (the 49 was an initial run before two misformulated statements were excluded); it is also an April 2025 snapshot, not a verified current best. Corrected claim: In April 2025 DeepSeek-Prover-V2-671B scored 88.9% on miniF2F-test but solved only 47 of 658 PutnamBench problems (about 7%), so formal-proof benchmarks were far from saturated on hard problems then.
- **D03.07-K23** (reworded: the sources support less). Numbers match, but 'only modestly' is the researcher's gloss: Lightman et al. describe the PRM as significantly outperforming ORM and majority voting (8.6 points over majority, 5.8 over ORM). Corrected claim: On a MATH test subset at best-of-1860, a process reward model solved 78.2% versus 72.4% for an outcome reward model and 69.6% for majority voting (8.6 points over majority); plain self-consistency alone adds 17.9 points on GSM8K for PaLM-540B (56.5 to 74.4).
- **D03.07-K01** (now single-source: only one opened source, code check).
- **D03.07-K02** (now single-source: only one opened source, code check).
- **D03.07-K04** (now single-source: only one opened source, code check).
- **D03.07-K21** (now single-source: only one opened source, code check).
