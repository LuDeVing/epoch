# Pragmatic logics (early): deep document

Scope note. This subfield is background for our agent (SUBFIELDS.md: "Background only"). Newton, Whewell and Dewey give no experiments. Their ideas matter because modern LLM work on abduction, hypothesis generation, falsification and causal inference tests the same moves. This document records those tests with numbers. Evidence ids (a01, b04, d02 ...) point to evidence_a-d.jsonl in this folder. Claim ids (K01 ...) point to claims.jsonl. Related earlier document, not repeated here: `01_abduction_and_ibe`.

Reading rule. Many 2026 sources use model names and arXiv ids we could not check outside the papers (GPT-5.6-Luna, Gemini-3.8-Flash, Qwen-3.5, GLM-5.1). Numbers are as reported. No study here tested a Claude model on the 2-4-6 or AbductionBench tasks. Only POPPER (c15) used Claude-Sonnet-3.5.

## 1. What it is

"Pragmatic logics" here means the early, working-scientist accounts of how to go from observed effects to causes and then check the cause.

- **Newton (1704, Opticks, Query 31).** Two phases. Analysis: experiments and observation, then induction from effects to causes, and from particular causes to more general ones. Synthesis: assume the found causes as principles and explain the phenomena (a01). Hypotheses not drawn from phenomena are "not to be regarded in experimental philosophy" (a02, a03). General Scholium (1713): "I do not feign hypotheses" means he could not deduce the cause of gravity from phenomena, so he does not claim one (a04).
- **Whewell (1837-1858).** Induction adds something new: the mind superinduces a conception on the facts (colligation). Kepler's ellipse colligated Mars's observed points; Tycho had the points but not the conception (a09). Guessing is part of discovery ("happy guesses", "boldness and license in guessing"), but a guess is not verified until tested (a10). Three tests: prediction of unobserved cases, consilience (explaining cases of a different kind than those it was built on), coherence (a11). Mill disputed this as intuitionism (1843; Whewell's reply 1849) (a12).
- **Dewey (1910, How We Think, ch. 6).** Five steps of a complete act of reflection: felt difficulty, location and definition, suggestion of a solution, reasoning out its bearings, further observation and experiment leading to acceptance or rejection (a06). Suggestion comes from past experience, not from the data alone. Accepting the first suggestion is uncritical; judgment should be suspended while evidence is hunted (a07). Burglary example: a rival idea blocks dogmatic acceptance, then at least three consequences are deduced and checked (a08).

Terminology notes. The phrase "happy thought" is not in the SEP Whewell entry; the text says "happy guesses" (a10). Dewey's "induction" is what Peirce calls abduction (a08). SEP Abduction (rev. 2025) separates the historic sense (generating hypotheses) from the modern sense (inference to the best explanation, i.e. selection) (a13).

What modern LLM work adds: measured numbers on (1) generating vs choosing explanations, (2) failing to test rivals, (3) anchoring on the first idea, (4) causal inference from correlation, (5) generate-test-revise loops, (6) automated falsification.

## 2. History and theories in depth

### 2.1 Newton: analysis then synthesis
- Opticks Book 1 opens by promising to prove properties of light "by reason and experiments", not explain them by hypotheses (a02). The book still ends with 31 Queries that are speculation in question form. So the ban was on unproved conjecture presented as fact, not on having causal ideas (a02).
- Query 28 attacks mechanical hypotheses (light as pression in a fluid medium) made up to explain everything (a03).
- Induction is "no demonstration of general conclusions" but the best way available; exceptions are allowed later if they occur (a01).
- SEP reading: a philosopher may entertain a hypothesis but may not claim it was established by experiment, observation or reasoning. Rules of reasoning were added in 1713; the first two govern causal reasoning (a04).
- The 1672 exchange: Hooke called Newton's colour theory a "hypothesis of saving the phenomena of colours". For Hooke the word was not negative. Newton said colours are original properties of sunlight, shown with one or two prisms (a05). The label did not decide the status; the design of the test did.

### 2.2 Whewell: colligation, happy guess, consilience
- Colligation: the new conception that binds facts. Without it the facts are a list (a09).
- Snyder's reading: conjecture meant an unverified conclusion, not a non-rational leap. A hypothesis formed in a non-inductive way cannot be verified (1831 review of Herschel) (a10).
- Consilience: a hypothesis is confirmed far more if it also explains cases of a different kind. Newton's inverse-square law joins inductions from Jupiter's moons, planets and falling bodies. Neptune (1846) is the prediction example. Phlogiston's negative weight is an ad hoc failure (a11).
- Fundamental Ideas (Space, Time, Cause, Resemblance) are supplied by the mind and shape what counts as a fact (a12). For an LLM the analogue is priors in the weights.

### 2.3 Dewey: reflective thinking as a loop
- Five steps, order not strict; steps 1 and 2 often fuse (a06). The analysis rests on three worked cases (elevated train, flagpole, soap bubbles). No measured sample.
- Key claim for us: good and bad thinking differ most in the hunt for evidence that bears the suggestion out or shows it absurd (a07).
- Diagnosis precedes hypothesis (doctor example): explore the trouble before the first suspected disease takes possession (a07).

### 2.4 Philosophical neighbours
- Peirce vs IBE: SEP says Peirce's formulation does not capture what most now mean by abduction. Harman (1965) treats induction as a special case of abduction (a13).
- Van Fraassen's "best of a bad lot": the best candidate you thought of can still be false. Replies require the best to be good enough (ABD2) or the conclusion to be comparative (ABD3). Lipton's catch-all negation was rejected as uninformative (a14).
- Klayman and Ha (1987), Navarro and Perfors (2011): positive testing is near-optimal when correct hypotheses are sparse; falsification as goal differs from falsification as method (b08). Lapidow and Walker (2019): repeated positive tests check invariance across cases (b08, b09).
- Douven and Schupbach (2015): in three experiments, human belief updates followed an explanationist rule better than strict conditionalization (a15, snippet only).
- LLM-specific philosophy. Floridi et al. (2025): LLM output has an abductive appearance caused by learned associations; it cannot verify truth; generate, then check (a28, b26). Zahavy (2026): LLMs lack the jump because of missing embodied simulation and an error signal (b24). Balani and Panda (2026): the missing ingredient may be a physical cost of error (b25). No experiment settles this (K22, contested).

### 2.5 The human 2-4-6 background
- Wason (1960), as restated by Jhaveri et al.: 29 participants, 6 named the right rule first time, 21 of 29 eventually did, 45-minute limit. First-time solvers had mean incompatible-to-compatible test ratio (I:C) 1.79 vs 0.24; second announcement 0.50 vs 0.19 (b07, d05; Wason's paper not opened).
- Tweney et al. (1980): the Dax/Med dual-goal instruction roughly doubled success (b12; not opened).
- Gale and Ball (2006, abstract opened): single-goal success about 20%, dual-goal over 60%. Producing at least one descending triple mediated the effect. It held for Dax/Med labels and for fits/does-not-fit labels, favouring goal-complementarity over a positivity-bias account (d06). A search summary of Gale and Ball (2003) gave mean negative triples 4.41 (SD 1.99) for solvers vs 2.22 (SD 2.24) for non-solvers (b11, snippet only).
- Individual differences: 200 adults, 9 tasks (Wason selection, 2-4-6, interviewee); bias scores correlated more across paradigms within a component than across components within a paradigm. A partial common confirmation-bias factor exists. The information-search component converged least (b10).

## 3. Core findings with exact numbers

Status: established = 2+ independent sources or primary text; single-source; contested; human-only; older models only.

| Finding | Numbers | Source (ids) | Status |
|---|---|---|---|
| Newton, Whewell, Dewey put hypothesis after effects and demand a test on new consequences | 2 phases (Newton), 3 tests (Whewell), 5 steps (Dewey) | a01, a06, a08, a09, a11 (K01) | established (texts, no data) |
| First suggestion cannot come from data alone; suspend it | Burglary case: 2 rivals, >=3 deduced consequences | a07, a08, a10 (K02) | established (text only) |
| Human 2-4-6 standard vs dual-goal | about 20% vs over 60% success | Gale and Ball 2006 (d06) | established, human-only |
| Human 2-4-6, Wason 1960 | 6/29 first time, 21/29 eventually; I:C 1.79 vs 0.24 | d05, b07 (restated) | single-source, second-hand |
| Common confirmation-bias factor | N=200, 9 tasks; alpha >= 0.69 for 6 of 9 measures | b10 | single-source, human-only |
| LLMs under-falsify in 2-4-6 games | 11 LLMs, 80 episodes per variant, 45 turns; success 6% to 78% | Jhaveri 2026 (b01, d01) | established (one paper, read twice), no Claude |
| More falsifying tests go with more success | Spearman about 0.75 thinking, 0.54 non-thinking (read from figure text) | b02, d01 | single-source |
| Thinking mode lifts success, not I:C | Qwen3 8B/14B/32B non-thinking baseline success 0.06/0.23/0.33 | b03, d02 (K09) | single-source |
| Think-in-Opposites, Dual-Goal prompts | TiO raised success in 11/11 settings, Dual-Goal 8/11; I:C up in 18/22; mean 42% to 56%; significant for thinking models only | b04, d03 (K07, K23) | single-source; no equal-token arm |
| Token cost | non-thinking 6-24 tokens/turn; thinking 950-2280; Qwen3-8B thinking 1088 baseline, 1716 TiO, 2143 Dual-Goal | d02 | single-source |
| Distilling falsifying behaviour | 72,000 examples; 8B nearly tripled success; AIME 2025 0.33 to 0.60 (p=0.0386); 32B not significant; GSM8K loss <=2% | b05, d04 | single-source, training |
| Blicket transfer | 192 episodes; Qwen3-32B TiO non-thinking success 0.64 to 0.56 while I:C 1.00 to 1.33 | b06 | single-source; some cells worse |
| Recognising vs generating an explanation | ART 84.5 vs 38.2; e-CARE 82.8 vs 47.5 (row averages, 8 LLMs incl. 2B); multi-answer costs 10.6 pts (up to 27.7) | a19, b15, d08 (K03) | single-source |
| Pooled abduction / deduction / induction | medians 42.5 / 79.96 / 28.8 | a25, b22 (K04) | contested (pooled, shared authors) |
| ART 2019 | human 91.4%; BERT 68.8% (1,000-item subset); gap about 22.6 | a16 | established, older models |
| Anchoring on first explanation | 78.5% of 400 episodes name the same actor every turn; 7 wrong-to-right, 2 right-to-wrong | a21, b17, d09 (K10) | single-source; one dataset, reasoning off |
| First-question relevance | 35% relevant; correct 39.7% vs 16.6% (2.4x; 1.8-3.1 by model) | a21, d10 | single-source; correlational |
| CoT on abduction | helps: neulr 13.3 to 68.0, proof_writer 15.3 to 52.7, medcase 23.3 to 42.7; hurts: uniadilr_hgc 40.0 to 2.7, matter_to_mechanism 76.7 to 64.7, uncommonsense 34.7 to 18.7 | a20, b16 (K11) | single-source |
| Longer traces, lower accuracy | GPT-5.6-Luna short inputs 78.5% at two steps, 53.1% at eight | d10 | single-source |
| IBE-Eval selector | up to 77% on COPA, +17 vs GPT-3.5 judge, +27 vs random; Spearman 0.64 (p<0.01) vs 0.31 (ns); humans 96%/91%, kappa 0.68 on 100 pairs | a17, b13, d19 (K05) | single-source; authors as raters |
| IBE features | wrong option: proof depth +6%, concept drift +10%; parsimony +14% over consistency; uncertainty +13 pts COPA, +4 E-CARE | a18, b14 | single-source |
| GEAR set scoring | 9 LLMs, 4 benchmarks, 1,500 problems, 50,340 hypotheses; 70B-class about 20% consistent; gold labels mark about 80% of plausible hypotheses wrong | a23, b19 (K21) | single-source |
| Syllogistic abduction | 216 items; zero-shot GPT-4 41.7, GPT-3.5 31.0, Llama3-8B 37.5, Llama3-70B 37.0; deduction GPT-4 72.2; belief bias about 10 pts; few-shot GPT-4 28.7 | b21 | older models only |
| Corr2Cause | best F1 33.38 (BART MNLI), random 20.38, text-davinci-003 29.08, positive rate 18.85% | c01 (K15) | single-source (re-checked) |
| Fine-tuning does not transfer | RoBERTa-Large F1 94.74 to 65.05 (paraphrase), 60.20 (variable refactoring) | c02 | single-source |
| CLadder | GPT-4 62.03, CausalCoT 70.40 (+8.37), random 49.27; CausalCoT +9.65 on anti-commonsense | c03, d15 (K16) | established (re-opened) |
| CLadder names | GPT-4 commonsense 62.27, nonsense 63.09, anti-commonsense 60.47 | d15 | single-source |
| CausalCoT steps | node F1 99.34, edge F1 97.01; estimand deduction about 47.5; arithmetic 99 | c04 (middle values approximate) | single-source |
| Kiciman et al. | pairwise 97% (+13 over Mosaic 83%); counterfactual 92% (+20); necessity/sufficiency vignettes 86%; 97% is weighted | c05 (K17) | contested (recall vs inference) |
| Recall check | GPT-4 recalls 61% of remaining Tuebingen cells, 25% of rows; GPT-3.5 58% and 19% | d14 | single-source |
| Corpus frequency | OLMo-7b-Instruct F1 vs mentions Pearson 0.80; direction task 0.51 | d18 | single-source, 7B models |
| Causal parrots | always-Yes gives 75% on Causal Chains; no significant gap symbolic vs natural names | c06 | single-source |
| ChatGPT event causality | close-ended P 27.6, R 80.2, F1 41.0; open 7.4-12.0; only 10.29% of Why questions contain "not" | c07, c08 | older models only |
| 2026 Corr2Cause zero-shot | F1 GPT-4 29.1, GLM-5.1 thinking 34.2, Qwen3-30B 32.8; with interventional loop 93.2 and 92.1 | d16 (K26) | single-source |
| Explicit CPDAG schema | Qwen3.5-27B F1 77.48 to 86.48; renamed +10.46; paraphrase +8.79; no PC prompt 36.21; no thinking -14.41 | d17 | single-source; baseline already structured |
| Generate-test loop | HypoGeniC +31.7, +13.9, +3.3, +24.9 over few-shot; Hypothesis Search ARC 30% vs 17% direct (33% human pick) | c09, c11 (K12) | established |
| Literature plus data | +8.97% over few-shot, +15.75% over literature-only, +3.37% over data-only; human accuracy +7.44 and +14.19 | c10 | single-source |
| Feedback plateau | ARC iterations 0-3: summarised 24/28/28/30; human-selected 26/31/33/33; human-written 38/44/45/45 | c21 (K13) | single-source |
| Self-revision without outside check | GPT-4 GSM8K 95.5, 91.5, 89.0 (1, 3, 5 calls); GPT-3.5 CommonSenseQA 75.8 to 38.1; revision hurt in 20/28 BoolQ, 10/28 GSM8K, 9/26 Corr2Cause settings | d12, d13 (K25) | established |
| POPPER falsification | Type-I level 0.1; +66.5% power over ReAct on DiscoveryBench; 3.17x Self-Refine on TargetVal-IL2; vs 9 experts no significant difference, 9.7x faster | c15, c22, c23 (K14) | single-source |
| Devil's-advocate diagnosis | 16 cases, 80 runs; initial correct 0/80; top differential 57/80 (71.3%), top two 64/80 (80.0%) | d11 (K28) | single-source; no control |
| Root cause analysis agents | ReAct: 66% of wrong answers say insufficient information (CoT 32%, retrieval k=10 18%) | c18 (K19) | established pattern, small |
| Backward chaining | LAMBADA calls under 30 per example vs SI 100-200+ at depth 3+ (garbled figure text) | c16, c26 (K18) | single-source |
| Process reward for abduction | CEDAR-GRPO +7.4 average over base, +2.7 over correctness-only GRPO, max +30.8 | a26, a27 (K20) | single-source, training |
| Cognitive biases in LLMs | 30 biases, 20 LLMs, 30,000 tests; all 30 present in some models | b27 | single-source |

## 4. Mechanisms and models

Each mechanism is written so an engineer can build it.

### 4.1 Two-stage abduction (generate then select)
- Stage A: produce a pool of candidate causes. Stage B: choose among them. Keep the stages separate (a13, a25, b22).
- Selection is far easier than generation (a19, d08). A pool without the true cause caps everything ("best of a bad lot", a14).
- Build: sample candidates in fresh contexts; dedupe by predicted behaviour in code, not by wording (diversity does not come from model size; b20); score the pool, not one item (GEAR, a23).

### 4.2 Analysis then synthesis as a loop (Newton)
1. Collect effects (observations, examples).
2. Induce a candidate cause or rule.
3. Use the cause as a premise: derive what else must hold.
4. Test the derived consequences on cases the cause was not fitted to.
- This is HypoGeniC (propose, check against examples, update from failures; c09), Hypothesis Search (words, then program, run on observed, apply to new inputs; c11) and Literature plus Data (c10).
- Verification is code execution, not model opinion. Human-written hypotheses beat model-written ones in the same loop (38-45 vs 24-30 on ARC; c21). The ceiling is hypothesis quality, not loop count.

### 4.3 Dewey's loop as a state machine
Difficulty (trigger), define the problem, suggest (several), deduce consequences, test, accept or reject. Map: S1 UNDERSTAND, S2 REPRESENT, S3 GENERATE, S4 TEST, S5 REVISE, S7 SELECT. The step the schema may under-use is "suspend judgment": do not let the first candidate take possession (a07). AbductionBench shows the failure (78.5% no revision, d09). No LLM study scaffolds on Dewey directly (d22, K27).

### 4.4 Falsification mechanics (Wason, Jhaveri)
- I:C = tests the current hypothesis predicts will fail, divided by tests it predicts will pass. Code can compute it if the agent writes its prediction before each test.
- Interventions: Think-in-Opposites ("propose a test that would fail if your guess is right"); Dual-Goal (name a rule and its complement; label tests as each). The effect runs through at least one test outside the hypothesis (d06).
- Boundary: positive testing is efficient when the true rule is narrower than the guess (b08). The 2-4-6 task is built so the true rule is broader than the tempting one, which punishes positive tests. Pick the test type by whether the hypothesis is likely narrower or broader than the truth.

### 4.5 Statistical falsification (POPPER)
- Turn a hypothesis into measurable implications. For each, an agent designs a test and returns a p-value; convert to an e-value; combine sequentially; stop when the product crosses 1/alpha (alpha 0.1). Cap tests (3 on DiscoveryBench, 5 on target validation). A relevance checker screens each test (c15, c23).
- Type-I error stayed under nominal level; most baselines inflated it. Direct code generation had lower power than a ReAct coding agent (c23).

### 4.6 IBE selector (code-computable features)
Score each candidate explanation by consistency (weak, because LLMs build consistent stories for wrong answers), parsimony (proof depth, concept drift), coherence, and linguistic uncertainty (hedge count). Fewer steps, fewer new concepts and fewer hedges go with the correct option (a17, a18, b14). Larger models over-rationalise more.

### 4.7 Causal bookkeeping outside the model
- CausalCoT: the model draws the graph well (node F1 99.3, edge F1 97.0), is weak at the formal steps (estimand deduction about 47.5), and arithmetic is fine (99) (c04). So the model translates text to structure; code does estimands and arithmetic.
- Externalised CPDAG: write the completed graph in a fixed schema, then check the claim against it (d17). Interventional loop: the model answers only local queries; belief updating happens outside it (d16).
- Rival-structure checklist: parent, child, ancestor, descendant, confounder, collider (six relations; 3N(N-1) hypotheses per graph; c24).

### 4.8 Backward search
LAMBADA: four prompted modules reason backward from the goal. Better on deep proofs with fewer calls (c16, c26). Maps to O5 (work backwards).

### 4.9 Revision control
Revise only with an outside check. Without it, accuracy falls over rounds (d12, d13). With code-checked feedback, gains plateau at 2-3 rounds (c21).

## 5. What holds up

### 5.1 Re-checks and replications
- Re-read against the PDFs: Corr2Cause numbers (c01), CLadder (c03, d15), Kiciman 97/92 (c05, d14), Hypothesis Search 30 vs 17 (c11), HypoGeniC gains (c09), IBE-Eval Spearman and 77% (a17, d19), Jhaveri success range, I:C and token cost (d01-d03), AbductionBench 84.5/38.2, 78.5%, 2.4x (d07-d10). They match. Scope is narrower than the abstracts imply (5.3).
- Correction (critique): 29.08 F1 on Corr2Cause belongs to text-davinci-003, not GPT-4 (c01).
- Wason 1960, Tweney 1980 and Gale and Ball 2003 figures were not read in primary form. Only the Gale and Ball 2006 abstract was (d06).
- No independent replication of any 2026 LLM paper was found.

### 5.2 What worked
- Generate-propose-verify loops with code feedback (c09, c10, c11, c21).
- Explicit procedure for causal tasks: CausalCoT +8.37 (c03); CPDAG schema +9 F1 (d17); interventional loop to 90+ F1 (d16).
- Falsification prompts for thinking-mode models (b04, d03).
- Automated sequential falsification with error control (c15, c22).
- Code-computable selection features beat an LLM judge (a17).
- Training with process rewards (a26) and distilling falsifying behaviour (b05). Not usable by a no-training scaffold, but they name the target behaviours.

### 5.3 What failed or has narrow scope
- Self-revision without outside evidence (d12, d13).
- Few-shot CoT did not fix Corr2Cause (c01); ICL and CoT made ChatGPT's causal hallucination worse (c07); CoT hurts open hypothesis generation (a20).
- Fine-tuned causal skill does not survive paraphrase or renamed variables (c02).
- Dual-Goal gave a small drop for non-thinking models (d03). TiO non-thinking Blicket lost accuracy in some cells (b06). Gemini-2.5-Pro, already strong, gained little (d03).
- Few-shot swung syllogistic abduction unpredictably: GPT-4 41.7 zero-shot to 28.7 few-shot (b21).
- Human-written hypotheses beat model-written ones even with feedback (c21).
- Scope limits: anchoring is one dataset (AthenaBench), reasoning disabled, low base accuracy, 7 episodes improved (d09). The 84.5 vs 38.2 gap mixes formats and metrics with different chance rates (d08). Pooled medians (42.5 vs 80.0) mix models, prompts and datasets, and survey and benchmark share authors (critique).

### 5.4 Moderators
- Thinking mode: needed for falsification prompts to be significant (d03). Thinking alone does not raise I:C (b03).
- Model strength: strong models have high baselines and gain little (d03).
- Task semantics: semantic names allow recall (d14, d18). CLadder GPT-4 is flat across commonsense, nonsense and anti-commonsense names (d15). So recall explains Kiciman's tasks more than CLadder's. Open (K17).
- Prompt wording: how "cause" is phrased moves ChatGPT F1 by tens of points (c08). Label balance: always-Yes gets 75% on Causal Chains (c06).
- Trace length: shorter is better for open generation, longer for chained derivation (d10).
- First-question quality: 2.4x (d10).

### 5.5 Competing explanations
- Confirmation bias vs rational positive testing (b08, b09). The LLM I:C result favours falsification for the 2-4-6 setting only.
- Gain from falsification prompts vs gain from extra tokens. Thinking mode costs 950-2280 tokens per turn vs 6-24; interventions add more (d02). No equal-token arm exists.

## 6. Language models

### 6.1 Recognising vs producing explanations
- AbductionBench (27 datasets, 8 LLMs, judged by gpt-oss-120b): selection vs generation 84.5 vs 38.2 (ART), 82.8 vs 47.5 (e-CARE) (d07, d08). Best average 60.0 direct and 67.0 CoT (Gemini-3.8-Flash); worst 25.4 and 27.2 (Qwen-3.5-2B). Interactive and passive runs had native reasoning disabled (d07). No frontier reasoning mode and no Claude.
- A non-LLM System One system (Jev) matches or beats small LLMs on short-evidence selection and falls behind on longer cases (a22).
- Abduction from inverse syllogisms: GPT-4 41.7 zero-shot; belief bias about 10 points; negative-answer bias (GPT-4 chose Negative 67.9% when truth was 16.7%) (b21).

### 6.2 Falsification
- 11 LLMs on a 2-4-6 style game: success 6% to 78%; all favour confirming tests (b01, d01). Models: Qwen3 (8/14/32B), Llama-3.3-70B, GPT-4o, Gemini-2.5-Pro, QwQ-32B, R1-distill-70B. No Claude.
- Human-derived prompts lift mean success 42% to 56% (b04). Mixed or slightly negative for non-thinking models.
- Distillation: 8B nearly tripled success; AIME 2025 0.33 to 0.60 (p=0.0386) (b05, d04).
- Broader bias profile: all 30 tested biases appeared in at least some of 20 LLMs (b27).

### 6.3 Anchoring and revision
- 78.5% of 400 episodes unchanged. Gemini-3.8-Flash 40 to 44%; GPT-5.6-Luna 24 to 30% (d09).
- Revision without new evidence: GPT-4 GSM8K 95.5 to 89.0 over 5 calls (d12). On 29 open models, revision both recovers and breaks answers: Qwen3-Coder-30B-A3B on Corr2Cause 56.06 to 83.70; Llama-3.1-8B GSM8K +25.5 points while turning 19.1% of correct answers wrong; a gate added only 0.60 points over always-revise in one case (d13).
- Forced multi-agent differential on cases built to start wrong: 0/80 to 57/80 top-1 (d11). Schema G9 (no debate) says debate gains are mostly extra sampling. This study has no sampling control, so it neither confirms nor refutes G9.

### 6.4 Causal inference
- Formal structure: Corr2Cause near chance (c01); still low 30s F1 for 2026 models zero-shot (d16). Explicit structure lifts it (d16, d17).
- CLadder: GPT-4 62.03 vs random 49.27; CausalCoT 70.40 (c03).
- Semantic tasks: Kiciman 97% pairwise, 92% counterfactual (c05). Memorisation partly explains it: 61% cell recall (d14).
- Event causality: ChatGPT assumes causes that are not there (c07).
- Root cause analysis: RCAgent beats ReAct on four aspects using self-consistency over trajectories and observation compression; deployed at Alibaba Cloud Flink (c17). ReAct often stops with "insufficient information" (66% of wrong answers; c18).

### 6.5 Hypothesis generation
- HypoGeniC +31.7/+13.9/+3.3/+24.9 over few-shot (c09). Cross-model: GPT-3.5 hypotheses with Claude-2.1 inference 75.3 vs 56.7 on one set (c09).
- Hypothesis Search ARC 30% vs 17% (c11): 100-problem subset, GPT-4 era.
- MOOSE: expert validness 3.224 to 3.750 over 4 feedback iterations (1-5 scale); random inspirations raise novelty, lower validness (c13).
- Zero-shot biomedical hypotheses later supported by post-cutoff literature (c14; metrics not extracted).
- GEAR: 70B-class about 20% consistent hypotheses (a23).

### 6.6 What changed performance, by how much
| Change | Effect |
|---|---|
| Think-in-Opposites / Dual-Goal, thinking models | mean success 42% to 56% (b04) |
| Thinking mode | success up, I:C unchanged (b03) |
| CausalCoT on GPT-4 | +8.37 (c03) |
| CPDAG schema, Qwen3.5-27B | +9.0 F1 (d17) |
| Local interventional loop | low 30s to 90+ F1 (d16) |
| Hypothesis Search loop | 17% to 30% (c11) |
| HypoGeniC | +3.3 to +31.7 (c09) |
| CoT on open abduction | from +54.7 (13.3 to 68.0) to -37.3 (40.0 to 2.7), by dataset (a20) |
| Self-revision, no outside check | -6.5 (GPT-4 GSM8K, 5 calls) (d12) |
| Process reward training | +7.4 average (a26) |

## 7. What our agent should take

Schema parts: G guardrail, S state, O operator, memory. Status: [E] established, [S] single-source, [C] contested.

### Add now (established)
1. **Hypotheses stay labelled untested until they pass a check on something they were not fitted to.** Part G3/S8; already in the schema. Texts and loop results agree (a06, a08, a11, c09, c11, c21; K01, K12). [E]. Cite as support; no new element.
2. **Generate-then-verify with code as the verifier.** Propose several candidates, run them, keep survivors, apply to new inputs (c09, c10, c11, c21; K12). [E]. Part S3/S4; already in the schema, now with more support.
3. **No revision from the model's opinion alone; when S5 has no code-located failing output, do not revise (one round at most).** GPT-4 GSM8K 95.5 to 89.0; harm in 20/28, 10/28, 9/26 settings (d12, d13; K25). [E]. Part G2/S5.
4. **Keep generation and selection as separate stages with separate tests.** (a13, a19, d08; K03). [E] for the split, [S] for the size of the gap. Part S3 vs S7.
5. **Causal items: check any gain against a majority-answer baseline; fix the wording of "cause" once; move graph, estimand and arithmetic bookkeeping to code or fixed schemas.** Always-Yes 75% (c06); wording moves F1 by tens of points (c08); CausalCoT +8.37 (c03); model good at graph drawing, weak at estimands (c04). [E] (K16). Part G5/S0.
6. **When evidence is thin, return ranked candidates, not "insufficient information".** ReAct 66% of wrong answers (c18; K19). [E]. Part G6.
7. **Log a code-computed falsification measure (I:C) per run.** A measurement, not a behaviour change. Correlation with success: b02, d01 (K06). [S] for the link; logging is our design. Part memory/run log.

### Test first (not established)
1. **Dual-Goal wording in S4 (name the complement rule; one test the guess says will fail).** Human 20% to over 60% (d06; K24) [E, human]; LLM 42% to 56% on thinking models (b04, d03; K07) [S], no equal-token arm, no Claude. Part S4. UNKNOWNS U1.
2. **List 3 rivals before testing (Dewey's suspended judgment).** (d11; K02, K28) [S]. Part S2/S3. U2.
3. **Code-forced re-rank of rivals when new evidence arrives.** 78.5% no revision (d09; K10) [S]. Part S5/S6. U3.
4. **Parsimony and hedging counts as selection features.** Spearman 0.64 vs 0.31; two small datasets (a17, d19; K05) [S]. Part S7. U4.
5. **Short reasoning or none for open hypothesis generation.** (a20, d10; K11) [S]. Part S0/G11. U5.
6. **Held-out-kind (consilience) check for candidate rules.** Our design; GEAR tests only same-kind held-out inputs (d20; K27). Untested as a selector. Part S7/S8. U6.
7. **Externalised structure for formal causal questions.** +9 F1, +10 on renamed variables (d17); 90+ with interventional loop (d16; K26) [S]. Part S2/G5. U7.
8. **Rival-structure checklist (confounder, collider, reverse cause).** (c24) [S]. Part S2. U8.
9. **Backward-chaining planner (O5) vs forward at equal tokens.** (c16, c26; K18) [S]. Part O5. U9.
10. **Budgeted sequential statistical test step for tasks with data.** (c15; K14) [S]. Part S4/S8. U10.
11. **Refinement rounds 2 vs 3 with code feedback.** (c21; K13) [S]. Part S5. U11.

Section 4b stays: no new operator is added from this subfield (a29). G1 (doubt only on a signal) does not conflict with items 2 and 3: the rival list is part of generation, and the re-rank fires on new evidence, which is a signal.

## 8. Concrete tests on our bench

All arms at equal total tokens (prompt plus output, setup included). Use the bench harness. Paired comparisons.

| # | Item type | Arms (equal tokens) | Metric | Expected effect |
|---|---|---|---|---|
| T1 | 2-4-6 style rule discovery, 60 rules, 45 turns max, plus 30 bench induction items | A plain thinking with extra budget; B same plus Dual-Goal wording; C B-style wording with budget cut to match A | success rate; I:C; tokens per episode | B over A by 5-14 points if real (Jhaveri +14 mean on thinking models) |
| T2 | Diagnosis items with a tempting first answer, 80 items | A test first idea; B list 3 rivals, one distinguishing test each, then test; C best-of-N at matched tokens | top-1 accuracy; share where final differs from first | B over C by 10+ points; if B equals C, the effect is extra sampling (G9) |
| T3 | Evidence arriving in 4-6 turns, 60 items | A free updating; B code forces a rival re-rank after each item | wrong-to-right and right-to-wrong counts; final accuracy | more wrong-to-right under B; watch right-to-wrong |
| T4 | Choose the best explanation, open domain, 100 pairs, own gold | A self-judge; B judge plus code features (length, new concepts, hedge count); C features only | agreement with gold | B over A by 5+ points; check hedge signal on Claude |
| T5 | Open hypothesis generation on labelled data, 5 datasets | A CoT; B short; C short plus sample-and-verify | held-out accuracy of surviving rule; tokens | B or C at least equal to A at fewer tokens |
| T6 | Rule induction with two data kinds | A select by same-kind held-out fit; B select by different-kind held-out fit | accuracy on third kind | B over A by 5+ points |
| T7 | Corr2Cause-style, renamed variables, 200 items | A plain; B externalised CPDAG then check; C code-held graph, model answers local queries | F1; accuracy vs majority | B over A by 8+ F1; C larger |
| T8 | Deep derivations (depth 3-5), 80 items | A forward planner; B backward planner (O5) | accuracy; calls per item | B higher at depth 3+, fewer calls |
| T9 | Data-backed hypothesis validation, 40 tasks | A free test and judge; B sequential e-value, cap 3 | Type-I error at 0.1; power | B keeps Type-I under 0.1; A inflates |
| T10 | Code-checkable induction, rounds 1-4 | fixed token cap, rounds varied | accuracy by round | plateau at 2-3 |
| T11 | Kiciman-style pairwise direction, original vs scrambled names, 300 pairs | A original names; B scrambled | accuracy gap | gap shows recitation share |
| T12 | Causal questions incl. no-cause cases, 100 items | A plain; B rival-structure checklist | false-cause rate; accuracy | B lowers false causes |

## 9. What does not transfer, and why

- **Newton's ban on hypotheses.** Opticks itself ends in speculative Queries (a02). Our agent needs candidate guesses. The useful rule is "label as untested" (a04).
- **Whewell's Fundamental Ideas and the happy guess as human insight.** No data on LLM leaps. The claim that LLMs cannot jump (b24) is an argument; the reply disagrees on the cause (b25).
- **Dewey's five steps as a fixed order.** Dewey says order is not strict (a06). Armchair analysis of three examples.
- **Human 2-4-6 numbers.** From people in 45-minute sessions (d05). LLM success depends on thinking mode, model and rule set. The task is built so positive tests fail (b08). Real discovery often has narrower true rules, where positive tests work.
- **"Always test negatives."** Rejected: positive testing is near-optimal when correct hypotheses are sparse (b08).
- **Training results** (distillation, CEDAR-GRPO, GEAR curriculum) are outside our no-training scaffold (b05, a26, a24). Only the behaviours transfer, as prompts or code checks.
- **Pooled medians and benchmark averages.** 42.5 vs 80.0 and 84.5 vs 38.2 mix models, formats and chance rates (critique). Not a forecast for a frontier agent.
- **"Consilience" in recent LLM papers.** The 2026 verifier-free scaling paper means confidence trajectories, unrelated to Whewell (d21).
- **Production RCA numbers.** Private company data, no public replication (c17, c18).
- **IBE-Eval hedging signal.** Depends on model style; may shift with reasoning models (a18).
- **Small, non-reasoning models.** Much 2026 evidence (AbductionBench interactive and passive, GEAR) uses reasoning off and 2B-31B models (d07).

## 10. Open questions

1. Does a forced falsification step raise a Claude-class agent's success at equal tokens, or does extended thinking alone give the same gain? (gap 1; d02)
2. Do the AbductionBench gaps and the anchoring result hold for frontier reasoning models? (gap 2)
3. Does listing 3 rivals before testing beat testing the first idea at equal tokens? (gap 3; d11)
4. Is Kiciman's 97% recitation or inference on current models when names are scrambled? (gap 4)
5. How many refine rounds pay off when the verifier is the model itself? (gap 5; d12, d13)
6. Does the IBE signal generalise beyond COPA and E-CARE to open-domain choice with independent raters? (gap 6; d19)
7. Primary-source numbers for Wason 1960, Tweney 1980, Gale and Ball 2003 and 2009 remain unopened. (gap 7)
8. Does consilience (held-out-kind fit) select better hypotheses than same-kind fit? (gap 8; d20)
9. Is there an LLM study using Dewey's steps or "multiple working hypotheses" as a scaffold? None found by title and abstract search (gap 9; d22). Absence is not proof.
10. Do the 2026 numbers survive independent replication? Model names and ids were not checkable outside the papers.
11. Whether LLM abduction is "real" (K22) is not testable on a bench. Only the operational question is.

## 11. Sources

[V] = opened and read. [M] = snippet or second-hand only.

- [V] Newton (1704) Opticks, Query 28 and 31, Part I preface. https://www.gutenberg.org/cache/epub/33504/pg33504.txt (a01-a03)
- [V] SEP Newton's Philosophy (read to about 100,000 of 170,000 characters). https://plato.stanford.edu/entries/newton-philosophy/ (a04, a05)
- [V] Dewey (1910) How We Think, ch. 6. https://www.gutenberg.org/cache/epub/37423/pg37423.txt (a06-a08)
- [V] SEP Whewell (Snyder). https://plato.stanford.edu/entries/whewell/ (a09-a12)
- [V] SEP Abduction (Douven, rev. 2025). https://plato.stanford.edu/entries/abduction/ (a13, a14)
- [M] Douven and Schupbach (2015) Cognition. https://philpapers.org/rec/DOUTRO-8 (a15)
- [V] Bhagavatula et al. (2020) ART. https://arxiv.org/abs/1908.05739 (a16)
- [V] Dalal et al. (2024/2025) IBE-Eval. https://arxiv.org/abs/2402.10767 (a17, a18, b13, b14, d19)
- [V] Salimi et al. (2026) AbductionBench. https://arxiv.org/abs/2611.10705 (a19-a22, a29, b15-b18, d07-d10)
- [V] He et al. (2025) GEAR. https://arxiv.org/abs/2509.24096 (a23, a24, b19, b20, d20)
- [V] Salimi et al. (2026) Wiring the Why (survey). https://arxiv.org/abs/2604.08016 (a25, b22)
- [V] Salimi et al. (2026) CEDAR-GRPO. https://arxiv.org/abs/2608.14791 (a26, a27)
- [V] Floridi et al. (2025) What kind of reasoning (if any) is an LLM doing. https://arxiv.org/abs/2512.10080 (a28, b26)
- [V] Jhaveri et al. (2026) Failing to Falsify. https://arxiv.org/abs/2604.02485 (b01-b07, d01-d05)
- [V] Lapidow and Walker (2019) The Search for Invariance. https://static1.squarespace.com/static/5615df0fe4b04be83771e91d/t/5d49fb55be2ba400016257eb/1565129558580/Lapidow%26Walker_Chapter_2019.pdf (b08, b09)
- [V] Common factor in confirmation bias, Sci Rep 2024 (authors not read). https://www.nature.com/articles/s41598-024-78053-7 (b10)
- [M] Gale and Ball (2003) 2-4-6 task. https://escholarship.org/content/qt3p92t94t/qt3p92t94t_noSplash_650bc264fc83ca64e2fe7bcf6e76e0db.pdf (b11)
- [M] Tweney et al. (1980), as cited by Jhaveri (b12)
- [M] Wason (1960), as restated in Jhaveri et al. (d05)
- [V] Gale and Ball (2006), abstract via Crossref. https://doi.org/10.1080/02724980543000051 (d06)
- [V] Abe et al. (2026) Abductive reasoning with syllogistic forms. https://arxiv.org/abs/2603.06428 (b21)
- [V] Gilda and Gilda (2026) Structured abductive-deductive-inductive reasoning. https://arxiv.org/abs/2604.15727 (b23)
- [V] Zahavy (2026) LLMs Can't Jump. https://www.tomzahavy.com/files/llms-cant-jump.pdf (b24)
- [V] Balani and Panda (2026) LLMs Don't Pay for the Jump. https://arxiv.org/abs/2608.14397 (b25)
- [V] Malberg et al. (2025) Cognitive biases in LLMs. https://arxiv.org/abs/2410.15413 (b27)
- [V] Jin et al. (2024) Corr2Cause. https://arxiv.org/abs/2306.05836 (c01, c02, c24)
- [V] Jin et al. (2024) CLadder. https://arxiv.org/abs/2312.04350 (c03, c04, c25, d15)
- [V] Kiciman et al. (2023) Causal reasoning and LLMs. https://arxiv.org/abs/2305.00050 (c05, d14)
- [V] Zecevic et al. (2023) Causal Parrots. https://arxiv.org/abs/2308.13067 (c06)
- [V] Gao et al. (2023) Is ChatGPT a good causal reasoner? https://arxiv.org/abs/2305.07375 (c07, c08)
- [V] Zhou et al. (2024) HypoGeniC. https://arxiv.org/abs/2404.04326 (c09)
- [V] Liu et al. (2025) Literature Meets Data. https://arxiv.org/abs/2410.17309 (c10)
- [V] Wang et al. (2024) Hypothesis Search. https://arxiv.org/abs/2309.05660 (c11, c21)
- [V] Yang et al. (2024) DEER. https://arxiv.org/abs/2212.10923 (c12)
- [V] Yang et al. (2024) MOOSE. https://arxiv.org/abs/2309.02726 (c13)
- [V] Qi et al. (2023) Zero shot hypothesis proposers. https://arxiv.org/abs/2311.05965 (c14)
- [V] Huang et al. (2025) POPPER. https://arxiv.org/abs/2502.09858 (c15, c22, c23)
- [V] Kazemi et al. (2023) LAMBADA. https://arxiv.org/abs/2212.13894 (c16, c26)
- [V] Wang et al. (2024) RCAgent. https://arxiv.org/abs/2310.16340 (c17)
- [V] Roy et al. (2024) LLM agents for root cause analysis. https://arxiv.org/abs/2403.04123 (c18)
- [M] Our own cross-study mapping (c19); prior series folder `01_abduction_and_ibe` (c20, file list only)
- [V] Ke et al. (2024) Multi-agent diagnosis. https://arxiv.org/abs/2401.14589 (d11)
- [V] Huang et al. (2024) LLMs cannot self-correct reasoning yet. https://arxiv.org/abs/2310.01798 (d12)
- [V] Zhang (2026) When should LLMs trust their own revisions? https://arxiv.org/abs/2609.35832 (d13)
- [V] Roy and Parbhoo (2026) Why LLMs fail at causal discovery. https://arxiv.org/abs/2605.27567 (d16)
- [V] Sun et al. (2026) Externalized CPDAG summaries. https://arxiv.org/abs/2609.31071 (d17)
- [V] Feng et al. (2025) Reliability of LLMs for causal discovery. https://arxiv.org/abs/2407.19638 (d18)
- [V] Kong et al. (2026) Consilience for verifier-free test-time scaling. https://arxiv.org/abs/2608.09898 (d21)
- [M] Negative arXiv listing searches for Dewey, Whewell, reflective thinking, multiple working hypotheses (d22)

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 8 established claims: 3 confirmed as written, 5 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **D01.10-K01** (reworded: the sources support less). Newton explicitly says hypotheses are not to be regarded in experimental philosophy and attacks feigned hypotheses; his Query 31 does not demand testing hypotheses on new consequences (synthesis explains phenomena from established causes), so lumping him with Whewell and Dewey on a test-on-new-consequences demand is too wide. Corrected claim: Newton (analysis from effects to causes, then synthesis explaining phenomena from the discovered causes, while rejecting feigned hypotheses), Whewell (hypotheses must predict unobserved phenomena and show consilience) and Dewey (suggested idea, then deduce its consequences and test them by new observation) all put explanation after observed effects; Whewell and Dewey explicitly demand a test on new consequences.
- **D01.10-K02** (reworded: the sources support less). The cited SEP Whewell entry argues the opposite of a non-rational leap: Whewell's guesses meant unverified or educated conclusions, and selecting the conception is not conjectural; the leap/suspend reading fits Dewey (who says thinking involves a leap and judgment must be suspended) but not Whewell. Corrected claim: Dewey's 'suggestion' comes from past experience, not the data alone, involves a leap, and must be held in suspended judgment and tested; Whewell held that the mind superinduces a conception on the facts, preluded by guesses (conjectures meaning unverified conclusions, not non-rational leaps), which must then be tested by prediction, consilience and coherence.
- **D01.10-K06** (now single-source: the sources are not independent). All LLM-specific content (11 LLMs, 6-78% success, I:C-success link) comes from one paper (Jhaveri et al., arXiv 2604.02485) listed under several ids; the other sources are a human study and a general bias benchmark that does not test 2-4-6 search. Numbers themselves check out in the paper.
- **D01.10-K07** (reworded: the sources support less). Paper reports gains significant only for thinking models; for non-thinking models results are mixed with a small drop in accuracy for Dual-Goal, and LLM evidence is a single paper; Gale and Ball confirm the human dual-goal effect (about 20% to over 60%). Corrected claim: Human-derived prompts (Think-in-Opposites in all 11 model settings, Dual-Goal in 8 of 11) raised mean rule-discovery success from 42% to 56% across 11 LLMs in one study (Jhaveri et al.), significant for thinking models and mixed for non-thinking ones, echoing the dual-goal facilitation seen in people (about 20% to over 60%, Gale and Ball 2006).
- **D01.10-K16** (reworded: the sources support less). Numbers check out, but CLadder's own commonsense/nonsense/anti-commonsense test shows vanilla GPT-4 nearly unchanged (62.27/63.09/60.47), so 'depends on recited text, not inference' is not shown; recitation is only the Causal Parrots hypothesis (authors call the evidence weak). Corrected claim: On CLadder vanilla GPT-4 scores 62.03% (random 49.27%) and CausalCoT 70.40%; GPT-4 changes little across commonsensical (62.27), nonsensical (63.09) and anti-commonsensical (60.47, 1.8 lower) variants, so recitation alone does not clearly explain it, although Causal Parrots hypothesises recited causal facts (weak evidence); ChatGPT is a good causal explainer but poor reasoner (close-ended event causality F1 41.0).
- **D01.10-K24** (now single-source: only one opened source, code check).
