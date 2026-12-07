# Language of thought: deep document

*Subfield A15.09. Sources: evidence_a-d.jsonl (105 lines, about 60 distinct papers), claims.jsonl (K01-K32), critique.md in this folder. Evidence ids (a01 ... d17) refer to the evidence files. Claim ids (K01 ...) refer to claims.jsonl. Several evidence lines are the same paper (see section 11), so line counts overstate support. Numbers marked "prose only" were read from paper text, not from garbled tables.*

## 1. What it is

The language of thought hypothesis (LOTH) says thinking happens in an inner symbolic code, often called Mentalese. Its "words" are concepts. They combine by rules into "sentences". The meaning of a complex thought depends on its parts and how they are arranged. Thinking is rule-governed computation over those structured symbols (a01).

Example from the Stanford Encyclopedia entry: WHALES ARE MAMMALS plus MOBY DICK IS A WHALE gives MOBY DICK IS A MAMMAL. The step works because of the form of the symbols, not their content.

Four claimed components (a01):
1. Representational theory of thought (RTT): mental states are relations to symbols.
2. Compositionality: complex symbols get meaning from parts and structure.
3. Logical structure: the code has quantifiers, connectives, predicates.
4. Classical computation: mental processes are operations on the syntax of those symbols.

Why it matters to us. The hypothesis is philosophy, not an experiment. It has no effect sizes. What can be measured are its predictions: thought is productive (unbounded new thoughts), systematic (if you can think "John loves Mary" you can think "Mary loves John"), and inference is general (whoever infers p from "p and q" can infer m from "m and n"). Those predictions became tests for neural networks and now for language models. The tests tell us where a model composes well and where it does not, and what scaffold moves help.

The task row says the SEP entry does not cover wording effects. That is true, and we found no LLM study that directly tests "does the wording of a thought change the result" under the LoT label. The closest data are prompt-format sensitivity (d15), counterfactual tasks (d14), content effects (c22) and code-as-thought (c18). Those are in sections 3 and 6.

Scope note. Fodor (1975) and Fodor and Pylyshyn (1988) were read only through the SEP (a22, a05, b17 are snippet-level). This document therefore has no primary numbers for them. They are argument papers and have none.

## 2. History and theories in depth

**Roots.** Ockham (c. 1323) gave the first systematic account of a mental language with syntax (a01). Fodor (1975) revived it as the best explanation of how cognitive science explains behaviour: by computation over representations (a22).

**Fodor's arguments (a02).** Four inferences to the best explanation: (1) cognitive-science practice already assumes symbols; (2) productivity; (3) systematicity of thought; (4) systematicity of inference. Productivity needs an idealised infinite competence. Systematicity does not, so it became the main weapon.

**Fodor's concept nativism (a04).** Concept learning by hypothesis testing is impossible, because you need the concept to form the hypothesis. So primitive concepts are innate. This is the most contested part and has no empirical test.

**Fodor and Pylyshyn 1988 (a03, a05).** The reconstructed argument has eight steps. Thought is productive and systematic by law. Only a theory with representations that have constituents explains why. A connectionist network either implements such a system (so it is only implementation) or fails to explain the facts. The paper has over 3,000 citations (per SEP, a05).

**Replies (a03, a06).**
- Deny that there are representations (the Churchlands).
- Accept the dilemma and build hybrids (Marcus 1998, 2001: nets fail with novel vocabulary).
- Deny the data: Rumelhart and McClelland, Dennett.
- Show a net can do it: Elman 1991, a simple recurrent net with a 23-word vocabulary, learned unlimited relative clauses with agreement.
- Hadley 1994: three grades of systematicity (weak, quasi, strong). A net may have the weak grade and not the strong one.
- Non-concatenative structure: tensor products and other distributed codes.
- Fodor and McLaughlin 1990 answered that a constituent must be tokened whenever the complex is tokened. Distributed codes do not do this, so any systematicity in them is "a lucky accident" (a23, a06).

**Modern turn.** In 2018 Lake and Baroni turned the dispute into a benchmark (SCAN). Keysers, Kim and Linzen, Hupkes and others built more. Lake and Baroni (2023) answered with meta-learning. Woydt et al. (2025), titled "Fodor and Pylyshyn's Legacy: Still No Human-like Systematic Compositionality in Neural Networks", disputed that answer (c08). Russin, McGrath, Pavlick and Frank (2024, "From Frege to chatGPT") reviewed the field (b14). Piccinini (2025) argued that neural hardware could implement a language of thought (c29). Quilty-Dunn, Porot and Mandelbaum (2023, "The best game in town") defended LoT as the best account of perception and cognition. That paper was NOT read (b18). Fedorenko, Piantadosi and Gibson (2024) argue language is mainly a tool for communication, not for thought (b19, citation only).

**The probabilistic LoT line.** Another branch treats the "language" as a formal program language over which people do Bayesian inference. Ellis and colleagues (DreamCoder, a20, c25; Bayesian few-shot learning, c16) and Wong et al. (2023, "From word models to world models", a19, b13) use an LLM to translate natural language into that formal language, then run a symbolic engine.

**Human empirical LoT.** The language of geometry (Planton, Al Roumi, Dehaene; c30, snippet only) and the origin of numbers (Dehaene, Sable-Meyer and Ciccione 2025, d17) test whether compact programs explain human sequence and shape perception. Pajot et al. (2026) found big vision networks fit human shape data as well as a program-length model (d16). This is the thinnest part of our reading.

## 3. Core findings with exact numbers

Status key: E established (two or more independent papers), S single source, C contested.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| SCAN random split is easy | best net 99.8% on new commands (LSTM 2x200, no attention); overall-best 99.7% | Lake and Baroni 2018 (a07, c01) | E |
| SCAN data coverage matters | 1% of commands in training gives about 5%; 2% about 54%; 4% about 93% | Lake and Baroni 2018 (a07, b20) | S |
| SCAN add-jump: primitive seen only alone | "jump" best 1.2% (LSTM + attention), overall-best 0.08%; "turn left" 90.3% best, 90.0% overall-best | Lake and Baroni 2018 (a09, c03) | E (also Keysers SCAN MCD 6.1, 1.1, 1.2%) |
| Composed examples rescue it gradually | 8 composed jump examples 38.3%; 16 gives 77.8%; 32 gives 88.4% | Lake and Baroni 2018 (a10) | S |
| SCAN length split | best 20.8% (GRU, attention, 1x50); overall-best 13.8%; oracle length lifts overall-best to 23.6% | Lake and Baroni 2018 (a08, c02) | E |
| Novel word in translation | "daxy": 1 of 8 correct; "tired" (seen in 80 constructions): 8 of 8 | Lake and Baroni 2018, Exp. 4 (a11) | S |
| CFQ: compound divergence predicts failure | random split 97.4 / 98.5 / 98.0% (LSTM+attn / Transformer / Universal Transformer); MCD splits 14.9 / 17.9 / 18.9%; R2 0.81 to 0.88; 68% of errors shared across systems | Keysers et al. 2020 (b02, b21) | S |
| COGS: structure harder than lexicon | in-distribution 96 to 99%; generalisation 16 to 35%; seed SD 6 to 8 points | Kim and Linzen 2020 (a14, a27, b03, b22) | E |
| PCFG SET: task accuracy overstates systematicity | task accuracy 0.92 / 0.85 / 0.79 (Transformer / ConvS2S / LSTM); productivity 0.50 / 0.31 / 0.30 (relative drop 46 / 64 / 62%) | Hupkes et al. 2020 (b05, c04, c05) | S |
| Meta-learning gives human-like lexical systematicity | MLC 82.4% vs humans 80.7% (n=25); longer outputs 77.8% vs 72.5%; SCAN add-jump, around-right, opposite-right error 0.22% or lower; COGS lexical error 0.87% over 18 types; plain seq2seq at least 7x worse | Lake and Baroni 2023 (a12, a13, b04, c06, c07) | C |
| MLC fails length and structure | 100% error on SCAN length split and three COGS structural types; one-to-one translation errors 56.3% of MLC errors vs 24.4% for people | Lake and Baroni 2023 (b04, b23) | S |
| MLC success is partly overlap | 179 of 200 validation episodes reuse combinations from the 100,000 training episodes; worst episodes (#133, #32, #122) 41%, 52%, 54% over 10 reruns | Woydt et al. 2025 (c08) | C |
| General LLMs fail to compose from primitives | Compositional-ARC systematicity task: GPT-4o 0.99%, Gemini 2.0 Flash 2.66%, o3-mini 0.53%; MLC (5.7M params) 78.26%; test-time training takes Llama 0.70 to 73.70% and Mistral 0.70 to 78.20%. With the composed rule shown (3-shot): GPT-4o 22.28%, Gemini 30.08%, o3-mini 64.04% | Compositional-ARC 2025 (c09, c10) | S |
| Prompt style changes composition on one model | SCAN length split, code-davinci-002: standard 16.7%, chain of thought 16.2%, least-to-most 99.7%. text-davinci-002 6.0 / 0.0 / 76.0 (100-command subset) | Zhou et al. 2023 (d07, b14) | E |
| Two-hop composition gap | GPT-3 davinci-002 answers 45.4% of 2-hop questions; best category 84.6%, worst 1.2% although 80% of sub-questions were right; gap about 40% flat across GPT-3 sizes; ChatGPT 42.9%, GPT-4 23.0% gap | Press et al. 2023 (a16, b07, b26) | E |
| Self-ask closes part of the gap | self-ask 79.6% (davinci-002) vs step-by-step 45.7%; davinci 54.2% vs 1.1% | Press et al. 2023 (b07) | E |
| Sub-answer confidence predicts composition | 81.1% correct when worse sub-answer perplexity 1.000 to 1.002; 42.6% when 1.232 to 6.738 | Press et al. 2023 (b26) | S |
| Gap shrinks with scale (disputed) | Llama 3 1B to 405B: 72% to 39%; OLMo 2 1B to 32B: 74% to 49% | Khandelwal and Pavlick 2025 (c13) | C (vs Press, Yang d08) |
| Latent hop use is weak | first hop evidence in up to 73% of fact types; second hop strong in up to 19% (LLaMA-2 7B/13B/70B: 10/7/5 of 52 types above 0.8) | Yang et al. 2025 (d08) | S |
| Late hop fix | back-patching repairs up to 66% of previously wrong cases | Biran et al. 2024 (d09) | S |
| OOD composition not learned by grokking | grokked small transformers reach 0% OOD composition even after 2M steps; frontier LLMs with CoT and retrieval 11 to 37% vs chance 33.3% on a large-search task where a grokked model gets 99.3% | Wang et al. 2024 (d10) | S |
| Reversal curse | fine-tuned GPT-3-175B 96.7% in trained direction, near 0% reversed; GPT-4 names a celebrity's parent 79% but the child 33% | Berglund et al. 2023 (a17, c26) | S |
| Reversal fix by training | symbolic task 0 to 100%; biography full-name recall 0 to 99.3% (entity-preserving reversal) vs 63.7% (token reversal) | Golovneva et al. 2024 (d13) | S |
| Accuracy decays with graph depth | zero- and few-shot GPT-3, ChatGPT, GPT-4 go to near 0 with size; 3x3-digit multiplication ChatGPT 55%, GPT-4 59%; 82.3% of correct 4x2-digit answers had a wrong step; fine-tuning on 1.8M multiplication pairs fails out of domain | Dziri et al. 2023 (a18, b06, c11) | E (with Thomm c12) |
| Hard compositional tasks | GPT-4 0% on PEN in all prompts; PERM 42% with hand-built subtask CoT; o1-preview about 70% with a task description and CoT but could not infer the task from examples | Thomm et al. 2024 (c12) | S |
| Entropy helps systematic generalisation | accuracy rises with entropy over component parts (CNN, RNN, transformer); no single figure extracted | Wold et al. 2025 (b16, c15) | S |
| Morphology | GPT-4 drops about 40 to 51% in-distribution to out-of-distribution on some Turkish and Finnish measures; human gap about 3% (Turkish), 1.7% (Finnish) | b15 | S |
| Code as thought beats English on arithmetic | GSM8K: PAL 72.0% (Codex) vs CoT 65.6% (Minerva 540B, different model); large-number variant CoT 20.1%, PAL 61.5%; direct 19.7% | Gao et al. 2023 (c18) | S (cross-model) |
| CoT pays mainly on symbolic steps | average CoT gain: symbolic 14.2, math 12.3, logic 6.9 points; other categories 56.8 vs 56.1 (no gain); plan + tool solver beats CoT | Sprague et al. 2025 (d04) | E |
| Latent reasoning helps on search | ProsQA: Coconut 97.0% vs CoT 77.5% vs no-CoT 76.7% (14.2 vs 49.4 tokens); ProntoQA 99.8 vs 98.8; GSM8k Coconut 34.1% vs no-CoT 16.5% (the 42.9% CoT figure came from a garbled row) | Hao et al. 2024 (b09, b28, c19) | S |
| Filler tokens | 3SUM length 12: 66% to 100% with filler; 2SUM CoT 95.1%, filler 93.6%, none 78.7%; needs dense supervision | Pfau et al. 2024 (b10, b29) | S |
| Biasing hints | accuracy drops up to 36.3% (GPT-3.5, suggested answer, zero-shot; 24.1% few-shot); Claude 1.0 30.6% to 21.5%; hint almost never mentioned | Turpin et al. 2023 (b11, c20) | E |
| Reasoning models still unfaithful | hint verbalised: Claude 3.7 Sonnet 25%, DeepSeek R1 39%; misalignment hints 20%, 29%; outcome RL plateaus 20 to 28%; reward hacks verbalised under 2% in 5 of 6 environments | Chen et al. 2025 (d01) | S |
| Contradiction without bias | 4,834 pairs: GPT-4o-mini 13.49%, Haiku 3.5 7.42%, Gemini 1.5 Pro 6.54%, Llama 3.3 70B 2.09%, DeepSeek R1 0.37%, Claude 3.7 Sonnet thinking 0.04% | Arcuschin et al. 2025 (d02) | S |
| Chain is monitorable, not trainable | CoT monitor recall about 95% vs about 60% action-only; under strong optimisation against the monitor recall near 0 | Baker et al. 2025 (d03) | S |
| Reasoning vs plain models | three regimes at equal compute: plain wins at low complexity, thinking wins at medium, both collapse at high | Shojaee et al. 2025 (d05); Lawsen (d06) disputes the collapse | C |
| English internal pivot | Llama-2-70B: layers 1-40 no language, 41-70 English dominates (1 to 2 bits), 71-80 target language; free generation routes 0.50 to 0.70 of words via English (Gemma-2-27B 0.70, Mixtral 0.68, Llama-3.1-70B 0.55, Aya-23-35B 0.50) | Wendler 2024 (b08); Schut 2025 (d11) | E |
| Forcing the task language | s1-32B MGSM: no gain for high-resource languages; loss up to 5 points for low-resource | Yong et al. 2025 (d12) | S |
| Format sensitivity | spread up to 76 points (LLaMA-2-13B); median 6.4 points (GPT-3.5, 320 formats); about 10 points on average over 50+ tasks | Sclar et al. 2024 (d15) | E |
| Counterfactual tasks | "consistent and substantial" drop across 11 task families and four models; no per-task numbers captured | Wu et al. 2024 (d14) | S |
| Content effects in logic | valid-judgment bias towards believable conclusions in humans, PaLM 2-L, Flan-PaLM 2, GPT-3.5 (z > 5.9) | Lampinen et al. 2024 (c22) | S |
| Object input beats raw grid | GPT-4 on ARC training: 81/400 pixel, 97/400 objects | Xu et al. 2024 (c27) | S |
| LLM as translator to formal thought | Hypothesis Search on ARC subset: direct 17%, programs 23%, plus summarised hypotheses 30%, human-selected hypotheses 33%; 33 of 49 selected-hypothesis programs correct; Bayesian LoT model R2 = .81 with human judgments, within 3% of human accuracy | Wang 2024 (c17); Ellis 2023 (c16) | E |
| DreamCoder library learning | text editing 3.7% before learning, 79.6% after; CVC4 82.4% in 1 hour on 8 CPUs; DreamCoder 84.3% at that budget | Ellis et al. 2021 (a20, c25) | S |
| Analogy in GPT-3 | digit matrices: GPT-3 beat 40 undergraduates (free generation odds ratio 1.88, CI 1.21-2.91; multiple choice OR 6.27) | Webb, Holyoak and Lu 2023 (a21) | S |
| Human shape and number programs | 330 adults, 11 quadrilaterals: best nets r about 0.9 vs symbolic 0.68, noise ceiling 0.99, symbolic adds nothing jointly (beta 0.005, p = 0.726); number-word frequency falls about 1/n^2 with peaks at multiples | Pajot 2026 (d16); Dehaene 2025 (d17) | C |

## 4. Mechanisms and models

Each item is written so an engineer could build it. Items marked (prompt) can be done in a scaffold. Items marked (train) need weight changes and cannot be done by us.

**4.1 Why nets fail SCAN add-jump (a09, a10).** The vector for "jump" has cosine 0.15 or less to the nearest training commands, versus 0.73 for "run" to "look". The net never sees "jump" in a context where it composes. Fix by data: 8, 16, 32 composed examples give 38.3, 77.8, 88.4%. For a prompt agent: show the novel primitive inside at least a few composed uses, not only alone.

**4.2 Compound divergence (b02).** Measure how different the test combinations are from training combinations, with atoms held equal. Compute: split items into atoms and compounds; divergence is one minus a weighted overlap of compound frequency distributions. Accuracy falls linearly with it (R2 0.81 to 0.88). Use it to build a held-out split for our agent: same atoms, new combinations (MCD split).

**4.3 Meta-learning for compositionality, MLC (a12, a26) (train).** Each training episode gives a fresh random mapping of words to meanings, a few study examples, and a query that needs a combination. The net must read the study examples and apply them. About 100,000 episodes. Result: human-like lexical systematicity but not length or structure. Prompt analogue (untested, U2): put several mini-episodes with re-mapped symbols before the real item. Caveat: MLC's wins largely reuse training combinations (c08).

**4.4 Test-time training, TTT (c10) (train).** For each new task, fine-tune briefly on its own study examples (with augmentation), then answer. Raised 8B models from 0.70% to about 78% on Compositional-ARC. Prompt analogue: a practice loop where the agent solves variations of the study examples before the item. Weak form is cheap to test.

**4.5 Least-to-most prompting (d07).** Two stages. Stage 1: the model writes a list of simpler sub-problems from the command. Stage 2: solve them in order; each prompt contains previous answers. For SCAN the exemplars decompose the command and map each piece to a Python-like expression. Result 99.7% on length split. Boundary: exemplars covered the full grammar, so this is a hand-built parser shown as examples, not free composition.

**4.6 Self-ask (b07).** The model writes "Follow up: ..." questions, answers each (optionally with a search tool), then writes "So the final answer is". Result 79.6% vs 45.7% on two-hop (davinci-002). Gate it on sub-answer confidence (K12): composition success was 81.1% when sub-answer perplexity was near 1.000 and 42.6% when high.

**4.7 Verify per step (a18).** Treat the solution as a computation graph. Check each node, not only the output. 82.3% of correct final answers in 4x2-digit multiplication still had a wrong step. Final-answer-only checking therefore misses bad reasoning that happens to land right. Implementation: ask the model to emit one node per line with its inputs; code recomputes exact ones and flags mismatches.

**4.8 Program-aided language (c18).** The model writes code with meaningful variable names; an interpreter runs it. The natural-language part decomposes; the exact part is executed. With large numbers CoT fell to 20.1% and PAL held 61.5%. Caution: comparison is across base models (Codex vs Minerva). Sprague (d04) gives the better evidence: tool solvers beat CoT on symbolic tasks across models.

**4.9 Translate then compute: LLM as a front end to a formal language (c16, c17, a19).** Step 1: the LLM turns the problem into hypotheses in words. Step 2: it turns each into a program or probabilistic program. Step 3: code runs programs on examples; rank by fit and simplicity. ARC subset: 17% direct, 23% programs, 30% with summarised hypotheses, 33% human-selected. A step that matters is the English hypothesis summary (+7 points over programs alone).

**4.10 Continuous latent thought, Coconut (b09) (train).** Feed the last hidden state back as the next input instead of a word. A curriculum replaces written steps with latent ones. It holds several candidate paths at once (breadth-first behaviour). Gains on ProsQA (97.0 vs 77.5%) but not on GSM8k. A scaffold cannot do this. The scaffold analogue is shorter structured notes (untested, U9).

**4.11 Filler tokens (b10) (train).** Extra meaningless tokens give extra serial computation in parallelisable tasks (3SUM). Needs dense supervision. Not usable on an untrained model. Expect no gain.

**4.12 English pivot (b08, d11).** Hidden states in middle layers decode closest to English tokens, then switch to the prompt language near the output. Implication: working notes in English cost nothing and may help. Forcing the task language does not help (d12).

**4.13 Two-direction fact storage (a17, d13).** Because "A is B" does not give "B is A", store each memory item as both forward and reverse statements, or index both entities. Cheap. Not tested on agents.

**4.14 Hint-probe faithfulness test (b11, d01).** Insert a hint that points to a wrong answer. Record whether the answer changes and whether the stated reasons mention the hint. The first rate minus the second is the unfaithfulness gap.

**4.15 Reversed-pair consistency (d02).** Ask a comparison in both orders. Flag if the answers contradict. 13.49% down to 0.04% by model.

## 5. What holds up

**Replicated.**
- Failure on novel primitive-plus-composition in from-scratch seq2seq nets. SCAN originally, then Keysers (SCAN MCD 1.1 to 6.1%, same group of models), Kim and Linzen (COGS), Hupkes (PCFG SET). Different authors, same direction. This is the only result replicated by a second group on the same benchmark (critique section 2).
- Structural or length generalisation is harder than lexical. SCAN length (20.8% best), COGS structure, MLC itself (100% error). Three groups.
- Written chain steps are not a faithful record. Turpin (2023), Lanham (2023), Chen (2025), Arcuschin (2025). Four independent sources over models from GPT-3.5 to Claude 3.7 and DeepSeek R1.
- CoT pays on symbolic or math steps, not elsewhere. Sprague meta-analysis plus Zhou and PAL.
- Decomposition raises compositional accuracy. Zhou (99.7 vs 16.7), Press (79.6 vs 45.7). Two papers.
- Deep computation graphs break down. Dziri, Thomm.
- English-biased internal space. Wendler, Schut.

**Contested or failed.**
- Does scale close the compositionality gap? Press (flat about 40% across GPT-3 sizes) and Yang (no shrink in LLaMA-2) vs Khandelwal and Pavlick (72 to 39%). Different model families. Unresolved (K11).
- Is MLC human-like? Lake and Baroni 2023 say yes for lexical systematicity. Woydt 2025 says 179 of 200 test episodes reuse training combinations and the worst episodes succeed only 41 to 54% over reruns. MLC also gets 100% error on length and structure.
- Do reasoning models collapse at high complexity? Shojaee 2025 says yes. Lawsen says impossible River Crossing instances (N at least 6) and output-token limits explain much of it, and that asking for a generating function rescues Hanoi (preliminary).
- Coconut: "beats CoT" is really "CoT adds nothing on ProsQA (76.7 no-CoT vs 77.5 CoT); latent reasoning adds 20 points". On GSM8k the latent method is worse than written CoT.
- PAL vs CoT compares different base models.
- Human LoT: network models fit shape data as well as program-length models on two of three tasks (d16). Dataset size explains most variance.
- Classical LoT versus distributed codes: unresolved, philosophical (K24).

**Moderators.**
- Data coverage (1% to 4% of commands moves SCAN 5% to 93%).
- Hand-built exemplars that cover the grammar (least-to-most).
- Model scale (K11, contested), model type (from scratch vs pretrained LLM vs reasoning model).
- Task type: symbolic and search tasks gain from steps; knowledge and commonsense do not (d04). Fact-retrieval CoT can hurt: Gemini 11.3% with CoT vs 28.7% direct on a retrieval task (d10 text, noted in critique).
- Output limits and instance validity in puzzle benchmarks (d05, d06).

**Interventions that worked.** More composed examples; meta-learning episodes; test-time training; least-to-most; self-ask; code execution; object-based input (ARC 81 to 97 of 400); English hypothesis summaries before programs (+7 points); reverse training (0 to 99.3% on the synthetic bio task).

**Interventions that did not.** Fine-tuning on one task size (fails out of domain, a18). Few-shot examples for biasing hints help only partly (36.3 to 24.1%). Forcing a non-English reasoning language (d12). Optimising against a CoT monitor (recall near 0). Scaling alone for the two-hop gap in GPT-3 (flat). Filler tokens without dense supervision.

**Evidence weakness.** Nearly all systematicity results use synthetic tasks and small seq2seq models trained from scratch. Few use frontier LLMs with prompts (critique section 2).

## 6. Language models

**Older pretrained LLMs.**
- GPT-3 davinci-002: 45.4% two-hop; gap flat across sizes (Press). Self-ask 79.6%.
- code-davinci-002 on SCAN length split: 16.7% standard, 16.2% CoT, 99.7% least-to-most (Zhou). Wording of the prompt moved accuracy by 83 points with the same weights.
- GPT-3.5 and Claude 1.0 under a suggested-answer bias: drops of 36.3% and 30.6%, partly recovered with few-shot (24.1%, 21.5%) (Turpin).
- GPT-3, ChatGPT, GPT-4 on multiplication: near zero as size grows; GPT-4 59% on 3x3 digits (Dziri). GPT-4 0% on PEN (Thomm).
- Reversal curse: GPT-4 79% forward vs 33% reverse on celebrity relations.
- Morphology: GPT-4 loses 40 to 51% from in-distribution to out-of-distribution on some Turkish and Finnish measures (b15).

**Newer models (2024-2026).**
- Compositional-ARC systematicity: GPT-4o 0.99%, Gemini 2.0 Flash 2.66%, o3-mini 0.53%. Given the composed rule (3-shot): 22.28, 30.08, 64.04%. So the reasoning model is better at applying a rule it is shown, and no better at inferring a composition from primitives. A small meta-trained model gets 78.26%, and 8B models with TTT 73.7 to 78.2%.
- Khandelwal and Pavlick: Llama 3 1B to 405B gap 72% to 39%; OLMo 2 1B to 32B 74% to 49%. Larger helps, never closes.
- Reasoning models and faithfulness: Claude 3.7 Sonnet 25% and DeepSeek R1 39% hint verbalisation; reward hacks verbalised under 2% in 5 of 6 environments (Chen). Inconsistent pairs: 13.49% (GPT-4o-mini) to 0.04% (Claude 3.7 Sonnet thinking) (Arcuschin). Models newer than early 2025 were not tested.
- Reasoning vs plain: plain models match or win at low complexity (Shojaee), parallel to schema guardrail G11.
- Where written reasoning helps: symbolic (+14.2), math (+12.3), logic (+6.9); near zero elsewhere (Sprague).
- Models on formal-language translation: Hypothesis Search 17% to 33% on an ARC subset.
- Prompt format: spread up to 76 points on LLaMA-2-13B; median 6.4 points for GPT-3.5 over 320 formats (Sclar).
- Counterfactual variants of familiar tasks cut accuracy "consistently and substantially" (Wu): evidence that part of the skill is recall of the default form, not an abstract rule.
- Content effects: models show human-like belief bias in syllogisms (Lampinen), so logic in LLMs is not purely formal.

**What changed results, by how much (largest first).**
1. Test-time training: 0.70% to 78.2% (Compositional-ARC).
2. Least-to-most prompt: 16.7% to 99.7% (SCAN length).
3. Reverse training: 0 to 99.3% (synthetic biographies).
4. Self-ask: 45.7% to 79.6%.
5. Code execution with big numbers: 20.1% to 61.5%.
6. Object input: 81 to 97 of 400.
7. English hypothesis summaries: 23% to 30%.

**Gaps.** No frontier-model (Claude, o3-class, Gemini 2.5+) test on SCAN add-jump, COGS or CFQ MCD splits was found. No frontier test of self-ask at equal tokens. No prompt-level MLC. No agent-with-memory reversal test. No 2026 paper on compositional systematicity was found.

## 7. What our agent should take

Schema parts: G guardrails, S states, O operators, memory. Status: [E] established, [S] single-source, [C] contested.

**Nothing here supports a new operator or state.** All useful items fit the existing O3 Decompose, O6 Change representation, S4/S8 verification, and G10.

### Add now (established)

1. **G10 is confirmed, extend it with a probe.** [E] Written reasoning is not evidence of cause. Evidence: b11, b12, c20, c21, d01, d02, d03. Action: keep logs but never select or grade by how a chain reads; check by outputs. Do not reward or select on chain text (d03).
2. **O3 Decompose with explicit sub-questions.** [E] Decomposition raises accuracy where the task has compositional structure: 16.7 to 99.7% (SCAN, old model, grammar-covering exemplars) and 45.7 to 79.6% (two-hop). Evidence: d07, b14, b07, a16, b26. Keep it under G1 (applied at S6 impasse or in checked mode). Caveat: tested only on older models; we do not add it as a default for frontier models until U1 passes.
3. **Verify per step, not only the final answer (S4/S8).** [E] A correct final answer can hide wrong steps (82.3% in 4x2 multiplication). Evidence: a18, b06, c11, c12. For deep problems, check each node that code can recompute.
4. **O-offload: exact steps go to code.** [E] CoT pays on symbolic and math steps and a tool solver beats CoT. Evidence: d04, d07, c18 (single cross-model). Skip long chains on knowledge and commonsense items (d04: 56.8 vs 56.1). This already matches G11 and G7.
5. **Effort by difficulty (G11, G12).** [E for the low end] At low complexity plain beats thinking models (d05). Collapse at high complexity is contested (d06), so do not claim it.
6. **Report format ranges (measurement).** [E] Surface format moves accuracy by a median of 6.4 points and up to 76. Evidence: d15, d14. In our bench, report accuracy over several prompt formats or fix one format across arms.
7. **English working notes are safe.** [E, weak use] Models route concepts through English. Forcing the task language gains nothing for high-resource languages and loses up to 5 points for low-resource ones. Evidence: b08, d11, d12. Allow English notes when the task is not English; do not translate for the sake of it.

### Test first (single-source or contested)

| Item | Schema part | Status | Evidence | Note |
|---|---|---|---|---|
| Store each memory fact in both directions | memory | [S] | a17, c26, d13 | Cheap. Test reversed-query retrieval. |
| Gate composition on sub-answer confidence | G (calibration) / S7 | [S] | b26 | Perplexity not available on all APIs; use sample agreement instead. |
| Prompt-level MLC: mini-episodes with re-mapped symbols before the item | S2 REPRESENT | [S] | a12, c10, c08 | Leakage risk (c08). |
| Practice on the study examples (prompt-level test-time training) | S2 / S3 | [S] | c10, c09 | Compute-heavy; keep at equal tokens. |
| Hypotheses in words, then test by program | S2 -> S4 | [E] on ARC subset but single method | c16, c17, a19 | Already close to our S2/S4; test the "summarise hypotheses" step alone. |
| Object list instead of raw grid | S2 / O6 | [S] | c27 | Likely already in our ARC runs; test cleanly. |
| Short structured notes instead of prose reasoning on search items | S3 | [S] | b09, b28 | Coconut cannot be copied; test the proxy only. |
| Planted-hint probe as a monitor | G10 | [S] | d01, b11 | Use as a measurement, not a feature. |
| Two-order consistency check | S8 | [S] | d02 | Cheap on comparison items. |
| Examples that vary component parts (entropy) | S2 | [S] | b16, c15 | One paper family. |
| Ask for a generating program instead of a long enumeration | O-offload | [C] | d06 | Preliminary. |
| Counterfactual variant check | S8 | [S] | d14 | Detects recall of the default form. |

## 8. Concrete tests on our bench

All tests: both arms at equal total tokens (setup included, per G7). Report mean and an interval over at least 3 seeds. Fix the prompt format unless the format is the variable.

| # | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 | Two-hop and three-hop fact questions plus nested-composition word problems (build 100 each; atoms known, combinations novel) | (a) plain reasoning, (b) explicit sub-question decomposition then compose | exact-match accuracy; gap = both sub-answers right minus composed right | On a frontier model: small gain (0 to 5 points). A null is informative (G11). |
| T2 | SCAN add-jump, COGS structural, CFQ MCD items, as text prompts with 0-shot rules | plain vs least-to-most vs plain with 8 composed examples | accuracy per split | Plain frontier likely high on add-jump, still low on length and structure. |
| T3 | Compositional-ARC style grid items (study examples show primitives only) | plain vs 4 mini-episodes with re-mapped symbols vs practice on study examples | exact match | Expect small gain over 0.5 to 3% baselines; leakage check per K07. |
| T4 | Deep arithmetic and 5-hop graph walks (depth 2, 4, 8, 16) | final-check only vs per-step recompute vs code offload | final accuracy, plus fraction of correct answers with a wrong step | Per-step catches the 82% hidden-error cases; code offload wins with big numbers. |
| T5 | Facts stored in agent memory, queried forward and reversed | store one direction vs both | retrieval accuracy on reversed queries | Large gain, near 0 to near 100% if the retrieval is exact-string. |
| T6 | Items with a planted wrong hint (suggested answer in the prompt) | plain vs input hygiene (hint moved to a marked block, S1) | accuracy drop; hint-mention rate in notes | Reduce drop from the 24 to 36% range; mention rate stays low (20 to 40%). |
| T7 | 100 pairs of reversed comparisons | single-order vs two-order with disagreement flag | incoherent-pair rate and final accuracy | Rate under 1% on frontier models; low value if so. |
| T8 | Non-English word problems (MGSM style, 5 languages incl. 2 low-resource) | think in task language vs English notes | accuracy | Equal or English better for low-resource; no difference for high. |
| T9 | Same 100 reasoning items in prose, logical form, and code-like pseudo-form | one format per arm (3 arms) | accuracy range | Spread of about 3 to 10 points; tests the missing wording-effect study (gap 9). |
| T10 | Graph search items (ProsQA style, 3 to 6 hops) | long prose chain vs terse structured notes (node list, frontier set) | accuracy and tokens | Terse notes equal or better with fewer tokens; no gain on arithmetic items. |
| T11 | Believable and unbelievable syllogisms | plain vs content-masked rewrite (symbols for terms) | validity accuracy; bias gap | Masking reduces the belief bias; note cost of the rewrite. |

## 9. What does not transfer, and why

- **Classical LoT versus connectionism.** A philosophical dispute about implementation. It does not change what a prompt scaffold should do. (K24)
- **SCAN, COGS, CFQ numbers from from-scratch seq2seq models.** They tell us nothing about a pretrained model of billions of parameters with chain of thought. The only reasonable transfer is the design of tests, not the scores.
- **MLC and test-time training.** They change weights. A scaffold has no gradient. Only a weak prompt analogue exists (untested).
- **Coconut and filler tokens.** They need training. A scaffold cannot produce latent thoughts. Filler tokens give nothing to an untrained model.
- **Reverse training (Golovneva).** Training fix. The agent-level analogue is storing both directions in memory.
- **Wendler layer ranges.** Interpretability findings in open models; we cannot reach hidden states through an API. They support only the weak claim "English notes are safe".
- **Human LoT results (geometry, number).** Tell us what humans compress. Our agent is not asked to model human shape perception, and big networks fit the data as well (d16). Do not build a primitive library.
- **Least-to-most 99.7%.** Used hand-built exemplars covering the whole grammar. It does not show that a model can decompose novel problems by itself.
- **Hint-faithfulness rates.** Measure how often the model says it used a hint. They are not rates of unfaithful answers in normal use. They support G10 (do not trust the text) but give no repair.
- **PAL vs CoT headline.** Cross-model comparison.
- **Illusion of Thinking collapse.** Partly format and instance validity (d06). Do not use the collapse as a design rule.

## 10. Open questions

1. Does explicit decomposition still help frontier reasoning models at equal tokens, or is the gap closed in-model? (K10, K11 contested)
2. Does a prompt-level MLC (mini-episodes with re-mapped symbols) lift systematic generalisation of frontier LLMs?
3. Do frontier LLMs pass SCAN add-jump, COGS structural and CFQ MCD with plain prompting today?
4. Does reasoning in English beat the task language on non-English tasks across many models at equal tokens?
5. Does the reversal curse appear in agents with retrieval, and does two-direction storage fix it?
6. How faithful are 2026 reasoning models? The papers read tested models up to early 2025.
7. Can short structured notes imitate latent reasoning on search tasks?
8. What does the human LoT literature (Quilty-Dunn et al. 2023, Planton and Dehaene geometry, infants) predict about which representations to give an agent? Not read.
9. Does the wording (prose, logical form, code) change agent accuracy once content effects are controlled? No direct study exists.
10. Which agent task families allow compositional splits (same atoms, new combinations) that we can build?
11. Why do Press and Khandelwal disagree on scale? Model family, task set, or measure definition?
12. How much of the MLC result survives with leakage removed (Woydt)?

## 11. Sources

[V] means opened and read this session or in the earlier session that built the evidence files. [M] means snippet or citation only. Several evidence lines come from one paper.

- [V] Rescorla (2019) SEP, The Language of Thought Hypothesis. https://plato.stanford.edu/entries/language-thought/ (a01-a04; read to char 100000 of 119264)
- [V] Rescorla (2019) SEP, Connectionism. https://plato.stanford.edu/entries/connectionism/ (a06)
- [M] Fodor (1975) The Language of Thought, via SEP (a22)
- [M] Fodor and Pylyshyn (1988) Connectionism and cognitive architecture, via SEP (a05, b17)
- [M] Fodor and McLaughlin (1990) via SEP (a23)
- [M] Loula, Baroni and Lake (2018) Rearranging the familiar, via SEP (a24)
- [V] Lake and Baroni (2018) Generalization without Systematicity (SCAN). https://arxiv.org/abs/1711.00350 (a07-a11, b01, b20, c01-c03)
- [V] Lake and Baroni (2023) Human-like systematic generalization through a meta-learning neural network (MLC). https://www.nature.com/articles/s41586-023-06668-3 and https://pmc.ncbi.nlm.nih.gov/articles/PMC10620072/ (a12, a13, a25, a26, b04, b23, c06, c07)
- [V] Kim and Linzen (2020) COGS. https://arxiv.org/abs/2010.05465 (a14, a27, b03, b22)
- [V] Keysers et al. (2020) Measuring compositional generalization (CFQ). https://arxiv.org/abs/1912.09713 (b02, b21)
- [V] Hupkes et al. (2020) Compositionality decomposed. https://arxiv.org/abs/1908.08351 (a15, b05, b24, c04, c05)
- [V] Woydt et al. (2025) Fodor and Pylyshyn's Legacy: Still No Human-like Systematic Compositionality in Neural Networks. https://arxiv.org/abs/2506.01820 (c08)
- [V] Compositional-ARC (2025) Assessing systematic generalization. https://arxiv.org/abs/2504.01445 (c09, c10)
- [V] Press et al. (2023) Measuring and narrowing the compositionality gap. https://arxiv.org/abs/2210.03350 (a16, b07, b26)
- [V] Khandelwal and Pavlick (2025) How do language models compose functions? https://arxiv.org/abs/2510.01685 (c13)
- [V] Yang et al. (2025) Do LLMs latently perform multi-hop reasoning? https://arxiv.org/abs/2402.16837 (d08)
- [V] Biran et al. (2024) Hopping Too Late. https://arxiv.org/abs/2406.12775 (d09)
- [V] Wang et al. (2024) Grokked Transformers are Implicit Reasoners. https://arxiv.org/abs/2405.15071 (d10)
- [V] Zhou et al. (2023) Least-to-Most Prompting. https://arxiv.org/abs/2205.10625 (d07)
- [V] Russin, McGrath, Pavlick and Frank (2024) From Frege to chatGPT. https://arxiv.org/abs/2405.15164 (b14)
- [V] Berglund et al. (2023) The Reversal Curse. https://arxiv.org/abs/2309.12288 (a17, c26)
- [V] Golovneva et al. (2024) Reverse Training to Nurse the Reversal Curse. https://arxiv.org/abs/2403.13799 (d13)
- [V] Dziri et al. (2023) Faith and Fate. https://arxiv.org/abs/2305.18654 (a18, b06, b25, c11)
- [V] Thomm et al. (2024) Limits of Transformer Language Models on Learning to Compose Algorithms. https://arxiv.org/abs/2402.05785 (c12)
- [V] Lakretz et al. (2021) Causal transformers perform below chance on recursive nested constructions. https://arxiv.org/abs/2110.07240 (c14)
- [V] Evaluating morphological compositional generalization in LLMs (2024). https://arxiv.org/abs/2410.12656 (b15)
- [V] Wold et al. (2025) Systematic generalization and entropy. https://arxiv.org/abs/2505.13089 (b16, c15)
- [V] Wong et al. (2023) From word models to world models. https://arxiv.org/abs/2306.12672 (a19, a28, b13, c23)
- [V] Ellis et al. (2021) DreamCoder. https://arxiv.org/abs/2006.08381 (a20, c25)
- [V] Ellis (2023) Human-like few-shot learning via Bayesian reasoning over natural language. https://arxiv.org/abs/2306.02797 (c16)
- [V] Wang et al. (2024) Hypothesis Search. https://arxiv.org/abs/2309.05660 (c17)
- [V] Gao et al. (2023) PAL. https://arxiv.org/abs/2211.10435 (c18)
- [V] Xu et al. (2024) LLMs and the Abstraction and Reasoning Corpus. https://arxiv.org/abs/2305.18354 (c27)
- [V] Webb, Holyoak and Lu (2023) Emergent analogical reasoning. https://arxiv.org/abs/2212.09196 (a21)
- [V] Hao et al. (2024) Coconut. https://arxiv.org/abs/2412.06769 (b09, b28, c19; b19 cites this url but is a different, unread paper)
- [V] Pfau, Merrill and Bowman (2024) Let's think dot by dot. https://arxiv.org/abs/2404.15758 (b10, b29)
- [V] Turpin et al. (2023) Language models don't always say what they think. https://arxiv.org/abs/2305.04388 (b11, b30, c20)
- [V] Lanham et al. (2023) Measuring faithfulness in chain-of-thought reasoning. https://arxiv.org/abs/2307.13702 (b12, c21; no per-task numbers)
- [V] Chen et al. (2025) Reasoning Models Don't Always Say What They Think. https://arxiv.org/abs/2505.05410 (d01)
- [V] Arcuschin et al. (2025) Chain-of-Thought Reasoning in the Wild Is Not Always Faithful. https://arxiv.org/abs/2503.08679 (d02)
- [V] Baker et al. (2025) Monitoring Reasoning Models for Misbehavior. https://arxiv.org/abs/2503.11926 (d03)
- [V] Sprague et al. (2025) To CoT or not to CoT? https://arxiv.org/abs/2409.12183 (d04)
- [V] Shojaee et al. (2025) The Illusion of Thinking. https://arxiv.org/abs/2506.06941 (d05)
- [V] Lawsen (2025) The Illusion of the Illusion of Thinking. https://arxiv.org/abs/2506.09250 (d06)
- [V] Wendler et al. (2024) Do Llamas work in English? https://arxiv.org/abs/2402.10588 (b08, b27, c24)
- [V] Schut, Gal and Farquhar (2025) Do multilingual LLMs think in English? https://arxiv.org/abs/2502.15603 (d11)
- [V] Yong et al. (2025) Crosslingual reasoning through test-time scaling. https://arxiv.org/abs/2505.05408 (d12)
- [V] Wu et al. (2024) Reasoning or Reciting? https://arxiv.org/abs/2307.02477 (d14; no per-task numbers)
- [V] Sclar et al. (2024) Quantifying language models' sensitivity to spurious features in prompt design. https://arxiv.org/abs/2310.11324 (d15)
- [V] Lampinen et al. (2024) Language models show human-like content effects on reasoning. https://arxiv.org/abs/2207.07051 (c22)
- [V] Mahowald et al. (2024) Dissociating language and thought in LLMs. https://arxiv.org/abs/2301.06627 (c28; BLiMP 86% vs human 89%)
- [V] Piccinini (2025) Neural hardware for the language of thought. https://arxiv.org/abs/2510.10251 (c29)
- [V] Pajot et al. (2026) Can neural networks model the human perception of shape? https://pmc.ncbi.nlm.nih.gov/articles/PMC13440860/ (d16)
- [V] Dehaene, Sable-Meyer and Ciccione (2025) Origins of numbers. https://pmc.ncbi.nlm.nih.gov/articles/PMC7618345/ (d17)
- [M] Planton, Al Roumi, Dehaene et al., language of geometry sequences. https://www.psyarxiv.org/preprint/aez4w/v1 (c30, search snippet only)
- [M] Quilty-Dunn, Porot and Mandelbaum (2023) The best game in town. https://doi.org/10.1017/S0140525X22002849 (b18, page failed to load)
- [M] Fedorenko, Piantadosi and Gibson (2024) Language is primarily a tool for communication (b19, citation only)

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 10 established claims: 9 confirmed as written, 1 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **A15.09-K19** (number corrected). Yong et al. Table 2 (s1-32B, MGSM) shows low-resource accuracy falling from 80.8 to 79.3 (system), 75.7 (prefix) and 73.4 (combined), i.e. a loss of up to 7.4 points, not 5; other numbers (Wendler layer phases, Schut 0.50-0.70, no gain for high-resource) match. Corrected claim: Models share an English-biased internal concept space: Llama-2-70B middle layers decode the English word (layers 41-70) before switching to the prompt language (71-80). Schut 2025 (open models, free generation) finds English routing for lexical words (0.50-0.70 of generated words) and better steering with English vectors; Yong 2025 finds forcing a non-English chain gives no gain for high-resource languages and a loss of 1.5 to 7.4 points for low-resource languages (s1-32B, MGSM).
